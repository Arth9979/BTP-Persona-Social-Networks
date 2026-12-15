"""
Self-contained checks for the S-NEM v3 core on a small synthetic graph.
No datasets or sentence-transformer model required.

Run from the repository root with either
    python tests/test_snem_v3_core.py
    pytest tests/test_snem_v3_core.py
"""
import os
import sys

import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'core')
)
from simulate_semantic_epidemic_v3 import SNEM7State  # noqa: E402

V3_PARAMS = dict(
    beta_0=0.05, alpha=5.0, theta=0.1, lambda_h=0.3,
    psi_floor=0.15, receiver_exponent=0.5,
    lambda_h_neg=0.15, topic_influence_weight=0.3,
)


def _unit(x):
    return x / np.linalg.norm(x, axis=-1, keepdims=True)


def make_world(n=60, dim=16, avg_deg=5, seed=0):
    rng = np.random.default_rng(seed)
    names = [f"u{i:03d}" for i in range(n)]
    emb = {u: _unit(rng.normal(size=dim)) for u in names}
    net = {}
    for u in names:
        k = int(rng.integers(1, 2 * avg_deg))
        # sampling with replacement: repeated replies give duplicate edges
        net[u] = [v for v in rng.choice(names, size=k) if v != u]
    meme = _unit(rng.normal(size=dim))
    return net, emb, meme


def reference_B(model):
    """Per-edge loop, as the transmission matrix was originally built."""
    n = model.n_users
    B = np.zeros((n, n))
    for u_name, neighbors in model.network.items():
        if u_name not in model.u2i:
            continue
        i = model.u2i[u_name]
        for v_name in neighbors:
            if v_name not in model.u2i:
                continue
            j = model.u2i[v_name]
            cos_ij = float(np.dot(model.U[i], model.U[j]))
            if cos_ij >= 0:
                phi = 1.0 + model.lambda_h * cos_ij
            else:
                phi = 1.0 + model.lambda_h_neg * abs(cos_ij)
            val = model.influence_array[j] * model.beta_0 * model.psi[j] * phi
            val *= max(model.psi[i] ** model.receiver_exponent,
                       model.psi_floor)
            B[j, i] += val
    return B


def test_default_B_matches_reference_loop():
    net, emb, meme = make_world()
    m = SNEM7State(net, emb, meme, verbose=False, **V3_PARAMS)
    assert np.allclose(m.B.toarray(), reference_B(m), rtol=1e-12, atol=1e-15)


def test_sources_orientation_is_transpose():
    net, emb, meme = make_world()
    # Fixed influence scores so that only the orientation differs.
    infl = {u: 1.0 + (i % 3) for i, u in enumerate(sorted(net))}
    a = SNEM7State(net, emb, meme, influence_scores=infl,
                   verbose=False, **V3_PARAMS)
    b = SNEM7State(net, emb, meme, influence_scores=infl,
                   neighbors_are='sources', verbose=False, **V3_PARAMS)
    assert np.allclose(a.B.toarray().T, b.B.toarray())


def test_sources_orientation_exposes_the_replier():
    # 'b' lists 'a' as its only neighbour: with 'sources', a exposes b.
    emb = {'a': _unit(np.array([1.0, 0.2])), 'b': _unit(np.array([1.0, 0.1]))}
    net = {'a': [], 'b': ['a']}
    meme = _unit(np.array([1.0, 0.0]))
    m = SNEM7State(net, emb, meme, neighbors_are='sources', verbose=False)
    ia, ib = m.u2i['a'], m.u2i['b']
    assert m.B[ib, ia] > 0 and m.B[ia, ib] == 0
    legacy = SNEM7State(net, emb, meme, verbose=False)
    assert legacy.B[ia, ib] == 0  # a has no listed targets -> influence 0


def test_set_meme_matches_fresh_model():
    net, emb, meme = make_world()
    other = _unit(np.random.default_rng(7).normal(size=len(meme)))
    a = SNEM7State(net, emb, meme, verbose=False, **V3_PARAMS)
    a.set_meme(other)
    b = SNEM7State(net, emb, other, verbose=False, **V3_PARAMS)
    assert np.allclose(a.B.toarray(), b.B.toarray())
    for name in ['psi', 'gamma', 'epsilon', 'rho', 'eta', 'nu', 'zeta',
                 'tau', 'mu', 'beta_boost', 'gamma_B']:
        assert np.allclose(getattr(a, name), getattr(b, name)), name


