"""
Fair Cascade Benchmark
======================
Cascade prediction with every model evaluated under identical conditions.
Supersedes the cascade section of run_v3_benchmarks.py, which is kept only
to reproduce the earlier numbers.

What is different from run_v3_benchmarks.py:

  1. One graph for all models.  Previously S-NEM ran on a sub-network built
     from the true cascade participants and their neighbours, while IC/LT
     ran on the full network.  Here every model runs on the same graph: the
     training-period reply network restricted to users with a persona
     embedding.  No test-set information is used to build it.
  2. Explicit edge direction.  network[u] lists the users u replied to.
     --direction reply  (default): content spreads from a user to the users
                        who reply to them (beta_ij of main.tex; this is how a
                        reply cascade actually grows).
     --direction legacy: content spreads from u to the users u replied to
                        (the orientation the earlier benchmarks used).
  3. Trivial baselines.  "Seed only" predicts just the root author;
     "Seed + 1 hop" adds everyone the root can directly expose.  A model
     only shows skill if it beats these.
  4. Calibrated IC.  Besides the legacy p = 0.1, the IC edge probability is
     tuned on a disjoint set of calibration cascades.
  5. Per-cascade content vector.  S-NEM is run once with the fixed topic
     vector used before, and once with the embedding of each cascade's own
     root comment.
  6. Same target for everyone.  Size = number of distinct participants that
     are in the graph (previously the comment count was compared with a
     predicted user count).
  7. Reproducibility and uncertainty.  Every (model, cascade) pair has its
     own seeded random stream; all metrics carry bootstrap 95% intervals,
     and differences to "Seed only" are bootstrapped pairwise.

Usage (from anywhere):
    python benchmarks/run_fair_cascade_benchmark.py
    python benchmarks/run_fair_cascade_benchmark.py --quick
    python benchmarks/run_fair_cascade_benchmark.py --direction legacy
"""

import os
import sys
import json
import time
import argparse
from datetime import datetime

import numpy as np
import scipy.sparse as sp

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
sys.path.insert(0, _HERE)
sys.path.insert(0, os.path.join(_ROOT, 'core'))

from simulate_semantic_epidemic_v3 import SNEM7State  # noqa: E402

# Same S-NEM settings as the cascade section of run_v3_benchmarks.py
# (meme_mutation_rate is omitted: it has no effect on the dynamics).
SNEM_PARAMS = dict(
    beta_0=0.003, alpha=5.0, theta=0.3, lambda_h=0.3,
    psi_floor=0.15, receiver_exponent=0.5,
    lambda_h_neg=0.15, topic_influence_weight=0.3,
)
IC_LEGACY_P = 0.1
LT_THRESHOLD = 0.15
IC_P_GRID = [0.0005, 0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2]
BASELINE_STEPS = 10          # as in the earlier IC / LT baselines
SEED_ONLY = 'Seed only'


# ====================================================================
# Common graph
# ====================================================================

class CommonGraph:
    """The one graph every model runs on.

    out[s] (CSR row s) holds the nodes that s can expose, with the number
    of observed replies as multiplicity; inc = out.T gives, per node, the
    nodes that can expose it.
    """

    def __init__(self, network, embeddings, direction='reply'):
        if direction not in ('reply', 'legacy'):
            raise ValueError("direction must be 'reply' or 'legacy'")
        self.direction = direction

        present = set(network.keys())
        for nbrs in network.values():
            present.update(nbrs)
        self.nodes = sorted(u for u in present if u in embeddings)
        self.idx = {u: i for i, u in enumerate(self.nodes)}
        n = self.n = len(self.nodes)

        self.adj = {u: [v for v in network.get(u, []) if v in self.idx]
                    for u in self.nodes}

        us, vs = [], []
        for u, nbrs in self.adj.items():
            i = self.idx[u]
            for v in nbrs:
                us.append(i)
                vs.append(self.idx[v])
        us = np.asarray(us, dtype=np.int64)
        vs = np.asarray(vs, dtype=np.int64)
        src, dst = (us, vs) if direction == 'legacy' else (vs, us)

        # duplicate (src, dst) pairs are summed -> reply multiplicity
        self.out = sp.csr_matrix(
            (np.ones(len(src)), (src, dst)), shape=(n, n))
        self.inc = self.out.T.tocsr()
        self.in_weight = np.asarray(self.inc.sum(axis=1)).ravel()
        self.n_edges = int(self.out.nnz)

    def make_snem(self, embeddings, meme_vector):
        emb = {u: embeddings[u] for u in self.nodes}
        model = SNEM7State(
            self.adj, emb, meme_vector,
            neighbors_are='targets' if self.direction == 'legacy' else 'sources',
            verbose=False, **SNEM_PARAMS,
        )
        # Guard: S-NEM must see exactly the edges the baselines see.
        assert model.users == self.nodes
        # Compared structurally: in the legacy orientation a rate can be
        # exactly 0 (a user who never replied has zero influence score).
        B = model.B
        pattern = sp.csr_matrix(
            (np.ones(B.nnz, dtype=bool), B.indices, B.indptr), shape=B.shape)
        same = (pattern != self.inc.astype(bool)).nnz == 0
        assert same, "S-NEM transmission matrix and baseline graph differ"
        return model


