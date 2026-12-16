"""The fair test of the seven states: arrival *timing*.

Final outcomes (who joins) cannot separate the engagement funnels (Prop. S7).
Timing can: the delay between a thread's root post and each participant's first
comment depends on the time spent in E, V and P.  For each funnel variant
(seven, five, three states, one-rate S-I-R) the calibrated model is simulated,
the join step of every participant is recorded, and the step->minutes scale tau
is fitted on calibration cascades (25-27 May) by maximising the likelihood of the
observed log-delays.  Variants are compared by held-out log-likelihood per
participant on evaluation cascades (28-31 May).

    python benchmarks/timing_states.py --bundle-dir <dir> --states-json results/robustness_states_learned.json --output <json>
"""
import argparse, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calibrate_snem as cs

EDGES = np.linspace(np.log10(1.0), np.log10(30000.0), 41)     # log10 minutes
TAUS = [0.03, 0.06, 0.125, 0.25, 0.5, 1, 2, 4, 8, 16, 32, 64]                           # minutes per step


def hist_pmf(d_min):
    h, _ = np.histogram(np.log10(np.clip(d_min, 1.0, 29999.0)), bins=EDGES)
    return (h + 0.5) / (h.sum() + 0.5 * len(h))


def sim_steps(runner, data, cascades, seed, n_sims, steps):
    out, n_seen = [], 0
    for c in cascades:
        runner.probs(c, cs._stream(seed, 93, int(c)), n_sims, steps)
        out.append(np.array(runner.model.last_join_steps, float))
    return np.concatenate(out)


