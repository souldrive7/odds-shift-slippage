# Independent inventory of class-weight experiments

**Audit date:** 2026-09-25 (JST)  
**Scope:** the ECIR 2027 class-weight paper and its MSc-thesis experiment tree.  
**Sign convention below:** a positive gap means *twin minus weighted arm* (the twin is better). Values are copied from already-reported JSON/TeX; no prediction array was opened and no new metric was computed.

## Audit boundary and confidence

This is a complete inventory of the arm families that can be established from the permitted `run_meta.json` files, source configurations, canonical result JSONs, registrations, deviation ledger, and ECIR TeX. It is **not** an enumeration of sealed result directories. The instructions prohibit opening, reading, or listing inside any path whose name contains `factorial`, except Python source and plans under `odds-shift-slippage/prereg`. Consequently:

- the exact per-configuration completion state and dates of sealed registered runs cannot be independently verified here;
- a sealed family is listed only when an allowed record establishes that it ran (for example, PREREG_v6 section 0 says the four benchmark results were opened; deviation C52 names one completed bookmarks configuration);
- `C:/dev/capsel_run_2026-09-24/PREREG_v7_factorial_DRAFT.md` was **not opened**, because its path contains `factorial` and it is outside the sole plan-file exception. Section 3 records this as an unavoidable audit gap;
- nothing under `G:/`, the two `capsel_run.../fx_*` directories, or the prohibited MSc output folders was accessed.

`run2` and `verifyB` directories are second computations of an existing family, not new arms. They are nevertheless noted in the table because they are evidence that the family was recomputed.

Abbreviations: **full** = all fit rows; **90%×k** = k independently masked 90% training-row draws; **50%×5** = registered half-sample draws h0–h4; **BFA** = `boost_from_average`; **dep.** = deployment calibration protocol; **TS** = test-split protocol.

## 1. Inventory by trained arm family

