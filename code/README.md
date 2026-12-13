# code/ — every number in the paper, recomputed from fixed inputs

This directory produces all evidence cited in the paper. Nothing in `run_experiment.py` retrains the
Santander models (the trainers are under `santander_train/` and `instacart_train/`): the Santander parts read fixed prediction arrays and recompute every calibrator,
ladder entry, bootstrap interval and diagnostic from them. The MULAN, leaf and synthetic parts
train small models from public data with fixed seeds.

## Inputs

| Input | File | Content | How it is pinned |
|---|---|---|---|
| Santander test labels, WGBoost scorer, earlier weighted run | `uq_arrays.npz` | `Y_te` (labels), `p_te_wg` (WGBoost, direct probabilities), `p_te_br` (an earlier run of the weighted LightGBM configuration; the second row of the max_delta_step table) | SHA-256 `843c419c…` (full value in `data/PRIMARY_ARRAYS.sha256` and in the `_meta.inputs` of the result files that read them) |
| Santander matched pair | `matched_pair/<config>/predictions.npz` | `p_te`, `p_va`, `Y_te`, `Y_va` for `weighted` (LGBM-w, the paper's weighted model) and `unweighted` (LGBM-0, the same configuration without weights), trained by one script in one session; `weighted_mds0.7`, `weighted_mds2` (`max_delta_step` variants); produced by `santander_train/train_matched_pair.py` | SHA-256 in `data/PRIMARY_ARRAYS.sha256` and the `_meta.inputs` of the result files that read them |
| Santander earlier unweighted scorer | `predictions.npz` | `p_te_lgbm` (LightGBM one-vs-rest, no weights, 100 trees, feature/row subsampling; the robustness column LGBM-0_100) | SHA-256 `bec72a93…` |
| Santander training counts | `data/santander/outputs_matched_pair/<config>/run_meta.json` | `n_train` and per-label `n_pos` of the training period (gives `w_j = n_-/n_+` and the training prevalence) | shipped |
| MULAN benchmarks | fetched at run time from the public MULAN mirror | ARFF/XML for the 11 datasets of the sweep: emotions, scene, flags, yeast, birds, genbase, medical, enron, bibtex, Corel5k, delicious | content SHA-256 recorded under `fetch_provenance` in the result file |

The `.npz` arrays are not in the repository. Put them in `data/` or in any
directory and pass `--arrays-dir` (or set `DRC_ARRAYS_DIR`). See `DATA.md` for how to obtain them.

## Run

The times are the measured wall clock of the run that produced the shipped results (Python 3.12.10,
CPU only, `--n-jobs 8`); `REPRODUCE.md` carries the same table for every part *and* dataset,
including the Instacart and MLP runs, which are 5 to 50 times slower part for part.

```bash
python code/run_experiment.py --part santander    # artifacts/results/canonical/santander_ladder.json   (1,312 s / 22 min, 2.5M rows)
python code/run_experiment.py --part whatif       # artifacts/results/canonical/santander_whatif.json   (7.9 s)
python code/run_experiment.py --part bootstrap    # artifacts/results/canonical/santander_bootstrap.json (98 s, B=2000)
python code/run_experiment.py --part mulan        # artifacts/results/canonical/mulan_dose_response.json (6,840 s / 1 h 54 min, 11 datasets x 5 learners x 4 weights = 55 learner-dataset cells)
python code/run_experiment.py --part mulan_stats  # artifacts/results/canonical/mulan_cal_stats.json    (19 s, no training)
python code/run_experiment.py --part leaf         # artifacts/results/canonical/leaf_check.json         (147 s)
python code/run_experiment.py --part synthetic    # artifacts/results/canonical/synthetic_check.json    (349 s)
python code/run_experiment.py --part deploy       # artifacts/results/canonical/santander_deploy.json   (946 s / 16 min; calibrate on the validation period)
python code/run_experiment.py --part calsize      # artifacts/results/canonical/santander_calsize.json  (465 s / 7.8 min; calibration-split size sweep)
python code/run_experiment.py --part mulan_tau    # artifacts/results/canonical/mulan_tau_select.json   (3,612 s / 1 h; cross-validated tau / shared selection + bootstrap)
python code/run_experiment.py --part dead_freq    # artifacts/results/canonical/dead_label_frequency.json (labels only; the first run also scans all 11 MULAN datasets)
# ECIR revision (new result files only; the files above are unchanged)
python code/run_experiment.py --part metrics      # <dataset>_metrics.json   (Santander 2,083 s; also instacart, santander_mlp, instacart_mlp, santander_xgb)
python code/run_experiment.py --dataset instacart --part ptopfreq --processed-dir <processed>   # instacart_ptopfreq.json (496 s)
python code/run_experiment.py --dataset santander_margin --part margin --arrays-dir <margin-dir> # santander_margin.json (169 s)
python code/run_experiment.py --part mulan_tau_wide   # mulan_tau_select_wide.json (13,751 s / 3 h 49 min)
python code/run_experiment.py --part mulan_metrics    # mulan_metrics.json         (13,246 s / 3 h 41 min)
python code/capsweep_twins.py --dataset instacart --arrays-dir <arrays> --sidecar   # instacart_capsweep_twins.json
python code/twins_bootstrap.py --dataset instacart --arrays-dir <arrays>    # instacart_capsweep_twins_bootstrap.json (paired intervals for the twins; also santander, santander_xgb)
python code/twins_bootstrap_customer.py --dataset santander --arrays-dir <arrays> --customer-ids <npz>  # santander_capsweep_twins_bootstrap_customer.json (also santander_xgb)
python code/ir_normalization.py --dataset santander --arrays-dir <arrays>      # santander_ir_normalization.json (also instacart)
python code/slippage_bootstrap.py --dataset instacart --arrays-dir <arrays>  # instacart_slippage_bootstrap.json (intervals for the capped slippage; also santander, santander_xgb, there with --customer-ids)
python code/mlp_seeds.py --dataset instacart_mlp --seed-dirs 42=<dir> 43=<dir> 44=<dir>   # instacart_mlp_seeds.json (per-seed ladders of both MLP arms; also santander_mlp)
python code/run_experiment.py --part mulan --datasets corel16k --out-dir <tmp>          # Corel16k verification run -> rename to mulan_dose_response_corel16k.json
python code/tuned_curve.py --arrays-dir <arrays> --released-dir <arrays>                # instacart_tuned_curve.json (checkpoint curve of the 600-round pair, T*)
python code/run_experiment.py --dataset instacart_t200 --part ladder --arrays-dir <arrays>   # the pair at T*=200 (also whatif, bootstrap, tie, metrics)
```

Every result file is written atomically. The array-consuming ones carry a `_meta` block with the input hashes, the
calibration-split seed and fraction, the dead-label policies and the MAP definition; `dead_label_frequency.json`
pins no input hash, the MULAN files pin their downloads under `fetch_provenance` (five of them have no `_meta`),
and `leaf_check.json`, `synthetic_check.json` and `mulan_cal_stats.json` record no input hashes.

## What each part computes

- **santander**: the repair ladder for the three scorers. Raw; analytic (Elkan) inversion with the
  known weights; per-label isotonic regression fitted on a 30 % calibration split with three explicit
  policies for labels that have no calibration positives (identity, prior, exclude); per-label
  intercept-only shift, Platt and beta calibration with the prior policy; pooled isotonic; the
  label-free prevalence-matching shift; the popularity baseline; and the in-sample per-label isotonic
  ceiling. Also the exact-value saturation shares and the mean within-label AUC.
- **whatif**: the ideal odds shift `logit(p) + ln w_j` applied to the unweighted model, the top-7 overlap
  statistics, and the share of the weighted model's loss that the shift explains.
- **bootstrap**: per-row bootstrap intervals (B = 2000, seed 42) for the ladder entries and their differences.
- **mulan**: dose-response across 11 datasets, 5 learners and 4 weight magnitudes (55 learner-dataset cells), with the same ladder per cell.
- **mulan_stats**: calibration-split statistics (positives per label) per dataset.
- **leaf**: the leaf-saturation lemma checked exactly on single trees and empirically on LightGBM.
- **synthetic**: the odds shift, its inversion and saturation against known marginals.
- **deploy**: the deployment protocol (calibrators fitted on the validation period, evaluated on all test rows) for every matched-pair config.
- **calsize**: calibration-split fraction {0.3, 0.1, 0.03, 0.01, 0.003} x 5 seeds: per-label (prior) vs shared isotonic, dead labels, positives per label.
- **mulan_tau**: the recipe's selection rule: 5-fold CV inside the calibration split over tau in {0,1,2,5,10} and the shared map, evaluated on the test split, with paired row-bootstrap intervals for the default LightGBM cells.
- **dead_freq**: how often a calibration split of a given size leaves a label without positives (MULAN train files and the Santander test period).
- **metrics**: precision@7, recall@7 and NDCG@7 for every ladder rung on the same rows and tie order as MAP@7 (`topk_metrics.py`), the deployment protocol on the S and N arms, and paired row-bootstrap intervals.
- **ptopfreq** (Instacart): personal-frequency baselines from the processed feature bundle's `prod_cnt` / `prod_since` blocks, beside popularity and the model rungs.
- **margin** (`santander_margin`): the pair retrained with raw margins stored, ranked by the stored float32 probability, the float64 probability and the margin; saturation, resolved ties and the per-label repair on each.
- **mulan_tau_wide** / **mulan_metrics**: the selection rule on tau up to 100, and the four metrics on the MULAN cells (both refit the learners).

Calibration split, reproduced exactly by

```python
rng = np.random.default_rng(42); idx = np.arange(n); rng.shuffle(idx); n_val = int(0.3 * n)
```

MAP@7 follows the Kaggle definition (rows without positives excluded, stable argsort).

## Modules

| File | Role |
|---|---|
| `run_experiment.py` | entry point; Santander parts and the CLI |
| `mulan_dose.py` | MULAN dose-response and calibration statistics |
| `mulan_io.py` | MULAN fetch (hash-pinned) and ARFF parser |
| `leaf_check.py` | leaf-saturation lemma checks |
| `synthetic_check.py` | synthetic study with known marginals |
| `learners.py` | one-vs-rest learners with a per-label positive weight (LightGBM, XGBoost, logistic regression, MLP) |
| `santander_train/train_matched_pair.py` | trains the matched Santander pair from the Kaggle CSV (with `io_data.py`, `train_models.py`); ~30 min on a laptop, ~17 GB RAM; `--features-cache` skips the CSV stage, `--save-margins` also stores the raw margins |
| `santander_train/train_matched_pair_xgb.py` | the same pair in XGBoost (hist, best-first 31 leaves, per-row base margin at the training log-prevalence) from the features cache |
| `topk_metrics.py` | precision, recall and NDCG at K on the rows and tie order of `map_at_k` |
| `capsweep_twins.py` | adds the capped unweighted twins to a cap sweep, in place (Santander) or as a sidecar file (`--sidecar`, Instacart) |
| `twins_bootstrap_customer.py` | the three paired differences of `twins_bootstrap.py` for the capped Santander twins with whole customers resampled (B=2000, seed 42; models and calibrators fixed); reproduces the row-bootstrap point values and refuses an array whose hash differs from the pinned one; descriptive, not registered (deviation C41 (q)) |
| `ir_normalization.py` | the three unsupervised score normalizations of metasearch (standard, sum, zero mean and unit variance) applied per label to the ladder's weighted, twin, capped and dose arms: statistics from the calibration rows' scores, MAP@7 on the evaluation split; reproduces the ladder's raw values and refuses an array whose hash differs from the pinned one; descriptive, not registered (deviation C42 (h)) |
| `slippage_bootstrap.py` | intervals (B=2000, seed 42) for class-weight slippage and the predicted cost in the capped settings with a same-cap twin: evaluation rows resampled by row and, with `--customer-ids`, by customer, both trained models fixed; reproduces the cap sweep's point values and refuses an array whose hash differs from the pinned one; descriptive, not registered (deviation C41 (o)) |
| `capsel_draw_slippage.py` | per-draw promised shift and class-weight slippage at every cap at which both arms of a registered replication draw were trained (W0 at the selected cap), with minimum, median and maximum over the draws per cap; descriptive, not registered; committed before T_a with no draw read, refuses to run before T_a; `--self-test` reproduces the published slippage of a full-data pair | `{setting}_draw_slippage.json` (written on the analysis day) |
| `capsel_secondary_metrics.py` | precision@7, recall@7, NDCG@7 and rare-tercile recall@7 of the registered replication read per draw from the registered result file: twin minus weighted, minimum, median, maximum, draws positive and negative, draws whose sign agrees with MAP@7; descriptive, not registered; the reading was committed before T_a with no draw read, refuses to run before T_a; `--self-test` runs on a synthetic result | `{setting}_draw_secondary_metrics.json` (written on the analysis day) |
| `twins_bootstrap.py` | paired row-bootstrap intervals (B=2000, seed 42) of the capped unweighted twin against the capped weighted arm, raw and after the per-label calibrator; pins every array and checks it against the cap sweep's hash |
| `mlp_seeds.py` | the ladder of both MLP arms per seed (`--seed-dirs <seed>=<dir>`), the spread over seeds, and merges of files computed on another host (`--merge-from`; `--merge-tagged label=file` for the same seed on another machine) |
| `tuned_curve.py` | the checkpoint curve of the tuned Instacart pair (validation and test MAP@7, saturation per checkpoint) and the pre-registered T* rule |
