# Claim ledger for the final paper

Status: **KEEP** = supported as stated; **NARROW** = keep with the stated limit; **REPLACE** = old number or wording superseded;
**DROP** = not supported; **UNTESTED** = say so or leave out. "Frozen" = `results/frozen/`, 3 sampling seeds, final settings
(`docs/RESULTS_LOG_sem2.md` section 16). "Log n" = section n of the results log. Numbers in brackets are 95% bootstrap intervals.

## A. Model and prediction

| # | Claim | Status | Evidence / required wording |
|---|---|---|---|
| A1 | Content does not travel along Reddit reply ties (~10% of participants ever replied to the author; ~99% already active in the subreddit) | KEEP | HANDOVER 6.1 |
| A2 | The feed channel predicts who joins far better than a calibrated IC (Reddit AUC 0.963 vs 0.747; news 0.9515 vs 0.768; PolitiFact 0.764 (0.701 for the seed-42 calibration; Log 20) vs 0.498; BuzzFeed 0.753 vs 0.502) | KEEP (IC numbers from the older calibrated run; S-NEM numbers frozen) | frozen tables; `follower_*.json`; Log 1 |
| A3 | S-NEM beats the learned logistic baselines | **DROP / NARROW** | Reddit: AUC +0.0006 [0.0001, 0.0012] and Recall@100 +0.007 over the best logistic (all features), AP and log-loss tied; news: tied on all four metrics. Say "matches a learned logistic model, with about six tuned parameters and no fitted weights" |
| A4 | A learned logistic edges the simulator (old HANDOVER wording) | REPLACE | With the re-tuned model the order reverses or ties (A3) |
| A5 | Most of the ranking comes from activity (activity-only AUC 0.955-0.957 Reddit, 0.941 news) | KEEP | frozen tables; ablation: audience weighting off costs AUC 0.102 (Log 15) |
| A6 | Resonance (content) adds a small significant ranking gain | KEEP | resonance off: AUC -0.0064 [-0.0077, -0.0051] Reddit, -0.0103 [-0.0121, -0.0085] news; AP -0.011/-0.009 |
| A7 | Semantics add information beyond activity | NARROW | within-activity-strata AUC of cosine: Reddit 0.637 [0.622, 0.652]; PolitiFact 0.657 [0.594, 0.727] (77 cascades); **BuzzFeed 0.524 [0.476, 0.575], chance** (Log 2). Say: shown on Reddit and PolitiFact, not on BuzzFeed |
| A8 | Re-tuned allocation (theta 0.9, alpha 10, community weight 0.1) improves ranking | KEEP | AUC +0.0025 [0.0017, 0.0033], AP +0.0073, R@100 +0.0276 vs old on Reddit (Log 6); same setting selected independently on news (Log 13) |
| A9 | Community blend of the meme matters | DROP | c_w 0 vs 0.1: AUC -0.0001 [-0.0002, 0.0001] (Log 15) |
| A10 | Cascade size can be predicted | DROP | best covariate model MAE 2.062 vs constant 2.117, gain 0.055 [0.041, 0.069] (Log 3a). Constant beats raw simulator on MAE |
| A11 | The simulator reproduces the cascade size distribution | KEEP (after the seed boost) | CRPS 1.713 vs marginal 1.665; singletons were 64% before vs 17% observed (Log 3). Boost b=16 is a fitted parameter |
| A19 | Resonance matters on Twitter | NARROW | PolitiFact: AUC 0.764 vs 0.709 without resonance in four of five calibrations (Log 20), none in the seed-42 calibration; BuzzFeed: none (Log 1). Report as calibration-dependent on PolitiFact |
| A12 | Network channel helps | NARROW | Reddit: any beta_0 > 0 hurts (Log 6b), calibrated 0. Follower graphs: switching it off worsens log-loss by +7.3 [1.9, 13.2] PolitiFact, +15.2 [7.7, 23.5] BuzzFeed, **AUC unchanged** (Log 4). Never write "beta_0 improves" without "log-loss" |
| A13 | Frailty/virality helps | DROP (negative result) | best gamma shape = 0 (Log 3c) |
| A14 | Volume recalibration changes only calibration | KEEP | AUC/AP/R@100 unchanged, log-loss 21.55 to 21.14 (Log 3d) |
| A15 | Parameters transfer across communities | NARROW | allocation transfers (same theta/alpha/c_w selected on news, Log 13); feed volume does not for log-loss (news prefers scale 0.5, Reddit 0.2) |
| A16 | Results do not depend on simulation settings | KEEP | n_sims 20-80, steps 100-250: ranking identical, log-loss within 0.09 (Log 15) |
| A17 | Persona v2 weighting is needed | **DROP** | ablation (Log 17): plain mean AUC 0.9624 vs v2 0.9618, resonance gain +0.0071 vs +0.0065; no variant is worse. Describe the weighting as the original design, not a validated choice |
| A18 | BuzzFeed "AUC 0.82" | DROP as an evaluation | it is a calibration AUC; evaluation AUC 0.753 [0.728, 0.777] |

## B. Seven states

