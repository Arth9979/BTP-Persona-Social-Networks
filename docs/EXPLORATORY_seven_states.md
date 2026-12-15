# Exploratory: are the seven states needed?

Kept out of the deck and out of the main line of the paper for now, as
agreed. Nothing here has been decided.

## 1. State ablation (16 Nov)

Source: `../results/robustness_states_learned.md`, section A
(section B of the same file, the learned baselines, is part of the main
results). Each variant was fully re-calibrated on the same 400 cascades and
scored on the same 2,000.

| Variant | beta_f, alpha, theta | R0 | MAE | Log-loss | AUC | AP | R@100 | Mean pred. size |
|---|---|---|---|---|---|---|---|---|
| Seven states (paper) | 0.04, 5, 0.4 | 0.566 | 2.14 | 21.68 | 0.959 | 0.0425 | 0.321 | 2.40 |
| Five states S-E-V-I-R | 0.06, 5, 0.3 | 0.745 | 2.43 | 21.12 | 0.959 | 0.0412 | 0.318 | 3.88 |
| Three states S-I-R, two-step delay | 0.06, 10, 0.4 | 0.748 | 2.47 | 21.06 | 0.959 | 0.0423 | 0.323 | 3.97 |
| S-I-R, one recovery rate for all | 0.08, 10, 0.5 | 0.782 | 2.72 | 21.18 | 0.960 | 0.0445 | 0.331 | 4.45 |

Reading:
- Ranking is the same for all variants (AUC within 0.001). The simplest
  model has slightly *higher* AP (+0.0020 [0.0008, 0.0033]).
- The seven-state model wins on MAE, and the simpler models win on log-loss.
  Both differences come from the predicted mean size, which is
  `1/(1-R0)` in every variant. They differ in R0 only because the grid for
  `beta_f` is coarse, not because of the states.
- On final outcomes (who joins, how many) the extra states are not
  supported by the data.

## 2. Identifiability (supplement Prop. S7, Sec. 4 of `../paper/supplement/feed_theory.pdf`)

- The final set depends on the parameters only through the exposure matrix
  `T` and the laws of the infectious times `W_j` (steps in I plus
  `eta_B` x steps in B).
- The time spent in E, V and P never enters `W_j`. Those rates matter only
  through which paths they open. Without branches they have no effect on
  final outcomes at all.
- In the feed-only model the mean size identifies one number,
  `beta_f x mean infectious time`. The size distribution also identifies its
  dispersion, but not which compartments produce it.
- `theta` and `c_w` hardly move the feed share, so they are weakly
  identified. This explains why they moved between the repeated calibrations.
- Synthetic check: two three-state models with delay rates 0.94 and 0.20 have
  the same R0 (0.700) and the same size distribution (TV distance 0.024).
  Their mean time to recovery is 12.8 vs. 18.3 steps, so the difference is
  visible only in timing.

## 3. The fair test that was not run: timing

The fair test of the seven states is on *timing*, not on final sets:
- the delay between a user's exposure and their first reply measures time
  spent in E, V and P. The bundle already stores every participant's
  arrival time;
- the number of comments per participant in a thread is a proxy for the
  booster state B;
- views and votes (V, P) are not in the Reddit comment dump.

**Proposed experiment (not done).** Fit the delay rates of the seven-, five-
and three-state models to the reply-delay distribution of the calibration
cascades, and compare held-out log-likelihood of arrival times on the
evaluation cascades. Estimated cost: one CPU kernel run of a few hours.

## Options

1. Drop the seven-state claim. Present the model as feed-plus-resonance
   with an S-I-R core, and keep the states as an extension.
2. Keep the states, and state clearly that only timing data can test them
   (Prop. S7). Run the timing experiment if there is time.
3. Mention the ablation in an appendix as a negative result.
