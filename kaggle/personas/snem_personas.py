"""Community-specific personas (multi-interest personas).

For every user with a persona and every subreddit in which they wrote at
least MIN_COMMENTS training comments, the mean MiniLM embedding of those
comments (unit norm).  Runs on Kaggle (GPU) with the snem-pipeline kernel
output attached; writes /kaggle/working/sub_personas.npz + _meta.json.
"""
import glob, json, os, subprocess, sys, time

import numpy as np
import pandas as pd

MODEL = 'sentence-transformers/all-MiniLM-L6-v2'
MIN_COMMENTS = 3
OUT = os.environ.get('BUNDLE_OUT', '/kaggle/working')
INPUT = os.environ.get('BUNDLE_IN', '/kaggle/input')
t_start = time.time()


def log(*a):
    print(f'[{time.time() - t_start:6.0f}s]', *a, flush=True)


hit = glob.glob(os.path.join(INPUT, '**', 'fandom_user_index_map.json'),
                recursive=True)
if not hit:
    raise SystemExit('built datasets not found')
DATA = os.path.dirname(hit[0])
users = json.load(open(os.path.join(DATA, 'fandom_user_index_map.json')))
uid = {u: i for i, u in enumerate(users)}

tr = pd.read_csv(os.path.join(DATA, 'fandom_train_may2015.csv'),
                 usecols=['author', 'subreddit', 'body'], dtype=str)
tr = tr[tr['author'].isin(uid)]
tr = tr[tr['body'].notna()]
tr = tr[tr['body'].str.len() >= 2]
tr = tr[~tr['body'].isin(['[deleted]', '[removed]'])]
subs = sorted(tr['subreddit'].unique())
sid = {s: i for i, s in enumerate(subs)}
key = tr['author'].map(uid).to_numpy() * len(subs) + tr['subreddit'].map(sid).to_numpy()
counts = pd.Series(key).value_counts()
good = counts[counts >= MIN_COMMENTS]
keep = np.isin(key, good.index.to_numpy())
key, texts = key[keep], tr['body'].to_numpy()[keep]
keys_sorted = np.sort(good.index.to_numpy())
slot = np.searchsorted(keys_sorted, key)
log(f'{len(texts)} comments, {len(keys_sorted)} (user, subreddit) personas, '
    f'{len(subs)} subreddits')
del tr

if os.environ.get('BUNDLE_FAKE'):             # local smoke test only
    class SentenceTransformer:
        def __init__(self, *_, **__): pass
        def get_sentence_embedding_dimension(self): return 24
        def encode(self, t, **_):
            v = np.random.default_rng(len(t)).normal(size=(len(t), 24))
            return v / np.linalg.norm(v, axis=1, keepdims=True)
else:
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q',
                        'sentence-transformers'], check=False)
        from sentence_transformers import SentenceTransformer
enc = SentenceTransformer(MODEL)
dim = enc.get_sentence_embedding_dimension()
acc = np.zeros((len(keys_sorted), dim), dtype=np.float32)
CH = 50_000
for a in range(0, len(texts), CH):
    e = enc.encode([t[:1500] for t in texts[a:a + CH]], batch_size=512,
                   normalize_embeddings=True, show_progress_bar=False)
    np.add.at(acc, slot[a:a + CH], np.asarray(e, dtype=np.float32))
    if (a // CH) % 5 == 0:
        log(f'encoded {min(a + CH, len(texts))}/{len(texts)}')
acc /= np.maximum(np.linalg.norm(acc, axis=1, keepdims=True), 1e-12)

np.savez_compressed(
    os.path.join(OUT, 'sub_personas.npz'),
    user=(keys_sorted // len(subs)).astype(np.int32),
    sub=(keys_sorted % len(subs)).astype(np.int16),
    n=good.reindex(keys_sorted).to_numpy().astype(np.int32),
    vec=acc.astype(np.float16))
with open(os.path.join(OUT, 'sub_personas_meta.json'), 'w') as f:
    json.dump({'users': users, 'subreddits': subs,
               'min_comments': MIN_COMMENTS, 'model': MODEL}, f)
log('written', os.path.getsize(os.path.join(OUT, 'sub_personas.npz')) / 1e6, 'MB')
