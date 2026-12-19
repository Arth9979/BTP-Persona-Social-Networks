"""Like-for-like comparison: final S-NEM + feed (re-tuned) against the logistic baselines.

Same calibration cascades (the 1,500-cascade sample used by tune_allocation.py) for every model, same
3,000 evaluation cascades, per-cascade paired bootstrap.  The simulator is run with the settings given;
logistic models: activity + community rate; + content similarity; + prior replies (all); + learned resonance.

    python benchmarks/final_compare.py --bundle-dir <dir> --params <json> --output <json> \
        --theta 0.7 --alpha 10 --cw 0
"""
import argparse, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calibrate_snem as cs
import run_robustness_suite as rs
import learned_baselines as lb

KEYS = ('log_loss', 'auc', 'ap', 'recall_at_k')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True); ap.add_argument('--params', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--n-calib', type=int, default=1500); ap.add_argument('--n-eval', type=int, default=3000)
    ap.add_argument('--n-sims', type=int, default=40); ap.add_argument('--steps', type=int, default=150)
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--scale', type=float, default=0.2); ap.add_argument('--boost', type=float, default=16.0)
    ap.add_argument('--theta', type=float, required=True); ap.add_argument('--alpha', type=float, required=True)
    ap.add_argument('--cw', type=float, required=True)
    ap.add_argument('--logit-neg', type=int, default=300)
    ap.add_argument('--learners', action='store_true', help='also fit GBDT and MLP baselines')
    ap.add_argument('--skip-snem', action='store_true')
    ap.add_argument('--eval-day', type=int, default=0, help='evaluate only cascades started on this May-2015 day (1-31); calibration cascades then exclude that day')
    a = ap.parse_args()
    data = cs.Bundle(a.bundle_dir)
    base = json.load(open(a.params))['snem_feed']['config']
    cfg = {**base, 'beta_feed': base['beta_feed'] * a.scale, 'theta': a.theta, 'alpha': a.alpha, 'community_weight': a.cw}
    is_cal = data.c_t0 < cs.SPLIT_UTC
    if a.eval_day:
        d0 = 1430438400 + (a.eval_day - 1) * 86400          # 1 May 2015 00:00 UTC
        on_day = (data.c_t0 >= d0) & (data.c_t0 < d0 + 86400)
        calib = cs._stream(a.seed, 7).permutation(np.where(is_cal & ~on_day)[0])[:a.n_calib]
        evalc = cs._stream(a.seed, 1).permutation(np.where(on_day)[0])[:a.n_eval]
    else:
        calib = cs._stream(a.seed, 7).permutation(np.where(is_cal)[0])[:a.n_calib]
        evalc = cs._stream(a.seed, 1).permutation(np.where(~is_cal)[0])[:a.n_eval]
    log = lambda s: print(s, flush=True)
    per = {}
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    runner.configure(**cfg); runner.model.seed_boost = a.boost
    t0 = time.time()
    res = cs.evaluate(data, evalc, lambda c, rng: runner.probs(c, rng, a.n_sims, a.steps), a.seed, 71)
    per['S-NEM + feed (re-tuned)'] = {k: res[k] for k in KEYS}
    log(f'S-NEM: ' + ' '.join(f'{k}={np.nanmean(res[k]):.4f}' for k in KEYS) + f' ({time.time()-t0:.0f}s)')
    runner.configure(**{**cfg, 'alpha': 0.0})
    res = cs.evaluate(data, evalc, lambda c, rng: runner.probs(c, rng, a.n_sims, a.steps), a.seed, 72)
    per['S-NEM + feed, resonance off'] = {k: res[k] for k in KEYS}
    log('S-NEM alpha=0: ' + ' '.join(f'{k}={np.nanmean(res[k]):.4f}' for k in KEYS))
    cw = cfg['community_weight']
    fitted = rs.fit_logits(data, calib, cw, a.logit_neg, a.seed, log)
    for name, m in fitted:
        res = cs.evaluate(data, evalc, lambda c, rng, m=m: m.predict(c), a.seed, 73)
        per[name] = {k: res[k] for k in KEYS}
        log(f'{name}: ' + ' '.join(f'{k}={np.nanmean(res[k]):.4f}' for k in KEYS))
    if a.learners:
        for name, m in lb.fit_learners(data, calib, cw, a.logit_neg, a.seed, log):
            res = cs.evaluate(data, evalc, lambda c, rng, m=m: m.predict(c), a.seed, 75)
            per[name] = {k: res[k] for k in KEYS}
            log(f'{name}: ' + ' '.join(f'{k}={np.nanmean(res[k]):.4f}' for k in KEYS))
    res = cs.evaluate(data, evalc, lambda c, rng: data.user_sub[:, data.c_sub[c]] if data.c_sub[c] >= 0 else np.zeros(data.n),
                      a.seed, 74, is_probability=False)
    per['Subreddit activity only'] = {k: res[k] for k in ('auc', 'ap', 'recall_at_k')}
    rng = np.random.default_rng(0)
    B = rng.integers(0, len(evalc), size=(2000, len(evalc)))
    ref = per['S-NEM + feed (re-tuned)']
    out = {'config': cfg, 'boost': a.boost, 'n_calib': len(calib), 'n_eval': len(evalc), 'models': {}}
    for name, r in per.items():
        row = {'mean': {k: float(np.nanmean(v)) for k, v in r.items()}}
        if name != 'S-NEM + feed (re-tuned)':
            row['minus_snem'] = {}
            for k in r:
                d = r[k] - ref[k]
                bs = np.nanmean(np.where(np.isnan(d), np.nan, d)[B], axis=1)
                row['minus_snem'][k] = [float(np.nanmean(d)), *np.percentile(bs, [2.5, 97.5]).tolist()]
        out['models'][name] = row
    json.dump(out, open(a.output, 'w'), indent=1)
    for n, r in out['models'].items():
        print(n, {k: round(v, 4) for k, v in r['mean'].items()}, {k: [round(x, 4) for x in v] for k, v in r.get('minus_snem', {}).items()})


if __name__ == '__main__':
    main()
