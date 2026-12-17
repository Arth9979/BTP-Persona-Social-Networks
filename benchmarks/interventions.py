"""Interventions on the calibrated feed model (Reddit).

(1) Targeted immunisation: k users are blocked from the feed (no exposure) before the cascade; strategies choose them at random,
    by subreddit activity, by overall activity, by resonance with the post, or by feed share pi_i (the audience weight times resonance).
    Reported: expected cascade size after, the direct part (sum of the blocked users' own baseline join probability), and the
    indirect part (the rest, i.e. herd effect through onward spread).
(2) Down-ranking the post: the audience multiplier of the root post is scaled by a factor (1 = status quo).

    python benchmarks/interventions.py --bundle-dir <dir> --params <json> --output <json>
"""
import argparse, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calibrate_snem as cs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True); ap.add_argument('--params', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--n-casc', type=int, default=150); ap.add_argument('--n-sims', type=int, default=60)
    ap.add_argument('--steps', type=int, default=150); ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--ks', default='100,300,1000,3000')
    a = ap.parse_args()
    data = cs.Bundle(a.bundle_dir)
    base = json.load(open(a.params))['snem_feed']['config']
    cfg = {**base, 'beta_feed': base['beta_feed'] * 0.2, 'theta': 0.9, 'alpha': 10.0, 'community_weight': 0.1}
    ks = [int(k) for k in a.ks.split(',')]
    is_cal = data.c_t0 < cs.SPLIT_UTC
    evalc = cs._stream(a.seed, 1).permutation(np.where(~is_cal)[0])[:a.n_casc]
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    runner.configure(**cfg); runner.model.seed_boost = 16.0
    act_all = np.asarray(data.user_sub).sum(1)
    strategies = ['random', 'subreddit_activity', 'overall_activity', 'resonance', 'feed_share']
    res = {s: {k: {'size': [], 'direct': []} for k in ks} for s in strategies}
    base_size, boost_rows = [], {f: [] for f in (1.0, 0.5, 0.25, 0.1)}
    rng_pick = np.random.default_rng(3)
    t0 = time.time()
    for i, c in enumerate(evalc):
        seed_i = int(data.c_root[c]); s = data.c_sub[c]
        runner.blocked = None
        rs = lambda: cs._stream(a.seed, 55, int(c))
        p0 = runner.probs(c, rs(), a.n_sims, a.steps)
        pj = runner.last_p_active.copy()      # join (participation) probability; p0 is the exposure probability
        b = float(np.mean(runner.model.last_sizes)); base_size.append(b)
        sub_act = data.user_sub[:, s] if s >= 0 else act_all
        meme = data.meme(c, cfg['community_weight'])
        U = data.emb / np.linalg.norm(data.emb, axis=1, keepdims=True).clip(1e-9)
        cosv = U @ (meme / np.linalg.norm(meme).clip(1e-9))
        scores = {'random': rng_pick.random(data.n), 'subreddit_activity': sub_act + 1e-6 * rng_pick.random(data.n),
                  'overall_activity': act_all + 1e-6 * rng_pick.random(data.n), 'resonance': cosv,
                  'feed_share': runner.model.feed_share + 1e-12 * rng_pick.random(data.n)}
        for st in strategies:
            sc = scores[st].astype(float).copy(); sc[seed_i] = -np.inf
            order = np.argsort(-sc)
            for k in ks:
                blk = np.zeros(data.n, bool); blk[order[:k]] = True
                runner.blocked = blk
                runner.probs(c, rs(), a.n_sims, a.steps)
                res[st][k]['size'].append(float(np.mean(runner.model.last_sizes)))
                res[st][k]['direct'].append(float(pj[blk].sum()))
        runner.blocked = None
        for f in boost_rows:
            runner.model.seed_boost = 16.0 * f
            runner.probs(c, rs(), a.n_sims, a.steps)
            boost_rows[f].append(float(np.mean(runner.model.last_sizes)))
        runner.model.seed_boost = 16.0
        if i % 10 == 0:
            print(f'{i+1}/{len(evalc)} cascades ({time.time()-t0:.0f}s) baseline size so far {np.mean(base_size):.2f}', flush=True)
    B = np.array(base_size); out = {'n_cascades': len(evalc), 'baseline_mean_size': float(B.mean()), 'immunisation': {}, 'downrank': {}}
    brng = np.random.default_rng(0); idx = brng.integers(0, len(evalc), size=(2000, len(evalc)))
    for st in strategies:
        out['immunisation'][st] = {}
        for k in ks:
            sz = np.array(res[st][k]['size']); dr = np.array(res[st][k]['direct'])
            red = B - sz; ind = red - dr
            row = {}
            for nm, v in (('reduction', red), ('direct', dr), ('indirect', ind)):
                bs = v[idx].mean(1); row[nm] = [float(v.mean()), *np.percentile(bs, [2.5, 97.5]).tolist()]
            row['relative_reduction'] = float(red.sum() / B.sum())
            out['immunisation'][st][k] = row
            print(f'{st:20s} k={k:5d} reduction {row["reduction"][0]:.3f} [{row["reduction"][1]:.3f},{row["reduction"][2]:.3f}] '
                  f'direct {row["direct"][0]:.3f} indirect {row["indirect"][0]:+.3f}  rel {row["relative_reduction"]:.1%}', flush=True)
    for f, v in boost_rows.items():
        v = np.array(v); out['downrank'][str(f)] = {'mean_size': float(v.mean()), 'relative_to_baseline': float(v.sum() / B.sum())}
        print(f'root audience x{f}: mean size {v.mean():.3f} ({v.sum()/B.sum():.1%} of baseline)', flush=True)
    json.dump(out, open(a.output, 'w'), indent=1)


if __name__ == '__main__':
    main()
