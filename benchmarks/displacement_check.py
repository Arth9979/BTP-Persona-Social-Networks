"""Check of the displacement formula for blocking (feed-only, first order).

With feed shares renormalised over the unblocked audience, a blocked set B with feed share s = sum_B pi_i and baseline join
mass g_B = sum_B p_i (p_i = baseline probability that user i joins) changes the expected cascade size by
    Delta = (g_B - s * G) / (1 - s),     G = E[size] - 1,
to first order (all joins treated as one feed generation).  Delta > 0 iff the blocked set carries a larger share of the join
mass than of the exposure mass.  This script compares the formula with the simulated reduction.

    python benchmarks/displacement_check.py --bundle-dir <dir> --params <json> --output <json>
"""
import argparse, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calibrate_snem as cs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True); ap.add_argument('--params', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--n-casc', type=int, default=150); ap.add_argument('--n-sims', type=int, default=60)
    ap.add_argument('--k', type=int, default=3000); ap.add_argument('--seed', type=int, default=42)
    a = ap.parse_args()
    data = cs.Bundle(a.bundle_dir)
    base = json.load(open(a.params))['snem_feed']['config']
    cfg = {**base, 'beta_feed': base['beta_feed'] * 0.2, 'theta': 0.9, 'alpha': 10.0, 'community_weight': 0.1}
    is_cal = data.c_t0 < cs.SPLIT_UTC
    evalc = cs._stream(a.seed, 1).permutation(np.where(~is_cal)[0])[:a.n_casc]
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    runner.configure(**cfg); runner.model.seed_boost = 16.0
    rng = np.random.default_rng(3)
    rows = {s: [] for s in ('random', 'subreddit_activity', 'feed_share')}
    for c in evalc:
        root = int(data.c_root[c]); sub = data.c_sub[c]
        runner.blocked = None
        p0 = runner.probs(c, cs._stream(a.seed, 55, int(c)), a.n_sims, 150)
        pj = runner.last_p_active.copy()
        size0 = float(np.mean(runner.model.last_sizes)); share = runner.model.feed_share.copy()
        act = data.user_sub[:, sub] if sub >= 0 else np.asarray(data.user_sub).sum(1)
        sc = {'random': rng.random(data.n), 'subreddit_activity': act + 1e-6 * rng.random(data.n),
              'feed_share': share + 1e-12 * rng.random(data.n)}
        for st, v in sc.items():
            v = v.astype(float); v[root] = -np.inf
            blk = np.zeros(data.n, bool); blk[np.argsort(-v)[:a.k]] = True
            s = float(share[blk].sum()); gB = float(pj[blk].sum()); G = size0 - 1.0
            pred = (gB - s * G) / (1 - s)
            runner.blocked = blk
            runner.probs(c, cs._stream(a.seed, 55, int(c)), a.n_sims, 150)
            rows[st].append((size0 - float(np.mean(runner.model.last_sizes)), pred, s, gB, G))
        runner.blocked = None
    out = {}
    for st, r in rows.items():
        r = np.array(r)
        out[st] = {'mean_observed': float(r[:, 0].mean()), 'mean_predicted': float(r[:, 1].mean()),
                   'corr': float(np.corrcoef(r[:, 0], r[:, 1])[0, 1]), 'mean_exposure_share': float(r[:, 2].mean()),
                   'mean_join_mass_share': float((r[:, 3] / r[:, 4].clip(1e-9)).mean())}
        print(st, {k: round(v, 3) for k, v in out[st].items()}, flush=True)
    json.dump(out, open(a.output, 'w'), indent=1)


if __name__ == '__main__':
    main()
