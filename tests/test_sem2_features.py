"""Tests for the semester-2 additions to the fast simulator:
seed_boost, last_sizes / last_join_steps, zero feed-audience weights (used as blocking), frailty_shape default.

    python -m pytest -q tests/test_sem2_features.py
"""
import os
import sys

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, '..', 'core'))
sys.path.insert(0, _HERE)

from simulate_semantic_epidemic_v3 import SNEM7State  # noqa: E402
from test_snem_v3_core import make_world, V3_PARAMS  # noqa: E402


def _model(**extra):
    net, emb, meme = make_world(n=120, seed=3)
    return SNEM7State(net, emb, meme, verbose=False, neighbors_are='sources',
                      **{**V3_PARAMS, **extra})


def _mean_size(m, seed_user, n_sims, rng_seed, steps=60):
    m.run_monte_carlo_fast(seed_user, steps=steps, n_sims=n_sims, rng=np.random.default_rng(rng_seed))
    return float(np.mean(m.last_sizes))


def test_defaults_do_not_change_the_simulation():
    a, b = _model(beta_0=0.0, beta_feed=0.02), _model(beta_0=0.0, beta_feed=0.02)
    b.seed_boost, b.frailty_shape = 1.0, 0.0
    s = a.i2u[0]
    pa = a.run_monte_carlo_fast(s, steps=40, n_sims=200, rng=np.random.default_rng(5))
    pb = b.run_monte_carlo_fast(s, steps=40, n_sims=200, rng=np.random.default_rng(5))
    assert np.array_equal(pa, pb)


def test_seed_boost_scales_the_first_generation():
    """Feed-only, strongly sub-critical: E[size] - E[size without feed] is proportional to the boost (D1)."""
    m = _model(beta_0=0.0, beta_feed=0.004)
    s = m.i2u[0]
    m.beta_feed = 0.0
    base = _mean_size(m, s, 400, 1)
    m.beta_feed = 0.004
    gain = {}
    for b in (1.0, 2.0, 4.0):
        m.seed_boost = b
        gain[b] = _mean_size(m, s, 6000, 11) - base
    assert gain[1.0] > 0
    assert abs(gain[2.0] / gain[1.0] - 2.0) < 0.35
    assert abs(gain[4.0] / gain[1.0] - 4.0) < 0.9


def test_join_steps_and_sizes_are_recorded():
    m = _model(beta_0=0.0, beta_feed=0.05)
    m.run_monte_carlo_fast(m.i2u[0], steps=30, n_sims=300, rng=np.random.default_rng(2))
    js = np.asarray(m.last_join_steps)
    assert js.ndim == 1 and js.size > 0
    assert js.min() >= 1 and js.max() <= 30
    assert len(m.last_sizes) == 300 and np.all(np.asarray(m.last_sizes) >= 0)


def test_zero_audience_weight_removes_a_user_from_the_feed():
    m = _model(beta_0=0.0, beta_feed=0.2)
    w = np.ones(len(m.users))
    blocked = np.arange(1, 40)
    w[blocked] = 0.0
    m.set_meme(m.meme, feed_audience=w)
    assert np.allclose(m.feed_share[blocked], 0.0)
    assert abs(m.feed_share.sum() - 1.0) < 1e-9          # remaining shares are renormalised (displacement assumption)
    p_active, p_exposed = m.run_monte_carlo_fast(m.i2u[0], steps=40, n_sims=300, rng=np.random.default_rng(4),
                                                 return_exposure=True)
    assert np.all(p_exposed[blocked] == 0.0)


def test_seed_boost_leaves_exact_r0_unchanged():
    """The boost multiplies only the seed's own first generation, so the next-generation matrix (R0) is not affected (D1)."""
    m = _model(beta_0=0.01, beta_feed=0.05)
    r_before = m.compute_R0_exact()
    m.seed_boost = 16.0
    assert abs(m.compute_R0_exact() - r_before) < 1e-12