| output folder | dataset | learner | weight | start | cap | T | rows or draws | date (from run_meta) | config (file:line) | scored by | reported where | key value from a reported source | registered or descriptive |
|---|---|---|---|---|---:|---:|---|---|---|---|---|---|---|
| `santander_product_proxy/outputs_matched_pair/{weighted,unweighted}` | Santander | LightGBM | W=`r`; N=`1` | default | inf | 60 | full, 8,248,933 | 2026-09-07 | `train_matched_pair.py:60-63` | `santander_ladder.{S_lgbm_spw,N_lgbm_unweighted}` | ECIR main §3; Supp. repair ladder | calibrated TS: W 0.78391, N 0.81946; raw W 0.11725 | descriptive/released pair |
| `.../outputs_matched_pair/{weighted,unweighted}_mds{0.3,0.7,1,2,5}` | Santander | LightGBM | W=`r`; N=`1` | default | .3,.7,1,2,5 | 60 | full | W 2026-09-07/08; N 2026-09-11 | `train_matched_pair.py:64-69,85-91` | `santander_ladder`, `santander_capsweep`, twin JSONs | ECIR main §3; Supp. cap tables | c=2 dep. gap 0.01583 in the retrained pair | descriptive; cap selection later registered |
| `.../outputs_matched_pair/weighted_sqrt` (also recomputed in both cap-selection directories) | Santander | LightGBM | `sqrt(r)` | default | inf | 60 | full; two later recomputations | 2026-09-08; recomputed 09-17/18 | `train_matched_pair.py:70` | `santander_ladder.S_weighted_sqrt`, normalization JSONs | Supp. §S6/§S7, lines 272–274, 320–343 | raw 0.68806; calibrated TS 0.80643; exact-1 share 0.282% | descriptive; C31/C34 |
| `.../outputs_matched_pair/weighted_10r` | Santander | LightGBM | `10r` | default | inf | 60 | full | 2026-09-08 | `train_matched_pair.py:71` | `santander_ladder.S_weighted_10r`, normalization JSON | Supp. line 272 and line 322 note | raw 0.03581; calibrated TS 0.77197; exact-1 share 34.85% | descriptive |
| `.../outputs_matched_pair/weighted_common` plus `outputs_matched_pair_verifyB/...` | Santander | LightGBM | common 2598.827 | default | inf | 60 | full; computed twice | 2026-09-15 | `train_matched_pair.py:92-94` | `santander_common_ladder` | ECIR main §3, line 128 | raw 0.19967; calibrated TS 0.77088; exact-1 share 10.67% | registered T5/T5b; P2 itself withdrawn |
| `.../outputs_matched_pair/{weighted,unweighted}_sub{0..5}` | Santander | LightGBM | W=`r`; N=`1` | default | inf | 60 | six 90% draws; local run_meta for 0–2, canonical inputs also name 3–5 | 2026-09-08 for local 0–2 | `train_matched_pair.py:72-84` | `santander_seeds`, `santander_odds_share_draws` | ECIR Fig. 1 caption/main §3; PREREG_v1 P4 | six-draw slippage/share ranges are reported through paper macros | P4 partly registered; first three were prior information |
| `.../outputs_matched_pair_margin/{weighted,unweighted}` | Santander | LightGBM | W=`r`; N=`1` | default | inf | 60 | full, raw-margin output | 2026-09-12 | same base config; margin-output mode | `santander_margin` | Supp. “raw-margin arm” | canonical result exists and is cited in Supp. S1–S8 | descriptive |
| `.../outputs_capsel_draws{,_run2}/{weighted,unweighted}_mds{.3,.7,1,2,5}_sub{0..4}` plus full references | Santander | LightGBM | W=`r`; N=`1` | default | .3,.7,1,2,5 | 60 | five 90% draws per cap; full references; second computation | 2026-09-17–19 | `train_matched_pair.py:96-105` | `santander_lgbm_capsel_draws.{draws,experiment_B_and_own_cap}` | ECIR main §6; Supp. Table S-D; PREREG_v2 | at c=2 dep. gaps 0.01639–0.02424, median 0.02230, R1 | registered PREREG_v2 |
| `.../outputs_capsel_draws{,_run2}/weighted_bfa0{,_mds2,_mds2_sub0..4}` | Santander | LightGBM | W0=`r` | weighted prior (= margin 0) | inf,2 | 60 | full at inf/c2; five 90% c2 draws; second computation | 2026-09-17–18 | `train_matched_pair.py:101-103` | `capsel_extra.start_control_full`; `santander_lgbm_capsel_draws.W0` | ECIR main §3/§6; Supp. lines 278–282; PREREG_v2 §5 | N−W0 dep.: uncapped −0.00587; c2 draw median +0.00386, R3 | full contrast and c2 draws registered; diagnostics descriptive |
| `.../outputs_capsel_extra{,_run2}/unweighted_bfa0{,_mds2,_mds2_sub0..4}` | Santander | LightGBM | N0=`1` | 0 | inf,2 | 60 | full at inf/c2; five 90% c2 draws; second computation for inf/c2 | 2026-09-18 | `train_matched_pair.py:106-123` | c2: `capsel_extra.initial_score_2x2`; draws are trained but have no canonical aggregate; uncapped: **never** | Supp. line 282 reports c2 control; uncapped N0 not found | c2 dep. N0−W0 = −0.00233; uncapped: no score | descriptive C37 |
| `.../outputs_capsel_extra/{weighted,unweighted}_bfa0_mds{1,5}` | Santander | LightGBM | W0=`r`; N0=`1` | 0 | 1,5 | 60 | full | 2026-09-18 | `train_matched_pair.py:113-118` | `capsel_extra.initial_score_variants.{lgbm_c1,lgbm_c5}` | Supp. line 282 | dep. N0−W0: c1 −0.00043; c5 −0.00246 | descriptive C37 |
| `.../outputs_capsel_extra/weighted_sqrt{,_bfa0}_mds2` with N/N0 c2 controls | Santander | LightGBM | `sqrt(r)` | W: default; W0h-like arm: 0 (not its `sqrt(r)` weighted prior) | 2 | 60 | full | 2026-09-18 | `train_matched_pair.py:119-120` | `capsel_extra.initial_score_variants.lgbm_sqrt_c2` | Supp. line 282; PREREG_v6 §0(iv) | dep. N−W = +0.00166; N0−zero-start sqrt-W = −0.00358 | descriptive C37/C39 |
| `.../outputs_rounds_t300/{weighted,unweighted}_mds2` | Santander | LightGBM | W=`r`; N=`1` | default | 2 | 300 | full | 2026-09-18 | `capsel_extra.py:215-221` (training config inherited) | `capsel_extra.round_budget.300` | ECIR main line 155; Supp. line 282 | dep. gap +0.00080 | descriptive C37 |
| `.../outputs_rounds_t600/{weighted,unweighted}_mds2` | Santander | LightGBM | W=`r`; N=`1` | default | 2 | 600 | full | 2026-09-18 | `capsel_extra.py:215-221` | `capsel_extra.round_budget.600` | ECIR main line 155; Supp. line 282 | dep. gap +0.00207 | descriptive C37 |
| `.../outputs_matched_pair_xgb/{weighted,unweighted}` and cap variants | Santander | XGBoost | W=`r`; N=`1` | forced shared default | inf,.3,.7,1,2,5 (N twins at inf,.3,1,5 here) | 60 | full | 2026-09-12 | `train_matched_pair_xgb.py:49-75` | `santander_xgb_ladder`, `santander_xgb_capsweep`, twin JSONs | ECIR main §3; supplement XGB/cap tables | uncapped raw W 0.13349 vs N 0.80812; calibrated W 0.78357 vs N 0.82158 | descriptive/released pair |
| `.../outputs_matched_pair_xgb_clamped/...` | Santander | XGBoost | W=`r`; N=`1` | forced shared default | inf,.3,.7,1,2,5 | 60 | full duplicate implementation check | 2026-09-12 | `train_matched_pair_xgb.py:49-75` | **never** (no canonical input path contains `xgb_clamped`) | not reported | no reported metric | descriptive implementation check |
| `.../outputs_matched_pair_xgb_default/{weighted,unweighted}` | Santander | XGBoost | W=`r`; N=`1` | library/default-intercept check | inf | 60 | full | 2026-09-15 | XGB base config; default-start mode | `santander_xgb_default_summary` | registered XGB-default check in PREREG_v1; supplement | canonical summary exists | registered descriptive check |
| `.../outputs_capsel_draws_xgb{,_run2}/{weighted,unweighted}_mds2_sub{0..4}` plus full N reference | Santander | XGBoost | W=`r`; N=`1` | forced shared default | 2 | 60 | five 90% draws; second computation | 2026-09-17 | `train_matched_pair_xgb.py:65-75` | `santander_xgb_capsel_draws` | ECIR main §6; Supp. Table S-D; PREREG_v2 | dep. gaps 0.01504–0.01762, median 0.01537, R1 | registered PREREG_v2 |
| `.../outputs_capsel_draws_xgb{,_run2}/weighted_bfa0{,_mds2}` | Santander | XGBoost | W0=`r` | weighted/automatic intercept | inf,2 | 60 | full; second computation | 2026-09-17 | `train_matched_pair_xgb.py:65-75` | `capsel_extra.start_control_full.{xgb_uncapped,xgb_c2}` | ECIR main line 155; Supp. lines 280–284 | dep. N−W0: inf −0.00329; c2 +0.00336 | descriptive full-data start control |
| `.../outputs_capsel_extra_xgb/unweighted_bfa0_mds2` | Santander | XGBoost | N0=`1` | 0/automatic-control start | 2 | 60 | full | 2026-09-18 | XGB extra config in `capsel_extra.py:200-205` | `capsel_extra.initial_score_variants.xgb_c2` | Supp. line 282 | dep. N0−W0 +0.00336 | descriptive C37 |
| `.../outputs_capsel_extra_xgb/unweighted_bfa0` | Santander | XGBoost | N0=`1` | 0/automatic-control start | inf | 60 | full | 2026-09-18 | XGB extra config in `capsel_extra.py:200-205` | **never** | not reported | no reported metric | descriptive C37 |
| `instacart_product/outputs_matched_pair/{weighted,unweighted}` | Instacart products | LightGBM | W=`r`; N=`1` | default | inf | 60 | full, 131,209 users | 2026-09-07 | `instacart_train/train_matched_pair.py:46-48` | `instacart_ladder.{S_lgbm_spw,N_lgbm_unweighted}` | ECIR main §3; Supp. ladder | raw W 0.00131 vs N 0.13086; calibrated TS W 0.22540 vs N 0.25001 | descriptive/released pair |
| `.../outputs_matched_pair/weighted_mds{.3,.7,1,2,5}` and `unweighted_mds{.3,1,5}` | Instacart products | LightGBM | W=`r`; N=`1` where trained | default | .3,.7,1,2,5 | 60 | full | 2026-09-07–13 | `instacart_train/train_matched_pair.py:49-59` | `instacart_ladder`, `instacart_capsweep`; twin JSONs for .3,1,5 | ECIR main §3; Supp. cap tables | c5 calibrated TS W 0.25259; same-cap full dep. gap 0.03889 | descriptive; cap selection later registered |
| `.../outputs_matched_pair/{weighted,unweighted}_sub{0..2}` | Instacart products | LightGBM | W=`r`; N=`1` | default | inf | 60 | three 90% draws; 118,219 / 118,053 / 118,070 rows | 2026-09-08/09 | `instacart_train/train_matched_pair.py:60-70` | `instacart_seeds` | ECIR supplement seed discussion | all three input pairs appear in canonical `instacart_seeds` | descriptive |
| `.../outputs_matched_pair/{weighted,unweighted}_t{200,400,600}` | Instacart products | LightGBM | W=`r`; N=`1` | default | inf | one 600-tree fit, checkpoints 200/400/600 | full | 2026-09-13/14 | `instacart_train/train_matched_pair.py:63-67,110-112` | `instacart_tuned_curve`; T200 also ladder/metrics/bootstrap | Supp. line 238 and tuned-curve tables | raw N: 0.07787/0.06278/0.06428; raw W: 0.00115/0.00107/0.00106; `T*=200` | pre-specified descriptive tuning check |
| logical source `instacart_common/weighted_common` (local MSc output folder absent) | Instacart products | LightGBM | common weight | default | inf | 60 | full | — (no local run_meta) | `instacart_train/train_matched_pair.py:71-73` | `instacart_common_ladder` | not found in permitted ECIR TeX | canonical common-weight ladder exists | descriptive |
| logical source `outputs_capsel_draws/{weighted,unweighted}_mds5_sub{0..4}` | Instacart products | LightGBM | W=`r`; N=`1` | default | 5 | 60 | five 90% draws | — (no local run_meta in this copy) | `instacart_train/train_matched_pair.py:75-82` | `instacart_capsel_draws` | ECIR main §6; Supp. Table S-D; PREREG_v2 | dep. gaps 0.03903–0.03952, median 0.03924, R1 | registered PREREG_v2 |
| logical source `outputs_capsel_draws/weighted_bfa0{,_mds5}` | Instacart products | LightGBM | W0=`r` | weighted prior (=0) | inf,5 | 60 | full | — (canonical generated 2026-09-19) | `instacart_train/train_matched_pair.py:75-82` | `instacart_start_control`, `instacart_start_control_c5` | ECIR main line 155; Supp. line 284 | dep. N−W0: inf −0.02530; c5 +0.01631 | descriptive C40/C41; not a registered Instacart draw |
| `mulan_dose` result family | 11 MULAN datasets | LGBM-default, LGBM-strong, XGBoost; ancillary logreg and MLP | `1`, `sqrt(r)`, `r`, `10r` | learner default | inf | learner-specific | standard train split split 70/30 for fit/cal; standard test; 220 cells | — (no run_meta) | `mulan_dose.py:25-37,397-423` | `mulan_dose_response.datasets.<dataset>.cells.<learner>\|<weight>` | Supp. lines 339–343 | at `sqrt(r)`, 6/55 learner cells lose >0.05; at `r`, outcome varies by dataset/learner | descriptive MSc-era dose response |
| `mulan_dose` Corel16k verification | Corel16k001 | same five learners | `1`, `sqrt(r)`, `r`, `10r` | learner default | inf | learner-specific | 3,632 fit; 1,556 cal; 1,744 test; 20 cells | — (no run_meta; `_meta_run` only) | `mulan_dose.py:36-37` | `mulan_dose_response_corel16k.datasets.corel16k.cells.*` | Supp. lines 220–234 | 20 cells; wall time 1109.8 s; reported no `r` cell below the stated collapse line | descriptive verification |
| `santander_product_proxy/outputs_mlp/{w1,wr}` | Santander | shared-trunk MLP (ancillary) | `1`,`r` | network default | n/a | epochs, not trees | full 8,248,933 | 2026-09-08 | MLP trainer (not a boosted config) | `santander_mlp_ladder`, metrics/what-if | ECIR main line 130; Supp. MLP discussion | paper reports near-zero slippage for the pair | descriptive learner control |
| `.../outputs_mlp_prior_lr0.001/{w1p,wrp}` plus `verifyB` | Santander | shared-trunk MLP (ancillary) | `1`,`r` | prior-initialized | n/a | epochs | full; second computation | 2026-09-15 | MLP trainer | `santander_mlp_prior_ladder`, `santander_mlp_seeds` | supplement MLP seed/prior discussion | canonical scored family | registered T checks/descriptive |
| `instacart_product/outputs_mlp/{w1,wr}` | Instacart products | shared-trunk MLP (ancillary) | `1`,`r` | network default | n/a | epochs | full 131,209 | 2026-09-08 | MLP trainer | `instacart_mlp_ladder`, metrics/what-if | ECIR main line 130; supplement | paper notes the unweighted MLP failed to learn | descriptive learner control |
| `.../outputs_mlp_prior_lr{0.0003,0.001}/{w1p,wrp}` plus both `verifyB` | Instacart products | shared-trunk MLP (ancillary) | `1`,`r` | prior-initialized | n/a | epochs | full; selection alternatives and second computations | 2026-09-15 | MLP trainer | `instacart_mlp_prior_select`, ladder/seeds | supplement MLP seed/prior discussion | canonical selection and seed files exist | registered T checks/descriptive |
| sealed PREREG_v4 benchmark family (corel5k, bibtex, Corel16k001, enron) | four MULAN benchmarks | LightGBM | W=`r`, W0=`r`, N=`1` | default / weighted prior | .3,.7,1,2,5,inf | checkpoints 60…600 | full selection fits + five 50% draws; 108 configs/setting planned | unavailable under seal | `mulan_factorial.py:140-160` | not in allowed canonical set; PREREG_v6 §0(ii) proves sealed analyses/results were opened | ECIR main §6 and Supp. S8 contain conditional inputs/placeholders in permitted TeX | exact values intentionally not inspected | registered PREREG_v4 |
| sealed PREREG_v4 Santander LightGBM family | Santander | LightGBM | W=`r`, W0=`r`, N=`1` | default / weighted prior | .3,.7,1,2,5,inf | checkpoints 60…600 | 108 configurations planned; C52 states these configurations ran with 24 threads | unavailable under seal | `train_matched_pair.py:124-136` | not in allowed canonical set; sealed score status not independently inspectable | ECIR main/Supp. design and placeholder result machinery | exact values intentionally not inspected | registered PREREG_v4; thread-count deviation C52 |
| one confirmed sealed PREREG_v5 bookmarks fit: `fx_w_c0.3_full` | bookmarks | LightGBM | W=`r` | default | .3 | checkpoints to 600 | full selection fit; 1 of 108 confirmed at first start | 2026-09-24 22:06 UTC (C52 quotes run_meta) | `mulan_factorial.py:140-160` plus PREREG_v5 | **never at the time of C52** (analysis waits for completion) | not reported | trained; no score opened | registered PREREG_v5; execution deviation C52 |

