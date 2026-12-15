"""
Closed-form results for the feed-only regime of S-NEM (beta_0 = 0, no
content aging, no R -> S).  Companion to supplement/feed_theory.tex; the
main model in simulate_semantic_epidemic_v3.py is not changed.

In this regime a susceptible user i is exposed in a step with probability
1 - exp(-beta_f * pi_i * X), X = (#users in I) + eta_B * (#users in B).
Give every user an Exp(1) threshold Q_i.  User i is exposed as soon as the
accumulated pressure beta_f * pi_i * sum_t X(t) exceeds Q_i, so the final
set is the smallest set C containing the seed with

    Q_i > pi_i * beta_f * sum_{j in C} W_j        for every i not in C,

where W_j is the weighted number of infectious steps of user j
(steps in I + eta_B * steps in B).  Everything below follows from this.
"""
import numpy as np
from scipy.special import gammaln


# --------------------------------------------------------------------
# Infectious time of single users
# --------------------------------------------------------------------

def sample_infectious_time(model, users, rng, max_steps=100_000):
    """One draw of W_j for each entry of `users` (indices; repeats allowed):
    the internal chain E -> {V, P, B}, V -> {I, P}, P -> {I, R},
    I -> {R, B}, B -> R with the model's per-step probabilities.

    Returns (W, steps): W = steps in I + eta_B * steps in B, and the number
    of steps until the user reached R."""
    users = np.asarray(users, dtype=np.int64)
    n = users.size
    state = np.ones(n, dtype=np.int8)                 # 1 = E
    W = np.zeros(n)
    steps = np.zeros(n, dtype=np.int64)
    alive = np.arange(n)
    E1 = model.epsilon
    E2 = E1 + model.rho
    E3 = E2 + model.mu
    V1 = model.eta
    V2 = V1 + model.nu
    P1 = model.zeta
    P2 = P1 + model.tau
    I1 = model.gamma
    I2 = I1 + model.beta_boost
    for _ in range(max_steps):
        if alive.size == 0:
            break
        st, nd = state[alive], users[alive]
        W[alive] += (st == 4) + model.eta_B * (st == 5)
        steps[alive] += 1
        u = rng.random(alive.size)
        new = st.copy()
        m = st == 1
        new[m] = np.where(u[m] < E1[nd[m]], 2, np.where(
            u[m] < E2[nd[m]], 3, np.where(u[m] < E3[nd[m]], 5, 1)))
        m = st == 2
        new[m] = np.where(u[m] < V1[nd[m]], 4,
                          np.where(u[m] < V2[nd[m]], 3, 2))
        m = st == 3
        new[m] = np.where(u[m] < P1[nd[m]], 4,
                          np.where(u[m] < P2[nd[m]], 6, 3))
        m = st == 4
        new[m] = np.where(u[m] < I1[nd[m]], 6,
                          np.where(u[m] < I2[nd[m]], 5, 4))
        m = st == 5
        new[m] = np.where(u[m] < model.gamma_B[nd[m]], 6, 5)
        state[alive] = new
        alive = alive[new != 6]
    else:
        raise RuntimeError("internal chain did not absorb")
    return W, steps


# --------------------------------------------------------------------
# Size law of the branching limit
# --------------------------------------------------------------------

def borel_pmf(R, n_max):
    """P(N = n), n = 1..n_max, for Poisson(R) offspring (all users share one
    deterministic infectious time): the Borel distribution."""
    n = np.arange(1, n_max + 1)
    if R <= 0:
        return (n == 1).astype(float)
    return np.exp((n - 1) * np.log(R * n) - R * n - gammaln(n + 1))


