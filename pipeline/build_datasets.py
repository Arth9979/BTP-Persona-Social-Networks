"""
Reproducible dataset build for S-NEM
====================================
One script, no hard-coded machine paths, from the public Kaggle dump
(kaggle/reddit-comments-may-2015, database.sqlite) to everything the
benchmarks read from datasets/:

    fandom_train_may2015.csv        comments of 1-24 May 2015 (UTC)
    fandom_test_may2015.csv         comments of 25-31 May 2015 (UTC)
    fandom_reply_network.json       user -> users they replied to (train only)
    fandom_chain_network.json       user -> grandparent authors   (train only)
    fandom_user_embeddings_v2.json  Persona v2 vectors            (train only)
    fandom_user_embeddings_v2.npy / fandom_user_index_map.json

It follows extract_fandoms.py, build_fandom_network.py and
generate_fandom_embeddings_v2.py, with two differences:
  * the temporal train/test split is done here (it was not in the repo);
  * the consistency weight uses the unweighted mean of the user's own
    comment embeddings as baseline, as defined in main.tex, instead of
    reading a separate v1 embedding file.

Usage:
    python pipeline/build_datasets.py --sqlite /path/to/database.sqlite \
        --out datasets
"""

import os
import json
import math
import time
import sqlite3
import argparse
from collections import defaultdict

import numpy as np
import pandas as pd
import scipy.sparse as sp

# Same subreddit list as extract_fandoms.py
FANDOM_SUBREDDITS = [
    'gameofthrones', 'asoiaf', 'breakingbad', 'bettercallsaul',
    'thewalkingdead', 'madmen', 'sherlock', 'doctorwho',
    'arrow', 'TheFlash', 'Shield', 'Daredevil', 'Defenders',
    'community', 'ParksandRec', 'DunderMifflin', 'ModernFamily',
    'bigbangtheory', 'television', 'HouseOfCards', 'OrangeIsTheNewBlack',
    'SiliconValleyHBO', 'TrueDetective', 'fargo', 'HannibalTV',
    'supernatural', 'lost', 'buffy', 'firefly', 'xfiles', 'twinpeaks',
    'arresteddevelopment', 'seinfeld', 'howimetyourmother', 'friends',
    'southpark', 'futurama', 'simpsons', 'familyguy', 'archer',
    'rickandmorty', 'adventuretime', 'mylittlepony', 'thelastairbender',
    'rupaulsdragrace', 'topgear',
    'movies', 'starwars', 'harrypotter', 'marvelstudios', 'DC_Cinematic',
    'comicbooks', 'batman', 'superman', 'avengers', 'lotr', 'tolkienfans',
    'hungergames', 'startrek',
    'anime', 'manga', 'onepiece', 'naruto', 'bleach', 'fairytail',
    'dragonball', 'attackontitan', 'fullmetalalchemist', 'pokemon',
    'gaming', 'leagueoflegends', 'dota2', 'starcraft', 'hearthstone',
    'csgo', 'overwatch', 'minecraft', 'wow', 'runescape', 'destinythegame',
    'skyrim', 'fallout', 'masseffect', 'witcher', 'darksouls', 'zelda',
    'smashbros', 'nintendo', 'ps4', 'xboxone', 'pcmasterrace',
    'grandtheftauto', 'halo', 'callofduty', 'battlefield',
    'books', 'fantasy', 'scifi', 'writing', 'boardgames', 'dnd', 'magicTCG',
]

# Second community set (replication): news, politics and public affairs.
# Matched case-insensitively (see extract_and_split(nocase=True)).
NEWS_SUBREDDITS = [
    'news', 'worldnews', 'politics', 'PoliticalDiscussion', 'NeutralPolitics',
    'Conservative', 'Libertarian', 'Liberal', 'progressive', 'socialism',
    'Anarchism', 'Anarcho_Capitalism', 'democrats', 'Republican',
    'SandersForPresident', 'conspiracy', 'worldpolitics', 'geopolitics',
    'Economics', 'economy', 'business', 'law', 'privacy',
    'europe', 'unitedkingdom', 'ukpolitics', 'canada', 'CanadaPolitics',
    'australia', 'india', 'ireland', 'syriancivilwar', 'UkrainianConflict',
    'TrueReddit', 'changemyview', 'inthenews', 'nottheonion', 'UpliftingNews',
    'offbeat', 'technology', 'science', 'Futurology', 'environment', 'energy',
    'atheism', 'Christianity', 'religion', 'DebateReligion',
    'MensRights', 'Feminism',
]