def test_ode_conserves_mass_per_user():
    net, emb, meme = make_world()
    for extra in [dict(), dict(omega_0=0.05), dict(lambda_t=0.05),
                  dict(beta_feed=0.25)]:
        m = SNEM7State(net, emb, meme, verbose=False, **V3_PARAMS, **extra)
        seed = max(net, key=lambda u: len(net[u]))
        sol = solve_ivp(m.ode_rhs, (0, 50.0), m.ode_initial_state(seed),
                        t_eval=np.linspace(0, 50.0, 200), method='RK45',
                        max_step=0.5, rtol=1e-8, atol=1e-10)
        n = m.n_users
        per_user = sol.y.reshape(7, n, -1).sum(axis=0)
        assert np.abs(per_user - 1.0).max() < 1e-8, extra
        assert sol.y.min() > -1e-9, extra
        # the run must actually move mass, otherwise the check is vacuous
        assert sol.y[6 * n:, -1].sum() > 0.5, extra


def test_monte_carlo_reproducible_with_rng():
    net, emb, meme = make_world()
    m = SNEM7State(net, emb, meme, verbose=False, **V3_PARAMS)
    seed = max(net, key=lambda u: len(net[u]))
    r1 = m.run_monte_carlo(seed, steps=20, n_sims=5,
                           rng=np.random.default_rng(3))
    r2 = m.run_monte_carlo(seed, steps=20, n_sims=5,
                           rng=np.random.default_rng(3))
    r3 = m.run_monte_carlo(seed, steps=20, n_sims=5,
                           rng=np.random.default_rng(4))
    assert r1 == r2
    assert r1 != r3
    # population is conserved at every step
    totals = np.sum([r1[s] for s in 'SEVPIBR'], axis=0)
    assert np.allclose(totals, m.n_users)


def test_fast_monte_carlo_matches_dense():
    """The active-set simulator and the dense one are the same process."""
    net, emb, meme = make_world()
    seed = max(net, key=lambda u: len(net[u]))
    for extra in [dict(), dict(neighbors_are='sources'),
                  dict(omega_0=0.05, lambda_t=0.02),
                  dict(beta_feed=0.2), dict(beta_feed=0.4, beta_0=0.0),
                  dict(beta_feed=0.3, feed_audience=np.arange(60) % 3.0)]:
        m = SNEM7State(net, emb, meme, verbose=False,
                       **{**V3_PARAMS, 'beta_0': 0.6, **extra})
        n_sims = 4000
        dense = m.run_monte_carlo(seed, steps=25, n_sims=n_sims,
                                  return_probs=True,
                                  rng=np.random.default_rng(1))
        p_dense = np.array([dense.get(u, 0.0) for u in m.users])
        p_fast = m.run_monte_carlo_fast(seed, steps=25, n_sims=n_sims,
                                        rng=np.random.default_rng(2))
        assert p_fast[m.u2i[seed]] == 1.0
        assert p_dense.sum() > 3.0, extra      # the meme actually spreads
        se = np.sqrt((p_dense * (1 - p_dense) + p_fast * (1 - p_fast))
                     / n_sims) + 1e-9
        z = np.abs(p_dense - p_fast) / se
        assert z.max() < 4.5, (extra, float(z.max()))
        assert abs(p_dense.sum() - p_fast.sum()) < 0.05 * p_dense.sum(), extra


