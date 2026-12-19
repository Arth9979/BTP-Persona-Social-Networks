"""Stronger learned baselines than the logistic models: gradient-boosted trees and an MLP.

Same training rows and weights as the logistic baselines (benchmarks/run_robustness_suite.Logit.design:
every participant of the calibration cascades plus a random sample of non-participants, weighted back
to the full population), same features.  Models:

  GBDT (scalar features)        histogram gradient boosting on the six scalar features
  GBDT (+ resonance products)   the same plus the 384 elementwise products persona x meme
  MLP (+ resonance products)    2-layer MLP (128, 64) on all 390 standardised features

    used by benchmarks/final_compare.py --learners
"""
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.neural_network import MLPClassifier
import run_robustness_suite as rs
import calibrate_snem as cs


class Learned:
    def __init__(self, data, kind, cw):
        self.data, self.kind, self.cw = data, kind, cw
        learned = kind != 'gbdt_scalar'
        self.lg = rs.Logit(data, [0, 1, 2, 3, 4, 5], learned, cw)

    def fit(self, cascades, n_neg, seed, log):
        rng = cs._stream(seed, 55, len(cascades))
        X, y, w, g = self.lg.design(cascades, n_neg, rng)
        self.mu, self.sd = X.mean(0), np.maximum(X.std(0), 1e-6)
        X = ((X - self.mu) / self.sd).astype(np.float32)
        w = w / w.mean()
        ids = np.unique(g)
        hold = np.isin(g, rng.permutation(ids)[:max(len(ids) // 5, 1)])
        if self.kind.startswith('gbdt'):
            self.m = HistGradientBoostingClassifier(
                max_iter=300 if self.kind == 'gbdt_scalar' else 150, learning_rate=0.06,
                max_leaf_nodes=31, min_samples_leaf=50, l2_regularization=1.0,
                early_stopping=True, validation_fraction=0.15, n_iter_no_change=15,
                random_state=seed)
            self.m.fit(X, y, sample_weight=w)
            log(f'    {self.kind}: {self.m.n_iter_} trees, {len(y)} rows')
        else:
            # unweighted fit on the sampled rows, then prior correction of the logit by the
            # weight ratio (a weighted MLP with weights ~500 on negatives does not train)
            self.m = MLPClassifier(hidden_layer_sizes=(128, 64), alpha=1e-3, batch_size=2048,
                                   early_stopping=True, n_iter_no_change=4, max_iter=25,
                                   random_state=seed)
            self.m.fit(X, y)
            self.logW = float(np.log(w[y == 0].mean() / w[y == 1].mean()))
            log(f'    mlp: {self.m.n_iter_} epochs, {len(y)} rows, log weight ratio {self.logW:.2f}')
        return self

    def predict(self, c):
        X = ((self.lg.features(c) - self.mu) / self.sd).astype(np.float32)
        p = self.m.predict_proba(X)[:, 1]
        if self.kind == 'mlp_rich':
            p = np.clip(p, 1e-9, 1 - 1e-9)
            p = 1.0 / (1.0 + np.exp(-(np.log(p / (1 - p)) - self.logW)))
        p[self.data.c_root[c]] = 1.0
        return p


LEARNERS = [('GBDT (scalar features)', 'gbdt_scalar'),
            ('GBDT (+ resonance products)', 'gbdt_rich'),
            ('MLP (+ resonance products)', 'mlp_rich')]


def fit_learners(data, cascades, cw, n_neg, seed, log):
    import os
    only = os.environ.get('LEARNERS_ONLY', '')
    return [(name, Learned(data, kind, cw).fit(cascades, n_neg, seed, log)) for name, kind in LEARNERS if only in kind]
