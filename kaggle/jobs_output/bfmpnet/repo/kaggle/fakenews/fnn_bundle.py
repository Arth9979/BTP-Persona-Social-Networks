"""Benchmark bundle from FakeNewsNet (Shu et al.; Kaggle mdepak/fakenewsnet).

A follower-based test of S-NEM: Twitter users, the follow graph among
them, and which users shared each news article.  Writes bundle.npz +
bundle_meta.json in the format read by benchmarks/calibrate_snem.py.

Design (the data have no timestamps and no user tweets):
  * Articles are split at random: 50% "train" (personas and activity are
    built from them only), 25% calibration, 25% evaluation.
  * Persona of a user = normalised mean embedding of the train articles
    the user shared (weight 1 + log count).  Only users with at least one
    train share are in the graph (as on Reddit, users without a persona
    are left out).
  * Graph: the follow graph restricted to these users.  The direction
    of the follow files is not documented and 55-58% of the links are
    reciprocal, so the graph is used undirected.
  * Cascade = (article, seed sharer).  The seed is drawn at random among
    the article's sharers in the graph (no timestamps, so the first
    sharer is unknown); SEEDS_PER_ARTICLE seeds per article.  The task is
    the Reddit one: given the seed and the article text, give every user
    a probability of sharing the article.
  * "Community" activity: one community, activity = number of train
    articles shared (the analogue of subreddit activity).

    python fnn_bundle.py <fakenewsnet dir> <out dir> PolitiFact|BuzzFeed
Set FNN_FAKE_EMB=1 for a local smoke test without sentence-transformers.
"""
import collections
import json
import os
import subprocess
import sys

import numpy as np
import pandas as pd

MODEL = os.environ.get('FNN_MODEL', 'sentence-transformers/all-MiniLM-L6-v2')
# persona variants (defaults reproduce the original bundle exactly)
PERSONA = os.environ.get('FNN_PERSONA', 'log')       # log | plain
SMOOTH = float(os.environ.get('FNN_SMOOTH', '0'))     # neighbour-persona weight
CENTER = os.environ.get('FNN_CENTER', '0') == '1'     # subtract train-mean article vector
CHUNK = os.environ.get('FNN_CHUNK', '0') == '1'       # embed 6000 chars in 1000-char chunks
SEEDS_PER_ARTICLE = 3
SPLIT_SEED = 7
CALIB_T0, EVAL_T0 = 0, 2_000_000_000     # either side of SPLIT_UTC


def load(D, P):
    news = [l.strip() for l in open(os.path.join(D, P + 'News.txt'))]
    nu = np.loadtxt(os.path.join(D, P + 'NewsUser.txt'), dtype=np.int64)
    uu = np.loadtxt(os.path.join(D, P + 'UserUser.txt'), dtype=np.int64)
    n_users = sum(1 for _ in open(os.path.join(D, P + 'User.txt')))
    text = {}
    for lab in ('fake', 'real'):
        df = pd.read_csv(os.path.join(D, f'{P}_{lab}_news_content.csv'))
        for _, r in df.iterrows():
            key = f"{P}_{str(r['id']).split('-')[0]}"     # e.g. PolitiFact_Real_1
            body = f"{r['title'] if isinstance(r['title'], str) else ''}. " \
                   f"{r['text'] if isinstance(r['text'], str) else ''}"
            if len(body.strip()) > 20:
                text[key] = body[:6000 if os.environ.get('FNN_CHUNK') == '1' else 3000]
    return news, nu, uu, n_users, text


def encode(texts):
    if os.environ.get('FNN_FAKE_EMB'):
        v = np.random.default_rng(0).normal(size=(len(texts), 384))
        return v / np.linalg.norm(v, axis=1, keepdims=True)
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q',
                        'sentence-transformers'], check=False)
        from sentence_transformers import SentenceTransformer
    enc = SentenceTransformer(MODEL)
    if CHUNK:
        pieces, owner = [], []
        for i, t in enumerate(texts):
            for k in range(0, max(len(t), 1), 1000):
                pieces.append(t[k:k + 1000])
                owner.append(i)
        v = enc.encode(pieces, batch_size=64, normalize_embeddings=True,
                       show_progress_bar=False)
        out = np.zeros((len(texts), v.shape[1]))
        np.add.at(out, np.array(owner), v)
        return out / np.linalg.norm(out, axis=1, keepdims=True)
    return enc.encode(texts, batch_size=64, normalize_embeddings=True,
                      show_progress_bar=False)


