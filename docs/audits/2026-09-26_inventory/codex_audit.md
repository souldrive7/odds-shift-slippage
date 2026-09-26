# A. Inventory

## A.1 Scope and notation

- **W**: weight \(r=n_-/n_+\), default/unweighted-prior start.
- **W0**: weight \(r\), started at its weighted prior; for this weight the initial margin is 0.
- **N**: unweighted twin with its default start.
- **N0**: unweighted twin started at margin 0.
- **Wh/W0h**: weight \(\sqrt r\), respectively default start and the actual \(\sqrt r\)-weighted prior.
- A positive reported gap is generally “twin minus weighted.” 【PREREG_v2_capsel §3, §7】【supplement: “The initial score and the step budget at the selected cap”】

“Configured” below means that the training configuration is evidenced. “Scored” requires an evidenced analysis result, not merely a prediction directory.

## A.2 Master inventory of trained or queued arm families

| Dataset / learner | Arms, weight, start | Caps / budget | Rows or draws | Configured / trained in | Scored in | ECIR reporting and key value | Status |
|---|---|---|---|---|---|---|---|
| Santander / LightGBM released matched pair | W=\(r\), N; common default start \(\operatorname{logit}\pi_j\) | uncapped, \(T=60,\eta=.05\) | full data | `train_matched_pair.py`, configs `weighted`, `unweighted` | ladder, metrics, deploy, bootstrap, what-if, tie, margin, IR-normalization files | Central paper pair; uncapped calibrated twin–W gap \(+0.0381\); W saturation and slippage are in Table 1 | Descriptive/original, predates later preregistrations. 【code/santander_train/train_matched_pair.py — “Configs”】【numbers.tex: `StartTwinGapUncLgbmPoint`】【main text: Table 1】 |
| Santander / LightGBM cap sweep | W and same-cap N | \(c=.3,.7,1,2,5\), \(T=60\) | full data | `weighted_mds*`, `unweighted_mds*` | cap-sweep, twin bootstrap, customer bootstrap, realized shift, cap selection | \(c=2\) selected; released test-split calibrated gap \(+0.014558\) | T4/T6 registered consequences; twin comparisons originally exploratory/dimensioned after earlier values. 【code/cap_select.py — docstring】【code/twin_shift.py — docstring】【canonical/santander_lgbm_capsel_draws.json — `full_data_reference`】【deviations C22, C28】 |
| Santander / LightGBM weight-dose controls | `weighted_sqrt`, `weighted_10r`, `weighted_common` | uncapped, \(T=60\) | full data | `train_matched_pair.py` `CONFIGS` | ladder/deploy/metrics; sqrt also C34 reproduction and IR normalization | sqrt raw MAP@7 \(0.688\), calibrated gap \(0.013\); 10r/common are reported diagnostic arms | Descriptive, not registered. 【code/santander_train/train_matched_pair.py — `CONFIGS`】【numbers.tex: `SsqrtRaw`, `SsqrtCalGap`】【deviations C31, C34, C42(h)】 |
| Santander / LightGBM uncapped repeated draws | W, N, weight \(r\), default start | uncapped, \(T=60\) | six 90% row draws, seeds 0–5 | `weighted_sub*`, `unweighted_sub*` | `santander_odds_share_draws.json`; earlier seed file | Odds-shift share \(0.1757\)–\(0.2291\); W raw MAP@7 \(0.0314\)–\(0.1662\) | P4 descriptive; draws 3–5 registered before running, draws 0–2 known. 【PREREG_v1 §5】【canonical/santander_odds_share_draws.json】【deviations C18, C27, C41(q)】 |
| Santander / LightGBM PREREG_v2 cap replication | W, N at default start; W0 at margin 0 | five caps for Experiment B; primary \(c=2,T=60\) | five 90% draws | `CAPSEL_CONFIGS` | `santander_lgbm_capsel_draws.json`, draw slippage, secondary metrics | W versus N is R1; deployment gaps \(0.01639\)–\(0.02424\), median \(0.02230\). W0 versus N is R3, median about \(+0.0039\) | Registered. 【PREREG_v2_capsel §§2–5, 10】【canonical/santander_lgbm_capsel_draws.json — `summary_A`, `W0`】【deviations C43(a)】 |
| Santander / LightGBM start 2×2 | W, N, W0, N0 | \(c=2,T=60\) | full data | governed and `outputs_capsel_extra` configs | `capsel_extra.json` | Deployment: N−W \(+0.0158\); N0−W0 \(-0.00233\); W0−W \(+0.01237\); N0−N \(-0.00578\) | W0 contrasts partly registered; N0 contrasts descriptive. 【canonical/capsel_extra.json — `initial_score_2x2`】【deviations C37, C41】 |
| Santander / LightGBM other same-start controls | W/N and W0/N0 | \(c=1,5\), \(T=60\) | full data | `outputs_capsel_extra` | `capsel_extra.json.initial_score_variants` | N0−W0: \(c=1\), \(-0.00043\); \(c=5\), \(-0.00246\) deployment | Descriptive, reported in Supp. S8. 【canonical/capsel_extra.json — `initial_score_variants`】【supplement: “Other caps, other controls and the round budget”】 |
| Santander / LightGBM sqrt same-start diagnostic | sqrt-weighted default-start and margin-0 arm versus N/N0 | \(c=2,T=60\) | full data | `weighted_sqrt_mds2`, `weighted_sqrt_bfa0_mds2` | `capsel_extra.json` | N−sqrt-W \(+0.00166\); N0−sqrt-margin-0 \(-0.00358\) deployment | Descriptive. Margin 0 is **not** the \(\sqrt r\)-weighted prior. 【canonical/capsel_extra.json — `lgbm_sqrt_c2`】【supplement: “Other caps…”】 |
| Santander / LightGBM long-budget pair | W, N, weight \(r\), default start | \(c=2,T=300,600\) | full data | `outputs_rounds_t300`, `outputs_rounds_t600` | `capsel_extra.json.round_budget` | Twin gap \(+0.0008\) at \(T=300\), \(+0.0021\) at \(T=600\), both inside 0.005 | Descriptive, reported. 【canonical/capsel_extra.json — `round_budget`】【numbers.tex: `RoundsTThreeZeroZeroGap`, `RoundsTSixZeroZeroGap`】 |
| Santander / XGBoost released pair and cap sweep | W, N; explicit shared prevalence base margin | uncapped and \(c=.3,.7,1,2,5\), \(T=60\) | full data | `train_matched_pair_xgb.py` | ladder, deploy, bootstrap, what-if, tie, cap sweep | At \(c=2\), deployment gap \(+0.01495\); test-split \(+0.01408\) | Original descriptive sweep; T6-selected-cap reference registered before the new twin value. 【code/santander_train/train_matched_pair_xgb.py — “Design choices”】【canonical/santander_xgb_capsel_draws.json — `full_data_reference`】【deviations C32, C36】 |
| Santander / XGBoost PREREG_v2 draws | W, N at shared default start | primary \(c=2,T=60\); five-cap grid trained | five 90% draws | XGB `CAPSEL_CONFIGS` | `santander_xgb_capsel_draws.json`, draw slippage, secondary metrics | R1; deployment gaps \(0.01504\)–\(0.01762\), median \(0.01537\) | Registered. 【PREREG_v2_capsel §§2–5】【canonical/santander_xgb_capsel_draws.json — `summary_A`】【deviations C43(a)】 |
| Santander / XGBoost W0/N0 | automatic weighted intercept W0; automatic unweighted intercept N0 | uncapped and \(c=2,T=60\) configured; only \(c=2\) N0 comparison evidenced as scored | full data | XGB `CAPSEL_CONFIGS`, `outputs_capsel_extra_xgb` | `capsel_extra.json` and start-control blocks | At \(c=2\), N0−W0 \(+0.00336\) deployment and \(+0.00024\) test-split | Descriptive except registered W0 contrasts against N. 【code/santander_train/train_matched_pair_xgb.py — `CAPSEL_CONFIGS`】【canonical/capsel_extra.json — `xgb_c2`】【numbers.tex: `StartXgbShared`】 |
| Santander / XGBoost library-default pair | W/N with \(r\), shared prior start; `reg_lambda=1`, `min_child_weight=1` | uncapped, \(T=60\) | full data | `outputs_matched_pair_xgb_default` | `santander_xgb_default_summary.json` | Reading D: saturation/slippage robust to library defaults | PREREG_v1 descriptive. 【PREREG_v1 §2】【code/xgb_default.py — docstring】【deviations C26】 |
| Santander / LightGBM older baseline | unweighted historical baseline, not a matched twin | uncapped, \(T=100\), subsampling and per-label seeds | full data | historical `train_lightgbm_baseline.py` described in trainer docstring | ladder contains `Nh_lgbm_unweighted_100` | Used only as a historical comparator, not as the matched N | Descriptive. 【code/santander_train/train_matched_pair.py — opening docstring】【artifacts canonical list: `santander_ladder.json`】 |
| Santander / MLP | weighted/unweighted shared-trunk pairs; released and prior-initialized variants | not tree-capped | full data; seed replications exist | MLP directories and `mlp_prior_select.py`, `mlp_seeds.py` | MLP ladder/metrics/what-if/seed files | Prior-initialized Santander MLP was supplement-only and initially omitted; MLP pairs were not run from the weighted prior in the later booster sense | T1 registered where applicable; other MLP diagnostics descriptive. 【code/mlp_prior_select.py — docstring】【code/mlp_seeds.py — docstring】【deviations C23, C41(h)】 |
| Instacart / LightGBM released pair and cap sweep | W/N, weight \(r\), default start | uncapped and \(c=.3,.7,1,2,5\), \(T=60\) | full data | Instacart trainer `CONFIGS` | ladder, deploy, metrics, cap sweep, twin bootstrap | Uncapped deployment gap \(+0.0294\); selected \(c=5\) deployment gap \(+0.03889\) | Descriptive original sweep; cap selection T6 registered. 【code/instacart_train/train_matched_pair.py — `CONFIGS`】【numbers.tex: `StartTwinGapUncIcPoint`, `StartTwinGapFiveIcPoint`】 |
| Instacart / LightGBM PREREG_v2 replication | W/N | \(c=5,T=60\) | five 90% draws | `weighted_mds5_sub*`, `unweighted_mds5_sub*` | `instacart_capsel_draws.json` | R1; deployment gaps \(0.03903\)–\(0.03952\), median \(0.03924\) | Registered. 【PREREG_v2_capsel §§2–5】【canonical/instacart_capsel_draws.json — `summary_A`】【deviations C43(a)】 |
| Instacart / LightGBM W0 full-data controls | W0 versus default-start N and W | uncapped and \(c=5,T=60\) | full data | Instacart `CAPSEL_CONFIGS` | `instacart_start_control*.json` | Uncapped N−W0 \(-0.0253\); at \(c=5\), N−W0 \(+0.0163\) | Dated, descriptive, explicitly not the registered Santander control. 【canonical/instacart_start_control.json】【canonical/instacart_start_control_c5.json】【deviations C40(c), C41(a)】 |
| Instacart / LightGBM long curve | W/N, default start | trained to \(T=600\), predictions at 200/400/600 | full data | `weighted_t600`, `unweighted_t600`; output checkpoint directories | tuned curve, T200 ladder/bootstrap/tie/what-if | Exact \(T^\*\) value is not embedded, but the scored family exists | Earlier registered E7/Tuned pair; already present before PREREG_v4. 【code/instacart_train/train_matched_pair.py — “Tuned pair”】【code/tuned_curve.py — docstring】【artifacts canonical list】 |
| Instacart / MLP | weighted/unweighted, released and prior-initialized | full all-product 49,688-label evaluation and top-4,000 variants | full data; seed runs | MLP directories | ladder, metrics, all-product ladder, prior select, seeds, what-if | T1 prior-initialized learning-rate choice and decision; exact key scores not supplied here | Registered where T1 applies; otherwise descriptive. 【code/chunked.py — docstring】【code/mlp_prior_select.py — docstring】【artifacts canonical list】 |
| Eleven MULAN datasets / five learners | \(w=1\), \(w=r\), \(w=\sqrt r\), plus other dose-response schemes whose names are not enumerated here | uncapped | earlier fixed splits, single runs | `mulan_dose.py`, `learners.py` | `mulan_dose_response.json`, `mulan_twin_decision.json` | For \(r\): 55 calibrated cells: twin ahead beyond 0.005 in 20, weighted ahead beyond 0.005 in 8, 27 within margin; max leads \(+0.0591\) and \(-0.0262\) | Descriptive, not registered. 【code/mulan_dose.py — docstring】【canonical/mulan_twin_decision.json】 |
| MULAN sqrt dose cells | \(w=\sqrt r\) | uncapped | 55 learner cells | earlier dose-response runs | existing result aggregation | 6/55 cost more than 0.05; 0 collapse below half the unweighted raw score | Descriptive. 【deviations C31】【numbers.tex: `nMulanSqrtCostCells`, `nMulanSqrtCollapseCells`】 |
| Capped MULAN boosters | named `lgbm_default_mds2`, `lgbm_strong_mds2`, `xgb_mds2` | \(c=2\) | none | only defined in `learners.py` | none | No paper cell | **Never trained.** 【deviations C37, second correction】 |
| G1a non-separable repair | S raw/iso/stacker/sepLR; N iso/stacker | no retraining of base pair; one calibration/evaluation split | Santander primary; Instacart secondary | PREREG_v1 | `*_nonseparable_repair.json` | Santander “supported”; Instacart equivalent is recorded in deviations | Confirmatory for Santander; secondary/exploratory as governed. 【PREREG_v1 §3】【code/nonseparable_repair.py — docstring】【deviations C14, C19, C24】 |
| G3a tail utility | calibrated W versus reranked calibrated N across \(\alpha\) | uncapped | one test split; bootstrap | PREREG_v1 | `santander_tail_utility.json` | Registered outcome “indeterminate”; Instacart secondary not run | Confirmatory Santander. 【PREREG_v1 §4】【deviations C25, C41(e)】 |
| R-POP | W, INV, N, W0 raw ranked lists | Santander \(c=2\), Instacart \(c=5\), \(T=60\) | full data, one measurement each | PREREG_v3 | `artifacts/results/regpop` | Santander P1; Instacart case A out-of-domain | Registered measurement, although main-text placement deviated. 【PREREG_v3_rpop §§3–8】【deviations C44】 |
| IR normalization | raw arms plus min–max, sum and z-score transforms | released uncapped pairs; capped W also tested | fixed 30/70 split | no new training | `*_ir_normalization.json` | Best label-free normalization: Santander 0.521, Instacart 0.035 versus isotonic 0.784/0.225 | Descriptive, report decision made before scoring. 【code/ir_normalization.py — docstring】【deviations C42(h), C42(i)】 |
| PREREG_v4 factorial | W, W0, N, weight \(r\) | six caps; LightGBM \(T=60…600\), XGB \(T=60…300\) | full fit plus five 50% draws | Santander LGBM/XGB and corel5k, bibtex, corel16k, enron | four benchmark analyses are known to have been opened; other results are sealed/not supplied | No numeric factorial outcomes may be stated from the embedded evidence | Registered; still training/sealed in the supplied context. 【PREREG_v4 §§2–8】【PREREG_v6 §0(ii)】【Context】 |
| PREREG_v5 bookmarks | W, W0, N, \(r\) | six caps, \(T=60…600\) | full plus five 50% draws | `mulan_factorial.py`; 108 configs planned | one config, `fx_w_c0.3_full`, completed before the first queue failed; no analysis evidenced | No value available | Registered, training. 【PREREG_v5 §§2,8】【deviations C52(2)】 |
| PREREG_v5 Instacart | W versus existing N | uncapped, \(T=60\) | five 50% draws | five `fx_w_cinf_h*` configs | not supplied | Would add default-start fixed-cell stability | Registered, queued. 【PREREG_v5 §2(b)】【code/instacart_train/train_matched_pair.py — `FACTORIAL_V5_CONFIGS`】 |
| PREREG_v6(a) | Wh/W0h=\(\sqrt r\) against existing N | six caps, LightGBM \(T=60…600\) | full plus five 50% draws, five settings | Santander plus four benchmarks, 360 configs | none supplied | No result available | Registered, queued/training. 【PREREG_v6 §§2(a),8】【code/mulan_factorial.py — PREREG_v6 docstring】 |
| PREREG_v6(b) | W0 versus N0, both margin 0, weight only in W0 | uncapped, \(T=60\) | Instacart five 50% draws | five `fx_n0_cinf_h*`; W0 reused | none supplied | No result available | Registered, queued. 【PREREG_v6 §2(b)】【code/instacart_train/train_matched_pair.py — `FACTORIAL_V6_CONFIGS`】 |
| Draft PREREG_v7 E3 | W0 versus N0 | \(c=2,5,\infty\), checkpoints to 600 | full plus five 50% draws, Santander and four benchmarks | draft only | none | No result | Not registered; proposal only. 【DRAFT PREREG_v7 §§2–8】 |
| Synthetic/leaf checks | simulated weight exponents and LightGBM leaf saturation | synthetic ranges | simulation draws | `synthetic_check.py`, `leaf_check.py` | `synthetic_check.json`, `leaf_check.json` | Mechanism checks, not evidence on a real-data arm | Descriptive/theory validation. 【code/synthetic_check.py — docstring】【code/leaf_check.py — docstring】 |

