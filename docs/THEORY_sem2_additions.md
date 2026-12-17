# Theory additions for the semester-2 model (feed model with root-post boost, blocking, down-ranking)

Notation as in the supplement: feed share pi_i (sums to 1 over the audience), feed rate beta_f, next-generation matrix
K = (B~ + beta_f pi 1^T) Y, y_i = expected infectious load of user i, q_i the probability that an exposed user i joins.
Status: derivations are first-order sketches in the feed-only sub-critical regime (R0 < 1); numerical checks listed. They
are NOT yet in the paper or supplement.

## D1. Root-post boost (`seed_boost = b`)
The simulator multiplies the feed contribution of the seed (root post) by b >= 1; every other user has weight 1.
* The seed is infected at time 0 and (no waning) is never susceptible again, so b only multiplies the seed's own first-generation
  offspring. The next-generation matrix of all later generations, hence R0 = rho(K) restricted to non-seed users, is unchanged by b.
* Feed-only, sub-critical (supplement S3): E[size] = 1 + beta_f y_s / (1 - R0). With the boost, E_b[size] - 1 = b * (E_1[size] - 1).
  Consequently multiplying the post's audience by f scales the expected number of participants beyond the seed by f.
* Tests (`tests/test_sem2_features.py`): the gain of the mean size over the no-feed size scales with b (b = 2 and 4 give 2x and 4x within Monte-Carlo tolerance, feed-only world with R0 << 1). The assertion that `compute_R0_exact` is unchanged by b holds by construction (the function does not read the boost), so the scaling test is the substantive check.
* Check (`results/sem2_interventions.json`, 100 evaluation cascades, final settings, b = 16 x f): (size - 1) relative to baseline
  1.811 is 0.525, 0.266, 0.103 for f = 0.5, 0.25, 0.1 (the law predicts 0.5, 0.25, 0.1).
* Interpretation of the volume recalibration (section 3 of the log): the fitted b = 16 with feed scale 0.2 means the root post
  is seen far more than a typical comment, so the first generation is large while later generations are weak (R0 small).
  The size distribution has a heavier right tail through the seed's first-generation Poisson count; this is why the boost,
  not a frailty term, fixed the underdispersion. b is a modelling choice with the same standing as the audience weighting; it is
  fitted, not derived.

## D2. Blocking users when the feed is renormalised (displacement)
Blocked set B has feed share s = sum_B pi_i; the audience is renormalised: pi'_i = pi_i / (1 - s) for i not in B.
* First generation (feed-only): expected joiners G = beta_f b y_s sum_i pi_i q_i. After blocking,
  G' = beta_f b y_s sum_{i not in B} pi_i q_i / (1 - s). With g_B = beta_f b y_s sum_B pi_i q_i (the blocked users' own join mass),
  the reduction is Delta = G - G' = (g_B - s G) / (1 - s).
* So blocking helps only if the blocked set carries a larger share of the join mass than of the exposure mass (g_B / G > s).
  Removing users whose per-exposure join rate q_i is average leaves the cascade size unchanged: their exposure is displaced onto others.
* The R0 version: R0' = R0 * [sum_{i not in B} pi_i y_i / (1 - s)] / [sum_i pi_i y_i]. Herd immunity (supplement S10) needs removed
  users with above-average infectious load y_i per unit of feed share; S10 as stated (removed users must carry share 1 - 1/R0 of the
  feed mass) assumes the feed rate is NOT renormalised after removal. Which assumption real platforms satisfy is not tested.
* Check (`benchmarks/displacement_check.py`, `results/sem2_displacement_check.json`, 150 cascades, k = 3,000 blocked):
  random: exposure share 0.152, join-mass share 0.154, observed reduction 0.005, formula 0.000;
  subreddit activity: shares 0.941 / 0.944, observed 0.462, formula 0.549;
  top feed share: 0.959 / 0.963, observed 0.542, formula 0.520.
  Means agree; the per-cascade correlation is only 0.2 to 0.4 because the join masses are Monte-Carlo estimates (40-60 replicates).
* Selecting users by their simulated join probability (an "oracle") is NOT a valid strategy: selection on noise inflates g_B
  (first version of the study; removed).
* The feed mass is extremely concentrated: the 3,000 most active users of the subreddit hold ~94% of the feed share, which is why blocking
  300 users does nothing while blocking 3,000 users removes a fifth of the size.

## What to put in the paper
D1 as a proposition with a two-line proof and the check above; D2 as the replacement for the herd-immunity paragraph, with the
renormalisation assumption stated; a sentence that b is fitted.
