# Semester-2 results log

Running record of every experiment run after the handover. Newest at the bottom.
Report/paper editing is deliberately deferred; this file only tracks results.

| # | Date | Experiment | Where | Status |
|---|---|---|---|---|
| 1 | 2026-12-16 | BuzzFeed full evaluation (fixed `beta0_profile`) | Kaggle `snem-fakenews` v2 | DONE |

## 2. Semantics beyond activity (Priority 2) — DONE
Script `benchmarks/semantics_beyond_activity.py`, output `results/sem2_semantics_beyond_activity.json`.
3,000 random evaluation cascades (28-31 May), candidates = all users with a persona except the root author.
Users are matched on (subreddit-activity bucket x total-activity bucket); AUC is computed inside strata and pooled.
0.5 = content carries no information once activity is equal.

| Score | AUC within activity strata | 95% CI (cascade bootstrap) |
|---|---|---|
| cos(persona, root comment) | **0.637** | [0.622, 0.652] |
| cos(persona, blended meme, w=0.3) | 0.637 | [0.623, 0.651] |
| cos(persona, subreddit centroid) | 0.555 | [0.542, 0.571] |
| random (control) | 0.486 | [0.473, 0.499] |

Reading: with activity held equal, semantics still ranks participants well above chance (0.64).
The global AUC gain from content is only +0.004..0.006 (robustness_states_learned) because the activity ordering
already carries most of the global AUC; the within-activity test is the sharper evidence. Control sits at ~0.49
(within 2 SE of 0.5; ties/stratum edge effects), so the 0.64 is a 0.15 gap over control.

## 3a. Cascade size, covariate models (Priority 3) — DONE (negative-ish)
Script `benchmarks/size_models.py`, output `results/sem2_size_models.json`. Fit on cascades before 28 May (9,206), scored on
28-31 May (9,340), target = participants with a persona (incl. root), MAE, cascade bootstrap.

| Model | MAE | Δ vs constant median |
|---|---|---|
| constant median (3) | 2.117 [2.026, 2.217] | 0 |
| constant mean | 2.428 | +0.311 |
| community median | 2.091 | −0.026 [−0.039, −0.013] |
| GBM (author, community, time) | 2.087 | −0.031 |
| GBM + root-comment embedding (PCA16) | 2.070 | −0.047 [−0.059, −0.035] |
| same, rounded to integer | **2.062** [1.971, 2.163] | −0.055 [−0.069, −0.041] |

Reading: sizes are small, noisy counts (median 3). The best covariate model only buys 0.05 MAE (2.6%) over a constant, so
point-size prediction has a floor near 2.06. The simulator (2.15) is within 0.03 of a constant. Point MAE is the wrong
place to look for gains; next is the simulator's size *distribution* (3b).

## 1. BuzzFeed full evaluation (Priority 1) — DONE
Fix: `beta0_profile` now catches `RuntimeError` (runaway spread) and records the setting as rejected.
Rerun on Kaggle (`snem-fakenews` v2) with saved calibration. Files: `results/replication_follower/follower_BuzzFeed.{json,md,log,params.json}`.
132 calibration / 136 evaluation cascades (7,290 users, 211,348 edges). Mean eval size 50.4 (median 22).

| Method | AUC | Avg. precision | Recall@100 | MAE | eval log-loss |
|---|---|---|---|---|---|
| IC (p=0.01) | 0.502 [0.488, 0.514] | 0.0082 | 0.014 | 46.2 | 628.7 |
| S-NEM + feed (calibrated) | **0.753** [0.728, 0.777] | 0.0747 | 0.235 | 44.2 | 296.6 |
| ... resonance off (alpha=0) | 0.753 [0.727, 0.778] | 0.0672 | 0.218 | 40.5 | 286.2 |
| ... network off (beta_0=0) | 0.754 [0.727, 0.780] | 0.0779 | 0.241 | 41.5 | 311.8 |
| S-NEM network only | 0.514 | 0.0085 | 0.024 | 113.7 | — |
| Content similarity only | 0.701 [0.672, 0.731] | 0.0693 | 0.172 | — | — |
| Subreddit-activity only | 0.760 [0.738, 0.782] | 0.0723 | 0.237 | — | — |
| Constant size (median) | — | — | — | 40.1 | — |

beta_0 profile (calibration log-loss, rest fixed): 0 → 260.9; **0.001 → 253.8**; 0.003 → 431.0; 0.01 → 7,804; ≥0.03 rejected (runaway).
Calibrated beta_0 = 0.001, beta_feed = 0.08, alpha 5, theta 0.5.

Honest reading (supersedes the 0.82 calibration-AUC number in the deck):
- Feed vs IC: +0.25 AUC [0.224, 0.279], robust.
- Network channel: lowers evaluation log-loss (311.8 → 296.6, 5%) and calibration log-loss (260.9 → 253.8), but
  **does not change AUC** (0.753 vs 0.754). So the follower network helps *calibration of size/probabilities*, not ranking.
  The effective beta_0 window is tiny (0.001); 0.003 already explodes (R0 > 1).
- Resonance adds nothing on BuzzFeed (alpha=0 gives the same AUC, better log-loss); content similarity alone (0.701)
  is below activity alone (0.760). Small sample (136), so intervals are wide.
- The deck's "beta_0 non-zero and improves" statement holds for log-loss only (BuzzFeed small, PolitiFact larger), not ranking.
Same pattern on PolitiFact (full evaluation, earlier run): network on vs off → eval log-loss 153.5 vs 160.8, AUC 0.7006 vs 0.7056
(no ranking gain). **Network channel on follower graphs = better probability calibration, not better ranking.**

## 3b. Simulator size distribution (Priority 3) — FINDING: badly underdispersed
`benchmarks/size_distribution.py` + `analyze_size_distribution.py`; `results/sem2_size_dist.npz`, `..._analysis.json`.
Calibrated feed model, 100 replicates per cascade, 9,340 evaluation cascades.
- Mean predicted size 2.40 vs actual 3.89.
- Share of replicates with size 1 (seed only): **64%** vs actual **17%**.
- Spread across cascades of the predicted median: 0.07 vs actual SD 5.1 (the model predicts almost the same size for every cascade).
- CRPS: simulator 2.056 vs marginal-distribution baseline 1.675 (diff +0.38 [0.37, 0.40]: simulator is *worse*).
- Replicate-median MAE 2.89 (worse than constant 2.12), isotonic recalibration of median/mean does not help (2.43/2.56).
- 80% interval coverage 0.82 (coincidentally right, intervals are wide for the wrong reason).
Cause: beta_feed was calibrated for per-user log-loss, which prefers a small total mass; the size distribution then misses
cascades that take off. Plan: separate volume (beta_feed, cascade-level frailty) from allocation (alpha, theta, ...) and
calibrate volume on the size distribution (CRPS). Simulator support added: `frailty_shape` (gamma virality multiplier per
cascade, 0 = off) and `last_sizes`.

## 3c. Volume recalibration (Priority 3) — DONE: size distribution fixed to par with the marginal, ranking unchanged
Diagnosis: the calibrated simulator treated the root like any other infectious user, so 64% of replicates died at the seed.
Real threads: the root post gets a larger audience than later replies. Added to the simulator (fast path, default off/1):
`seed_boost` (feed-rate multiplier for the seed) and `frailty_shape` (gamma virality per cascade). Script
`benchmarks/frailty_study.py`; output `results/sem2_volume_recal.{json,log}`. Allocation parameters (alpha, theta, c_w, audience
power) kept at their log-loss calibration; only the volume parameters (feed-rate scale, seed boost) re-chosen on calibration CRPS (400 cascades),
grid scale {0.3,0.5,0.75,1} x boost {1.5..12}. Best: **scale 0.3, seed_boost 12** (grid edge for boost → could go higher).