def test_exposure_estimator_matches_simulated_frequency():
    """return_exposure averages hit probabilities instead of counting hits;
    in a small-spread regime it must agree with the plain frequency."""
    net, emb, meme = make_world(n=200, avg_deg=4, seed=3)
    seed = max(net, key=lambda u: len(net[u]))
    # (the estimator ignores that already-infected users cannot be hit
    # by the feed again, so it is only checked while the spread is small)
    for extra in [dict(beta_0=0.15), dict(beta_0=0.05, beta_feed=0.025)]:
        m = SNEM7State(net, emb, meme, verbose=False,
                       **{**V3_PARAMS, **extra})
        n_sims = 6000
        p_act, p_exp = m.run_monte_carlo_fast(
            seed, steps=60, n_sims=n_sims, rng=np.random.default_rng(5),
            return_exposure=True)
        assert p_exp[m.u2i[seed]] == 1.0
        assert 1.2 < p_act.sum() < 6, (extra, p_act.sum())
        assert abs(p_exp.sum() - p_act.sum()) < 0.04 * p_act.sum(), extra
        se = np.sqrt(p_act * (1 - p_act) / n_sims) + 2e-3
        assert (np.abs(p_exp - p_act) / se).max() < 5.0, extra


def test_feed_exposure_reaches_non_neighbours_and_raises_R0():
    net, emb, meme = make_world()
    base = SNEM7State(net, emb, meme, verbose=False, **V3_PARAMS)
    feed = SNEM7State(net, emb, meme, verbose=False, beta_feed=0.25,
                      **V3_PARAMS)
    assert np.allclose(base.B.toarray(), feed.B.toarray())
    assert feed.compute_R0() > base.compute_R0() > 0
    # dense reference for R0 with the rank-one feed term
    scale = feed._reach_through_probability() / np.maximum(feed.gamma, 1e-6)
    K = (feed.B.toarray() + np.outer(feed.beta_feed * feed.psi
                                     / feed.psi.sum(), np.ones(feed.n_users)))         * scale[np.newaxis, :]
    assert abs(feed.compute_R0() - np.abs(np.linalg.eigvals(K)).max()) < 1e-6
    # a network-free model still spreads through the feed
    only = SNEM7State(net, emb, meme, verbose=False,
                      **{**V3_PARAMS, 'beta_0': 0.0}, beta_feed=0.5)
    seed = max(net, key=lambda u: len(net[u]))
    p = only.run_monte_carlo_fast(seed, steps=30, n_sims=300,
                                  rng=np.random.default_rng(0))
    assert p.sum() > 1.5
    # an audience restricts the feed to the users it lists
    aud = {u: float(i % 2) for i, u in enumerate(only.users)}
    only.set_meme(meme, feed_audience=aud)
    out_of_audience = np.arange(only.n_users) % 2 == 0
    assert np.all(only.feed_share[out_of_audience] == 0)
    assert abs(only.feed_share.sum() - 1.0) < 1e-12
    p = only.run_monte_carlo_fast(seed, steps=30, n_sims=300,
                                  rng=np.random.default_rng(0))
    out_of_audience[only.u2i[seed]] = False
    assert p[out_of_audience].sum() == 0 and p.sum() > 1.5


def _linearised_generator(m):
    """Jacobian of the ODE for x = (E, V, P, I, B) at the disease-free
    state, written out block by block (independent of compute_R0_exact)."""
    n = m.n_users
    Bm = m.B.toarray()
    if m.beta_feed > 0:
        Bm = Bm + np.outer(m.beta_feed * m.feed_share, np.ones(n))
    Z, D = np.zeros((n, n)), np.diag
    F = np.block([[Z, Z, Z, Bm, m.eta_B * Bm]] + [[Z] * 5] * 4)
    V = np.block([
        [D(m.epsilon + m.rho + m.mu), Z, Z, Z, Z],
        [-D(m.epsilon), D(m.eta + m.nu), Z, Z, Z],
        [-D(m.rho), -D(m.nu), D(m.zeta + m.tau), Z, Z],
        [Z, -D(m.eta), -D(m.zeta), D(m.gamma + m.beta_boost), Z],
        [-D(m.mu), Z, Z, -D(m.beta_boost), D(m.gamma_B)],
    ])
    return F, V