### Scope exclusions that are not missing arms

The safe tree also contains legacy proxy/UQ/calibration outputs (`outputs_cc*`, `outputs_real*`, `outputs_uq*`, `outputs_cal_extra*`, `outputs_shrinkage*`) and an old single `outputs_lgbm_baseline` at 100 trees. Their metadata does not identify a W/W0/N/N0 class-weight matched family, and the permitted canonical result files do not use them as an arm in this study. They are therefore not silently counted as class-weight experiments. The MLP rows above are retained because the ECIR paper explicitly uses them as learner controls, despite not being boosted.

## 2. Required cross-sections

### (a) Every W0 and N0 run, by dataset, cap, and draw

| dataset / learner | arm | cap | sampling | score status | evidence |
|---|---|---:|---|---|---|
| Santander / LGBM | W0 | inf | full; recomputed | scored | `capsel_extra.start_control_full.lgbm_uncapped`; N−W0 dep. −0.00587 |
| Santander / LGBM | W0 | 2 | full + five 90% draws; recomputed | scored | full in `capsel_extra`; draws in `santander_lgbm_capsel_draws.summary_W0`, R3 |
| Santander / LGBM | W0 | 1,5 | full | scored | `capsel_extra.initial_score_variants.lgbm_c1/c5` |
| Santander / LGBM | N0 | 2 | full + five 90% draws; full/draw family recomputed | full scored; draw metrics not aggregated in an allowed canonical JSON | full dep. N0−W0 −0.00233 |
| Santander / LGBM | N0 | 1,5 | full | scored | dep. N0−W0 −0.00043 / −0.00246 |
| Santander / LGBM | N0 | inf | full; recomputed | **never scored** | run_meta exists, but `capsel_extra.py` never selects this arm in the uncapped full control |
| Santander / XGB | W0 | inf,2 | full; recomputed | scored | dep. N−W0 −0.00329 / +0.00336 |
| Santander / XGB | N0 | 2 | full | scored | dep. N0−W0 +0.00336 |
| Santander / XGB | N0 | inf | full | **never scored** | run_meta exists; no canonical input names it |
| Instacart / LGBM | W0 | inf,5 | full | scored | dep. N−W0 −0.02530 / +0.01631 |
| Instacart / LGBM | W0 | inf | five 50% draws | planned/possibly trained only in sealed PREREG_v4 area; completion cannot be audited | source `instacart...py:83-90`, PREREG_v4 |
| Instacart / LGBM | N0 | inf | five 50% draws | PREREG_v6 queued; no allowed evidence of completion | source `instacart...py:97-102` |
| four v4 benchmarks / LGBM | W0 | .3,.7,1,2,5,inf | full + five 50% draws, checkpoints | completed/scored under seal as a family | PREREG_v6 §0(ii) says their W/W0/N results were opened |
| four v4 benchmarks / LGBM | N0 | — | none yet established | not run in v4–v6 | only v7 proposes it |

