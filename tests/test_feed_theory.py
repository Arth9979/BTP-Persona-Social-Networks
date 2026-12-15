"""
Checks for core/feed_theory.py (supplement/feed_theory.tex) on small
synthetic worlds.  Kept apart from tests/test_snem_v3_core.py.

    python tests/test_feed_theory.py
"""
import os
import sys

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, '..', 'core'))
sys.path.insert(0, _HERE)

from simulate_semantic_epidemic_v3 import SNEM7State  # noqa: E402
import feed_theory as ft  # noqa: E402
from test_snem_v3_core import make_world, V3_PARAMS, _exposure_matrix  # noqa: E402


def _model(**extra):
    net, emb, meme = make_world(n=120, seed=3)
    return SNEM7State(net, emb, meme, verbose=False, neighbors_are='sources',
                      **{**V3_PARAMS, **extra})


def _sizes(m, seed, n, rng):
    return np.array([round(m.run_monte_carlo_fast(
        m.i2u[seed], steps=4000, n_sims=1, rng=rng).sum()) for _ in range(n)])


def test_borel_and_general_size_law():
    """The size law reduces to the Borel distribution for a deterministic
    infectious time, sums to one and has mean 1 / (1 - R)."""
    rng = np.random.default_rng(0)
    for R in (0.3, 0.7):
        b = ft.borel_pmf(R, 4000)
        n = np.arange(1, 4001)
        assert abs(b.sum() - 1) < 1e-6
        assert abs(n @ b - 1 / (1 - R)) < 1e-3
        g = ft.size_pmf([R], [R], 60, rng, n_mc=8)
        assert np.allclose(g, b[:60], rtol=1e-9, atol=1e-12)


def test_infectious_time_mean():
    """Sampled W_j has mean y_bar_j (infectious_time())."""
    m = _model(beta_0=0.0, beta_feed=0.03)
    rng = np.random.default_rng(1)
    users = np.repeat(np.arange(5), 40000)
    w = ft.sample_infectious_time(m, users, rng)[0].reshape(5, -1).mean(axis=1)
    assert np.allclose(w, m.infectious_time()[:5], rtol=0.03)


def test_threshold_construction_matches_simulator():
    """Feed only and both channels: the threshold construction and the
    simulator give the same size distribution."""
    for extra in (dict(beta_0=0.0, beta_feed=0.05),
                  dict(beta_0=0.03, beta_feed=0.03)):
        m = _model(**extra)
        rng = np.random.default_rng(2)
        seed, n = 4, 3000
        draw = lambda users, rng: ft.sample_infectious_time(m, users, rng)[0]
        T = _exposure_matrix(m)
        thr = np.array([ft.threshold_final_set(T, draw, seed, rng).sum()
                        for _ in range(n)])
        sim = _sizes(m, seed, n, rng)
        se = np.sqrt(thr.var() / n + sim.var() / n)
        assert abs(thr.mean() - sim.mean()) < 4 * se, (extra, thr.mean(), sim.mean())
        assert abs((thr == 1).mean() - (sim == 1).mean()) < 0.05
        if extra['beta_0'] == 0.0:
            sel = ft.sellke_sizes(m.feed_share,
                                  lambda u, r: m.beta_feed * draw(u, r),
                                  seed, n, rng)
            assert abs(sel.mean() - sim.mean()) < 4 * se


def test_fixed_point_bounds_exposure_for_any_R0():
    """z <= largest solution of z = 1 - exp(-K z), below and above R0 = 1,
    and that solution is below the linear bound when R0 < 1."""
    for extra in (dict(beta_0=0.02, beta_feed=0.04),
                  dict(beta_0=0.05, beta_feed=0.25)):
        m = _model(**extra)
        y = m.infectious_time()
        K = _exposure_matrix(m) * y[np.newaxis, :]
        seed = 4
        z = ft.final_size_bound(K, seed)
        rng = np.random.default_rng(5)
        p = m.run_monte_carlo_fast(m.i2u[seed], steps=4000, n_sims=4000,
                                   rng=rng)
        assert p.sum() <= z.sum() + 0.05 * z.sum() ** 0.5 + 0.05
        assert (p <= z + 4 * np.sqrt(z * (1 - z) / 4000) + 0.01).all()
        if m.compute_R0_exact() < 1:
            e = np.zeros(m.n_users)
            e[seed] = 1
            lin = np.linalg.solve(np.eye(m.n_users) - K, e)
            assert (z <= lin + 1e-9).all()


def test_score_ranks_by_feed_share():
    """Feed only: the low-variance exposure score is a strictly increasing
    function of the feed share, whatever the rates."""
    orders = []
    for extra in (dict(beta_feed=0.03), dict(beta_feed=0.08),
                  dict(beta_feed=0.05, rho_0=1e-6, mu_0=1e-6, nu_0=1e-6,
                       beta_boost_0=1e-6)):
        m = _model(beta_0=0.0, **extra)
        rng = np.random.default_rng(6)
        _, p = m.run_monte_carlo_fast(m.i2u[4], steps=2000, n_sims=100,
                                      rng=rng, return_exposure=True)
        keep = np.arange(m.n_users) != 4
        order = np.argsort(-p[keep], kind='stable')
        assert np.array_equal(order,
                              np.argsort(-m.feed_share[keep], kind='stable'))
        orders.append(order)
    assert all(np.array_equal(orders[0], o) for o in orders[1:])


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith('test_')]
    for t in tests:
        t()
        print(f"ok  {t.__name__}")
    print(f"{len(tests)} passed")