SUBREDDIT_SETS = {'fandom': FANDOM_SUBREDDITS, 'news': NEWS_SUBREDDITS}

COLUMNS = ['id', 'parent_id', 'author', 'subreddit', 'body',
           'created_utc', 'score']
SPLIT_UTC = 1432512000          # 2015-05-25 00:00:00 UTC: train < split <= test

TRAIN_CSV = 'fandom_train_may2015.csv'
TEST_CSV = 'fandom_test_may2015.csv'

# Persona v2 weighting (generate_fandom_embeddings_v2.py)
ALPHA = 1.0        # consistency steepness
BETA = 0.5         # emotion weight
DELTA = 1e-7       # temporal decay (1/s)
EMB_MIN_COMMENTS = 10
EMB_MAX_USERS = 20000
NET_MIN_COMMENTS = 5


# --------------------------------------------------------------------
# 1. Extract + temporal split
# --------------------------------------------------------------------

def extract_and_split(sqlite_path, out_dir, subreddits=FANDOM_SUBREDDITS,
                      table='May2015', split_utc=SPLIT_UTC,
                      chunksize=250_000, log=print, nocase=False):
    os.makedirs(out_dir, exist_ok=True)
    paths = {'train': os.path.join(out_dir, TRAIN_CSV),
             'test': os.path.join(out_dir, TEST_CSV)}
    counts = {'train': 0, 'test': 0}
    marks = ','.join('?' * len(subreddits))
    query = (f"SELECT {', '.join(COLUMNS)} FROM {table} "
             f"WHERE subreddit {'COLLATE NOCASE ' if nocase else ''}"
             f"IN ({marks})")

    con = sqlite3.connect(f"file:{sqlite_path}?mode=ro", uri=True)
    try:
        first = True
        for chunk in pd.read_sql_query(query, con, params=list(subreddits),
                                       chunksize=chunksize):
            ts = pd.to_numeric(chunk['created_utc'], errors='coerce')
            chunk = chunk[ts.notna()]
            ts = ts[ts.notna()]
            parts = {'train': chunk[ts < split_utc],
                     'test': chunk[ts >= split_utc]}
            for name, part in parts.items():
                part.to_csv(paths[name], mode='w' if first else 'a',
                            header=first, index=False)
                counts[name] += len(part)
            first = False
            log(f"    extracted {counts['train'] + counts['test']} comments")
    finally:
        con.close()
    if first:
        raise RuntimeError("No comments matched the subreddit filter.")
    log(f"  Train: {counts['train']} comments, test: {counts['test']}")
    return counts


# --------------------------------------------------------------------
# 2. Reply / chain networks (training period only)
# --------------------------------------------------------------------

def build_networks(out_dir, min_comments=NET_MIN_COMMENTS, log=print):
    df = pd.read_csv(os.path.join(out_dir, TRAIN_CSV),
                     usecols=['id', 'parent_id', 'author'], dtype=str)
    df = df[df['author'] != '[deleted]'].dropna(subset=['id', 'author'])
    counts = df['author'].value_counts()
    active = set(counts[counts >= min_comments].index)
    log(f"  Active users (>= {min_comments} comments): {len(active)}")

    ids = df['id'].astype(str)
    if not str(ids.iloc[0]).startswith('t1_'):
        ids = 't1_' + ids
    author_of = dict(zip(ids, df['author']))
    parent_of = dict(zip(ids, df['parent_id']))

    reply, chain = defaultdict(list), defaultdict(list)
    n_reply = n_chain = 0
    for user_a, pid in zip(df['author'], df['parent_id']):
        if user_a not in active:
            continue
        user_b = author_of.get(pid)
        if user_b is None or user_b not in active or user_b == user_a:
            continue
        reply[user_a].append(user_b)
        n_reply += 1
        grand = author_of.get(parent_of.get(pid))
        if grand is not None and grand in active and grand != user_a:
            chain[user_a].append(grand)
            n_chain += 1

    with open(os.path.join(out_dir, 'fandom_reply_network.json'), 'w') as f:
        json.dump(reply, f)
    with open(os.path.join(out_dir, 'fandom_chain_network.json'), 'w') as f:
        json.dump(chain, f)
    log(f"  Reply edges: {n_reply} ({len(reply)} users); "
        f"chain edges: {n_chain}")
    return {'active_users': len(active), 'reply_edges': n_reply,
            'chain_edges': n_chain}