The Santander `sqrt(r)` arm called `weighted_sqrt_bfa0_mds2` starts at **zero**, but zero is not the `sqrt(r)` weighted prior. It must not be relabelled W0h; PREREG_v6 correctly creates a separate W0h implementation using per-row sample weights.

### (b) Every `sqrt(r)` or other non-`r` weight run

- Santander LGBM, uncapped `sqrt(r)`, full data, T=60; released once and retrained twice. Scored and reported.
- Santander LGBM, c=2 `sqrt(r)`, default start and zero-margin start, full data, T=60. Scored in `capsel_extra` and reported in the supplement.
- Santander LGBM, uncapped `10r`, full data, T=60. Scored and reported in the supplement.
- Santander LGBM, uncapped common weight 2598.827, full data, T=60, computed twice. Scored; the saturation result is reported in the main paper.
- Instacart LGBM, uncapped common weight, full data. Scored by `instacart_common_ladder`, but no local run_meta and no occurrence was found in the permitted ECIR TeX.
- MULAN dose response: 11 datasets × five learners × the four weights `1`, `sqrt(r)`, `r`, `10r` = 220 cells, plus Corel16k001's 20-cell verification. All are scored and reported in the supplement.
- PREREG_v6(a) W-h/W0-h `sqrt(r)` families are configured for Santander LGBM and four benchmarks, but the allowed records do not establish any completed v6(a) training.

