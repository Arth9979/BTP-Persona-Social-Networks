# Theory: index of results, proofs and checks

**Submission version:** `../paper/supplement/feed_theory_final.tex` / `.pdf` (10 pages). It drops
the internal notes, the placement table, the code paths and the
identifiability section (now exploratory). The threshold and herd-immunity
corrections are stated as results, and every reference has been checked
against publisher and index records. Because the identifiability proposition
was removed, the later numbers shift:

| Result | Draft (`feed_theory.tex`, tables below) | Final |
|---|---|---|
| Threshold representation, fixed point, size law, remark, above threshold, ranking | S1-S6 | S1-S6 (unchanged) |
| Identifiability | S7 | removed |
| What the ODE computes | S8 | S7 |
| Threshold comparison | S9 | S8 |
| Herd immunity | S10 | S9 |

Two sources:
- **Paper** = `../paper/main.tex`. Results
  are named by their LaTeX title; line numbers are as of 26 Nov.
- **Supplement** = `../paper/supplement/feed_theory.tex` / `feed_theory.pdf`.
  Its theorems, propositions, corollaries and remarks share one counter
  S1, S2, ... (so the remark is S4).

Status: **proved + checked** (proof written and verified numerically),
**proved** (proof only), **correction** (replaces something in the paper),
**untested** (proof holds but the fitted model does not use it).

## In the paper (added or extended after the midterm)

| Result | Where | Proof | Numerical check | Status |
|---|---|---|---|---|
| Feed exposure term and feed share `pi_i` | `main.tex` Sec. "Feed Exposure" (l. 617) | definition | - | in the model |
| Conservation | l. 708 | in paper | - | proved |
| Exact R0 = rho(K), `K = (B~ + beta_f pi 1^T) Y`; feed-only case, lower bound, combined threshold | l. 825 | in paper (rank-one update of the next-generation matrix) | against the full 5N x 5N next-generation matrix; `tests/test_snem_v3_core.py::test_exact_R0_is_the_ode_threshold`, `test_feed_exposure_reaches_non_neighbours_and_raises_R0` | proved + checked |
| Decay, aging and termination | l. 869 | in paper (weighted load) | - | proved |
| Final size of a sub-critical cascade: `E[size] <= 1^T (I-K)^{-1} 1_Q`; feed-only `1 + beta_f y_s / (1-R0)` | l. 916 | in paper | 200 real cascades x 400 runs: 2.45 / 2.46 simulated vs. bound 2.51 (`../results/r0_final_size_check.json`) | proved + checked |
| Live-edge representation (lemma, now with feed arcs) | l. 1107 | in paper | - | proved |
| Submodularity and greedy (1-1/e) guarantee with feed exposure | l. 1116 | in paper | - | proved |
| Corollary: seeding in the feed-only model ignores network position | l. 1133 | in paper | - | proved (goes against the network story; red in the deck) |
| Semantic bottleneck (midterm) | l. 1168 | in paper | - | **untested**: network channel only, `beta_0 = 0` after calibration |
| Consensus and slow mixing; hard-gate limit (midterm opinion dynamics) | l. 1191, 1209 | in paper | - | **untested**: no ground truth in Reddit data |
| Semantic Epidemic Threshold `beta_c / E[psi]` | l. 963 | scaling argument only | - | **needs correction**, see S9 |
| Effective immunity via semantic misalignment | l. 1003 | in paper | - | to be replaced by S10 |

## In the supplement

| No. | Result | Section | Numerical check (`benchmarks/feed_theory_checks.py` -> `../results/feed_theory_checks.json`, tests in `tests/test_feed_theory.py`) | Status |
|---|---|---|---|---|
| S1 | Threshold representation of the final set (both channels; no aging, no R->S) | 2.1 | threshold construction vs. simulator on 400 users | proved + checked |
| S2 | Exposure probabilities bounded by the fixed point `z = 1 - exp(-Kz)` for every R0 | 2.1 | yes | proved + checked |
| S3 | Cascade-size law (feed only), coupling error bound, Borel limit and tail | 2.2 | synthetic: mean 2.02 vs. law 2.04; Reddit tail within ~1.5x over a 60-fold range (Sec. 2.4) | proved + checked |
| S4 | Remark: what the law says | 2.2 | - | remark |
| S5 | Above the threshold: take-off probability, scalar pressure equation | 2.2 | R0 = 1.5 / 2.5: take-off 0.25 / 0.49 predicted vs. 0.26 / 0.47 | proved + checked |
| S6 | Ranking in the feed-only regime = log-linear score `p_a log(activity) + log(psi)` | 3 | Spearman 1 on 20 real cascades | proved + checked (red in the deck) |
| S7 | Identifiability: what final outcomes can and cannot identify | 4 | state ablation, synthetic three-state pairs | **exploratory**, see `EXPLORATORY_seven_states.md` |
| S8 | What the ODE computes (ODE final size <= fixed point) | 5 | ODE vs. Monte Carlo at R0 = 0.6, 0.9, 1.5, 2.5 | proved + checked (red in the deck) |
| S9 | Threshold comparison: `beta_c^0/psi_max^2 <= beta_c <= beta_c^0/psi_min^2`, factor `E[psi^2]` not `E[psi]` | 6.1 | - | **correction** for the paper |
| S10 | Herd immunity in the feed-only model (removed users must carry a share `1 - 1/R0` of the feed mass) | 6.2 | - | **correction** for the paper |
| - | Complex contagion, echo chambers: suggested wording "not evaluated" | 6.3 | - | wording |
| - | Related work (Myers 2012, Barbieri 2012, Crane-Sornette 2008, SEISMIC 2015, SIR-Hawkes 2018, Gomez 2013, Cheng 2014, Martin 2016, Goel 2016) | 7 | - | **references written from memory, verify** |
| - | Where each block would go in the paper | 8 | - | plan |

## Compile

```
cd paper/supplement && pdflatex feed_theory_final.tex && pdflatex feed_theory_final.tex
```