def test_exact_R0_is_the_ode_threshold():
    net, emb, meme = make_world(n=40)
    for extra in [dict(), dict(neighbors_are='sources'),
                  dict(beta_feed=0.1), dict(beta_0=0.0, beta_feed=0.1)]:
        base = SNEM7State(net, emb, meme, verbose=False,
                          **{**V3_PARAMS, **extra})
        F, V = _linearised_generator(base)
        ngm = np.abs(np.linalg.eigvals(F @ np.linalg.inv(V))).max()
        total, network, feed = base.compute_R0_exact(return_parts=True)
        assert abs(total - ngm) < 1e-9 * max(ngm, 1.0), extra
        assert total >= max(network, feed) - 1e-12, extra
        if extra.get('beta_0') == 0.0:
            assert abs(total - feed) < 1e-12       # rank-one: closed form
        # rescale all transmission so that R0 sits just below / above 1:
        # the linearised ODE must be stable / unstable accordingly
        for target, stable in [(0.9, True), (1.1, False)]:
            growth = np.linalg.eigvals(target / ngm * F - V).real.max()
            assert (growth < 0) == stable, (extra, target, growth)


def _exposure_matrix(m):
    """T[i, j]: pressure that infectious j puts on i (network + feed)."""
    T = m.B.toarray()
    if m.beta_feed > 0:
        T = T + np.outer(m.beta_feed * m.feed_share, np.ones(m.n_users))
    return T


def test_final_size_bound():
    """Theorem (final size): E[size] <= 1^T (I - K)^-1 e_seed when R0 < 1,
    with near-equality when exposure probabilities are small, and the
    closed form 1 + beta_f * y_seed / (1 - R0) for the feed-only model."""
    net, emb, meme = make_world()
    names = sorted(emb)
    for extra, tight in [(dict(beta_0=0.0, beta_feed=0.02), True),
                         (dict(beta_0=0.0, beta_feed=0.07), False),
                         (dict(beta_0=0.02, beta_feed=0.05), False)]:
        m = SNEM7State(net, emb, meme, verbose=False, neighbors_are='sources',
                       **{**V3_PARAMS, **extra})
        y = m.infectious_time()
        K = _exposure_matrix(m) * y[np.newaxis, :]
        r0 = m.compute_R0_exact()
        assert r0 < 1
        total = np.linalg.solve(np.eye(m.n_users) - K.T, np.ones(m.n_users))
        rng = np.random.default_rng(11)
        for seed_name in names[:3]:
            s_idx = m.u2i[seed_name]
            bound = total[s_idx]
            if extra['beta_0'] == 0.0:
                closed = 1 + m.beta_feed * y[s_idx] / (1 - r0)
                assert abs(bound - closed) < 1e-9
            sim = m.run_monte_carlo_fast(seed_name, steps=600, n_sims=6000,
                                         rng=rng).sum()
            assert sim <= bound + 0.03, (extra, sim, bound)
            if tight:
                # the gap is of second order in the exposure probabilities
                assert sim >= bound - 0.25 * (bound - 1), (extra, sim, bound)