def main(D, OUT, P):
    os.makedirs(OUT, exist_ok=True)
    news, nu, uu, n_users, text = load(D, P)
    # articles with text (PolitiFact on Kaggle: the fake-news file is a
    # copy of the real-news file, so only the real articles have text)
    arts = [k for k, name in enumerate(news, start=1) if name in text]
    print(f'{P}: {len(news)} articles, {len(arts)} with text, '
          f'{n_users} users, {len(nu)} shares, {len(uu)} follow links')
    rng = np.random.default_rng(SPLIT_SEED)
    perm = rng.permutation(arts)
    n_tr, n_ca = len(perm) // 2, len(perm) // 4
    train, calib, evalu = perm[:n_tr], perm[n_tr:n_tr + n_ca], perm[n_tr + n_ca:]

    vec = encode([text[news[k - 1]] for k in arts])
    if CENTER:            # remove the component shared by all news (train articles only)
        pos = {k: i for i, k in enumerate(arts)}
        mu = vec[[pos[int(a)] for a in train]].mean(0)
        vec = vec - mu
        vec = vec / np.linalg.norm(vec, axis=1, keepdims=True)
    art_vec = {k: vec[i] for i, k in enumerate(arts)}

    sharers = collections.defaultdict(dict)          # article -> {user: count}
    for a, u, c in nu:
        sharers[int(a)][int(u)] = int(c)

    # personas from train articles
    acc = collections.defaultdict(lambda: np.zeros(vec.shape[1]))
    activity = collections.Counter()
    for a in train:
        for u, c in sharers[int(a)].items():
            acc[u] += (1.0 + (np.log(c) if PERSONA == 'log' else 0.0)) * art_vec[int(a)]
            activity[u] += 1
    users = sorted(acc)
    idx = {u: i for i, u in enumerate(users)}
    n = len(users)
    emb = np.array([acc[u] / np.linalg.norm(acc[u]) for u in users],
                   dtype=np.float32)

    # undirected follow graph among graph users; edge (replier=i, target=j):
    # content of j reaches i
    pairs = set()
    for a, b in uu:
        i, j = idx.get(int(a)), idx.get(int(b))
        if i is not None and j is not None and i != j:
            pairs.add((i, j))
            pairs.add((j, i))
    pairs = np.array(sorted(pairs), dtype=np.int32).reshape(-1, 2)
    if SMOOTH > 0:        # add the mean persona of the user's follow neighbours (train info only)
        S = np.zeros_like(emb)
        deg = np.zeros(n)
        np.add.at(S, pairs[:, 0], emb[pairs[:, 1]])
        np.add.at(deg, pairs[:, 0], 1.0)
        S = S / np.maximum(deg, 1)[:, None]
        emb = emb + SMOOTH * S
        emb = (emb / np.linalg.norm(emb, axis=1, keepdims=True)).astype(np.float32)
    print(f'graph: {n} users with a persona, {len(pairs)} directed edges '
          f'(undirected follow links in both directions)')

    # cascades
    c_root, c_t0, c_size, offs, p_idx, c_art = [], [], [], [0], [], []
    diag = {'cosharer_tie': [], 'random_tie': []}
    nb = collections.defaultdict(set)
    for i, j in pairs:
        nb[int(i)].add(int(j))
    pool = np.arange(n)
    for t0, arts_split in ((CALIB_T0, calib), (EVAL_T0, evalu)):
        for a in arts_split:
            S = [idx[u] for u in sharers[int(a)] if u in idx]
            if len(S) < 2:
                continue
            Sset = set(S)
            diag['cosharer_tie'].append(np.mean([len(nb[u] & Sset) > 0 for u in S]))
            R = rng.choice(pool, size=len(S), replace=False)
            diag['random_tie'].append(np.mean([len(nb[int(u)] & (Sset - {int(u)})) > 0
                                               for u in R]))
            for s in rng.choice(S, size=min(SEEDS_PER_ARTICLE, len(S)),
                                replace=False):
                c_root.append(int(s))
                c_t0.append(t0)
                c_size.append(len(sharers[int(a)]))
                c_art.append(int(a))
                p_idx.extend(sorted(S))
                offs.append(len(p_idx))
    c_art = np.array(c_art)
    root_vec = np.array([art_vec[a] for a in c_art], dtype=np.float16)
    topic_vec = vec.mean(0)
    topic_vec = (topic_vec / np.linalg.norm(topic_vec)).astype(np.float32)
    user_sub = np.array([[activity[u]] for u in users], dtype=np.int32)
    C = len(c_root)
    np.savez_compressed(
        os.path.join(OUT, 'bundle.npz'),
        emb=emb, edge_replier=pairs[:, 0], edge_target=pairs[:, 1],
        edge_count=np.ones(len(pairs), np.int32), user_sub=user_sub,
        replies_received=np.zeros(n, np.int32), top_level=np.zeros(n, np.int32),
        c_root=np.array(c_root, np.int32), c_sub=np.zeros(C, np.int16),
        c_t0=np.array(c_t0, np.int64), c_size=np.array(c_size, np.int32),
        c_ntotal=np.array(c_size, np.int32),
        p_offsets=np.array(offs, np.int64), p_idx=np.array(p_idx, np.int32),
        p_dt=np.zeros(len(p_idx), np.int64), p_direct=np.zeros(len(p_idx), bool),
        p_k=np.ones(len(p_idx), np.int32), root_vec=root_vec, topic_vec=topic_vec)
    sizes_in_graph = np.diff(offs)
    meta = {'nodes': [f'u{u:06d}' for u in users], 'subreddits': [P],
            'min_size': 2, 'n_cascades': C, 'model': MODEL, 'platform': P,
            'articles': {'with_text': len(arts), 'train': len(train),
                         'calibration': len(calib), 'evaluation': len(evalu)},
            'seeds_per_article': SEEDS_PER_ARTICLE,
            'graph': {'users': n, 'directed_edges': int(len(pairs))},
            'cascade_size_in_graph': {
                'mean': float(sizes_in_graph.mean()),
                'median': float(np.median(sizes_in_graph))},
            'tie_check': {
                'sharers_with_follow_tie_to_another_sharer':
                    float(np.mean(diag['cosharer_tie'])),
                'random_graph_users_with_tie_to_a_sharer':
                    float(np.mean(diag['random_tie']))}}
    json.dump(meta, open(os.path.join(OUT, 'bundle_meta.json'), 'w'), indent=1)
    print(json.dumps({k: v for k, v in meta.items() if k != 'nodes'}, indent=1))


if __name__ == '__main__':
    main(*sys.argv[1:4])
