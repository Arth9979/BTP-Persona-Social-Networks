# Work log since the midterm

Dates are from file timestamps (November 2026). Each item records what we
tried, whether it worked, and where the result is. Result file names refer to
`results/` (index: `results/README.md`); arrows such as `-> calibration/` name the experiment group.

Legend: **[worked]**, **[did not work / negative]**, **[fix]** (an earlier
result or setup was wrong), **[open]**.

---

## 1. Data pipeline moved to Kaggle (13 Nov)

- Reddit comments of May 2015 (Kaggle SQLite dump). Extract fandom
  subreddits, split by time: train 1-24 May, test 25-31 May.
- Reply network from training threads; personas = MiniLM (384-d) embeddings
  of training comments, weighted by consistency, emotion, time and score, for
  the 20,000 most active users.
- Bundle (graph, personas, subreddit activity, test cascades) packed into
  `bundle.npz` (43 MB) so the benchmark runs locally on CPU in ~20 min.
- Benchmark graph: 19,996 persona users, 430,460 edges, 18,546 usable test
  cascades (threads with at least 5 comments). Calibration cascades from 25-27
  May, evaluation from 28-31 May (9,340; a 2,000 sample in the main table).
- **[worked]** Note: the SQLite extraction took about 8 h on the fandom set.
  Never rebuild it; attach kernel `arth99/snem-pipeline` as input instead.

## 2. Audit of the midterm benchmarks (13 Nov)

- **[fix]** The midterm cascade benchmark was not like-for-like:
  - S-NEM ran on a sub-network built from the *true participants* of each
    cascade plus neighbours (the answer was partly given to it);
  - IC/LT used an untuned edge probability (hence IC MAE 44,742);
  - predicted user counts were compared with comment counts;
  - F1 was scored against participants without a persona, whom no model can
    predict.
  Under the old definitions the trivial "seed only" answer already gets
  F1 = 0.354 (midterm S-NEM v3: 0.339), so those numbers say nothing.
- **[fix]** The structure tasks compared graph methods on ~137k users with
  persona methods on 20k (missing persona = similarity 0), and link-prediction
  negatives were mostly inactive users (favours preferential attachment).
- **[open]** Two result files cited in the midterm paper are not in the repo.
- New protocol: one graph for all models; given only root author, root
  comment and subreddit, every model assigns each user a probability of
  joining. Metrics MAE, F1, AUC, average precision (AP), recall@100,
  log-loss; bootstrap 95% intervals, paired over cascades. Baselines: seed
  only, constant median size, calibrated IC, original S-NEM, content-only and
  activity-only rankings.

## 3. Feed exposure channel (13 Nov)

- **[did not work / negative]** Data finding: only ~10% of non-root
  participants had replied to the root author during training; ~99% were
  already active in the subreddit. Network-only models (IC, S-NEM with
  `beta_0` only) cannot reach most participants and do not beat "seed only".
- **[worked]** Added a second exposure term: feed pressure
  `beta_f * pi_i * sum_j (I_j + eta_B B_j)` with feed share
  `pi_i = a_i psi_i / sum_k a_k psi_k` (audience weight times resonance).
  `beta_f = 0` recovers the old model; the transmission operator becomes
  `B~ + beta_f pi 1^T` (rank-one update).
- Community-dependent form: content vector = root comment blended with the
  subreddit centroid (weight `c_w`); audience weight `a_i = (n_is + 0.05)^p_a`;
  per-community rate `beta_f * kappa_s^q` with `kappa_s` from the mean thread
  size of the community (since mean size = 1/(1-R0)).

## 4. Hyperparameter calibration (13-15 Nov) -> `calibration/`

Objective: mean per-user log-loss on 400 calibration cascades. Coordinate
descent over a grid, two passes, 30 Monte Carlo runs per cascade in the
search and 60 for the final evaluation; settings with predicted mean size
above 150 rejected. IC calibrated on the same cascades over 13 values of
`p` (best 0.008). Network-only S-NEM calibrated separately.

