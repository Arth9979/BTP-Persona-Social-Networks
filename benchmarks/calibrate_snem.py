"""
Calibrated cascade benchmark
============================

Calibrates S-NEM and the Independent Cascade baseline on one set of test
cascades and evaluates them on a later, disjoint set, all on the same
graph (the training reply network restricted to users with a persona,
edges pointing from an author to the users who replied to them).

Protocol
  * Calibration cascades: roots posted 25-27 May 2015.
    Evaluation cascades: roots posted 28-31 May 2015.
  * Every tunable model is fitted on the calibration cascades only, by
    minimising the same objective: the per-user log-loss of the
    participation probabilities.
  * Task: given the root author, the root comment and its subreddit,
    give every user a probability of joining the thread.
  * Metrics: MAE of the predicted number of participants, F1 of the
    users with probability >= 0.5 (as in the earlier benchmarks), and
    ranking quality over all non-root users (AUC, average precision,
    recall among the 100 highest-ranked users).

Input is the compact bundle written by kaggle/bundle/snem_bundle.py
(datasets/bundle/bundle.npz + bundle_meta.json).

    python benchmarks/calibrate_snem.py                 # tune + evaluate
    python benchmarks/calibrate_snem.py --params results/calibrated_cascade_results.json
"""

import os
import sys
import json
import time
import argparse
from datetime import datetime

import numpy as np
import scipy.sparse as sp
from scipy.stats import rankdata, spearmanr

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
sys.path.insert(0, os.path.join(_ROOT, 'core'))

from simulate_semantic_epidemic_v3 import SNEM7State  # noqa: E402

SPLIT_UTC = 1432771200           # 2015-05-28 00:00 UTC: calibration < split <= evaluation

# S-NEM settings of the earlier cascade benchmarks ("original")
SNEM_ORIGINAL = dict(
    beta_0=0.003, alpha=5.0, theta=0.3, lambda_h=0.3,
    psi_floor=0.15, receiver_exponent=0.5,
    lambda_h_neg=0.15, topic_influence_weight=0.3,
)
SNEM_GRID = {
    'beta_0': [0.0, 0.0003, 0.001, 0.003, 0.01, 0.03],
    'beta_feed': [0.02, 0.04, 0.06, 0.08, 0.1, 0.13, 0.16, 0.2],
    'alpha': [2.0, 5.0, 10.0, 20.0, 40.0],
    'theta': [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7],
    'community_weight': [0.0, 0.3, 0.6, 1.0],
    'audience_power': [0.0, 0.5, 1.0, 1.25, 1.5],
    # sender influence ell_j = (degree_j / max degree) ** influence_power;
    # 1 is the original definition, 0 removes the degree dependence
    'influence_power': [0.0, 0.5, 1.0],
    # feed rate of a cascade = beta_feed * kappa_s ** community_rate_power,
    # kappa_s = how much threads in subreddit s grow (calibration period)
    'community_rate_power': [0.0, 0.5, 1.0],
    # 1: users are represented by their persona in the subreddit of the
    # post when they have one (multi-interest personas)
    'sub_persona': [0, 1],
    # content aging: transmission decays as exp(-lambda_t * t), so that a
    # cascade ends by itself instead of being cut off by the horizon
    'lambda_t': [0.0, 0.02, 0.05, 0.1, 0.2],
}
KAPPA_SHRINK = 20                # pseudo-count pulling small subreddits to 1
AUDIENCE_SMOOTHING = 0.05        # weight of a user never seen in the subreddit
SNEM_START = dict(beta_0=0.0, beta_feed=0.08, alpha=5.0, theta=0.5,
                  community_weight=0.3, audience_power=1.0,
                  influence_power=0.0, community_rate_power=0.0,
                  sub_persona=0)
IC_GRID = [0.0005, 0.001, 0.002, 0.003, 0.004, 0.005, 0.006, 0.008, 0.01,
           0.012, 0.015, 0.02, 0.03]
IC_STEPS = 10
P_CLIP = 1e-7
TOP_K = 100
MAX_MEAN_SIZE = 150.0            # a setting predicting more than this is rejected


# ====================================================================
# Data
# ====================================================================