# ====================================================================
# Models.  Each returns p[i] = estimated probability that node i joins.
# ====================================================================

def seed_only(g, seed, **_):
    p = np.zeros(g.n)
    p[seed] = 1.0
    return p


def seed_plus_one_hop(g, seed, **_):
    p = np.zeros(g.n)
    p[g.out[seed].indices] = 1.0
    p[seed] = 1.0
    return p


def independent_cascade(g, seed, rng, prob, n_sims, steps=BASELINE_STEPS):
    """Each reply from an active node is an independent chance `prob`."""
    counts = np.zeros(g.n)
    for _ in range(n_sims):
        active = np.zeros(g.n, dtype=bool)
        active[seed] = True
        frontier = np.array([seed])
        for _ in range(steps):
            rows = g.out[frontier]
            if rows.nnz == 0:
                break
            p_edge = 1.0 - (1.0 - prob) ** rows.data
            hit = rows.indices[rng.random(rows.nnz) < p_edge]
            new = np.unique(hit[~active[hit]])
            if new.size == 0:
                break
            active[new] = True
            frontier = new
        counts += active
    return counts / n_sims


def linear_threshold(g, seed, threshold=LT_THRESHOLD, steps=BASELINE_STEPS, **_):
    """Deterministic: a node activates once the active share of the nodes
    that can expose it reaches `threshold`."""
    active = np.zeros(g.n, dtype=bool)
    active[seed] = True
    denom = np.maximum(g.in_weight, 1.0)
    for _ in range(steps):
        frac = (g.inc @ active.astype(np.float64)) / denom
        new = (frac >= threshold) & ~active & (g.in_weight > 0)
        if not new.any():
            break
        active |= new
    return active.astype(np.float64)


def snem_probs(g, model, seed, rng, n_sims, steps):
    res = model.run_monte_carlo(g.nodes[seed], steps=steps, n_sims=n_sims,
                                return_probs=True, rng=rng)
    p = np.zeros(g.n)
    for u, v in res.items():
        p[g.idx[u]] = v
    return p


# ====================================================================
# Metrics
# ====================================================================

def score(p, actual_idx):
    """Per-cascade scores for a probability vector."""
    pred = p >= 0.5
    truth = np.zeros(p.shape[0], dtype=bool)
    truth[actual_idx] = True
    tp = float(np.sum(pred & truth))
    n_pred, n_true = float(pred.sum()), float(truth.sum())
    precision = tp / n_pred if n_pred else 0.0
    recall = tp / n_true if n_true else 0.0
    f1 = (2 * precision * recall / (precision + recall)
          if precision + recall else 0.0)
    pred_size = float(p.sum())
    return {
        'pred_size': pred_size,
        'abs_err': abs(pred_size - n_true),
        'precision': precision,
        'recall': recall,
        'f1': f1,
    }


def bootstrap_mean(x, boot_idx):
    x = np.asarray(x, dtype=np.float64)
    means = x[boot_idx].mean(axis=1)
    lo, hi = np.percentile(means, [2.5, 97.5])
    return {'mean': float(x.mean()), 'ci95': [float(lo), float(hi)]}


