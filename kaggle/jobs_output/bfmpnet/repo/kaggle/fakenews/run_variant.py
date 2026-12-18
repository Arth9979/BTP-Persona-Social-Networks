"""Build the chosen BuzzFeed persona variant and run the follower benchmark for 3 seeds in parallel.
    python kaggle/fakenews/run_variant.py <fakenewsnet dir> <out dir>"""
import os, subprocess, sys
D, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
os.makedirs(OUT, exist_ok=True)
env = {**os.environ, 'FNN_MODEL': 'sentence-transformers/all-mpnet-base-v2', 'FNN_SMOOTH': '1'}
b = os.path.join(OUT, 'bundle_BuzzFeed_mpnet')
subprocess.run([sys.executable, '-u', os.path.join(HERE, 'fnn_bundle.py'), D, b, 'BuzzFeed'], check=True, env=env)
ps = [subprocess.Popen([sys.executable, '-u', os.path.join(REPO, 'benchmarks/run_follower_benchmark.py'),
      '--bundle-dir', b, '--output', os.path.join(OUT, f'follower_BuzzFeed_mpnet_seed{s}.json'), '--seed', str(s)],
      stdout=open(os.path.join(OUT, f'seed{s}.log'), 'w'), stderr=subprocess.STDOUT) for s in (42, 1, 2)]
print([p.wait() for p in ps])
