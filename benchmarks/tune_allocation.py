"""Re-tune the allocation parameters (alpha, theta, community_weight) of the volume-recalibrated
model on a larger calibration set, selecting by calibration log-loss and by calibration average precision.

    python benchmarks/tune_allocation.py --bundle-dir <dir> --params <json> --output <json>
"""
import argparse, itertools, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calibrate_snem as cs
KEYS = ('log_loss', 'auc', 'ap', 'recall_at_k')


def run(runner, data, idx, a, tag):
    res = cs.evaluate(data, idx, lambda c, rng: runner.probs(c, rng, a.n_sims, a.steps), a.seed, tag)
    return {k: res[k] for k in KEYS}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True); ap.add_argument('--params', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--n-calib', type=int, default=1500); ap.add_argument('--n-eval', type=int, default=3000)
    ap.add_argument('--n-sims', type=int, default=40); ap.add_argument('--steps', type=int, default=150)
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--scale', type=float, default=0.2); ap.add_argument('--boost', type=float, default=16.0)
    ap.add_argument('--thetas', default='0.4,0.5,0.6,0.7'); ap.add_argument('--alphas', default='5,10')
    ap.add_argument('--cws', default='0,0.15,0.3')
    a = ap.parse_args()
    data = cs.Bundle(a.bundle_dir)
    base = json.load(open(a.params))['snem_feed']['config']
    base = {**base, 'beta_feed': base['beta_feed'] * a.scale}
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    is_cal = data.c_t0 < cs.SPLIT_UTC
    calib = cs._stream(a.seed, 7).permutation(np.where(is_cal)[0])[:a.n_calib]    # larger, different sample than the 400
    evalc = cs._stream(a.seed, 1).permutation(np.where(~is_cal)[0])[:a.n_eval]
    grid, t0 = {}, time.time()
    for th, al, cw in itertools.product(*[[float(x) for x in s.split(',')] for s in (a.thetas, a.alphas, a.cws)]):
        runner.configure(**{**base, 'theta': th, 'alpha': al, 'community_weight': cw})
        runner.model.seed_boost = a.boost
        r = run(runner, data, calib, a, 61)
        grid[f'{th}|{al}|{cw}'] = {k: float(np.nanmean(v)) for k, v in r.items()}
        print(f'[calib {len(calib)}] theta={th} alpha={al} cw={cw}: ' + ' '.join(f'{k}={grid[f"{th}|{al}|{cw}"][k]:.4f}' for k in KEYS) + f' ({time.time()-t0:.0f}s)', flush=True)
        json.dump({'grid': grid}, open(a.output, 'w'))
    sel = {'logloss': min(grid, key=lambda k: grid[k]['log_loss']), 'ap': max(grid, key=lambda k: grid[k]['ap']),
           'auc': max(grid, key=lambda k: grid[k]['auc'])}
    cur = f"{base['theta']}|{base['alpha']}|{base['community_weight']}"
    print('selected', sel, 'current', cur, flush=True)
    todo = {'current': cur, **{f'best_{k}': v for k, v in sel.items()}}
    per = {}
    for nm, key in todo.items():
        th, al, cw = [float(x) for x in key.split('|')]
        runner.configure(**{**base, 'theta': th, 'alpha': al, 'community_weight': cw})
        runner.model.seed_boost = a.boost
        per[nm] = run(runner, data, evalc, a, 62)
        print(f'[eval {len(evalc)}] {nm} ({key}): ' + ' '.join(f'{k}={np.nanmean(per[nm][k]):.4f}' for k in KEYS), flush=True)
    rng = np.random.default_rng(0)
    B = rng.integers(0, len(evalc), size=(2000, len(evalc)))
    out = {'grid': grid, 'selected': sel, 'current': cur, 'eval': {}}
    for nm in todo:
        row = {'config': todo[nm], 'mean': {k: float(np.nanmean(per[nm][k])) for k in KEYS}}
        if nm != 'current':
            row['minus_current'] = {}
            for k in KEYS:
                d = per[nm][k] - per['current'][k]
                bs = np.nanmean(np.where(np.isnan(d), np.nan, d)[B], axis=1)
                row['minus_current'][k] = [float(np.nanmean(d)), *np.percentile(bs, [2.5, 97.5]).tolist()]
        out['eval'][nm] = row
    json.dump(out, open(a.output, 'w'), indent=1)
    print(json.dumps({k: v.get('minus_current') for k, v in out['eval'].items()}, indent=1))


if __name__ == '__main__':
    main()