Evaluation (2,000 cascades):
| | CRPS (lower better) | 80% coverage | P(size 1) pred/actual | P(size≥10) pred/actual | log-loss | AUC | AP | R@100 | MAE (mean size) |
|---|---|---|---|---|---|---|---|---|---|
| calibrated (before) | 2.024 | 0.823 | 0.64 / 0.18 | 0.039 / 0.050 | 21.55 | 0.9589 | 0.0425 | 0.321 | 2.13 |
| volume-recalibrated | **1.712** | 0.929 | 0.36 / 0.18 | 0.066 / 0.050 | **21.06** | 0.9589 | 0.0425 | 0.321 | 2.27 |
| marginal size distribution (no model) | 1.665 | | | | | | | | |

Reading: the CRPS gap to the marginal falls from +0.36 to +0.05; log-loss improves by 0.49; AUC identical to 4 digits
(ranking is set by allocation, not volume). Still not better than the marginal: cascade size has little predictable
signal beyond the community (see 3a). Singletons still over-predicted (0.36 vs 0.18).

## 5a. Seven states: timing test (Priority 5) — first result
Script `benchmarks/timing_states.py`; simulator now records `last_join_steps`. Observed: reply delays of 5,671 evaluation
participants (median 168 min). tau (minutes/step) fitted on calibration, held-out log-likelihood per participant of the log-delay histogram.
| Variant | tau | calib LL | eval LL |
|---|---|---|---|
| Seven states | 8 | −4.525 | **−4.756** |
| Five states S-E-V-I-R | 8 | −4.937 | −5.449 |
| Three states (two-step delay) | 8 | −4.834 | −5.316 |
| S-I-R one rate | 8 | −4.869 | −5.338 |
| empirical histogram reference | | | −3.217 |
First evidence *for* the funnel (+0.56 nats over the three-state), but the reduced variants had fixed delay rates, so a delay-rate sweep for the three-state follows (`results/sem2_timing_sweep.*`). All models are far from the empirical reference (real delays have much more mass below 45 min).

## 5b. Seven states: timing sweep with tuned delay rate (Priority 5) — result favours the funnel
`results/sem2_timing_sweep.{json,log}` (first attempt `*_INVALID_order*` kept: the shared runner leaked three-state overrides into the
seven-state row, fixed by running seven states first; note for any future use of `timing_states.py`).
300 calibration / 1,000 evaluation cascades, 2,813 evaluation participants (median delay 154 min), tau fitted per variant on calibration.
| Variant | calib LL | eval LL (per participant) | sim delay pct 10/25/50/75/90 (min) |
|---|---|---|---|
| **Seven states** | −4.359 | **−4.793** | 68 / 116 / 212 / 372 / 580 |
| Three states, delay rate 0.94 (fastest allowed) | −4.686 | −5.323 | 84 / 164 / 340 / 604 / 876 |
| ... r = 0.5 | −4.733 | −5.373 | |
| ... r = 0.3 | −4.817 | −5.487 | |
| ... r = 0.2 | −4.915 | −5.613 | |
| ... r = 0.1 | −5.221 | −5.995 | |
| ... r = 0.05 | −5.542 | −6.436 | |
| observed | | (empirical-histogram reference −3.260) | 9 / 35 / 154 / 406 / 763 |
Reading: tuning the three-state delay rate does not close the gap (best is the boundary r = 0.94, still 0.53 nats/participant worse
than seven states, over 2,813 participants). The V and P stages produce a delay shape (shorter early mass, thinner tail) that a
single delay stage cannot. This is the first data-based evidence for the seven-state funnel. Caveats: all models are far from the
empirical histogram (−3.26): real delays have much more mass below 45 min and a heavier tail; the reduced variants also differ in
their re-calibrated feed rates; one dataset (Reddit). Follow-up that would harden it: free-form delay (phase-type with 2-3 free rates) for
the reduced models, and a paired bootstrap over cascades.
Replication with another random cascade sample (seed 7; 400 calib / 1,500 eval cascades, 4,239 participants):
seven states eval LL **−4.735** vs three states (r = 0.94) −5.239 (r = 0.99 identical); gap 0.50 nats/participant, same as seed 42 (0.53).
File: `results/sem2_timing_replicate_seed7.json`.

## 3d. Volume recalibration, wider grid on Kaggle (Priority 3) — DONE: plateau reached
Kernel `snem-job-volume2` (`kaggle/jobs/volume2`); `results/sem2_volume_recal2.json`. Grid: scale {0.15,0.2,0.3} x seed_boost {12,16,24,32} x frailty shape {0,2,5}.
Best on calibration: scale 0.2, seed_boost 16, no frailty (CRPS 1.784 calib). Many neighbours within 0.01, so a flat optimum.
Evaluation (2,000 cascades): CRPS **1.713** (before 2.024, marginal 1.665), 80% coverage 0.908, **log-loss 21.14** (before 21.55), AUC/AP/R@100 unchanged
(0.9589 / 0.0425 / 0.321), MAE 2.143 (before 2.134), P(size≥10) 0.041 vs 0.050 actual, P(size 1) 0.381 vs 0.185 actual.
- Frailty (gamma virality per cascade) does not help (best k = 0); seed-audience boost is what matters.
- Size distribution now matches the marginal to within 3% CRPS; it still cannot beat it (sizes have little predictable signal, see 3a).
- Use for the model: `beta_feed = 0.2 x 0.04 = 0.008` for replies, seed audience 16x (= 0.128 for the root post).

## 4. Network channel on follower graphs (Priority 4) — DONE with existing data, with intervals
No further follower+text dataset is available on Kaggle (Twitter15/16 = retweet trees without text; Higgs = no text; Weibo not found),
so the evidence base stays PolitiFact + BuzzFeed. Paired bootstrap over evaluation cascades, "network off (beta_0 = 0)" minus calibrated (network on):
| Dataset | log-loss difference (off − on) | AUC difference |
|---|---|---|
| PolitiFact (full evaluation) | **+7.29 [1.88, 13.18]** | +0.005 [−0.001, 0.010] |
| BuzzFeed (full evaluation) | **+15.18 [7.71, 23.53]** | +0.001 [−0.005, 0.006] |
Reading: on both follower graphs the network channel significantly improves probability calibration (log-loss; both intervals exclude 0),
and does not change ranking (AUC). The effective beta_0 range is narrow (0.001-0.01), above which the process explodes.

