# S-NEM: Semantic Network Epidemic Model

B.Tech project by Harsh Modi and Arth. S-NEM models how content spreads on a
social network when transmission depends on **meaning**: each user has a
*persona* vector (weighted MiniLM embedding of their comments), each post a
*content* vector, and their cosine similarity gives a **resonance** score that
drives a seven-state engagement funnel (S, E, V, P, I, B, R) through two
exposure channels: the **network** (contacts pass it on) and the **feed** (the
whole community sees it).

**Start with [`HANDOVER.md`](HANDOVER.md)**: what exists, what was tried, what
worked and what did not, all experiments with numbers, open items.

## Headline results

* On Reddit (May 2015, strict time split) the feed channel plus calibrated
  resonance predicts who joins a thread with AUC **0.959** against **0.747** for a
  calibrated Independent Cascade model; the same parameters give 0.950 vs. 0.768 on
  news and politics subreddits.
* Resonance adds a small, statistically significant ranking gain on top of user
  activity; a learned resonance triples it. Persona closeness is the best single
  link predictor (AUC 0.859) and adds +0.107 AUC to graph features.
* Theory: exact `R0` with feed exposure, a final-size bound (within 2% of
  simulation), submodular seeding with a `1-1/e` guarantee, and a cascade-size
  law whose tail matches Reddit without being fitted to it.
* Limits, stated plainly: most ranking quality comes from user activity, a learned
  logistic baseline ranks slightly better than the simulator, and the network
  channel is switched off by calibration on Reddit. See `HANDOVER.md`, sections 1, 7
  and 10.

## Layout

| Folder | Contents |
|---|---|
| `core/` | The simulator (`simulate_semantic_epidemic_v3.py`) and closed-form feed theory |
| `pipeline/` | Reddit extraction, reply network, persona embeddings |
| `benchmarks/` | Calibration and the benchmark suites (`calibrate_snem.py` is the main one) |
| `tests/` | Unit tests for the simulator and the theory |
| `kaggle/` | Kernel builders and logs for the heavy runs |
| `results/` | All result files, indexed in `results/README.md` |
| `paper/` | `main.tex`, the theory supplement, the midterm paper |
| `presentations/` | The final 29-slide deck and the older decks |
| `docs/` | Design notes, `WORKLOG.md`, `THEORY_INDEX.md`, exploratory notes |
| `simulations/`, `movies_analysis/` | Early exploratory side experiments |
| `datasets/` | Empty; see `datasets/README.md` for how to get the data |

## Quick start

```bash
pip install -r requirements.txt
python tests/test_snem_v3_core.py     # 13 tests, no data needed
python tests/test_feed_theory.py      # 5 tests
```

To run a benchmark, first get the data bundle (`datasets/README.md`), then from
the repository root, for example:

```bash
python benchmarks/calibrate_snem.py --output my_run.json
```

Scripts write into `results/` by default; **pass `--output`** so you do not
overwrite the committed results.

## Documentation index

* [`HANDOVER.md`](HANDOVER.md): full handover
* [`docs/SEMESTER2_SUMMARY.md`](docs/SEMESTER2_SUMMARY.md) and [`docs/RESULTS_LOG_sem2.md`](docs/RESULTS_LOG_sem2.md): semester-2 results (branch `new-work`; they supersede some numbers above)
* [`docs/WORKLOG.md`](docs/WORKLOG.md): dated log of the post-midterm work
* [`docs/THEORY_INDEX.md`](docs/THEORY_INDEX.md): every theoretical result, proof location and check
* [`docs/EXPLORATORY_seven_states.md`](docs/EXPLORATORY_seven_states.md): the open seven-state question
* [`docs/snem_model_summary.md`](docs/snem_model_summary.md): the original model summary (midterm-era)
* [`results/README.md`](results/README.md): which file is which experiment
* [`datasets/README.md`](datasets/README.md): data and Kaggle kernels
