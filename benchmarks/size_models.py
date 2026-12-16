"""Cascade-size point prediction: can covariates beat a constant?

Target: number of participants with a persona (as scored by MAE in the
calibrated benchmark).  Models are fitted on cascades before 28 May and
scored on cascades from 28 May.  Features: root author activity and
received replies, community (target-encoded from the fit period),
community activity of the author, hour/day, root-comment embedding (PCA).
Absolute-error loss, so predictions target the conditional median.

    python benchmarks/size_models.py --bundle-dir <dir> --output <json>
"""
import argparse, json, os
import numpy as np
from sklearn.decomposition import PCA
from sklearn.ensemble import GradientBoostingRegressor

SPLIT_UTC = 1432771200


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--n-boot', type=int, default=2000)
    a = ap.parse_args()
    d = np.load(os.path.join(a.bundle_dir, 'bundle.npz'))
    root, sub, t0 = d['c_root'], d['c_sub'], d['c_t0']
    off, pidx = d['p_offsets'], d['p_idx']
    size = np.array([len(np.unique(np.append(pidx[off[c]:off[c + 1]], root[c])))
                     for c in range(len(root))], float)
    us = d['user_sub'].astype(float)
    tot = us.sum(1)
    fit = t0 < SPLIT_UTC
    ev = ~fit
    # community encodings from the fit period only
    S = us.shape[1]
    m_all = size[fit].mean()
    enc_mean = np.full(S, m_all)
    enc_med = np.full(S, np.median(size[fit]))
    enc_n = np.zeros(S)
    for k in np.unique(sub[fit]):
        if k < 0: continue
        x = size[fit & (sub == k)]
        enc_n[k] = len(x)
        enc_mean[k] = (x.sum() + 20 * m_all) / (len(x) + 20)
        enc_med[k] = np.median(x) if len(x) >= 5 else np.median(size[fit])
    k_safe = np.where(sub >= 0, sub, 0)
    pca = PCA(16, random_state=0).fit(d['root_vec'][fit].astype(float))
    Z = pca.transform(d['root_vec'].astype(float))
    hour = (t0 // 3600) % 24
    X = np.column_stack([
        np.log1p(tot[root]), np.log1p(d['replies_received'][root]),
        np.log1p(d['top_level'][root]), np.log1p(us[root, k_safe]),
        enc_mean[k_safe], enc_med[k_safe], np.log1p(enc_n[k_safe]),
        np.sin(2 * np.pi * hour / 24), np.cos(2 * np.pi * hour / 24), Z])
    y = size
    rng = np.random.default_rng(0)
    preds = {'constant median': np.full(ev.sum(), np.median(y[fit])),
             'constant mean': np.full(ev.sum(), y[fit].mean()),
             'community median': enc_med[k_safe][ev]}
    for nm, cols in [('GBM (author+community+time)', list(range(9))),
                     ('GBM + root-comment embedding', list(range(X.shape[1])))]:
        m = GradientBoostingRegressor(loss='absolute_error', n_estimators=300,
                                      max_depth=3, learning_rate=0.05,
                                      subsample=0.8, random_state=0)
        m.fit(X[fit][:, cols], y[fit])
        preds[nm] = m.predict(X[ev][:, cols])
        # integer-rounded: sizes are integers so the median is an integer
        preds[nm + ', rounded'] = np.maximum(np.round(preds[nm]), 1)
    ye = y[ev]
    B = rng.integers(0, len(ye), size=(a.n_boot, len(ye)))
    base = np.abs(preds['constant median'] - ye)
    out = {'n_fit': int(fit.sum()), 'n_eval': int(ev.sum()), 'models': {}}
    for nm, p in preds.items():
        e = np.abs(p - ye)
        lo, hi = np.percentile(e[B].mean(1), [2.5, 97.5])
        dd = e - base
        dlo, dhi = np.percentile(dd[B].mean(1), [2.5, 97.5])
        out['models'][nm] = {'mae': float(e.mean()), 'ci95': [float(lo), float(hi)],
                             'minus_constant_median': [float(dd.mean()), float(dlo), float(dhi)]}
        print(f'{nm:40s} MAE {e.mean():.3f} [{lo:.3f},{hi:.3f}]  vs const {dd.mean():+.3f} [{dlo:+.3f},{dhi:+.3f}]')
    json.dump(out, open(a.output, 'w'), indent=2)


if __name__ == '__main__':
    main()