Grid: `beta_0` {0, 3e-4, 1e-3, 3e-3, 0.01, 0.03}; `beta_f` {0.02 ... 0.2};
`alpha` {2, 5, 10, 20, 40}; `theta` {0.1 ... 0.7}; `c_w` {0, 0.3, 0.6, 1};
`p_a` {0, 0.5, 1, 1.25, 1.5}; influence power {0, 0.5, 1}; `q` {0, 0.5, 1};
sub-personas {off, on}; content aging `lambda_t` {0, 0.02, 0.05, 0.1, 0.2}.

| Run | Steps | Added to the search | beta_f | alpha / theta | MAE | AUC / AP |
|---|---|---|---|---|---|---|
| 1 | 30 | beta_0, beta_f, alpha, theta, c_w, p_a | 0.10 | 10 / 0.5 | 2.21 | 0.960 / 0.0445 |
| 2 | 30 | influence power | 0.08 | 5 / 0.5 | 2.30 | 0.959 / 0.0434 |
| 3 | 30 | per-community rate q, sub-personas | 0.08 | 5 / 0.4 | 2.27 | 0.959 / 0.0425 |
| 4 (final) | 150 | content aging lambda_t | 0.04 | 5 / 0.4 | 2.15 | 0.959 / 0.0425 |

- **[fix]** Horizon: runs 1-3 cut every simulation at 30 steps. With 150
  steps the predicted mean size at the same settings rose from 3.6 to 27.5,
  and calibration moved `beta_f` from 0.08 to 0.04. At the final settings all
  cascades are sub-critical (R0 0.45-0.70) and quadrupling the horizon changes
  nothing (2.45 vs. 2.46).
- Sensitivity (loss at the optimum of the others): `p_a` and `beta_f`
  matter most (`p_a` 0 -> 26.77 vs. 1 -> 21.00); `beta_0 >= 0.003` explodes;
  `theta` and `c_w` are nearly flat; aging only hurts.
- **[did not work / negative]** Calibration switched off: network rate
  (`beta_0 = 0`), degree-based influence (power 0), content aging
  (`lambda_t = 0`), sub-personas (no gain). `c_w` is not identified.
- Final model: `beta_0 = 0, beta_f = 0.04, q = 1, p_a = 1, c_w = 0.3,
  alpha = 5, theta = 0.4, lambda_t = 0`.

## 5. Calibrated cascade benchmark (15 Nov) -> `calibration/calibrated_cascade_results.md`

2,000 evaluation cascades (mean size 3.84, median 3):

| Method | MAE | F1 | AUC | AP | R@100 |
|---|---|---|---|---|---|
| Seed only | 2.84 | 0.571 | 0.500 | 0.001 | 0.006 |
| Constant (calibration median) | 2.10 | - | - | - | - |
| IC, calibrated | 3.43 | 0.568 | 0.747 | 0.025 | 0.192 |
| S-NEM v3, original settings | 2.93 | 0.569 | 0.582 | 0.021 | 0.120 |
| S-NEM v3, calibrated, network only | 2.80 | 0.569 | 0.717 | 0.026 | 0.197 |
| **S-NEM + feed, calibrated** | 2.15 | 0.571 | **0.959** | **0.043** | **0.321** |
| same, alpha = 0 (no content) | 2.13 | 0.571 | 0.955 | 0.038 | 0.307 |
| Content similarity only | - | - | 0.904 | 0.026 | 0.202 |
| Subreddit activity only | - | - | 0.955 | 0.038 | 0.305 |

- **[worked]** Feed beats IC: AUC +0.212 [0.201, 0.221], MAE -1.28.
- **[worked]** Content resonance adds a small significant ranking gain:
  AP +0.0044 [0.0031, 0.0059], R@100 +0.014.
- **[worked]** Simulated size matches the branching-process value
  `1 + beta_f y_seed/(1-R0)` within 2%.
- **[did not work / negative]** Most of the ranking is activity, not content
  (activity-only AUC 0.955). No model beats "seed only" on F1. A constant
  beats every simulator on MAE. Which cascades grow large is not predicted
  (Spearman 0.16 vs. IC 0.13). Mean size under-predicted (2.4 vs. 3.84).

## 6. Like-for-like structure tasks (15 Nov) -> `structure_tasks/`