## A.3 Derived scoring and uncertainty families

These do not represent distinct trained arms but are distinct experiment/analysis families:

- Ladder, deployment calibration, bootstraps, calibration-size sweeps, tie attribution, margins, what-if decompositions, dead-label counts and within-label AUC are computed from fixed arrays by `run_experiment.py`. 【code/run_experiment.py — “Parts”】
- Cap selection uses validation raw MAP@7; twin comparisons use separately calibrated same-cap arms. 【code/cap_select.py — docstring】
- Capped twin row bootstraps and Santander customer-cluster bootstraps hold trained models fixed. 【code/twins_bootstrap.py — docstring】【code/twins_bootstrap_customer.py — docstring】
- Slippage intervals likewise resample evaluation units only; they do not measure training variation. 【code/slippage_bootstrap.py — docstring】
- Per-draw slippage and secondary top-K metrics are descriptive analyses fixed before the PREREG_v2 freeze. 【code/capsel_draw_slippage.py — docstring】【code/capsel_secondary_metrics.py — docstring】
- Repeated computations on workstation B are reproducibility checks, not independent training draws. 【deviations C40(b), C43(a)】

## A.4 Every evidenced W0 and N0 run

### W0

1. Santander LightGBM, uncapped and \(c=2\), full data; registered W0 contrasts against N, descriptive decomposition. 【PREREG_v2 §5】【canonical/capsel_extra.json — `start_control_full`】
2. Santander LightGBM \(c=2\), five 90% draws; scored against N, R3, deployment N−W0 about \(0.0032\)–\(0.0042\). 【canonical/santander_lgbm_capsel_draws.json — `W0`】【numbers.tex: `CapselSlgbmWzeroMin/Max/Category`】
3. Santander LightGBM \(c=1,5\), full data; scored in the same-start variants. 【canonical/capsel_extra.json — `initial_score_variants`】
4. Santander XGBoost uncapped and \(c=2\), full data; W0 contrasts against N scored, with N0 comparison evidenced at \(c=2\). 【code/capsel_extra.py — `start_control_full` blocks】【numbers.tex: XGB W0 macros】
5. Instacart LightGBM uncapped and \(c=5\), full data; descriptive. 【canonical/instacart_start_control.json】【canonical/instacart_start_control_c5.json】
6. PREREG_v4 factorial W0: six caps, full and five 50% draws, Santander, four benchmarks, and Instacart’s uncapped fixed cell. 【PREREG_v4 §2】
7. PREREG_v5 bookmarks W0: six caps, full and five 50% draws. 【PREREG_v5 §2(a)】
8. PREREG_v6 Instacart reuses PREREG_v4 W0 for comparison with new N0. 【PREREG_v6 §2(b)】

