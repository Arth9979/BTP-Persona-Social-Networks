# Handover: S-NEM (Semantic Network Epidemic Model)

BTP project by Harsh Modi and Arth. This document is the full record of what
exists, what was tried, what worked, what did not, and what is left. Read
section 1 first (10 minutes), then use the rest as a reference.

Contents

1. [Project in one page](#1-project-in-one-page)
2. [Repository map and how to run things](#2-repository-map-and-how-to-run-things)
3. [History: how we got here](#3-history-how-we-got-here)
4. [The model, as it is now](#4-the-model-as-it-is-now)
5. [Data and evaluation protocol](#5-data-and-evaluation-protocol)
6. [Experiments and results](#6-experiments-and-results)
7. [What worked and what did not (summary)](#7-what-worked-and-what-did-not-summary)
8. [Theory](#8-theory)
9. [Paper, supplement and presentation: current state](#9-paper-supplement-and-presentation-current-state)
10. [Corrections and things to be careful about](#10-corrections-and-things-to-be-careful-about)
11. [Open items and suggested next steps](#11-open-items-and-suggested-next-steps)
12. [Practical gotchas](#12-practical-gotchas)

---

## 1. Project in one page

**Goal.** Model how a piece of content spreads on a social network when
transmission depends on *meaning*: what a user cares about (a **persona**
vector) against what the post says (a **content** vector).

**The model (S-NEM).** Every user has a persona (a weighted average of
MiniLM sentence embeddings of their past comments, 384-d). A post has a content
vector. Their cosine similarity gives a **resonance** score
`psi = sigmoid(alpha * (cos - theta))`. A seven-state funnel
(S, E, V, P, I, B, R: susceptible, exposed, viewer, passive engager, sharer,
booster, recovered) moves users from seeing a post to sharing it. Content
reaches a user through two channels:

* the **network channel**: contacts who share it (the midterm model);
* the **feed channel** (new after the midterm): the whole community sees it,
  weighted by how active and how resonant each user is.

**Main empirical finding.** On Reddit, content does not travel along reply ties
(only ~10% of thread participants had ever replied to the thread's author; ~99%
were already active in the subreddit). With the **feed channel** and a
calibrated resonance the model predicts who joins a thread far better than a
calibrated Independent Cascade model (AUC 0.959 vs 0.747 on fandom subreddits;
0.950 vs 0.768 on news/politics, same parameters).

**Honest limits** (keep these in view when presenting):

* Most of the ranking quality comes from *who is active*, not from content:
  an activity-only ranking reaches AUC 0.955. Content adds a small but
  statistically significant gain (AP +0.0044, recall@100 +0.014).
* A learned logistic regression on the same inputs ranks slightly better than
  the simulator. In the feed-only regime the ranking is provably a log-linear
  score, so the epidemic dynamics do not add ranking power (Prop. S6).
* A constant ("median size") beats the simulator on size error (MAE).
* Calibration switched the network channel, degree-based influence and content
  aging off on Reddit. The midterm's bottleneck and opinion theorems are about
  the network channel and are **untested** on data.
* The seven states do not change who joins (state ablation). Only reply-timing
  data could test them; that experiment was not run.

**Where we stopped.** Theory supplement is submission-ready (10 pages), the
29-slide deck is final, and the experiments are done. Left: bring `main.tex` in
line with the supplement and the replications (section 11), decide the
seven-state question, optionally rerun BuzzFeed.

---

## 2. Repository map and how to run things

```
README.md                  short overview and quick start
HANDOVER.md                this file
requirements.txt
core/                      the model
  simulate_semantic_epidemic_v3.py   current simulator (7 states, feed channel, ODE + fast Monte Carlo)
  simulate_semantic_epidemic_v2.py   midterm simulator (kept for reference)
  feed_theory.py                     closed-form feed-only results (size law, thresholds)
pipeline/                  data: Reddit extraction, reply network, persona embeddings
benchmarks/                every benchmark and the calibration code
  calibrate_snem.py                  THE calibrated cascade benchmark (post-midterm protocol)
  run_robustness_suite.py            ablation, learned baselines, repeated calibration, full set
  run_fair_structure_tasks.py        link prediction / communities / churn, like-for-like
  run_follower_benchmark.py          same protocol on Twitter follower graphs (FakeNewsNet)
  check_r0_final_size.py, feed_theory_checks.py    numerical checks of the theory
  benchmark_*.py, run_*_benchmarks.py, comprehensive_evaluation.py   midterm suites (superseded)
  *_report*.md                       midterm result reports (superseded, see section 3)
simulations/               exploratory sociophysics simulations (echo chambers, bots, etc.)
movies_analysis/           early side experiment: plot text vs. audience reception
tests/                     test_snem_v3_core.py (13 tests), test_feed_theory.py (5 tests)
kaggle/                    kernel builders and logs for the heavy runs (Kaggle account `arth99`)
results/                   all result files (flat, scripts rely on the names); index in results/README.md
paper/                     main.tex (+PDF), midterm/, supplement/ (theory), convergence_studies/
presentations/             post_midterm_progress.tex/.pdf (final deck, 29 slides), archive/
docs/                      design notes, WORKLOG.md, THEORY_INDEX.md, exploratory seven-state notes
datasets/                  empty; README says how to obtain the data
```

### Quick start

```bash
pip install -r requirements.txt
python tests/test_snem_v3_core.py     # 13 tests, a few minutes, no data needed
python tests/test_feed_theory.py      # 5 tests
```

Get the data (see `datasets/README.md`), then from the repository root:

```bash
# WARNING: the default --output is results/calibrated_cascade_results.json and would
# overwrite the committed final results. Always pass --output for a new run.
python benchmarks/calibrate_snem.py --output /tmp/my_run.json                 # calibrate + evaluate (~20 min CPU)
python benchmarks/calibrate_snem.py --params results/calibrated_cascade_results.json --output /tmp/eval_only.json   # evaluate only
python benchmarks/run_robustness_suite.py                # robustness suite
python benchmarks/run_fair_structure_tasks.py --output /tmp/structure.json   # structure tasks (needs the fandom CSVs/networks in datasets/, not only the bundle)
python benchmarks/check_r0_final_size.py                 # R0 / final-size check
python benchmarks/feed_theory_checks.py                  # supplement numerics
```

`tests/test_snem_7state.py` is a midterm-era test that needs
`sentence-transformers` and a model download; it is not part of the core suite.

### Kaggle (where the heavy work runs)

* Use the Kaggle CLI **as `python -m kaggle`** (the `kaggle` executable did not
  work on the project machine).
* Credentials: set `KAGGLE_API_TOKEN` in the environment. **Never commit
  `kaggle.json` or any key.** A key was shared in chat during the project and
  should be rotated.
* `kaggle/build_*_kernel.py` generate the kernel scripts (they embed the repo
  files as base64 so a kernel is one file). They assume Kaggle paths
  (`/kaggle/input`, `/kaggle/working`) and are not meant to run locally.
* Kernels (all private, account `arth99`): `snem-pipeline` (extraction, ~8 h, do
  not rerun), `snem-personas`, `snem-bundle`, `snem-calibrate`, `snem-structure`,
  `snem-robustness`, `snem-news`, `snem-news-eval`, `snem-fakenews`. Ask for access
  or re-create them with the builders.

---

## 3. History: how we got here

### Phase 1: idea and literature (pre-midsem)

* Motivation: classical diffusion models (IC, LT, SIR) treat all users and posts
  alike and ignore content. We wanted a model where meaning drives spread.
* Mid-sem slides: `presentations/archive/midsem_term_project_slides.pdf`.

### Phase 2: model and personas (v2), then midterm benchmarks

* **Persona v2** (`docs/persona_v2_design.md`): instead of a plain mean of
  comment embeddings, a weighted mean with weights consistency (cosine to the
  user's own centroid, down-weights off-topic comments), emotion
  (`1 + beta*|VADER polarity|`), recency and score (`1 + log score`).
  `docs/embedding_comparison.md` compares this with attention-based and
  graph-aware user embeddings from the literature (ours is a strong, simple
  "SBERT-average" baseline: static, no graph awareness).
* **Seven-state model** and formal analysis (R0 via next-generation matrix,
  threshold, herd immunity, complex contagion, echo chambers, submodularity,
  bottleneck, opinion dynamics). Midterm paper: `paper/midterm/Midterm_BTP.tex`;
  midterm deck: `presentations/archive/midterm_presentation.*`.
* **v3 simulator** (`core/simulate_semantic_epidemic_v3.py`): vectorised Monte
  Carlo, meme mutation, controversy-aware homophily, softer receiver resonance,
  topic-aware influence.
* **Midterm benchmarks** (eight tasks, March-April 2026 reports in
  `benchmarks/*report*.md`). Summary of the *midterm* picture (later shown to be
  partly unfair, see Phase 3): persona methods won 3 of 7 tasks, topology 4.
  Link prediction: preferential attachment AUC 0.898 beat persona hybrid 0.742.
  Communities: Louvain/label propagation NMI 0.729 beat K-means on personas
  0.601. Cascade prediction: S-NEM v3 had F1 0.339 and MAE 11 against IC MAE
  44,742. Sentiment spread: F1 0.344 vs. 0.006 for IC. Churn: hybrid 0.609 vs.
  degree 0.608.

### Phase 3: audit (13 Nov 2026), the turning point

Rerunning the benchmarks showed they were not like-for-like:

* S-NEM ran on a sub-network built from the *true participants* of each cascade
  (the answer was partly given to it).
* IC/LT used an untuned edge probability (hence IC MAE 44,742).
* Predicted user counts were compared with comment counts; F1 was scored
  against participants without a persona, whom no model can predict.
  Under those definitions the trivial "seed only" answer gets F1 0.354 vs.
  0.339 for midterm S-NEM v3.
* Structure tasks compared graph methods on ~137k users with persona methods on
  20k, and link-prediction negatives were mostly inactive users (which favours
  preferential attachment).

**Consequence:** a new protocol (section 5), calibrated baselines, and
bootstrap intervals. The midterm numbers should be treated as superseded.

### Phase 4: feed channel, calibration, benchmark (13-15 Nov)

* Data finding: network-only models cannot reach most participants. Added the
  feed channel (section 4). Calibrated on a time split. Result: AUC 0.959.

### Phase 5: robustness, structure tasks, theory (15-16 Nov)

* Robustness suite, repeated calibration, state ablation, learned baselines.
* Fair structure tasks: link prediction flipped in favour of personas; community
  detection and churn did not.
* Theory: exact R0 with feed, final-size bound, submodularity with feed,
  threshold representation, size law, ranking proposition, corrections to the
  midterm's threshold and herd-immunity statements.

### Phase 6: replication (16-26 Nov)

* News and politics (50 subreddits): parameters transfer.
* Twitter follower graphs (FakeNewsNet): feed still wins on PolitiFact; a small
  network term improves log-loss; data too weak to show a network effect.

### Phase 7: write-up and presentation (17-26 Nov)

* 53-slide internal deck, trimmed to a 25-slide deck; final supplement
  (references checked against publisher records); a Twitter/FakeNewsNet slide was
  added (26), the old Summary and Open Challenges slides were replaced by four
  conclusion slides (28), and a closing image slide was added: **29 slides**.

Full dated log with numbers: `docs/WORKLOG.md`.

---

## 4. The model, as it is now

Notation: user `i`, `j`; persona `u_i`; content vector `m`; `cos` = cosine.

**Resonance.** `psi_i = sigmoid(alpha * (cos(u_i, m) - theta))`. With `alpha = 0`
every user has `psi = 0.5`: "resonance off" (the ablation used throughout).

**Content vector.** The root comment's embedding blended with the subreddit
centroid, weight `c_w` on the centroid.

**Network channel** (midterm): exposure of `i` from `j` at rate
`beta_ij = beta_0 * l_j * psi_j * psi_i * phi_ij * w_ij`, where `l_j` is
influence (`(degree/max)^influence_power`; degree = number of users `j` can
expose), `phi_ij` is homophily, `w_ij` an edge weight. Exposure
`sum_j A_ij beta_ij (I_j + eta_B B_j)`.

**Feed channel** (new): exposure `beta_f * pi_i * sum_j (I_j + eta_B B_j)` with
feed share `pi_i = a_i psi_i / sum_k a_k psi_k` and audience weight
`a_i = (n_{i,s} + 0.05)^{p_a}` (`n_{i,s}` = user's activity in the thread's
subreddit). `beta_f = 0` recovers the midterm model. Per-community rate:
`beta_f * kappa_s^q` with `kappa_s = (1 - 1/m_s)/(1 - 1/m_all)` from the mean
thread size of subreddit `s` (shrinkage 20; mean size = 1/(1-R0)).

**Funnel.** S to E (exposure), E to V (view) or P (engage) or B (boost), V/P to
I (share), I to B, then to R. Rates depend on resonance. Optional content aging
`exp(-lambda_t t)` and complex contagion.

**Calibrated Reddit parameters (final, fandom):**
`beta_f 0.04, p_a 1, q 1, c_w 0.3, alpha 5, theta 0.4`; `beta_0` grid value 0
(described as "near 0" in the deck), influence power 0, `lambda_t` 0.
All cascades sub-critical (R0 0.45-0.70). On news: `beta_f 0.06, theta 0.5,
q 0`. Twitter PolitiFact: `beta_f 0.08, beta_0 0.01, alpha 10, theta 0.7`.

Code: `core/simulate_semantic_epidemic_v3.py` (`run_monte_carlo_fast` for large runs;
it raises `RuntimeError` when the spread is too large for its active-set
implementation, see section 12).

---

## 5. Data and evaluation protocol

**Reddit data.** Public Kaggle dump of all Reddit comments, May 2015. Fandom
subreddits only (62 primary subreddits for the persona users). News and politics:
50 subreddits, 3.2M comments, 77,905 active users.

**Split (strictly by time, no lookahead).**

| Period | Use |
|---|---|
| 1-24 May | training: reply network, personas, subreddit activity |
| 25-27 May | calibration cascades (400 sampled from ~9,200) |
| 28-31 May | evaluation (9,340 threads; the main table uses a random 2,000) |

**Graph.** 19,996 persona users (the 20,000 most active), 430,460 reply edges,
18,546 usable test threads (>= 5 comments). News graph: 19,992 users, 421,126
edges, 13,520 usable cascades.

**Task.** Given only the root author, root comment and subreddit, every model
gives every user a probability of joining the thread. One graph for all models.

**Metrics.** AUC, average precision (AP), recall@100, mean absolute error of
cascade size (MAE), per-user log-loss; F1 (all models fail to beat "seed only").
Bootstrap 95% intervals, **paired over cascades**. Repeated calibration with seeds
1, 2, 3 (fresh calibration and evaluation samples).

**Baselines.** Seed only; constant size (calibration median); calibrated IC
(best of 13 edge probabilities); original S-NEM settings; network-only calibrated
S-NEM; content-only ranking; activity-only ranking; logistic regression on the
simulator's inputs.

**Calibration.** Coordinate descent on a grid, two passes, objective = mean
per-user log-loss on 400 calibration cascades, 30 Monte Carlo runs per cascade in
the search and 60 in the final evaluation, reject settings whose predicted mean
size exceeds 150. Grid: `beta_0 {0, 3e-4, 1e-3, 3e-3, 0.01, 0.03}`,
`beta_f {0.02..0.2}`, `alpha {2,5,10,20,40}`, `theta {0.1..0.7}`, `c_w {0,0.3,0.6,1}`,
`p_a {0,0.5,1,1.25,1.5}`, influence power `{0,0.5,1}`, `q {0,0.5,1}`,
sub-personas `{off,on}`, `lambda_t {0,0.02,0.05,0.1,0.2}`.

---

## 6. Experiments and results

All numbers below are from the files in `results/` (see `results/README.md`).

### 6.1 Calibration runs (fandom)

| Run | Steps | Added to the search | beta_f | alpha / theta | MAE | AUC / AP |
|---|---|---|---|---|---|---|
| 1 | 30 | beta_0, beta_f, alpha, theta, c_w, p_a | 0.10 | 10 / 0.5 | 2.21 | 0.960 / 0.0445 |
| 2 | 30 | influence power | 0.08 | 5 / 0.5 | 2.30 | 0.959 / 0.0434 |
| 3 | 30 | per-community rate q, sub-personas | 0.08 | 5 / 0.4 | 2.27 | 0.959 / 0.0425 |
| 4 (final) | 150 | content aging lambda_t | 0.04 | 5 / 0.4 | 2.15 | 0.959 / 0.0425 |

* **Fix:** runs 1-3 cut every simulation at 30 steps. With 150 steps the mean
  predicted size at identical settings rose from 3.6 to 27.5 and `beta_f` moved
  from 0.08 to 0.04. At the final settings quadrupling the horizon changes
  nothing (2.45 vs. 2.46).
* Sensitivity: `p_a` and `beta_f` matter most (`p_a` 0 gives loss 26.77 vs. 21.00
  at 1); `beta_0 >= 0.003` makes cascades explode; `theta` and `c_w` are nearly
  flat; aging only hurts.
* **Did not work:** network rate, degree-based influence, content aging and
  sub-personas were all switched off by calibration. `c_w` is not identified.

### 6.2 Main benchmark (2,000 evaluation cascades, mean size 3.84)

| Method | MAE | AUC | AP | Recall@100 |
|---|---|---|---|---|
| Seed only | 2.84 | 0.500 | 0.001 | 0.006 |
| Constant (calibration median) | 2.10 | - | - | - |
| IC, calibrated | 3.43 | 0.747 | 0.025 | 0.192 |
| S-NEM v3, original settings | 2.93 | 0.582 | 0.021 | 0.120 |
| S-NEM v3, calibrated, network only | 2.80 | 0.717 | 0.026 | 0.197 |
| **S-NEM + feed, calibrated** | 2.15 | **0.959** | **0.043** | **0.321** |
| Same, alpha = 0 (resonance off) | 2.13 | 0.955 | 0.038 | 0.307 |
| Content similarity only | - | 0.904 | 0.026 | 0.202 |
| Subreddit activity only | - | 0.955 | 0.038 | 0.305 |

* **Worked:** feed beats calibrated IC by AUC +0.212 [0.201, 0.221]; resonance
  adds AP +0.0044 [0.0031, 0.0059]; simulated mean size matches the analytic value
  `1 + beta_f y_seed/(1-R0)` within 2%.
* **Did not work:** activity alone gets AUC 0.955; no model beats seed-only on F1;
  a constant beats every simulator on MAE; mean size under-predicted (2.4 vs.
  3.84); which cascades grow large is not predicted (Spearman 0.16).

### 6.3 Robustness suite

* **Full evaluation set (9,340):** confirms the sample (vs. IC AUC +0.208,
  MAE -1.25; content gain AP +0.0035 [0.0029, 0.0041]).
* **Learned baseline (did not work for us):** logistic regression on the
  simulator's inputs (log subreddit activity, log total activity, log community
  rate, cosine to root, cosine to subreddit centroid, log prior replies to the
  root author; weighted ridge, Newton's method, all participants plus sampled
  non-participants weighted back) ranks slightly better: AP +0.0053
  [0.0036, 0.0069], recall@100 +0.012, log-loss -0.35. Its MAE is worse only because
  S-NEM under-predicts the mean. A *learned resonance* (384 weights, 4,000
  training cascades) captures about 3x the content signal of the fixed cosine.
* **Repeated calibration (3 seeds):** `beta_0 = 0`, `lambda_t = 0`, no influence,
  `p_a = q = 1` every time; `beta_f in {0.04, 0.06}`, `alpha in {5, 10}`,
  `theta in {0.4, 0.5, 0.6}`; gain over IC AUC +0.186 to +0.204; content gain AP
  +0.0072 / +0.0093 / +0.0019. **Did not work:** `c_w` = 0, 0, 1 (not identified);
  the constant beats the model on MAE in every seed; in one seed the content gain in
  recall@100 is not significant.
* **State ablation** (exploratory, section 6.8).

### 6.4 Like-for-like structure tasks (20,000 persona users)

Features from 1-24 May, labels from 25-31 May.

| Link prediction, AUC | uniform neg. | degree neg. | community neg. |
|---|---|---|---|
| Common neighbours | 0.786 | 0.756 | 0.606 |
| Adamic-Adar | 0.787 | 0.758 | 0.606 |
| Preferential attachment | 0.631 | 0.482 | 0.614 |
| Persona cosine | **0.859** | **0.838** | 0.594 |
| Learned: topology | 0.779 | 0.815 | 0.625 |
| Learned: topology + persona | **0.887** | **0.875** | 0.632 |
| Gain from adding persona | +0.107 | +0.061 | +0.008 |

* **Worked (reverses the midterm):** persona cosine beats every topology feature;
  the midterm's preferential-attachment win came from inactive negatives. With
  same-community negatives (hardest) all methods fall to 0.59-0.63 and the persona
  gain is only +0.008.
* **Did not work, communities:** label propagation (adjusted MI 0.803) and
  Louvain (0.758) beat K-means on personas (0.59-0.61). Personas without any graph
  still recover subreddits well above chance.
* **Did not work, churn (6.6% churn rate):** recency alone AUC 0.823; semantic
  drift adds only +0.0014 [-0.0007, +0.0039] to activity + recency + degree (not
  significant). The +0.014 figure is the gain over *degree alone* (see section 10).

### 6.5 Replication on news and politics

| | Fandom | News, frozen params | News, recalibrated |
|---|---|---|---|
| S-NEM + feed AUC | 0.959 | 0.950 | 0.950 |
| IC AUC | 0.747 | 0.768 | 0.768 |
| S-NEM + feed AP | 0.043 | 0.054 | 0.056 |
| S-NEM + feed recall@100 | 0.321 | 0.371 | 0.375 |
| S-NEM + feed MAE | 2.15 | 2.92 | 3.34 |
| Constant median MAE | 2.10 | 2.68 | 2.68 |

* **Worked:** feed beats IC (AUC +0.182); frozen parameters equal recalibrated
  ones on ranking; content gain small but real (AP +0.0025 [0.0016, 0.0035] on
  all 6,802 evaluation cascades; resonance on vs. off AUC 0.951 vs. 0.942).
* **Did not work:** logistic regression edges S-NEM on AP (+0.0036); the constant
  wins on MAE; size bias flips with the coarse `beta_f` grid (5.3 vs. 4.8
  recalibrated, 2.3 frozen); `q` changed 1 to 0.

### 6.6 Twitter follower graphs (FakeNewsNet)

Data: Kaggle `mdepak/fakenewsnet`. PolitiFact (3,428 users, 18,002 edges, 77
evaluation cascades, mean size 32) and BuzzFeed (7,290 users, 211,348 edges).
Cascade = (article, seed sharer), **no timestamps, so the seed is a random sharer**;
"shares" are link tweets, not retweets. Same code, grids widened for larger cascades.

PolitiFact (full table in `results/replication_follower/follower_PolitiFact.md`):

| Method | MAE | AUC | AP | Recall@100 |
|---|---|---|---|---|
| Seed only | 31.04 | 0.500 | 0.013 | 0.045 |
| IC (p = 0.05, calibrated) | 28.73 | 0.492 | 0.010 | 0.023 |
| S-NEM, network only | 49.06 | 0.513 | 0.012 | 0.030 |
| **S-NEM + feed** | 21.75 | **0.701** | **0.169** | **0.290** |
| S-NEM + feed, resonance off | 93.79 | 0.703 | 0.136 | 0.258 |
| S-NEM + feed, network off | 21.92 | 0.706 | 0.175 | 0.289 |
| Constant (calibration median) | 21.68 | - | - | - |
| Activity only (ranking) | - | 0.725 | 0.173 | 0.292 |

* **Worked:** feed beats IC (AUC +0.209 [0.164, 0.252]); resonance matters for
  size (size error 21.75 vs. 93.79 with resonance off).
* **Network term:** log-loss profile over `beta_0` (other settings fixed). A small
  non-zero term improves calibration log-loss (PolitiFact 144.9 to 134.8, -7%;
  BuzzFeed 260.9 to 253.8, -3%), larger values make predicted cascades explode
  (PolitiFact 208.8 at 0.03, 1,906 at 0.1; BuzzFeed 7,804 at 0.01).
  **But AUC does not improve with `beta_0 > 0`** (0.746 to 0.741), and the model with
  the network off has AUC 0.706 vs. 0.701 with it. Present it as "improves the fit",
  not "improves ranking".
* **Tie diagnostic:** sharers of an article are *not* better connected to each
  other than random users are (PolitiFact 2.2% vs. 2.7%; BuzzFeed 9.5% vs. 11.0%).
  So this data cannot show content moving along follow ties.
* **Caveats (say them when presenting):** only 77 evaluation cascades; no
  timestamps; shares are not retweets; follow-link direction undocumented (graph
  used undirected, 55-58% of links reciprocal).
* **BuzzFeed has no full evaluation table.** The kernel crashed in the `beta_0`
  profile at `beta_0 = 0.03` (`RuntimeError` from `run_monte_carlo_fast`). The
  calibration and profile are saved. The BuzzFeed AUC on slide 18 (0.82) is the
  *calibration* AUC from the profile, not an evaluation. Fix: catch the error in
  `beta0_profile` (`benchmarks/run_follower_benchmark.py`) and rerun (~1 h on Kaggle).

### 6.7 Theory checks

| Check | Result |
|---|---|
| Final-size bound, 200 real cascades x 400 runs | simulated 2.45 / 2.46 (150 / 600 steps) vs. bound 2.51 |
| Exact R0 vs. full 5N x 5N next-generation matrix | agrees (unit tests) |
| Threshold construction vs. simulator (400 users) | agrees |
| Size law, synthetic | mean 2.02 vs. law 2.04 |
| Size law, Reddit tail | within ~1.5x over a 60-fold range of n, *not fitted to sizes*; Borel at the same R0 is 40x too light at n = 50 |
| Take-off probability above threshold, R0 = 1.5 / 2.5 | predicted 0.25 / 0.49 vs. simulated 0.26 / 0.47 |
| Ranking proposition | Spearman 1 on 20 real cascades |
| ODE vs. Monte Carlo | agrees away from threshold; at R0 = 0.9: 6.54 vs. 4.26; above threshold the ODE describes only cascades that take off |

Caveat on the tail check: data keep threads with >= 5 comments, while the model
puts 64% of its mass on size 1.

### 6.8 Exploratory: are the seven states needed?

Full notes in `docs/EXPLORATORY_seven_states.md`. Each variant fully
re-calibrated on the same 400 cascades:

| Variant | R0 | MAE | Log-loss | AUC | AP |
|---|---|---|---|---|---|
| Seven states (paper) | 0.566 | 2.14 | 21.68 | 0.959 | 0.0425 |
| Five states S-E-V-I-R | 0.745 | 2.43 | 21.12 | 0.959 | 0.0412 |
| Three states S-I-R | 0.748 | 2.47 | 21.06 | 0.959 | 0.0423 |
| S-I-R, one recovery rate | 0.782 | 2.72 | 21.18 | 0.960 | 0.0445 |

Ranking is identical across variants; differences in MAE and log-loss come only
from the predicted mean size (`1/(1-R0)`) and the coarse `beta_f` grid. The final
set depends on parameters only through the exposure matrix and the infectious-time
laws, so time spent in E, V and P never enters (Prop. S7, removed from the final
supplement, present in the draft). **The fair test is on reply timing, not on who
joins; it was not run.** Decision pending (section 11).

### 6.9 Midterm-era side experiments (not part of the current story)

`simulations/` (echo chambers, bot detection, recommendation, misinformation
defense, temporal persona drift, etc.) and `movies_analysis/` (plot text vs.
audience reception) were exploratory and are not used in the paper or deck.

---

## 7. What worked and what did not (summary)

| Worked | Did not work |
|---|---|
| Feed exposure channel (AUC 0.75 to 0.96; replicated on news, and on Twitter PolitiFact AUC 0.70 vs. 0.49) | Network channel on Reddit: calibration switches it off |
| Time-split protocol with calibrated baselines and paired bootstrap intervals | Midterm benchmark design (not like-for-like, see section 3) |
| Resonance adds a small significant ranking gain; learned resonance triples it | Resonance is a minor part of ranking: activity alone reaches 0.955 |
| Parameters transfer fandom to news (frozen = recalibrated on ranking) | A learned logistic baseline edges the simulator on AP; constant beats it on MAE |
| Persona cosine for link prediction (+0.107 AUC over topology alone) | Persona K-means for communities; semantic drift for churn (not significant once activity and recency are in) |
| Exact R0, final-size bound, submodular seeding, size law (tail matches Reddit unfitted) | Predicting which cascades grow large (Spearman 0.16) |
| Persona v2 weighted embeddings (used throughout; no ablation against the plain mean is recorded in this repo) | Degree-based influence, content aging, sub-personas, `c_w` (not identified) |
| Small network term improves log-loss on follower graphs | Network term on Twitter does not improve AUC; data cannot show a network effect |
| | Seven states: no support from final-outcome data |

---

## 8. Theory

Full list with proofs location, numerical check and status: `docs/THEORY_INDEX.md`.
Compiled sources: `paper/main.tex` (paper) and `paper/supplement/feed_theory_final.pdf`
(10 pages, submission version; `feed_theory.pdf` is the draft with notes and the
identifiability section).

**In the paper (`main.tex`):** exact `R0 = rho(K)`, `K = (B~ + beta_f pi 1^T) Y`
(feed is a rank-one update; `K_ij` = expected number of exposures of `i` caused by
`j`); termination with `t* = ln R0 / lambda_t`; final size
`E[size] <= 1^T (I-K)^{-1} 1_Q` (feed only, one seed: `1 + beta_f y_s/(1-R0)`);
live-edge representation and **submodularity** (greedy gets at least `1-1/e`),
with the **corollary** that in the feed-only fitted model the best seeds are those
with the largest `y_j`, i.e. network position is irrelevant.
Compared with the midterm's Theorem 3 (network only, share-relative aging, Poisson
exposures) the new version adds the feed term and assumptions E1-E3 (no global
aging, simple contagion, same content and community for all seeds).

**In the supplement:** S1 threshold representation (each user gets an Exp(1)
threshold; they join when accumulated pressure reaches it; feed-only: users join
in order of `Q_i / pi_i`), S2 exposure bounds for every R0, **S3 cascade-size
law** (feed only; branching-process coupling `N <= N_tree`; reduces to the Borel
law for equal infectious times; heavier tail otherwise), S5 take-off probability
above threshold, S6 ranking proposition (ranking is `p_a log(activity) + log psi`),
S7 what the ODE computes, S8 threshold comparison, S9 herd immunity.

**Corrections to the midterm paper (stated in the supplement, still to be put in
`main.tex`):**
* Threshold: `beta_c = beta_c^classical / E[psi]` is wrong for the paper's own
  rate; the factor is `E[psi^2]`, and the provable result is the sandwich
  `beta_c^0/psi_max^2 <= beta_c <= beta_c^0/psi_min^2` (S8).
* Herd immunity in the feed-only model: removed users must carry a share
  `1 - 1/R0` of the feed mass (S9).
* The ODE agrees with Monte Carlo only away from the threshold.
* Complex contagion and echo chambers should be reworded as "not evaluated".

**Untested (network channel only):** semantic bottleneck, consensus and slow
mixing, hard-gate limit. They are valid statements but calibration switched the
network channel off on Reddit and there is no opinion ground truth in the data.

---

## 9. Paper, supplement and presentation: current state

| Item | File | State |
|---|---|---|
| Paper | `paper/main.tex`, `main.pdf` (33 pages) | Includes feed, exact R0, submodularity, calibrated benchmark, robustness, structure tasks. Still has old threshold/herd-immunity statements and no news/Twitter replication (section 11) |
| Supplement | `paper/supplement/feed_theory_final.{tex,pdf}` | Submission-ready, 10 pages, 15 references verified |
| Final deck | `presentations/post_midterm_progress.{tex,pdf}` | 29 slides, compiles |
| Midterm | `paper/midterm/Midterm_BTP.tex`, `presentations/archive/` | Frozen |

**Deck outline (29 slides):** 1 title; 2 roadmap; 3-4 recap; 5 data pipeline; 6
evaluation protocol; 7-8 feed exposure; 9-11 calibration; 12-13 cascade benchmark;
14 robustness; 15 learned baseline; 16 structure tasks; 17 news replication; 18
Twitter (FakeNewsNet); 19 exact R0 with feed; 20 termination and final size; 21
seeding; 22 threshold representation and size law; 23 predicted size distribution
matches Reddit; 24 refinements of the midterm theory; 25-28 conclusions (model
diagram, "semantics at work", "what the model gives us", outlook); 29 closing image.
`presentations/archive/post_midterm_progress_full_53slides.*` is the long internal
version with red title bars on findings that go against the core idea; kept for
review only. The deck wording on Reddit is "network rate near 0"; on follower graphs
"a small network term improves the fit" (log-loss; the deck's caveat says not AUC).

Compile: `cd presentations && pdflatex post_midterm_progress.tex` (twice). Theory:
`cd paper/supplement && pdflatex feed_theory_final.tex` (twice).

---

## 10. Corrections and things to be careful about

1. **Twitter tie diagnostic.** Correct values are PolitiFact 2.2% (sharers with a
   tie to another sharer) vs. 2.7% (random users); BuzzFeed 9.5% vs. 11.0%
   (`bundle_meta.json`, kernel log). Earlier chat figures for PolitiFact
   (8.8% vs. 9.3%) were wrong. The conclusion is unchanged: no excess of ties among
   sharers.
2. **Churn gain from semantic drift.** Slide 16 and the midterm quote +0.014. That is
   the gain over *degree alone*. Added to activity + recency + degree it is
   +0.0014 [-0.0007, +0.0039], not significant. Say so if asked.
3. **BuzzFeed AUC 0.82 on slide 18** is a calibration AUC from the `beta_0`
   profile, not an evaluation (section 6.6).
4. **`beta_0` wording.** Reddit: grid value 0, described as "near 0" in the deck;
   the supplement and `main.tex` still say `beta_0 = 0`. Twitter: calibrated
   `beta_0` is small and non-zero (PolitiFact 0.01, BuzzFeed 0.001); the deck shows only
   the scores, not these values.
5. **Midterm numbers** (eight-task suite, "refined v3" section, midterm slides) use the
   unfair setup of section 3 and are superseded by sections 6.2-6.5. Two result
   files cited in the midterm paper (`benchmark_results_all_2026-04-05.json`,
   `benchmark_results_v3.json`) are not in the repo; find them or drop the citations.
6. **"Resonance adds signal"** is a small effect on Reddit (AP +0.004, AUC +0.004 to
   +0.009). It is larger on Twitter for *size* (error x4 without it) and when
   learned (x3). Do not overstate it.
7. **Size law caveat:** data keep threads with >= 5 comments; compare conditional
   tails (`P(N >= n | N >= 5)`), as the supplement does.

8. **Semester-2 update (branch `new-work`).** Several numbers above were superseded: PolitiFact feed AUC is 0.762-0.765 in four of five calibrations (0.701 was the seed-42 local optimum);
   S-NEM ties (not trails) the best logistic baseline on Reddit and news with the re-tuned model; persona v2 weights give no benefit over a plain mean; the semantic effect holds on Reddit and PolitiFact but not BuzzFeed.
   See `docs/SEMESTER2_SUMMARY.md`, `docs/CLAIM_LEDGER.md` and `docs/RESULTS_LOG_sem2.md`.

---

## 11. Open items and suggested next steps

**Decisions for the team**
1. Seven-state question: (a) drop the claim and present S-I-R plus feed and resonance
   with the states as an extension; (b) keep it and say only timing data can test it;
   (c) appendix as a negative result. Experiment if wanted: fit delay rates of the 7-, 5-,
   3-state models to reply-delay distributions on the calibration cascades and compare
   held-out log-likelihood of arrival times (one CPU kernel run, a few hours; arrival
   times are already in the bundle).
2. Which supplement items (S1-S9) move into `main.tex`.
3. The 15 findings that go against the core idea (red slides in the 53-slide deck):
   include, soften, or appendix.

**Paper work (`paper/main.tex`)**
4. Epidemic Threshold section: replace `beta_c/E[psi]` with the `E[psi^2]` sandwich.
5. Herd immunity, complex contagion, echo chambers: use the supplement wording.
6. Add the news replication and the Twitter follower test.
7. Mark the midterm eight-task suite and "refined v3" as superseded.
8. Numerics section: ODE vs. Monte Carlo caveat near threshold.
9. Move the state ablation out if the seven-state material stays exploratory.
10. Fix or drop the two missing result-file citations.

**Optional experiments**
11. BuzzFeed: make `beta0_profile` catch the `RuntimeError`, rerun for a full
    evaluation table (~1 h Kaggle).
12. Finer grid for `beta_f` between 0.04 and 0.08 (predicted mean size jumps between
    neighbouring values).
13. Network channel on retweet cascades **with timestamps** (the only way to test the
    bottleneck and opinion theorems).
14. Learned persona / learned resonance as a first-class model component.
15. Open weaknesses: constant beats the simulator on size MAE; nobody beats seed-only on
    F1; large cascades not predicted.

**Housekeeping**
16. Rotate the Kaggle key shared in chat.
17. ~~Duplicate `data_utils.py`~~ done on branch `new-work`: `benchmarks/data_utils.py` is the single copy; `core/`, `pipeline/`, `tests/` copies removed; `simulations/` and `movies_analysis/` keep a 5-line shim.
18. `kaggle/build_*_kernel.py` assume Kaggle paths; make configurable or document.
19. Midterm-era scripts under `benchmarks/` (`benchmark_*.py`, `run_*_benchmarks.py`,
    `run_full_benchmark.py`, `comprehensive_evaluation.py`, `fix_bm6*.py`) are superseded;
    consider moving them to a `legacy/` folder.
20. Add a LICENSE and decide on repository visibility (the repo is public).

---

## 12. Practical gotchas

* **Kaggle CLI:** `python -m kaggle ...`. Pass the token only through
  `KAGGLE_API_TOKEN`; do not edit `~/.kaggle/kaggle.json`.
* **Never rebuild the SQLite extraction** (8 h); attach kernel `snem-pipeline`.
  The news extraction took only 15 minutes.
* **Horizon matters:** simulate at least 150 steps (30 steps changed `beta_f` by 2x).
* **`run_monte_carlo_fast`** raises `RuntimeError` when the spread is too large for the
  active-set simulator. Calibration handles it by rejecting such settings
  (`abort_size`); loops that call it directly (`beta0_profile`) must catch it.
* **Grid sizes for large cascades:** `run_follower_benchmark.py` overrides
  `cs.MAX_MEAN_SIZE`, `cs.IC_STEPS`, `cs.IC_GRID` and the `S-NEM` grid; reuse that
  pattern for any new dataset with larger cascades.
* **Scripts use repo-root-relative paths** (`results/`, `datasets/bundle/`); run them
  from the repository root. Most scripts write into `results/` by default and some (e.g. `calibrate_snem.py`)
  would overwrite the committed final results: always pass `--output`.
* **LaTeX on Windows:** if a PDF fails to write, it is open in a viewer; compile with
  `-jobname=<other name>`. In TikZ, `out` is a reserved key (use a different style name).
* **Windows console:** some logs contain non-ASCII characters; open with UTF-8.
* **Privacy:** the Reddit data are public, but the bundle meta files list user names.
  They are not committed (`datasets/` is ignored).
