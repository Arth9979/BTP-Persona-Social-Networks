"""Do semantics add anything once activity is held fixed?

For every evaluation cascade (28-31 May) the candidates are all users with
a persona except the participants.  Users are grouped into strata of equal
(subreddit activity bucket x total activity bucket); within a stratum we ask
how often a participant has higher content similarity to the root comment
than a non-participant (AUC within strata, pairs pooled over strata and
cascades).  0.5 means similarity carries no information once activity is
matched.  Cascade-level bootstrap gives the 95% interval.

Scores compared: cosine(persona, root comment), cosine(persona, blended
meme (community weight 0.3)), cosine(persona, subreddit centroid), and
the same with a random score as a control (must be 0.5).

    python benchmarks/semantics_beyond_activity.py --bundle-dir <dir> --output <json>
"""
import argparse
import json
import os
import numpy as np

SPLIT_UTC = 1432771200


def bucket(x):
    """0,1,2,3-4,5-8,9-16,... integer activity buckets."""
    return np.where(x <= 2, x, np.ceil(np.log2(np.maximum(x, 1))) + 1).astype(int)


def strat_auc(score, y, strata):
    """sum of Mann-Whitney U and number of pos-neg pairs, inside strata."""
    U = P = 0.0
    order = np.lexsort((score, strata))
    s, yy, g = score[order], y[order], strata[order]
    cuts = np.flatnonzero(np.diff(g)) + 1
    for lo, hi in zip(np.r_[0, cuts], np.r_[cuts, len(g)]):
        yi = yy[lo:hi]
        npos = int(yi.sum())
        nneg = len(yi) - npos
        if npos == 0 or nneg == 0:
            continue
        si = s[lo:hi]
        # average ranks (ties) of positives
        uniq, inv, cnt = np.unique(si, return_inverse=True, return_counts=True)
        csum = np.cumsum(cnt)
        avg_rank = csum - (cnt - 1) / 2.0
        r = avg_rank[inv]
        U += r[yi == 1].sum() - npos * (npos + 1) / 2.0
        P += npos * nneg
    return U, P


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--n-eval', type=int, default=3000)
    ap.add_argument('--n-boot', type=int, default=2000)
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--split', choices=['eval', 'calib'], default='eval',
                    help='calib = cascades before the split date (for model selection)')
    a = ap.parse_args()
    d = np.load(os.path.join(a.bundle_dir, 'bundle.npz'))
    emb = d['emb'].astype(np.float32)
    n = emb.shape[0]
    user_sub = d['user_sub'].astype(np.float64)
    total = user_sub.sum(axis=1)
    c_root, c_sub, c_t0 = d['c_root'], d['c_sub'], d['c_t0']
    off, pidx = d['p_offsets'], d['p_idx']
    root_vec = d['root_vec'].astype(np.float32)
    w = np.log1p(user_sub)
    cen = w.T @ emb
    cen /= np.maximum(np.linalg.norm(cen, axis=1, keepdims=True), 1e-12)
    tb = bucket(total)
    rng = np.random.default_rng(a.seed)
    ev = np.where(c_t0 >= SPLIT_UTC)[0] if a.split == 'eval' else np.where(c_t0 < SPLIT_UTC)[0]
    ev = rng.permutation(ev)[:a.n_eval]
    names = ['cos(persona, root comment)', 'cos(persona, blended meme, w=0.3)',
             'cos(persona, subreddit centroid)', 'random score (control)']
    UP = np.zeros((len(ev), len(names), 2))
    used = np.zeros(len(ev), bool)
    for k, c in enumerate(ev):
        s = int(c_sub[c])
        if s < 0:
            continue
        act = user_sub[:, s]
        part = np.unique(np.append(pidx[off[c]:off[c + 1]], c_root[c]))
        y = np.zeros(n, np.int8)
        y[part] = 1
        y[c_root[c]] = 0                       # the root author is the seed
        keep = np.ones(n, bool)
        keep[c_root[c]] = False
        if y.sum() == 0:
            continue
        strata = bucket(act) * 64 + tb
        v = root_vec[c] / max(np.linalg.norm(root_vec[c]), 1e-12)
        meme = 0.7 * v + 0.3 * cen[s]
        meme /= max(np.linalg.norm(meme), 1e-12)
        sc = [emb @ v, emb @ meme.astype(np.float32), emb @ cen[s].astype(np.float32),
              rng.random(n)]
        for j, x in enumerate(sc):
            UP[k, j] = strat_auc(x[keep], y[keep], strata[keep])
        used[k] = True
    UP = UP[used]
    res = {'n_cascades': int(used.sum()), 'note': 'AUC inside (subreddit-activity x total-activity) strata, pairs pooled'}
    B = rng.integers(0, len(UP), size=(a.n_boot, len(UP)))
    for j, nm in enumerate(names):
        pt = UP[:, j, 0].sum() / UP[:, j, 1].sum()
        bs = UP[B, j, 0].sum(1) / UP[B, j, 1].sum(1)
        res[nm] = {'auc': float(pt), 'ci95': [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]}
        print(f'{nm:42s} {pt:.4f} [{np.percentile(bs,2.5):.4f}, {np.percentile(bs,97.5):.4f}]')
    json.dump(res, open(a.output, 'w'), indent=2)


if __name__ == '__main__':
    main()