def test_live_edge_representation():
    """Lemma (live edges): the exposed set of the simulator has the law of
    the set reachable from the seed in a random digraph in which arc
    j -> i is live iff T_ij * (n_I + eta_B * n_B)_j >= Exp(1), with one
    internal path per user.  This is what makes the spread submodular."""
    net, emb, meme = make_world()
    names = sorted(emb)
    m = SNEM7State(net, emb, meme, verbose=False, neighbors_are='sources',
                   **{**V3_PARAMS, 'beta_0': 0.1}, beta_feed=0.15)
    N = m.n_users
    T = _exposure_matrix(m)
    seed_idx = m.u2i[names[0]]
    n_samples = 4000
    rng = np.random.default_rng(5)

    # one internal path per (sample, user): steps spent in I and in B
    state = np.ones((n_samples, N), dtype=np.int8)        # everyone in E
    n_I = np.zeros((n_samples, N))
    n_B = np.zeros((n_samples, N))
    E1, E2, E3 = m.epsilon, m.epsilon + m.rho, m.epsilon + m.rho + m.mu
    while (state != 6).any():
        n_I += state == 4
        n_B += state == 5
        u = rng.random((n_samples, N))
        new = state.copy()
        k = state == 1
        new[k] = np.where(u < E1, 2, np.where(u < E2, 3,
                          np.where(u < E3, 5, 1)))[k]
        k = state == 2
        new[k] = np.where(u < m.eta, 4, np.where(u < m.eta + m.nu, 3, 2))[k]
        k = state == 3
        new[k] = np.where(u < m.zeta, 4, np.where(u < m.zeta + m.tau, 6, 3))[k]
        k = state == 4
        new[k] = np.where(u < m.gamma, 6,
                          np.where(u < m.gamma + m.beta_boost, 5, 4))[k]
        k = state == 5
        new[k] = np.where(u < m.gamma_B, 6, 5)[k]
        state = new
    load = n_I + m.eta_B * n_B                            # (sample, j)

    reached = np.zeros(N)
    for k in range(n_samples):
        live = T * load[k][np.newaxis, :] >= rng.exponential(size=(N, N))
        seen = np.zeros(N, dtype=bool)
        seen[seed_idx] = True
        frontier = [seed_idx]
        while frontier:
            j = frontier.pop()
            nxt = np.where(live[:, j] & ~seen)[0]
            seen[nxt] = True
            frontier.extend(nxt.tolist())
        reached += seen
    reached /= n_samples

    sim = m.run_monte_carlo_fast(names[0], steps=600, n_sims=n_samples,
                                 rng=np.random.default_rng(6))
    assert reached.sum() > 3                # a non-trivial spread
    assert np.abs(reached - sim).max() < 0.06, np.abs(reached - sim).max()
    assert abs(reached.sum() - sim.sum()) < 0.05 * reached.sum()


def test_subcritical_decay_and_aging():
    """Theorem (decay): with w = (V - F)^-T 1 and L = w . x, the ODE obeys
    dL/dt <= -sum(x) <= -L / max(w) when R0 < 1; with aging the same holds
    from any t1 > t* = ln(R0) / lambda_t for F scaled by exp(-lambda_t t1)."""
    net, emb, meme = make_world()
    names = sorted(emb)
    for extra in [dict(beta_0=0.02, beta_feed=0.05),
                  dict(beta_0=0.2, beta_feed=0.2, lambda_t=0.05)]:
        m = SNEM7State(net, emb, meme, verbose=False, neighbors_are='sources',
                       **{**V3_PARAMS, **extra})
        N = m.n_users
        T, Z, D = _exposure_matrix(m), np.zeros((N, N)), np.diag
        F = np.block([[Z, Z, Z, T, m.eta_B * T]] + [[Z] * 5] * 4)
        V = np.block([
            [D(m.epsilon + m.rho + m.mu), Z, Z, Z, Z],
            [-D(m.epsilon), D(m.eta + m.nu), Z, Z, Z],
            [-D(m.rho), -D(m.nu), D(m.zeta + m.tau), Z, Z],
            [Z, -D(m.eta), -D(m.zeta), D(m.gamma + m.beta_boost), Z],
            [-D(m.mu), Z, Z, -D(m.beta_boost), D(m.gamma_B)]])
        r0 = m.compute_R0_exact()
        t1 = 0.0
        if r0 >= 1:
            assert m.lambda_t > 0
            t1 = np.log(r0) / m.lambda_t + 1.0
        w = np.linalg.solve((V - np.exp(-m.lambda_t * t1) * F).T,
                            np.ones(5 * N))
        assert (w > 0).all()
        sol = solve_ivp(m.ode_rhs, (0, t1 + 100),
                        m.ode_initial_state(names[0]), method='RK45',
                        max_step=0.5, dense_output=True, rtol=1e-8, atol=1e-10)
        ts = np.linspace(t1, t1 + 100, 400)
        x = sol.sol(ts)[N:6 * N]
        L, load = w @ x, x.sum(axis=0)
        assert (np.diff(L) <= 1e-9).all()                 # never increases
        assert (np.gradient(L, ts) + load)[2:-2].max() <= 1e-6
        assert (L <= L[0] * np.exp(-(ts - t1) / w.max()) + 1e-9).all()


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith('test_')]
    for t in tests:
        t()
        print(f"PASS  {t.__name__}")
    print(f"{len(tests)} passed")