### N0

1. Santander LightGBM \(c=2\), full data: scored; N0−W0 \(-0.00233\) deployment. 【canonical/capsel_extra.json — `initial_score_2x2`】
2. Santander LightGBM \(c=1,5\), full data: scored; \(-0.00043\), \(-0.00246\) deployment. 【canonical/capsel_extra.json — `initial_score_variants`】
3. Santander LightGBM uncapped, full data: directory/configuration exists, but no embedded result block scores N0−W0. 【output directories: `outputs_capsel_extra/unweighted_bfa0`】【code/capsel_extra.py — scored blocks】
4. Santander LightGBM \(c=2\), five 90% draws: prediction directories exist, but `capsel_draws.py` reads W0 against N, not N0; therefore these are trained but unscored in the supplied record. 【output directories: `unweighted_bfa0_mds2_sub0…4`】【code/capsel_draws.py — W0 block】
5. Santander XGBoost \(c=2\), full data: scored; N0−W0 \(+0.00336\) deployment. 【canonical/capsel_extra.json — `xgb_c2`】
6. Santander XGBoost uncapped: N0 directory exists, but no N0−W0 uncapped score is evidenced. 【output directories: `outputs_capsel_extra_xgb/unweighted_bfa0`】【code/capsel_extra.py — variants】
7. Instacart N0: no past N0 is evidenced; five 50% runs are registered in PREREG_v6 but not yet supplied. 【PREREG_v6 §0(iv), §2(b)】
8. Draft v7 proposes N0 on Santander and four benchmarks at \(c=2,5,\infty\). 【DRAFT PREREG_v7 §2】