class Bundle:
    def __init__(self, bundle_dir):
        d = np.load(os.path.join(bundle_dir, 'bundle.npz'))
        meta = json.load(open(os.path.join(bundle_dir, 'bundle_meta.json')))
        self.nodes = meta['nodes']
        self.subreddits = meta['subreddits']
        self.emb = d['emb'].astype(np.float64)
        self.n = n = self.emb.shape[0]

        rep, tgt, cnt = d['edge_replier'], d['edge_target'], d['edge_count']
        # out[a] = users who replied to a (the users a's content can reach)
        self.out = sp.csr_matrix((cnt.astype(np.float64), (tgt, rep)),
                                 shape=(n, n))
        self.out.sort_indices()
        # reply network in the repository's format: adj[u] = users u replied
        # to, one entry per reply
        order = np.argsort(rep, kind='stable')
        ptr = np.searchsorted(rep[order], np.arange(n + 1))
        names = np.array(self.nodes, dtype=object)
        rep_t = np.repeat(names[tgt[order]], cnt[order])
        csum = np.concatenate([[0], np.cumsum(cnt[order])])
        self.adj = {self.nodes[i]: rep_t[csum[ptr[i]]:csum[ptr[i + 1]]].tolist()
                    for i in range(n)}

        self.user_sub = d['user_sub'].astype(np.float64)
        w = np.log1p(self.user_sub)
        cen = w.T @ self.emb
        norm = np.linalg.norm(cen, axis=1, keepdims=True)
        self.centroids = cen / np.maximum(norm, 1e-12)

        self.c_root = d['c_root'].astype(np.int64)
        self.c_sub = d['c_sub'].astype(np.int64)
        self.c_t0 = d['c_t0']
        off, pidx = d['p_offsets'], d['p_idx'].astype(np.int64)
        self.actual = [np.unique(np.append(pidx[off[c]:off[c + 1]],
                                           self.c_root[c]))
                       for c in range(len(self.c_root))]
        self.root_vec = d['root_vec'].astype(np.float64)
        self.topic_vec = d['topic_vec'].astype(np.float64)
        # targets of the earlier benchmarks: every distinct participant
        # (with or without a persona) and the number of comments
        self.n_participants_all = d['c_ntotal'].astype(np.float64)
        self.n_comments = d['c_size'].astype(np.float64)

        # kappa_s: growth of threads in subreddit s relative to all threads,
        # measured on the calibration period only.  A thread of mean size m
        # corresponds to a reproduction number R = 1 - 1/m.
        sizes = np.array([len(a) for a in self.actual], dtype=np.float64)
        cal = self.c_t0 < SPLIT_UTC
        m_all = sizes[cal].mean()
        self.kappa = np.ones(len(self.subreddits))
        for k in np.unique(self.c_sub[cal]):
            if k < 0:
                continue
            x = sizes[cal & (self.c_sub == k)]
            m_k = (x.sum() + KAPPA_SHRINK * m_all) / (len(x) + KAPPA_SHRINK)
            self.kappa[k] = (1 - 1 / m_k) / (1 - 1 / m_all)

        # optional community-specific personas
        self.sub_personas = None
        sp_path = os.path.join(bundle_dir, 'sub_personas.npz')
        if os.path.exists(sp_path):
            q = np.load(sp_path)
            qm = json.load(open(os.path.join(bundle_dir,
                                             'sub_personas_meta.json')))
            node_idx = {u: i for i, u in enumerate(self.nodes)}
            sub_idx = {x: i for i, x in enumerate(self.subreddits)}
            u_map = np.array([node_idx.get(u, -1) for u in qm['users']])
            s_map = np.array([sub_idx.get(x, -1) for x in qm['subreddits']])
            uu, ss = u_map[q['user']], s_map[q['sub']]
            ok = (uu >= 0) & (ss >= 0)
            vec = q['vec'].astype(np.float64)
            self.sub_personas = {
                int(k): (uu[ok & (ss == k)], vec[ok & (ss == k)])
                for k in np.unique(ss[ok])}

    def meme(self, c, community_weight):
        """Content vector of cascade c: the root comment, optionally
        blended with the centroid of the subreddit it was posted in."""
        v = self.root_vec[c]
        s = self.c_sub[c]
        if community_weight > 0 and s >= 0:
            v = (1.0 - community_weight) * v + community_weight * self.centroids[s]
        nrm = np.linalg.norm(v)
        return v / nrm if nrm > 0 else v