# --------------------------------------------------------------------
# 3. Persona v2 embeddings (training period only)
# --------------------------------------------------------------------

def build_embeddings(out_dir, encode_fn, sentiment_fn=None,
                     min_comments=EMB_MIN_COMMENTS, max_users=EMB_MAX_USERS,
                     max_chars=2000, encode_chunk=100_000, log=print):
    """encode_fn(list[str]) -> (n, d) array of unit vectors.
    sentiment_fn(str) -> compound polarity in [-1, 1]; None disables the
    emotion weight (it is then 1 for every comment)."""
    df = pd.read_csv(os.path.join(out_dir, TRAIN_CSV),
                     usecols=['author', 'body', 'created_utc', 'score'])
    df['created_utc'] = pd.to_numeric(df['created_utc'], errors='coerce')
    df['score'] = pd.to_numeric(df['score'], errors='coerce')
    df = df[df['author'] != '[deleted]']
    df = df.dropna(subset=['author', 'body', 'created_utc', 'score'])

    counts = df['author'].value_counts()
    active = counts[counts >= min_comments].head(max_users).index
    df = df[df['author'].isin(active)]
    max_time = df['created_utc'].max()

    body = df['body'].astype(str)
    df = df[body.str.len() >= 2]
    n = len(df)
    authors = sorted(df['author'].unique())
    a_index = {a: i for i, a in enumerate(authors)}
    aidx = df['author'].map(a_index).to_numpy()
    log(f"  Persona users: {len(authors)}; comments to encode: {n}")

    w_time = np.exp(-DELTA * (max_time - df['created_utc'].to_numpy()))
    w_score = 1.0 + np.log1p(np.maximum(0.0, df['score'].to_numpy()))
    texts = df['body'].astype(str).str.slice(0, max_chars).tolist()
    del df

    if sentiment_fn is None:
        log("  WARNING: no sentiment function; emotion weight = 1.")
        w_emo = np.ones(n)
    else:
        t0 = time.time()
        w_emo = 1.0 + BETA * np.abs(
            np.fromiter((sentiment_fn(t) for t in texts), dtype=np.float64,
                        count=n))
        log(f"  Sentiment scored in {time.time() - t0:.0f}s")

    # Encode all comments (kept in memory: n x d float32).
    E = None
    t0 = time.time()
    for s in range(0, n, encode_chunk):
        vecs = np.asarray(encode_fn(texts[s:s + encode_chunk]),
                          dtype=np.float32)
        if E is None:
            E = np.empty((n, vecs.shape[1]), dtype=np.float32)
        E[s:s + len(vecs)] = vecs
        log(f"    encoded {min(s + encode_chunk, n)}/{n} "
            f"({time.time() - t0:.0f}s)")
    del texts

    cols = np.arange(n)
    n_auth = len(authors)

    def pooled(weights):
        M = sp.csr_matrix((weights.astype(np.float32), (aidx, cols)),
                          shape=(n_auth, n))
        return np.asarray(M @ E, dtype=np.float64)

    # Baseline persona: unweighted mean of the user's comments (unit norm).
    base = pooled(np.ones(n))
    base /= np.maximum(np.linalg.norm(base, axis=1, keepdims=True), 1e-12)

    # Consistency weight: max(0, cos(comment, baseline)) ** ALPHA
    cos = np.empty(n)
    for s in range(0, n, encode_chunk):
        sl = slice(s, s + encode_chunk)
        cos[sl] = np.einsum('ij,ij->i', E[sl], base[aidx[sl]])
    w_cons = np.maximum(0.0, cos) ** ALPHA

    W = w_cons * w_emo * w_time * w_score
    total = np.bincount(aidx, weights=W, minlength=n_auth)
    persona = pooled(W)
    keep = total > 0
    persona = persona[keep] / total[keep, None]
    norms = np.linalg.norm(persona, axis=1, keepdims=True)
    persona = persona / np.where(norms > 1e-9, norms, 1.0)
    names = [a for a, k in zip(authors, keep) if k]

    with open(os.path.join(out_dir, 'fandom_user_embeddings_v2.json'), 'w') as f:
        json.dump({a: v.tolist() for a, v in
                   zip(names, persona.astype(np.float32))}, f)
    np.save(os.path.join(out_dir, 'fandom_user_embeddings_v2.npy'),
            persona.astype(np.float32))
    with open(os.path.join(out_dir, 'fandom_user_index_map.json'), 'w') as f:
        json.dump(names, f)
    log(f"  Saved personas for {len(names)} users")
    return {'users': len(names), 'comments_encoded': int(n)}