## A.5 Every sqrt(r) or other non-\(r\) weight run

- Santander uncapped `weighted_sqrt`, including the C34 double retrain: raw MAP@7 \(0.6880\) versus released \(0.6881\); exact-1 share \(0.307\%\) versus \(0.282\%\). 【deviations C34】
- Santander \(c=2\) sqrt default-start and margin-0 variants: calibrated N−W \(+0.00166\), N0−W0 \(-0.00358\). The margin-0 arm is not the true \(\sqrt r\)-weighted-prior arm. 【canonical/capsel_extra.json — `lgbm_sqrt_c2`】【supplement: “Other caps…”】
- The `weighted_sqrt` retrain also resides in `outputs_capsel_draws`, but it is a full-data arm, not five draw-specific sqrt arms. 【deviations C37 correction】【output directories】
- MULAN sqrt cells: 55 earlier uncapped learner cells; six cost more than 0.05, none fell below half the \(w=1\) raw score. 【deviations C31】【numbers.tex】
- Santander `weighted_10r`, a \(10r\) arm, and `weighted_common`, a common weight equal to the exponential of the median log-\(r\), are configured and scored in the ladder/deployment families. 【code/santander_train/train_matched_pair.py — `CONFIGS` and run metadata】
- Instacart `weighted_common` is configured and has `instacart_common_ladder.json`. 【code/instacart_train/train_matched_pair.py — `CONFIGS`】【artifacts canonical list】
- PREREG_v6 Wh/W0h is the first true factorial use of \(\sqrt r\) and the first arm started at the actual \(\sqrt r\)-weighted prior; no results are supplied. 【PREREG_v6 §§0(iv),2(a)】
- Synthetic weight exponents and multipliers are mechanism simulations, not real-data arms. 【code/synthetic_check.py — docstring】