## 6a. Ablation of the volume-recalibrated model (Kaggle `snem-job-ablation2`) — DONE
`benchmarks/ablation_v2.py`, `results/sem2_ablation_v2.json`. 3,000 evaluation cascades, paired bootstrap vs the full model
(scale 0.2, seed boost 16, calibrated alpha 5 / theta 0.4 / c_w 0.3 / p_a 1). Full: log-loss 21.03, AUC 0.9592, AP 0.0437, R@100 0.322, MAE 2.127.
| Variant | Δ log-loss | Δ AUC | Δ AP | Δ R@100 |
|---|---|---|---|---|
| resonance off (alpha=0) | +0.151 [0.119, 0.185] | **−0.0038 [−0.0050, −0.0028]** | −0.0041 [−0.0053, −0.0030] | −0.0126 [−0.017, −0.008] |
| no audience weighting (p_a=0) | +5.78 [5.49, 6.08] | **−0.0565 [−0.061, −0.053]** | −0.0192 | −0.126 |
| no community blend (c_w=0) | +0.087 [0.044, 0.134] | +0.0009 [0.0002, 0.0015] | +0.0023 [0.0013, 0.0033] | +0.0098 [0.005, 0.014] |
| theta=0.6 | −0.007 [−0.041, 0.031] | +0.0007 [0.0006, 0.0009] | +0.0017 [0.0010, 0.0025] | +0.0078 [0.0045, 0.0111] |
| theta=0.2 | +0.066 | −0.0007 | −0.0018 | −0.0033 |
| alpha=2 / alpha=10 | +0.074 / −0.002 | −0.0007 / +0.0003 | −0.0016 / −0.0001 | |
Reading: semantics (resonance) is a significant contributor with the volume fixed (AUC −0.0038 without it); the audience (activity) weighting is by far the largest
lever. The community blend and a lower theta slightly *hurt* ranking, so the calibration (400 cascades, log-loss) is not optimal for ranking; next: re-tune alpha/theta/c_w on a larger calibration set (job `tuneall`).

## 6b. Finer beta_0 on Reddit (volume-recalibrated model; Kaggle `snem-job-beta0reddit`) — DONE: network channel stays off
`results/sem2_beta0_reddit.json`; calibration 400, evaluation 2,000 cascades; paired bootstrap vs beta_0 = 0.
| beta_0 | eval log-loss | AUC | Δ log-loss vs 0 | Δ AUC vs 0 |
|---|---|---|---|---|
| 0 | 21.149 | 0.9589 | | |
| 0.0003 | 21.473 | 0.9578 | +0.32 [0.14, 0.51] | −0.0011 [−0.0016, −0.0006] |
| 0.001 | 31.949 | 0.9552 | +10.8 [9.5, 12.1] | −0.0037 [−0.0047, −0.0028] |
| 0.002 | 161.8 | 0.9511 | +140.7 | −0.0079 [−0.0095, −0.0064] |
| ≥0.004 | rejected (runaway spread) | | | |
Reading: on Reddit any network transmission hurts monotonically even at 0.0003, so beta_0 = 0 is the correct value here (not just "near 0"),
in contrast to the follower graphs (section 4) where a small positive beta_0 helps log-loss. Likely reason: Reddit reply edges say who talked to whom,
not who saw whose content, while the feed already supplies exposure; follower edges are real exposure paths.

## 2b. Semantics beyond activity on BuzzFeed (follower graph) — NEGATIVE
`results/replication_follower/sem2_semantics_beyond_activity_BuzzFeed.json` (all 136 evaluation cascades, same stratified test as section 2).
AUC within activity strata: cos(persona, article) **0.524 [0.476, 0.575]** (chance), blended 0.481, centroid 0.366, random control 0.503.
So on BuzzFeed content similarity carries no detectable information once activity is matched (consistent with alpha=0 giving the same AUC in section 1).
Reddit (section 2) shows 0.637, i.e. the semantic effect is a Reddit/news-comment effect so far, not yet shown on sharing of news articles.
Possible reasons to test: persona built from the mean of shared articles (few per user) is too noisy; articles are one genre (all political/news);
136 cascades only. PolitiFact not run (bundle not kept locally; rebuild through the `snem-fakenews` kernel).

## 2c. Semantics beyond activity on PolitiFact — POSITIVE (corrects the impression from 2b)
`results/replication_follower/sem2_semantics_beyond_activity_PolitiFact.json` (77 evaluation cascades; bundle taken from the original working folder
`kaggle/fakenews/output/bundle_PolitiFact`; not committed).
AUC within activity strata: cos(persona, article) **0.657 [0.594, 0.727]**, blended 0.637 [0.573, 0.710], centroid 0.430, random 0.513.
Summary over datasets: Reddit 0.637 [0.622, 0.652] (3,000 cascades), PolitiFact 0.657 [0.594, 0.727], BuzzFeed 0.524 [0.476, 0.575] (136 cascades).
Two of three show a clear semantic signal at equal activity; BuzzFeed is the exception (small, wide interval).

## 6c. Allocation re-tuned on a larger calibration set (Kaggle `snem-job-tuneall`) — DONE: better ranking
`benchmarks/tune_allocation.py`, `results/sem2_tune_allocation.json`. Volume fixed (scale 0.2, seed boost 16). Grid theta {0.4,0.5,0.6,0.7} x alpha {5,10} x community weight {0,0.15,0.3}
on **1,500 calibration cascades** (25-27 May; the previous calibration used 400). Selection on calibration only; evaluation on 3,000 cascades (28-31 May), paired bootstrap vs current.
Calibration selects: by log-loss 0.7|5|0.3; by AP and by AUC **theta 0.7, alpha 10, community weight 0** (both at/near the grid edge).
| Setting | log-loss | AUC | AP | R@100 | Δ vs current (log-loss / AUC / AP / R@100) |
|---|---|---|---|---|---|
| current (0.4, 5, 0.3) | 21.043 | 0.9592 | 0.0437 | 0.322 | |
| best by log-loss (0.7, 5, 0.3) | 21.031 | 0.9602 | 0.0458 | 0.331 | −0.012 [−0.05, 0.03] / +0.0010 [0.0008, 0.0012] / +0.0021 / +0.0092 |
| **best by AP/AUC (0.7, 10, 0)** | 21.207 | **0.9616** | **0.0508** | **0.347** | +0.164 [0.07, 0.27] / **+0.0024 [0.0015, 0.0033]** / **+0.0072 [0.0045, 0.0099]** / **+0.0252 [0.016, 0.034]** |
Reading: tuning allocation for ranking on a bigger calibration set gives a significant gain: AUC 0.9616 now matches or slightly exceeds the logistic baselines (0.961 all features, 0.960 learned resonance; an earlier run on a different 2,000-cascade sample with overlapping intervals, so a like-for-like paired comparison is still to be done), AP +16%, R@100 +8%, at a small log-loss cost (+0.16, 0.8%). Higher theta (more selective resonance) + sharper alpha + no community blend. Optimum at the grid edge: round 2 extends theta/alpha (job `tuneall2`).

## 6d. Allocation re-tune, round 2 (Kaggle `snem-job-tuneall2`) — DONE: plateau
`results/sem2_tune_allocation2.json`. Grid theta {0.7,0.8,0.9} x alpha {10,20,40} x community weight {0,0.1}, 1,500 calibration cascades.
Plateau: theta 0.7-0.9 equivalent (calibration AUC 0.9671 for all, AP 0.063-0.065), alpha 10 (alpha 20+ worse: AUC 0.9646, log-loss +1.2).
Calibration selects theta 0.9, alpha 10, community weight 0.1 (by log-loss) / community weight 0 (by AP, AUC).
Evaluation (3,000 cascades), selected 0.9 | 10 | 0.1 vs the old calibration (0.4 | 5 | 0.3):
log-loss 21.204 (+0.161 [0.073, 0.265]), **AUC 0.9617 (+0.0025 [0.0017, 0.0033])**, **AP 0.0510 (+0.0073 [0.0050, 0.0097])**, **R@100 0.3497 (+0.0276 [0.018, 0.037])**.
Final allocation setting adopted: **theta 0.9, alpha 10, community weight 0.1** (with volume scale 0.2, seed boost 16). The 0 vs 0.1 community weight difference is within noise.