### (c) Every run with more than 60 trees

- Santander LGBM c=2 W/N: separate full-data T=300 and T=600 pairs, both scored in `capsel_extra.round_budget` and reported. Dep. gaps are +0.00080 and +0.00207.
- Instacart LGBM uncapped W/N: one fit to 600 trees with stored 200/400/600 checkpoints. Every checkpoint was scored in `instacart_tuned_curve` and reported; only T=200 received the full repair ladder. The raw twin declines from 0.07787 at T=200 to 0.06278/0.06428 at 400/600, while the weighted arm stays near 0.001.
- Registered v4 benchmark and Santander families run to 600 (XGBoost to 300) and store every 60-tree checkpoint. The four benchmarks are known complete/scored under seal; C52 establishes execution of Santander LGBM. Exact completion/value inventory is forbidden here.
- The confirmed bookmarks `fx_w_c0.3_full` fit runs to the registered 600-tree maximum, but had not been analysed at C52.

### (d) Every repeated-draw run

- Santander uncapped W/N: six 90% draws, seeds 0–5; seeds 0–2 have local run_meta and all six are canonical inputs to `santander_odds_share_draws`.
- Instacart uncapped W/N: three 90% draws, seeds 0–2, all present in `instacart_seeds`.
- PREREG_v2 Santander LGBM: W/N at all five caps on five 90% draws; W0 at c=2 on the same draws. The registered c=2 W/N and W0 comparisons were scored. A second computation exists.
- PREREG_v2 Santander XGBoost: W/N at c=2 on five 90% draws; scored R1. A second computation exists.
- PREREG_v2 Instacart: W/N at c=5 on five 90% draws; scored R1. Local run_meta is absent in this copy, but the canonical result names the family.
- Santander N0 c=2: five 90% draws, trained and recomputed. No permitted canonical aggregate of N0-vs-W0 draw scores was found.
- Registered v4 four benchmarks: full selection fits plus five 50% draws, known scored under seal.
- Registered v4/v5/v6 Instacart, v4 Santander/XGB, v5 bookmarks, and v6 mild-weight draws: configured/queued as described in the plans; allowed evidence is insufficient to mark most of them complete.