def _stream(base_seed, *key):
    return np.random.default_rng(np.random.SeedSequence([base_seed, *key]))


# ====================================================================
# Models.  Each returns a length-n vector of participation probabilities
# (or, for the ranking-only baselines, scores).
# ====================================================================

def ic_probs(out, seed, prob, n_sims, rng, steps=IC_STEPS):
    """Independent Cascade: a newly active user activates each user who
    replied to them k times with probability 1 - (1 - prob)^k.  Returns
    the average per-step activation probability each user faced, which
    has the same expectation as the activation frequency."""
    n = out.shape[0]
    ptr, idx, mult = out.indptr, out.indices, out.data
    logq = np.log1p(-prob)
    active = np.zeros(n_sims * n, dtype=bool)
    expo = np.zeros(n)
    frontier = np.arange(n_sims, dtype=np.int64) * n + seed
    active[frontier] = True
    for _ in range(steps):
        nd = frontier % n
        start = ptr[nd]
        cnt = ptr[nd + 1] - start
        total = int(cnt.sum())
        if total == 0:
            break
        if total > 5_000_000:
            raise RuntimeError('IC spread too large')
        rep = np.repeat(np.arange(nd.size), cnt)
        pos = np.arange(total) - np.repeat(np.cumsum(cnt) - cnt, cnt) + start[rep]
        keys = (frontier - nd)[rep] + idx[pos]
        uk, inv = np.unique(keys, return_inverse=True)
        tot = np.bincount(inv.ravel(), weights=mult[pos] * logq,
                          minlength=uk.size)
        ok = ~active[uk]
        uk, q = uk[ok], 1.0 - np.exp(tot[ok])
        np.add.at(expo, uk % n, q)
        new = uk[rng.random(uk.size) < q]
        if new.size == 0:
            break
        active[new] = True
        frontier = new
    p = np.clip(expo / n_sims, 0.0, 1.0)
    p[seed] = 1.0
    return p


class SnemRunner:
    """One S-NEM instance on the common graph, re-pointed at each cascade."""

    def __init__(self, data, params, community_weight=0.0, fixed_meme=None):
        self.data = data
        self.community_weight = community_weight
        self.audience_power = 0.0
        self.community_rate_power = 0.0
        self.sub_persona = 0
        self.beta_feed = params.get('beta_feed', 0.0)
        self.fixed_meme = fixed_meme
        emb = {u: data.emb[i] for i, u in enumerate(data.nodes)}
        self.model = SNEM7State(data.adj, emb, data.topic_vec,
                                neighbors_are='sources', verbose=False,
                                **params)
        assert self.model.users == data.nodes
        self._degree_norm = self.model.degree_norm.copy()
        self.sizes_active = []

    def configure(self, **kw):
        for k, v in kw.items():
            if k in ('community_weight', 'audience_power', 'beta_feed',
                     'community_rate_power', 'sub_persona'):
                setattr(self, k, v)
            elif k == 'influence_power':
                self.model.degree_norm = self._degree_norm ** v
            else:
                assert hasattr(self.model, k), k
                setattr(self.model, k, v)

    def probs(self, c, rng, n_sims, steps):
        d = self.data
        meme = (self.fixed_meme if self.fixed_meme is not None
                else d.meme(c, self.community_weight))
        audience = None
        if self.audience_power > 0 and d.c_sub[c] >= 0:
            # presence in the subreddit of the post during training
            audience = (d.user_sub[:, d.c_sub[c]]
                        + AUDIENCE_SMOOTHING) ** self.audience_power
        blocked = getattr(self, 'blocked', None)
        if blocked is not None:                    # intervention: blocked users receive no feed exposure
            base_aud = audience if audience is not None else np.ones(d.n)
            audience = base_aud * (~blocked)
        s = d.c_sub[c]
        self.model.beta_feed = self.beta_feed * (
            d.kappa[s] ** self.community_rate_power if s >= 0 else 1.0)
        swap = None
        if self.sub_persona and d.sub_personas and int(s) in d.sub_personas:
            idx, vecs = d.sub_personas[int(s)]
            swap = (idx, self.model.U[idx].copy())
            self.model.U[idx] = vecs
        try:
            self.model.set_meme(meme, feed_audience=audience)
        finally:
            if swap is not None:
                self.model.U[swap[0]] = swap[1]
        p_active, p_exposed = self.model.run_monte_carlo_fast(
            d.nodes[d.c_root[c]], steps=steps, n_sims=n_sims, rng=rng,
            return_exposure=True)
        self.last_p_active = np.asarray(p_active)
        self.sizes_active.append(float(p_active.sum()))
        self.size_samples = getattr(self, 'size_samples', [])
        self.size_samples.append(np.array(self.model.last_sizes))
        return p_exposed


