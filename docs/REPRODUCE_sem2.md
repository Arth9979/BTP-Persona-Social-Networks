# Reproducing the semester-2 results

All heavy runs are Kaggle script jobs built with `kaggle/build_job_kernel.py` (embeds the needed files, attaches a bundle kernel as input;
`--sources`, `--gpu`, `--internet` options; `{BUNDLE}`, `{BUNDLE_<Platform>}`, `{OUT}`, `{REPO}` placeholders; commands separated by ` // ` run in parallel).
Authenticate with your own Kaggle token in the `KAGGLE_API_TOKEN` environment variable (never commit it), then
`python kaggle/build_job_kernel.py NAME "<command>" --embed <files>`, `python -m kaggle kernels push -p kaggle/jobs/NAME`,
`python -m kaggle kernels output <user>/snem-job-NAME -p kaggle/jobs_output/NAME`. Outputs of the runs reported here are already in
`kaggle/jobs_output/` and (compact) in `results/`; a private Kaggle dataset `snem-sem2-results` mirrors `results/`, `docs/`, `paper_assets/`.

Inputs (Kaggle kernels, outputs attached as sources): `snem-pipeline` (datasets), `snem-bundle` (Reddit bundle), `snem-news-eval` (news bundle), `snem-fakenews` (follower bundles).
Local runs need the Reddit bundle at `datasets/bundle/` (see `datasets/README.md`).

| Paper item | Script | Run on | Output |
|---|---|---|---|
| Frozen Reddit/news comparison (3 seeds) | `benchmarks/final_compare.py` | Kaggle jobs `frozenreddit`, `frozennews` | `results/frozen/*.json` |
| Follower graphs (3 seeds, full pipeline) | `benchmarks/run_follower_benchmark.py` | Kaggle job `followfrozen` | `results/frozen/follower_*.json` |
| Ablation, final model | `benchmarks/ablation_v2.py --theta 0.9 --alpha 10 --cw 0.1` | job `robustfinal` | `results/sem2_ablation_final.json` |
| Simulation-setting and funnel robustness | `benchmarks/robustness_final.py` | job `robustfinal` | `results/sem2_robustness_final.json` |
| Allocation tuning | `benchmarks/tune_allocation.py` | jobs `tuneall`, `tuneall2`, `newstune` | `results/sem2_*tune*` |
| Volume recalibration / size distribution | `benchmarks/frailty_study.py`, `size_distribution.py`, `analyze_size_distribution.py` | jobs `volume2` and local | `results/sem2_size_*`, `sem2_volume*` |
| beta_0 on Reddit | `benchmarks/beta0_reddit.py` | job `beta0reddit` | `results/sem2_beta0_reddit.json` |
| Semantics beyond activity | `benchmarks/semantics_beyond_activity.py` | local (all three datasets) | `results/sem2_semantics_beyond_activity*.json` |
| Cascade-size models | `benchmarks/size_models.py` | local | `results/sem2_size_models.json` |
| Seven-state timing (+ bootstrap, + warp) | `benchmarks/timing_states.py [--warp]` | local (about 5 min each) | `results/sem2_timing_*.json` |
| Interventions, displacement check | `benchmarks/interventions.py`, `displacement_check.py` | local (about 3 min each) | `results/sem2_interventions.json`, `sem2_displacement_check.json` |
| Follower seed boost | `benchmarks/follower_boost.py` | local | `results/sem2_follower_boost_*.json` |
| Persona-recipe ablation | `kaggle/persona_ablation.py` | GPU job `personaabl` | `results/persona_ablation/` |
| Tables and figures | `python paper_assets/make_paper_assets.py` | local | `paper_assets/tables/`, `paper_assets/figures/` |

Tests: `python -m pytest -q tests/test_snem_v3_core.py tests/test_feed_theory.py tests/test_sem2_features.py` (23 tests, about 4 min).
`tests/test_snem_7state.py` needs `sentence_transformers` and a model download.

Protocol (all datasets): strict time split (train 1-24 May, calibration 25-27 May, evaluation 28-31 May), paired cascade bootstrap with 2,000 resamples,
sampling seeds 42/43/44 change both the calibration and the evaluation samples. Final Reddit settings: beta_feed 0.2 x 0.04, seed_boost 16, theta 0.9, alpha 10,
community weight 0.1, audience power 1, community-rate power 1, beta_0 = 0. Final news settings: feed scale 0.5, seed_boost 16, theta 0.9, alpha 5, community weight 0.