### (e) Trained but never scored

Confirmed from a run_meta plus absence from all permitted canonical input maps:

1. Santander LGBM N0, uncapped, full data: `outputs_capsel_extra/unweighted_bfa0` (and its run2 copy).
2. Santander XGBoost N0, uncapped, full data: `outputs_capsel_extra_xgb/unweighted_bfa0`.
3. Santander XGBoost clamped implementation-check family: `outputs_matched_pair_xgb_clamped/...` (ten W/N configurations). No allowed canonical JSON names `xgb_clamped`.
4. Santander N0 c=2 five 90% draws: trained, but no allowed canonical result aggregates their metrics. The full-data N0 arm is scored.
5. Bookmarks `fx_w_c0.3_full`: C52 confirms training completed; the plan withholds analysis until the setting is complete, so it was not scored at the recorded point.

The `run2`/`verifyB` copies are not counted as “never scored”: they are deterministic/second-computation checks of a scored family, not independent scientific arms.

### (f) Scored but not reported in the ECIR paper

“Not reported” here means no substantive occurrence was found in the two permitted ECIR TeX files; conditional `\input` files were not available under the allowed-source rule.

| scored result | paper relevance | could it strengthen the paper? |
|---|---|---|
| `instacart_common_ladder` | common-weight implementation control is absent from the permitted ECIR TeX; main line 128 reports only Santander's common-weight saturation | **Keep-weight claim: slightly.** It shows whether a rank-neutral common weight also damages Instacart through finite optimization, but it does not answer whether per-label `r` should be kept. Best as one supplement sentence, not a headline. |
| sealed four-benchmark factorial results | permitted TeX has result placeholders/conditional inputs; PREREG_v6 proves the results were opened | **Start, budget, keep-weight: potentially strongly**, but the exact direction is sealed and cannot be audited here. These are the principal missing registered results, not optional color. |
| `capsel_extra` c1/c5, sqrt-c2 and XGB-c2 controls | actually reported in Supp. line 282 | **Already strengthens start rule.** Do not describe these as unpublished. |
| Instacart T=400/600 checkpoint scores | actually reported as the full curve in Supp. line 238, though repaired ladders were not computed at 400/600 | **Already strengthens step-budget claim.** New repair scoring would be a new analysis, which this audit did not perform. |
| Santander/Instacart MLP prior/seed selection details | summarized in the supplement; not all per-run numbers are printed | **Low value for the boosted start/budget claims.** They are implementation robustness, not evidence about leaf-step budgets. |

The high-value unreported items are therefore not a hidden trove of extra canonical results: they are mainly the sealed registered factorial results and the Instacart common-weight control. The strongest same-start Santander controls are already in the supplement.

## 3. Registration and deviation-record audit

This section distinguishes a **false statement** from a **non-exhaustive section 0**. A plan can truthfully disclose the information relevant to its new decision while still failing as a historical inventory.

### PREREG_v1 section 0 (`PREREG_v1.md:7-26`)

- It is a relation-to-earlier-registrations ledger, not a run inventory. As an inventory it omits already existing released W/N pairs, caps, `sqrt(r)`, `10r`, and 90% draw runs.
- Line 25 says P2 (common weight) was withdrawn from the source draft as duplicating T5/T5b. That is true about the *proposal*, but can be misread as “no common-weight run”: the Santander common-weight arm was in fact trained on 2026-09-15 and scored. The registration should have said “proposal withdrawn; arm later executed under T5/T5b.”
- It does not misstate the later W0/N0/long-budget runs; those post-date v1.

### PREREG_v2 section 0 / prior-information block (`PREREG_v2_capsel.md:8-11`)

- No contradiction found. The block says no deployment twin, capped draw, Santander-XGB c2 twin, or W0 value had been computed. All governed run_meta dates are later (2026-09-17/18).
- It does not mention earlier uncapped seed runs, `sqrt(r)`, `10r`, or common-weight controls. Those do not supply the values that v2 registers, but the phrase is not “disclosed in full”; it is narrowly scoped prior information.

### PREREG_v3 section 0 (`PREREG_v3_rpop.md:10-33`)

