"""Robustness of the FINAL Reddit model (feed scale 0.2, seed boost 16, theta 0.9, alpha 10, cw 0.1).

(A) Simulation settings: replicates (n_sims) and horizon (steps).
(B) Funnel variants at the final settings (NOT re-calibrated per variant, so this favours the seven states;
    the fair per-variant recalibration is in results/robustness_states_learned.json, old model).
Paired bootstrap over cascades against the reference row.

    python benchmarks/robustness_final.py --bundle-dir <dir> --params <json> --states-json <json> --output <json>
"""
import argparse, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calibrate_snem as cs
KEYS = ('log_loss', 'auc', 'ap', 'recall_at_k')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle-dir', required=True); ap.add_argument('--params', required=True)
    ap.add_argument('--states-json', required=True); ap.add_argument('--output', required=True)
    ap.add_argument('--n-eval', type=int, default=1500); ap.add_argument('--seed', type=int, default=42)
    a = ap.parse_args()
    data = cs.Bundle(a.bundle_dir)
    base = json.load(open(a.params))['snem_feed']['config']
    cfg = {**base, 'beta_feed': base['beta_feed'] * 0.2, 'theta': 0.9, 'alpha': 10.0, 'community_weight': 0.1}
    is_cal = data.c_t0 < cs.SPLIT_UTC
    evalc = cs._stream(a.seed, 1).permutation(np.where(~is_cal)[0])[:a.n_eval]
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    runner.configure(**cfg); runner.model.seed_boost = 16.0
    B = np.random.default_rng(0).integers(0, len(evalc), size=(2000, len(evalc)))
    def run(n_sims, steps, tag):
        r = cs.evaluate(data, evalc, lambda c, rng: runner.probs(c, rng, n_sims, steps), a.seed, tag)
        return {k: r[k] for k in KEYS}
    def table(rows, ref):
        out = {}
        for n, r in rows.items():
            row = {'mean': {k: float(np.nanmean(v)) for k, v in r.items()}}
            if n != ref:
                row['minus_ref'] = {}
                for k in r:
                    d = r[k] - rows[ref][k]; m = np.nanmean(d[B], axis=1)
                    row['minus_ref'][k] = [float(np.nanmean(d)), *np.percentile(m, [2.5, 97.5]).tolist()]
            out[n] = row
            print(n, {k: round(v, 4) for k, v in row['mean'].items()}, {k: [round(x, 4) for x in v] for k, v in row.get('minus_ref', {}).items()}, flush=True)
        return out
    res = {}
    t0 = time.time()
    rows = {}
    for ns, st in [(40, 150), (20, 150), (80, 150), (40, 100), (40, 250)]:
        rows[f'n_sims={ns}, steps={st}'] = run(ns, st, 90 + ns + st)
        print(f'  ({time.time()-t0:.0f}s)', flush=True)
    res['simulation_settings'] = table(rows, 'n_sims=40, steps=150')
    variants = json.load(open(a.states_json))['states']['variants']
    rows = {}
    for name, v in variants.items():        # order matters: each override set contains the previous one
        runner.configure(**{**cfg, **v['override']}); runner.model.seed_boost = 16.0
        rows[name] = run(40, 150, 95)
        print(f'  {name} ({time.time()-t0:.0f}s)', flush=True)
    res['funnel_variants_final_settings'] = table(rows, 'Seven states (calibrated model)')
    json.dump({'config': cfg, 'n_eval': len(evalc), **res}, open(a.output, 'w'), indent=1)


if __name__ == '__main__':
    main()
