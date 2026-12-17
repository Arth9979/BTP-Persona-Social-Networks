"""Persona-recipe ablation (GPU Kaggle job).

Re-encodes the training comments of the persona users once and builds persona matrices for
  v2 (reproduction check), plain mean, and v2 without each of: consistency, time decay, score, emotion weight.
For every variant except v2 a new benchmark bundle is built (kaggle/bundle/snem_bundle.py) and the final-model comparison
(benchmarks/final_compare.py) is run on it; the original bundle is the v2 reference.

    persona_ablation.py <repo> <out> [n_calib n_eval]
"""
import glob, json, os, subprocess, sys, time
import numpy as np
import pandas as pd
import scipy.sparse as sp

REPO, OUT = sys.argv[1], sys.argv[2]
N_CALIB, N_EVAL = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1000, 2500)
t0 = time.time()
log = lambda *a: print(f'[{time.time() - t0:6.0f}s]', *a, flush=True)
subprocess.call([sys.executable, '-m', 'pip', 'install', '-q', 'vaderSentiment'])
sys.path.insert(0, os.path.join(REPO, 'pipeline'))
import build_datasets as bd                                   # noqa: E402

DATA = None
for f in glob.glob('/kaggle/input/**/fandom_user_index_map.json', recursive=True):
    if os.path.exists(os.path.join(os.path.dirname(f), bd.TRAIN_CSV)):
        DATA = os.path.dirname(f); break
assert DATA, 'pipeline datasets not found'
ORIG_BUNDLE = os.path.dirname(glob.glob('/kaggle/input/**/bundle.npz', recursive=True)[0])
names = json.load(open(os.path.join(DATA, 'fandom_user_index_map.json')))
orig = np.load(os.path.join(DATA, 'fandom_user_embeddings_v2.npy'))
log('data', DATA, 'original bundle', ORIG_BUNDLE, 'users', len(names))

# --- same selection as bd.build_embeddings ---
df = pd.read_csv(os.path.join(DATA, bd.TRAIN_CSV), usecols=['author', 'body', 'created_utc', 'score'])
df['created_utc'] = pd.to_numeric(df['created_utc'], errors='coerce'); df['score'] = pd.to_numeric(df['score'], errors='coerce')
df = df[df['author'] != '[deleted]'].dropna(subset=['author', 'body', 'created_utc', 'score'])
counts = df['author'].value_counts()
active = counts[counts >= bd.EMB_MIN_COMMENTS].head(bd.EMB_MAX_USERS).index
df = df[df['author'].isin(active)]
max_time = df['created_utc'].max()
df = df[df['body'].astype(str).str.len() >= 2]
n = len(df)
authors = sorted(df['author'].unique()); a_index = {a: i for i, a in enumerate(authors)}
aidx = df['author'].map(a_index).to_numpy()
w_time = np.exp(-bd.DELTA * (max_time - df['created_utc'].to_numpy()))
w_score = 1.0 + np.log1p(np.maximum(0.0, df['score'].to_numpy()))
texts = df['body'].astype(str).str.slice(0, 2000).tolist(); del df
log('comments to encode', n, 'authors', len(authors))
sent = bd.make_sentiment()
assert sent is not None, 'vaderSentiment missing'
w_emo = 1.0 + bd.BETA * np.abs(np.fromiter((sent(t) for t in texts), dtype=np.float64, count=n))
enc = bd.make_encoder()
E = np.empty((n, 384), dtype=np.float32)
for s in range(0, n, 100000):
    E[s:s + 100000] = np.asarray(enc(texts[s:s + 100000]), dtype=np.float32)
    log('encoded', min(s + 100000, n), n)
del texts
cols = np.arange(n); n_auth = len(authors)
pooled = lambda w: np.asarray(sp.csr_matrix((w.astype(np.float32), (aidx, cols)), shape=(n_auth, n)) @ E, dtype=np.float64)
base = pooled(np.ones(n)); base /= np.maximum(np.linalg.norm(base, axis=1, keepdims=True), 1e-12)
cos = np.empty(n)
for s in range(0, n, 100000):
    cos[s:s + 100000] = np.einsum('ij,ij->i', E[s:s + 100000], base[aidx[s:s + 100000]])
w_cons = np.maximum(0.0, cos) ** bd.ALPHA
rows = np.array([a_index[a] for a in names])


def persona(w):
    p = pooled(w); p = p / np.maximum(np.linalg.norm(p, axis=1, keepdims=True), 1e-12)
    return p[rows].astype(np.float32)


ones = np.ones(n)
variants = {'plain_mean': ones, 'no_consistency': w_emo * w_time * w_score, 'no_time': w_cons * w_emo * w_score,
            'no_score': w_cons * w_emo * w_time, 'no_emotion': w_cons * w_time * w_score}
v2 = persona(w_cons * w_emo * w_time * w_score)
check = float(np.mean(np.einsum('ij,ij->i', v2, orig)))
log('v2 reproduction: mean cosine to the stored persona', check)
json.dump({'v2_reproduction_mean_cosine': check, 'n_users': len(names), 'n_comments': int(n)}, open(os.path.join(OUT, 'persona_check.json'), 'w'))
pers = {k: persona(w) for k, w in variants.items()}
cross = {k: float(np.mean(np.einsum('ij,ij->i', v, v2))) for k, v in pers.items()}
json.dump(cross, open(os.path.join(OUT, 'persona_cos_to_v2.json'), 'w')); log('cosine to v2', cross)
del E

procs = []
common = ['--params', os.path.join(REPO, 'results/calibrated_cascade_results.params.json'), '--n-calib', str(N_CALIB), '--n-eval', str(N_EVAL),
          '--theta', '0.9', '--alpha', '10', '--cw', '0.1', '--seed', '42', '--logit-neg', '300']
fc = os.path.join(REPO, 'benchmarks/final_compare.py')
procs.append(('v2', subprocess.Popen([sys.executable, '-u', fc, '--bundle-dir', ORIG_BUNDLE, '--output', os.path.join(OUT, 'cmp_v2.json')] + common,
                                      stdout=open(os.path.join(OUT, 'cmp_v2.log'), 'w'), stderr=subprocess.STDOUT)))
for k, P in pers.items():
    vd = f'/kaggle/working/var_{k}'; dd = os.path.join(vd, 'data'); os.makedirs(dd, exist_ok=True)
    for f in os.listdir(DATA):
        if f.startswith('fandom_user_embeddings_v2'):
            continue
        dst = os.path.join(dd, f)
        if not os.path.exists(dst):
            os.symlink(os.path.join(DATA, f), dst)
    np.save(os.path.join(dd, 'fandom_user_embeddings_v2.npy'), P)
    env = {**os.environ, 'BUNDLE_IN': dd, 'BUNDLE_OUT': os.path.join(vd, 'bundle')}
    os.makedirs(env['BUNDLE_OUT'], exist_ok=True)
    log('bundle', k)
    code = subprocess.call([sys.executable, '-u', os.path.join(REPO, 'kaggle/bundle/snem_bundle.py')], env=env)
    assert code == 0 and os.path.exists(os.path.join(vd, 'bundle', 'bundle.npz')), k
    procs.append((k, subprocess.Popen([sys.executable, '-u', fc, '--bundle-dir', os.path.join(vd, 'bundle'), '--output', os.path.join(OUT, f'cmp_{k}.json')] + common,
                                      stdout=open(os.path.join(OUT, f'cmp_{k}.log'), 'w'), stderr=subprocess.STDOUT)))
for k, p in procs:
    log('final_compare', k, 'exit', p.wait())