# ====================================================================
# Metrics
# ====================================================================

def score(p, seed, actual, rng, is_probability=True, n_all=None,
          n_comments=None):
    n = p.shape[0]
    truth = np.zeros(n, dtype=bool)
    truth[actual] = True
    out = {}
    if is_probability:
        pred = p >= 0.5
        tp = float(np.sum(pred & truth))
        n_pred, n_true = float(pred.sum()), float(truth.sum())
        prec = tp / n_pred if n_pred else 0.0
        rec = tp / n_true if n_true else 0.0
        out['f1'] = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
        out['pred_size'] = float(p.sum())
        out['abs_err'] = abs(out['pred_size'] - n_true)
        if n_all is not None:
            # earlier definitions: F1 against all participants of the
            # thread, size error against its number of comments
            rec_all = tp / max(n_all, n_true)
            out['f1_all_participants'] = (
                2 * prec * rec_all / (prec + rec_all) if prec + rec_all else 0.0)
            out['abs_err_comments'] = abs(out['pred_size'] - n_comments)
        q = np.clip(p, P_CLIP, 1.0 - P_CLIP)
        ll = -(np.log(q[truth]).sum() + np.log1p(-q[~truth]).sum())
        ll += np.log(q[seed])                      # the seed is given
        out['log_loss'] = float(ll)

    # ranking over the non-root users
    pos = truth.copy()
    pos[seed] = False
    n_pos = int(pos.sum())
    if n_pos == 0:
        out.update(auc=np.nan, ap=np.nan, recall_at_k=np.nan)
        return out
    keep = np.ones(n, dtype=bool)
    keep[seed] = False
    s, y = p[keep], pos[keep]
    r = rankdata(s)
    out['auc'] = float((r[y].sum() - n_pos * (n_pos + 1) / 2)
                       / (n_pos * (len(s) - n_pos)))
    perm = rng.permutation(len(s))                 # random order within ties
    order = perm[np.argsort(-s[perm], kind='stable')]
    rank_of = np.empty(len(s), dtype=np.int64)
    rank_of[order] = np.arange(1, len(s) + 1)
    pr = np.sort(rank_of[y])
    out['ap'] = float(np.mean(np.arange(1, n_pos + 1) / pr))
    out['recall_at_k'] = float(np.mean(pr <= TOP_K))
    return out


def evaluate(data, cascades, fn, seed, tag, is_probability=True,
             abort_size=None):
    rows = []
    for k, c in enumerate(cascades):
        p = fn(c, _stream(seed, tag, 0, int(c)))
        rows.append(score(p, data.c_root[c], data.actual[c],
                          _stream(seed, tag, 1, int(c)), is_probability,
                          n_all=data.n_participants_all[c],
                          n_comments=data.n_comments[c]))
        if (abort_size is not None and k == 39
                and np.mean([r['pred_size'] for r in rows]) > abort_size):
            return None
    return {key: np.array([r[key] for r in rows]) for key in rows[0]}


def boot(x, boot_idx):
    x = np.asarray(x, dtype=np.float64)
    ok = ~np.isnan(x)
    if not ok.any():
        return None
    m = np.nanmean(x[boot_idx], axis=1)
    lo, hi = np.nanpercentile(m, [2.5, 97.5])
    return {'mean': float(np.nanmean(x)), 'ci95': [float(lo), float(hi)]}


# ====================================================================
# Calibration
# ====================================================================

