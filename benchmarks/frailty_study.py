"""Volume recalibration: beta_feed scale x gamma frailty, chosen on size CRPS.

Allocation parameters (alpha, theta, community weight, audience power) stay at their
log-loss calibration.  Only the volume of exposure is re-chosen: beta_feed multiplied
by `scale` and a cascade-level gamma virality multiplier of shape k (0 = off).
Phase 1 (calibration cascades): CRPS of the size distribution on a grid.
Phase 2 (evaluation cascades): the baseline, the CRPS-best setting and, for the
reference, every grid point's evaluation CRPS and ranking/log-loss metrics.

    python benchmarks/frailty_study.py --bundle-dir <dir> --params <json> --output <json>
"""
import argparse, itertools, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calibrate_snem as cs
from analyze_size_distribution import crps_ens


def run_set(runner, data, cascades, seed, n_sims, steps, full):
    S, rows = [], []
    for c in cascades:
        rng = cs._stream(seed, 91, int(c))
        p = runner.probs(c, rng, n_sims, steps)
        S.append(np.array(runner.model.last_sizes, float))
        if full:
            rows.append(cs.score(p, data.c_root[c], data.actual[c],
                                 cs._stream(seed, 92, int(c)), True,
                                 n_all=data.n_participants_all[c],
                                 n_comments=data.n_comments[c]))
    return np.array(S), rows


def size_scores(S, y, ref):
    crps = np.array([crps_ens(S[i], y[i]) for i in range(len(y))])
    lo, hi = np.percentile(S, 10, axis=1), np.percentile(S, 90, axis=1)
    return {'crps': float(crps.mean()),
            'crps_marginal': float(np.mean([crps_ens(ref, v) for v in y])),
            'coverage80': float(((y >= lo) & (y <= hi)).mean()),
            'mae_median': float(np.abs(np.median(S, 1) - y).mean()),
            'mean_pred': float(S.mean()), 'mean_actual': float(y.mean()),
            'p_size1_pred': float((S == 1).mean()), 'p_size1_actual': float((y == 1).mean()),
            'p_ge10_pred': float((S >= 10).mean()), 'p_ge10_actual': float((y >= 10).mean()),
            'sd_of_cascade_means_pred': float(S.mean(1).std()), 'sd_actual': float(y.std())}, crps


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True); ap.add_argument('--params', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--n-calib', type=int, default=400); ap.add_argument('--n-eval', type=int, default=2000)
    ap.add_argument('--n-sims', type=int, default=60); ap.add_argument('--steps', type=int, default=150)
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--scales', default='1'); ap.add_argument('--boosts', default='1,3,6,10,16'); ap.add_argument('--shapes', default='0,0.5,1,2')
    a = ap.parse_args()
    data = cs.Bundle(a.bundle_dir)
    cfg = json.load(open(a.params))['snem_feed']['config']
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    is_cal = data.c_t0 < cs.SPLIT_UTC
    calib = cs._stream(a.seed, 0).permutation(np.where(is_cal)[0])[:a.n_calib]
    evalc = cs._stream(a.seed, 1).permutation(np.where(~is_cal)[0])[:a.n_eval]
    ycal = np.array([len(data.actual[c]) for c in calib], float)
    yev = np.array([len(data.actual[c]) for c in evalc], float)
    ref = np.sort(ycal)
    out = {'cfg': cfg, 'phase1': {}, 'phase2': {}}
    t0 = time.time()
    for sc, bo, k in itertools.product([float(x) for x in a.scales.split(',')], [float(x) for x in a.boosts.split(',')],
                                       [float(x) for x in a.shapes.split(',')]):
        runner.configure(**{**cfg, 'beta_feed': cfg['beta_feed'] * sc})
        runner.model.frailty_shape = k
        runner.model.seed_boost = bo
        S, _ = run_set(runner, data, calib, a.seed, a.n_sims, a.steps, False)
        sc_, _ = size_scores(S, ycal, ref)
        out['phase1'][f'{sc}|{bo}|{k}'] = sc_
        print(f'[calib] scale={sc} boost={bo} k={k}: CRPS {sc_["crps"]:.4f} (marg {sc_["crps_marginal"]:.4f}) '
              f'mean {sc_["mean_pred"]:.2f}/{sc_["mean_actual"]:.2f} size1 {sc_["p_size1_pred"]:.2f}/{sc_["p_size1_actual"]:.2f} '
              f'>=10 {sc_["p_ge10_pred"]:.3f}/{sc_["p_ge10_actual"]:.3f} ({time.time()-t0:.0f}s)', flush=True)
        json.dump(out, open(a.output, 'w'))
    best = min(out['phase1'], key=lambda k: out['phase1'][k]['crps'])
    out['best'] = best
    print('best on calibration:', best, flush=True)
    for key in ['1.0|1.0|0.0', best]:
        sc, bo, k = [float(x) for x in key.split('|')]
        runner.configure(**{**cfg, 'beta_feed': cfg['beta_feed'] * sc})
        runner.model.frailty_shape = k
        runner.model.seed_boost = bo
        S, rows = run_set(runner, data, evalc, a.seed, a.n_sims, a.steps, True)
        sc_, per = size_scores(S, yev, ref)
        keys = ['log_loss', 'auc', 'ap', 'recall_at_k', 'abs_err', 'f1']
        sc_['metrics'] = {m: float(np.nanmean([r[m] for r in rows])) for m in keys}
        sc_['crps_per_cascade'] = per.tolist()
        sc_['auc_per_cascade'] = [r['auc'] for r in rows]
        sc_['logloss_per_cascade'] = [r['log_loss'] for r in rows]
        out['phase2'][key] = sc_
        print(f'[eval] {key}: CRPS {sc_["crps"]:.4f} (marg {sc_["crps_marginal"]:.4f}) cov80 {sc_["coverage80"]:.3f} '
              f'size1 {sc_["p_size1_pred"]:.2f}/{sc_["p_size1_actual"]:.2f} >=10 {sc_["p_ge10_pred"]:.3f}/{sc_["p_ge10_actual"]:.3f} '
              f'metrics {sc_["metrics"]}', flush=True)
        json.dump(out, open(a.output, 'w'))
    print('done', time.time() - t0)


if __name__ == '__main__':
    main()
