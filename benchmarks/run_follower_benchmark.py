"""Calibrated cascade benchmark on a follower graph (FakeNewsNet / Twitter).

Runs benchmarks/calibrate_snem.py unchanged on a bundle written by
kaggle/fakenews/fnn_bundle.py, with grids widened for Twitter-sized
cascades (tens to hundreds of sharers instead of ~4 participants):
larger network rates beta_0, larger feed rates, larger IC
probabilities, longer IC horizon and a higher size cap.  Parameters that
need several communities (community_rate_power, sub_persona) are left out.

Besides the usual tables it writes the calibration log-loss as a function
of beta_0 (the network rate) with everything else at its calibrated
value: the direct test of whether the follower network carries the
content.

    python benchmarks/run_follower_benchmark.py --bundle-dir <dir> --output <json>
"""
import argparse
import json
import os
import sys
from datetime import datetime

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import calibrate_snem as cs  # noqa: E402

cs.MAX_MEAN_SIZE = 3000.0
cs.IC_STEPS = 25
cs.IC_GRID = [0.0005, 0.001, 0.002, 0.005, 0.01, 0.02, 0.03, 0.05, 0.08,
              0.12, 0.2, 0.3]
grid = dict(cs.SNEM_GRID)
grid['beta_0'] = [0.0, 0.001, 0.003, 0.01, 0.03, 0.1, 0.3, 1.0]
grid['beta_feed'] = [0.02, 0.04, 0.06, 0.08, 0.1, 0.13, 0.16, 0.2, 0.3, 0.5, 0.8, 1.2, 2.0]
grid['audience_power'] = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]
for k in ('community_rate_power', 'sub_persona'):
    grid.pop(k)
cs.SNEM_GRID = grid


def beta0_profile(data, calib_idx, cfg, n_sims, steps, seed):
    """Calibration log-loss for each beta_0, other settings fixed."""
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    out = {}
    for b in grid['beta_0']:
        runner.configure(**{**cfg, 'beta_0': b})
        try:
            res = cs.evaluate(data, calib_idx,
                              lambda c, rng: runner.probs(c, rng, n_sims, steps),
                              seed, 77, abort_size=cs.MAX_MEAN_SIZE)
        except RuntimeError:      # runaway spread: treated as rejected
            res = None
        out[str(b)] = (None if res is None else
                       {'log_loss': float(res['log_loss'].mean()),
                        'mean_size': float(res['pred_size'].mean()),
                        'auc': float(cs.np.nanmean(res['auc']))})
        print('  beta_0 profile', b, out[str(b)], flush=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--n-sims', type=int, default=40)
    ap.add_argument('--calib-sims', type=int, default=20)
    ap.add_argument('--steps', type=int, default=100)
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--random-start', type=int, default=0,
                    help='K > 0: start the coordinate descent from a random grid point (seed K) instead of SNEM_START')
    a = ap.parse_args()
    if a.random_start:
        rs = cs.np.random.default_rng(a.random_start)
        cs.SNEM_START = {**cs.SNEM_START, **{k: float(rs.choice(v)) for k, v in grid.items() if k in cs.SNEM_START}}
        print('random start', a.random_start, cs.SNEM_START, flush=True)
    os.makedirs(os.path.dirname(os.path.abspath(a.output)), exist_ok=True)
    ckpt = os.path.splitext(a.output)[0] + '.params.json'
    params = json.load(open(ckpt)) if os.path.exists(ckpt) else None
    payload = cs.run(a.bundle_dir, n_eval=10**6, n_calib=10**6,
                     n_sims=a.n_sims, calib_sims=a.calib_sims, steps=a.steps,
                     seed=a.seed, params=params, checkpoint=ckpt)
    payload['timestamp'] = datetime.now().isoformat()
    payload['bundle_meta'] = {k: v for k, v in json.load(open(os.path.join(
        a.bundle_dir, 'bundle_meta.json'))).items() if k != 'nodes'}
    payload['grids'] = {'snem': grid, 'ic': cs.IC_GRID}

    data = cs.Bundle(a.bundle_dir)
    calib = cs.np.where(data.c_t0 < cs.SPLIT_UTC)[0]
    print('beta_0 profile around the calibrated network + feed model:')
    payload['beta0_profile_feed'] = beta0_profile(
        data, calib, payload['params']['snem_feed']['config'],
        a.calib_sims, a.steps, a.seed)
    json.dump(payload, open(a.output, 'w'), indent=2, default=float)
    md = os.path.splitext(a.output)[0] + '.md'
    cs.write_markdown(payload, md)
    with open(md, 'a', encoding='utf-8') as f:
        f.write('\n## Calibration log-loss as a function of beta_0 '
                '(network rate), other settings calibrated\n\n'
                '| beta_0 | log-loss | mean size | AUC |\n|---|---|---|---|\n')
        for b, r in payload['beta0_profile_feed'].items():
            f.write(f'| {b} | ' + ('rejected | | |' if r is None else
                    f"{r['log_loss']:.3f} | {r['mean_size']:.1f} | {r['auc']:.3f} |")
                    + '\n')
    print(open(md, encoding='utf-8').read())


if __name__ == '__main__':
    main()