def tune_ic(data, calib, n_sims, seed, log):
    curve = {}
    for p in IC_GRID:
        try:
            res = evaluate(data, calib,
                           lambda c, rng: ic_probs(data.out, data.c_root[c],
                                                   p, n_sims, rng),
                           seed, 11, abort_size=MAX_MEAN_SIZE)
        except RuntimeError:
            res = None
        curve[p] = float(res['log_loss'].mean()) if res else float('inf')
        log(f"    IC p={p:<7g} log-loss={curve[p]:.3f}"
            + (f"  mean size={res['pred_size'].mean():.2f}" if res else ''))
    best = min(curve, key=curve.get)
    return best, curve


def tune_snem(data, calib, n_sims, steps, seed, log, use_feed, passes=2,
              start=None, only=None):
    """Coordinate descent over SNEM_GRID on the calibration log-loss.
    start: configuration to start from; only: the parameters to vary."""
    current = {**SNEM_START, 'lambda_t': 0.0, **(start or {})}
    names = [k for k in SNEM_GRID if only is None or k in only]
    if not use_feed:
        current['beta_feed'] = 0.0
        current['audience_power'] = 0.0
        names = [k for k in names if k not in
                 ('beta_feed', 'audience_power', 'community_rate_power',
                  'sub_persona')]
    if data.sub_personas is None:
        names = [k for k in names if k != 'sub_persona']
    runner = SnemRunner(data, {**SNEM_ORIGINAL, 'beta_feed': 0.0})
    cache, history = {}, []

    def loss(cfg):
        key = tuple(sorted(cfg.items()))
        if key not in cache:
            runner.configure(**cfg)
            try:
                res = evaluate(data, calib,
                               lambda c, rng: runner.probs(c, rng, n_sims, steps),
                               seed, 12, abort_size=MAX_MEAN_SIZE)
            except RuntimeError:
                res = None
            cache[key] = (float(res['log_loss'].mean()) if res else float('inf'),
                          float(res['pred_size'].mean()) if res else None)
            history.append({**cfg, 'log_loss': cache[key][0],
                            'mean_size': cache[key][1]})
            log(f"    {cfg}  log-loss={cache[key][0]:.3f}"
                + (f"  mean size={cache[key][1]:.2f}" if res else '  (rejected)'))
        return cache[key][0]

    best = loss(current)
    for _ in range(passes):
        improved = False
        for name in names:
            for value in SNEM_GRID[name]:
                trial = {**current, name: value}
                val = loss(trial)
                if val < best - 1e-9:
                    best, current, improved = val, trial, True
        if not improved:
            break
    return current, best, history


# ====================================================================
# Main
# ====================================================================