## A.6 Every run with \(T>60\)

- Historical Santander unweighted LightGBM baseline: \(T=100\). 【code/santander_train/train_matched_pair.py — opening docstring】
- Instacart W/N tuned pair: trained to 600 with predictions at 200, 400 and 600. 【code/instacart_train/train_matched_pair.py — “Tuned pair”】
- Santander LightGBM W/N at \(c=2\): \(T=300\) and \(600\), scored and reported. 【canonical/capsel_extra.json — `round_budget`】
- PREREG_v4 LightGBM factorial: checkpoints 60–600; XGBoost 60–300. 【PREREG_v4 §2】
- PREREG_v5 bookmarks: checkpoints 60–600. 【PREREG_v5 §2(a)】
- PREREG_v6 Wh/W0h: checkpoints 60–600. 【PREREG_v6 §2(a)】
- Draft v7 N0: checkpoints 60–600. 【DRAFT PREREG_v7 §2】

## A.7 Every repeated-draw or repeated-training family

- Santander P4: six 90% row draws. 【PREREG_v1 §5】
- Santander/Instacart seed files and MLP seed files: three-run stability families where evidenced by their scripts/results. 【code/mlp_seeds.py — docstring】【artifacts canonical list】
- PREREG_v2: five 90% draws in each of Santander LightGBM, Santander XGBoost and Instacart. 【PREREG_v2 §4】
- PREREG_v4/v5/v6: five 50% draws plus a full fit. 【PREREG_v4 §2】【PREREG_v5 §2】【PREREG_v6 §2】
- Santander PREREG_v2 workstation-B duplicates are byte-identical reproducibility computations, not additional statistical draws. 【deviations C40(b), C43(a)】
- Bootstrap resamples are uncertainty calculations with fixed models and must not be described as training replications. 【PREREG_v2 §8】【code/slippage_bootstrap.py — docstring】

## A.8 Trained but never scored

1. Santander LightGBM N0 uncapped. Its directory exists, but `capsel_extra.json` contains no uncapped N0−W0 block. 【output directories】【code/capsel_extra.py — scored block definitions】
2. Santander XGBoost N0 uncapped. The directory exists, but only the \(c=2\) same-start variant is evidenced as scored. 【output directories】【canonical/capsel_extra.json — `initial_score_variants`】
3. Santander LightGBM N0 at \(c=2\) on five 90% draws. All directories exist, while `capsel_draws.py` scores W0 against default-start N, not N0. 【output directories】【code/capsel_draws.py — `per_w0` construction】
4. Bookmarks `fx_w_c0.3_full`: training completed before the queue failure; no single-configuration analysis is evidenced. 【deviations C52(2)】
5. Any currently completed but still sealed PREREG_v4-v6 configurations outside the four analysed benchmarks cannot be individually identified from the embedded record and therefore cannot be asserted as scored. 【Context】【PREREG_v6 §0(v)–(vi)】

## A.9 Scored but not reported in the ECIR paper

- The four PREREG_v4 benchmark analyses were opened before C48–C51 and PREREG_v6, but their results are sealed and absent from the supplied paper excerpts. Their numeric values therefore cannot be audited or quoted. 【PREREG_v6 §0(ii)】【Context】
- Apart from those sealed factorial results, the evidence explicitly says the listed canonical result files are already reported in the paper build. I therefore find no other defensible scored-but-unreported numerical family. 【“artifacts/results/canonical: files and top-level keys (all already reported in the paper’s build)”】
- N0 draw arrays and the uncapped N0 arrays are not counterexamples: they are trained but not shown to have been scored. 【A.8 evidence above】

# B. Misstatements and omissions

## B.1 PREREG_v4 section 0

1. **It omits the pre-existing Instacart \(T>60\) pair.** Section 0(iv) says nothing was known at \(T>60\) except Santander’s \(T=300/600\) runs, but Instacart had already been trained to 600 and scored at checkpoints 200/400/600. 【PREREG_v4 §0(iv)】【code/instacart_train/train_matched_pair.py — “Tuned pair”】【artifacts canonical list: `instacart_tuned_curve.json`, `instacart_t200_*`】
2. **Its “disclosed in full” summary under-discloses the existing start 2×2.** It names W0’s uncapped lead and Santander’s \(T=300/600\) pair, but omits known Santander N0 comparisons at \(c=1,2,5\), the sqrt same-start control, and XGBoost’s \(c=2\) W0/N0 comparison. 【PREREG_v4 §0(i)】【canonical/capsel_extra.json — `initial_score_2x2`, `initial_score_variants`】
3. **It omits the trained but unscored Santander N0 draw arms.** Those five 90% N0 directories already existed and bear directly on Q2’s start interpretation. 【PREREG_v4 §0】【output directories: `unweighted_bfa0_mds2_sub0…4`】【deviations C37】
4. **Section 8’s LightGBM thread statement is false.** It says Santander LightGBM was held to 20 threads; LightGBM actually used 24 physical cores while metadata recorded `OMP_NUM_THREADS=20`. 【PREREG_v4 §8】【deviations C52(1)】

