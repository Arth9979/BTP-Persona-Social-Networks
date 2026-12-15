"""
Robustness suite for the calibrated cascade benchmark (calibrate_snem.py).

Four parts, each answering one question about the calibrated S-NEM + feed
model.  All of them use the protocol of calibrate_snem.py: one graph, the
same information for every model, fitting on cascades of 25-27 May only,
scoring on cascades of 28-31 May.

  A  states     Do the seven states matter?  The same model with the
                engagement funnel reduced to S-E-V-I-R, to S-I-R with a
                two-step delay, and to S-I-R with one recovery rate for all
                users; every variant, the full model included, is
                re-calibrated in the same way (feed rate, alpha, theta).
  B  learned    Does a learned combination of the same signals do better?
                Weighted logistic regressions on subreddit activity,
                community rate, content similarity and prior replies, and
                one with a learned resonance (one weight per embedding
                dimension of persona * content).
  C  seeds      Are the numbers stable?  Calibration and evaluation
                repeated from scratch with other random samples.
  D  full       The fixed calibrated models on every evaluation cascade.

    python benchmarks/run_robustness_suite.py --parts A,B,C,D
"""
import os
import sys
import json
import time
import argparse

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
sys.path.insert(0, _HERE)

import calibrate_snem as cs  # noqa: E402

OFF = 1e-6                       # base rate of a transition that is removed
STATE_VARIANTS = [
    ('Seven states (calibrated model)', {}),
    ('Five states S-E-V-I-R',
     dict(rho_0=OFF, mu_0=OFF, nu_0=OFF, beta_boost_0=OFF)),
    ('Three states S-I-R (two-step delay)',
     dict(rho_0=OFF, mu_0=OFF, nu_0=OFF, beta_boost_0=OFF,
          epsilon_0=0.94, eta_0=0.94)),
    ('S-I-R, one recovery rate for all users',
     dict(rho_0=OFF, mu_0=OFF, nu_0=OFF, beta_boost_0=OFF,
          epsilon_0=0.94, eta_0=0.94, kappa=0.0)),
]
VARIANT_RETUNE = ['beta_feed', 'alpha', 'theta']
RIDGE_GRID = [1.0, 10.0, 100.0, 1000.0, 10000.0]
FEATURES = ['log subreddit activity', 'log total activity',
            'log community rate', 'cosine to root comment',
            'cosine to subreddit centroid', 'log prior replies to root author']
LOGIT_MODELS = [
    ('Logistic: activity + community rate', [0, 1, 2], False),
    ('Logistic: + content similarity', [0, 1, 2, 3, 4], False),
    ('Logistic: + prior replies (all features)', [0, 1, 2, 3, 4, 5], False),
    ('Logistic: + learned resonance', [0, 1, 2, 3, 4, 5], True),
]
FEED = 'S-NEM v3 + feed exposure, calibrated'
BLIND = 'S-NEM v3 + feed exposure, content resonance off (alpha=0)'


# ====================================================================
# Helpers
# ====================================================================

def summarise(per_cascade, boot_idx, refs):
    summary = {}
    for name, pc in per_cascade.items():
        row = {k: cs.boot(v, boot_idx) for k, v in pc.items()}
        for tag, ref in refs.items():
            if ref not in per_cascade or name == ref:
                continue
            for k in pc:
                if k in per_cascade[ref] and k != 'pred_size':
                    row[f'{k}_minus_{tag}'] = cs.boot(
                        pc[k] - per_cascade[ref][k], boot_idx)
        summary[name] = row
    return summary


def run_models(data, cascades, models, seed, tag0, log):
    per_cascade = {}
    for mi, (name, fn, kind) in enumerate(models):
        t0 = time.time()
        res = cs.evaluate(data, cascades, fn, seed, tag0 + mi,
                          is_probability=bool(kind))
        if kind == 'size':
            res = {k: res[k] for k in ('pred_size', 'abs_err')}
        per_cascade[name] = res
        msg = '  '.join(f"{k}={np.nanmean(v):.4f}" for k, v in res.items()
                        if k in ('abs_err', 'log_loss', 'auc', 'ap',
                                 'recall_at_k', 'pred_size'))
        log(f"  {name}: {msg}  ({time.time() - t0:.0f}s)")
    return per_cascade


