"""BuzzFeed persona variants: build each bundle and score content similarity
within activity strata on the CALIBRATION cascades (used for selection) and on
the evaluation cascades (reported).  Run on Kaggle (internet on, FakeNewsNet attached):

    python kaggle/fakenews/persona_variants.py <fakenewsnet dir> <out dir> [BuzzFeed|PolitiFact]
"""
import glob, json, os, subprocess, sys

D, OUT = sys.argv[1], sys.argv[2]
P = sys.argv[3] if len(sys.argv) > 3 else 'BuzzFeed'
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
MP = 'sentence-transformers/all-mpnet-base-v2'
VARIANTS = {
    'base (MiniLM, log weights)': {},
    'plain mean': {'FNN_PERSONA': 'plain'},
    'smooth 0.5': {'FNN_SMOOTH': '0.5'},
    'smooth 1': {'FNN_SMOOTH': '1'},
    'smooth 2': {'FNN_SMOOTH': '2'},
    'centered': {'FNN_CENTER': '1'},
    'chunked text': {'FNN_CHUNK': '1'},
    'MPNet': {'FNN_MODEL': MP},
    'MPNet + smooth 1': {'FNN_MODEL': MP, 'FNN_SMOOTH': '1'},
    'MiniLM centered + smooth 1': {'FNN_CENTER': '1', 'FNN_SMOOTH': '1'},
}
os.makedirs(OUT, exist_ok=True)
summary = {}
for i, (name, env) in enumerate(VARIANTS.items()):
    b = os.path.join(OUT, f'bundle_{P}_v{i}')
    e = {**os.environ, **env}
    subprocess.run([sys.executable, '-u', os.path.join(HERE, 'fnn_bundle.py'), D, b, P],
                   check=True, env=e, stdout=open(os.path.join(OUT, f'build_v{i}.log'), 'w'),
                   stderr=subprocess.STDOUT)
    r = {'env': env}
    for split in ('calib', 'eval'):
        o = os.path.join(OUT, f'sem_v{i}_{split}.json')
        subprocess.run([sys.executable, os.path.join(REPO, 'benchmarks/semantics_beyond_activity.py'),
                        '--bundle-dir', b, '--output', o, '--split', split, '--n-boot', '1000'],
                       check=True, stdout=subprocess.DEVNULL)
        j = json.load(open(o))
        r[split] = {k: j[k] for k in ('cos(persona, root comment)', 'random score (control)')}
        r[split]['n'] = j['n_cascades']
    summary[name] = r
    c, v = r['calib']['cos(persona, root comment)'], r['eval']['cos(persona, root comment)']
    print(f"{name:30s} calib {c['auc']:.4f} [{c['ci95'][0]:.3f},{c['ci95'][1]:.3f}]  "
          f"eval {v['auc']:.4f} [{v['ci95'][0]:.3f},{v['ci95'][1]:.3f}]", flush=True)
    subprocess.run(['rm', '-rf', b])    # keep the output small
json.dump(summary, open(os.path.join(OUT, f'persona_variants_{P}.json'), 'w'), indent=1)