## B.2 PREREG_v5 section 0

1. PREREG_v5 inherits “everything PREREG_v4 section 0 lists,” so it inherits the omissions above rather than curing them. 【PREREG_v5 §0(i)】
2. Its Instacart disclosure gives the default-start full-data gap but does not state the already known W0 outcomes: uncapped W0 led N by \(0.0253\), while at \(c=5\) N led W0 by \(0.0163\). Those are central prior information for the planned W and W0 fixed-cell comparisons. 【PREREG_v5 §0(v)】【canonical/instacart_start_control.json】【canonical/instacart_start_control_c5.json】
3. The execution statement “eight parallel single-thread jobs” is not what happened after the first failure: six independent processes were used, and each LightGBM used 24 threads except the already completed `fx_w_c0.3_full`. 【PREREG_v5 §8】【deviations C52(2)–(3)】

## B.3 PREREG_v6 section 0

1. **“weighted_sqrt in PREREG_v2’s draw directories” is misleading.** The directory contains a full-data `weighted_sqrt` retrain, not five sqrt draw arms. 【PREREG_v6 §0(iv)】【deviations C37 correction】【output directories】
2. Section 0(iv) mentions N0 at \(c=2\) and its five 90% arrays but omits the already scored N0 comparisons at \(c=1\) and \(c=5\), the trained uncapped N0 arm, and the XGBoost N0 arms. 【PREREG_v6 §0(iv)】【canonical/capsel_extra.json — `initial_score_variants`】【output directories】
3. It does not distinguish “trained” from “scored” for the five Santander N0 draws. No supplied analysis reads N0 on those draws. 【PREREG_v6 §0(iv)】【code/capsel_draws.py — W0 analysis】
4. Its Santander execution inherits the actual 24-thread LightGBM behavior, not PREREG_v4’s written 20-thread behavior; C52 acknowledges this, so the plan and execution record must remain explicitly reconciled. 【PREREG_v6 §8】【deviations C52(1)】

## B.4 Draft PREREG_v7

1. **Confirmed omission from §0:** Santander N0 already exists uncapped, at \(c=1\), and at \(c=5\); §0 mentions only \(c=2\) full data and five \(c=2\) draws. 【DRAFT PREREG_v7 §0(iii)】【output directories】【canonical/capsel_extra.json — `initial_score_variants`】
2. **“Values in the supplement’s start-control paragraph” is false for the five N0 draws.** That paragraph reports N−W0 per-draw results, not N0−W0, and `capsel_draws.py` never reads the N0 draw directories. 【DRAFT PREREG_v7 §0(iii)】【supplement: “The initial score…”】【code/capsel_draws.py — W0 block】
3. **The opening claim conflicts with §0(ii).** It says the plan is filed before any PREREG_v4-v6 Santander, bookmarks or Instacart result is opened, but §0(ii) admits four PREREG_v4 benchmark results had been opened. The narrower true statement is “before any Santander, bookmarks or Instacart factorial result,” excluding those four benchmarks. 【DRAFT PREREG_v7 opening】【DRAFT PREREG_v7 §0(ii)】
4. **“Before any configuration listed here has been trained” is too broad.** A full-data N0 \(c=2,T=60\) configuration and five N0 \(c=2,T=60\), 90%-draw configurations already exist; the genuinely new configurations are the 50% draws, longer checkpoints and benchmark arms. 【DRAFT PREREG_v7 opening, §2】【output directories】【canonical/capsel_extra.json】
5. It cites “deviations C45–C55,” but C55 is explicitly still a draft and not registered. 【DRAFT PREREG_v7 §0(i)】【DRAFT deviation C55 title】
6. It says W0 is re-selected among \(c=2,5,\infty\), which is a different candidate set from PREREG_v4’s registered six-cap selection. That is permissible as a new comparison, but the draft should say plainly that it is not the same W0 \(B^\*\) estimand as PREREG_v4. 【DRAFT PREREG_v7 §§2–3】【PREREG_v4 §§2–5】

## B.5 C37 and C39

1. C37 says N0 arms were “added … and reported,” including five draws. The five N0 draw arrays were added, but no embedded analysis scores them; “reported” overstates the record. 【deviations C37(a)】【code/capsel_draws.py】【output directories】
2. C37’s correction lists W0 at \(c=1,5\) and two sqrt arms in `outputs_capsel_extra` but still omits N0 uncapped and N0 at \(c=1,5\), all visible in that directory. 【deviations C37, second correction】【output directories】
3. C39 says C37 was corrected, but the foregoing directory omissions remain. 【deviations C39】【output directories】
4. C39’s historical body correction—same-start comparisons were once described as reversing under test split—is valid: the supplied \(c=1,2,5\) same-start values all favor W0 under both protocols, although \(c=2,5\) exceed the 0.005 margin only on the test split. 【deviations C39】【canonical/capsel_extra.json】

## B.6 C41

1. C41(a) originally compared the Instacart \(c=5\) deployment W0 gap with “0.036 at the default start.” The deployment default-start value is \(0.0389\); \(0.0363\) is the test-split value. C41(k) later records the correction. 【deviations C41(a), C41(k)】【canonical/instacart_start_control_c5.json】
2. C41’s start conclusions must not be read causally. C41(i) correctly withdraws “the cause is the start, not the weight,” because each setting is a single full-data intervention and Instacart retains a capped shortfall under W0. Any surviving causal wording elsewhere would contradict C41(i). 【deviations C41(i)】
3. The statement that “the same-start comparison” completes the mechanism only holds for scored full-data cells. The five Santander N0 draws were not analysed, so repeated-draw evidence still compares W0 with default-start N, not with N0. 【deviations C41】【canonical/santander_lgbm_capsel_draws.json — `W0`】【code/capsel_draws.py】

