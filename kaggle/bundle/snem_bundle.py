"""Compact benchmark bundle from the datasets built by snem-pipeline.

Runs on Kaggle with the snem-pipeline kernel output attached.  Writes
/kaggle/working/bundle.npz + bundle_meta.json: the common graph, the
personas, per-user training-period activity, and every usable test
cascade (ordered participants, timings, root-comment embedding), so
that model calibration can run on a laptop without the raw comments.
"""
import glob, json, os, subprocess, sys, time

import numpy as np
import pandas as pd

MODEL = 'sentence-transformers/all-MiniLM-L6-v2'
MIN_SIZE = 5
OUT = os.environ.get('BUNDLE_OUT', '/kaggle/working')
INPUT = os.environ.get('BUNDLE_IN', '/kaggle/input')
t_start = time.time()


def log(*a):
    print(f'[{time.time() - t_start:6.0f}s]', *a, flush=True)


hit = glob.glob(os.path.join(INPUT, '**', 'fandom_user_index_map.json'),
                recursive=True)
if not hit:
    raise SystemExit('built datasets not found under /kaggle/input')
DATA = os.path.dirname(hit[0])
log('datasets:', DATA, os.listdir(DATA))

# ---- graph nodes: users of the train reply network that have a persona ----
network = json.load(open(os.path.join(DATA, 'fandom_reply_network.json')))
index_map = json.load(open(os.path.join(DATA, 'fandom_user_index_map.json')))
emb_all = np.load(os.path.join(DATA, 'fandom_user_embeddings_v2.npy'))
emb_row = {u: i for i, u in enumerate(index_map)}
present = set(network)
for nbrs in network.values():
    present.update(nbrs)
nodes = sorted(u for u in present if u in emb_row)
idx = {u: i for i, u in enumerate(nodes)}
n = len(nodes)
emb = emb_all[[emb_row[u] for u in nodes]].astype(np.float32)

pairs = {}
for u, nbrs in network.items():
    if u not in idx:
        continue
    i = idx[u]
    for v in nbrs:
        j = idx.get(v)
        if j is not None:
            pairs[(i, j)] = pairs.get((i, j), 0) + 1
edge_replier = np.array([k[0] for k in pairs], dtype=np.int32)
edge_target = np.array([k[1] for k in pairs], dtype=np.int32)
edge_count = np.array(list(pairs.values()), dtype=np.int32)
log(f'graph: {n} users, {len(pairs)} distinct edges')
del network, pairs

# ---- training-period activity per graph user ----
tr = pd.read_csv(os.path.join(DATA, 'fandom_train_may2015.csv'),
                 usecols=['id', 'parent_id', 'author', 'subreddit'], dtype=str)
subs = sorted(tr['subreddit'].unique())
sub_id = {s: i for i, s in enumerate(subs)}
ui = tr['author'].map(idx)
keep = ui.notna()
user_sub = np.zeros((n, len(subs)), dtype=np.int32)
np.add.at(user_sub, (ui[keep].astype(int).to_numpy(),
                     tr.loc[keep, 'subreddit'].map(sub_id).to_numpy()), 1)
ids = tr['id'] if str(tr['id'].iloc[0]).startswith('t1_') else 't1_' + tr['id']
author_of = pd.Series(tr['author'].to_numpy(), index=ids.to_numpy())
author_of = author_of[~author_of.index.duplicated()]
parent_author = tr['parent_id'].map(author_of)
ok = parent_author.notna() & (parent_author != tr['author']) \
    & (tr['author'] != '[deleted]')
recv = parent_author[ok].map(idx).dropna().astype(int)
replies_received = np.bincount(recv.to_numpy(), minlength=n).astype(np.int32)
top = tr['parent_id'].str.startswith('t3_') & keep
top_level = np.bincount(ui[top].astype(int).to_numpy(),
                        minlength=n).astype(np.int32)
log('train activity done')
del tr, ids, author_of, parent_author

# ---- test cascades ----
te = pd.read_csv(os.path.join(DATA, 'fandom_test_may2015.csv'),
                 usecols=['id', 'parent_id', 'author', 'subreddit', 'body',
                          'created_utc'],
                 dtype={'id': str, 'parent_id': str, 'author': str,
                        'subreddit': str, 'body': str})
te = te[te['author'] != '[deleted]'].reset_index(drop=True)
cid = te['id'] if str(te['id'].iloc[0]).startswith('t1_') else 't1_' + te['id']
pos = pd.Series(np.arange(len(te)), index=cid.to_numpy())
pos = pos[~pos.index.duplicated(keep='last')]
parent_pos = te['parent_id'].map(pos)
is_root = parent_pos.isna().to_numpy()
ptr = np.where(is_root, np.arange(len(te)), parent_pos.fillna(0).astype(int))
parent0 = ptr.copy()
while True:                      # pointer jumping to the tree root
    nxt = ptr[ptr]
    if np.array_equal(nxt, ptr):
        break
    ptr = nxt
