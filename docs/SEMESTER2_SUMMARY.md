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

## Not done / next
- Intervention (seeding, moderation, herd immunity) studies using the calibrated model: not started. Note: with beta_0 = 0 the seed identity barely matters in the feed model; interventions are about the feed.
- Semantics on BuzzFeed: negative; test a better persona for article sharers (more history per user), or more articles.
- Seven states: the timing test used reduced variants with their own re-calibrated feed rates; harden with free-form (phase-type) delays and a paired bootstrap over cascades.
- Re-run the news and Twitter benchmarks with the seed-boost model and re-tuned allocation (not run; the volume/allocation changes were only validated on Reddit).
- Papers, supplement and deck still carry the old numbers; update when ready.
