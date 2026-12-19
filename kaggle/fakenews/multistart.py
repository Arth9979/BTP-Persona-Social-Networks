"""Multi-start calibration on a follower graph: the same bundle and the same Monte-Carlo seed, the coordinate
descent started from different grid points (start 0 = the default start).  Isolates start-dependence from
Monte-Carlo noise.  Records, for every start, the calibration log-loss, the selected parameters and the
evaluation metrics; the selection rule (lowest calibration log-loss) is applied afterwards.

    python kaggle/fakenews/multistart.py <fakenewsnet dir> <out dir> <PolitiFact|BuzzFeed> <n_starts> [mpnet]
"""
import os, subprocess, sys
D, OUT, P, K = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
mpnet = len(sys.argv) > 5 and sys.argv[5] == 'mpnet'
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
os.makedirs(OUT, exist_ok=True)
env = dict(os.environ)
if mpnet:
    env.update({'FNN_MODEL': 'sentence-transformers/all-mpnet-base-v2', 'FNN_SMOOTH': '1'})
b = os.path.join(OUT, f'bundle_{P}')
subprocess.run([sys.executable, '-u', os.path.join(HERE, 'fnn_bundle.py'), D, b, P], check=True, env=env)
starts = list(range(K))
for i in range(0, len(starts), 4):
    ps = [subprocess.Popen([sys.executable, '-u', os.path.join(REPO, 'benchmarks/run_follower_benchmark.py'),
          '--bundle-dir', b, '--output', os.path.join(OUT, f'ms_{P}_start{s}.json'), '--seed', '7',
          '--random-start', str(s)], stdout=open(os.path.join(OUT, f'start{s}.log'), 'w'),
          stderr=subprocess.STDOUT) for s in starts[i:i + 4]]
    print([p.wait() for p in ps], flush=True)