te['root'] = ptr
te['direct'] = (parent0 == ptr) & ~is_root
te['t'] = pd.to_numeric(te['created_utc'], errors='coerce').fillna(0).astype(np.int64)
sizes = np.bincount(ptr, minlength=len(te))
roots = np.where((sizes >= MIN_SIZE) & is_root)[0]
log(f'{len(roots)} cascades with size >= {MIN_SIZE}')

bad = {'', '[deleted]', '[removed]'}
usable = [r for r in roots
          if te.at[r, 'author'] in idx
          and isinstance(te.at[r, 'body'], str)
          and te.at[r, 'body'].strip() not in bad]
log(f'{len(usable)} usable (root author in graph, root text present)')
usable_set = set(usable)

sub_te = te[te['root'].isin(usable_set)]
grp = sub_te.groupby(['root', 'author']).agg(
    t=('t', 'min'), direct=('direct', 'max'), k=('t', 'size')).reset_index()
grp = grp.sort_values(['root', 't'])
n_total = grp.groupby('root').size()
grp['ui'] = grp['author'].map(idx)

c_root, c_sub, c_t0, c_size, c_ntotal = [], [], [], [], []
offsets, p_idx, p_dt, p_direct, p_k = [0], [], [], [], []
by_root = {r: g for r, g in grp.groupby('root', sort=False)}
for r in usable:
    g = by_root[r]
    s = idx[te.at[r, 'author']]
    t0 = int(te.at[r, 't'])
    gi = g[g['ui'].notna()]
    c_root.append(s)
    c_sub.append(sub_id.get(te.at[r, 'subreddit'], -1))
    c_t0.append(t0)
    c_size.append(int(sizes[r]))
    c_ntotal.append(int(n_total[r]))
    p_idx.extend(gi['ui'].astype(int).tolist())
    p_dt.extend((gi['t'] - t0).tolist())
    p_direct.extend(gi['direct'].tolist())
    p_k.extend(gi['k'].tolist())
    offsets.append(len(p_idx))
log('cascade tables done')

# ---- root-comment embeddings ----
if os.environ.get('BUNDLE_FAKE'):          # local smoke test only
    class SentenceTransformer:
        def __init__(self, *_): pass
        def encode(self, texts, **_):
            v = np.random.default_rng(0).normal(size=(len(texts), emb.shape[1]))
            return v / np.linalg.norm(v, axis=1, keepdims=True)
else:
  try:
    from sentence_transformers import SentenceTransformer
  except ImportError:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q',
                    'sentence-transformers'], check=False)
    from sentence_transformers import SentenceTransformer
enc = SentenceTransformer(MODEL)
texts = [te.at[r, 'body'][:2000] for r in usable]
root_vec = enc.encode(texts, batch_size=256, normalize_embeddings=True,
                      show_progress_bar=False).astype(np.float16)
topic_vec = enc.encode([os.environ.get(
    'BUNDLE_TOPIC', 'Game of Thrones lore and fan theories')],
                       normalize_embeddings=True)[0].astype(np.float32)
log('encoded', root_vec.shape)

np.savez_compressed(
    os.path.join(OUT, 'bundle.npz'),
    emb=emb, edge_replier=edge_replier, edge_target=edge_target,
    edge_count=edge_count, user_sub=user_sub,
    replies_received=replies_received, top_level=top_level,
    c_root=np.array(c_root, np.int32), c_sub=np.array(c_sub, np.int16),
    c_t0=np.array(c_t0, np.int64), c_size=np.array(c_size, np.int32),
    c_ntotal=np.array(c_ntotal, np.int32),
    p_offsets=np.array(offsets, np.int64), p_idx=np.array(p_idx, np.int32),
    p_dt=np.array(p_dt, np.int64), p_direct=np.array(p_direct, bool),
    p_k=np.array(p_k, np.int32), root_vec=root_vec, topic_vec=topic_vec)
with open(os.path.join(OUT, 'bundle_meta.json'), 'w') as f:
    json.dump({'nodes': nodes, 'subreddits': subs, 'min_size': MIN_SIZE,
               'n_cascades': len(usable), 'n_cascades_all': int(len(roots)),
               'model': MODEL}, f)
log('bundle written', os.path.getsize(os.path.join(OUT, 'bundle.npz')) / 1e6, 'MB')
