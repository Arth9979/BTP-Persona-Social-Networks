"""
Check of the exact R0 and of the predicted final size on real cascades.

For the calibrated model this script reports, over evaluation cascades,

  * R0 at t = 0 (compute_R0_exact) and, with content aging lambda_t > 0,
    the time t* = ln(R0) / lambda_t after which the cascade is
    sub-critical (R0(t) = R0 * exp(-lambda_t * t));
  * the simulated mean number of participants at the benchmark horizon
    and at a four times longer horizon: the two agree when cascades end
    by themselves rather than being cut off;
  * without aging and with a feed-only sub-critical model, the closed
    form of a branching process,
        E[size] = 1 + beta_f * y_bar_seed / (1 - R0).

    python benchmarks/check_r0_final_size.py
"""
import os
import sys
import json

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
sys.path.insert(0, _HERE)

import calibrate_snem as cs  # noqa: E402


def main(n_cascades=200, n_sims=400, seed=7):
    data = cs.Bundle(os.path.join(_ROOT, 'datasets', 'bundle'))
    res = json.load(open(os.path.join(_ROOT, 'results',
                                      'calibrated_cascade_results.json')))
    cfg = res['params']['snem_feed']['config']
    steps = res['config']['steps']
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    runner.configure(**cfg)
    m = runner.model

    pool = np.where(data.c_t0 >= cs.SPLIT_UTC)[0]
    chosen = cs._stream(seed, 0).permutation(pool)[:n_cascades]
    r0s, short, long_, theory = [], [], [], []
    for c in chosen:
        rng = cs._stream(seed, 1, int(c))
        runner.probs(c, rng, 1, 1)            # points the model at cascade c
        r0, r_net, _ = m.compute_R0_exact(return_parts=True)
        r0s.append(r0)
        name = data.nodes[data.c_root[c]]
        short.append(m.run_monte_carlo_fast(name, steps=steps, n_sims=n_sims,
                                            rng=rng).sum())
        long_.append(m.run_monte_carlo_fast(name, steps=4 * steps,
                                            n_sims=n_sims, rng=rng).sum())
        if m.lambda_t == 0 and r_net == 0 and r0 < 1:
            y = m.infectious_time()
            theory.append(1 + m.beta_feed * y[data.c_root[c]] / (1 - r0))
    r0s, short, long_ = map(np.array, (r0s, short, long_))
    diff = long_ - short
    out = {
        'config': cfg, 'cascades': int(len(chosen)), 'n_sims': n_sims,
        'horizon_steps': steps,
        'R0_mean': float(r0s.mean()), 'R0_min': float(r0s.min()),
        'R0_max': float(r0s.max()),
        'share_supercritical_at_t0': float(np.mean(r0s > 1)),
        'size_at_horizon_mean': float(short.mean()),
        'size_at_4x_horizon_mean': float(long_.mean()),
        'difference_mean': float(diff.mean()),
        'difference_standard_error': float(diff.std() / np.sqrt(len(diff))),
    }
    if m.lambda_t > 0:
        out['t_star_mean'] = float(np.mean(np.log(np.maximum(r0s, 1.0))
                                           / m.lambda_t))
    if theory:
        theory = np.array(theory)
        out['size_closed_form_mean'] = float(theory.mean())
        out['closed_form_minus_simulated_mean'] = float(
            (theory - long_).mean())
    path = os.path.join(_ROOT, 'results', 'r0_final_size_check.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=2)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
