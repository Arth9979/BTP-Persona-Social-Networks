"""
Semantic Network Epidemic Model v3 (7-State, Improved)
======================================================
Improvements over v2:
  1. Vectorized Monte Carlo — sparse matvec replaces per-neighbor Python loops
  2. Content / meme mutation — meme drifts toward sharers' personas as it spreads
  3. Controversy-aware homophily — negative similarity drives opposition engagement
  4. Softer receiver resonance — sqrt-gate with a floor avoids hard kill-zone
  5. Topic-aware influence — influence = degree × topic alignment
  6. Sigmoid rate mapping — replaces post-hoc uniform clamping
  7. Waning immunity (optional R → S) — SIRS-like dynamics

Revision notes:
  * ODE mass conservation: dI now subtracts the I → B flow (beta_boost * I),
    which was previously added to B without being removed from I.
  * `neighbors_are` selects the orientation of the transmission matrix
    ('targets' = original behaviour, 'sources' = beta_ij as in main.tex).
  * `set_meme()` re-targets an existing model at new content cheaply; the
    B matrix build is vectorised over a precomputed edge list.
  * `run_monte_carlo(..., rng=...)` accepts a numpy Generator for
    reproducible runs (default: the global numpy RNG, as before).

States:
    0  S - Susceptible
    1  E - Exposed (content in feed)
    2  V - Viewer (passive consumption)
    3  P - Passive engager (likes / comments)
    4  I - Active sharer
    5  B - Booster / influencer amplification
    6  R - Recovered / immune
"""

import numpy as np
from typing import Dict, List, Optional, Set
from collections import defaultdict
import scipy.sparse as sp
from scipy.sparse.linalg import eigs, LinearOperator
from scipy.integrate import solve_ivp


STATE_NAMES = ['S', 'E', 'V', 'P', 'I', 'B', 'R']


def _sigmoid(x):
    return 1.0 / (1.0 + np.exp(-np.clip(x, -500, 500)))


def _logit(p):
    p = np.clip(p, 1e-7, 1.0 - 1e-7)
    return np.log(p / (1.0 - p))


