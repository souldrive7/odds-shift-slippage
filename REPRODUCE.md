# Reproduce

Every result number in the paper is either a macro in `publications/shared/figures/numbers.tex` or a cell in a
generated table body `publications/shared/figures/tab_*.tex`. Those of the earlier stage are written by `publications/shared/make_tables.py` from
`artifacts/results/canonical/*.json`; those of the registered factorial (the verdict table, the per-draw figure, the configuration map and the
factorial, diagnostic, calsel and resplit macros) by `scripts/make_*.py` from `artifacts/results/factorial/` (the factorial rows of the map below).
The exceptions are typed by hand in the `.tex` sources: design constants (split
fractions, hyper-parameters, the CI level), listed under Fixed choices below; and the body rows of
Supplement Table S7, which are literal LaTeX in `supplement.tex` (last row of the map below, and its
count macro is likewise a literal in `make_tables.py`). This file maps each
paper element to the result file behind it, to the command that regenerates that file, to how long
that command actually took, and to where the number surfaces in the paper.

It also replaces the old `REPORT.md`, which described the same mapping in a second place and drifted
away from this one. `REPORT.md` is now a stub pointing here, and `supplement.tex` names this file.
Seven macros are set by `make_tables.py` from code rather than from a result file --- `\nnLabels`,
`\nnSurveyImpl`, `\nshiftSearchBound`, `\nshiftClipLogit`, `\nsatMarginF`, `\nsatMarginD` and `\nMulanSatThresholdPct` (the saturated-share threshold of the public-benchmark split in Supp. S8 and of the open markers of Supp. Fig. S2) ---
and everything else in `figures/numbers.json` comes from `artifacts/results/canonical/`.

## What can and cannot be reproduced from this repository

This decides how far you can get, so it comes first.

- **Reproducible with no data download.** The MULAN dose-response, the MULAN calibration-split
  statistics, the cross-validated selection rule, the leaf-saturation checks and the synthetic
  study. They fetch or generate their own inputs; the MULAN ARFF/XML files are downloaded at run
  time from the public mirror and pinned by content SHA-256 under `fetch_provenance` in the result
  file — except `mulan_cal_stats.json`, which fetches the same files but records no
  `fetch_provenance` (`DATA.md` section 7).
- **Reproducible once you rebuild the prediction arrays.** Everything on Santander and Instacart except the
  three earlier scorers of the last bullet but one.
  The raw Kaggle files are not redistributed and the prediction arrays (`predictions.npz`,
  `p_te_all.npy`) are too large to ship. `code/santander_train/` and `code/instacart_train/`
  regenerate them from the public Kaggle downloads. `data/PRIMARY_ARRAYS.sha256`, and every result
  file's `_meta.inputs`, record the SHA-256 of the arrays we used, so you can tell whether you
  rebuilt the same object. See `DATA.md`. One part straddles the two bullets: `--part dead_freq`
  reads the arrays *and*, only when `dead_label_frequency.json` is absent from `--out-dir`, also
  computes its MULAN block (the 8 pre-extension datasets, computed with no arrays; see `DATA.md`
  section 7). The file is shipped in `artifacts/results/canonical/`, so with the commands below the block is reused and
  nothing is downloaded.
- **Not reproducible from this repository.** Three Santander scorers come from earlier runs whose
  training code is not part of this release: WGBoost (the W column of Supplement Table S1), an
  earlier run of the same weighted configuration (the "no cap, earlier run" row of Table S4) and an
  earlier 100-tree subsampled unweighted LightGBM (Table S2). `run_experiment.py` reads them from
  `uq_arrays.npz` and a second `predictions.npz` and records their hashes. If those files are
  absent, the ladder omits exactly those blocks and every other rung is unaffected — but
  `make_tables.py` then fails: it reads the `W_wgboost` block of `santander_ladder.json` unguarded,
  so the tables, the gate and the PDF build all stop. Keep the shipped `santander_ladder.json` if
  you cannot supply `uq_arrays.npz`.
- **Not shipped, build them yourself.** `main.pdf`, `supplement.pdf` and `main.bbl`.

## Verify the paper's numbers without recomputing (under a minute)

```bash
sha256sum -c SHA256SUMS.txt                             # every shipped file is intact
pip install -r requirements.txt
python publications/shared/verify_numbers.py            # it runs make_tables.py itself
```

Do not run `make_tables.py` yourself first: `verify_numbers.py` reads the shipped
`figures/numbers.tex`, regenerates it and compares, so regenerating it beforehand makes check 1
below vacuous — the shipped file is exactly what that check exists to test.

`verify_numbers.py` performs three checks, and it is worth being precise about them because they are
narrower than "the numbers are right":

1. it re-runs `make_tables.py` and fails if `figures/numbers.tex` was stale (only `numbers.tex` is
   compared; the table bodies are rewritten as a side effect but not diffed);
2. every macro used in `main.tex` and `supplement.tex` is defined (full-line comments are skipped,
   so a commented-out sentence may reserve a macro that does not exist yet);
3. the prose of those two files contains no hand-typed number of the three shapes its regex
   recognises — a decimal with two or more places, a percentage, or an integer written with
   thousands separators — outside an `\input figures/...` line, apart from an explicit allow-list of
   design constants such as 30% and 0.05.

So the gate makes it hard for the manuscript to carry a hand-typed result number *of those three
shapes*. It is not a proof that every number in the paper comes from `artifacts/results/canonical/`: check 3 does not see
plain integers or one-decimal numbers, and a thousands separator written the LaTeX way escapes it as
well — the "10 code bases" of the Table S7 caption is hand-typed and passes today. Nor does the gate check that a result file is correct, that a table body is current, or
that a macro is used in the sentence it was computed for. `git diff figures/` after `make_tables.py`
is what catches a stale table body.

## Where files are written (read this before rerunning anything)

`code/run_experiment.py` and `code/chunked.py` default their output to
`artifacts/results/canonical/`, while `publications/shared/make_tables.py` reads the same canonical directory.
Run them from the repository root and pass `--out-dir artifacts/results/canonical` when overriding
the default. `code/gate_check.py` reads the canonical directory automatically.

The commands below use two shell variables:

```bash
RUN="python code/run_experiment.py --out-dir artifacts/results/canonical"
ARR="--arrays-dir /path/to/arrays"   # Santander / Instacart only; one subdirectory per configuration
```

`--arrays-dir` points at the directory that holds one subdirectory per trained configuration
(`weighted/`, `unweighted/`, `weighted_mds0.3/`, ...), each containing `predictions.npz`. For
Santander the environment variable `DRC_ARRAYS_DIR` points one level higher: it overrides the
Santander *root*, the directory that contains `outputs_matched_pair/`, `outputs_mlp/`,
`outputs_uq_regen/` and `outputs_lgbm_baseline/`, and the code appends the per-configuration
subdirectory itself. Setting it to what `--arrays-dir` wants makes no model available: the run logs
`available models []` and then fails with `FileNotFoundError` on `<dir>/unweighted/predictions.npz`
— the labels are read from the unweighted configuration before any rung is attempted — so nothing is
written and no partial ladder survives. The Instacart parts additionally take
`--labels-bundle` for the sparse label file. `data/santander/` and `data/instacart/` in this
repository hold the `run_meta.json` of each matched-pair and MLP run (70 files; the three legacy
Santander scorers have none — see `DATA.md` section 3), plus `data/instacart/results/eda.json` (cited in
Supp. S8 as the check that both boosters start from the same initial score) and
`data/instacart/SHA256SUMS_raw.txt` — not the arrays.

## The map: paper element to result file to command

Runtimes are wall clock, measured on the machine that produced the shipped results (Python 3.12.10,
Windows, CPU only, default `--n-jobs 8`). They are read from each result file's `_meta.elapsed_sec`,
except the three MULAN parts, whose durations are recorded in the chain log that ran them, the
synthetic study, which stores `elapsed_sec` at the top level of its result file rather than inside
`_meta`, and the leaf and gate checks, noted in their rows. Instacart runs roughly 5 to 50 times
slower than Santander part for part: it has 4,000 labels against 24.

