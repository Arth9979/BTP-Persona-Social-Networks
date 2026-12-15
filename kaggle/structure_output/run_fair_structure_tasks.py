"""
Like-for-like reruns of link prediction, community detection and churn.

Every method of a task is scored on the same users: the users that have
a persona (so that a missing embedding can never decide a comparison).
All features come from the training period (1-24 May 2015); labels come
from the test period (25-31 May).

  Link prediction     new reply ties in the test period among persona
                      users, against three kinds of negatives:
                        uniform       random non-tied pairs
                        degree        the second user drawn in proportion
                                      to degree (removes the "active users
                                      get ties" shortcut)
                        community     the second user drawn from the same
                                      primary subreddit as the true one
                                      (removes the "same forum" shortcut)
                      Scores: single features, and logistic regression on
                      the topology features with / without persona cosine
                      (5-fold cross-validated AUC).
  Community detection primary subreddit as ground truth; Louvain and
                      label propagation on the reply graph vs. K-means on
                      personas, with NMI, adjusted MI and adjusted Rand.
  Churn               no comment in the test period; activity, recency,
                      degree and semantic drift, alone and combined.

    python benchmarks/run_fair_structure_tasks.py --data-dir datasets
"""
import os
import sys
import json
import time
import argparse
from datetime import datetime

import numpy as np
import pandas as pd

SEED = 42
N_BOOT = 500


def log(*a):
    print(*a, flush=True)


# ====================================================================
# helpers
# ====================================================================