class SNEM7State:
    """
    Improved 7-state Semantic Network Epidemic Model.

    All v2 features are preserved. New knobs default to v2-equivalent
    behaviour so the model is **backward-compatible**: pass only the
    original parameters and you get the v2 model.
    """

    def __init__(
        self,
        network_adj: Dict[str, List[str]],
        user_embeddings: Dict[str, np.ndarray],
        meme_vector: np.ndarray,
        influence_scores: Optional[Dict[str, float]] = None,
        edge_weights: Optional[Dict[str, Dict[str, float]]] = None,
        # --- semantic parameters ---
        beta_0: float = 0.005,
        alpha: float = 5.0,
        theta: float = 0.2,
        lambda_h: float = 0.5,
        gamma_0: float = 0.1,
        kappa: float = 0.5,
        # --- base transition rates ---
        epsilon_0: float = 0.3,
        rho_0: float = 0.2,
        mu_0: float = 0.05,
        eta_0: float = 0.4,
        nu_0: float = 0.3,
        zeta_0: float = 0.5,
        tau_0: float = 0.1,
        beta_boost_0: float = 0.1,
        gamma_B_0: float = 0.15,
        eta_B: float = 2.0,
        # --- persona modulation ---
        lambda_epsilon: float = 0.5,
        lambda_nu: float = 0.2,
        lambda_zeta: float = 0.3,
        lambda_b: float = 0.2,
        kappa_tau: float = 0.4,
        kappa_B: float = 0.6,
        # --- content aging ---
        lambda_t: float = 0.0,
        # --- v2 receiver resonance (kept for compat) ---
        use_receiver_resonance: bool = True,
        # ====== NEW v3 parameters ======
        # Softer receiver gate
        psi_floor: float = 0.15,
        receiver_exponent: float = 0.5,
        # Controversy / negative-homophily
        lambda_h_neg: float = 0.0,
        # Topic-aware influence blending
        topic_influence_weight: float = 0.0,
        # Meme mutation rate (0 = no mutation = v2)
        meme_mutation_rate: float = 0.0,
        # Waning immunity R → S rate (0 = permanent = v2)
        omega_0: float = 0.0,
        # Feed exposure (0 = network-only = v3).  Besides exposing their
        # network neighbours, the infectious users jointly expose every
        # susceptible user i with pressure
        #     beta_feed * (psi_i / sum_k psi_k) * (I + eta_B * B)
        # per unit time: the content is visible in a shared feed, each
        # unit of infectiousness produces beta_feed feed exposures per unit
        # time, and who receives them is decided by resonance alone.
        beta_feed: float = 0.0,
        # Optional audience of the feed: non-negative weight per user
        # (dict user -> weight, or array in sorted-user order), e.g. how
        # present the user is in the community where the content was
        # posted.  The feed share becomes a_i psi_i / sum_k a_k psi_k.
        feed_audience=None,
        # Orientation of network_adj. 'targets' (original behaviour):
        # an infectious u exposes the users listed in network_adj[u].
        # 'sources': the users listed in network_adj[u] expose u, i.e.
        # beta_ij (j -> i) exactly as defined in main.tex.
        neighbors_are: str = 'targets',
        verbose: bool = True,
    ):
        if neighbors_are not in ('targets', 'sources'):
            raise ValueError("neighbors_are must be 'targets' or 'sources'")
        self.neighbors_are = neighbors_are
        self.verbose = verbose
        self.network = network_adj
        self.embeddings = user_embeddings
        self.meme = meme_vector.copy()
        self.edge_weights = edge_weights

        self.beta_0 = beta_0
        self.alpha = alpha
        self.theta = theta
        self.lambda_h = lambda_h
        self.lambda_h_neg = lambda_h_neg
        self.gamma_0 = gamma_0
        self.kappa = kappa

        self.epsilon_0 = epsilon_0
        self.rho_0 = rho_0
        self.mu_0 = mu_0
        self.eta_0 = eta_0
        self.nu_0 = nu_0
        self.zeta_0 = zeta_0
        self.tau_0 = tau_0
        self.beta_boost_0 = beta_boost_0
        self.gamma_B_0 = gamma_B_0
        self.eta_B = eta_B

        self.lambda_epsilon = lambda_epsilon
        self.lambda_nu = lambda_nu
        self.lambda_zeta = lambda_zeta
        self.lambda_b = lambda_b
        self.kappa_tau = kappa_tau
        self.kappa_B = kappa_B

        self.lambda_t = lambda_t
        self.use_receiver_resonance = use_receiver_resonance

        self.psi_floor = psi_floor
        self.receiver_exponent = receiver_exponent
        self.topic_influence_weight = topic_influence_weight
        self.meme_mutation_rate = meme_mutation_rate
        self.omega_0 = omega_0
        self.beta_feed = beta_feed
        self.seed_boost = 1.0        # feed-rate multiplier for the seed (root post visibility), fast simulator only
        self.frailty_shape = 0.0     # >0: gamma virality multiplier per cascade (run_monte_carlo_fast)
        self._feed_audience_arg = feed_audience
        self.feed_audience = None

        # --- user mapping ---
        self.users = sorted(
            set(network_adj.keys()) & set(user_embeddings.keys())
        )
        self.n_users = len(self.users)
        self.u2i = {u: i for i, u in enumerate(self.users)}
        self.i2u = {i: u for i, u in enumerate(self.users)}

        # Embedding matrix (n_users × dim)
        self.U = np.array(
            [self.embeddings[self.i2u[i]] for i in range(self.n_users)],
            dtype=np.float64,
        )

        if self.verbose:
            print(f"S-NEM v3 initialized: {self.n_users} users")

        self._build_edge_list()

        # --- influence (improvement #4: topic-aware) ---
        if self.neighbors_are == 'targets':
            degrees = np.array(
                [len(network_adj.get(self.i2u[i], []))
                 for i in range(self.n_users)],
                dtype=np.float64,
            )
        else:
            # Broadcasting power = number of users this user can expose,
            # i.e. how often it appears as a source in someone's list.
            degrees = np.bincount(
                self._edge_v, minlength=self.n_users
            ).astype(np.float64)
        max_deg = degrees.max() if self.n_users else 1.0
        degree_norm = degrees / max(max_deg, 1.0)

        if influence_scores is not None:
            ext = np.array(
                [influence_scores.get(self.i2u[i], 1.0) for i in range(self.n_users)]
            )
            degree_norm = ext / max(ext.mean(), 1e-9)

        self.degree_norm = degree_norm
        self.feed_audience = self._as_user_array(self._feed_audience_arg)
        self._compute_rates()

    # ------------------------------------------------------------------
    # Rate computation
    # ------------------------------------------------------------------

    def set_meme(self, meme_vector: np.ndarray, feed_audience='keep'):
        """Point the model at new content and recompute every
        content-dependent quantity (psi, transition rates, B matrix).
        feed_audience, when given, replaces the feed audience weights
        (None removes them)."""
        self.meme = np.asarray(meme_vector, dtype=np.float64).copy()
        if not (isinstance(feed_audience, str) and feed_audience == 'keep'):
            self.feed_audience = self._as_user_array(feed_audience)
        self._compute_rates()

    def _as_user_array(self, weights):
        if weights is None:
            return None
        if isinstance(weights, dict):
            weights = [weights.get(u, 0.0) for u in self.users]
        weights = np.asarray(weights, dtype=np.float64)
        if weights.shape != (self.n_users,) or (weights < 0).any():
            raise ValueError("feed_audience must be one non-negative "
                             "weight per user")
        return weights

    def _build_edge_list(self, chunk: int = 50_000):
        """Precompute the edge index arrays and persona cosines once.
        Both are independent of the meme, so set_meme() can reuse them."""
        eu, ev, ew = [], [], []
        for u_name, neighbors in self.network.items():
            if u_name not in self.u2i:
                continue
            i = self.u2i[u_name]
            w_row = (self.edge_weights.get(u_name, {})
                     if self.edge_weights is not None else None)
            for v_name in neighbors:
                if v_name not in self.u2i:
                    continue
                eu.append(i)
                ev.append(self.u2i[v_name])
                if w_row is not None:
                    ew.append(w_row.get(v_name, 1.0))

        self._edge_u = np.asarray(eu, dtype=np.int64)
        self._edge_v = np.asarray(ev, dtype=np.int64)
        self._edge_w = (np.asarray(ew, dtype=np.float64)
                        if self.edge_weights is not None else None)

        cos = np.empty(len(eu), dtype=np.float64)
        for s in range(0, len(eu), chunk):
            sl = slice(s, s + chunk)
            cos[sl] = np.einsum(
                'ij,ij->i', self.U[self._edge_u[sl]], self.U[self._edge_v[sl]]
            )
        self._edge_cos = cos

    def _compute_rates(self):
        if self.verbose:
            print("  Computing semantic rates (v3)...")

        cos_sim_meme = self.U @ self.meme
        self.cos_sim_meme = np.clip(cos_sim_meme, -1.0, 1.0)
        self.psi = _sigmoid(self.alpha * (self.cos_sim_meme - self.theta))
        feed_w = (self.psi if self.feed_audience is None
                  else self.psi * self.feed_audience)
        self.feed_share = feed_w / max(float(feed_w.sum()), 1e-12)

        # Improvement #4: topic-aware influence
        w = self.topic_influence_weight
        self.influence_array = self.degree_norm * (
            (1.0 - w) + w * self.psi
        )

        # --- per-user transition rates (improvement #5: sigmoid mapping) ---
        self.gamma = _sigmoid(
            _logit(self.gamma_0) - self.kappa * self.cos_sim_meme
        )
        self.epsilon = _sigmoid(
            _logit(self.epsilon_0) + self.lambda_epsilon * self.psi
        )
        self.rho = _sigmoid(_logit(max(self.rho_0, 1e-6)) + self.psi)
        self.eta = _sigmoid(_logit(max(self.eta_0, 1e-6)) + self.psi)
        self.nu = _sigmoid(
            _logit(self.nu_0) + self.lambda_nu * self.psi
        )
        self.zeta = _sigmoid(
            _logit(self.zeta_0) + self.lambda_zeta * self.psi
        )
        self.tau = _sigmoid(
            _logit(self.tau_0) - self.kappa_tau * self.cos_sim_meme
        )
        self.mu = _sigmoid(
            _logit(max(self.mu_0, 1e-6))
            + self.psi + np.log(np.maximum(self.influence_array, 1e-6))
        )
        self.beta_boost = _sigmoid(
            _logit(max(self.beta_boost_0, 1e-6))
            + self.lambda_b * self.psi
            + np.log(np.maximum(self.influence_array, 1e-6))
        )
        self.gamma_B = _sigmoid(
            _logit(self.gamma_B_0) - self.kappa_B * self.cos_sim_meme
        )

        # Waning immunity rate (improvement #6)
        if self.omega_0 > 0:
            self.omega = self.omega_0 * (1.0 - self.psi)
        else:
            self.omega = np.zeros(self.n_users)

        # Ensure multi-exit states don't exceed 0.95
        self._clamp_rate_sums()

        # --- transmission matrix ---
        self._build_B_matrix()

    def _clamp_rate_sums(self):
        MAX_SUM = 0.95

        for group in [
            [self.epsilon, self.rho, self.mu],        # E exits
            [self.eta, self.nu],                       # V exits
            [self.zeta, self.tau],                     # P exits
            [self.gamma, self.beta_boost],             # I exits
        ]:
            total = sum(group)
            scale = np.where(total > MAX_SUM, MAX_SUM / total, 1.0)
            for arr in group:
                arr *= scale

        self.gamma_B = np.minimum(self.gamma_B, MAX_SUM)
        if self.omega_0 > 0:
            self.omega = np.minimum(self.omega, MAX_SUM)

    def _build_B_matrix(self):
        """Build sparse transmission matrix with controversy-aware homophily
        and softer receiver resonance.

        For each listed pair (u, v in network[u]) the rate is
            ell_v * beta_0 * psi_v * phi_uv * gate(psi_u) * w_uv.
        With neighbors_are='targets' it is stored at B[v, u] (u exposes v,
        the original behaviour); with 'sources' at B[u, v] (v exposes u, so
        v is the sender whose influence and resonance appear in the rate).
        Entry B[r, c] is always "infectious c exposes r", as used by B @ x.
        """
        eu, ev, cos = self._edge_u, self._edge_v, self._edge_cos

        # Improvement #2: controversy-aware homophily
        phi = np.where(
            cos >= 0,
            1.0 + self.lambda_h * cos,
            1.0 + self.lambda_h_neg * np.abs(cos),
        )

        data = self.influence_array[ev] * self.beta_0 * self.psi[ev] * phi

        # Improvement #1: softer receiver resonance
        if self.use_receiver_resonance:
            gate = np.maximum(
                self.psi ** self.receiver_exponent, self.psi_floor
            )
            data = data * gate[eu]

        if self._edge_w is not None:
            data = data * self._edge_w

        # Per-edge rates; the sparse matrix itself is assembled on first
        # use (see the B property) so set_meme() stays cheap.
        self._edge_rate = data
        self._B = None
        self._rate_by_sender = None
        if self.verbose:
            print(f"  B matrix: {len(data)} edges")

    @property
    def B(self):
        if self._B is None:
            if self.neighbors_are == 'targets':
                rows, cols = self._edge_v, self._edge_u
            else:
                rows, cols = self._edge_u, self._edge_v
            self._B = sp.csr_matrix(
                (self._edge_rate, (rows, cols)),
                shape=(self.n_users, self.n_users),
            )
        return self._B

    # ------------------------------------------------------------------
    # R0
    # ------------------------------------------------------------------

    def _reach_through_probability(self):
        eps, rho, mu = self.epsilon, self.rho, self.mu
        eta, nu = self.eta, self.nu
        zeta, tau = self.zeta, self.tau

        p_leave_V = eta + nu
        p_V_to_I = np.where(p_leave_V > 0, eta / p_leave_V, 0.0)
        p_V_to_P = np.where(p_leave_V > 0, nu / p_leave_V, 0.0)

        p_leave_P = zeta + tau
        p_P_to_I = np.where(p_leave_P > 0, zeta / p_leave_P, 0.0)

        p_infectious_from_V = p_V_to_I + p_V_to_P * p_P_to_I
        p_infectious_from_P = p_P_to_I

        p_leave_E = eps + rho + mu
        p_E_to_V = np.where(p_leave_E > 0, eps / p_leave_E, 0.0)
        p_E_to_P = np.where(p_leave_E > 0, rho / p_leave_E, 0.0)
        p_E_to_B = np.where(p_leave_E > 0, mu / p_leave_E, 0.0)

        p_reach = (
            p_E_to_B
            + p_E_to_V * p_infectious_from_V
            + p_E_to_P * p_infectious_from_P
        )
        return np.clip(p_reach, 0.0, 1.0)

    def compute_R0(self):
        p_reach = self._reach_through_probability()
        gamma_eff = np.maximum(self.gamma, 1e-6)
        scale = p_reach / gamma_eff
        B_scaled = self.B.multiply(scale[np.newaxis, :])

        if self.beta_feed > 0:
            # next-generation operator = network part + rank-one feed part
            feed = self.beta_feed * self.feed_share
            B_csr = B_scaled.tocsr()
            op = LinearOperator(
                B_csr.shape, dtype=np.float64,
                matvec=lambda x: B_csr @ np.ravel(x)
                + feed * float(scale @ np.ravel(x)))
            x = np.ones(self.n_users) / np.sqrt(max(self.n_users, 1))
            lam = 0.0
            for _ in range(500):
                y = op.matvec(x)
                new = float(np.linalg.norm(y))
                if new < 1e-15:
                    return 0.0
                x = y / new
                if abs(new - lam) <= 1e-10 * max(new, 1.0):
                    lam = new
                    break
                lam = new
            return lam

        try:
            eigenvalues = eigs(
                B_scaled.tocsc(),
                k=min(6, self.n_users - 2),
                which='LM',
                return_eigenvectors=False,
            )
            return float(np.max(np.abs(eigenvalues)))
        except Exception:
            x = np.random.rand(self.n_users)
            for _ in range(200):
                x_new = B_scaled @ x
                norm = np.linalg.norm(x_new)
                if norm < 1e-15:
                    return 0.0
                x = x_new / norm
            return float(np.linalg.norm(B_scaled @ x))

    # ------------------------------------------------------------------
    # Exact R0 from the next-generation matrix
    # ------------------------------------------------------------------

    def infectious_time(self):
        """y_bar_i: expected infectious time, weighted by eta_B while in
        B, that user i accumulates after being exposed (entering E).

        Follows the linear chain E -> {V, P, B}, V -> {I, P}, P -> {I, R},
        I -> {R, B}, B -> R with this model's per-user rates; y_X is the
        expected time spent in X."""
        y_E = 1.0 / (self.epsilon + self.rho + self.mu)
        y_V = self.epsilon * y_E / (self.eta + self.nu)
        y_P = (self.rho * y_E + self.nu * y_V) / (self.zeta + self.tau)
        y_I = (self.eta * y_V + self.zeta * y_P) / (self.gamma + self.beta_boost)
        y_B = (self.mu * y_E + self.beta_boost * y_I) / self.gamma_B
        return y_I + self.eta_B * y_B

    def compute_R0_exact(self, return_parts: bool = False):
        """Spectral radius of the next-generation matrix of the ODE,

            K = (B + beta_feed * pi 1^T) diag(y_bar),

        where B[i, j] is the rate at which infectious j exposes i, pi the
        feed share and y_bar = infectious_time().  The disease-free state
        is stable iff the returned value is below 1 (at t = 0 when the
        content ages).  compute_R0() is the earlier approximation, which
        ignores the I -> B exit and the time spent in B.

        With return_parts=True also returns the network-only value
        rho(B diag(y_bar)) and the feed-only value beta_feed * pi . y_bar.
        """
        y = self.infectious_time()
        N = self.n_users
        B = self.B.tocsr()
        feed = self.beta_feed * self.feed_share if self.beta_feed > 0 else None

        def radius(with_feed):
            def mv(x):
                x = np.ravel(x) * y
                out = B @ x
                if with_feed:
                    out = out + feed * x.sum()
                return out
            x = np.ones(N) / np.sqrt(max(N, 1))
            lam = 0.0
            for _ in range(5000):
                z = mv(x)
                new = float(np.linalg.norm(z))
                if new < 1e-300:
                    return 0.0
                x = z / new
                if abs(new - lam) <= 1e-12 * max(new, 1e-30):
                    return new
                lam = new
            return lam

        if N <= 400:                       # small: exact dense eigenvalues
            K = B.toarray() * y[np.newaxis, :]
            net = float(np.abs(np.linalg.eigvals(K)).max()) if N else 0.0
            total = net
            if feed is not None:
                total = float(np.abs(np.linalg.eigvals(
                    K + np.outer(feed, y))).max())
        else:
            net = radius(False)
            total = radius(True) if feed is not None else net
        if return_parts:
            feed_only = float(feed @ y) if feed is not None else 0.0
            return total, net, feed_only
        return total

    # ------------------------------------------------------------------
    # ODE simulation (continuous, keeps v2 structure)
    # ------------------------------------------------------------------

    def ode_rhs(self, t, y):
        """Right-hand side of the 7N-dimensional mean-field ODE."""
        N = self.n_users
        S, E = y[:N], y[N:2*N]
        V, P = y[2*N:3*N], y[3*N:4*N]
        I, B_st = y[4*N:5*N], y[5*N:6*N]
        R = y[6*N:]

        decay = self.lambda_t
        age = np.exp(-decay * t) if decay > 0 else 1.0
        infectious = I + self.eta_B * B_st
        raw_lambda = self.B @ infectious * age
        if self.beta_feed > 0:
            raw_lambda = raw_lambda + (self.beta_feed * age
                                       * infectious.sum()) * self.feed_share
        Lambda = 1.0 - np.exp(-raw_lambda)

        dS = -S * Lambda + self.omega * R
        dE = S * Lambda - (self.epsilon + self.rho + self.mu) * E
        dV = self.epsilon * E - (self.eta + self.nu) * V
        dP = self.rho * E + self.nu * V - (self.zeta + self.tau) * P
        # I loses mass to both R (gamma) and B (beta_boost).
        dI = (self.eta * V + self.zeta * P
              - (self.gamma + self.beta_boost) * I)
        dB = self.mu * E + self.beta_boost * I - self.gamma_B * B_st
        dR = (self.gamma * I + self.gamma_B * B_st
              + self.tau * P - self.omega * R)

        return np.concatenate([dS, dE, dV, dP, dI, dB, dR])

    def ode_initial_state(self, seed_user: str):
        """All users susceptible except the seed, which starts in E."""
        N = self.n_users
        seed_idx = self.u2i[seed_user]
        y0 = np.zeros(7 * N)
        y0[:N] = 1.0
        y0[seed_idx] = 0.0
        y0[N + seed_idx] = 1.0
        return y0

    def run_ode(self, seed_user: str, max_time: float = 50.0):
        if seed_user not in self.u2i:
            return None

        N = self.n_users
        sol = solve_ivp(
            self.ode_rhs, (0, max_time), self.ode_initial_state(seed_user),
            t_eval=np.linspace(0, max_time, 100),
            method='RK45', max_step=1.0,
        )
        return {
            't': sol.t.tolist(),
            **{
                STATE_NAMES[k]: np.sum(
                    sol.y[k * N:(k + 1) * N], axis=0
                ).tolist()
                for k in range(7)
            },
        }

    # ------------------------------------------------------------------
    # Monte Carlo — fully vectorized (improvement #9)
    # ------------------------------------------------------------------

    def run_monte_carlo(
        self,
        seed_user: str,
        steps: int = 50,
        n_sims: int = 10,
        return_set: bool = False,
        return_probs: bool = False,
        rng=None,
    ):
        """rng: optional numpy Generator for reproducible runs. When omitted
        the global numpy RNG is used (seed it with np.random.seed)."""
        if rng is None:
            rng = np.random
        if seed_user not in self.u2i:
            if return_probs:
                return {}
            if return_set:
                return set()
            return None

        seed_idx = self.u2i[seed_user]
        N = self.n_users
        decay = self.lambda_t
        mutation = self.meme_mutation_rate
        has_omega = self.omega_0 > 0

        all_trajectories = []
        infection_counts = np.zeros(N, dtype=np.int32)

        # Pre-stack transition thresholds for vectorised draws
        # E exits: [0, eps), [eps, eps+rho), [eps+rho, eps+rho+mu)
        E_t1 = self.epsilon.copy()
        E_t2 = E_t1 + self.rho
        E_t3 = E_t2 + self.mu
        # V exits
        V_t1 = self.eta.copy()
        V_t2 = V_t1 + self.nu
        # P exits
        P_t1 = self.zeta.copy()
        P_t2 = P_t1 + self.tau
        # I exits
        I_t1 = self.gamma.copy()
        I_t2 = I_t1 + self.beta_boost

        B_mat = self.B  # sparse (n_users × n_users)

        for _sim in range(n_sims):
            states = np.zeros(N, dtype=np.int8)
            states[seed_idx] = 1  # E
            ever_active = np.zeros(N, dtype=bool)
            ever_active[seed_idx] = True

            # Per-simulation meme (for mutation)
            if mutation > 0:
                sim_meme = self.meme.copy()
            else:
                sim_meme = None

            trajectory = {s: [] for s in STATE_NAMES}

            for step in range(steps):
                for k, s in enumerate(STATE_NAMES):
                    trajectory[s].append(int(np.sum(states == k)))

                new_states = states.copy()
                age = np.exp(-decay * step) if decay > 0 else 1.0

                # ========== S → E  (vectorized sparse matvec) ==========
                infectious_vec = np.zeros(N, dtype=np.float64)
                mask_I = states == 4
                mask_B = states == 5
                infectious_vec[mask_I] = 1.0
                infectious_vec[mask_B] = self.eta_B

                exposure_pressure = np.asarray(
                    B_mat @ infectious_vec
                ).ravel() * age
                if self.beta_feed > 0:
                    exposure_pressure = exposure_pressure + (
                        self.beta_feed * age * infectious_vec.sum()
                    ) * self.feed_share

                susc_mask = (states == 0) & (exposure_pressure > 0)
                if susc_mask.any():
                    probs = 1.0 - np.exp(-exposure_pressure[susc_mask])
                    flips = rng.random(int(susc_mask.sum())) < probs
                    new_states[np.where(susc_mask)[0][flips]] = 1

                # ========== Internal transitions (vectorized) ==========
                draw = rng.random(N)

                # E → V(2) / P(3) / B(5)
                e_mask = states == 1
                new_states[e_mask & (draw < E_t1)] = 2
                new_states[e_mask & (draw >= E_t1) & (draw < E_t2)] = 3
                new_states[e_mask & (draw >= E_t2) & (draw < E_t3)] = 5

                draw = rng.random(N)
                # V → I(4) / P(3)
                v_mask = states == 2
                new_states[v_mask & (draw < V_t1)] = 4
                new_states[v_mask & (draw >= V_t1) & (draw < V_t2)] = 3

                draw = rng.random(N)
                # P → I(4) / R(6)
                p_mask = states == 3
                new_states[p_mask & (draw < P_t1)] = 4
                new_states[p_mask & (draw >= P_t1) & (draw < P_t2)] = 6

                draw = rng.random(N)
                # I → R(6) / B(5)
                i_mask = states == 4
                new_states[i_mask & (draw < I_t1)] = 6
                new_states[i_mask & (draw >= I_t1) & (draw < I_t2)] = 5

                draw = rng.random(N)
                # B → R(6)
                b_mask = states == 5
                new_states[b_mask & (draw < self.gamma_B)] = 6

                # ========== R → S  (waning immunity, improvement #6) =====
                if has_omega:
                    draw = rng.random(N)
                    r_mask = states == 6
                    new_states[r_mask & (draw < self.omega)] = 0

                # ========== Meme mutation (improvement #3) ===============
                if mutation > 0 and sim_meme is not None:
                    new_sharers = np.where(
                        (new_states == 4) & (states != 4)
                    )[0]
                    if len(new_sharers) > 0:
                        sharer_mean = self.U[new_sharers].mean(axis=0)
                        sim_meme = (
                            (1.0 - mutation) * sim_meme
                            + mutation * sharer_mean
                        )
                        norm = np.linalg.norm(sim_meme)
                        if norm > 1e-9:
                            sim_meme /= norm

                states = new_states
                active_now = (states == 3) | (states == 4) | (states == 5)
                ever_active |= active_now

            all_trajectories.append(trajectory)
            infection_counts += ever_active.astype(np.int32)

        if return_probs:
            return {
                self.i2u[i]: int(infection_counts[i]) / n_sims
                for i in range(N)
                if infection_counts[i] > 0
            }

        if return_set:
            threshold = n_sims / 2
            return {
                self.i2u[i]
                for i in range(N)
                if infection_counts[i] >= threshold
            }

        avg_trajectory = {}
        for state in STATE_NAMES:
            avg_trajectory[state] = np.mean(
                [t[state] for t in all_trajectories], axis=0
            ).tolist()
        return avg_trajectory

    # ------------------------------------------------------------------
    # Monte Carlo on the active set only
    # ------------------------------------------------------------------

    def _sender_index(self):
        """Edges grouped by the user who does the exposing (static)."""
        if getattr(self, '_sender_ptr', None) is None:
            if self.neighbors_are == 'targets':
                sender, receiver = self._edge_u, self._edge_v
            else:
                sender, receiver = self._edge_v, self._edge_u
            order = np.argsort(sender, kind='stable')
            self._sender_order = order
            self._sender_recv = receiver[order]
            self._sender_ptr = np.searchsorted(
                sender[order], np.arange(self.n_users + 1))
        if self._rate_by_sender is None:
            self._rate_by_sender = self._edge_rate[self._sender_order]
        return self._sender_ptr, self._sender_recv, self._rate_by_sender

    def run_monte_carlo_fast(self, seed_user: str, steps: int = 50,
                             n_sims: int = 10, rng=None,
                             max_active: int = 2_000_000,
                             return_exposure: bool = False):
        """The same discrete-time process as run_monte_carlo, simulated
        only for the (simulation, user) pairs that have left S.

        Returns a length-n_users array: the fraction of simulations in
        which each user was ever active (the quantity run_monte_carlo
        reports with return_probs=True).  The two methods agree in
        distribution but consume random numbers differently.

        With return_exposure=True a second array is returned: a low-variance
        estimate of each user's probability of ever being exposed (leaving
        S).  Instead of counting the simulations in which the user was hit,
        it averages the per-step hit probabilities the user faced, which has
        the same expectation (up to second-order terms in the feed pressure)
        and resolves probabilities far below 1 / n_sims.
        """
        if rng is None:
            rng = np.random
        N = self.n_users
        out = np.zeros(N)
        if seed_user not in self.u2i:
            return out
        seed_idx = self.u2i[seed_user]
        ptr, recv, rate = self._sender_index()

        E1 = self.epsilon
        E2 = E1 + self.rho
        E3 = E2 + self.mu
        V1 = self.eta
        V2 = V1 + self.nu
        P1 = self.zeta
        P2 = P1 + self.tau
        I1 = self.gamma
        I2 = I1 + self.beta_boost
        has_omega = self.omega_0 > 0

        feed = self.beta_feed > 0
        if feed:
            cum_psi = np.cumsum(self.feed_share)
            psi_total = float(cum_psi[-1])
        # cascade-level virality (frailty): each simulated cascade multiplies the
        # feed rate by Gamma(shape, 1/shape) (mean 1).  shape = 0 means off.
        fr = getattr(self, 'frailty_shape', 0.0)
        gmul = (rng.gamma(fr, 1.0 / fr, size=n_sims) if fr and fr > 0
                else np.ones(n_sims))
        expo = np.zeros(N) if return_exposure else None
        feed_x = []

        state = np.zeros(n_sims * N, dtype=np.int8)
        ever = np.zeros(n_sims * N, dtype=bool)
        active = np.arange(n_sims, dtype=np.int64) * N + seed_idx
        state[active] = 1
        ever[active] = True
        tfirst = np.zeros(n_sims * N, dtype=np.int32)    # 0 = seed or never

        for step in range(steps):
            if active.size == 0:
                break
            st = state[active]
            node = active % N
            age = np.exp(-self.lambda_t * step) if self.lambda_t > 0 else 1.0

            # ---- S -> E, from the states at the start of the step ----
            new_E = None
            inf = (st == 4) | (st == 5)
            if inf.any():
                nd = node[inf]
                base = active[inf] - nd
                wt = np.where(st[inf] == 5, self.eta_B, 1.0)
                start = ptr[nd]
                cnt = ptr[nd + 1] - start
                total = int(cnt.sum())
                if total > max_active:
                    raise RuntimeError(
                        "run_monte_carlo_fast: the spread is too large for "
                        "the active-set simulator; use run_monte_carlo.")
                if total:
                    rep = np.repeat(np.arange(nd.size), cnt)
                    pos = (np.arange(total)
                           - np.repeat(np.cumsum(cnt) - cnt, cnt) + start[rep])
                    keys = base[rep] + recv[pos]
                    pres = rate[pos] * wt[rep] * age
                    uk, inv = np.unique(keys, return_inverse=True)
                    tot_p = np.bincount(inv.ravel(), weights=pres,
                                        minlength=uk.size)
                    ok = (state[uk] == 0) & (tot_p > 0)
                    uk, tot_p = uk[ok], tot_p[ok]
                    q = 1.0 - np.exp(-tot_p)
                    if expo is not None:
                        np.add.at(expo, uk % N, q)
                    new_E = uk[rng.random(uk.size) < q]

                if feed:
                    wfeed = wt
                    if self.seed_boost != 1.0:       # the root post is shown to a larger audience
                        wfeed = wt * np.where(nd == seed_idx, self.seed_boost, 1.0)
                    x_sim = np.bincount(base // N, weights=wfeed,
                                        minlength=n_sims) * age
                    if expo is not None:
                        feed_x.append(x_sim[x_sim > 0])
                    k = rng.poisson(self.beta_feed * gmul * x_sim)
                    k_total = int(k.sum())
                    if k_total:
                        who = np.searchsorted(
                            cum_psi, rng.random(k_total) * psi_total,
                            side='right')
                        who = np.minimum(who, N - 1)
                        fk = np.repeat(np.arange(n_sims, dtype=np.int64),
                                       k) * N + who
                        fk = np.unique(fk[state[fk] == 0])
                        new_E = fk if new_E is None else np.union1d(new_E, fk)

            # ---- internal transitions (one draw per non-S user) ----
            u = rng.random(active.size)
            new = st.copy()
            m = st == 1
            if m.any():
                n_, u_ = node[m], u[m]
                new[m] = np.where(u_ < E1[n_], 2, np.where(
                    u_ < E2[n_], 3, np.where(u_ < E3[n_], 5, 1)))
            m = st == 2
            if m.any():
                n_, u_ = node[m], u[m]
                new[m] = np.where(u_ < V1[n_], 4,
                                  np.where(u_ < V2[n_], 3, 2))
            m = st == 3
            if m.any():
                n_, u_ = node[m], u[m]
                new[m] = np.where(u_ < P1[n_], 4,
                                  np.where(u_ < P2[n_], 6, 3))
            m = st == 4
            if m.any():
                n_, u_ = node[m], u[m]
                new[m] = np.where(u_ < I1[n_], 6,
                                  np.where(u_ < I2[n_], 5, 4))
            m = st == 5
            if m.any():
                n_, u_ = node[m], u[m]
                new[m] = np.where(u_ < self.gamma_B[n_], 6, 5)
            if has_omega:
                m = st == 6
                if m.any():
                    n_, u_ = node[m], u[m]
                    new[m] = np.where(u_ < self.omega[n_], 0, 6)

            state[active] = new
            _hit = active[(new >= 3) & (new <= 5)]
            _fresh = _hit[~ever[_hit]]
            tfirst[_fresh] = step + 1            # step at which the user first takes part
            ever[_hit] = True
            keep = (new != 0) if has_omega else (new != 6)
            active = active[keep]
            if new_E is not None and new_E.size:
                state[new_E] = 1
                active = np.concatenate([active, new_E])

        self.last_join_steps = tfirst[tfirst > 0]          # join step of every non-seed participant
        self.last_sizes = ever.reshape(n_sims, N).sum(axis=1)   # per-replicate cascade size
        p_active = ever.reshape(n_sims, N).mean(axis=0)
        if not return_exposure:
            return p_active

        if feed and feed_x:
            xs, counts = np.unique(np.round(np.concatenate(feed_x), 6),
                                   return_counts=True)
            c = self.beta_feed * self.feed_share
            if xs.size <= 256:
                for x, k in zip(xs, counts):
                    expo += k * (1.0 - np.exp(-c * x))
            else:                       # very large spread: first order
                expo += c * float(xs @ counts)
        p_exposed = np.clip(expo / n_sims, 0.0, 1.0)
        p_exposed[seed_idx] = 1.0
        return p_active, p_exposed


if __name__ == "__main__":
    print("S-NEM v3 (7-State, Improved) — ready")
    print("Usage: from simulate_semantic_epidemic_v3 import SNEM7State")