- It accurately discloses the then-existing W/N/W0, inverse, rare-tercile, and metadata-only step-budget information relevant to R-POP.
- As a run inventory it omits N0 c1/c2/c5/uncapped, the c2 N0 draws, the `sqrt(r)` c2 pair, and T=300/600 pairs that were already trained on 2026-09-18. These arms do not determine the registered R-POP metric, so this is an omission of history, not evidence of outcome shopping for R-POP.

### PREREG_v4 section 0 (`PREREG_v4_factorial.md:12-23`)

- It truthfully discloses PREREG_v2 outcomes, uncapped W0 leads on Santander/Instacart, and Santander T=300/600 gaps.
- “Everything in the paper” (line 13) is not an auditable enumeration. Known but not individually named: Santander N0 at inf/1/2/5 and five c2 draws; Santander `sqrt(r)` c2 default/zero-start controls; XGB N0 c2/inf; the common and `10r` arms; Instacart's 200/400/600 curve; and the common-weight Instacart arm.
- Line 22's “nothing about any configuration of section 2” is compatible with those omissions because the omitted runs use different draws/splits/grids. No direct falsehood found.

### PREREG_v5 section 0 (`PREREG_v5_factorial.md:11-23`)

- “No model was trained on bookmarks” (lines 20–21) was true at filing; C52 dates the first completed fit afterward.
- “Nothing on the 50% draws with any [Instacart] arm” (line 23) was also true at filing according to the allowed records.
- It inherits v4's non-enumerated historical arms rather than correcting them. That is a completeness weakness, not a demonstrated false statement.

### PREREG_v6 section 0 (`PREREG_v6_factorial.md:12-34`)

- It correctly discloses the four opened v4 benchmark results, the earlier Santander `sqrt(r)` results, the 55 MULAN `sqrt(r)` cells, Santander N0 c2 full and five draws, and the absence of Instacart N0.
- Material omission: it names only Santander N0 at c=2, although full N0 runs also existed at inf, c=1 and c=5, and XGBoost N0 existed at inf and c=2. These are directly relevant to the same-start rationale and should have been enumerated.
- Ambiguous wording at lines 26–27: “`weighted_sqrt` in PREREG_v2's draw directories” can imply a repeated-draw `sqrt(r)` experiment. The directory contains a **full-data** `weighted_sqrt` arm; no `sqrt(r)_sub*` run exists in the allowed metadata. This should be corrected explicitly.
- It omits the Instacart common-weight arm and Santander common/`10r` controls, despite relying on “single weight” as a stated limitation. The earlier MULAN dose grid partly mitigates this but does not make the omission complete.

### PREREG_v7 draft

Not audited. The requested path is `C:/dev/capsel_run_2026-09-24/PREREG_v7_factorial_DRAFT.md`; reading it would violate the stricter rule forbidding any path containing `factorial` outside `odds-shift-slippage/prereg`. The known E3 description supplied in the task (N0 on Santander LGBM and four benchmarks, caps 2/5/inf) is evaluated in section 4, but the draft's own section 0 cannot be certified for omissions or misstatements.

### Deviations C1–C54 (`deviations.md`)

- **C37 was initially wrong, then self-corrected in the same ledger row.** The corrected record says the capped public-benchmark learners were defined but never ran, and corrects the status/location of the `sqrt(r)` and extra start-control arms. Only the corrected text should be cited.
- **C40/C41 correct an earlier scope ambiguity:** PREREG_v2 registered W0 draws only for Santander, while Instacart W0 full-data controls are descriptive. The current paper states this correctly.
- **C52 records an actual execution mismatch:** Santander LightGBM ran with 24 threads rather than the planned 20, and bookmarks' execution changed from eight pooled workers to six independent queues. It also provides the only allowed confirmation that `fx_w_c0.3_full` completed. This is accurately disclosed.
- **C45–C54 do not claim that later arms were trained.** They chiefly lock wording and analysis presentation. No other specific false run claim was found in C1–C54 from the permitted text.
- The ECIR TeX refers to C55, but the requested audit boundary is C1–C54. That later identifier must not be used to retroactively repair a v1–v6 disclosure without showing its dated record.

## 4. Queued and planned runs: prior evidence, novelty, and recommendation

The recommendations optimize reviewer value, not sunk-cost recovery. Any post-registration shrinkage must be logged as a deviation and the retained analysis labelled appropriately; it cannot silently replace the registered estimand.