def pearson(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if len(a) < 2 or a.std() == 0 or b.std() == 0:
        return None            # undefined for constant predictions
    return float(np.corrcoef(a, b)[0, 1])


# ====================================================================
# Benchmark
# ====================================================================

def _stream(base_seed, *key):
    return np.random.default_rng(np.random.SeedSequence([base_seed, *key]))


def run(network, embeddings, cascades, encode_fn, *,
        direction='reply', n_eval=150, n_calib=100, n_sims=30,
        calib_sims=10, steps=30, n_boot=2000, seed=42,
        fixed_topic='Game of Thrones lore and fan theories', log=print):
    """cascades: dicts with 'root_author', 'participants', 'text'."""
    t_start = time.time()
    g = CommonGraph(network, embeddings, direction)
    log(f"  Common graph ({direction}): {g.n} users, {g.n_edges} edges")

    # ---- cascade selection: fixed, disjoint evaluation / calibration ----
    valid = [c for c in cascades
             if c['root_author'] in g.idx and str(c.get('text', '')).strip()]
    order = _stream(seed, 0).permutation(len(valid))
    valid = [valid[i] for i in order]
    n_eval = min(n_eval, len(valid))
    if len(valid) - n_eval < min(10, n_calib):
        n_eval = int(round(0.7 * len(valid)))
    eval_set = valid[:n_eval]
    calib_set = valid[n_eval:n_eval + n_calib]
    if not eval_set or not calib_set:
        raise RuntimeError(
            f"Not enough usable cascades ({len(valid)}) for evaluation "
            "and calibration.")
    log(f"  Usable cascades: {len(valid)}  ->  {len(eval_set)} evaluation, "
        f"{len(calib_set)} calibration")

    def prepare(cs):
        seeds = [g.idx[c['root_author']] for c in cs]
        actual = [np.array(sorted({g.idx[u] for u in c['participants']
                                   if u in g.idx} | {s}))
                  for c, s in zip(cs, seeds)]
        return seeds, actual

    eval_seeds, eval_actual = prepare(eval_set)
    calib_seeds, calib_actual = prepare(calib_set)
    coverage = float(np.mean([
        len(a) / max(len(set(c['participants']) | {c['root_author']}), 1)
        for c, a in zip(eval_set, eval_actual)]))

    # ---- calibrate IC on the calibration cascades only ----
    log("  Calibrating IC edge probability...")
    calib_curve = {}
    for gi, p_edge in enumerate(IC_P_GRID):
        errs = [score(independent_cascade(g, s, _stream(seed, 1, gi, k),
                                          p_edge, calib_sims), a)['abs_err']
                for k, (s, a) in enumerate(zip(calib_seeds, calib_actual))]
        calib_curve[p_edge] = float(np.mean(errs))
        log(f"    p={p_edge:<7g} calibration MAE={calib_curve[p_edge]:.2f}")
    best_p = min(calib_curve, key=calib_curve.get)
    at_edge = best_p in (IC_P_GRID[0], IC_P_GRID[-1])
    log(f"    -> tuned p = {best_p}"
        + ("  (at the edge of the grid)" if at_edge else ""))

    # ---- S-NEM models ----
    log("  Encoding content vectors...")
    topic_vec = np.asarray(encode_fn([fixed_topic]))[0]
    root_vecs = np.asarray(encode_fn([c['text'] for c in eval_set]))
    snem_fixed = g.make_snem(embeddings, topic_vec)
    snem_content = g.make_snem(embeddings, topic_vec)

    def run_snem_content(g_, s, rng, k):
        snem_content.set_meme(root_vecs[k])
        return snem_probs(g_, snem_content, s, rng, n_sims, steps)

    models = [
        (SEED_ONLY, lambda g_, s, rng, k: seed_only(g_, s)),
        ('Seed + 1 hop', lambda g_, s, rng, k: seed_plus_one_hop(g_, s)),
        (f'IC (p={IC_LEGACY_P}, untuned)',
         lambda g_, s, rng, k: independent_cascade(g_, s, rng, IC_LEGACY_P, n_sims)),
        (f'IC (p={best_p}, tuned)',
         lambda g_, s, rng, k: independent_cascade(g_, s, rng, best_p, n_sims)),
        (f'LT (threshold={LT_THRESHOLD})',
         lambda g_, s, rng, k: linear_threshold(g_, s)),
        ('S-NEM v3 (fixed topic vector)',
         lambda g_, s, rng, k: snem_probs(g_, snem_fixed, s, rng, n_sims, steps)),
        ('S-NEM v3 (root-comment vector)', run_snem_content),
    ]

    # ---- evaluation ----
    per_cascade = {}
    for mi, (name, fn) in enumerate(models):
        t0 = time.time()
        rows = [score(fn(g, s, _stream(seed, 2, mi, k), k), a)
                for k, (s, a) in enumerate(zip(eval_seeds, eval_actual))]
        per_cascade[name] = {key: [r[key] for r in rows] for key in rows[0]}
        log(f"  {name}: MAE={np.mean(per_cascade[name]['abs_err']):.2f}  "
            f"F1={np.mean(per_cascade[name]['f1']):.4f}  "
            f"({time.time() - t0:.1f}s)")

    # ---- summaries with bootstrap intervals over cascades ----
    actual_sizes = [int(len(a)) for a in eval_actual]
    boot_idx = _stream(seed, 3).integers(
        0, len(eval_set), size=(n_boot, len(eval_set)))
    base = per_cascade[SEED_ONLY]
    summary = {}
    for name, pc in per_cascade.items():
        row = {
            'MAE': bootstrap_mean(pc['abs_err'], boot_idx),
            'F1': bootstrap_mean(pc['f1'], boot_idx),
            'Precision': bootstrap_mean(pc['precision'], boot_idx),
            'Recall': bootstrap_mean(pc['recall'], boot_idx),
            'Mean_predicted_size': float(np.mean(pc['pred_size'])),
            'Size_correlation': pearson(pc['pred_size'], actual_sizes),
        }
        if name != SEED_ONLY:
            row['F1_minus_seed_only'] = bootstrap_mean(
                np.subtract(pc['f1'], base['f1']), boot_idx)
            row['MAE_minus_seed_only'] = bootstrap_mean(
                np.subtract(pc['abs_err'], base['abs_err']), boot_idx)
        summary[name] = row

    return {
        'config': {
            'direction': direction, 'n_sims': n_sims, 'steps': steps,
            'calib_sims': calib_sims, 'n_boot': n_boot, 'seed': seed,
            'fixed_topic': fixed_topic, 'snem_params': SNEM_PARAMS,
            'ic_grid': IC_P_GRID, 'baseline_steps': BASELINE_STEPS,
        },
        'graph': {'users': g.n, 'edges': g.n_edges},
        'cascades': {
            'usable': len(valid), 'evaluation': len(eval_set),
            'calibration': len(calib_set),
            'mean_actual_size_in_graph': float(np.mean(actual_sizes)),
            'median_actual_size_in_graph': float(np.median(actual_sizes)),
            'mean_share_of_participants_in_graph': coverage,
        },
        'ic_calibration': {'curve_mae': {str(k): v for k, v in calib_curve.items()},
                           'tuned_p': best_p, 'at_grid_edge': at_edge},
        'summary': summary,
        'per_cascade': {'actual_size': actual_sizes, **per_cascade},
        'runtime_seconds': time.time() - t_start,
    }


# ====================================================================
# Data loading and reporting
# ====================================================================

def load_cascades(csv_path, min_size=5, limit=None):
    import pandas as pd
    from data_utils import extract_cascades

    df = pd.read_csv(csv_path, usecols=['id', 'parent_id', 'author', 'body'],
                     dtype=str, nrows=limit)
    cascades = extract_cascades(df, min_size=min_size)

    has_prefix = str(df.iloc[0]['id']).startswith('t1_')
    ids = df['id'].astype(str)
    if not has_prefix:
        ids = 't1_' + ids
    body = dict(zip(ids, df['body']))
    for c in cascades:
        text = body.get(c['root'])
        ok = isinstance(text, str) and text.strip() not in ('', '[deleted]',
                                                            '[removed]')
        c['text'] = text if ok else ''
    return cascades


def make_encoder(model_path):
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer(model_path, device='cpu')

    def encode(texts):
        return model.encode(list(texts), normalize_embeddings=True,
                            show_progress_bar=False, batch_size=64)
    return encode


def default_model_path():
    env = os.environ.get('SNEM_MODEL_PATH')
    if env:
        return env
    local = os.path.join(_ROOT, 'all-MiniLM-L6-v2')
    return local if os.path.isdir(local) else 'sentence-transformers/all-MiniLM-L6-v2'


def write_markdown(payload, path):
    r = payload
    c, cal = r['cascades'], r['ic_calibration']

    def ci(d, nd=2):
        return f"{d['mean']:.{nd}f} [{d['ci95'][0]:.{nd}f}, {d['ci95'][1]:.{nd}f}]"

    lines = [
        "# Fair Cascade Benchmark", "",
        f"**Generated:** {r['timestamp']}  ",
        f"**Direction:** {r['config']['direction']}  ",
        f"**Graph (shared by all models):** {r['graph']['users']} users, "
        f"{r['graph']['edges']} edges  ",
        f"**Cascades:** {c['evaluation']} evaluation, {c['calibration']} "
        f"calibration (disjoint), out of {c['usable']} usable  ",
        f"**Actual size (participants in graph):** mean "
        f"{c['mean_actual_size_in_graph']:.2f}, median "
        f"{c['median_actual_size_in_graph']:.1f}; on average "
        f"{100 * c['mean_share_of_participants_in_graph']:.1f}% of a "
        f"cascade's participants are in the graph  ",
        f"**Simulations per cascade:** {r['config']['n_sims']}; seed "
        f"{r['config']['seed']}; intervals are bootstrap 95% over cascades "
        f"({r['config']['n_boot']} resamples)", "",
        "| Method | MAE | F1 | Precision | Recall | Mean pred. size | Size corr. |",
        "|---|---|---|---|---|---|---|",
    ]
    for name, s in r['summary'].items():
        corr = 'n/a' if s['Size_correlation'] is None else f"{s['Size_correlation']:.3f}"
        lines.append(
            f"| {name} | {ci(s['MAE'])} | {ci(s['F1'], 3)} | "
            f"{ci(s['Precision'], 3)} | {ci(s['Recall'], 3)} | "
            f"{s['Mean_predicted_size']:.2f} | {corr} |")
    lines += ["", "## Difference to \"Seed only\" (paired bootstrap)", "",
              "A method beats the trivial baseline only if the F1 interval is "
              "entirely above 0 (or the MAE interval entirely below 0).", "",
              "| Method | F1 difference | MAE difference |", "|---|---|---|"]
    for name, s in r['summary'].items():
        if 'F1_minus_seed_only' in s:
            lines.append(f"| {name} | {ci(s['F1_minus_seed_only'], 3)} | "
                         f"{ci(s['MAE_minus_seed_only'])} |")
    lines += ["", "## IC calibration (calibration cascades only)", "",
              "| p | MAE |", "|---|---|"]
    lines += [f"| {p} | {m:.2f} |" for p, m in cal['curve_mae'].items()]
    lines += ["", f"Tuned p = {cal['tuned_p']}"
              + (" (at the edge of the search grid; widen IC_P_GRID)"
                 if cal['at_grid_edge'] else ""), ""]
    with open(path, 'w', encoding='utf-8') as f:
        f.write("\n".join(lines))


def main():
    ap = argparse.ArgumentParser(description="Fair cascade benchmark")
    ap.add_argument('--data-dir', default=os.path.join(_ROOT, 'datasets'))
    ap.add_argument('--model-path', default=default_model_path(),
                    help="sentence-transformer path or name "
                         "(or set SNEM_MODEL_PATH)")
    ap.add_argument('--direction', choices=['reply', 'legacy'], default='reply')
    ap.add_argument('--n-eval', type=int, default=150)
    ap.add_argument('--n-calib', type=int, default=100)
    ap.add_argument('--n-sims', type=int, default=30)
    ap.add_argument('--steps', type=int, default=30)
    ap.add_argument('--min-size', type=int, default=5)
    ap.add_argument('--limit', type=int, default=None,
                    help="read only the first N rows of the test CSV")
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--quick', action='store_true')
    ap.add_argument('--output', default=None,
                    help="JSON path (a .md report is written next to it)")
    args = ap.parse_args()

    if args.quick:
        args.n_eval, args.n_calib, args.n_sims = 40, 30, 10
        args.limit = args.limit or 500_000
    out = args.output or os.path.join(
        _HERE, f'fair_cascade_results_{args.direction}.json')

    print("=" * 70)
    print("FAIR CASCADE BENCHMARK")
    print("=" * 70)

    d = args.data_dir
    with open(os.path.join(d, 'fandom_reply_network.json')) as f:
        network = json.load(f)
    with open(os.path.join(d, 'fandom_user_embeddings_v2.json')) as f:
        embeddings = {k: np.asarray(v, dtype=np.float64)
                      for k, v in json.load(f).items()}
    print(f"  Network: {len(network)} users; embeddings: {len(embeddings)}")

    cascades = load_cascades(os.path.join(d, 'fandom_test_may2015.csv'),
                             min_size=args.min_size, limit=args.limit)
    encode_fn = make_encoder(args.model_path)

    payload = run(network, embeddings, cascades, encode_fn,
                  direction=args.direction, n_eval=args.n_eval,
                  n_calib=args.n_calib, n_sims=args.n_sims,
                  steps=args.steps, seed=args.seed)
    payload['timestamp'] = datetime.now().isoformat()

    with open(out, 'w') as f:
        json.dump(payload, f, indent=2)
    md = os.path.splitext(out)[0] + '.md'
    write_markdown(payload, md)
    print(f"\nResults: {out}\nReport:  {md}")
    print(f"Runtime: {payload['runtime_seconds'] / 60:.1f} min")


if __name__ == "__main__":
    main()
