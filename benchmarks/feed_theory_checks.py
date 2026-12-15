"""
Numerical checks for supplement/feed_theory.tex (feed-only regime).

Synthetic (no data needed, about two minutes):
  S1  threshold construction and branching size law against the simulator;
  S2  identifiability: delay rates do not change the size law, and a
      three-state model with the same R0 has the same mean size;
  S3  the benchmark score ranks users exactly by their feed share;
  S4  mean-field ODE against the stochastic process, below and above R0 = 1.
Real data (datasets/bundle and results/ needed):
  R1  ranking identity on evaluation cascades;
  R2  predicted against observed distribution of cascade sizes;
  R3  predicted mean size against 1 / (1 - R0) for the state-ablation runs.

    python benchmarks/feed_theory_checks.py                  # synthetic
    python benchmarks/feed_theory_checks.py --parts S,R      # both
"""
import os
import sys
import json
import time
import argparse

import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import spearmanr

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
sys.path.insert(0, _HERE)
sys.path.insert(0, os.path.join(_ROOT, 'core'))

from simulate_semantic_epidemic_v3 import SNEM7State  # noqa: E402
import feed_theory as ft  # noqa: E402

OFF = 1e-6
BASE = dict(beta_0=0.0, alpha=5.0, theta=0.1, lambda_h=0.3, psi_floor=0.15,
            receiver_exponent=0.5, lambda_h_neg=0.15,
            topic_influence_weight=0.0)
SIR = dict(rho_0=OFF, mu_0=OFF, nu_0=OFF, beta_boost_0=OFF,
           epsilon_0=0.94, eta_0=0.94)


def feed_world(n=400, dim=16, seed=0, **params):
    """Feed-only model on n users with a heterogeneous audience."""
    rng = np.random.default_rng(seed)
    names = [f"u{i:04d}" for i in range(n)]
    v = rng.normal(size=(n, dim))
    emb = {u: x / np.linalg.norm(x) for u, x in zip(names, v)}
    net = {u: [] for u in names}
    meme = rng.normal(size=dim)
    meme /= np.linalg.norm(meme)
    audience = rng.lognormal(sigma=0.8, size=n)
    return SNEM7State(net, emb, meme, verbose=False, neighbors_are='sources',
                      beta_feed=0.01, feed_audience=audience,
                      **{**BASE, **params})


def set_r0(m, r0):
    m.beta_feed = r0 / float(m.feed_share @ m.infectious_time())
    return m.beta_feed


def simulate_sizes(m, seed_idx, n_sims, rng, steps=5000):
    name = m.i2u[seed_idx]
    return np.array([round(m.run_monte_carlo_fast(
        name, steps=steps, n_sims=1, rng=rng).sum()) for _ in range(n_sims)])


def pressure_fn(m):
    return lambda users, rng: m.beta_feed * ft.sample_infectious_time(
        m, users, rng)[0]


def branching_pmf(m, seed_idx, n_max, rng, n_draw=20000):
    a = m.beta_feed * ft.sample_infectious_time(
        m, np.full(n_draw, seed_idx), rng)[0]
    users = rng.choice(m.n_users, size=n_draw, p=m.feed_share)
    w = m.beta_feed * ft.sample_infectious_time(m, users, rng)[0]
    return ft.size_pmf(a, w, n_max, rng)


def describe(sizes):
    sizes = np.asarray(sizes)
    return {'mean': float(sizes.mean()), 'sd': float(sizes.std()),
            'p1': float((sizes == 1).mean()),
            'p_ge5': float((sizes >= 5).mean()),
            'p_ge10': float((sizes >= 10).mean())}


def describe_pmf(p):
    n = np.arange(1, len(p) + 1)
    return {'mean': float(n @ p), 'sd': float(np.sqrt(n ** 2 @ p - (n @ p) ** 2)),
            'p1': float(p[0]), 'p_ge5': float(1 - p[:4].sum()),
            'p_ge10': float(1 - p[:9].sum()), 'mass': float(p.sum())}


def tv(sizes_a, sizes_b, cap=20):
    a = np.bincount(np.minimum(sizes_a, cap), minlength=cap + 1) / len(sizes_a)
    b = np.bincount(np.minimum(sizes_b, cap), minlength=cap + 1) / len(sizes_b)
    return float(0.5 * np.abs(a - b).sum())


# ====================================================================
# Synthetic checks
# ====================================================================

