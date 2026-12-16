"""Follower graphs (FakeNewsNet): does the root-post audience boost / volume rescaling help?

For each platform: grid over feed scale x seed boost on the calibration cascades (log-loss), then evaluate the selected setting
and the previously calibrated one on the evaluation cascades with a paired bootstrap.

    python benchmarks/follower_boost.py --bundle-dir <dir> --params <follower_X.params.json> --output <json>
"""
import argparse, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calibrate_snem as cs

KEYS = ('log_loss', 'auc', 'ap', 'recall_at_k')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True); ap.add_argument('--params', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--n-sims', type=int, default=40); ap.add_argument('--steps', type=int, default=100)
    ap.add_argument('--seed', type=int, default=42)
    a = ap.parse_args()
    cs.MAX_MEAN_SIZE = 3000.0
    data = cs.Bundle(a.bundle_dir)
    cfg0 = json.load(open(a.params))['snem_feed']['config']
    is_cal = data.c_t0 < cs.SPLIT_UTC
    calib = np.where(is_cal)[0]; evalc = np.where(~is_cal)[0]
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    def run(cfg, boost, cascades, tag):
        runner.configure(**cfg); runner.model.seed_boost = boost
        return cs.evaluate(data, cascades, lambda c, rng: runner.probs(c, rng, a.n_sims, a.steps), a.seed, tag)
    grid, t0 = {}, time.time()
    for scale in (1.0, 0.5, 0.25, 0.1):
        for boost in (1, 4, 16):
            cfg = {**cfg0, 'beta_feed': cfg0['beta_feed'] * scale}
            try:
                r = run(cfg, boost, calib, 81)
            except RuntimeError:
                grid[f'{scale}x{boost}'] = None; continue
            grid[f'{scale}x{boost}'] = {k: float(np.nanmean(r[k])) for k in KEYS}
            print(f'calib scale {scale} boost {boost}: ' + ' '.join(f'{k}={grid[f"{scale}x{boost}"][k]:.3f}' for k in KEYS)
                  + f' ({time.time()-t0:.0f}s)', flush=True)
    ok = {k: v for k, v in grid.items() if v}
    best = min(ok, key=lambda k: ok[k]['log_loss']); bs, bb = [float(x) for x in best.split('x')]
    print('selected on calibration log-loss:', best, flush=True)
    base = run(cfg0, 1, evalc, 82)
    new = run({**cfg0, 'beta_feed': cfg0['beta_feed'] * bs}, bb, evalc, 82)
    B = np.random.default_rng(0).integers(0, len(evalc), size=(2000, len(evalc)))
    out = {'n_eval': len(evalc), 'calib_grid': grid, 'selected': best, 'baseline_eval': {k: float(np.nanmean(base[k])) for k in KEYS},
           'selected_eval': {k: float(np.nanmean(new[k])) for k in KEYS}, 'selected_minus_baseline': {}}
    for k in KEYS:
        d = new[k] - base[k]; m = np.nanmean(d[B], axis=1)
        out['selected_minus_baseline'][k] = [float(np.nanmean(d)), *np.percentile(m, [2.5, 97.5]).tolist()]
    print(json.dumps(out['baseline_eval']), json.dumps(out['selected_eval']), json.dumps(out['selected_minus_baseline']), flush=True)
    json.dump(out, open(a.output, 'w'), indent=1)


if __name__ == '__main__':
    main()