## 7. FINAL like-for-like comparison with the logistic baselines (Kaggle `snem-job-finalcmp`) — DONE: the simulator now ranks better
`benchmarks/final_compare.py`, `results/sem2_final_compare.json`. Everything on identical data: 1,500 calibration cascades (25-27 May) for all fitted parts,
the same 3,000 evaluation cascades (28-31 May), paired bootstrap. S-NEM + feed with final settings (beta_feed 0.2 x 0.04, seed boost 16, theta 0.9, alpha 10, c_w 0.1, p_a 1, beta_0 0).
| Model | log-loss | AUC | AP | R@100 | Δ vs S-NEM (AUC / AP / R@100) |
|---|---|---|---|---|---|
| **S-NEM + feed (re-tuned)** | 21.22 | **0.9617** | **0.0510** | **0.3497** | |
| S-NEM, resonance off | 21.24 | 0.9553 | 0.0396 | 0.309 | −0.0064 [−0.0077, −0.0051] / −0.0114 / −0.0407 |
| Logistic: activity + community rate | 21.55 | 0.9553 | 0.0394 | 0.310 | −0.0064 [−0.008, −0.0047] / −0.0115 / −0.0397 |
| Logistic: + content similarity | 21.21 | 0.9610 | 0.0478 | 0.338 | −0.0007 [−0.0013, −0.0001] / −0.0032 [−0.0049, −0.0015] / −0.0118 [−0.019, −0.005] |
| Logistic: + prior replies (all features) | 21.17 | 0.9611 | 0.0491 | 0.336 | −0.0006 [−0.0012, −0.0001] / −0.0019 [−0.0047, +0.0011] / −0.0133 [−0.021, −0.006] |
| Logistic: + learned resonance (384 weights) | 21.36 | 0.9590 | 0.0501 | 0.333 | −0.0027 [−0.0038, −0.0016] / −0.0009 / −0.0169 |
| Subreddit activity only | n/a | 0.9553 | 0.0396 | 0.309 | −0.0064 |
Reading: this reverses the earlier standing (logistic ranked slightly better than the simulator). With allocation re-tuned on a larger calibration set the simulator is
significantly better than every logistic baseline on AUC and R@100, and on AP against all but the all-features/learned-resonance models (not significant);
log-loss is tied (differences within ±0.1 with intervals spanning 0). Removing resonance costs 0.0064 AUC [0.0051, 0.0077]: the semantic part is what lifts the
simulator from the activity-only level (0.9553) to above the logistic models. Caveat: gains over the logistic models are small in absolute terms (0.0006-0.0027 AUC).

## 8. Seven-state timing: paired bootstrap over cascades (`results/sem2_timing_bootstrap.json`)
`timing_states.py` now bootstraps evaluation cascades (2,000 resamples, model histograms fixed). Run on 600 evaluation /
200 calibration cascades, 40 replicates. Held-out LL per participant: seven states -4.858, five -5.531, three (two-step delay)
-5.405, S-I-R one rate -5.430. Seven minus others: +0.674 [0.564, 0.785], +0.548 [0.449, 0.648], +0.574 [0.475, 0.677].
All intervals exclude 0. Caveat unchanged: every model is far from the empirical histogram (-3.31) and tau is a free scalar,
so this shows the funnel's delay shape fits better, not that the states are identified. Free-form phase-type delays for the
reduced models are still not tested.

## 9. Interventions (`benchmarks/interventions.py`, `results/sem2_interventions.{json,log}`)
100 evaluation cascades, 40 replicates, final Reddit settings. Baseline mean size 2.81 (includes the seed). Blocked users get
no feed exposure (`SnemRunner.blocked`). Reduction in expected size (95% bootstrap CI), relative to baseline:
- k=300 blocked: no strategy has an interval excluding 0 (random -0.023, subreddit-activity +0.034, resonance -0.023, oracle +0.023).
- k=3,000 blocked: oracle (highest baseline join probability) 0.569 [0.428, 0.714] = 20.2%; subreddit activity 0.467 [0.334, 0.606] = 16.6%;
  resonance 0.128 [0.038, 0.222] = 4.6%; random -0.035 and overall activity -0.004 (no effect).
- The direct loss of the blocked users (sum of their own baseline join probability) is always larger than the net reduction
  (e.g. oracle k=3,000: direct 1.77, net 0.57). Reason: the feed shares are normalised, so exposure removed from blocked users is
  reallocated to the remaining ones ("displacement"). This is a structural assumption of the model (fixed per-user feed
  volume), not an empirical finding; whether real platforms behave so is untested.
- Down-ranking the root post's audience: x0.5 -> 69.4% of baseline size, x0.25 -> 52.7%, x0.1 -> 42.2%. Size (hence harm) is
  controlled far more efficiently by post visibility than by blocking users.
- Local-only caveats: 100 cascades; only the effect on expected size is measured; sizes here are mostly 1-3 so absolute
  changes are small. Bundling with the unverified displacement assumption, treat as model predictions only.

## 10. News/politics transfer with the new model (Kaggle `snem-job-newsfinal`, `results/sem2_news_{new,old}.json`)
Fandom-calibrated parameters applied to the news graph with NO recalibration. 1,000 calibration / 3,000 evaluation cascades; logistic
baselines fitted on the news calibration cascades. "old" = beta_f 0.04, boost 1, theta 0.4, alpha 5, cw 0.3; "new" = 0.008, boost 16, 0.9, 10, 0.1.
| Model | log-loss | AUC | AP | R@100 |
|---|---|---|---|---|
| S-NEM old settings | 29.23 | 0.9503 | 0.0549 | 0.3725 |
| S-NEM new settings | 28.64 | 0.9512 | 0.0645 | 0.3888 |
| Activity only | n/a | 0.9411 | 0.0530 | 0.3622 |
| Logistic activity+community | 28.04 | 0.9442 | 0.0527 | 0.3626 |
| Logistic + content | 27.66 | 0.9512 | 0.0602 | 0.3861 |
| Logistic all features | 27.58 | 0.9512 | 0.0610 | 0.3892 |
| Logistic + learned resonance | 28.09 | 0.9467 | 0.0615 | 0.3724 |
- The new settings improve every metric over the old ones on news too (AP +0.010, R@100 +0.016, log-loss -0.6).
- New S-NEM vs logistic (S-NEM minus model, bootstrap): AUC tied with +content and all features (0.0000 / 0.0000, intervals include 0); beats activity-only
  logistic by +0.007; AP is BELOW the logistic with content (-0.0043 [-0.0066,-0.0022]) and all features (-0.0035); log-loss is worse than
  every logistic (by 0.55 to 1.06). So the ranking win seen on Reddit does not transfer to news: here S-NEM only ties the best logistic on AUC and loses on AP/log-loss.
- Resonance still matters: switching it off costs AUC -0.0101 [-0.012,-0.0081] and AP -0.0114.
- Caveat: no news-specific recalibration or tuning was done; the logistic models were fitted on news data, so they have a home-ground advantage.

