"""Score the simulator's cascade-size distribution (input: size_distribution.py npz)."""
import argparse, json
import numpy as np
from sklearn.isotonic import IsotonicRegression


def crps_ens(S, y):
    """CRPS of an ensemble S (n_sims,) against y (integer sizes)."""
    S = np.sort(S)
    n = len(S)
    t1 = np.abs(S - y).mean()
    # E|X-X'| via sorted formula
    w = (2 * np.arange(1, n + 1) - n - 1)
    t2 = (w * S).sum() / (n * n)
    return t1 - t2


def crps_ref(ref_sorted, y):
    """CRPS of an empirical reference distribution (all values)."""
    return crps_ens(ref_sorted, y)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('npz'); ap.add_argument('--output', default=None)
    ap.add_argument('--n-boot', type=int, default=2000)
    a = ap.parse_args()
    d = np.load(a.npz)
    sp = d['split']; y = d['actual'].astype(float); S = d['sizes'].astype(float)
    cal, ev = sp == 0, sp == 1
    rng = np.random.default_rng(0)
    ye = y[ev]
    B = rng.integers(0, ev.sum(), size=(a.n_boot, ev.sum()))
    med_c = np.median(y[cal])
    pts = {
        'constant median (calibration)': np.full(ev.sum(), med_c),
        'simulator mean (p.sum)': d['pred_mean'][ev],
        'simulator replicate median': np.median(S[ev], axis=1),
        'simulator replicate mean': S[ev].mean(1),
    }
    iso = IsotonicRegression(out_of_bounds='clip', y_min=1).fit(np.median(S[cal], 1), y[cal])
    pts['simulator median, isotonic-recalibrated'] = np.round(iso.predict(np.median(S[ev], 1)))
    iso2 = IsotonicRegression(out_of_bounds='clip', y_min=1).fit(S[cal].mean(1), y[cal])
    pts['simulator mean, isotonic-recalibrated'] = np.round(iso2.predict(S[ev].mean(1)))
    base = np.abs(pts['constant median (calibration)'] - ye)
    out = {'n_calib': int(cal.sum()), 'n_eval': int(ev.sum()), 'point_mae': {}, 'distribution': {}}
    for k, p in pts.items():
        e = np.abs(p - ye); dd = e - base
        out['point_mae'][k] = {'mae': float(e.mean()), 'ci95': np.percentile(e[B].mean(1), [2.5, 97.5]).tolist(),
                               'minus_constant': [float(dd.mean())] + np.percentile(dd[B].mean(1), [2.5, 97.5]).tolist()}
        print(f'{k:42s} MAE {e.mean():.3f}  vs const {dd.mean():+.3f} {np.percentile(dd[B].mean(1),[2.5,97.5]).round(3)}')
    # distributional: CRPS of simulator ensemble vs the marginal (calibration sizes)
    ref = np.sort(y[cal])
    c_sim = np.array([crps_ens(S[ev][i], ye[i]) for i in range(ev.sum())])
    c_ref = np.array([crps_ref(ref, v) for v in ye])
    # ensemble with the simulator's extra mass: ensemble of reps  + iso shift is not a distribution, so only raw
    dd = c_sim - c_ref
    out['distribution']['crps_sim'] = float(c_sim.mean()); out['distribution']['crps_marginal'] = float(c_ref.mean())
    out['distribution']['crps_diff'] = [float(dd.mean())] + np.percentile(dd[B].mean(1), [2.5, 97.5]).tolist()
    lo, hi = np.percentile(S[ev], 10, axis=1), np.percentile(S[ev], 90, axis=1)
    out['distribution']['coverage_80'] = float(((ye >= lo) & (ye <= hi)).mean())
    out['distribution']['mean_pred_vs_actual'] = [float(S[ev].mean()), float(ye.mean())]
    out['distribution']['frac_size1_pred_vs_actual'] = [float((S[ev] == 1).mean()), float((ye == 1).mean())]
    out['distribution']['sd_of_pred_median_vs_actual'] = [float(np.median(S[ev], 1).std()), float(ye.std())]
    print(json.dumps(out['distribution'], indent=1))
    if a.output:
        json.dump(out, open(a.output, 'w'), indent=2)


if __name__ == '__main__':
    main()