def run(bundle_dir, n_eval=2000, n_calib=400, n_sims=60, calib_sims=30,
        steps=150, n_boot=2000, seed=42, params=None, checkpoint=None,
        retune=None, log=print):
    t_start = time.time()
    data = Bundle(bundle_dir)
    C = len(data.c_root)
    is_calib = data.c_t0 < SPLIT_UTC
    calib_all, eval_all = np.where(is_calib)[0], np.where(~is_calib)[0]
    calib = _stream(seed, 0).permutation(calib_all)[:n_calib]
    evalc = _stream(seed, 1).permutation(eval_all)[:n_eval]
    sizes_eval = np.array([len(data.actual[c]) for c in evalc])
    sizes_calib = np.array([len(data.actual[c]) for c in calib])
    log(f"  Graph: {data.n} users, {data.out.nnz} edges")
    log(f"  Cascades: {C} usable; calibration pool {len(calib_all)} "
        f"(using {len(calib)}), evaluation pool {len(eval_all)} "
        f"(using {len(evalc)})")
    log(f"  Evaluation size in graph: mean {sizes_eval.mean():.2f}, "
        f"median {np.median(sizes_eval):.0f}")

    # ---- calibration (calibration cascades only) ----
    params = dict(params or {})

    def save():
        if checkpoint:
            with open(checkpoint, 'w') as f:
                json.dump(params, f, indent=2)

    if 'ic_p' not in params:
        log("  Calibrating IC...")
        params['ic_p'], curve = tune_ic(data, calib, calib_sims, seed, log)
        params['ic_curve'] = {str(k): v for k, v in curve.items()}
        log(f"    -> p = {params['ic_p']}")
        save()
    for key, use_feed, label in [('snem_network', False, 'network only'),
                                 ('snem_feed', True, 'network + feed exposure')]:
        if key in params and not retune:
            continue
        log(f"  Calibrating S-NEM ({label})...")
        prev = params.get(key, {})
        cfg, val, hist = tune_snem(
            data, calib, calib_sims, steps, seed, log, use_feed=use_feed,
            start=prev.get('config'), only=retune if prev else None)
        hist = prev.get('history', []) + hist
        at_edge = [k for k, v in cfg.items() if k in SNEM_GRID and k != 'beta_0'
                   and (use_feed or k not in ('beta_feed', 'audience_power'))
                   and len(SNEM_GRID[k]) > 3
                   and v in (SNEM_GRID[k][0], SNEM_GRID[k][-1])]
        params[key] = {'config': cfg, 'log_loss': val, 'history': hist,
                       'at_grid_edge': at_edge}
        log(f"    -> {cfg}" + (f"  (at grid edge: {at_edge})" if at_edge else ''))
        save()
    median_size = float(np.median(sizes_calib))
    mean_size = float(np.mean(sizes_calib))

    # ---- models ----
    seed_only = lambda c, rng: _onehot(data.n, data.c_root[c])
    r_orig_fixed = SnemRunner(data, SNEM_ORIGINAL, fixed_meme=data.topic_vec)
    r_orig = SnemRunner(data, SNEM_ORIGINAL)
    r_net = SnemRunner(data, {**SNEM_ORIGINAL, 'beta_feed': 0.0})
    r_net.configure(**params['snem_network']['config'])
    r_feed = SnemRunner(data, {**SNEM_ORIGINAL, 'beta_feed': 0.0})
    r_feed.configure(**params['snem_feed']['config'])
    # ablation: same settings with the content resonance switched off
    # (alpha = 0 makes psi the same for every user and every post)
    r_blind = SnemRunner(data, {**SNEM_ORIGINAL, 'beta_feed': 0.0})
    r_blind.configure(**{**params['snem_feed']['config'], 'alpha': 0.0})
    # ablation: same settings with the network channel switched off
    r_nonet = SnemRunner(data, {**SNEM_ORIGINAL, 'beta_feed': 0.0})
    r_nonet.configure(**{**params['snem_feed']['config'], 'beta_0': 0.0})
    cw = params['snem_feed']['config']['community_weight']

    def content_only(c, rng):
        s = data.emb @ data.meme(c, cw)
        return s

    def sub_activity(c, rng):
        s = data.c_sub[c]
        return data.user_sub[:, s] if s >= 0 else np.zeros(data.n)

    median_comments = float(np.median(data.n_comments[calib]))

    def const_size(value):
        def fn(c, rng):
            p = _onehot(data.n, data.c_root[c])
            p[data.c_root[c]] = value            # only its sum is used
            return p
        return fn

    models = [
        ('Seed only', seed_only, True),
        ('Constant size (calibration median)', const_size(median_size), 'size'),
        ('Constant size (calibration mean)', const_size(mean_size), 'size'),
        (f"IC (p={params['ic_p']}, calibrated)",
         lambda c, rng: ic_probs(data.out, data.c_root[c], params['ic_p'],
                                 n_sims, rng), True),
        ('S-NEM v3, original settings, fixed topic vector',
         lambda c, rng: r_orig_fixed.probs(c, rng, n_sims, steps), True),
        ('S-NEM v3, original settings, root-comment vector',
         lambda c, rng: r_orig.probs(c, rng, n_sims, steps), True),
        ('S-NEM v3, calibrated (network only)',
         lambda c, rng: r_net.probs(c, rng, n_sims, steps), True),
        ('S-NEM v3 + feed exposure, calibrated',
         lambda c, rng: r_feed.probs(c, rng, n_sims, steps), True),
        ('S-NEM v3 + feed exposure, content resonance off (alpha=0)',
         lambda c, rng: r_blind.probs(c, rng, n_sims, steps), True),
        ('S-NEM v3 + feed exposure, network off (beta_0=0)',
         lambda c, rng: r_nonet.probs(c, rng, n_sims, steps), True),
        ('Content similarity only (ranking)', content_only, False),
        ('Subreddit activity only (ranking)', sub_activity, False),
        ('Constant size (calibration median comment count)',
         const_size(median_comments), 'size'),
    ]

    per_cascade = {}
    for mi, (name, fn, kind) in enumerate(models):
        t0 = time.time()
        res = evaluate(data, evalc, fn, seed, 100 + mi,
                       is_probability=bool(kind))
        if kind == 'size':
            res = {k: res[k] for k in ('pred_size', 'abs_err',
                                       'abs_err_comments')}
        per_cascade[name] = res
        msg = '  '.join(f"{k}={np.nanmean(v):.4f}" for k, v in res.items())
        log(f"  {name}: {msg}  ({time.time() - t0:.0f}s)")

    # ---- summaries ----
    boot_idx = _stream(seed, 3).integers(0, len(evalc),
                                         size=(n_boot, len(evalc)))
    refs = {'seed_only': 'Seed only', 'ic': models[3][0],
            'feed': 'S-NEM v3 + feed exposure, calibrated'}
    summary = {}
    for name, pc in per_cascade.items():
        row = {k: boot(v, boot_idx) for k, v in pc.items()}
        if 'pred_size' in pc and np.std(pc['pred_size']) > 0:
            row['size_correlation'] = float(
                np.corrcoef(pc['pred_size'], sizes_eval)[0, 1])
            row['size_rank_correlation'] = float(
                spearmanr(pc['pred_size'], sizes_eval)[0])
        for tag, ref in refs.items():
            if name == ref:
                continue
            for k in pc:
                if k in per_cascade[ref] and k != 'pred_size':
                    row[f'{k}_minus_{tag}'] = boot(pc[k] - per_cascade[ref][k],
                                                   boot_idx)
        summary[name] = row

    checks = {}
    for label, r in [('network', r_net), ('feed', r_feed)]:
        tail = np.array(r.sizes_active[-len(evalc):])
        key = [m[0] for m in models if ('feed' in m[0]) == (label == 'feed')
               and m[0].endswith(('calibrated', '(network only)'))
               and 'S-NEM' in m[0]][0]
        checks[key] = {
            'mean_size_simulated_frequency': float(tail.mean()),
            'mean_size_exposure_estimator':
                float(per_cascade[key]['pred_size'].mean())}

    return {
        'config': {'n_sims': n_sims, 'calib_sims': calib_sims, 'steps': steps,
                   'n_boot': n_boot, 'seed': seed, 'split_utc': SPLIT_UTC,
                   'snem_original': SNEM_ORIGINAL, 'snem_grid': SNEM_GRID,
                   'ic_grid': IC_GRID, 'ic_steps': IC_STEPS, 'top_k': TOP_K,
                   'objective': 'per-user log-loss on calibration cascades'},
        'graph': {'users': data.n, 'edges': int(data.out.nnz)},
        'cascades': {'usable': C, 'calibration': int(len(calib)),
                     'evaluation': int(len(evalc)),
                     'mean_eval_size': float(sizes_eval.mean()),
                     'median_eval_size': float(np.median(sizes_eval)),
                     'eval_with_other_participants':
                         int(np.sum(sizes_eval > 1))},
        'params': params,
        'estimator_check': checks,
        'summary': summary,
        'runtime_seconds': time.time() - t_start,
    }