def snem_fn(data, cfg, n_sims, steps):
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    runner.configure(**cfg)
    return lambda c, rng: runner.probs(c, rng, n_sims, steps)


def sub_activity_fn(data):
    def fn(c, rng):
        s = data.c_sub[c]
        return data.user_sub[:, s] if s >= 0 else np.zeros(data.n)
    return fn


def const_size_fn(data, value):
    def fn(c, rng):
        p = cs._onehot(data.n, data.c_root[c])
        p[data.c_root[c]] = value
        return p
    return fn


# ====================================================================
# Logistic baselines
# ====================================================================

class Logit:
    """Weighted ridge logistic regression on per-(cascade, user) features.
    Trained on every participant of the training cascades and a random
    sample of non-participants, weighted back to the full population."""

    def __init__(self, data, cols, learned, community_weight):
        self.data, self.cols, self.learned = data, list(cols), learned
        self.cw = community_weight
        self.total = data.user_sub.sum(axis=1)
        self.coef = None

    def features(self, c, idx=None):
        d = self.data
        s, root = int(d.c_sub[c]), int(d.c_root[c])
        idx = np.arange(d.n) if idx is None else idx
        U = d.emb[idx]
        zero = np.zeros(len(idx))
        act = d.user_sub[idx, s] if s >= 0 else zero
        replies = np.asarray(d.out[root].todense()).ravel()[idx]
        base = np.column_stack([
            np.log(act + cs.AUDIENCE_SMOOTHING),
            np.log1p(self.total[idx]),
            np.full(len(idx), np.log(d.kappa[s]) if s >= 0 else 0.0),
            U @ d.root_vec[c],
            U @ d.centroids[s] if s >= 0 else zero,
            np.log1p(replies),
        ])[:, self.cols]
        if self.learned:
            base = np.hstack([base, U * d.meme(c, self.cw)[np.newaxis, :]])
        return base.astype(np.float32)

    def design(self, cascades, n_neg, rng):
        d = self.data
        X, y, w, g = [], [], [], []
        for c in cascades:
            root = int(d.c_root[c])
            actual = d.actual[c]
            pos = actual[actual != root]
            cand = rng.integers(0, d.n, size=int(n_neg * 1.2) + 8)
            cand = cand[~np.isin(cand, actual)][:n_neg]
            idx = np.concatenate([pos, cand])
            X.append(self.features(c, idx))
            y.append(np.r_[np.ones(len(pos)), np.zeros(len(cand))])
            w.append(np.r_[np.ones(len(pos)),
                           np.full(len(cand), (d.n - len(actual))
                                   / max(len(cand), 1))])
            g.append(np.full(len(idx), c))
        return (np.vstack(X), np.concatenate(y), np.concatenate(w),
                np.concatenate(g))

    @staticmethod
    def _newton(X, y, w, ridge, iters=40, chunk=200_000):
        n, k = X.shape
        b = np.zeros(k + 1)
        rate = float((w * y).sum() / w.sum())
        b[0] = np.log(rate / (1 - rate))
        pen = np.r_[0.0, np.full(k, ridge)]

        def stats(b, need_grad):
            loss, grad, H = 0.0, np.zeros(k + 1), np.zeros((k + 1, k + 1))
            for s in range(0, n, chunk):
                Xc = X[s:s + chunk].astype(np.float64)
                yc, wc = y[s:s + chunk], w[s:s + chunk]
                z = b[0] + Xc @ b[1:]
                loss += float((wc * (np.logaddexp(0.0, z) - yc * z)).sum())
                if need_grad:
                    p = 1.0 / (1.0 + np.exp(-z))
                    r = wc * (p - yc)
                    grad[0] += r.sum()
                    grad[1:] += Xc.T @ r
                    h = wc * p * (1 - p)
                    H[0, 0] += h.sum()
                    hx = Xc.T @ h
                    H[0, 1:] += hx
                    H[1:, 0] += hx
                    H[1:, 1:] += (Xc * h[:, np.newaxis]).T @ Xc
            loss += 0.5 * float(pen @ (b * b))
            if need_grad:
                grad += pen * b
                H += np.diag(pen + 1e-9)
            return loss, grad, H

        loss, grad, H = stats(b, True)
        for _ in range(iters):
            step = np.linalg.solve(H, grad)
            t = 1.0
            while True:
                new_loss = stats(b - t * step, False)[0]
                if new_loss <= loss + 1e-12 or t < 1e-4:
                    break
                t *= 0.5
            b = b - t * step
            done = loss - new_loss < 1e-7 * max(abs(loss), 1.0)
            loss, grad, H = stats(b, True)
            if done:
                break
        return b

    @staticmethod
    def _loss(X, y, w, b, chunk=200_000):
        out = 0.0
        for s in range(0, len(y), chunk):
            z = b[0] + X[s:s + chunk].astype(np.float64) @ b[1:]
            out += float((w[s:s + chunk]
                          * (np.logaddexp(0.0, z) - y[s:s + chunk] * z)).sum())
        return out

    def fit(self, cascades, n_neg, rng, log, ridge=None):
        X, y, w, g = self.design(cascades, n_neg, rng)
        self.mu = X.mean(axis=0)
        self.sd = np.maximum(X.std(axis=0), 1e-6)
        X = (X - self.mu) / self.sd
        if ridge is None:                 # choose on held-out cascades
            ids = np.unique(g)
            hold = np.isin(g, rng.permutation(ids)[:max(len(ids) // 5, 1)])
            curve = {}
            for lam in RIDGE_GRID:
                b = self._newton(X[~hold], y[~hold], w[~hold], lam)
                curve[lam] = self._loss(X[hold], y[hold], w[hold], b)
                log(f"      ridge={lam:<8g} held-out loss={curve[lam]:.2f}")
            ridge = min(curve, key=curve.get)
            self.ridge_curve = {str(k): v for k, v in curve.items()}
        self.ridge = ridge
        self.coef = self._newton(X, y, w, ridge)
        self.rows = int(len(y))
        return self

    def predict(self, c):
        X = (self.features(c) - self.mu) / self.sd
        z = self.coef[0] + X.astype(np.float64) @ self.coef[1:]
        p = 1.0 / (1.0 + np.exp(-z))
        p[self.data.c_root[c]] = 1.0
        return p

    def describe(self):
        out = {'ridge': self.ridge, 'training_rows': self.rows,
               'intercept': float(self.coef[0]),
               'standardised_coefficients': {
                   FEATURES[j]: float(self.coef[1 + k])
                   for k, j in enumerate(self.cols)}}
        if self.learned:
            extra = self.coef[1 + len(self.cols):]
            out['learned_resonance_weights'] = {
                'count': int(len(extra)), 'mean': float(extra.mean()),
                'std': float(extra.std())}
            out['ridge_curve'] = getattr(self, 'ridge_curve', None)
        return out


def fit_logits(data, cascades, cw, n_neg, seed, log, suffix='', which=None):
    fitted = []
    for li, (name, cols, learned) in enumerate(LOGIT_MODELS):
        if which is not None and li not in which:
            continue
        t0 = time.time()
        m = Logit(data, cols, learned, cw).fit(
            cascades, n_neg, cs._stream(seed, 40, li, len(cascades)), log,
            ridge=None if learned else 1e-3)
        log(f"    fitted {name}{suffix}: {m.rows} rows, ridge={m.ridge:g} "
            f"({time.time() - t0:.0f}s)")
        fitted.append((name + suffix, m))
    return fitted


# ====================================================================
# Parts
# ====================================================================

def part_states(data, calib, evalc, feed_cfg, a, log):
    log("Part A: state ablation")
    out, models = {'variants': {}}, []
    for name, override in STATE_VARIANTS:
        start = {**feed_cfg, **override}
        cfg, loss, hist = cs.tune_snem(
            data, calib, a.calib_sims, a.steps, a.seed, log, use_feed=True,
            start=start, only=VARIANT_RETUNE)
        # effective infectious time and R0 on a few evaluation cascades
        runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
        runner.configure(**cfg)
        r0, ybar, ycv = [], [], []
        for c in evalc[:40]:
            runner.probs(c, cs._stream(a.seed, 7, int(c)), 1, 1)
            y = runner.model.infectious_time()
            pi = runner.model.feed_share
            r0.append(runner.model.compute_R0_exact())
            mean = float(pi @ y)
            ybar.append(mean)
            ycv.append(float(np.sqrt(pi @ (y - mean) ** 2) / mean))
        out['variants'][name] = {
            'override': override, 'config': cfg, 'calibration_log_loss': loss,
            'calibration_history': hist, 'R0_mean': float(np.mean(r0)),
            'infectious_time_feed_weighted_mean': float(np.mean(ybar)),
            'infectious_time_coefficient_of_variation': float(np.mean(ycv))}
        log(f"    -> {name}: {cfg}  calib log-loss={loss:.3f}  "
            f"R0={np.mean(r0):.3f}  y_bar={np.mean(ybar):.2f}")
        models.append((name, snem_fn(data, cfg, a.n_sims, a.steps), True))
    pc = run_models(data, evalc, models, a.seed, 300, log)
    boot_idx = cs._stream(a.seed, 3).integers(
        0, len(evalc), size=(a.n_boot, len(evalc)))
    out['summary'] = summarise(pc, boot_idx, {'seven': STATE_VARIANTS[0][0]})
    return out, pc[STATE_VARIANTS[0][0]]


def part_learned(data, calib, calib_all, evalc, feed_cfg, feed_pc, a, log):
    log("Part B: learned baselines")
    cw = feed_cfg['community_weight']
    fitted = fit_logits(data, calib, cw, a.logit_neg, a.seed, log)
    if a.logit_pool > len(calib):
        pool = cs._stream(a.seed, 5).permutation(calib_all)[:a.logit_pool]
        fitted += fit_logits(
            data, pool, cw, a.logit_pool_neg, a.seed, log,
            suffix=f' [trained on {len(pool)} cascades]', which=[2, 3])
    models = [(name, (lambda c, rng, m=m: m.predict(c)), True)
              for name, m in fitted]
    models += [
        (BLIND, snem_fn(data, {**feed_cfg, 'alpha': 0.0}, a.n_sims, a.steps),
         True),
        ('Subreddit activity only (ranking)', sub_activity_fn(data), False),
    ]
    pc = run_models(data, evalc, models, a.seed, 400, log)
    if feed_pc is None:
        feed_pc = run_models(
            data, evalc, [(FEED, snem_fn(data, feed_cfg, a.n_sims, a.steps),
                           True)], a.seed, 300, log)[FEED]
    pc = {FEED: feed_pc, **pc}
    boot_idx = cs._stream(a.seed, 3).integers(
        0, len(evalc), size=(a.n_boot, len(evalc)))
    refs = {'feed': FEED, 'logit_all': LOGIT_MODELS[2][0],
            'logit_activity': LOGIT_MODELS[0][0]}
    return {'models': {name: m.describe() for name, m in fitted},
            'features': FEATURES,
            'summary': summarise(pc, boot_idx, refs)}


def part_seeds(data, calib_all, eval_all, a, log):
    log("Part C: repeated calibration")
    out = {}
    for s in a.seeds:
        t0 = time.time()
        calib = cs._stream(s, 0).permutation(calib_all)[:a.n_calib]
        evalc = cs._stream(s, 1).permutation(eval_all)[:a.n_eval]
        log(f"  seed {s}: calibrating IC")
        ic_p, _ = cs.tune_ic(data, calib, a.calib_sims, s, log)
        log(f"  seed {s}: calibrating S-NEM + feed from the start settings")
        cfg, loss, hist = cs.tune_snem(
            data, calib, a.calib_sims, a.steps, s, log, use_feed=True,
            only=[k for k in cs.SNEM_GRID if k != 'sub_persona'])
        sizes = np.array([len(data.actual[c]) for c in calib])
        models = [
            ('Seed only', lambda c, rng: cs._onehot(data.n, data.c_root[c]),
             True),
            ('Constant size (calibration median)',
             const_size_fn(data, float(np.median(sizes))), 'size'),
            ('IC, calibrated',
             lambda c, rng: cs.ic_probs(data.out, data.c_root[c], ic_p,
                                        a.n_sims, rng), True),
            (FEED, snem_fn(data, cfg, a.n_sims, a.steps), True),
            (BLIND, snem_fn(data, {**cfg, 'alpha': 0.0}, a.n_sims, a.steps),
             True),
            ('Subreddit activity only (ranking)', sub_activity_fn(data),
             False),
        ]
        pc = run_models(data, evalc, models, s, 500, log)
        boot_idx = cs._stream(s, 3).integers(
            0, len(evalc), size=(a.n_boot, len(evalc)))
        out[str(s)] = {
            'ic_p': ic_p, 'config': cfg, 'calibration_log_loss': loss,
            'configurations_tried': len(hist),
            'summary': summarise(pc, boot_idx,
                                 {'ic': 'IC, calibrated', 'blind': BLIND}),
            'seconds': time.time() - t0}
        log(f"  seed {s}: {cfg}  ({time.time() - t0:.0f}s)")
    return out


def part_full(data, calib, eval_all, params, a, log):
    log("Part D: every evaluation cascade")
    feed_cfg = params['snem_feed']['config']
    evalc = eval_all if a.full_eval <= 0 else eval_all[:a.full_eval]
    sizes = np.array([len(data.actual[c]) for c in calib])
    cw = feed_cfg['community_weight']
    logit = fit_logits(data, calib, cw, a.logit_neg, a.seed, log, which=[2])[0]
    models = [
        ('Seed only', lambda c, rng: cs._onehot(data.n, data.c_root[c]), True),
        ('Constant size (calibration median)',
         const_size_fn(data, float(np.median(sizes))), 'size'),
        (f"IC (p={params['ic_p']}, calibrated)",
         lambda c, rng: cs.ic_probs(data.out, data.c_root[c], params['ic_p'],
                                    a.n_sims, rng), True),
        (FEED, snem_fn(data, feed_cfg, a.n_sims, a.steps), True),
        (BLIND, snem_fn(data, {**feed_cfg, 'alpha': 0.0}, a.n_sims, a.steps),
         True),
        (logit[0], lambda c, rng: logit[1].predict(c), True),
        ('Content similarity only (ranking)',
         lambda c, rng: data.emb @ data.meme(c, cw), False),
        ('Subreddit activity only (ranking)', sub_activity_fn(data), False),
    ]
    pc = run_models(data, evalc, models, a.seed, 600, log)
    boot_idx = cs._stream(a.seed, 3).integers(
        0, len(evalc), size=(a.n_boot, len(evalc)))
    sizes_eval = np.array([len(data.actual[c]) for c in evalc])
    return {'cascades': int(len(evalc)),
            'mean_size': float(sizes_eval.mean()),
            'median_size': float(np.median(sizes_eval)),
            'summary': summarise(pc, boot_idx, {
                'ic': models[2][0], 'blind': BLIND, 'logit_all': logit[0]})}


# ====================================================================
# Output
# ====================================================================

def _ci(d, nd=3):
    if d is None:
        return 'n/a'
    return f"{d['mean']:.{nd}f} [{d['ci95'][0]:.{nd}f}, {d['ci95'][1]:.{nd}f}]"


def _table(summary, L, diff_tags=()):
    L += ["| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 | Mean pred. size |",
          "|---|---|---|---|---|---|---|"]
    for name, r in summary.items():
        L.append(f"| {name} | {_ci(r.get('abs_err'), 2)} | "
                 f"{_ci(r.get('log_loss'), 2)} | {_ci(r.get('auc'))} | "
                 f"{_ci(r.get('ap'), 4)} | {_ci(r.get('recall_at_k'))} | "
                 + (f"{r['pred_size']['mean']:.2f}" if r.get('pred_size')
                    else 'n/a') + " |")
    for tag, title in diff_tags:
        rows = [(n, r) for n, r in summary.items()
                if any(k.endswith(f'_minus_{tag}') for k in r)]
        if not rows:
            continue
        L += ["", f"Paired difference to {title}:", "",
              "| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |",
              "|---|---|---|---|---|---|"]
        for n, r in rows:
            L.append(f"| {n} | {_ci(r.get(f'abs_err_minus_{tag}'), 2)} | "
                     f"{_ci(r.get(f'log_loss_minus_{tag}'), 2)} | "
                     f"{_ci(r.get(f'auc_minus_{tag}'))} | "
                     f"{_ci(r.get(f'ap_minus_{tag}'), 4)} | "
                     f"{_ci(r.get(f'recall_at_k_minus_{tag}'))} |")
    L.append("")


def write_markdown(payload, path):
    L = ["# Robustness suite for the calibrated cascade benchmark", "",
         f"**Generated:** {payload['timestamp']}  ",
         "**Intervals:** bootstrap 95% over evaluation cascades", ""]
    if 'states' in payload:
        p = payload['states']
        L += ["## A. State ablation", "",
              "| Variant | Calibrated (feed rate, alpha, theta) | Calibration log-loss | R0 | Infectious time (mean, CV) |",
              "|---|---|---|---|---|"]
        for name, v in p['variants'].items():
            c = v['config']
            L.append(f"| {name} | {c['beta_feed']}, {c['alpha']}, {c['theta']} | "
                     f"{v['calibration_log_loss']:.3f} | {v['R0_mean']:.3f} | "
                     f"{v['infectious_time_feed_weighted_mean']:.2f}, "
                     f"{v['infectious_time_coefficient_of_variation']:.3f} |")
        L.append("")
        _table(p['summary'], L, [('seven', 'the seven-state model')])
    if 'learned' in payload:
        p = payload['learned']
        L += ["## B. Learned baselines", ""]
        _table(p['summary'], L, [('feed', 'calibrated S-NEM + feed'),
                                 ('logit_activity', 'the logistic model without content'),
                                 ('logit_all', 'the logistic model with all features')])
        L += ["Standardised coefficients:", ""]
        for name, m in p['models'].items():
            L.append(f"- {name}: " + ', '.join(
                f"{k} {v:+.3f}" for k, v in m['standardised_coefficients'].items())
                + f" (ridge {m['ridge']:g}, {m['training_rows']} rows)")
        L.append("")
    if 'seeds' in payload:
        L += ["## C. Repeated calibration", "",
              "| Seed | IC p | Calibrated S-NEM + feed settings |", "|---|---|---|"]
        for s, v in payload['seeds'].items():
            L.append(f"| {s} | {v['ic_p']} | {v['config']} |")
        L.append("")
        for s, v in payload['seeds'].items():
            L += [f"### Seed {s}", ""]
            _table(v['summary'], L, [('ic', 'calibrated IC'),
                                     ('blind', 'the model without content resonance')])
    if 'full' in payload:
        p = payload['full']
        L += [f"## D. All {p['cascades']} evaluation cascades", "",
              f"Actual size in graph: mean {p['mean_size']:.2f}, "
              f"median {p['median_size']:.0f}.", ""]
        _table(p['summary'], L, [('ic', 'calibrated IC'),
                                 ('blind', 'the model without content resonance'),
                                 ('logit_all', 'the logistic model with all features')])
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--bundle-dir',
                    default=os.path.join(_ROOT, 'datasets', 'bundle'))
    ap.add_argument('--params', default=os.path.join(
        _ROOT, 'results', 'calibrated_cascade_results.params.json'))
    ap.add_argument('--parts', default='A,B,C,D')
    ap.add_argument('--seeds', default='1,2,3')
    ap.add_argument('--seed', type=int, default=42,
                    help="seed of the main benchmark (parts A, B, D)")
    ap.add_argument('--n-eval', type=int, default=2000)
    ap.add_argument('--n-calib', type=int, default=400)
    ap.add_argument('--n-sims', type=int, default=60)
    ap.add_argument('--calib-sims', type=int, default=30)
    ap.add_argument('--steps', type=int, default=150)
    ap.add_argument('--n-boot', type=int, default=2000)
    ap.add_argument('--full-eval', type=int, default=0,
                    help="part D: number of evaluation cascades (0 = all)")
    ap.add_argument('--logit-neg', type=int, default=2000,
                    help="sampled non-participants per training cascade")
    ap.add_argument('--logit-pool', type=int, default=4000,
                    help="larger training set for the last two logistic "
                         "models (0 = skip)")
    ap.add_argument('--logit-pool-neg', type=int, default=500)
    ap.add_argument('--output', default=os.path.join(
        _ROOT, 'results', 'robustness_suite.json'))
    a = ap.parse_args()
    a.seeds = [int(x) for x in a.seeds.split(',') if x]
    parts = {x.strip().upper() for x in a.parts.split(',')}

    def log(msg):
        print(msg, flush=True)

    t0 = time.time()
    loaded = json.load(open(a.params))
    params = loaded.get('params', loaded)
    feed_cfg = params['snem_feed']['config']
    data = cs.Bundle(a.bundle_dir)
    is_calib = data.c_t0 < cs.SPLIT_UTC
    calib_all, eval_all = np.where(is_calib)[0], np.where(~is_calib)[0]
    calib = cs._stream(a.seed, 0).permutation(calib_all)[:a.n_calib]
    evalc = cs._stream(a.seed, 1).permutation(eval_all)[:a.n_eval]
    log(f"Graph {data.n} users; calibration pool {len(calib_all)} (using "
        f"{len(calib)}), evaluation pool {len(eval_all)} (using {len(evalc)})")

    payload = {'config': {k: v for k, v in vars(a).items()},
               'feed_config': feed_cfg}

    def save():
        payload['timestamp'] = time.strftime('%Y-%m-%d %H:%M:%S')
        payload['runtime_seconds'] = time.time() - t0
        os.makedirs(os.path.dirname(a.output), exist_ok=True)
        with open(a.output, 'w') as f:
            json.dump(payload, f, indent=2)
        write_markdown(payload, os.path.splitext(a.output)[0] + '.md')

    feed_pc = None
    if 'A' in parts:
        payload['states'], feed_pc = part_states(data, calib, evalc, feed_cfg,
                                                 a, log)
        save()
    if 'B' in parts:
        payload['learned'] = part_learned(data, calib, calib_all, evalc,
                                          feed_cfg, feed_pc, a, log)
        save()
    if 'C' in parts:
        payload['seeds'] = part_seeds(data, calib_all, eval_all, a, log)
        save()
    if 'D' in parts:
        payload['full'] = part_full(data, calib, eval_all, params, a, log)
        save()
    log(f"Done in {(time.time() - t0) / 60:.1f} min -> {a.output}")


if __name__ == "__main__":
    main()