| Paper element | Result file | Command | Measured runtime | Where it appears |
|---|---|---|---|---|
| Main text Section 4: the share of the uncapped Santander scores at exactly 1.0 (`\nSsatOne`) and the share of the loss the inverse returns (`\nelkanShare`), and Section 2's Santander training and test row counts (`\nnTrain`, `\nnTest`); the decomposition figure (ECIR Supp. Fig. S4), Santander bars; Supp. Table S-L columns S / N (the repair ladder, test-split protocol); Supp. Tables S1, S2, S4 | `santander_ladder.json` | `$RUN --dataset santander --part ladder $ARR` | 1,312 s (22 min) | macros `\nS…`, `\nN…`, `\nW…`, `\nNh…`, `\nSorig…`, the `\nSmds…` cap rungs, the loss shares (`\nelkanShare` among them), and the calibration-split statistics `\ncalPosMinAlive`, `\ncalPosMedAlive`; bodies `tab_ladder_v3_body.tex`, `tab_ladder_body.tex`, `tab_ladder_earlier_body.tex`, `tab_mds_body.tex` |
| Main text Section 4: the uncapped Santander loss and its two parts, the cost the promise predicts and the ranking consequence (`\nwhatifN`, `\nwhatifS`, `\nSprom`, `\nSslip`); the decomposition figure, Santander "ideal odds shift" bar; the top-7 overlap (not in the submitted main text) | `santander_whatif.json` | `$RUN --dataset santander --part whatif $ARR` | 7.9 s | `\nwhatif…`, `\noddsShare`, `\noverlapWhatif`, `\nfracRowsChangedWhatif`; `\nSprom` and `\nSslip` (`make_tables.py` splits the loss from this file) |
| The resample count of the main text's Section 2 (`\nbootB`); the bootstrap intervals and evaluation-row denominators (not in the submitted main text). Of the supplement tables only Tables S6, S22 and S24 (ECIR version: the selection rule, the twin intervals, the wide τ grid) carry intervals; the Table S3 caption refers to these ones (test-split protocol), and S8 (ECIR version) quotes the paired intervals of the `*_metrics.json` and `instacart_ptopfreq.json` files | `santander_bootstrap.json` | `$RUN --dataset santander --part bootstrap $ARR` | 98 s | `\nci…`, `\nboot…`, and `\nfracRowsWithPos`, `\nnEvalRows` |
| Table 3 of the main text, Santander columns (`\ndepNraw`, `\ndepSraw`, `\ndepSelkan`, `\ndepSplIsoPrior`, `\ndepNplIsoPrior`; deployment protocol) and Section 2's validation row count (`\nnValRows`); Supp. Table S3, deployment protocol (calibrators fitted on the validation period) | `santander_deploy.json` | `$RUN --dataset santander --part deploy $ARR` | 946 s (16 min) | `\ndep…`, `\nnValRows`; body `tab_deploy_body.tex` |
| Supp. Table S5, calibration-split size sweep | `santander_calsize.json` | `$RUN --dataset santander --part calsize $ARR` | 465 s (7.8 min) | `\ncalsize…`; body `tab_calsize_body.tex` |
| The leaf-step cap sweep on Santander (main text Sections 2 and 4 and Fig. 2; Supp. Table S17; the step budget of Theorem 1), the source of the arXiv Fig. 2 points, its unweighted capped twins (`unweighted_mds{c}`, the control for the capped weighted arm) and the inversion's over-correction | `santander_capsweep.json` | `$RUN --dataset santander --part capsweep $ARR` for a full recompute; `python code/capsweep_twins.py --dataset santander --arrays-dir <arrays>` adds only the `unweighted_twin` blocks and the `retrain_check` to an existing file (this is how the shipped file was produced on 2026-09-12: the twins were trained on a second machine, where the canonical `unweighted`, `weighted`, `weighted_mds0.7` and `weighted_mds2` arrays were not present; LightGBM did not reproduce those four bit for bit when retrained there, so the canonical entries were kept and only the twins were added. The canonical arrays themselves were trained on the first machine and are kept by the authors, not shipped (`DATA.md` section 3); `retrain_check` therefore documents run-to-run variation across two machines, not a lost artefact) | 343 s (5.7 min) for the full part; ~4 min for the twins | `\ncap…`, `\nSmds…TEtaC`, `\nSmds…bPriorMax`, `\nSmds…overMedian`, `\nSmds…Nraw`, `\nSmds…NplIsoPrior`; also writes `tab_capsweep_santander_body.tex` (Supp. Table S17) |
| Tie attribution (re-ordering only the cells at exactly 1.0; Supp. S7) | `santander_tie.json` | `$RUN --dataset santander --part tie $ARR` | 16 s | `\ntie…`, `\nStie…` |
| Mean and SD over the three 90% train-row draws (Supp. S7) | `santander_seeds.json` | `$RUN --dataset santander --part seeds $ARR` | 108 s | `\nseed…` |
| Supp. Table S-L columns MS / MN. The arXiv `make_fig_regime.py` omits this pair (its prevalence-matching shift is identifiable on only 1 of the 24 Santander labels); the ECIR Supp. Fig. S2 point comes from `twin_realized_shift_uncapped.json` | `santander_mlp_ladder.json` | `$RUN --dataset santander_mlp --part ladder $ARR` | 185 s (3.1 min) | `\nM…`, `\nMS…`, `\nMN…`, `\nMcalPosMinAlive`, `\nMcalPosMedAlive`; body `tab_ladder_v3_body.tex` |
| The MLP odds-shift share (not in the submitted main text) and the MLP's ranking consequence (`\nMSslip`, Supp. S8) | `santander_mlp_whatif.json` | `$RUN --dataset santander_mlp --part whatif $ARR` | 6.9 s | `\nModdsShare`, `\nMwhatif…`; `\nMSprom` and `\nMSslip` (`make_tables.py` splits the loss from this file) |
| Main text Section 2: the Instacart label and user counts (`\nInLabels`, `\nInTest`); the decomposition figure, Instacart bars; Supp. Table S-L columns IS / IN (the repair ladder, test-split protocol) | `instacart_ladder.json` | `$RUN --dataset instacart --part ladder $ARR` | 6,156 s (1 h 43 min) | `\nI…`, `\nIS…`, `\nIN…`, the `\nISmds…` cap rungs, and `\nIcalPosMinAlive`, `\nIcalPosMedAlive`; body `tab_ladder_v3_body.tex` |
| Main text Section 4: the share of the uncapped Instacart drop the promise predicts (`\nIoddsShare`); the decomposition figure, Instacart "ideal odds shift" bar; the Instacart decomposition | `instacart_whatif.json` | `$RUN --dataset instacart --part whatif $ARR` | 382 s (6.4 min) | `\nIwhatif…`, `\nIoddsShare`, `\nIoverlap…` |
| Instacart bootstrap intervals (not in the submitted main text) | `instacart_bootstrap.json` | `$RUN --dataset instacart --part bootstrap $ARR` | 1,302 s (22 min) | `\nIci…`, `\nIboot…` |
| Table 3 of the main text, Instacart columns (`\ndepINraw`, `\ndepISraw`, `\ndepISelkan`, `\ndepISplIsoPrior`, `\ndepINplIsoPrior`; deployment protocol); the protocol comparison of Supp. S7 and S8 (`\nIproto…`) | `instacart_deploy.json` | `$RUN --dataset instacart --part deploy $ARR` | 10,316 s (2 h 52 min) | `\ndepI…`, `\nIproto…` |
| Instacart calibration-split size sweep. Computed, but **not cited by v3**: `make_tables.py` reads only the Santander sweep, so this file backs no macro and no table body | `instacart_calsize.json` | `$RUN --dataset instacart --part calsize $ARR` | 7,740 s (2 h 9 min) | nowhere in the paper |
| The leaf-step cap sweep on Instacart (main text Section 4 and Fig. 2; Supp. Table S18), the source of the arXiv Fig. 2 points | `instacart_capsweep.json` | `$RUN --dataset instacart --part capsweep $ARR` | 2,907 s (48 min) | `\nIcap…`, `\nISmds…TEtaC`, `\nISmds…bPriorMax`; also writes `tab_capsweep_instacart_body.tex` (Supp. Table S18) |
| Instacart tie attribution (main text Section 4: `\nIStieCellsExactOne`; Supp. S7, S8) | `instacart_tie.json` | `$RUN --dataset instacart --part tie $ARR` | 832 s (14 min) | `\nItie…`, `\nIStie…` |
| Instacart mean and SD over the three 90% train-row draws | `instacart_seeds.json` | `$RUN --dataset instacart --part seeds $ARR` | 1,389 s (23 min) | `\nIseed…` |
| Supp. Table S-L columns IMS / IMN; the Instacart MLP point of ECIR Supp. Fig. S2 (via `twin_realized_shift_uncapped.json`), where the inversion lifts the weighted model above an unweighted twin that fails to learn | `instacart_mlp_ladder.json` | `$RUN --dataset instacart_mlp --part ladder $ARR` | 1,553 s (26 min) | `\nIM…`, `\nIMS…`, `\nIMN…`, `\nIMcalPosMinAlive`, `\nIMcalPosMedAlive`; body `tab_ladder_v3_body.tex` |
| The Instacart MLP odds-shift share | `instacart_mlp_whatif.json` | `$RUN --dataset instacart_mlp --part whatif $ARR` | 319 s (5.3 min) | `\nIMwhatif…`, `\nIModdsShare` |
| All-product Instacart MLP (49,688 labels), weighted arm (Supp. S7) | `instacart_mlp_all_ladder_wr.json` | `python code/chunked.py --config wr --part ladder --out-dir results` | 7,605 s (2 h 7 min) | `\nIMA…`, `\nIMAS…` |
| All-product Instacart MLP, unweighted arm (Supp. S7) | `instacart_mlp_all_ladder_w1.json` | `python code/chunked.py --config w1 --part ladder --out-dir results` | 7,920 s (2 h 12 min) | `\nIMAN…` |
| Dead-label frequency against split size (the macros `\ndeadFreq…` are generated; neither the paper nor its supplement quotes them now) | `dead_label_frequency.json` | `$RUN --dataset santander --part dead_freq $ARR`, then the same with `--dataset instacart` | 3.8 s for the last (Instacart) pass over an already-populated file. The MULAN block of the shipped file covers the **8** pre-extension datasets (emotions, scene, flags, birds, yeast, genbase, enron, medical) at 5 fractions x 10 seeds, and is reused whenever `dead_label_frequency.json` already exists in `--out-dir`. Deleting the file to force a recompute now scans all 11 datasets and will *not* reproduce the shipped block. The file merges one block per dataset and `_meta.elapsed_sec` records only the run that wrote it | `\ndeadFreq…` |
| The MULAN dose-response summary (Table 2 of the arXiv version; the ECIR version prints the public-pair counts in Table 3 and Section 4) and Supp. Tables S11–S16 (every cell) | `mulan_dose_response.json` | `$RUN --part mulan` | 6,840 s (1 h 54 min) | `\nnMulan…`, `\nnDoseCells`, `\nnCollapseCells`, `\ndel…`, `\ncorel…`, `\nenron…`, `\nbibtex…`, `\nbirds…`, `\ngenbase…`, `\nflags…`, `\nmed…`, and `\nMulanInvShare{Unsat,Sat}Median` and `\nnMulanInv{Unsat,Sat}Cells` (the threshold macro `\nMulanSatThresholdPct` is set in code, not read from this file); bodies `tab_mulan_compact_body.tex`, `tab_mulan_full_part1.tex` … `part6.tex` |
| The "cal. pos." column of the MULAN table (arXiv version; median calibration positives per label) | `mulan_cal_stats.json` | `$RUN --part mulan_stats` | 19 s | the per-dataset `\ncalPosMed<dataset>…` macros only; the calibration-positives column of `tab_mulan_compact_body.tex`. The Santander/Instacart/MLP `\ncalPosMedAlive` and `\ncalPosMinAlive` are calibration-split statistics of the corresponding `*_ladder.json`, not of this file |
| **Supp. Table S6, the cross-validated selection rule** (Supp. S2; the main text does not print it) | `mulan_tau_select.json` | `$RUN --part mulan_tau` | 3,612 s (1 h 0 min) | `\ntau…`, `\n…TauSel`, `\n…CiTauZero`, `\n…CiTauSel`, `\nnHurtAfterTau`, `\nnTauSelBelowRaw`, `\nnSharedBelowRaw`; body `tab_mulan_tau_body.tex` |
| Supp. Tables S8 and S9, leaf saturation (single-tree identity check and the LightGBM sweep) | `leaf_check.json` | `$RUN --part leaf` | 147 s (sum of the three per-dataset `elapsed_sec`; no total is recorded) | `\nleaf…`; bodies `tab_leaf_tree_body.tex`, `tab_leaf_lgbm_body.tex` |
| Supp. Table S10, the synthetic study with known marginals | `synthetic_check.json` | `$RUN --part synthetic` | 349 s (5.8 min) | `\nsyn…`; body `tab_synthetic_body.tex` |
| Pre-registered accept-line gates G2 and G3 — provenance only, not cited in the paper. The file also records H7 (per-label isotonic regression with the prior fallback within 0.01 of raw on the unweighted model), a diagnostic that has never been in the core ids: it was added together with them at the v3 release (the released commit), it fails (the unweighted Instacart model moves by 0.119 under the test-split protocol, a move the paper reports as a finding: Table 3 of the main text shows it under the deployment protocol), and the failure is kept in the file | `gate_check.json` | `python code/gate_check.py` (reads `artifacts/results/canonical/`) | not recorded; it only reads result files | nowhere in the paper |
| Supp. Table S7, calibrators on a single-class calibration window | *none* | — | — | rows hand-written in `supplement.tex` from `docs/dead_label_survey.md`; the count macro is a literal in `make_tables.py` |
| **ECIR revision (Supp. S8).** Precision@7, recall@7 and NDCG@7 for every rung, the deployment protocol on the S and N arms, and paired bootstrap intervals; the metrics file's MAP@7 must equal the ladder's (guard in `make_tables.py`) | `santander_metrics.json`, `santander_mlp_metrics.json`, `instacart_metrics.json`, `instacart_mlp_metrics.json`, `santander_xgb_metrics.json` | `$RUN --dataset <d> --part metrics $ARR` (Instacart also `--labels-bundle`) | 2,083 s / 586 s / 4,393 s (1 h 13 min) / 2,256 s / 721 s | `\n{S,N,MS,MN,IS,IN,IMS,IMN,XS,XN}{rung}{Prec,Rec,Ndcg}`, `\ndep…{Prec,Rec,Ndcg}`, `\n…ci…{Map,Prec,Rec,Ndcg}`, `\n…nMetricsAgree`; bodies `tab_metrics_body.tex`, `tab_metrics_compact_body.tex` |
| The same on the MULAN cells (refit; `map_raw` records the drift against `mulan_dose_response.json`) | `mulan_metrics.json` | `$RUN --part mulan_metrics` | 13,246 s (3 h 41 min) | `\nmulanMetricsMaxMapDrift`, `\nnCollapseCells{Map,Ndcg}Metrics`, `\n<dataset>{Raw,PlIsoPrior}{Prec,Rec,Ndcg}{Wone,Wr}`; body `tab_mulan_metrics_body.tex` |
| Personal-frequency baselines on Instacart (P-TopFreq; recency tie-break; popularity fallback) beside popularity and the model rungs | `instacart_ptopfreq.json` | `$RUN --dataset instacart --part ptopfreq $ARR --labels-bundle <processed>/labels_topN.npz --processed-dir <processed>` | 496 s | `\nIptf…`, `\nIci…Ptf…`; body `tab_ptopfreq_body.tex` |
| The selection rule on the grid tau in {0, 1, 2, 5, 10, 20, 50, 100}; each cell also records the narrow-grid pick from the same out-of-fold scores (the canonical `mulan_tau_select.json` is untouched) | `mulan_tau_select_wide.json` | `$RUN --part mulan_tau_wide` | 13,751 s (3 h 49 min) | `\ntauWide…`, `\nnTauWide…`, `\nnHurtAfterTauWide`; body `tab_mulan_tau_wide_body.tex` |
| The raw-margin arm: the Santander LightGBM pair retrained with margins stored, ranked by four representations of the same scores (a second-machine pair; `retrain_check` records its distance from the canonical arrays) | `santander_margin.json` | train with `python code/santander_train/train_matched_pair.py --features-cache <cache> --output-dir <margin-dir> --configs unweighted,weighted --save-margins` (17 min), then `$RUN --dataset santander_margin --part margin --arrays-dir <margin-dir>` | 169 s | `\n{S,N}margin…`; body `tab_margin_body.tex` |
| The XGBoost matched pair on Santander (10 configurations; per-row base margin at the training log-prevalence) | `santander_xgb_{ladder,whatif,capsweep,tie,bootstrap,deploy,metrics}.json` | train with `python code/santander_train/train_matched_pair_xgb.py --features-cache <cache> --output-dir <xgb-dir>` (1 h 46 min, `nthread 16`), then `$RUN --dataset santander_xgb --part <part> --arrays-dir <xgb-dir>` for each part | 1,043 / 12 / 463 / 14 / 75 / 670 / 721 s | `\nX…`, `\nXS…`, `\nXN…`, `\nXSmds…`; bodies `tab_ladder_xgb_body.tex`, `tab_capsweep_santander_xgb_body.tex` |
| The Instacart capped unweighted twins (c in {0.3, 1, 5}), as a sidecar of the canonical cap sweep | `instacart_capsweep_twins.json` | train with `python code/instacart_train/train_matched_pair.py --configs unweighted_mds0.3,unweighted_mds1,unweighted_mds5 …` (3 h 0 min, 3 h 4 min and 3 h 5 min per configuration at `--n-jobs 8`), then `python code/capsweep_twins.py --dataset instacart --arrays-dir <arrays> --sidecar` | 777 s (13 min) | `\nISmds…N…`, `\nIcap…Side`; body `tab_capsweep_instacart_twins_body.tex` |
| The capped Santander twin comparisons with customers resampled (Supp. S8, table of the customer bootstrap; not registered, dated 2026-09-21) | `santander_capsweep_twins_bootstrap_customer.json`, `santander_xgb_capsweep_twins_bootstrap_customer.json` | `python code/twins_bootstrap_customer.py --dataset santander\|santander_xgb --arrays-dir <dir with weighted_mds*/ and unweighted_mds*/> --customer-ids <npz with te_ncodpers>` | about 2 min each | `\nnCustomerTwinComparisons`, `\nnCustomerTwinSameVerdict`, `\nCustRowsPerCustomer`, `tab_twins_customer_body.tex` |
| Classical score normalizations of metasearch applied per label (Supp. S8, table of the normalizations; not registered, dated 2026-09-21) | `santander_ir_normalization.json`, `instacart_ir_normalization.json` | `python code/ir_normalization.py --dataset santander` (also `instacart`) `--arrays-dir <dir with weighted/, unweighted/, the capped and the dose arms>` | about 1 min / 15 min | `\n{S,IS}irNormBestW`, `\nnISirNormConstLabels`, `\nISirNormBestWConstZero`, `tab_ir_normalization_body.tex` |
| Intervals for class-weight slippage in the capped settings with a twin (Supp. S8, table of slippage intervals; not registered, dated 2026-09-20): evaluation rows resampled by customer (Santander) or by row, one row per user (Instacart), both trained models fixed | `santander_slippage_bootstrap.json`, `santander_xgb_slippage_bootstrap.json`, `instacart_slippage_bootstrap.json` | `python code/slippage_bootstrap.py --dataset santander\|santander_xgb\|instacart --arrays-dir <dir with weighted_mds*/ and unweighted_mds*/> [--customer-ids <npz with te_ncodpers>]` | about 3 min / 3 min / 12 min | `\n{S,XS,IS}mds<Cap>slipCi`, `\nnSlipCiExcludeZero`, `tab_slippage_ci_body.tex` |
| Paired row-bootstrap intervals for the capped twins (Supp. Table S22): twin minus weighted at every cap, raw and after the per-label calibrator | `santander_capsweep_twins_bootstrap.json`, `instacart_capsweep_twins_bootstrap.json`, `santander_xgb_capsweep_twins_bootstrap.json` | `python code/twins_bootstrap.py --dataset santander\|instacart\|santander_xgb --arrays-dir <dir with weighted_mds*/ and unweighted_mds*/>` | 56 s / about 40 min / 3 min | `\n{S,IS,XS}mds<Cap>ciTwinPlIso`, `\n…ciTwinRaw`, `\nn{S,IS,XS}capTwinCi`, `\nn…capTwinCiExclZero`, and the counts `\nnTwinWeighted{Trail,Level,Lead}`, `\nnTwinCompare`; body `tab_capsweep_twins_ci_body.tex` |
| Seed replications of the MLP pairs (Supp. Tables S28–S29): seeds 43 and 44 of both arms trained with `train_mlp_posweight.py --seed <k> --device cuda` on a university compute server (GPU), plus the released seed retrained on that server's CPU (Instacart); per seed the full ladder of both arms under the test-split protocol, and the spread over the numeric seeds | `instacart_mlp_seeds.json`, `santander_mlp_seeds.json` | `python code/mlp_seeds.py --dataset instacart_mlp --seed-dirs 42=<outputs_mlp> 43=<outputs_mlp_seed43> 44=<outputs_mlp_seed44> [--merge-tagged cpu_pod=<json>]` (ladders computed where the arrays are; `--merge-from` joins a file computed on the other host) | Instacart 2 h 20 min per seed on the GPU host (training) + 8 min per ladder; Santander 4 min per seed | `\n{IM,M}{S,N}seed{Raw,PlIsoPrior,Elkan,SatOne}{Min,Max}`, `\n{IM,M}SseedPlIsoPriorRange`, `\nIMSmachine{PlIsoPrior,Raw}Diff`; bodies `tab_{instacart,santander}_mlp_seeds_body.tex` |
| Corel16k verification run (Supp. Table S30): sample 001 of the dataset left out of the MULAN study for size, the five learners at the four S6 weights (1, sqrt r, r, 10r) under the S6 protocol; run in isolation so that `mulan_dose_response.json` is untouched (`_meta_run` records wall time and peak memory) | `mulan_dose_response_corel16k.json` | `$RUN --part mulan --datasets corel16k --out-dir <tmp>` then rename `<tmp>/mulan_dose_response.json` | 1,110 s (18 min), 984 MB peak | `\ncorelXVI…`, `\nnCorelXVIRepairWithin`; body `tab_mulan_corel16k_body.tex` |
| Longer training on Instacart (Supp. Tables S31–S32): the LightGBM pair trained once to 600 rounds with predictions stored at 200/400/600 (`unweighted_t600`/`weighted_t600` configurations of the trainer, written as `unweighted_t200 … weighted_t600`), the checkpoint curve beside the released 60-round pair, the pre-registered T* (smallest checkpoint whose validation-period raw MAP@7 of the unweighted arm is within 0.005 of the best; docs/ecir_plan.md), and the full ladder at T* | `instacart_tuned_curve.json`, `instacart_t200_{ladder,whatif,bootstrap,tie,metrics}.json` | train with `python code/instacart_train/train_matched_pair.py --configs unweighted_t600,weighted_t600 …` (15.1 h and 21.1 h at `--n-jobs 10`), then `python code/tuned_curve.py --arrays-dir <arrays> --released-dir <arrays>` and `$RUN --dataset instacart_t200 --part ladder\|whatif\|bootstrap\|tie\|metrics $ARR` | curve 25 min; parts 52 min | `\ntunedTstar`, `\ntuned{N,S}{va,te,sat}T{60,200,400,600}`, `\ntuned…Released`, `\ntunedNminusPtf`, `\nT{S,N}…` (ladder macros of the T tag); bodies `tab_tuned_curve_body.tex`, `tab_ladder_tuned_body.tex` |
| **Pre-registered checks (ECIR revision; plans and commit order in Supp. Table S-P, rules in `docs/ecir_plan.md` and `prereg/PREREG_v1.md`).** T1: the Instacart MLP pair with the output bias initialized at the prior, two learning rates, the rate chosen on the validation period, and the registered decision (outcome b) | `instacart_mlp_prior_select.json`, `instacart_mlp_prior_ladder.json` | train with `python code/instacart_train/train_mlp_posweight.py --dataset instacart --configs w1p,wrp --lr 0.001 --output-dir <outputs_mlp_prior_lr0.001>` (and `--lr 0.0003`), then `python code/mlp_prior_select.py select --dataset instacart_mlp_prior --lr-dirs 0.001=<dir> 0.0003=<dir>`, `$RUN --dataset instacart_mlp_prior --part ladder --arrays-dir <selected dir>`, `python code/mlp_prior_select.py decide --dataset instacart_mlp_prior --released instacart_mlp` | select 116 s; ladder 1,022 s (17 min) | `\nIMprior{Nraw,Nauc}`; Supp. S8 |
| T1 on Santander (supplement record only, computed once) | `santander_mlp_prior_ladder.json` | train with `train_mlp_posweight.py --dataset santander --configs w1p,wrp --output-dir <dir>`, then `$RUN --dataset santander_mlp_prior --part ladder --arrays-dir <dir>` | 163 s | nowhere in the paper (`docs/ecir_plan.md`) |
| T2: the Instacart LightGBM pair retrained with float32 margins stored, on the machine that trained the released pair (`retrain_check`: both probability files byte-identical) | `instacart_margin.json` | train with `python code/instacart_train/train_matched_pair.py --configs unweighted,weighted --save-margins --output-dir <margin-dir> …`, then `$RUN --dataset instacart_margin --part margin --arrays-dir <margin-dir>` | 298 s (second machine) | `\nISmargin{RawProb,RawMargin}`, `\nIStiedResolvedMarginPct`, `\nnISmarginIdentical`; Supp. S7, S8 |
| T3: calibration and evaluation rows split by customer on Santander; the ids are rebuilt from the raw CSV behind two guards (identical label arrays; one label retrained byte for byte) | `santander_custsplit.json` (ids: `data/santander/customer_ids/customer_ids_te.npz.report.json` records the guards) | `python code/santander_train/customer_ids.py --data-dir <dir with train_ver2.csv> --arrays-dir <outputs_matched_pair> --out <customer_ids_te.npz>`, then `$RUN --dataset santander --part custsplit $ARR --customer-ids <customer_ids_te.npz>` | ids 205 s; part 16 s (second machine) | `\nScust{OverlapPct,PlIsoPrior,Diff}`; Limitations, Supp. S8 |
| T4: the realized shift against the same-cap unweighted twin for every capped pair, with the registered decision on the axis of ECIR Supp. Fig. S2 | `twin_realized_shift.json` | `python code/twin_shift.py --arrays santander=<dir> santander_xgb=<dir> instacart=<dir>` (reads the committed cap-sweep and twin-bootstrap files) | 427 s (7.1 min) | `\n{S,XS,IS}mds…TwinRatio`, `\n…TwinInvShare`, `\nIcapTwinInvShare{Min,Max}`, `\nnTwinShareAtLeastHalf`, `\nnTwinPoints`; ECIR Fig. 2; body `tab_twin_shift_body.tex` |
| The same for the uncapped LightGBM and MLP pairs (descriptive extension, no rule; input hashes checked against the ladders) | `twin_realized_shift_uncapped.json` | `python code/twin_shift_uncapped.py --arrays santander=<dir> instacart=<dir> santander_mlp=<dir> instacart_mlp=<dir>` | 136 s | `\nSatPairsInvShareMax`, `\nnSatPairsTwin`; ECIR Fig. 2; body `tab_twin_shift_body.tex` |
| T5 and T5b: one `scale_pos_weight` for all labels (the exponential of the median log-weight) | `santander_common_ladder.json`, `instacart_common_ladder.json` | train with `python code/santander_train/train_matched_pair.py --features-cache <cache> --output-dir <outputs_matched_pair> --configs weighted_common` and `python code/instacart_train/train_matched_pair.py --configs weighted_common …` (1 h 57 min at `--n-jobs 8`), then `$RUN --dataset santander_common\|instacart_common --part ladder $ARR` | 158 s; 1,060 s (18 min, second machine) | `\n{S,IS}common{SatOne,SatOnePct,Raw,PlIsoPrior}`; Supp. S8 (the main text's Recipe (1) cites it without the numbers) |
| T6: the leaf-step cap chosen by validation-period raw MAP@7 and the same-cap twin at the selected cap | `cap_select_validation.json` | `python code/cap_select.py --arrays santander=<dir> santander_xgb=<dir> instacart=<dir>` | 246 s | `\n{S,IS,XS}capSelected`, `\n{S,IS}capSelTwinGap`; main text Sections 1, 3, 3.1 and 4 (the selected caps) and Recipe (2) in Section 5, Supp. S8; body `tab_cap_select_body.tex` (Supp. Table S37) |
| PREREG_v2_capsel: the selected-cap comparison replicated over five 90% training-row draws, with the initial-score control (W0) | `santander_lgbm_capsel_draws.json`, `santander_xgb_capsel_draws.json`, `instacart_capsel_draws.json` | train with `python code/santander_train/train_matched_pair.py --features-cache <cache> --output-dir <capsel-dir> --configs unweighted_mds2_sub0,weighted_mds2_sub0,... --machine-code B` (and the XGBoost and Instacart trainers with their `*_mds{c}_sub{s}` and `weighted_bfa0*` configs), then `python code/capsel_draws.py --setting <santander_lgbm\|santander_xgb\|instacart> --draw-arrays <capsel-dir> --run2-arrays <second computation> --prior-meta <unweighted/run_meta.json> --customer-ids <customer_ids_te.npz> --ref-weighted <dir/weighted_mds2> --ref-twin <dir/unweighted_mds2> --machine-code B --out artifacts/results/canonical/<setting>_capsel_draws.json` | Santander about 1 h per arm set (LightGBM 5-8 min, XGBoost 10-13 min per arm, each computed twice); Instacart about 5.5 h per draw | main text Section 3 (the earlier registered stage); Supp. Table S-D and Supp. Fig. S8 (`publications/shared/make_fig_capsel.py`); the decision categories R1-R5 of `prereg/PREREG_v2_capsel.md` |
| C37, descriptive (no rule): the initial-score 2x2 at the selected cap (W, N, W0, N0), the same 2x2 at $c\in\{1,5\}$, at $w=\sqrt{r}$ and on XGBoost, the saturation shares and the round budget at $T\in\{300,600\}$ | `capsel_extra.json` | `python code/capsel_extra.py --capsel-dir <outputs_capsel_draws> --extra-dir <outputs_capsel_extra> --rounds-dirs <outputs_rounds_t300> <outputs_rounds_t600> --prior-meta <outputs_matched_pair/unweighted/run_meta.json> --customer-ids <customer_ids_te.npz> --canonical-dir <outputs_matched_pair> --xgb-dir <outputs_capsel_draws_xgb> --xgb-extra-dir <outputs_capsel_extra_xgb> --xgb-canonical-dir <outputs_matched_pair_xgb> --out artifacts/results/canonical/capsel_extra.json` | about 25 min (no training; the arms are the full-data ones, no draw) | Supp. S8 (`\nStart…`, `\nRounds…`; the `\nStart…` macros the main text prints are those of the C41 blocks, next two rows) |
| C41: the full-data W0 contrasts of PREREG_v2_capsel section 5 (uncapped and c = 2, LightGBM and XGBoost) and, beside them, W0's slippage, realized share and inversion against the twin's what-if | `capsel_extra.json` (block `start_control_full`) | `python code/capsel_extra.py --merge-start-control --capsel-dir <outputs_capsel_draws> --extra-dir <outputs_capsel_extra> --prior-meta <outputs_matched_pair/unweighted/run_meta.json> --customer-ids <customer_ids_te.npz> --canonical-dir <outputs_matched_pair> --xgb-dir <outputs_capsel_draws_xgb> --xgb-canonical-dir <outputs_matched_pair_xgb> --out artifacts/results/canonical/capsel_extra.json` (adds the block, leaves every other key unchanged) | about 20 min (full-data arms only, no draw) | main text Section 4 (`\nStartWzeroRatioUncLgbm`, `\nStartWzeroRatioTwoLgbm`), Supp. S8 (`\nStartWzero...`, `\nStartDeltaZeroPoint`, `\nStartTwinGapTs`) |
| C41, descriptive: the Instacart full-data W0 contrasts on workstation A (uncapped; c = 5 when the twin array is present) | `instacart_start_control.json` (and `instacart_start_control_c5.json`) | a thin wrapper that imports `compare`/`load` from `code/capsel_draws.py` and `pair_ratio` from `code/twin_shift.py` (the Drive copy `transfer/aw_to_eb/eb_instacart_w0.py`; not part of this repository): `python eb_instacart_w0.py --code <checkout>/code --matched <outputs_matched_pair> --capsel <outputs_capsel_draws> --out instacart_start_control.json` | 19 min per block (workstation A) | main text Section 1 (the twin's capped-minus-uncapped gap), Section 3.1 (`\nStartTwinCal...Ic`, `\nStartWzeroCalUncIc`) and Section 4 (`\nStartWzeroRatio...Ic`), Supp. S8; macros `\nStartWzero...UncIc` / `...FiveIc` |
| C37, descriptive (no rule): the twin-versus-weighted decision on the MULAN cells, re-aggregated from the released dose-response file without training | `mulan_twin_decision.json` | `python code/mulan_twin_decision.py --out artifacts/results/canonical/mulan_twin_decision.json` (add `--capped` for the capped learners) | seconds | Supp. S8 (`\nnMulanTwinAhead`, `\nnMulanWeightedAhead`) |
| The registered draws read again, descriptive and not registered (deviation C42 (j), (k); the two scripts are the timestamped ones of `prereg/timestamps/`): class-weight slippage per draw at every trained cap, and precision@7, recall@7, NDCG@7 and rare-tercile recall@7 per draw | `{santander_lgbm,santander_xgb,instacart}_draw_slippage.json`, `{santander_lgbm,santander_xgb,instacart}_draw_secondary_metrics.json` | `python code/capsel_draw_slippage.py --setting <setting> --draw-arrays <capsel-dir> --registered-result artifacts/results/canonical/<setting>_capsel_draws.json`; `python code/capsel_secondary_metrics.py --registered-result artifacts/results/canonical/<setting>_capsel_draws.json --out-dir <dir>` (the second reads only that shipped result file, so it runs in this repository as it is; without `--out-dir` it rewrites the shipped file) | not recorded | `\nDrawSlip…`, `\nCapselSec{Agree,N,Neg}`; Supp. S8 |
| Checks and paper tooling for the replication (no result file of their own) | -- | `python scripts/check_capsel_arrays.py --arrays <dir> [--run2 <dir>] [--configs …]` (structure and content hashes, never a metric); `python code/run_provenance.py` (machine code, library versions, git commit, prereg commit, training-mask SHA-256); `python code/fill_case_sentences.py --dry-run` then without it (writes the registered sentence for the reported category into the six body placeholders) | seconds | Supp. Table S-P; the analysis runbook names the training machines and their paths and stays in the repository released on de-anonymization |
| G1a (PREREG_v1 section 3): per-label logistic stacker with row context against a separable model fitted the same way; customer-cluster bootstrap, Holm step with G3a. The script refuses to run on uncommitted changes and records the plan's commit | `santander_nonseparable_repair.json` | `python code/nonseparable_repair.py --arrays-dir <outputs_matched_pair> --customer-ids <customer_ids_te.npz> --n-jobs 8` | 137 s | `\nStacker{GainSep,GainIso,GainUnw,Nahead}[Ci]`, `\n{S,N}stackerMap`, `\nStacker{TiedAuc,ReorderPct}`; Supp. S8 (Supp. Table S38; the main text does not print these numbers); body `tab_nonseparable_body.tex` |
| G1a on Instacart (PREREG_v1 section 3, the F2 secondary): the same stacker with the row context reduced to a rank-32 randomized PCA, the penalty chosen over 400 eligible labels, margin 0.0015, user bootstrap | `instacart_nonseparable_repair.json` | `python code/nonseparable_repair.py --dataset instacart --arrays-dir <instacart outputs_matched_pair> --labels-bundle <labels_topN.npz> --n-jobs 8` | 5,785 s (1 h 36 min, second machine) | `\nISstacker{GainSepCi,NaheadCi,TiedAuc,Map}`, `\nnISstacker{PcaRank,Csel,Eligible}`; Supp. S8 |
| G3a (PREREG_v1 section 4): does the weight buy tail utility that reranking the calibrated unweighted model does not (P@7, PSP@7; outcome indeterminate). Same commit guard as G1a | `santander_tail_utility.json` | `python code/tail_utility.py --dataset santander --arrays-dir <outputs_matched_pair> --customer-ids <customer_ids_te.npz>` | 19 s | `\nTail{DprecCi,DpspCi,DpspMargin,AlphaStar,RecallW,RecallN}`; Supp. S8 |
| P4 (PREREG_v1 section 5, descriptive): the share of the loss the promised shift explains, over six train-row draws (draws 0-2 are those of `santander_seeds.json`, which stays frozen and is not recomputed) | `santander_odds_share_draws.json` | train with `python code/santander_train/train_matched_pair.py --features-cache <cache> --output-dir <outputs_matched_pair> --configs weighted_sub3,weighted_sub4,weighted_sub5,unweighted_sub3,unweighted_sub4,unweighted_sub5` (1,578 s at `--n-jobs 8`, second machine), then `python code/odds_share_draws.py --arrays-dir <outputs_matched_pair>` | 20 s | `\nnOddsShareDraws`, `\nOddsShareDraw{Min,Max,Mean,Sd}`; Supp. S8 |
| XGB-default (PREREG_v1 section 2, descriptive): the Santander XGBoost pair with the library's default regularization | `santander_xgb_default_summary.json` | train with `python code/santander_train/train_matched_pair_xgb.py --features-cache <cache> --output-dir <outputs_matched_pair_xgb_default> --reg-lambda 1 --min-child-weight 1`, then `python code/xgb_default.py --arrays-dir <outputs_matched_pair_xgb_default>` | 68 s | `\nXD{SsatOne,Nraw,Sraw,SplIsoPrior,invShare}`; Supp. S8; body `tab_xgb_default_body.tex` |

That is every result file in `artifacts/results/canonical/` and every value of `--part`: `ladder` (alias `santander`),
`whatif`, `bootstrap`, `deploy`, `calsize`, `dead_freq`, `tie`, `capsweep`, `seeds`, `metrics`, `ptopfreq`,
`margin`, `custsplit`, `mulan`, `mulan_stats`, `mulan_tau`, `mulan_tau_wide`, `mulan_metrics`, `leaf`, `synthetic`. The
dataset keys are `santander`, `instacart`, `santander_mlp`, `instacart_mlp`, `santander_xgb`, `santander_margin`,
`instacart_t{200,400,600}` (the stored checkpoints of the 600-round Instacart pair), and the keys of the pre-registered
checks: `instacart_mlp_prior`, `santander_mlp_prior`, `instacart_margin`, `santander_common`, `instacart_common` and
`santander_xgb_default`. The checks outside `run_experiment.py` are the scripts named in their rows.

The map covers `artifacts/results/canonical/` only. The result files of the registered factorial and its extensions
(`artifacts/results/factorial/`) and of the popularity check R-POP (`artifacts/results/regpop/`, written by
`code/rpop.py` under `prereg/PREREG_v3_rpop.md`) are read by the display scripts under `scripts/`; the review mirror's
README lists each of those commands under "Reviewer's path". The next section says how one factorial result file is
recomputed.

## Recomputing a result file of the registered factorial

Not runnable from the review mirror as downloaded: the trained prediction arrays are not shipped, and two of the steps
need a git checkout (below). Each file under `artifacts/results/factorial/` is written by `code/factorial_analysis.py`
from arrays that the factorial's trainers write. The chain for the smallest benchmark setting, MULAN enron (53 labels;
plan `prereg/PREREG_v4_factorial.md`), with the command lines the scripts' own usage texts give:

| Step | Command | What it does |
|---|---|---|
| 1. fetch | `python code/mulan_factorial.py --fetch-only --data-dir <cache> --datasets enron` | downloads the MULAN files into `<cache>` and checks them against the SHA-256 pinned in the script; computes nothing |
| 2. train | `python code/mulan_factorial.py --machine-code A --n-jobs <n> --data-dir <cache> --out-root <out> --datasets enron` | 108 configurations (three arms, six leaf-step caps, six row draws), each to 600 trees with predictions stored every 60 trees, under `<out>/enron/fx_*/T<k>/predictions.npz` |
| 3. analyse | `python code/factorial_analysis.py --setting mulan_enron --arrays <out>/enron --eps-rare 0.02 --machine-code A --out <dir>/mulan_enron_factorial.json` | the registered analysis (selection on validation, both arms calibrated alike, five draws, paired bootstrap); the shipped file is `artifacts/results/factorial/mulan_enron_factorial.json` |
| 4. display | copy `artifacts/results/factorial/` to a scratch folder, replace that one file, and run `scripts/make_factorial_display.py` and `scripts/make_fig_forest.py` with `--in <the copy>` (their other flags: the review mirror's README, "Reviewer's path") | the macros, the category table and Fig. 1, which read the 25 analyses together |

Before trying it:

- Steps 2 and 3 refuse to run outside a git checkout. The trainer records the commit it runs at
  (`code/run_provenance.py`), and the analysis checks that the plan file is committed and unchanged (`plan_guard` in
  `code/factorial_analysis.py`). A downloaded copy of the review mirror has no `.git`, so neither runs there as it is.
  With uncommitted changes to tracked files both also refuse unless `--allow-uncommitted` is passed (meant for smoke
  runs; the flag is recorded in the provenance).
- Step 3 appends one line to `artifacts/results/factorial_invocations.log` before it checks the plan.
- A recomputed file cannot be byte-identical to the shipped one: it records its own commit, time and plan digest. In
  the review mirror the plan file is a redacted copy, so its digest there is the `sha256_shipped` of
  `prereg/prereg_redaction.txt`, not the registered one. Compare the numbers (`per_draw`, `summaries`, `decisions`),
  not the bytes.
- The runtimes of steps 2 and 3 are not recorded in this file.

Some table bodies that `make_tables.py` writes are not typeset and are shipped only because the
generator writes them: `tab_mulan_calstats_body.tex` and `tab_mulan_full_body.tex` (superseded by the
compact MULAN table and by the six-part split); the two cap-sweep bodies are typeset in the supplement (Tables S17 and S18).

## Build the paper

The figure scripts are named after an older numbering, and the numbering is a trap. The body of the ECIR version
typesets two figures and three tables: Fig. 1 = `scripts/make_fig_forest.py --plain` (`fig_forest_plain.pdf`); Fig. 2 =
`make_fig_configmap.py --plain` (`fig_configmap_plain.pdf`); Table 1 (the four models by weight and start, with the
names used in the text) is typed by hand in the paper's LaTeX source; Table 2 (the registered verdicts: which model the
rule keeps) = `scripts/make_verdict_ladder_table.py --layout plain` (`tab_verdict_plain_body.tex`, with the caption's
macro in `tab_verdict_plain_macros.tex`); Table 3 (calibrating only the weighted ranker can reverse a comparison) is a
hand-set table over macros of `numbers.tex`: the deployment-protocol readings `\ndepNraw`, `\ndepSraw`, `\ndepSelkan`,
`\ndepSplIsoPrior`, `\ndepNplIsoPrior` and the Instacart forms `\ndepINraw`, `\ndepISraw`, `\ndepISelkan`,
`\ndepISplIsoPrior`, `\ndepINplIsoPrior`, which `make_tables.py` writes from `{santander,instacart}_deploy.json`, and
the public-pair counts `\nnMulanShip…` from `mulan_dose_response.json`. Without `--plain` / `--layout plain` the three
generators write the displays of an earlier layout (`fig_forest_ecir.pdf`, `fig_configmap_ecir.pdf`,
`tab_verdict_ladder_body.tex`), which are shipped but not typeset. The scripts below draw the supplement's
figures and the wide figures of the arXiv version; the comment on each line says where its output is used. Run all of
them.

```bash
cd publications/shared
python verify_numbers.py     # runs make_tables.py itself and rewrites, in place, numbers.tex, numbers.json and every tab_*.tex
python make_fig1.py          # -> figures/fig1_decomposition_mechanism.pdf   = wide Fig. 1 of an older layout (not in the ECIR PDFs;
                             #    the review mirror does not ship this output); from {santander,instacart}_{ladder,whatif,capsweep}.json
python make_fig_regime.py    # -> figures/fig2_inversion_regime.pdf          = wide Fig. 2 of an older layout (not in the ECIR PDFs)
                             #    from {santander,instacart}_{capsweep,mlp_ladder}.json + figures/numbers.json
python make_fig_mulan.py     # -> figures/fig3_mulan_collapse.pdf            = wide Fig. 3 of an older layout (not in the ECIR PDFs)
                             #    from mulan_dose_response.json
python make_fig2.py          # -> figures/fig2_shift_vs_lnw.pdf              = wide SUPPLEMENT Fig. S1 of an older layout
                             #    from santander_ladder.json
python make_fig2.py --ecir       # -> figures/fig2_shift_vs_lnw_ecir.pdf              = ECIR SUPPLEMENT Fig. S1
python make_fig1.py --ecir       # -> figures/fig1a_decomposition_ecir.pdf            = ECIR SUPPLEMENT Fig. S4; fig1b_budget_ecir.pdf is not typeset
python make_fig_regime_twin.py   # -> figures/fig2_inversion_twin_ecir.pdf            = ECIR SUPPLEMENT Fig. S2
                             #    from twin_realized_shift.json and twin_realized_shift_uncapped.json
python make_fig_capsweep.py      # -> figures/fig_capsweep_supp_ecir.pdf              = ECIR SUPPLEMENT Fig. S3
                             #    the capped rows of twin_realized_shift.json against the cap
python make_fig_mechanism.py     # -> figures/fig2_mechanism_ecir.pdf                 = not typeset in the ECIR PDFs
                             #    from santander_ladder.json (the per-label weights of the released arm)
python make_fig_capsel.py        # -> figures/fig3_capsel_ecir.pdf                    = ECIR SUPPLEMENT Fig. S8
                             #    from *_capsel_draws.json
python make_fig_configmap.py --plain  # -> figures/fig_configmap_plain.pdf (+ .png, .json sidecar)  = ECIR Fig. 2 (body)
                             #    from twin_realized_shift*.json, capsel_extra.json, instacart_start_control*.json, *_capsweep.json
python make_fig_configmap.py     # -> figures/fig_configmap_ecir.pdf (+ .json sidecar)  = Fig. 2 of an earlier layout (not typeset)
                             #    the same inputs; --extra-markers <json> adds markers in the sidecar's schema (not with --plain)
python make_fig_mulan.py --ecir  # -> figures/fig3_mulan_collapse_ecir.pdf                        = not typeset in the ECIR version (its counts are in Supp. S8)
                             #    the same data at the LNCS text width with 7-8 pt fonts; the arXiv figures are untouched
cd ../arxiv                  # the canonical version; full-paper/ and ecir/ build the same way
pdflatex main       && bibtex main       && pdflatex main       && pdflatex main
pdflatex supplement && bibtex supplement && pdflatex supplement && pdflatex supplement
```

The class is `acmart` (`sigconf,nonacm`) and the bibliography style is `ACM-Reference-Format`, so a
TeX installation carrying `acmart` is required; `main.bbl` is not shipped, which is why `bibtex` is
not optional. `make_bundle.sh` runs the same steps for both documents and packs the arXiv upload:
`main.tex`, `main.bbl`, only the `figures/` files that `main.tex` actually pulls in, and the compiled
supplement as the ancillary file `anc/supplement.pdf`. The ECIR version (`publications/ecir/`, class `llncs`,
style `splncs04`) is built by `publications/ecir/make_ecir.sh`, which runs the number gate, the freeze check
against the arXiv macros, both documents, the 12-page check on the body, the anonymity checks on the sources
and the PDF text, and writes the submission copies with their SHA-256.

The supplement is numbered independently of the main text: sections S1–S7, Tables S1–S18, Fig. S1 (arXiv
version); sections S1–S9, Tables S1–S39, the lettered Tables S-D to S-AB (among them S-L, the repair ladder; S-D, the first registered draws; S-P, the register of plans; S-E, the evidence map; S-R, the popularity check) and Figs. S1–S8 (ECIR version, which inlines the S8 results and the S9 proofs).

## Fixed choices

Design constants, not results. They are recorded here because a rerun that changes any of them will
not reproduce the shipped numbers.

**Calibration split.** Santander and Instacart use the *test-split* protocol: 30% of the test rows,
selected by `numpy.random.default_rng(42)` — literally

```python
rng = np.random.default_rng(42); idx = np.arange(n); rng.shuffle(idx); n_val = int(0.3 * n)
```

— with the remaining 70% used for evaluation. On Santander that is 761,439 calibration rows out of
2,538,132 test rows. The *deployment* protocol (`--part deploy`) instead fits the calibrators on the
held-out validation period and evaluates on all test rows. MULAN uses the same seed and the same
fraction but carves the split out of the **training** rows, with a floor of 50 rows
(`ncal = max(int(len(x_tr) * 0.3), 50)`); the models are then fitted on what remains, which is the
`n_fit` column of the MULAN table (arXiv version).

**Metric.** MAP@K with K = 7, Kaggle definition: rows without positives excluded, stable argsort so
that ties break by label index. On MULAN the depth is `min(7, L)`, so on a dataset with L at most 7
the metric orders but selects nothing.

**Dead-label policies.** A label without calibration positives is handled by one of three named
policies — `identity` (keep the raw score), `prior` (the training prevalence) and `exclude` (drop it
from the candidate set). The policy is an explicit argument of every calibrator, never a fallback
buried in an exception handler; `prior` is the paper's recommendation.

**Bootstrap.** Per-row resampling, B = 2000, seed 42, over the evaluation rows that have at least one
positive: 51,403 on Santander and 89,525 on Instacart. Intervals are 95% percentile intervals (the
2.5th and 97.5th percentiles of the resampled means); the level itself is hand-typed, in the Table S6
caption of `supplement.tex` (the submitted main text prints none of these intervals). The MULAN selection-rule
intervals use the same B = 2000, paired.

**Top-7 overlap window.** The top-7 overlap and changed-row shares of the what-if files (not in the submitted
main text) are read over the first `m = min(500_000, len(y))` test rows — 500,000 on Santander, all 131,209 on
Instacart.

**Threshold grid and cross-validation.** The selection rule searches the positives threshold
over {0, 1, 2, 5, 10} — a label with at most that many calibration positives is mapped to its
prior — plus the shared isotonic map plus "do not calibrate", by 5-fold cross-validation *inside the
calibration split*: fit on four folds, score the held-out fold, pool the out-of-fold scores and
evaluate MAP@K once. Ties go to the smaller threshold and to per-label over shared, so the choice is
deterministic. It is evaluated on 110 cells (5 learners, 2 weight settings, 11 datasets).

**Leaf-step cap sweep.** `max_delta_step` c in {0.3, 0.7, 1, 2, 5}, against T = 60 boosting rounds at
learning rate eta = 0.05, so the step budget T·eta·c is the quantity the cap sweep tests.

**Train-row draws.** The `seeds` part is the mean and SD over three 90% train-row draws (seeds 0, 1,
2) of the matched pair; the Santander and Instacart pairs have no other random restarts.

**Split-size and frequency sweeps.** `--part calsize` sweeps the calibration fraction over
{0.3, 0.1, 0.03, 0.01, 0.003} with 5 seeds (42, 1, 2, 3, 4). `--part dead_freq` uses 10 seeds per
split size. `--part tie` re-breaks the tied cells at random over 5 seeds.

**MULAN sweep.** 11 datasets — emotions, scene, flags, yeast, birds, genbase, medical, enron,
bibtex, Corel5k, delicious — chosen by a rule rather than by result: every MULAN dataset that ships a
standard train/test split, except tmc2007 (61 MB) and Corel16k (366 MB), left out for size. Five
learners (LightGBM default, LightGBM regularized, XGBoost, logistic regression, MLP with
`pos_weight`), giving 55 learner-dataset cells, each at four weight magnitudes: w = 1, w = sqrt(r),
w = r and w = 10r, with r = n_-/n_+ per label. The selection-rule run covers the same learners and
datasets at w = 1 and w = r only.

**float32 storage.** This is the most important caveat for anyone rerunning the Santander and
Instacart saturation numbers. The Santander and Instacart prediction arrays — and only those — are
stored as single-precision probabilities. A cell "at exactly 1.0" is therefore one whose raw margin
reaches 17.3 nat (the midpoint 1 - 2^-25, which rounds up to 1.0); in double precision the same threshold would be 37.4 nat. Every Santander and
Instacart saturation share, tie attribution and identifiability count is a property of the stored
probability array — the object a deployed ranker consumes — and not a claim that the learner
produced an infinite score. The MULAN, leaf-check and synthetic saturation columns are not
float32 storage artefacts: those parts write no array and measure saturation in process. The
arithmetic is not uniformly double precision, though — XGBoost and the torch MLP hand
`learners.py` float32 probabilities that it only then holds in a float64 array, so for those two
learners the 1 − 1e−9 threshold sits at the same float32 boundary rather than at the 20.7 nat it
implies (`DATA.md` section 4). The leaf check is float64 throughout. A pipeline that keeps the raw margin can still order the saturated cells; a
post-hoc calibrator applied to the probabilities cannot. Casting the shipped arrays to float64
changes nothing — a stored 1.0f is exactly 1.0 in double as well. What moves the numbers is
regenerating the Santander and Instacart predictions in double precision, i.e. changing the dtype
those two training scripts write: that would change their saturation shares and tie attributions,
and with them the raw and repaired MAP@7 of the affected rungs. What it would not change is the
*direction* of the matched-pair comparison.

**Shift identifiability.** The label-free prevalence-matching shift is solved by bisection on
[-40, +40] after clipping probabilities to [eps, 1-eps] with eps = 1e-15, so a clipped cell sits at
34.5 nat and pins the solution near that bound whatever the learner did. Every realized shift the
paper quotes therefore comes from labels with no saturated cell.

## The library and its tests

`src/oddslip/` is the small library the recipe is packaged as. Its README describes three entry
points (`predict_rank_loss`, `calibrate_per_label`, `select_calibrator_cv`); `__all__` exports 11
names in total — those three plus `apply_selection`, `calibrate_shared`, `odds_shift`,
`elkan_inversion`, `dead_labels`, `map_at_k`, `logit` and `sigmoid` — and the package ships an
executed tutorial notebook. The code is extracted from `run_experiment.py` and `mulan_dose.py` and
kept numerically identical to them, but the paper's numbers are produced by those scripts, not by
this package. Run its tests with

```bash
python -m pytest tests -q
```

## Checking a rerun

```bash
git diff --stat artifacts/results/canonical/     # only _meta.generated_at / elapsed_sec should change
python publications/shared/make_tables.py && git diff --stat publications/shared/figures/
```

An empty second diff means every number in the paper reproduced, macros and table bodies alike. A
non-empty one names the file; each result file's `_meta.inputs` names the array. Compare its hash
against `data/PRIMARY_ARRAYS.sha256` where the array appears there — that ledger is built from the
`*_ladder*.json` files only, so four Instacart draw arrays (`unweighted_sub{0,1,2}`, `weighted_sub2`)
are absent from it — and otherwise against the `_meta.inputs` block of the result file itself.