def _onehot(n, i):
    p = np.zeros(n)
    p[i] = 1.0
    return p


def write_markdown(payload, path):
    def ci(d, nd=3):
        if d is None:
            return 'n/a'
        return f"{d['mean']:.{nd}f} [{d['ci95'][0]:.{nd}f}, {d['ci95'][1]:.{nd}f}]"

    c, g = payload['cascades'], payload['graph']
    k = payload['config']['top_k']
    L = ["# Calibrated Cascade Benchmark", "",
         f"**Generated:** {payload['timestamp']}  ",
         f"**Graph (shared by all models):** {g['users']} users, {g['edges']} edges  ",
         f"**Cascades:** {c['calibration']} calibration (25-27 May), "
         f"{c['evaluation']} evaluation (28-31 May), out of {c['usable']} usable  ",
         f"**Actual size in graph (evaluation):** mean {c['mean_eval_size']:.2f}, "
         f"median {c['median_eval_size']:.0f}; {c['eval_with_other_participants']} "
         "cascades have a participant besides the root (ranking metrics use these)  ",
         "**Intervals:** bootstrap 95% over evaluation cascades", "",
         f"| Method | MAE | F1 | AUC | Avg. precision | Recall@{k} | Mean pred. size | Size rank corr. |",
         "|---|---|---|---|---|---|---|---|"]
    for name, r in payload['summary'].items():
        sc = r.get('size_rank_correlation')
        L.append(f"| {name} | {ci(r.get('abs_err'), 2)} | {ci(r.get('f1'))} | "
                 f"{ci(r.get('auc'))} | {ci(r.get('ap'), 4)} | "
                 f"{ci(r.get('recall_at_k'))} | "
                 + (f"{r['pred_size']['mean']:.2f}" if r.get('pred_size') else 'n/a')
                 + " | " + ('n/a' if sc is None else f"{sc:.3f}") + " |")
    for tag, title in [('ic', 'calibrated IC'), ('seed_only', '"Seed only"'),
                       ('feed', 'calibrated S-NEM + feed exposure')]:
        L += ["", f"## Paired difference to {title}", "",
              "| Method | MAE | AUC | Avg. precision | Recall@%d |" % k,
              "|---|---|---|---|---|"]
        for name, r in payload['summary'].items():
            if f'abs_err_minus_{tag}' not in r and f'auc_minus_{tag}' not in r:
                continue
            L.append(f"| {name} | {ci(r.get(f'abs_err_minus_{tag}'), 2)} | "
                     f"{ci(r.get(f'auc_minus_{tag}'))} | "
                     f"{ci(r.get(f'ap_minus_{tag}'), 4)} | "
                     f"{ci(r.get(f'recall_at_k_minus_{tag}'))} |")
    L += ["", "## Same predictions scored with the earlier benchmarks' definitions", "",
          "F1 against every participant of the thread (also users without a "
          "persona, whom no model can predict) and size error against the "
          "number of comments, as in `run_v3_benchmarks.py`.", "",
          "| Method | F1 (all participants) | MAE (vs. comment count) |",
          "|---|---|---|"]
    for name, r in payload['summary'].items():
        if r.get('abs_err_comments') is None:
            continue
        L.append(f"| {name} | {ci(r.get('f1_all_participants'))} | "
                 f"{ci(r.get('abs_err_comments'), 2)} |")
    p = payload['params']
    L += ["", "## Calibrated settings", "",
          f"- IC: p = {p['ic_p']}",
          f"- S-NEM (network only): {p['snem_network']['config']}",
          f"- S-NEM + feed exposure: {p['snem_feed']['config']}", ""]
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--bundle-dir',
                    default=os.path.join(_ROOT, 'datasets', 'bundle'))
    ap.add_argument('--n-eval', type=int, default=2000)
    ap.add_argument('--n-calib', type=int, default=400)
    ap.add_argument('--n-sims', type=int, default=60)
    ap.add_argument('--calib-sims', type=int, default=30)
    ap.add_argument('--steps', type=int, default=150)
    ap.add_argument('--retune', default=None,
                    help="comma-separated S-NEM parameters to re-calibrate, "
                         "starting from the stored settings")
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--params', default=None,
                    help="earlier results JSON: reuse its calibrated settings")
    ap.add_argument('--output', default=os.path.join(
        _ROOT, 'results', 'calibrated_cascade_results.json'))
    args = ap.parse_args()

    checkpoint = os.path.splitext(args.output)[0] + '.params.json'
    params = None
    if args.params:
        loaded = json.load(open(args.params))
        params = loaded.get('params', loaded)
    elif os.path.exists(checkpoint):
        params = json.load(open(checkpoint))
        print(f"Resuming calibration from {checkpoint}")
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    payload = run(args.bundle_dir, n_eval=args.n_eval, n_calib=args.n_calib,
                  n_sims=args.n_sims, calib_sims=args.calib_sims,
                  steps=args.steps, seed=args.seed, params=params,
                  checkpoint=checkpoint,
                  retune=args.retune.split(',') if args.retune else None)
    payload['timestamp'] = datetime.now().isoformat()
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    with open(args.output, 'w') as f:
        json.dump(payload, f, indent=2)
    md = os.path.splitext(args.output)[0] + '.md'
    write_markdown(payload, md)
    print(open(md, encoding='utf-8').read())
    print(f"Runtime: {payload['runtime_seconds'] / 60:.1f} min")


if __name__ == "__main__":
    main()