## 11. Follower graphs: seed boost and feed rescale (`benchmarks/follower_boost.py`, `results/sem2_follower_boost_*.json`)
Grid feed scale {1,0.5,0.25,0.1} x boost {1,4,16} chosen on calibration log-loss.
- PolitiFact: selected scale 1 / boost 1 (the existing calibration); no change.
- BuzzFeed: selected 0.5 / 16. Evaluation (136 cascades) log-loss 294.3 -> 285.4 (change -8.86 [-15.09, -3.50], improved), AUC -0.0014 [-0.0051, +0.0023] (no change),
  AP -0.0024 [-0.0035, -0.0014] (slightly worse), Recall@k -0.0065 [-0.0116, -0.0025]. As on Reddit, the boost improves calibration, not ranking.

## 12. Seven-state timing with a flexible time warp (`timing_states.py --warp`, `results/sem2_timing_warp.json`)
Each variant gets a power-law warp t = tau * s^gamma (tau in 0.03..64 min, gamma in 0.4..2.5, fitted on 200 calibration cascades), evaluated on 600
evaluation cascades, 40 replicates. Held-out LL per participant (empirical-histogram reference -3.313): seven states -3.323, five -3.426, three
(two-step) -3.407, one-rate S-I-R -3.583. Seven minus others (paired bootstrap): +0.103 [0.034, 0.178], +0.084 [0.023, 0.151], +0.260 [0.207, 0.315].
- The warp lets every model fit the delay shape much better (seven states reaches the empirical reference), and the advantage shrinks from ~0.55-0.67 to ~0.08-0.26,
  but the seven-state funnel is still best with intervals excluding 0 for all comparisons.
- Caveats: the best gamma is at the grid edge (2.5) for two variants and tau at 0.03 for two; the warp has two free parameters per variant vs one before,
  and the three-state/five-state variants were not given their own retuned rates. A first run with tau >= 0.5 had the same ordering (gaps 0.16-0.30).
  Supports "the seven-state delay structure is not just a rescaled time axis"; does not show the seven states are identifiable.

## 13. News: allocation re-tuning on the news calibration cascades (Kaggle `snem-job-newstune`, `results/sem2_news_tune_{s01,s02,s05}.json`)
Grid theta {0.5,0.7,0.9} x alpha {5,10} x community weight {0,0.1,0.3} at feed scale {0.1,0.2,0.5} (boost 16), 1,000 calibration cascades, selection on calibration, evaluation on 3,000 cascades.
- Calibration AUC and AP both pick theta 0.9, alpha 10, cw 0.1 at every scale, the same allocation as the Reddit re-tune (independent confirmation).
- Log-loss prefers a larger feed scale: best at scale 0.5 with theta 0.9, alpha 5, cw 0 (the scale/boost of the volume step was tuned on Reddit only).
- Evaluation of that log-loss-selected setting vs the old settings: log-loss 28.26 -> 27.66 (-0.60 [-0.70,-0.48]), AUC +0.0011 [+0.0004,+0.0018], AP +0.0067 [0.0049,0.0084], R@100 +0.0215 [0.016,0.027].
  Its absolute values (log-loss 27.66, AUC 0.9514, AP 0.0615, R@100 0.394) are on par with the best logistic model from section 10 (27.58, 0.9512, 0.0610, 0.389): a tie, not a win.
  (Note the evaluation numbers of the "old" row differ by feed scale because the scale multiplies the old beta_f.)
- So on news the simulator needs news-specific volume tuning to reach the logistic baseline; the Reddit-tuned volume (scale 0.2) transfers for ranking but not for log-loss.

