"""Constrained phase-type test of the funnel depth (arrival timing).

A participant's delay (root post -> first comment) is modelled as the time to
absorb in a chain of k exponential stages with free rates (a hypoexponential
distribution, the delay law of a k-step funnel S -> ... -> I).  k = 1 is the
one-rate S-I-R delay, k = 2 the two-step delay, larger k the deeper funnels.
Rates are fitted on calibration delays (25-27 May) by maximising the binned
log-likelihood and scored on evaluation delays (28-31 May) with a paired
cascade bootstrap.  Unlike the unconstrained time-map test (RESULTS_LOG 19),
the delay law is tied to the funnel depth, so the comparison is not empty.
A shape-free histogram (the empirical reference) bounds the achievable value.

    python benchmarks/phase_type_delays.py --bundle-dir <dir> --output <json>
"""
import argparse, json, os
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize

EDGES_MIN = np.logspace(0, np.log10(30000.0), 41)   # minutes, 40 log bins
LOGE = np.log10(EDGES_MIN)


def hist(d):
    return np.histogram(np.log10(np.clip(d, 1.0, 29999.0)), bins=LOGE)[0].astype(float)


def bin_probs(rates):
    k = len(rates)
    T = -np.diag(rates) + np.diag(rates[:-1], 1)       # chain 1 -> 2 -> ... -> k -> absorb
    t = np.zeros(k); t[-1] = rates[-1]
    cdf = np.array([1.0 - expm(T * e).sum(axis=1)[0] for e in EDGES_MIN])
    p = np.clip(np.diff(cdf), 1e-12, None)
    return p / p.sum()                                  # truncated to the observed window


def fit(hc, k, rng, n_start=12):
    best = None
    for s in range(n_start):
        x0 = np.log(1.0 / 300.0) + rng.normal(0, 1.2, k) + np.log(k)
        f = lambda x: -(hc * np.log(bin_probs(np.exp(x)))).sum() / hc.sum()
        r = minimize(f, x0, method='Nelder-Mead', options={'maxiter': 800, 'xatol': 1e-3, 'fatol': 1e-6})
        if best is None or r.fun < best.fun:
            best = r
    return np.exp(best.x)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True); ap.add_argument('--output', required=True)
    ap.add_argument('--kmax', type=int, default=6); ap.add_argument('--n-boot', type=int, default=2000)
    ap.add_argument('--seed', type=int, default=42)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    z = np.load(os.path.join(a.bundle_dir, 'bundle.npz'))
    off, pidx, pdt, root, t0 = z['p_offsets'], z['p_idx'], z['p_dt'], z['c_root'], z['c_t0']
    SPLIT = 1432771200
    per = []
    for c in range(len(root)):
        sl = slice(off[c], off[c + 1]); m = pidx[sl] != root[c]
        per.append((t0[c] >= SPLIT, hist(pdt[sl][m] / 60.0)))
    Hc = np.stack([h for e, h in per if not e]); He = np.stack([h for e, h in per if e])
    hc, he = Hc.sum(0), He.sum(0)
    print('calib delays', int(hc.sum()), 'eval delays', int(he.sum()), flush=True)
    pc = (hc + 0.5) / (hc + 0.5).sum()
    out = {'n_calib': int(hc.sum()), 'n_eval': int(he.sum()),
           'empirical_reference_ll': float((he * np.log(pc)).sum() / he.sum()), 'k': {}}
    logp = {}
    for k in range(1, a.kmax + 1):
        r = fit(hc, k, rng)
        lp = np.log(bin_probs(r)); logp[k] = lp
        out['k'][k] = {'rates_per_min': sorted(r.tolist()), 'heldout_ll': float((he * lp).sum() / he.sum()),
                       'calib_ll': float((hc * lp).sum() / hc.sum())}
        print(k, out['k'][k]['heldout_ll'], flush=True)
    # paired cascade bootstrap of held-out LL difference between consecutive depths and vs k = 1
    n = len(He); B = rng.integers(0, n, size=(a.n_boot, n))
    def ll(k, idx):
        return (He[idx].sum(1 if idx.ndim == 2 else 0) @ logp[k]) if False else None
    tot = He.sum(1)
    def boot(k):
        s = (He @ logp[k])
        return s[B].sum(1) / tot[B].sum(1)
    for k in range(2, a.kmax + 1):
        for ref in (1, k - 1):
            d = boot(k) - boot(ref)
            out['k'][k][f'minus_k{ref}'] = [float((He @ logp[k]).sum() / tot.sum() - (He @ logp[ref]).sum() / tot.sum()),
                                            float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))]
    json.dump(out, open(a.output, 'w'), indent=1)
    for k, v in out['k'].items():
        print(k, round(v['heldout_ll'], 4), {kk: [round(x, 3) for x in vv] for kk, vv in v.items() if kk.startswith('minus')})


if __name__ == '__main__':
    main()
