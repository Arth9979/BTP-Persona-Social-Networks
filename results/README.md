# results/

Every result file the project produced. The scripts read and write **this flat
folder** (for example `calibrate_snem.py --params results/calibrated_cascade_results.json`),
so keep the file names. The `.md` file of each run is the human-readable table;
the `.json` holds the same numbers plus settings. `*.params.json` is the
calibrated parameter set (used as a checkpoint and as input by other runs).

| Experiment | Files | Produced by | What it shows |
|---|---|---|---|
| Calibration runs 1-4 (fandom) | `run1_..run4_calibrated_cascade_results.{md,json}`, `run?_calibrate_run.log` | `benchmarks/calibrate_snem.py` | How the calibrated settings and scores changed as parameters were added to the search (steps 30, 30, 30, 150) |
| **Final calibrated benchmark (fandom)** | `calibrated_cascade_results.{md,json}`, `.params.json`, `calibrate_run.log` | same (run 4) | The main results table: S-NEM + feed vs. IC, seed only, constant, content only, activity only; 2,000 evaluation cascades |
| Robustness: all 9,340 evaluation cascades, learned baselines | `robustness_full.{md,json,log}` | `benchmarks/run_robustness_suite.py` (kernel `snem-robustness`) | Confirms the 2,000-cascade sample; logistic-regression baselines; learned resonance |
| Robustness: repeated calibration (3 seeds) | `robustness_seeds.{md,json,log}` | same | Which parameters are stable (feed rate, p_a) and which are not identified (c_w) |
| State ablation (7 / 5 / 3 states) and learned baselines | `robustness_states_learned.{md,json,log}` | same | Exploratory: the extra states do not change who joins (see `docs/EXPLORATORY_seven_states.md`) |
| Like-for-like structure tasks | `fair_structure_tasks.{md,json}` | `benchmarks/run_fair_structure_tasks.py` (kernel `snem-structure`) | Link prediction, community detection, churn with every method on the same 20,000 users |
| News and politics replication | `news_frozen*.{md,json,log}`, `news_recalibrated.*`, `news_full.*`, `news_build_stats.json`, `news_persona_stats.json` | `kaggle/build_news_kernel.py` (kernels `snem-news`, `snem-news-eval`) | Same benchmark on 50 news/politics subreddits; "frozen" = fandom parameters unchanged, "recalibrated" = refitted |
| R0 / final-size check | `r0_final_size_check.json` | `benchmarks/check_r0_final_size.py` | Simulated mean size vs. the analytic bound on 200 real cascades |
| Supplement numerics | `feed_theory_checks.json` | `benchmarks/feed_theory_checks.py` | Threshold representation, size law, take-off probability, ODE vs. Monte Carlo |
| **Twitter follower graphs (FakeNewsNet)** | `replication_follower/follower_PolitiFact.{md,json,log,params.json}`, `follower_BuzzFeed.{log,params.json}` | `benchmarks/run_follower_benchmark.py` (kernel `snem-fakenews`) | PolitiFact: full table. BuzzFeed: calibration and the beta_0 profile only (the run crashed before the evaluation, see HANDOVER.md) |

Raw Kaggle kernel logs and the very first "fair cascade" audit runs are under
`kaggle/*_output/` and `kaggle/output/results/`.