## 14. Correction of section 9 and theory checks (`docs/THEORY_sem2_additions.md`)
- Section 9 computed the "direct" column from `p_exposed` (exposure probability), not from the join probability, and its "oracle" strategy selected users on noisy simulated probabilities
  (winner's curse). Fixed: `SnemRunner.last_p_active` now stores the join probability; the oracle was replaced by "top feed share". Rerun (`results/sem2_interventions.json`; the old files are `*_v1_exposure_direct.*`).
  Net results are unchanged within noise: k=3,000 top feed share 0.564 [0.422, 0.708] (20.0%), subreddit activity 0.467 [0.334, 0.606] (16.6%),
  resonance 0.128 (4.6%), random and overall activity no effect; k=300 nothing. Direct losses are 1.72 (subreddit activity) and 1.76 (feed share) of the 1.81 join mass.
- New: the displacement formula Delta = (g_B - s G)/(1 - s) predicts the mean reduction (observed 0.462 vs 0.549; 0.542 vs 0.520; random 0.005 vs 0.000); see the theory note.
- New: root-post down-ranking scales (size - 1) by the factor (0.525, 0.266, 0.103 against 0.5, 0.25, 0.1).

## 15. Robustness and ablation of the FINAL Reddit model (Kaggle `snem-job-robustfinal`; `results/sem2_robustness_final.json`, `results/sem2_ablation_final.json`)
Final settings (feed scale 0.2, boost 16, theta 0.9, alpha 10, cw 0.1).
- Simulation settings (1,500 evaluation cascades): AUC 0.9630, AP 0.0461, Recall@100 0.3394 are identical for n_sims 20/40/80 and steps 100/150/250 (the ranking score does not depend on
  these at the reported precision); log-loss moves by at most 0.09 (n_sims=20: +0.093 [0.006, 0.196], n_sims=80: -0.038 [-0.088, 0.016]; steps 100/250: +0.015/-0.003, intervals include 0).
- Funnel variants at the final settings, NOT re-calibrated (favours the seven states): ranking metrics identical for all four funnels (outcomes cannot separate the funnels, consistent with supplement S7);
  log-loss worse than the seven-state model by +0.098 [0.032, 0.184] (five states), +0.089 [0.020, 0.174] (three states), +0.385 [0.286, 0.518] (one-rate S-I-R).
- Ablation, 3,000 evaluation cascades, seed 43 (full: log-loss 21.68, AUC 0.9632, AP 0.0512, R@100 0.338): resonance off AUC -0.0069 [-0.0082,-0.0056], AP -0.0099, R@100 -0.032;
  no audience weighting AUC -0.102 [-0.108,-0.096], AP -0.034, R@100 -0.189; no community blend AUC -0.0001 [-0.0002,0.0001] (no effect); theta 0.6/0.75 no change in AUC (log-loss 21.57/21.63,
  slightly better than 21.68); alpha 5 AUC -0.0006, AP -0.0021 (log-loss better, 21.50); alpha 20 AUC -0.0020, AP -0.0051, log-loss 22.82 (worse).
  Take-away: audience weighting is by far the most important component, then resonance; the community blend and theta in 0.6-0.9 are immaterial for ranking, and alpha trades log-loss (smaller) against ranking (larger).

## 16. FROZEN protocol: 3 sampling seeds, final settings (Kaggle `frozenreddit`, `frozennews`; `results/frozen/{reddit,news}_seed{42,43,44}.json`; tables `paper_assets/tables/tab_{reddit,news}_final*.md`)
Seeds 42/43/44 change both the calibration sample (1,500 Reddit / 1,000 news cascades, train period 25-27 May) and the evaluation sample (3,000 cascades, 28-31 May); logistic baselines refitted per seed. Settings frozen before the run:
Reddit scale 0.2, boost 16, theta 0.9, alpha 10, cw 0.1; news scale 0.5, boost 16, theta 0.9, alpha 5, cw 0 (the news-tuned setting of section 13).
| | Reddit S-NEM | Reddit best logistic (all features) | News S-NEM | News best logistic (all features) |
|---|---|---|---|---|
| log-loss | 21.30 (21.03-21.65) | 21.27 | 27.05 (26.60-27.69) | 27.06 |
| AUC | 0.9630 (0.9617-0.9641) | 0.9624 | 0.9515 (0.9508-0.9522) | 0.9517 |
| AP | 0.0515 (0.0510-0.0523) | 0.0502 | 0.0601 (0.0586-0.0615) | 0.0600 |
| Recall@100 | 0.344 (0.338-0.350) | 0.337 | 0.388 (0.382-0.394) | 0.386 |
Seed-42 paired differences (model minus S-NEM, 95% bootstrap): Reddit, logistic all-features AUC -0.0006 [-0.0012,-0.0001], R@100 -0.0133 [-0.0207,-0.0058], AP -0.0019 [-0.0047,+0.0011], log-loss -0.05 [-0.34,+0.18];
news, logistic all-features AUC -0.0002 [-0.0009,+0.0004], AP -0.0006 [-0.0024,+0.0013], R@100 -0.0048 [-0.0102,+0.0006], log-loss -0.10 [-0.31,+0.09].
- The conclusion to carry into the paper: S-NEM ties the best learned logistic model on log-loss and AP on both datasets; it is marginally ahead on AUC/Recall@100 on Reddit (+0.0006 AUC, +0.007 R@100, intervals just exclude 0 on seed 42) and tied on news.
  Both clearly beat activity-only (Reddit +0.0065 AUC, news +0.0101) and S-NEM with resonance off (AUC -0.0064 Reddit, -0.0103 news).
  Seed-to-seed ranges of S-NEM are as wide as the gap to the logistic model, so "better than logistic" should not be claimed; "matches a learned model with no fitted weights beyond five parameters" is supportable.
- Note the news setting was tuned on news calibration data; the Reddit setting on Reddit calibration data. The simulator has about 6 tuned parameters; each logistic has fitted weights per dataset.

## 17. Persona-recipe ablation (GPU Kaggle job `personaabl`; `results/persona_ablation/`)
The training comments of the 20,000 persona users (1,687,119 comments) were re-encoded; the v2 recipe (consistency x emotion x time-decay x score weights) was reproduced exactly (mean cosine 1.000 to the stored personas).
For each variant a new bundle was built and the final-model comparison run (Reddit settings, 1,000 calibration / 2,500 evaluation cascades, seed 42; single run, no paired interval on the difference).
| Persona | cos to v2 | S-NEM AUC | AP | R@100 | log-loss | resonance gain (AUC, on minus off) | logistic + content AUC |
|---|---|---|---|---|---|---|---|
| v2 (stored) | 1.000 | 0.9618 | 0.0495 | 0.344 | 21.19 | +0.0065 | 0.9611 |
| plain mean | 0.981 | 0.9624 | 0.0496 | 0.346 | 21.09 | +0.0071 | 0.9617 |
| v2 without consistency | 0.991 | 0.9623 | 0.0489 | 0.346 | 21.09 | +0.0071 | 0.9616 |
| v2 without time decay | 1.000 | 0.9618 | 0.0494 | 0.345 | 21.18 | +0.0065 | 0.9611 |
| v2 without score weight | 0.992 | 0.9618 | 0.0495 | 0.347 | 21.17 | +0.0065 | 0.9611 |
| v2 without emotion weight | 0.999 | 0.9618 | 0.0498 | 0.344 | 21.19 | +0.0065 | 0.9611 |
- The weighting recipe gives no measurable benefit: the plain mean of a user's comment embeddings is as good (AUC +0.0006, log-loss -0.10, both within what one seed can move).
  Only the consistency weight changes the persona noticeably, and removing it also leaves results unchanged or slightly better.
- The resonance gain is the same for all personas (about +0.007 AUC), so the semantic result does not depend on the recipe.
- Consequence for the paper: do not present the v2 weights as a validated design choice; say that a plain mean performs equally and the weights were kept from the original design.
  Power is limited: the variants are 98-100% similar to v2, and there is one seed.

## 18. Follower graphs, 3 full re-calibrations (Kaggle `followfrozen`; BuzzFeed `results/frozen/follower_BuzzFeed_seed{1,2,3}.json`)
BuzzFeed, three independent calibrations (grid search from scratch, seed changes the Monte-Carlo streams; 136 evaluation cascades): S-NEM + feed AUC 0.759 / 0.744 / 0.755 (mean 0.753), AP 0.070 / 0.069 / 0.071,
log-loss 292.4 / 290.0 / 290.9, versus IC AUC 0.501 / 0.504 / 0.501. The selected configurations differ between seeds (theta 0.2-0.5, alpha 2-5, community weight 0.3-1.0): the calibration is not sharply identified, the ranking is stable.
PolitiFact: first attempt failed (its bundle was not in the current `snem-fakenews` output); rerun as `followpf` with the bundle attached as the private dataset `snem-bundle-politifact`.

## 19. Why free-form (phase-type) delays are not run for the reduced funnels
A timing test that gives each variant an arbitrary monotone map from simulated steps to minutes cannot discriminate: any one-dimensional delay distribution can be matched exactly by a monotone (quantile) map,
so every variant would reach the empirical-histogram reference (-3.31) and the comparison would be empty by construction. The informative test is therefore the parametric one: the structure of the funnel
(rates tied to the states) with at most a low-dimensional time map. Sections 8 and 12 report that test (one scale; scale + power-law warp); the seven-state funnel stays ahead (+0.08 to +0.26 log-lik with the warp).
A stronger test would constrain the reduced variants to their own fitted rate parameters (phase-type with free rates, recalibrated per variant on timing) and is left as future work; it is the only open item on the seven-state question.

## 20. PolitiFact re-calibrations change the headline (Kaggle `followpf`, `followpf42`; `results/frozen/follower_PolitiFact_seed{42,1,2,3,4}.json`)
The original PolitiFact result (seed 42, AUC 0.701) is reproduced exactly with the current code, so there is no code drift; it is a worse local optimum of the coordinate-descent calibration.
Five full calibrations from scratch (77 evaluation cascades):
| seed | calibration log-loss | S-NEM + feed AUC [95% CI] | resonance off AUC | activity-only AUC |
|---|---|---|---|---|
| 42 (original) | 134.1 | 0.701 [0.657, 0.742] | 0.703 | 0.725 |
| 1 | 115.4 | 0.764 [0.733, 0.794] | 0.709 | 0.725 |
| 2 | 116.7 | 0.764 [0.731, 0.796] | 0.711 | 0.725 |
| 3 | 121.7 | 0.762 [0.729, 0.793] | 0.700 | 0.725 |
| 4 | 115.1 | 0.765 [0.731, 0.796] | 0.711 | 0.725 |
The four better calibrations (lower calibration log-loss, selected on calibration data only) agree: community weight 0 (vs 0.6), AUC 0.762-0.765, AP 0.169-0.173, log-loss 146-159, and now content resonance adds about +0.05 AUC (0.764 vs 0.709) instead of nothing,
which agrees with the within-activity semantics result for PolitiFact (0.657). The feed model also sits above activity-only (0.725), but with 77 cascades the unpaired intervals overlap. CORRECTION (section 23): the paired differences were already in the JSON files and are significant for four of five calibrations.
- Consequences: the paper's PolitiFact numbers should come from this table (mean of the five or of the lowest-calibration-loss runs, reporting the spread honestly), not from the single seed-42 run; the "resonance is minor on Twitter" sentence in HANDOVER 10.6 must be revised for PolitiFact.
- The network channel: beta_0 0.01 on seeds 42/1/2/4 and 0.03 on seed 3 (BuzzFeed 0.001); network-off AUC is unchanged (seed 4: 0.764 vs 0.765).
- Lesson: on small datasets the calibration is not unique; report several calibrations. BuzzFeed shows the same (section 18) but with stable ranking.

## 21. Constrained phase-type delays (local; `benchmarks/phase_type_delays.py`, `results/sem2_phase_type_delays.json`)
Delay (root post -> first comment) modelled as a chain of k exponential stages with free rates (hypoexponential), fitted on calibration delays (27,632), scored on evaluation delays (27,029).
Held-out log-likelihood per delay: -3.2866 for every k = 1..6 (shape-free empirical reference -3.184). Extra stages collapse to near-instant rates; the best fit is one exponential (mean about 340 min).
Interpretation: the family is structurally unable to represent over-dispersed (heavy-tailed) delays, since a chain of exponentials has coefficient of variation <= 1. The test therefore neither supports nor refutes funnel depth.
It also shows the observed delay law is not "stages in series"; the earlier simulator timing advantage (sections 8, 12) comes from the joint exposure + funnel dynamics. Seven-state framing stays exploratory; this closes the open item.

## 22. BuzzFeed persona variants (Kaggle `personavar`, `bfmpnet`; `results/sem2_persona_variants_BuzzFeed.json`, `results/frozen/follower_BuzzFeed_mpnet_seed{42,1,2}.json`)
Screen of 10 persona recipes by within-activity cosine AUC, selection on the CALIBRATION cascades (evaluation reported only):
base MiniLM 0.602 / 0.524; plain mean 0.601 / 0.524; chunked text 0.588 / 0.523; centred 0.618 / 0.533; MPNet 0.622 / 0.535; smoothing over follow-neighbours (weight 0.5, 1, 2) 0.612, 0.617, 0.616 / 0.536, 0.544, 0.549;
**MPNet + neighbour smoothing 1: 0.628 / 0.551 [0.511, 0.592]** (selected). Persona smoothing uses train-article personas only (no leakage).
Full pipeline (3 independent calibrations, 136 evaluation cascades) with the selected persona: S-NEM + feed AUC 0.781 / 0.776 / 0.781 (old persona 0.744-0.759), AP 0.077 / 0.102 / 0.076;
activity-only 0.7605, resonance off 0.7605 (identical to activity-only), content similarity alone 0.703-0.704. So content resonance now adds about +0.015 to +0.02 AUC over activity on BuzzFeed, and the model ranks above activity-only in all three calibrations.
Caveats: paired intervals versus activity-only were not computed (marginal gains, 136 cascades; per-seed intervals overlap); the recipe differs from PolitiFact/Reddit (MPNet + smoothing), so cross-platform comparisons must say so; the persona choice was made on calibration cascades only.

## 23. Paired tests against activity-only (from the saved per-cascade bootstraps; no new runs)
Activity-only minus S-NEM + feed, AUC, paired cascade bootstrap (negative = S-NEM better):
- PolitiFact (77 cascades): seeds 1-4: -0.0387 [-0.073, -0.008], -0.0393 [-0.075, -0.009], -0.0372 [-0.069, -0.008], -0.0398 [-0.072, -0.009]: S-NEM significantly better. Seed 42 (the local optimum): +0.024 [-0.014, +0.064], not different.
- BuzzFeed, MPNet persona (136 cascades): -0.0151 [-0.031, +0.0008] (seed 1), -0.0205 [-0.032, -0.0087] (seed 2), -0.0205 [-0.032, -0.0087] (seed 42): better in two of three, borderline in the third.
- BuzzFeed, MiniLM persona: +0.001, +0.017, +0.005 (activity-only equal or better).
The earlier statement that the PolitiFact gap over activity-only is not significant was based on unpaired intervals and is withdrawn for the four good calibrations. AP is not different on either platform; BuzzFeed log-loss is better with resonance off (279.7 vs 285.7).

## 24. Stronger learned baselines: gradient-boosted trees (Kaggle `learners`, `learnersnews`; `results/sem2_learners_{reddit_seed42,reddit_seed43,news_seed42}.json`)
Same training rows/weights and features as the logistic baselines; 1,500 (news 1,000) calibration cascades, 2,000 evaluation cascades; HistGradientBoosting (300/150 trees, early stopping). Paired bootstrap (model minus S-NEM).
| | Reddit s42 AUC / R@100 / log-loss | Reddit s43 | News s42 |
|---|---|---|---|
| S-NEM + feed | 0.9620 / 0.353 / 21.32 | 0.9643 / 0.346 / 21.54 | 0.9510 / 0.392 / 27.84 |
| Logistic (all features) | 0.9609 / 0.335 / 21.22 | 0.9637 / 0.345 / 21.46 | 0.9509 / 0.388 / 27.66 |
| GBDT (scalar features) | 0.9603 / 0.323 / 20.89 | 0.9622 / 0.333 / 21.16 | 0.9495 / 0.387 / 27.46 |
| GBDT (+ resonance products) | 0.9583 / 0.320 / 21.10 | 0.9583 / 0.319 / 21.35 | 0.9478 / 0.379 / 27.97 |
GBDT AUC minus S-NEM: -0.0017 [-0.0029, -0.0006], -0.0020 [-0.0032, -0.0009] (Reddit), -0.0015 [-0.0030, -0.0002] (news); Recall@100 -0.030 / -0.014 / -0.004.
Reading: trees do not beat S-NEM on ranking (S-NEM marginally better, small); trees have the best log-loss (about 0.3-0.4 below S-NEM), i.e. they are better calibrated in probability. Paper line: "S-NEM matches or marginally exceeds gradient-boosted trees and logistic models on ranking; trees are better calibrated".
The first MLP run (weighted fit) failed to train (AUC 0.67-0.83): invalid, not reported; refit with prior correction (jobs `mlpreddit`, `mlpnews`).

## 25. PolitiFact persona screen (`pfvar`; `results/sem2_persona_variants_PolitiFact.json`)
Within-activity cosine AUC, calibration / evaluation: base MiniLM 0.834 / 0.657; MPNet 0.835 / 0.643; MPNet + smoothing 0.821 / 0.646; MiniLM + smoothing 0.5 0.831 / 0.660; others 0.78-0.83 / 0.636-0.651 (78 / 77 cascades, intervals +-0.06).
No recipe differs from the original beyond noise; smoothing and the stronger encoder, which helped BuzzFeed, do nothing for PolitiFact. Decision (no evidence to change): keep the MiniLM persona for PolitiFact. The recipe choice is therefore dataset-specific and must be stated.

## 26. MLP baseline, refit (Kaggle `mlpreddit`, `mlpnews`; `results/sem2_mlp_{reddit,news}_seed42.json`)
MLP (128, 64) on the six scalar features plus the 384 persona x meme products, trained unweighted on the sampled rows and prior-corrected by the weight ratio (the weighted fit of section 24 did not train).
Reddit: AUC 0.9450 vs S-NEM 0.9620 (difference -0.0170 [-0.0195, -0.0145]), Recall@100 0.276 vs 0.353, log-loss 22.32 vs 21.32. News: AUC 0.9374 vs 0.9510 (-0.0136 [-0.0162, -0.0111]), Recall@100 0.323 vs 0.392, log-loss 29.87 vs 27.84.
Single run, untuned (no hyper-parameter search): treat as "an untuned neural baseline", not a ceiling. Combined with section 24: on ranking S-NEM >= logistic ~ GBDT > MLP; on log-loss GBDT is best.

## 27. Multi-start calibration, PolitiFact (Kaggle `mspf`; `results/multistart/ms_PolitiFact_start{0..7}.json`)
Same bundle, same Monte-Carlo seed (7), coordinate descent started from the default point (start 0) and from 7 random grid points. Sorted by calibration log-loss:
| start | calib log-loss | eval AUC | AP | eval log-loss | selected beta_feed / theta / alpha / audience power / c_w / beta_0 |
|---|---|---|---|---|---|
| 1 | 115.2 | 0.7468 | 0.129 | 150.8 | 0.13 / 0.7 / 10 / 0.5 / 0 / 0.1 |
| 0 (default) | 116.2 | 0.7457 | 0.128 | 151.0 | 0.10 / 0.7 / 10 / 0.5 / 0 / 0.03 |
| 3 | 127.3 | 0.7782 | 0.180 | 149.6 | 0.13 / 0.7 / 5 / 1.5 / 0 / 0.1 |
| 4 | 138.9 | 0.7487 | 0.178 | 161.5 | 0.10 / 0.6 / 10 / 1.5 / 0.3 / 0.1 |
| 7 | 141.2 | 0.7291 | 0.174 | 154.2 | 0.10 / 0.5 / 5 / 1.5 / 0.6 / 0.01 |
| 2 | 146.4 | 0.7396 | 0.167 | 166.2 | 0.08 / 0.5 / 10 / 1.0 / 0.3 / 0.03 |
| 5 | 149.1 | 0.7321 | 0.158 | 177.8 | 0.06 / 0.7 / 5 / 1.5 / 0.3 / 0.1 |
| 6 | 151.0 | 0.6837 | 0.174 | 163.7 | 0.10 / 0.3 / 10 / 1.0 / 1.0 / 0.001 |
Evaluation AUC spans 0.684-0.778 across starts; calibration log-loss spans 115-151, so the coordinate descent does end in different local optima. Spearman correlation between calibration log-loss rank and evaluation AUC rank: +0.74 (lower calibration loss, higher AUC).
The pre-declared rule (lowest calibration log-loss) selects start 1: AUC 0.7468, above activity-only (0.7248) by +0.022; 7 of 8 starts are above activity-only. It does not select the best start (3: 0.778), which has a higher calibration loss.
Note: these runs (MC seed 7, bundle rebuilt in the kernel) give a lower default-start AUC (0.746) than the earlier calibrations with seeds 1-4 (0.762-0.765): the Monte-Carlo stream moves the result by about 0.02. Reporting rule for the paper: give the selected-by-rule run, and the range over starts, never a single hand-picked calibration. Overall PolitiFact S-NEM+feed AUC: 0.68-0.78 over 13 calibrations (5 seed runs + 8 start runs), median about 0.75, activity-only 0.725.

## 28. Temporal robustness: evaluation day by day (Kaggle `tempdays`; `results/temporal/day{25..31}.json`)
Final Reddit settings, personas frozen at 24 May. Each day is evaluated separately (1,500 cascades per day); the logistic baselines and the calibration cascades come from 25-27 May excluding the evaluated day. Days 25-27 are in-sample for the S-NEM hyper-parameters (tuned on a 25-27 May sample); 28-31 May are clean.
| day | S-NEM AUC | R@100 | log-loss | logistic (all features) minus S-NEM, AUC | resonance off minus S-NEM, AUC | activity-only AUC |
|---|---|---|---|---|---|---|
| 25 (in-sample) | 0.9636 | 0.338 | 24.13 | -0.0019 [-0.0031, -0.0009] | -0.0075 [-0.0093, -0.0058] | 0.9561 |
| 26 (in-sample) | 0.9654 | 0.366 | 22.65 | -0.0002 [-0.0008, 0.0003] | -0.0050 [-0.0066, -0.0035] | 0.9605 |
| 27 (in-sample) | 0.9646 | 0.351 | 20.96 | -0.0001 [-0.0005, 0.0004] | -0.0068 [-0.0088, -0.0050] | 0.9579 |
| 28 | 0.9646 | 0.349 | 22.01 | -0.0009 [-0.0014, -0.0002] | -0.0064 [-0.0081, -0.0048] | 0.9582 |
| 29 | 0.9648 | 0.343 | 21.41 | -0.0004 [-0.0010, 0.0002] | -0.0063 [-0.0084, -0.0043] | 0.9585 |
| 30 | 0.9590 | 0.320 | 23.17 | -0.0005 [-0.0011, 0.0000] | -0.0070 [-0.0089, -0.0052] | 0.9520 |
| 31 | 0.9635 | 0.368 | 19.83 | -0.0006 [-0.0012, 0.0000] | -0.0075 [-0.0097, -0.0052] | 0.9560 |
Findings: (i) S-NEM's AUC is stable (0.959-0.965) across all seven days, with no decline as the personas age (0-7 days after the freeze); the dip on 30 May affects every model equally (activity-only 0.952). (ii) The resonance gain is present every day (+0.005 to +0.0075 AUC). (iii) The tie with the learned logistic model holds every day (difference -0.0001 to -0.0019, only day 25 and 28 exclude zero). Not tested: a full rolling origin (persona rebuilt on another cut-off date, which requires re-encoding); stated as a limitation.

## 29. Multi-start calibration, BuzzFeed with the MPNet + smoothed persona (Kaggle `msbf`; `results/multistart/ms_BuzzFeed_start{0..3}.json`)
Same bundle and Monte-Carlo seed (7); default start plus 3 random starts. Sorted by calibration log-loss:
| start | calib log-loss | eval AUC | AP | eval log-loss | activity-only minus S-NEM, AUC | beta_feed / theta / alpha / audience power / c_w / beta_0 |
|---|---|---|---|---|---|---|
| 1 | 233.6 | 0.7756 | 0.102 | 291.5 | -0.0151 | 0.13 / 0.7 / 10 / 1.5 / 0 / 0 |
| 3 | 235.3 | 0.7878 | 0.080 | 280.8 | -0.0273 | 0.13 / 0.7 / 2 / 1.5 / 0 / 0.003 |
| 0 (default) | 237.1 | 0.7801 | 0.082 | 282.8 | -0.0196 | 0.10 / 0.7 / 5 / 1.5 / 0.3 / 0 |
| 2 | 245.5 | 0.7622 | 0.073 | 299.5 | -0.0017 | 0.10 / 0.4 / 2 / 1.5 / 0.3 / 0.003 |
The rule (lowest calibration log-loss) selects start 1: AUC 0.7756, 0.015 above activity-only (0.7605). AUC range over starts 0.762-0.788; every start is at or above activity-only; the worst calibration (loss 245.5) gives the smallest gain (+0.002), the best three give +0.015 to +0.027. Together with the three earlier MPNet calibrations (0.776-0.781) there are 7 calibrations, AUC 0.762-0.788 (median 0.78), all >= activity-only. Network rate beta_0 is near 0 in the selected settings, as before.
Takeaway for both follower graphs: calibration is start- and noise-dependent (spread 0.03 AUC on BuzzFeed, 0.09 on PolitiFact) but the selected-by-rule run is above activity-only on both; report the selected run plus the range.