| queued/planned item | what past runs already show | what would be genuinely new | decision | reason |
|---|---|---|---|---|
| PREREG_v4 Santander XGBoost draws | Full-data XGB W/N cap ladder exists; at c=2 five 90% W/N draws are R1 (median gap 0.01537); full W0 exists at inf/c2; XGB N0−W0 at c2 is +0.00336 | Joint cap/budget selection to T=300 and five **50%** draws for W and W0, using an independent booster library | **KEEP, but only the plan's selection-only draw execution** | This is the cheapest credible library-level check that tuning the step budget changes the decision and that W0 survives in XGBoost. Running all 108 draw cells would add little; v4 already specifies 18 full fits followed by draws only at selected configurations. |
| PREREG_v5 bookmarks | Earlier small benchmarks are underpowered for R3; one bookmarks W/c=.3/full fit is confirmed trained but unscored | A large-test-set benchmark capable of resolving the registered margin, with W/W0/N start and budget comparisons | **SHRINK** | Keep the 18 full-data selection fits and only the selected W/W0/N configurations on five draws. Cancel the registered 108-config draw grid if technically separable; it spends most compute on cells the primary estimand never compares. Report the shrinkage as a deviation. |
| PREREG_v5 Instacart W | Full W/N uncapped gap is +0.02942 dep.; full W0 reverses it (N−W0 −0.02530); c5 W/N five 90% draws are stable R1 | Default-start W versus N on the same five 50% uncapped draws used by v4 W0 | **CANCEL** | It rechecks a large, already stable default-start deficit on a more destructive subsample. Reviewers need the same-start N0 control, not another confirmation that default-start W loses. |
| PREREG_v6(a) `sqrt(r)` Wh/W0h on Santander LGBM and four benchmarks | Santander already has uncapped `sqrt(r)` and c2 default/zero-margin full runs; the MSc dose grid has 55 `sqrt(r)` learner cells, with 6 losses >0.05. Neither supplies the correctly initialized W0h factorial | Proper `sqrt(r)` weighted-prior start, cap/budget selection, and repeated 50% draws | **SHRINK** | The start implementation is scientifically new, but 5 settings × 72 configurations is disproportionate after the four small benchmarks were already known to be underpowered. Keep Santander LGBM plus at most one external setting selected without looking at v6 outcomes (prefer the large bookmarks setting once stable); cancel the four-small-benchmark repetition. |
| PREREG_v6(b) Instacart N0 | Instacart W0 full runs show a large uncapped lead and a c5 loss, but every existing comparison uses N from its own default start | N0 versus W0 on matched 50% draws, the direct same-start test of whether the weight itself helps | **KEEP** | This closes the paper's most explicit confound on its 4,000-label dataset. It has much higher reviewer value than v5's extra W draws. |
| PREREG_v7 E3: N0 on Santander LGBM and four benchmarks at caps 2,5,inf | Santander already has N0/W0 at c1,c2,c5 and N0 c2 on five 90% draws; the four v4 benchmarks have W0 versus default-start N but no same-start N0 | Same-start controls on external benchmarks, potentially at the selected cap/budget; on Santander, only 50% sampling differs materially | **SHRINK** | Cancel the Santander portion as redundant. On each benchmark, train N0 only at the W0-selected B* cell (and its registered draws), not an arbitrary 2/5/inf mini-grid. That directly answers the confound at far lower cost. If selection integrity requires a predeclared grid, freeze the W0-selected cells from v4 before running N0 and state that N0 is a control, not independently tuned. |

### Priority order if compute is scarce

1. **Instacart N0 (v6b)** — closes the largest causal/configuration confound.
2. **Santander XGBoost selection-only v4 draws** — independent booster and budget robustness.
3. **Bookmarks, shrunk to selection fits plus selected draws** — provides margin resolution.
4. **Benchmark N0 at W0-selected cells (shrunk v7 E3)** — external same-start generalization.
5. **A narrowly scoped correct-prior `sqrt(r)` experiment** — weight-dose robustness.
6. Cancel Instacart v5 W and redundant Santander v7 N0 cells.

## 5. Evidence map

- Arm definitions and ordinary runs: `C:/dev/odds-shift-slippage/code/santander_train/train_matched_pair.py:49-150`, `train_matched_pair_xgb.py:49-85`, `instacart_train/train_matched_pair.py:42-107`.
- Public dose grid: `code/mulan_dose.py:25-37,397-423`; registered benchmark configs: `code/mulan_factorial.py:140-177` (source code only, as permitted).
- Start/round scoring: `code/capsel_extra.py:132-228`.
- Canonical reported results: `C:/dev/odds-shift-slippage/artifacts/results/canonical/*.json`, especially the ladder, cap-selection, start-control, tuned-curve, and MULAN files named above.
- Registrations: `prereg/PREREG_v1.md:7-26`, `PREREG_v2_capsel.md:8-49`, `PREREG_v3_rpop.md:10-33`, `PREREG_v4_factorial.md:12-23,31-55,106-119`, `PREREG_v5_factorial.md:11-46`, `PREREG_v6_factorial.md:12-34`.
- Execution/deviation evidence: `prereg/deviations.md`, C31–C54, especially C37, C40, C41 and C52.
- ECIR reporting: `C:/dev/oss-d13/publications/ecir/main.tex:96-155,199-271`; `supplement_extra.tex:216-343,485-525,594-632`.

## Bottom line

The already-scored evidence is richer than the headline design suggests. Santander has start controls across LGBM caps 1/2/5, a `sqrt(r)` start perturbation, XGBoost c2, and T=300/600; Instacart has full W0 at inf/c5 and a fully scored 200/400/600 curve; the MSc dose study spans 240 dataset–learner–weight cells including Corel16k. The important remaining evidence is not “more of the same.” It is (i) a true same-start N0 control on Instacart and external benchmarks, (ii) a correctly initialized `sqrt(r)` W0h run, and (iii) the registered sealed factorial results themselves. Repeating default-start losses or Santander N0 cells would add little a skeptical reviewer should value.
