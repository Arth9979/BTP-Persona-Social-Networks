# Semester 2: what was run, what changed, what is left

Full numbers, files and caveats are in `RESULTS_LOG_sem2.md` (sections referenced below). Papers/deck were not touched.

## Model changes (all in `core/simulate_semantic_epidemic_v3.py`, default behaviour unchanged)
- `seed_boost`: the root post reaches a larger audience than later replies (feed-rate multiplier for the seed). Calibrated value 16 with replies at 0.2 x the old feed rate (= 0.008).
- `frailty_shape`: gamma cascade-level virality. Implemented, tested, **not useful** (best shape = 0).
- `last_sizes`, `last_join_steps`: per-replicate cascade sizes and participant join steps (used by the size and timing studies).
- Allocation re-tuned on 1,500 calibration cascades: theta 0.9, alpha 10, community weight 0.1 (was 0.4, 5, 0.3).

## Headline results
| Question | Answer | Section |
|---|---|---|
| BuzzFeed full evaluation | Feed AUC 0.753 vs IC 0.502; network lowers log-loss (311.8 → 296.6) but not AUC | 1 |
| Do semantics add beyond activity? | Yes on Reddit (0.637 [0.622, 0.652]) and PolitiFact (0.657, 77 cascades); no on BuzzFeed (0.524, 136 cascades). Resonance off costs 0.0064 AUC | 2, 2b, 2c, 7 |
| Cascade size | Point MAE has a floor of about 2.06 (constant 2.12). Simulator size distribution was badly underdispersed (64% singletons vs 17%); fixed to CRPS 1.71 vs marginal 1.665 and log-loss 21.55 → 21.14 by seed boost | 3a-3d |
| Network channel | Follower graphs: significant log-loss gain (+7.3 PolitiFact, +15.2 BuzzFeed when switched off), no AUC gain. Reddit: any beta_0 > 0 hurts, so 0 is correct | 4, 6b |
| Seven states | Timing favours the full funnel: held-out log-lik −4.79 vs −5.32 for the best three-state, replicated on a second sample (−4.74 vs −5.24) | 5a, 5b |
| Ranking vs logistic baselines | Re-tuned S-NEM AUC 0.9617 beats every logistic model on AUC and R@100 (like-for-like, same data); log-loss tied | 6c, 6d, 7 |

| Seven-state timing, bootstrap | Seven-state advantage +0.55 to +0.67 held-out log-lik, all 95% CIs exclude 0 (600 eval cascades) | 8 |
| Interventions | Blocking 300 users: no effect; 3,000 best-chosen: -20% size; feed shares are reallocated (displacement). Down-ranking the root post to x0.25 cuts size to 53% | 9 |
| News transfer (no recalibration) | New settings beat old on all metrics; AUC only ties the best logistic, AP and log-loss are worse than logistic | 10 |
| Follower graphs, boost | PolitiFact unchanged; BuzzFeed log-loss improves (-8.9), AUC/AP not | 11 |

| Frozen protocol (3 seeds) | Reddit: S-NEM AUC 0.9630, best logistic 0.9624 (tie, marginal edge); news: 0.9515 vs 0.9517 (tie). Both beat activity-only and resonance-off | 16 |
| Robustness / ablation, final model | Ranking insensitive to n_sims and steps; audience weighting is the main component (AUC -0.102 if removed), resonance next (-0.007), community blend nothing | 15 |
| Persona recipe | v2 weights give no benefit; plain mean equal (AUC 0.9624 vs 0.9618) | 17 |
| BuzzFeed, 3 calibrations | AUC 0.753 (0.744-0.759) vs IC 0.50 | 18 |
| Theory additions | Seed boost scales (size-1); blocking displacement formula; tests | 14, `THEORY_sem2_additions.md` |

## Paper-readiness files
`docs/CLAIM_LEDGER.md` (what each claim needs), `docs/REPRODUCE_sem2.md` (commands and Kaggle jobs), `paper_assets/` (generated tables and figures), `docs/THEORY_sem2_additions.md`.

## Not done / next
- Semantics on BuzzFeed: negative; a better persona is untested (the persona-recipe ablation suggests the recipe matters little on Reddit).
- Seven states: constrained phase-type delays per reduced variant (free-form delays are uninformative, log section 19).
- A second month of Reddit is not available on Kaggle (May 2015 only).
- Interventions: only expected size on 100 cascades; displacement is a model assumption, untested.
- Papers, supplement and deck still carry the old numbers; update when ready (claim ledger lists what changes).
- Kaggle key rotation; choose the license (MIT placeholder added); merge `new-work` into `main`.