def s1_size_law(log, n_sims=4000):
    out = []
    for r0 in (0.6, 0.85):
        m = feed_world()
        set_r0(m, r0)
        rng = np.random.default_rng(1)
        seed_idx = 7
        sim = simulate_sizes(m, seed_idx, n_sims, rng)
        sel = ft.sellke_sizes(m.feed_share, pressure_fn(m), seed_idx,
                              n_sims, rng)
        pmf = branching_pmf(m, seed_idx, 400, rng)
        n = np.arange(1, 401)
        pairs = float((n * (n - 1) / 2) @ pmf)
        y = m.infectious_time()
        row = {'R0': r0, 'pi_max': float(m.feed_share.max()),
               'simulator': describe(sim), 'threshold': describe(sel),
               'branching': describe_pmf(pmf),
               'mean_formula': 1 + m.beta_feed * y[seed_idx] / (1 - r0),
               'tv_simulator_threshold': tv(sim, sel),
               'coupling_bound': float(m.feed_share.max() * pairs),
               'borel': describe_pmf(ft.borel_pmf(r0, 400))}
        out.append(row)
        log(f"S1 R0={r0}: simulator {row['simulator']}")
        log(f"            threshold {row['threshold']}  TV={row['tv_simulator_threshold']:.3f}")
        log(f"            branching {row['branching']}  mean formula "
            f"{row['mean_formula']:.3f}  coupling bound {row['coupling_bound']:.3f}")
    return out


def s2_identifiability(log, n_sims=4000):
    rng = np.random.default_rng(2)
    seed_idx = 7
    out = {}
    # (a) same beta_f, different delays: E -> V -> I with certainty
    rows = []
    beta = None
    for name, extra in [('fast delay (0.94)', SIR),
                        ('slow delay (0.20)', {**SIR, 'epsilon_0': 0.2,
                                               'eta_0': 0.2})]:
        m = feed_world(**extra)
        if beta is None:
            beta = set_r0(m, 0.7)
        m.beta_feed = beta
        sim = simulate_sizes(m, seed_idx, n_sims, rng)
        w, steps = ft.sample_infectious_time(
            m, rng.choice(m.n_users, size=20000, p=m.feed_share), rng)
        rows.append({'variant': name, 'beta_feed': beta,
                     'R0': float(m.compute_R0_exact()),
                     'mean_infectious_time': float(w.mean()),
                     'mean_steps_exposure_to_recovery': float(steps.mean()),
                     'sizes': sim.tolist(), **describe(sim)})
        log(f"S2a {name}: R0={rows[-1]['R0']:.3f} time to recovery "
            f"{rows[-1]['mean_steps_exposure_to_recovery']:.1f} {describe(sim)}")
    out['delay'] = {'tv': tv(np.array(rows[0]['sizes']),
                             np.array(rows[1]['sizes'])),
                    'rows': [{k: v for k, v in r.items() if k != 'sizes'}
                             for r in rows]}
    log(f"S2a TV between the two size laws: {out['delay']['tv']:.3f}")
    # (b) seven states against S-I-R at the same R0
    rows = []
    for name, extra in [('seven states', {}), ('S-I-R', SIR)]:
        m = feed_world(**extra)
        set_r0(m, 0.7)
        pmf = branching_pmf(m, seed_idx, 600, rng)
        users = rng.choice(m.n_users, size=20000, p=m.feed_share)
        w = ft.sample_infectious_time(m, users, rng)[0]
        rows.append({'variant': name, 'beta_feed': m.beta_feed,
                     'mean_infectious_time': float(w.mean()),
                     'cv_infectious_time': float(w.std() / w.mean()),
                     'offspring_variance': float(
                         0.7 + m.beta_feed ** 2 * w.var()),
                     **describe_pmf(pmf)})
        log(f"S2b {name}: {rows[-1]}")
    out['same_R0'] = rows
    return out


def s3_ranking(log):
    out = []
    ref = None
    for name, extra, r0 in [('seven states, R0=0.6', {}, 0.6),
                            ('seven states, R0=0.9', {}, 0.9),
                            ('S-I-R, R0=0.6', SIR, 0.6)]:
        m = feed_world(**extra)
        set_r0(m, r0)
        rng = np.random.default_rng(3)
        _, p = m.run_monte_carlo_fast(m.i2u[7], steps=3000, n_sims=200,
                                      rng=rng, return_exposure=True)
        keep = np.arange(m.n_users) != 7
        order = np.argsort(-p[keep], kind='stable')
        by_share = np.argsort(-m.feed_share[keep], kind='stable')
        rho = float(spearmanr(p[keep], m.feed_share[keep])[0])
        same = bool(np.array_equal(order, by_share))
        ref = order if ref is None else ref
        out.append({'variant': name, 'spearman_score_vs_share': rho,
                    'identical_order': same,
                    'same_order_as_first_variant': bool(
                        np.array_equal(order, ref))})
        log(f"S3 {name}: Spearman {rho:.6f}, identical order {same}")
    return out