## B.7 Draft C55

1. It calls itself “filed,” but the supplied heading says “DRAFT deviation C55 (not registered).” Until committed, it cannot govern reporting. 【DRAFT deviation C55 title and row text】
2. Its statement that the body table prints “W0 against N0 when analysed” is prospective for Instacart PREREG_v6 and draft-v7 settings, not a description of currently available results. 【DRAFT C55(1)】【PREREG_v6 §2(b)】【DRAFT PREREG_v7】
3. It should distinguish the already scored full-data Santander N0 controls from the unscored N0 draw arrays; otherwise “the N0 sentences” can be read as covering evidence that does not yet exist. 【DRAFT C55(2)】【A.4 above】

# C. Novelty and recommendation for queued or planned runs

## C.1 PREREG_v4 remaining Santander XGBoost runs — **KEEP**

**Already known.** At fixed \(c=2,T=60\), five 90% draws give R1 with deployment gaps \(0.0150\)–\(0.0176\); full-data cap sweeps and W0/N0 \(c=2\) controls also exist. 【canonical/santander_xgb_capsel_draws.json】【canonical/capsel_extra.json — `xgb_c2`】

**Actually new.** Five 50% draws, own-arm cap selection, budget selection through \(T=300\), and W/W0/N comparisons at B60 and \(B^\*\). This directly tests whether tuning the cap and training budget removes the fixed-\(T=60\) XGBoost cost. 【PREREG_v4 §§1–5,8】

**Could it change a verdict or claim?** Yes. It supplies one of the seven registered factorial settings, can change the registered budget/start grouping and keep-weight verdict, and is the only independently implemented booster in the factorial. 【PREREG_v4 §6】【deviations C46, C49–C53】

**Recommendation.** KEEP. The existing \(T=60\) result does not answer the budget-selection question.

## C.2 PREREG_v5 bookmarks — **KEEP**

**Already known.** No previous bookmarks model existed; only its file shape was inspected. 【PREREG_v5 §0(iv)】

**Actually new.** A large-test benchmark intended to make the registered 0.005 margin and R3 category reachable, with full W/W0/N cap-and-budget selection and five 50% draws. 【PREREG_v5 §§1–5】

**Could it change a verdict or claim?** Yes. It expands the factorial to seven settings and can change the grouped budget/start sentence and keep-weight verdict. 【PREREG_v5 §6】【deviations C49–C53】

**Recommendation.** KEEP. This addresses a concrete inferential weakness of the four small benchmarks rather than merely adding another dataset.

## C.3 PREREG_v5 Instacart W, default start, 60 trees, five 50% draws — **KEEP**

**Already known.** Full-data uncapped W trails N by \(0.0294\) after deployment calibration; at selected \(c=5\), the five 90% PREREG_v2 draws give R1 with gaps around \(0.039\). 【numbers.tex: `StartTwinGapUncIcPoint`】【canonical/instacart_capsel_draws.json】

**Actually new.** Stability of the **uncapped default-start** cell on the same five 50% masks already used for W0 and N. It completes the two-start comparison on identical draws. 【PREREG_v5 §2(b)】

**Could it change a verdict or claim?** Yes. It determines Instacart’s default-start category and the default-start keep-weight clause, while PREREG_v6’s N0 determines the same-start interpretation. 【PREREG_v5 §6】【deviations C51(2), C53】

**Recommendation.** KEEP. It is only five new arms and closes a real design asymmetry.

## C.4 PREREG_v6(a) Wh/W0h on Santander and four benchmarks — **SHRINK**

**Already known.**

- Santander sqrt uncapped: raw MAP@7 \(0.688\), calibrated gap \(0.013\). 【numbers.tex】
- Santander \(c=2,T=60\): default-start sqrt gap \(+0.0017\); margin-0 sqrt arm gap \(-0.0036\), although margin 0 is not the true sqrt-weighted prior. 【canonical/capsel_extra.json】【supplement: “Other caps…”】
- Across 55 earlier MULAN cells, six sqrt cells cost more than 0.05 and none collapsed below half the unweighted raw score. 【deviations C31】

**Actually new.** The actual \(\sqrt r\)-weighted prior, five 50% draws, separately tuned caps and budgets, and the registered two-utility keep rule. 【PREREG_v6 §§1–5】

**Could it change a verdict or claim?** It cannot alter the registered verdict for weight \(r\); it can only add a separate milder-weight verdict and modify the “single weight” limitation. 【PREREG_v6 §§6–7】

**Recommendation.** SHRINK while preserving the primary estimand:

- For each setting, train the 12 full-data Wh/W0h cap grids needed for B60/\(B^\*\) selection.
- Then train the five draws only at each arm’s selected B60 and \(B^\*\) cells, deduplicating coincident cells.
- Do not train every draw at all six caps, because selection is defined from full-data validation fits, not draw-specific grids. 【PREREG_v6 §§2–5】

This reduces the planned 72 configurations per setting without losing a primary comparison. Because PREREG_v6 is registered, the reduction must be recorded as a deviation before the affected analysis.

## C.5 PREREG_v6(b) Instacart N0 — **KEEP**

**Already known.** W0 uncapped leads default-start N by \(0.0253\), but at \(c=5\) N leads W0 by \(0.0163\). Neither comparison isolates weight because the arms start differently. 【canonical/instacart_start_control.json】【canonical/instacart_start_control_c5.json】