def size_pmf(a, w, n_max, rng, n_mc=4000):
    """Size law of the feed-only branching process,

        P(N = n) = E[ a (a + b_{n-1})^(n-2) exp(-(a + b_{n-1})) ] / (n-1)!,

    a = beta_f * W_seed, b_m = beta_f * (W_1 + ... + W_m), W_k i.i.d. from
    the feed-share mixture.  `a` and `w` are samples of beta_f * W_seed and
    beta_f * W (already multiplied by beta_f); the expectation is a Monte
    Carlo average over n_mc resampled rows.  Returns pmf for n = 1..n_max."""
    a = rng.choice(np.asarray(a, dtype=float), size=n_mc)
    w = np.asarray(w, dtype=float)
    b = np.zeros((n_mc, n_max))
    b[:, 1:] = np.cumsum(rng.choice(w, size=(n_mc, n_max - 1)), axis=1)
    n = np.arange(1, n_max + 1)[None, :]
    tot = a[:, None] + b
    with np.errstate(divide='ignore', invalid='ignore'):
        logp = (np.log(a)[:, None] + (n - 2) * np.log(tot) - tot
                - gammaln(n))
    p = np.where(a[:, None] > 0, np.exp(logp), 0.0)
    p[:, 0] = np.exp(-a)
    return p.mean(axis=0)


def borel_cutoff(R):
    """Tail of the Borel law: P(N = n) ~ n^(-3/2) exp(-n / n_c) / (R sqrt(2 pi));
    returns n_c = 1 / (R - 1 - ln R)."""
    return 1.0 / (R - 1.0 - np.log(R))


# --------------------------------------------------------------------
# Exact finite-population construction
# --------------------------------------------------------------------

def sellke_sizes(pi, pressure, seed, n_sims, rng):
    """Final sizes (seed included) of the feed-only process by the
    threshold construction.  `pressure(users, rng)` returns one draw of
    beta_f * W_j for each user index in `users`."""
    pi = np.asarray(pi, dtype=float)
    others = np.flatnonzero((np.arange(pi.size) != seed) & (pi > 0))
    sizes = np.empty(n_sims, dtype=np.int64)
    for s in range(n_sims):
        thr = rng.exponential(size=others.size) / pi[others]
        order = np.argsort(thr)
        thr = thr[order]
        total = float(pressure(np.array([seed]), rng)[0])
        k = 0
        # users join in threshold order while the pressure reaches them
        while k < thr.size and thr[k] <= total:
            j = np.searchsorted(thr, total, side='right')
            total += float(pressure(others[order[k:j]], rng).sum())
            k = j
        sizes[s] = 1 + k
    return sizes


def final_size_fixed_point(pi, ybar, beta_f, seed, tol=1e-12, max_iter=100_000):
    """Largest solution of z_i = 1 - exp(-pi_i * beta_f * sum_j ybar_j z_j)
    (z_seed = 1): the mean-field final-size equation of the feed-only model.
    Returns (z, omega) with omega = beta_f * sum_j ybar_j z_j."""
    z = np.ones(len(pi))
    for _ in range(max_iter):
        omega = beta_f * float(ybar @ z)
        new = 1.0 - np.exp(-np.asarray(pi) * omega)
        new[seed] = 1.0
        if np.abs(new - z).max() < tol:
            z = new
            break
        z = new
    return z, beta_f * float(ybar @ z)


# --------------------------------------------------------------------
# Both channels (network + feed): the same construction with a matrix
# --------------------------------------------------------------------

def threshold_final_set(T, infectious_time, seed, rng):
    """Final set of the full model (no aging, no R -> S) by thresholds.
    T[i, j] is the pressure infectious user j puts on user i per step
    (network rate plus beta_f * pi_i); `infectious_time(users, rng)` draws
    W_j.  User i joins when sum_j T[i, j] W_j over the users already in
    the set reaches its Exp(1) threshold.  Returns a boolean mask."""
    n = T.shape[0]
    Q = rng.exponential(size=n)
    inside = np.zeros(n, dtype=bool)
    W = np.zeros(n)
    new = np.array([seed])
    while new.size:
        inside[new] = True
        W[new] = infectious_time(new, rng)
        new = np.flatnonzero(~inside & (Q <= T @ W))
    return inside


def final_size_bound(K, seed, tol=1e-12, max_iter=100_000):
    """Largest solution of z = 1 - exp(-K z) with z_seed = 1, where
    K[i, j] = T[i, j] * ybar_j.  For every R0, z_i bounds the probability
    that user i is ever exposed."""
    z = np.ones(K.shape[0])
    for _ in range(max_iter):
        new = 1.0 - np.exp(-(K @ z))
        new[seed] = 1.0
        if np.abs(new - z).max() < tol:
            return new
        z = new
    return z