def s4_meanfield(log, n_sims=3000):
    out = []
    for r0 in (0.3, 0.6, 0.9, 1.5, 2.5):
        m = feed_world()
        set_r0(m, r0)
        seed_idx, N = 7, m.n_users
        rng = np.random.default_rng(4)
        sim = simulate_sizes(m, seed_idx, n_sims if r0 < 1 else 600, rng)
        y = m.infectious_time()
        sol = solve_ivp(m.ode_rhs, (0, 4000), m.ode_initial_state(m.i2u[7]),
                        method='LSODA', rtol=1e-8, atol=1e-10)
        ode_size = float(N - sol.y[:N, -1].sum())
        z, _ = ft.final_size_fixed_point(m.feed_share, y, m.beta_feed,
                                         seed_idx)
        big = sim > 0.1 * N
        takeoff = None
        if r0 > 1:          # survival probability of the branching process
            users = rng.choice(N, size=20000, p=m.feed_share)
            w = m.beta_feed * ft.sample_infectious_time(m, users, rng)[0]
            a_seed = m.beta_feed * ft.sample_infectious_time(
                m, np.full(20000, seed_idx), rng)[0]
            q = 0.0
            for _ in range(2000):
                q = float(np.exp(-w * (1 - q)).mean())
            takeoff = float(1 - np.exp(-a_seed * (1 - q)).mean())
        row = {'R0': r0, 'N': N, 'ode_size': ode_size,
               'fixed_point_size': float(z.sum()),
               'mc_mean': float(sim.mean()), 'mc_sd': float(sim.std()),
               'mc_median': float(np.median(sim)),
               'mc_p1': float((sim == 1).mean()),
               'branching_mean': (float(1 + m.beta_feed * y[seed_idx] / (1 - r0))
                                  if r0 < 1 else None),
               'share_large': float(big.mean()),
               'branching_takeoff_probability': takeoff,
               'mc_mean_large': float(sim[big].mean()) if big.any() else None,
               'mc_mean_small': float(sim[~big].mean())}
        out.append(row)
        log(f"S4 {row}")
    return out


# ====================================================================
# Real-data checks
# ====================================================================