def obs_delays(data, cascades, raw):
    off, pidx, pdt = raw['p_offsets'], raw['p_idx'], raw['p_dt']
    ds = []
    for c in cascades:
        sl = slice(off[c], off[c + 1])
        m = pidx[sl] != data.c_root[c]
        ds.append(pdt[sl][m] / 60.0)
    return np.concatenate(ds)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True); ap.add_argument('--states-json', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--n-calib', type=int, default=400); ap.add_argument('--n-eval', type=int, default=1500)
    ap.add_argument('--n-sims', type=int, default=60); ap.add_argument('--steps', type=int, default=150)
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--warp', action='store_true', help='also fit a power-law time warp t = tau * s^gamma per variant (gamma in 0.4..2.5)')
    ap.add_argument('--delay-sweep', default='', help='comma list of delay rates r: three-state model with epsilon_0=eta_0=r')
    a = ap.parse_args()
    data = cs.Bundle(a.bundle_dir)
    raw = np.load(os.path.join(a.bundle_dir, 'bundle.npz'))
    variants = json.load(open(a.states_json))['states']['variants']
    if a.delay_sweep:
        base = variants['Three states S-I-R (two-step delay)']
        # NB: the runner is shared and overrides persist, so the seven-state model must come first
        seven = variants['Seven states (calibrated model)']
        variants = {'Seven states (calibrated model)': seven}
        variants.update({f'Three states, delay rate r={r}': {'config': base['config'],
                    'override': {**base['override'], 'epsilon_0': float(r), 'eta_0': float(r)}}
                    for r in a.delay_sweep.split(',')})
    is_cal = data.c_t0 < cs.SPLIT_UTC
    calib = cs._stream(a.seed, 0).permutation(np.where(is_cal)[0])[:a.n_calib]
    evalc = cs._stream(a.seed, 1).permutation(np.where(~is_cal)[0])[:a.n_eval]
    dc, de = obs_delays(data, calib, raw), obs_delays(data, evalc, raw)
    # per-cascade observed histograms on the evaluation cascades, for the paired bootstrap
    Hc = np.stack([np.histogram(np.log10(np.clip(obs_delays(data, [c], raw), 1.0, 29999.0)), bins=EDGES)[0]
                   for c in evalc]).astype(float)
    logpm = {}
    pc, pe = hist_pmf(dc), None
    he, _ = np.histogram(np.log10(np.clip(de, 1.0, 29999.0)), bins=EDGES)
    print(f'observed delays: calib n={len(dc)} median {np.median(dc):.0f} min; eval n={len(de)} median {np.median(de):.0f} min', flush=True)
    # reference: the empirical calibration histogram (upper bound for a shape-free model)
    ref_ll = float((he * np.log(pc)).sum() / he.sum())
    out = {'observed': {'calib_n': len(dc), 'eval_n': len(de), 'median_min': float(np.median(de)),
                        'ref_empirical_heldout_ll': ref_ll}, 'variants': {}}
    print('empirical-histogram reference held-out LL/participant:', round(ref_ll, 4), flush=True)
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    rng = np.random.default_rng(1)
    for name, v in variants.items():
        t0 = time.time()
        runner.configure(**{**v['config'], **v['override']})
        sc = sim_steps(runner, data, calib, a.seed, a.n_sims, a.steps)
        se = sim_steps(runner, data, evalc, a.seed, a.n_sims, a.steps)
        best = None
        GAM = [0.4, 0.5, 0.65, 0.8, 1.0, 1.3, 1.6, 2.0, 2.5] if a.warp else [1.0]
        for tau, gam in [(t, g) for t in TAUS for g in GAM]:
            # continuous jitter inside a step
            pm = hist_pmf(((sc + rng.random(len(sc))) ** gam) * tau) if len(sc) else None
            if pm is None:
                continue
            hc, _ = np.histogram(np.log10(np.clip(dc, 1.0, 29999.0)), bins=EDGES)
            ll = float((hc * np.log(pm)).sum() / hc.sum())
            if best is None or ll > best[1]:
                best = (tau, ll, pm, gam)
        tau, llc, pm, gam = best
        # evaluation: held-out likelihood with the model histogram from evaluation-cascade sims
        pm_e = hist_pmf(((se + rng.random(len(se))) ** gam) * tau)
        lle = float((he * np.log(pm_e)).sum() / he.sum())
        logpm[name] = np.log(pm_e)
        # also a shape summary
        q = np.percentile(((se + 0.5) ** gam) * tau, [10, 25, 50, 75, 90]) if len(se) else []
        out['variants'][name] = {'tau_min_per_step': tau, 'warp_gamma': gam, 'calib_ll': llc, 'eval_ll': lle,
                                 'n_sim_participants_eval': int(len(se)),
                                 'sim_delay_percentiles_min': [float(x) for x in q]}
        print(f'{name:45s} tau={tau:<5} gamma={gam:<4} calib LL {llc:.4f}  eval LL {lle:.4f}  sim pct {np.round(q,0)} ({time.time()-t0:.0f}s)', flush=True)
        json.dump(out, open(a.output, 'w'), indent=1)
    # paired bootstrap over evaluation cascades: held-out LL per participant, difference to the first variant
    names = list(logpm); base = names[0]; brng = np.random.default_rng(5); B = 2000
    idx = brng.integers(0, len(evalc), size=(B, len(evalc)))
    boot = {}
    for nm in names:
        num = (Hc[idx] @ logpm[nm]).sum(1); den = Hc[idx].sum((1, 2))
        boot[nm] = num / den
    out['paired_bootstrap_vs_first'] = {}
    for nm in names[1:]:
        d = boot[base] - boot[nm]
        out['paired_bootstrap_vs_first'][nm] = {'delta_ll_mean': float(d.mean()),
            'ci95': [float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))]}
        print(f'paired bootstrap, {base} minus {nm}: {d.mean():+.4f} [{np.percentile(d,2.5):+.4f}, {np.percentile(d,97.5):+.4f}]', flush=True)
    json.dump(out, open(a.output, 'w'), indent=1)
    print('observed percentiles (min) 10/25/50/75/90:', np.percentile(de, [10, 25, 50, 75, 90]).round(0))


if __name__ == '__main__':
    main()