# --------------------------------------------------------------------
# Default encoder / sentiment
# --------------------------------------------------------------------

def make_encoder(model_path='sentence-transformers/all-MiniLM-L6-v2',
                 device=None, batch_size=512):
    import torch
    from sentence_transformers import SentenceTransformer
    if device is None:
        device = ('cuda' if torch.cuda.is_available()
                  else 'mps' if torch.backends.mps.is_available() else 'cpu')
    print(f"  Encoder device: {device}")
    model = SentenceTransformer(model_path, device=device)

    def encode(texts):
        return model.encode(list(texts), batch_size=batch_size,
                            normalize_embeddings=True,
                            show_progress_bar=False)
    return encode


def make_sentiment():
    try:
        from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
    except ImportError:
        return None
    analyzer = SentimentIntensityAnalyzer()
    return lambda text: analyzer.polarity_scores(text)['compound']


def build_all(sqlite_path, out_dir, encode_fn=None, sentiment_fn='auto',
              log=print, subreddits=FANDOM_SUBREDDITS, nocase=False,
              **emb_kwargs):
    stats, t0 = {}, time.time()
    log(f"[1/3] Extracting comments of {len(subreddits)} subreddits and "
        f"splitting by time...")
    stats['extract'] = extract_and_split(sqlite_path, out_dir, log=log,
                                         subreddits=subreddits, nocase=nocase)
    log("[2/3] Building reply and chain networks (train only)...")
    stats['network'] = build_networks(out_dir, log=log)
    log("[3/3] Building Persona v2 embeddings (train only)...")
    if encode_fn is None:
        encode_fn = make_encoder()
    if sentiment_fn == 'auto':
        sentiment_fn = make_sentiment()
    stats['embeddings'] = build_embeddings(out_dir, encode_fn, sentiment_fn,
                                           log=log, **emb_kwargs)
    stats['emotion_weight_used'] = sentiment_fn is not None
    stats['seconds'] = time.time() - t0
    with open(os.path.join(out_dir, 'build_stats.json'), 'w') as f:
        json.dump(stats, f, indent=2)
    return stats


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Build all S-NEM datasets")
    ap.add_argument('--sqlite', required=True,
                    help="database.sqlite from kaggle/reddit-comments-may-2015")
    ap.add_argument('--out', default=os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'datasets'))
    ap.add_argument('--set', default='fandom', choices=sorted(SUBREDDIT_SETS),
                    help="community set (file names keep the fandom_ prefix)")
    ap.add_argument('--model-path',
                    default='sentence-transformers/all-MiniLM-L6-v2')
    args = ap.parse_args()
    print(json.dumps(build_all(args.sqlite, args.out,
                               encode_fn=make_encoder(args.model_path),
                               subreddits=SUBREDDIT_SETS[args.set],
                               nocase=args.set != 'fandom'),
                     indent=2))