def real_checks(log, n_rank=20, n_size=300, n_max=400, seed=11):
    import calibrate_snem as cs
    data = cs.Bundle(os.path.join(_ROOT, 'datasets', 'bundle'))
    params = json.load(open(os.path.join(
        _ROOT, 'results', 'calibrated_cascade_results.params.json')))
    cfg = params['snem_feed']['config']
    runner = cs.SnemRunner(data, {**cs.SNEM_ORIGINAL, 'beta_feed': 0.0})
    runner.configure(**cfg)
    m = runner.model
    pool = np.where(data.c_t0 >= cs.SPLIT_UTC)[0]
    chosen = cs._stream(seed, 0).permutation(pool)
    out = {'config': cfg}

    # ---- R1: benchmark score against feed share ----
    rows = []
    for c in chosen[:n_rank]:
        p = runner.probs(c, cs._stream(seed, 1, int(c)), 30, 150)
        keep = np.arange(data.n) != data.c_root[c]
        share = m.feed_share[keep]
        rho = float(spearmanr(p[keep], share)[0])
        # ties in the score can only come from ties in the share
        o = np.lexsort((np.arange(share.size), -share))
        monotone = bool((np.diff(p[keep][o]) <= 1e-15).all())
        rows.append({'cascade': int(c), 'spearman': rho, 'monotone': monotone})
    out['ranking'] = {'cascades': len(rows),
                      'min_spearman': min(r['spearman'] for r in rows),
                      'all_monotone': all(r['monotone'] for r in rows)}
    log(f"R1 {out['ranking']}")

    # ---- R2: size distribution ----
    sizes = np.array([len(a) for a in data.actual])[pool]
    rng = np.random.default_rng(seed)
    pmf = np.zeros(n_max)
    r0s, pi_max, cv = [], [], []
    for c in chosen[:n_size]:
        runner.probs(c, cs._stream(seed, 2, int(c)), 1, 1)   # point at c
        y = m.infectious_time()
        r0s.append(float(m.beta_feed * (m.feed_share @ y)))
        pi_max.append(float(m.feed_share.max()))
        users = rng.choice(data.n, size=3000, p=m.feed_share)
        w = ft.sample_infectious_time(m, users, rng)[0]
        cv.append(float(w.std() / w.mean()))
        a = ft.sample_infectious_time(
            m, np.full(3000, data.c_root[c]), rng)[0]
        pmf += ft.size_pmf(m.beta_feed * a, m.beta_feed * w, n_max, rng,
                           n_mc=3000)
    pmf /= n_size
    n = np.arange(1, n_max + 1)
    obs = np.bincount(sizes, minlength=n_max + 1)[1:n_max + 1] / len(sizes)

    def tail(p, lo, hi):
        return float(p[hi - 1:].sum() / p[lo - 1:].sum())

    # Borel fitted to the observed tail (sizes >= 5) by maximum likelihood
    grid = np.linspace(0.30, 0.99, 139)
    t = sizes[sizes >= 5]
    ll = []
    for R in grid:
        b = ft.borel_pmf(R, 3000)
        ll.append(np.log(b[np.minimum(t, 3000) - 1]).sum()
                  - len(t) * np.log(b[4:].sum()))
    r_fit = float(grid[int(np.argmax(ll))])
    borel_fit = ft.borel_pmf(r_fit, n_max)
    borel_cal = ft.borel_pmf(float(np.mean(r0s)), n_max)
    out['sizes'] = {
        'evaluation_cascades': int(len(sizes)),
        'observed_mean': float(sizes.mean()),
        'observed_max': int(sizes.max()),
        'model_cascades': n_size,
        'model_R0_mean': float(np.mean(r0s)),
        'model_R0_range': [float(np.min(r0s)), float(np.max(r0s))],
        'model_pi_max_median': float(np.median(pi_max)),
        'model_cv_infectious_time': float(np.mean(cv)),
        'model_mean_size': float(n @ pmf), 'model_mass': float(pmf.sum()),
        'borel_fit_R': r_fit,
        'share_ge5': {'observed': float((sizes >= 5).mean()),
                      'model': float(pmf[4:].sum())},
        'tail_given_ge5': {
            f'>={k}': {'observed': tail(obs, 5, k), 'model': tail(pmf, 5, k),
                       'borel_at_model_R0': tail(borel_cal, 5, k),
                       'borel_fitted': tail(borel_fit, 5, k)}
            for k in (7, 10, 15, 20, 30, 50)},
        'pmf_observed': obs[:60].tolist(), 'pmf_model': pmf[:60].tolist(),
    }
    log(f"R2 {json.dumps({k: v for k, v in out['sizes'].items() if not k.startswith('pmf')}, indent=1)}")

    # ---- R3: state ablation, predicted size against 1 / (1 - R0) ----
    path = os.path.join(_ROOT, 'results', 'robustness_states_learned.json')
    if os.path.exists(path):
        st = json.load(open(path))['states']
        rows = []
        for name, v in st['variants'].items():
            pred = st['summary'][name]['pred_size']
            pred = pred['mean'] if isinstance(pred, dict) else pred
            rows.append({'variant': name,
                         'beta_feed': v['config']['beta_feed'],
                         'infectious_time': v['infectious_time_feed_weighted_mean'],
                         'R0': v['R0_mean'],
                         'one_over_one_minus_R0': 1 / (1 - v['R0_mean']),
                         'simulated_mean_size': float(pred)})
            log(f"R3 {rows[-1]}")
        out['ablation'] = rows
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--parts', default='S')
    ap.add_argument('--output', default=os.path.join(
        _ROOT, 'results', 'feed_theory_checks.json'))
    args = ap.parse_args()
    t0 = time.time()

    def log(msg):
        print(f"[{time.time() - t0:5.0f}s] {msg}", flush=True)

    out = {}
    if os.path.exists(args.output):
        out = json.load(open(args.output))
    parts = args.parts.split(',')
    if 'S' in parts:
        out['S1_size_law'] = s1_size_law(log)
        out['S2_identifiability'] = s2_identifiability(log)
        out['S3_ranking'] = s3_ranking(log)
        out['S4_meanfield'] = s4_meanfield(log)
    if 'R' in parts:
        out['real'] = real_checks(log)
    with open(args.output, 'w') as f:
        json.dump(out, f, indent=1)
    log(f"written {args.output}")


if __name__ == "__main__":
    main()