Same 20,000 persona users; features from 1-24 May, labels from 25-31 May.

- **[fix, favours personas]** Link prediction reversed: persona cosine AUC
  0.859 (uniform negatives) / 0.838 (degree-matched) beats every topology
  feature; adding it to a learned topology model gives +0.107 / +0.061. The
  midterm's preferential-attachment win came from inactive negatives. With
  same-community negatives all methods fall to 0.59-0.63 and the persona gain
  is only +0.008.
- **[did not work / negative]** Community detection: label propagation
  (AMI 0.803) and Louvain (0.758) beat K-means on personas (0.59-0.61).
- **[did not work / negative]** Churn: recency alone AUC 0.823; semantic
  drift adds +0.001 [-0.001, 0.004] to activity + recency + degree. The
  midterm's gain came from comparing against degree alone (+0.014).

## 7. Robustness suite (16 Nov) -> `robustness/`

- Full evaluation set (all 9,340 cascades): confirms the sample. Against IC
  AUC +0.208, MAE -1.25; content gain AP +0.0035 [0.0029, 0.0041].
- **[did not work / negative]** Learned baseline (logistic regression on the
  simulator's own inputs) ranks slightly better: AP +0.0053
  [0.0036, 0.0069], R@100 +0.012, log-loss -0.35. Its MAE is worse (2.81)
  only because S-NEM under-predicts the mean. Learned resonance (384
  weights, 4,000 training cascades) captures about 3x the content signal of
  the fixed cosine.
- Repeated calibration, 3 further seeds: `beta_0 = 0`, `lambda_t = 0`, no
  influence, `p_a = q = 1` every time; `beta_f` in {0.04, 0.06}, `alpha` in
  {5, 10}, `theta` in {0.4, 0.5, 0.6}; gain over IC AUC +0.186 to +0.204;
  content gain AP +0.0072 / +0.0093 / +0.0019.
  **[did not work / negative]** `c_w` = 0, 0, 1 (not identified); constant
  median beats the model on MAE in all three; in one seed the content gain in
  R@100 is not significant.
- The state ablation in the same run is in `EXPLORATORY_seven_states.md`.

## 8. Theory (14-16 Nov) -> `../paper/supplement/` and `THEORY_INDEX.md`

Added to `main.tex`: exact R0 with feed exposure, termination, final-size
bound, submodularity with feed exposure (+ corollary: in the fitted model
seeding ignores the network). Written in the supplement: threshold
representation, cascade-size law, above-threshold behaviour, ranking
proposition, identifiability, mean-field validity, corrections to the
heuristic sections. Full list with status in `THEORY_INDEX.md`.

- **[worked]** Final-size bound checked on 200 real cascades x 400 runs:
  simulated 2.45 / 2.46 (150 / 600 steps) vs. bound 2.51.
- **[worked]** Size law's tail matches Reddit within ~1.5x over a 60-fold
  range without being fitted to sizes (Borel at the same R0 is 40x too
  light at n = 50). Caveat: data keep threads with >= 5 comments; the model
  puts 64% of its mass on N = 1.
- **[did not work / negative]** Ranking proposition: in the feed-only regime
  the ranking is that of `p_a log(activity) + log(psi)`, so ranking quality
  cannot come from epidemic dynamics (explains the logistic result).
- **[fix]** Threshold theorem uses `E[psi]`; with the paper's own rate the
  factor is `E[psi^2]`, and only a sandwich bound is provable. Not yet fixed
  in `main.tex`.
- **[fix]** ODE agrees with Monte Carlo only away from the threshold (near
  R0 = 0.9: 6.54 vs. 4.26; above: describes only cascades that take off).
- **[open]** Bottleneck and opinion theorems describe the network channel,
  which calibration switched off; they are not tested by any benchmark.

## 9. Replication on news and politics (16-17 Nov) -> `replication_news/`

Two Kaggle kernels: `snem-news` (CPU extraction, took 15 min, not the
estimated 8 h) and `snem-news-eval` (GPU personas + evaluation).
50 news/politics subreddits, 3.2M comments, 77,905 active users; benchmark
graph 19,992 users, 421,126 edges, 13,520 usable cascades (6,802
evaluation), mean size 4.84.

| | Fandom | News, frozen params | News, recalibrated |
|---|---|---|---|
| S-NEM + feed AUC | 0.959 | 0.950 | 0.950 |
| IC AUC | 0.747 | 0.768 | 0.768 |
| S-NEM + feed AP | 0.043 | 0.054 | 0.056 |
| S-NEM + feed R@100 | 0.321 | 0.371 | 0.375 |
| S-NEM + feed MAE | 2.15 | 2.92 | 3.34 |
| Constant median MAE | 2.10 | 2.68 | 2.68 |

- **[worked]** Feed beats IC by a similar margin (AUC +0.182); parameters
  transfer (frozen = recalibrated on ranking); content gain small but real
  (AP +0.0025 [0.0016, 0.0035] on all 6,802 cascades).
- Recalibration: `beta_0 = 0, beta_f = 0.06, alpha = 5, theta = 0.5,
  c_w = 0.3, p_a = 1, q = 0`.
- **[did not work / negative]** Logistic regression again edges S-NEM on AP
  (+0.0036); the constant again wins on MAE (2.61 vs. 3.22 / 2.87); size bias
  flips with the coarse `beta_f` grid (5.3 vs. 4.8 recalibrated, 2.3 frozen);
  `q` changed 1 -> 0 (not identified).

## 10. Presentation (17 Nov) -> `../presentations/`

53-slide deck in the midterm style: 2-slide recap, then parts 1-10 above.
15 slides with red title bars for review. The seven-state material is
excluded.

---

## 11. Final supplement and presentation trims (17-26 Nov)

- `feed_theory_final.tex` (10 pages): the submission version of the supplement.
  Internal notes, placement table, code paths and the identifiability section
  were dropped (identifiability is now exploratory), threshold and herd-immunity
  corrections are stated as results, and all 15 references were checked against
  publisher and index records (26 Nov): all correct.
- The 53-slide deck was cut to 25 slides (`post_midterm_progress.tex`); the long
  version is kept in `presentations/archive/`.

## 12. Twitter follower graphs: FakeNewsNet (26 Nov) -> `results/replication_follower/`

Kernel `snem-fakenews` (`kaggle/build_fakenews_kernel.py`,
`kaggle/fakenews/fnn_bundle.py`, `benchmarks/run_follower_benchmark.py`).
Question: does a follower graph carry the content, i.e. is the network term
non-zero there? Articles split 50/25/25 (personas / calibration / evaluation);
persona = mean embedding of the train articles a user shared; cascade =
(article, random seed sharer), no timestamps.

- **[worked]** PolitiFact (77 evaluation cascades): S-NEM + feed AUC 0.701 vs.
  calibrated IC 0.492; AP 0.169 vs. 0.010; recall@100 0.290 vs. 0.023; size MAE
  21.75 vs. 28.73. Resonance off: size MAE 93.79 (x4).
- **[worked, with a caveat]** A small non-zero network rate `beta_0` improves
  calibration log-loss (PolitiFact 144.9 to 134.8, BuzzFeed 260.9 to 253.8); larger
  values make predicted cascades explode.
- **[did not work / negative]** AUC does not improve with `beta_0 > 0` (network off:
  0.706 vs. 0.701 on); sharers are no better connected to each other than random
  users (PolitiFact 2.2% vs. 2.7%, BuzzFeed 9.5% vs. 11.0%). With no timestamps and
  link tweets instead of retweets, this data cannot show a network effect.
- **[did not work / bug]** BuzzFeed kernel crashed in the `beta_0` profile at
  `beta_0 = 0.03` (`RuntimeError` from `run_monte_carlo_fast`), so BuzzFeed has
  calibration and profile only, no evaluation table. Not rerun.

## 13. Deck to 29 slides (26 Nov)

Twitter slide added; Summary and Open Challenges replaced by four conclusion
slides (model diagram, "semantics at work", "what the model gives us", outlook);
closing image slide. Wording: Reddit `beta_0` "near 0"; follower graphs "a small
network term improves the fit" (log-loss), with the AUC caveat on the slide.
