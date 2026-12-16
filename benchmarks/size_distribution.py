"""Record the simulator's cascade-size distribution for every cascade.

For each calibration and evaluation cascade of the calibrated benchmark,
runs the calibrated S-NEM + feed model and saves the per-replicate cascade
sizes (users ever active) next to the actual size, so that point forecasts
(median, quantiles, recalibrated) and distributional scores (pinball, CRPS)
can be computed offline.

    python benchmarks/size_distribution.py --bundle-dir <dir> --params <json> --output <npz>
"""
import argparse, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calibrate_snem as cs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True)
    ap.add_argument('--params', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--n-calib', type=int, default=400)
    ap.add_argument('--n-eval', type=int, default=2000)
    ap.add_argument('--n-sims', type=int, default=60)
    ap.add_argument('--steps', type=int, default=150)
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--set', default='', help='override config, e.g. beta_0=0.01,alpha=5')
    a = ap.parse_args()
    data = cs.Bundle(a.bundle_dir)
    cfg = json.load(open(a.params))['snem_feed']['config']
    for kv in filter(None, a.set.split(',')):
        k, v = kv.split('=')
        cfg[k] = float(v)
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    runner.configure(**cfg)
    is_cal = data.c_t0 < cs.SPLIT_UTC
    calib = cs._stream(a.seed, 0).permutation(np.where(is_cal)[0])[:a.n_calib]
    evalc = cs._stream(a.seed, 1).permutation(np.where(~is_cal)[0])[:a.n_eval]
    rows = {'split': [], 'cascade': [], 'actual': [], 'sub': [], 'sizes': [], 'pred_mean': []}
    t0 = time.time()
    for name, idx in (('calib', calib), ('eval', evalc)):
        for k, c in enumerate(idx):
            p = runner.probs(c, cs._stream(a.seed, 91, int(c)), a.n_sims, a.steps)
            rows['split'].append(0 if name == 'calib' else 1)
            rows['cascade'].append(int(c))
            rows['actual'].append(len(data.actual[c]))
            rows['sub'].append(int(data.c_sub[c]))
            rows['sizes'].append(np.array(runner.model.last_sizes))
            rows['pred_mean'].append(float(runner.sizes_active[-1]))
            if k % 100 == 0:
                print(name, k, len(idx), f'{time.time()-t0:.0f}s', flush=True)
                np.savez(a.output, **{k_: np.array(v) for k_, v in rows.items()}, cfg=json.dumps(cfg))
    np.savez(a.output, **{k_: np.array(v) for k_, v in rows.items()}, cfg=json.dumps(cfg))
    print('done', time.time() - t0)


if __name__ == '__main__':
    main()
