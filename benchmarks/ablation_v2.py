"""Ablations of the volume-recalibrated S-NEM + feed model (Reddit), paired bootstrap.

Full model: calibrated allocation parameters, feed rate x scale, seed audience x boost.
Ablations: resonance off (alpha=0), no community blend (community_weight=0),
no audience weighting (audience_power=0), and network on (beta_0 = value).
    python benchmarks/ablation_v2.py --bundle-dir <dir> --params <json> --output <json>
"""
import argparse, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calibrate_snem as cs

KEYS = ('log_loss', 'auc', 'ap', 'recall_at_k', 'abs_err')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True); ap.add_argument('--params', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--n-eval', type=int, default=3000); ap.add_argument('--n-sims', type=int, default=40)
    ap.add_argument('--steps', type=int, default=150); ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--scale', type=float, default=0.2); ap.add_argument('--boost', type=float, default=16.0)
    ap.add_argument('--n-boot', type=int, default=2000)
    ap.add_argument('--theta', type=float, default=None); ap.add_argument('--alpha', type=float, default=None); ap.add_argument('--cw', type=float, default=None)
    a = ap.parse_args()
    data = cs.Bundle(a.bundle_dir)
    cfg = json.load(open(a.params))['snem_feed']['config']
    cfg = {**cfg, 'beta_feed': cfg['beta_feed'] * a.scale}
    for k, v in (('theta', a.theta), ('alpha', a.alpha), ('community_weight', a.cw)):
        if v is not None:
            cfg[k] = v
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    is_cal = data.c_t0 < cs.SPLIT_UTC
    evalc = cs._stream(a.seed, 1).permutation(np.where(~is_cal)[0])[:a.n_eval]
    variants = {'full': {}, 'resonance off (alpha=0)': {'alpha': 0.0},
                'no community blend (c_w=0)': {'community_weight': 0.0},
                'no audience weighting (p_a=0)': {'audience_power': 0.0},
                'theta=0.6': {'theta': 0.6}, 'theta=0.75': {'theta': 0.75},
                'alpha=5': {'alpha': 5.0}, 'alpha=20': {'alpha': 20.0}}
    per = {}
    for name, ov in variants.items():
        t0 = time.time()
        runner.configure(**{**cfg, **ov})
        runner.model.seed_boost = a.boost
        res = cs.evaluate(data, evalc, lambda c, rng: runner.probs(c, rng, a.n_sims, a.steps), a.seed, 56)
        per[name] = {k: res[k] for k in KEYS}
        print(f'{name:34s} ' + ' '.join(f'{k}={np.nanmean(per[name][k]):.4f}' for k in KEYS) + f' ({time.time()-t0:.0f}s)', flush=True)
    rng = np.random.default_rng(0)
    B = rng.integers(0, len(evalc), size=(a.n_boot, len(evalc)))
    out = {'n_eval': len(evalc), 'variants': {}}
    for name in variants:
        row = {'mean': {k: float(np.nanmean(per[name][k])) for k in KEYS}}
        if name != 'full':
            row['minus_full'] = {}
            for k in KEYS:
                d = per[name][k] - per['full'][k]
                ok = ~np.isnan(d)
                bs = np.nanmean(np.where(ok, d, np.nan)[B], axis=1)
                row['minus_full'][k] = [float(np.nanmean(d)), *np.percentile(bs, [2.5, 97.5]).tolist()]
        out['variants'][name] = row
    json.dump(out, open(a.output, 'w'), indent=1)
    for name, row in out['variants'].items():
        if 'minus_full' in row:
            print(name, {k: [round(x, 4) for x in v] for k, v in row['minus_full'].items()})


if __name__ == '__main__':
    main()