| # | Claim | Status | Evidence / wording |
|---|---|---|---|
| B1 | Final outcomes identify the seven states | DROP | ranking identical for every funnel variant (Log 15) |
| B2 | Arrival timing favours the full funnel | NARROW | one time scale: seven minus others +0.55 to +0.67 held-out log-lik [all CIs exclude 0] (Log 8); with a free power-law time warp the margin shrinks to +0.08 to +0.26 but stays positive (Log 12) |
| B3 | The seven states are identified / the states are real | UNTESTED | warped models approach the empirical histogram; phase-type delays per reduced variant not fitted. Keep the framing exploratory |
| B4 | Seven-state log-loss is better at the final settings | NARROW | +0.09 to +0.39 log-loss over reduced variants that were not recalibrated; favours the seven states by construction (Log 15) |

## C. Interventions and theory additions

| # | Claim | Status | Evidence / wording |
|---|---|---|---|
| C1 | Down-ranking a post by f scales (size - 1) by f | KEEP as a model prediction | 0.525, 0.266, 0.103 for f = 0.5, 0.25, 0.1 (Log 14); `docs/THEORY_sem2_additions.md` D1 |
| C2 | Blocking users reduces cascades only if they carry more join mass than feed share | KEEP as a model prediction | formula Delta = (g_B - sG)/(1-s) matches means (0.46 vs 0.55, 0.54 vs 0.52, random 0.005 vs 0) |
| C3 | Blocking 300 users does nothing; 3,000 users chosen by feed share removes 20% | KEEP as a model prediction | Log 14 |
| C4 | Real platforms reallocate feed exposure after blocking | UNTESTED | structural assumption (feed shares renormalised) |
| C5 | Herd immunity needs removed mass 1 - 1/R0 | NARROW | holds only without renormalisation; with renormalisation see D2 (replace the paper's paragraph) |
| C6 | Semantic threshold beta_c / E[psi] | REPLACE | E[psi^2] sandwich (supplement S9) |
| C7 | Semantic bottleneck, consensus/slow mixing | UNTESTED | network channel only, off on Reddit |
| C8 | Exact R0, size law, submodular seeding, final-size bound | KEEP | supplement S1-S8, checks in `feed_theory_checks.json` |
| C9 | Seed boost leaves R0 unchanged and scales the first generation | KEEP (derivation + one numerical check) | D1; add a direct R0 test before submission if the proposition goes in the paper |

## D. Other benchmarks (from the midterm and HANDOVER)

| # | Claim | Status |
|---|---|---|
| D1 | Persona cosine adds +0.107 AUC to link prediction over topology alone | KEEP (HANDOVER 6.4) |
| D2 | Persona K-means recovers communities | DROP: label propagation 0.803 and Louvain 0.758 adjusted MI beat K-means 0.59-0.61 |
| D3 | Semantic drift predicts churn (+0.014) | REPLACE: +0.014 is over degree alone; over activity + recency + degree it is +0.0014 [-0.0007, +0.0039], not significant |
| D4 | Twitter shows sharers are tied | DROP: tie diagnostic is 2.2% vs 2.7% (PolitiFact), 9.5% vs 11.0% (BuzzFeed) |
| D5 | Midterm eight-task suite and "refined v3" | REPLACE: unfair setup, superseded by the protocol |
| D6 | Two midterm result files (`benchmark_results_all_2026-04-05.json`, `benchmark_results_v3.json`) | find them or drop the citations |

## E. Required sentences, in plain wording

* "On Reddit and on news the feed model ties a logistic regression with learned weights on AUC, AP and log-loss, and is slightly ahead on Reddit AUC and Recall@100; it clearly beats activity-only and IC baselines."
* "Semantic resonance adds a significant but small gain (about 0.006 to 0.010 AUC); activity dominates."
* "The network channel is not supported on Reddit and improves log-loss but not ranking on follower graphs."
* "The intervention results are model predictions that depend on the feed-renormalisation assumption."
* "The seven-state structure is supported by arrival-time likelihood but not identified; we treat it as exploratory."


## Addendum (BuzzFeed persona, RESULTS_LOG section 22)
BuzzFeed with MPNet + neighbour-smoothed personas (selected on calibration cascades): AUC 0.776-0.781 over 3 calibrations vs activity-only 0.7605 and resonance-off 0.7605; the earlier 0.744-0.759 (MiniLM persona) should be reported as the baseline persona. Use the paired bootstrap before claiming a significant gain over activity-only. Delay test (section 21) is inconclusive by construction; keep the seven-state claim exploratory.

## Addendum 2 (learned baselines, RESULTS_LOG 24-26)
S-NEM vs learned models (paired): GBDT AUC -0.0015 to -0.0020 (S-NEM better, small; GBDT has better log-loss), logistic ties, untuned MLP -0.014 to -0.017. Say: "matches or marginally exceeds"; never "outperforms logistic". PolitiFact persona: no variant helps; BuzzFeed's MPNet+smoothing is dataset-specific (log 22, 25). PolitiFact paired gap over activity-only is significant in 4/5 calibrations (log 23).

## Addendum 3 (multi-start and temporal, RESULTS_LOG 27-29)
Follower graphs: report the run selected by lowest calibration log-loss, plus the range over calibrations (PolitiFact AUC 0.68-0.78 over 13 calibrations, selected 0.747 vs activity-only 0.725; BuzzFeed-MPNet 0.762-0.788 over 7, selected 0.776 vs 0.7605). Do not quote the single best calibration. Reddit: S-NEM AUC is stable across 25-31 May (0.959-0.965), resonance gain +0.005-0.0075 every day, tie with logistic on every day; full rolling-origin persona rebuild not tested (limitation).