**Actually new.** N0 on the same five 50% draws and the same margin-0 start as W0. This is the first Instacart same-start weight-only comparison. 【PREREG_v6 §§1,2(b)】

**Could it change a verdict or claim?** It does not revise the W0-versus-N keep verdict, but it can materially change the start interpretation and the sentence about whether the weight pays once both arms start at the weighted prior. 【PREREG_v6 §6(b)–(c)】【deviations C54】

**Recommendation.** KEEP. Five configurations resolve the principal confound identified by the review panel.

## C.6 Draft PREREG_v7 E3 — **SHRINK substantially**

**Already known on Santander.**

- Full-data same-start N0−W0 has already been scored at \(c=1,2,5\): approximately \(-0.0004,-0.0023,-0.0025\) deployment. 【canonical/capsel_extra.json】
- N0 exists uncapped and on five \(c=2\) 90% draws, although those arrays have not been scored. 【output directories】【code/capsel_draws.py】
- XGBoost supplies a learner change at \(c=2\), with N0−W0 \(+0.0034\) deployment. 【canonical/capsel_extra.json — `xgb_c2`】

**Already known on benchmarks.** W0 and N scores/categories are known for the four PREREG_v4 benchmarks, but N0 has not been trained. 【PREREG_v6 §0(ii)】【DRAFT PREREG_v7 §0(ii)】

**Actually new.**

- Four-benchmark same-start N0 comparisons.
- Fifty-percent-draw stability.
- Budget selection up to 600.
- A distinct W0-versus-N0 keep display. 【DRAFT PREREG_v7 §§2–6】

**Could it change a registered verdict or claim?** It cannot change PREREG_v4-v6’s registered categories or the existing keep decision against N. It would add a second verdict against N0 and could weaken or strengthen the narrative that start is a major boundary condition. 【DRAFT PREREG_v7 §7】

**Recommendation.**

- **Cancel the new Santander training.** First score the already trained uncapped N0 and the five \(c=2\) N0 draws; the full-data \(c=1,2,5\) grid already covers the stated cap question.
- **Keep only the four benchmark N0 extension**, using full-data \(c=2,5,\infty\) fits for selection and draw fits only at selected B60/\(B^\*\) cells.
- Correct §0 before registration: disclose Santander N0 uncapped/\(c=1/5\), distinguish trained from scored, and remove the false claim that N0-draw values are already in the supplement.

Because v7 is only a draft, this shrinkage needs no cancellation deviation. If it is first registered in its present form and then reduced, the reduction must be recorded as a deviation.

# D. Useful unreported results

## D.1 Strict answer

No supplied numerical result can safely be labelled both **already scored** and **unreported in the ECIR build**, except the sealed four-benchmark factorial outcomes whose values are deliberately absent. The evidence explicitly says all listed canonical result files are already reported in the paper build. 【artifacts canonical inventory heading】【Context】

Accordingly, I cannot invent values for the sealed factorial results or relabel reported supplement values as unreported.

## D.2 Highest-value evidence to promote more visibly

These results are already reported, but they are the strongest existing evidence for the requested claims and deserve prominent synthesis rather than more training.

### Start rule

- Santander full-data same-start N0−W0:
  - \(c=1:\ -0.00043\)
  - \(c=2:\ -0.00233\)
  - \(c=5:\ -0.00246\)

  All are within the 0.005 deployment margin and favor W0; test-split values at \(c=2,5\) are about \(-0.00685,-0.00719\), showing protocol dependence. 【canonical/capsel_extra.json — `initial_score_2x2`, `initial_score_variants`】

- Santander W0 versus default-start N across five 90% draws is R3, with deployment gaps about \(+0.0032\)–\(+0.0042\). This is repeated-draw evidence for the W0 configuration, though not a same-start N0 comparison. 【canonical/santander_lgbm_capsel_draws.json — `W0`】【numbers.tex】

- Instacart provides the boundary: W0 leads N uncapped by \(0.0253\), but N leads W0 at \(c=5\) by \(0.0163\). 【canonical/instacart_start_control.json】【canonical/instacart_start_control_c5.json】

### Step budget

- At Santander \(c=2\), extending \(T\) from 60 to 300/600 reduces the deployment twin gap to \(+0.0008\) and \(+0.0021\), both inside the 0.005 margin. 【canonical/capsel_extra.json — `round_budget`】【numbers.tex】
- The pre-existing Instacart 200/400/600 curve should be explicitly acknowledged in the factorial prior-information record, even though its exact values are not embedded here. 【code/tuned_curve.py — docstring】【artifacts canonical list】

### Keep-weight decision

- The broadest already scored cross-dataset evidence is the 55-cell MULAN comparison: 20 twin wins beyond 0.005, eight weighted wins beyond 0.005, 27 within the margin; weighted wins occur on five datasets. This supports a configuration-level, utility-specific rule rather than a universal “never weight” claim. 【canonical/mulan_twin_decision.json】
- The three PREREG_v2 settings all returned R1 for W versus N at the selected fixed cap: Santander LightGBM, Santander XGBoost and Instacart. 【deviations C43(a)】【canonical capsel result files】

## D.3 The most useful next analysis is not new training

Score the already trained Santander N0 assets before launching draft v7:

1. N0−W0 on the five existing \(c=2\), 90% draws.
2. N0−W0 for the existing uncapped Santander LightGBM arm.
3. N0−W0 for the existing uncapped Santander XGBoost arm.

Those are currently trained-but-unscored, so they do not yet satisfy task D’s “already scored” condition, but they offer the highest information gain for the start-rule claim at essentially no training cost. 【output directories】【code/capsel_extra.py】【code/capsel_draws.py】