def auc_score(y, s):
    """Tie-aware AUC from average ranks."""
    from scipy.stats import rankdata
    y = np.asarray(y, dtype=bool)
    r = rankdata(s)
    n1, n0 = int(y.sum()), int((~y).sum())
    return float((r[y].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def auc_ci(y, s, rng, n_boot=N_BOOT):
    y, s = np.asarray(y), np.asarray(s, dtype=np.float64)
    n = len(y)
    vals = []
    for _ in range(n_boot):
        i = rng.integers(0, n, n)
        if y[i].min() == y[i].max():
            continue
        vals.append(auc_score(y[i], s[i]))
    lo, hi = np.percentile(vals, [2.5, 97.5])
    return {'auc': auc_score(y, s), 'ci95': [float(lo), float(hi)]}


def cv_auc(X, y, seed=SEED, folds=5):
    """Out-of-fold AUC of a standardised logistic regression."""
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import StratifiedKFold
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    X, y = np.asarray(X, dtype=np.float64), np.asarray(y)
    oof = np.zeros(len(y))
    per_fold = []
    skf = StratifiedKFold(n_splits=folds, shuffle=True, random_state=seed)
    for tr, te in skf.split(X, y):
        m = make_pipeline(StandardScaler(),
                          LogisticRegression(max_iter=2000))
        m.fit(X[tr], y[tr])
        oof[te] = m.predict_proba(X[te])[:, 1]
        per_fold.append(auc_score(y[te], oof[te]))
    return oof, per_fold


def paired_auc_diff(y, a, b, rng, n_boot=N_BOOT):
    y = np.asarray(y)
    n = len(y)
    d = []
    for _ in range(n_boot):
        i = rng.integers(0, n, n)
        if y[i].min() == y[i].max():
            continue
        d.append(auc_score(y[i], a[i]) - auc_score(y[i], b[i]))
    lo, hi = np.percentile(d, [2.5, 97.5])
    return {'difference': auc_score(y, a) - auc_score(y, b),
            'ci95': [float(lo), float(hi)]}


# ====================================================================
# data
# ====================================================================

def load(data_dir):
    users = json.load(open(os.path.join(data_dir, 'fandom_user_index_map.json')))
    emb = np.load(os.path.join(data_dir, 'fandom_user_embeddings_v2.npy')).astype(np.float64)
    emb /= np.maximum(np.linalg.norm(emb, axis=1, keepdims=True), 1e-12)
    uid = {u: i for i, u in enumerate(users)}
    n = len(users)

    tr = pd.read_csv(os.path.join(data_dir, 'fandom_train_may2015.csv'),
                     usecols=['id', 'parent_id', 'author', 'subreddit',
                              'created_utc'],
                     dtype={'id': str, 'parent_id': str, 'author': str,
                            'subreddit': str})
    te = pd.read_csv(os.path.join(data_dir, 'fandom_test_may2015.csv'),
                     usecols=['id', 'parent_id', 'author'], dtype=str)
    for df in (tr, te):
        if not str(df['id'].iloc[0]).startswith('t1_'):
            df['id'] = 't1_' + df['id']
    tr['t'] = pd.to_numeric(tr['created_utc'], errors='coerce')

    author_of = pd.concat([tr[['id', 'author']], te[['id', 'author']]])
    author_of = author_of.drop_duplicates('id').set_index('id')['author']

    def ties(df):
        a = df['author'].map(uid)
        b = df['parent_id'].map(author_of).map(uid)
        ok = a.notna() & b.notna() & (a != b)
        a, b = a[ok].astype(int).to_numpy(), b[ok].astype(int).to_numpy()
        lo, hi = np.minimum(a, b), np.maximum(a, b)
        return np.unique(lo * n + hi)

    train_ties, test_ties = ties(tr), ties(te)

    in_users = tr['author'].map(uid)
    keep = in_users.notna()
    ui = in_users[keep].astype(int).to_numpy()
    subs = sorted(tr.loc[keep, 'subreddit'].unique())
    sid = {s: i for i, s in enumerate(subs)}
    user_sub = np.zeros((n, len(subs)), dtype=np.int32)
    np.add.at(user_sub, (ui, tr.loc[keep, 'subreddit'].map(sid).to_numpy()), 1)
    activity = user_sub.sum(axis=1)
    last_t = np.full(n, np.nan)
    tt = tr.loc[keep, 't'].to_numpy()
    order = np.argsort(tt)
    last_t[ui[order]] = tt[order]
    t_end = np.nanmax(tt)
    in_test = np.zeros(n, dtype=bool)
    tu = te['author'].map(uid).dropna().astype(int).to_numpy()
    in_test[tu] = True

    log(f"  users with persona: {n}; train ties {len(train_ties)}, "
        f"test ties {len(test_ties)}; subreddits {len(subs)}")
    return dict(users=users, n=n, emb=emb, train_ties=train_ties,
                test_ties=test_ties, user_sub=user_sub, subs=subs,
                activity=activity, recency=(t_end - last_t) / 86400.0,
                in_test=in_test)


def neighbour_sets(d):
    n = d['n']
    a, b = d['train_ties'] // n, d['train_ties'] % n
    nb = [set() for _ in range(n)]
    for x, y in zip(a.tolist(), b.tolist()):
        nb[x].add(y)
        nb[y].add(x)
    return nb


# ====================================================================
# 1. link prediction
# ====================================================================

def pair_features(pairs, nb, deg, emb):
    out = np.zeros((len(pairs), 5))
    logdeg = np.log(np.maximum(deg, 2))
    for k, (u, v) in enumerate(pairs):
        common = nb[u] & nb[v]
        cn = len(common)
        union = len(nb[u]) + len(nb[v]) - cn
        out[k, 0] = cn
        out[k, 1] = cn / union if union else 0.0
        out[k, 2] = sum(1.0 / logdeg[w] for w in common)
        out[k, 3] = deg[u] * deg[v]
    P = np.asarray(pairs)
    out[:, 4] = np.einsum('ij,ij->i', emb[P[:, 0]], emb[P[:, 1]])
    return out


def link_prediction(d, nb, max_pos=20000):
    n = d['n']
    rng = np.random.default_rng(SEED)
    deg = np.array([len(s) for s in nb], dtype=np.float64)
    known = set(d['train_ties'].tolist()) | set(d['test_ties'].tolist())
    new = np.setdiff1d(d['test_ties'], d['train_ties'])
    if len(new) > max_pos:
        new = np.sort(rng.choice(new, max_pos, replace=False))
    pos = [(int(k // n), int(k % n)) for k in new]
    # orient every positive pair at random: (anchor, partner)
    pos = [(u, v) if rng.random() < 0.5 else (v, u) for u, v in pos]
    primary = d['user_sub'].argmax(axis=1)
    members = {s: np.where(primary == s)[0] for s in np.unique(primary)}
    deg_pool = np.concatenate([d['train_ties'] // n, d['train_ties'] % n])

    def negatives(kind):
        out = []
        for u, v in pos:
            for _ in range(200):
                if kind == 'uniform':
                    w = int(rng.integers(n))
                elif kind == 'degree':
                    w = int(deg_pool[rng.integers(len(deg_pool))])
                else:
                    pool = members[primary[v]]
                    w = int(pool[rng.integers(len(pool))])
                key = min(u, w) * n + max(u, w)
                if w != u and key not in known:
                    out.append((u, w))
                    break
        return out

    names = ['Common neighbours', 'Jaccard', 'Adamic-Adar',
             'Preferential attachment', 'Persona cosine']
    Xp = pair_features(pos, nb, deg, d['emb'])
    res = {'positives': len(pos),
           'share_of_positives_with_a_common_neighbour':
               float((Xp[:, 0] > 0).mean())}
    for kind in ['uniform', 'degree', 'community']:
        neg = negatives(kind)
        X = np.vstack([Xp, pair_features(neg, nb, deg, d['emb'])])
        X[:, 3] = np.log1p(X[:, 3])
        y = np.r_[np.ones(len(pos)), np.zeros(len(neg))]
        block = {'negatives': len(neg)}
        for j, name in enumerate(names):
            block[name] = auc_ci(y, X[:, j], rng)
        topo, _ = cv_auc(X[:, :4], y)
        full, _ = cv_auc(X, y)
        block['Learned: topology features'] = auc_ci(y, topo, rng)
        block['Learned: topology + persona cosine'] = auc_ci(y, full, rng)
        block['Gain from adding persona cosine'] = paired_auc_diff(
            y, full, topo, rng)
        res[kind] = block
        log(f"  [{kind}] " + ', '.join(
            f"{k}={v['auc']:.3f}" for k, v in block.items()
            if isinstance(v, dict) and 'auc' in v)
            + f"; gain={block['Gain from adding persona cosine']['difference']:+.4f}")
    return res


# ====================================================================
# 2. community detection
# ====================================================================

def community_detection(d, nb):
    import networkx as nx
    from sklearn.cluster import KMeans
    from sklearn.decomposition import PCA
    from sklearn.metrics import (normalized_mutual_info_score,
                                 adjusted_mutual_info_score,
                                 adjusted_rand_score)
    n = d['n']
    truth = d['user_sub'].argmax(axis=1)
    k_true = len(np.unique(truth))
    G = nx.Graph()
    G.add_nodes_from(range(n))
    a, b = d['train_ties'] // n, d['train_ties'] % n
    G.add_edges_from(zip(a.tolist(), b.tolist()))
    isolated = int(sum(1 for i in range(n) if G.degree(i) == 0))

    def labels_from(comms):
        lab = np.empty(n, dtype=np.int64)
        for c, members in enumerate(comms):
            lab[list(members)] = c
        return lab

    methods = {}
    methods['Louvain (reply graph)'] = labels_from(
        nx.community.louvain_communities(G, seed=SEED))
    methods['Label propagation (reply graph)'] = labels_from(
        nx.community.asyn_lpa_communities(G, seed=SEED))
    k_louvain = len(np.unique(methods['Louvain (reply graph)']))
    X = d['emb']
    methods[f'K-means on personas (k={k_true})'] = KMeans(
        n_clusters=k_true, random_state=SEED, n_init=10).fit_predict(X)
    X64 = PCA(n_components=64, random_state=SEED).fit_transform(X)
    methods[f'K-means on PCA-64 personas (k={k_true})'] = KMeans(
        n_clusters=k_true, random_state=SEED, n_init=10).fit_predict(X64)
    if k_louvain != k_true and k_louvain < 2000:
        methods[f'K-means on personas (k={k_louvain}, as Louvain)'] = KMeans(
            n_clusters=k_louvain, random_state=SEED, n_init=5).fit_predict(X)

    res = {'users': n, 'true_communities': k_true,
           'users_without_ties': isolated}
    for name, lab in methods.items():
        res[name] = {
            'NMI': float(normalized_mutual_info_score(truth, lab)),
            'AMI': float(adjusted_mutual_info_score(truth, lab)),
            'ARI': float(adjusted_rand_score(truth, lab)),
            'clusters': int(len(np.unique(lab))),
        }
        log(f"  {name}: " + ', '.join(f"{k}={v:.3f}" if k != 'clusters'
                                      else f"{k}={v}" for k, v in res[name].items()))
    return res


# ====================================================================
# 3. churn
# ====================================================================

def churn(d, nb):
    rng = np.random.default_rng(SEED + 1)
    n = d['n']
    y = (~d['in_test']).astype(int)
    primary = d['user_sub'].argmax(axis=1)
    w = np.log1p(d['user_sub']).astype(np.float64)
    cen = w.T @ d['emb']
    cen /= np.maximum(np.linalg.norm(cen, axis=1, keepdims=True), 1e-12)
    drift = 1.0 - np.einsum('ij,ij->i', d['emb'], cen[primary])
    deg = np.array([len(s) for s in nb], dtype=np.float64)
    feats = {
        'Low activity (comment count)': -np.log1p(d['activity']),
        'Recency (days since last comment)': d['recency'],
        'Low degree (reply ties)': -np.log1p(deg),
        'Semantic drift from community': drift,
    }
    res = {'users': n, 'churn_rate': float(y.mean())}
    for name, s in feats.items():
        res[name] = auc_ci(y, s, rng)
    base = np.c_[np.log1p(d['activity']), d['recency'], np.log1p(deg)]
    b_oof, _ = cv_auc(base, y)
    f_oof, _ = cv_auc(np.c_[base, drift], y)
    res['Learned: activity + recency + degree'] = auc_ci(y, b_oof, rng)
    res['Learned: + semantic drift'] = auc_ci(y, f_oof, rng)
    res['Gain from adding semantic drift'] = paired_auc_diff(y, f_oof, b_oof, rng)
    old, _ = cv_auc(np.c_[np.log1p(deg)], y)
    old_h, _ = cv_auc(np.c_[np.log1p(deg), drift], y)
    res['Gain from adding semantic drift to degree only'] = paired_auc_diff(
        y, old_h, old, rng)
    for k, v in res.items():
        if isinstance(v, dict):
            log(f"  {k}: " + (f"AUC={v['auc']:.3f}" if 'auc' in v
                              else f"{v['difference']:+.4f} {v['ci95']}"))
    return res


# ====================================================================

def write_markdown(payload, path):
    def a(v):
        return f"{v['auc']:.3f} [{v['ci95'][0]:.3f}, {v['ci95'][1]:.3f}]"

    def g(v):
        return f"{v['difference']:+.4f} [{v['ci95'][0]:+.4f}, {v['ci95'][1]:+.4f}]"

    L = ["# Like-for-like structure tasks", "",
         f"**Generated:** {payload['timestamp']}  ",
         "All methods are scored on the same users (those with a persona); "
         "features from 1-24 May, labels from 25-31 May 2015. Brackets are "
         "bootstrap 95% intervals.", ""]
    lp = payload.get('link_prediction')
    if lp and 'error' not in lp:
        kinds = [k for k in ('uniform', 'degree', 'community') if k in lp]
        L += ["## Link prediction (AUC)", "",
              f"{lp['positives']} new ties; "
              f"{100 * lp['share_of_positives_with_a_common_neighbour']:.0f}% "
              "of them have a common neighbour in training.", "",
              "| Method | " + " | ".join(f"{k} negatives" for k in kinds) + " |",
              "|---|" + "---|" * len(kinds)]
        rows = [k for k in lp[kinds[0]] if k != 'negatives']
        for r in rows:
            cells = [g(lp[k][r]) if 'difference' in lp[k][r] else a(lp[k][r])
                     for k in kinds]
            L.append(f"| {r} | " + " | ".join(cells) + " |")
        L.append("")
    cd = payload.get('community_detection')
    if cd and 'error' not in cd:
        L += ["## Community detection", "",
              f"{cd['users']} users, {cd['true_communities']} primary "
              f"subreddits; {cd['users_without_ties']} users have no reply tie "
              "to another persona user and form their own graph community.", "",
              "| Method | NMI | Adjusted MI | Adjusted Rand | Clusters |",
              "|---|---|---|---|---|"]
        for k, v in cd.items():
            if isinstance(v, dict):
                L.append(f"| {k} | {v['NMI']:.3f} | {v['AMI']:.3f} | "
                         f"{v['ARI']:.3f} | {v['clusters']} |")
        L.append("")
    ch = payload.get('churn')
    if ch and 'error' not in ch:
        L += ["## Churn (AUC)", "",
              f"{ch['users']} users, churn rate {100 * ch['churn_rate']:.1f}%.",
              "", "| Method | AUC |", "|---|---|"]
        for k, v in ch.items():
            if isinstance(v, dict):
                L.append(f"| {k} | " + (a(v) if 'auc' in v else g(v)) + " |")
        L.append("")
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--data-dir', default='datasets')
    ap.add_argument('--output', default=os.path.join(
        'results', 'fair_structure_tasks.json'))
    args = ap.parse_args()
    t0 = time.time()
    d = load(args.data_dir)
    nb = neighbour_sets(d)
    payload = {'seed': SEED, 'n_boot': N_BOOT}
    for key, fn in [('link_prediction', link_prediction),
                    ('community_detection', community_detection),
                    ('churn', churn)]:
        log(f"\n== {key} ==")
        try:
            payload[key] = fn(d, nb)
        except Exception as e:                       # keep the other tasks
            import traceback
            traceback.print_exc()
            payload[key] = {'error': repr(e)}
        payload['timestamp'] = datetime.now().isoformat()
        payload['runtime_seconds'] = time.time() - t0
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, 'w') as f:
            json.dump(payload, f, indent=2)
        write_markdown(payload, os.path.splitext(args.output)[0] + '.md')
    print(open(os.path.splitext(args.output)[0] + '.md', encoding='utf-8').read())
    log(f"Runtime: {(time.time() - t0) / 60:.1f} min")


if __name__ == "__main__":
    main()
