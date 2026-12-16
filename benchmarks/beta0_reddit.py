"""Finer beta_0 on Reddit with the volume-recalibrated feed model.

Calibration log-loss (400 cascades) and evaluation metrics (n_eval cascades) for each beta_0.
    python benchmarks/beta0_reddit.py --bundle-dir <dir> --params <json> --output <json>
"""
import argparse, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calibrate_snem as cs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True); ap.add_argument('--params', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--n-calib', type=int, default=400); ap.add_argument('--n-eval', type=int, default=2000)
    ap.add_argument('--n-sims', type=int, default=40); ap.add_argument('--steps', type=int, default=150)
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--betas', default='0,0.0003,0.001,0.002,0.004,0.008')
    ap.add_argument('--scale', type=float, default=0.2); ap.add_argument('--boost', type=float, default=16.0)
    a = ap.parse_args()
    data = cs.Bundle(a.bundle_dir)
    cfg = json.load(open(a.params))['snem_feed']['config']
    cfg = {**cfg, 'beta_feed': cfg['beta_feed'] * a.scale}
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    is_cal = data.c_t0 < cs.SPLIT_UTC
    calib = cs._stream(a.seed, 0).permutation(np.where(is_cal)[0])[:a.n_calib]
    evalc = cs._stream(a.seed, 1).permutation(np.where(~is_cal)[0])[:a.n_eval]
    out = {}
    for b in [float(x) for x in a.betas.split(',')]:
        t0 = time.time()
        runner.configure(**{**cfg, 'beta_0': b})
        runner.model.seed_boost = a.boost
        r = {}
        for nm, idx in (('calib', calib), ('eval', evalc)):
            try:
                res = cs.evaluate(data, idx, lambda c, rng: runner.probs(c, rng, a.n_sims, a.steps),
                                  a.seed, 55, abort_size=cs.MAX_MEAN_SIZE)
            except RuntimeError:
                res = None
            r[nm] = None if res is None else {k: float(np.nanmean(v)) for k, v in res.items()}
            if res is not None and nm == 'eval':
                r['per_cascade'] = {k: res[k].tolist() for k in ('log_loss', 'auc', 'ap', 'recall_at_k')}
        out[str(b)] = r
        print(f'beta_0={b}: calib LL {r["calib"] and r["calib"]["log_loss"]}  eval LL {r["eval"] and r["eval"]["log_loss"]} '
              f'AUC {r["eval"] and r["eval"]["auc"]} AP {r["eval"] and r["eval"]["ap"]} R@100 {r["eval"] and r["eval"]["recall_at_k"]} ({time.time()-t0:.0f}s)', flush=True)
        json.dump(out, open(a.output, 'w'))


if __name__ == '__main__':
    main()
