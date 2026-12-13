# Inventory B: every experiment run so far (thesis and ECIR 2027), built from the evidence on disk

Written 2026-09-25 by reviewer B, working independently and read-only. The other files in this folder were not opened.

**Method.** I started from the output directories and from all 349 `run_meta.json` files outside the forbidden paths:
- 245 under `T:SPP/`;
- 32 under `T:instacart_product/`;
- 1 under `T:instacart_calibration/`;
- 45 under `R:santander/`;
- 25 under `R:instacart/`;
- 1 under `C:/dev/regpop_inputs/`.

I matched each directory to the config dict that produced it and to the canonical result JSON whose `_meta.inputs` names its arrays. I then checked the paper (`C:/dev/oss-d13/publications/ecir/main.tex`, `supplement.tex` / `supplement_extra.tex`, and the macro values in `../shared/figures/numbers.tex`), `prereg/PREREG_v1..v6`, `prereg/deviations.md` (C1 to C54) and `docs/ecir_plan.md`.

**What I did not do.** I computed no metric from any array. Every value below is quoted from a result JSON, a macro or a record.

**Forbidden paths respected.** I did not open:
- `mulan_factorial/**`, `outputs_factorial_*` or `fx_results`/`fx_logs`;
- any path containing "factorial", except `code/*.py` and `prereg/*.md`;
- anything under G:/;
- `C:/dev/fx-run*` (I listed its top level only).

The PREREG_v4-v6 factorial is listed only through its config names in code.

**Abbreviations**

Paths:
- `T:` = `C:/dev/msc-thesis/experiments/`
- `SPP` = `santander_product_proxy`
- `R:` = `C:/dev/odds-shift-slippage/data/` (the repository's copies; same `generated_at` as the `T:` originals)
- `canon/` = `artifacts/results/canonical/`

Code:
- `ST` = `code/santander_train/train_matched_pair.py`
- `SX` = `code/santander_train/train_matched_pair_xgb.py`
- `IT` = `code/instacart_train/train_matched_pair.py`
- `MLP` = `code/instacart_train/train_mlp_posweight.py`

Arms and starts:
- W = weighted arm, default start (LightGBM `boost_from_average`, XGBoost base margin logit(π));
- W0 = weighted arm at margin 0, the weighted prior for w = r (`bfa0`, or XGBoost's automatic intercept);
- N = unweighted twin;
- N0 = unweighted arm at margin 0;
- r = n−/n+.

Other:
- dep = deployment protocol;
- ts = test-split protocol;
- "iso" = per-label isotonic calibration with the prior fallback;
- A = EB = workstation A;
- B = AW = workstation B (deviation C30);
- "D" = the result is tagged descriptive or not registered.

Every learner runs at η 0.05 and 31 leaves unless stated. The Santander full data is 8,248,933 training rows / 1,903,599 validation rows / 2,538,132 test rows, and a 90% draw keeps about 7.42 M training rows. Instacart has 131,209 users, one row each per split, and a 90% draw keeps about 118 k.

---

## 1. Arm families

| # | output directory | dataset | learner | weight | start | cap | T | rows / draws | config (file:line) | scored by | reported where | key value (quoted) | registered or D | date (run_meta, UTC) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `T:SPP/outputs_matched_pair/{weighted,unweighted}` (=`R:santander/…`) | Santander | LightGBM | r / 1 | default | none | 60 | full | ST:62-63 | santander_ladder `S_lgbm_spw`/`N_lgbm_unweighted`; whatif, tie, bootstrap, deploy, metrics, calsize, custsplit (T3), tail_utility (G3a), nonseparable_repair (G1a), ir_normalization, twin_realized_shift_uncapped, capsel_extra `*_released_pair`, start_control | main §3 Fig 1, Table 1, §5; Supp S1-S8 (Table S-L) | W raw 0.1174, iso 0.7839; N raw 0.8077, iso 0.8195; 16.57% of cells at 1.0 (santander_ladder) | released pair, not registered; G1a/G3a registered (PREREG_v1) | 2026-09-07 |
| 2 | `…/outputs_matched_pair/weighted_mds{0.3,0.7,1,2,5}` | Santander | LightGBM | r | default | 0.3/0.7/1/2/5 | 60 | full | ST:64-65, 67-69 | santander_capsweep, ladder, tie, deploy, metrics, slippage_bootstrap, twin_realized_shift (T4), cap_select_validation (T6), rpop_santander_mds2 (c=2) | main §3/§4, Table 1 (c=2); Supp S7 cap-sweep, S8 T4/T6/R-POP | raw 0.634/0.642/0.650/0.785/0.718; validation raw c=2 0.7870, selected (T6) | not registered; T4/T6 registered (189925a); R-POP registered (v3) | 0.7 and 2: 09-07; 0.3, 1, 5: 09-08 |
| 3 | `…/outputs_matched_pair/unweighted_mds{0.3,0.7,1,2,5}` | Santander | LightGBM | 1 | default | 0.3-5 | 60 | full | ST:87-91 | santander_capsweep (`twins_added`), capsweep_twins_bootstrap(_customer), slippage_bootstrap, twin_realized_shift, capsel_draws `ref/`, rpop (c=2) | main §3; Supp S8 twins table | ts iso gap N−W: +0.198/+0.143/+0.146/+0.0146/−0.0003 (capsweep_twins_bootstrap) | not registered (dated; C28) | 09-11 |
| 4 | `…/outputs_matched_pair/{weighted,unweighted}_sub{0,1,2}` (+ `R:` only: `_sub{3,4,5}`) | Santander | LightGBM | r / 1 | default | none | 60 | 6 × 90% draws (seeds 0-5) | ST:72-84 | santander_seeds (0-2); santander_odds_share_draws (0-5, P4) | Supp S7 "train-row draws"; S8 P4; main Fig 1 caption (slippage +0.49 to +0.64) | promised-shift share 0.176-0.229 over 6 draws | draws 0-2 not registered; 3-5 = P4, PREREG_v1 §5 (D) | 0-2: 09-08; 3-5: 09-16 |
| 5 | `…/outputs_matched_pair/weighted_sqrt`; retrain `T:SPP/outputs_capsel_draws{,_run2}/weighted_sqrt` | Santander | LightGBM | √r | default | none | 60 | full | ST:70 | ladder `S_weighted_sqrt`, deploy, metrics, ir_normalization, custsplit/seeds manifests; **the retrain is in no canonical file** | Supp S8 "dose", "sqrt retrained", decompositions; main Limitations | raw 0.6876, iso 0.8064, 0.28% at 1.0, AUC 0.670; retrain raw 0.6880 (C34 text only) | D (C31, C34, C39) | 09-08; retrain 09-17 |
| 6 | `…/outputs_matched_pair/weighted_10r` | Santander | LightGBM | 10r | default | none | 60 | full | ST:71 | ladder `S_weighted_10r`, deploy, metrics, ir_normalization | Supp S8 "dose" | raw 0.0357, iso 0.772, 34.85% at 1.0 | D | 09-08 |
| 7 | `…/outputs_matched_pair/weighted_common` (+ `T:SPP/outputs_matched_pair_verifyB/weighted_common`) | Santander | LightGBM | one w = 2598.83 | default | none | 60 | full | ST:94 | santander_common_ladder | main §3 (11% at 1.0); Supp S8 T5 | raw 0.1997, iso 0.7709, 10.67% at 1.0 | T5, registered (189925a) | 09-15 |
| 8 | `…/outputs_matched_pair_margin/{weighted,unweighted}` | Santander | LightGBM | r / 1 | default | none | 60 | full, margins stored | ST (`--save-margins`) | santander_margin (E6) | Supp S8 raw-margin arm | margin ranking changes W by −0.0106 MAP@7 (recovery.S_delta_map7_te m32) | D | 09-12 |
| 9 | `T:SPP/outputs_capsel_draws/{weighted,unweighted}_mds2_sub{0..4}` and `unweighted_mds2`, `weighted_mds2` (full-data retrains) | Santander | LightGBM | r / 1 | default | 2 | 60 | 5 × 90% (seeds 0-4) + full reference | ST:99-100 | santander_lgbm_capsel_draws (summary_A), draw_slippage, draw_secondary_metrics, capsel_extra, rpop (N c=2) | main §6 Fig 3 (PREREG_v2), Supp S-D | dep Δ = N−W median 0.0223 (0.0164-0.0242); R1 under both protocols | PREREG_v2 Exp. A | 09-17 |
| 10 | `T:SPP/outputs_capsel_draws/{weighted,unweighted}_mds{0.3,0.7,1,5}_sub{0..4}` (40 arms) | Santander | LightGBM | r / 1 | default | 0.3/0.7/1/5 | 60 | 5 × 90% | ST:100 | experiment_B_and_own_cap (validation raw by cap; W at c*=2 against N at its own cap c=5); draw_slippage (raw, promised, slippage at every cap). **Calibrated same-cap N−W at c ≠ 2 is never scored** | Supp S8 "What the replication returned" | every draw selects W c=2, N c=5; own-cap Δ 0.0162-0.0239 | PREREG_v2 Exp. B / own-cap (D) | 09-17 to 09-19 |
| 11 | `T:SPP/outputs_capsel_draws/weighted_bfa0`, `weighted_bfa0_mds2` | Santander | LightGBM | r | W0 (margin 0) | none / 2 | 60 | full | ST:102-103 | capsel_extra `start_control_full.lgbm_*`, `initial_score_2x2`; rpop (W0 c=2) | main Table 1, §3 "start"; Supp S8 start control | N−W0 (dep) −0.0058 uncapped (released pair), +0.0035 at c=2; W0 0% at 1.0, realized share 0.93 | registered full-data W0 contrasts (v2 §5), computed before T_a (C41) | 09-17 |
| 12 | `T:SPP/outputs_capsel_draws/weighted_bfa0_mds2_sub{0..4}` | Santander | LightGBM | r | W0 | 2 | 60 | 5 × 90% | ST:101 | santander_lgbm_capsel_draws `summary_W0`, draw_slippage | main §6 (R3), Fig 3 | N−W0 dep 0.0032-0.0042, R3 under both protocols | PREREG_v2 secondary | 09-17 |
| 13 | `T:SPP/outputs_capsel_draws_run2/*` (62 dirs) | Santander | LightGBM | same as 9-12 | | | | second computation | same | hash comparison only (capsel `double_computation`; docs/audits/2026-09-19_capsel_double_computation.md) | C40(b), C43(a) | identical | registered procedure | 09-17 to 09-19 |
| 14 | `T:SPP/outputs_capsel_extra/{unweighted_bfa0_mds{1,2,5}, weighted_bfa0_mds{1,5}}` | Santander | LightGBM | 1 / r | N0 / W0 | 1, 2, 5 | 60 | full | ST:112, 115-118 | capsel_extra `initial_score_2x2`, `initial_score_variants.lgbm_c1/c5` | Supp S8 "other caps" (StartLgbmCOneShared, …) | N0−W0 dep: c=1 −0.0004, c=2 −0.0023, c=5 −0.0025; ts up to −0.0072 | D (C37) | 09-18 |
| 15 | `T:SPP/outputs_capsel_extra/unweighted_bfa0` (+ `_run2`) | Santander | LightGBM | 1 | N0 | none | 60 | full | ST:111 | **never scored** | nowhere | none | D (C37) | 09-18 |
| 16 | `T:SPP/outputs_capsel_extra/unweighted_bfa0_mds2_sub{0..4}` (+ `_run2`, 5 more) | Santander | LightGBM | 1 | N0 | 2 | 60 | 5 × 90% | ST:121 | **never scored** | nowhere (C37/v6 say it "exists") | none | D (C37) | 09-18 |
| 17 | `T:SPP/outputs_capsel_extra/{weighted_sqrt_mds2, weighted_sqrt_bfa0_mds2}` | Santander | LightGBM | √r | default / margin 0 (not the √r weighted prior) | 2 | 60 | full | ST:119-120 | capsel_extra `initial_score_variants.lgbm_sqrt_c2` | Supp S8 "other caps" | N−W +0.0017; N0−W0(margin 0) −0.0036 (dep) | D (C37) | 09-18 |
| 18 | `T:SPP/outputs_rounds_t{300,600}/{weighted,unweighted}_mds2` | Santander | LightGBM | r / 1 | default | 2 | 300 / 600 | full | ST (`--n-trees`), EXTRA note ST:106-109 | capsel_extra `round_budget` | main §3 "trained longer"; Supp S8 | dep N−W +0.0008 (T=300), +0.0021 (T=600) | D (C37) | 09-18 |
| 19 | `T:SPP/outputs_matched_pair_xgb/*` (W uncapped and 5 caps; N uncapped and 0.3, 1, 5) (=`R:`) | Santander | XGBoost 3.2 (lossguide 31, λ=0, mcw 1e-3) | r / 1 | default (base margin) | none + caps | 60 | full | SX:49-59 | santander_xgb_ladder, whatif, capsweep, tie, bootstrap, deploy, metrics, twins_bootstrap(_customer), slippage_bootstrap, cap_select_validation | main §3; Supp S8 XGBoost pair | W raw 0.1335, N 0.8079; N−W iso at c=5 −0.0006 | E5, not registered | 09-12 |
| 20 | `T:SPP/outputs_matched_pair_xgb_clamped/*` (10 arms) | Santander | XGBoost | r / 1 | base_score clamped to [1e-6, 1−1e-6] | as #19 | 60 | full | SX (earlier revision) | **never scored** ("enters no result", ecir_plan.md:99) | nowhere | none | D | 09-12 |
| 21 | `…/outputs_matched_pair_xgb_default/{weighted,unweighted}` | Santander | XGBoost, λ=1, mcw=1 | r / 1 | default | none | 60 | full | SX flags (C8) | santander_xgb_default_summary | Supp S8 XGB-default | W raw 0.0552; σ 0.185; reading D, "robust to library defaults" | PREREG_v1 §2 (D) | 09-15 |
| 22 | `T:SPP/outputs_capsel_draws_xgb{,_run2}/{weighted,unweighted}_mds2_sub{0..4}` + `unweighted_mds2` | Santander | XGBoost | r / 1 | default | 2 | 60 | 5 × 90% + full twin | SX:66-67 | santander_xgb_capsel_draws, draw_slippage, draw_secondary_metrics | main §6, Fig 3 | dep Δ median 0.0154 (0.0150-0.0176), R1 | PREREG_v2 Exp. A | 09-17 |
| 23 | `T:SPP/outputs_capsel_draws_xgb/weighted_bfa0{,_mds2}` | Santander | XGBoost | r | W0 (automatic intercept) | none / 2 | 60 | full | SX:68-69 | capsel_extra `start_control_full.xgb_*` | main §3; Supp S8 | N−W0 dep −0.0033 uncapped, +0.0034 at c=2 | registered full-data W0 (v2 §5) | 09-17 |
| 24 | `T:SPP/outputs_capsel_extra_xgb/unweighted_bfa0_mds2` | Santander | XGBoost | 1 | automatic intercept (= its own prior) | 2 | 60 | full | SX:73 | capsel_extra `initial_score_variants.xgb_c2` | Supp S8 (StartXgbShared) | N0−W0 dep +0.0034 | D (C37) | 09-18 |
| 25 | `T:SPP/outputs_capsel_extra_xgb/unweighted_bfa0` | Santander | XGBoost | 1 | automatic intercept | none | 60 | full | SX:72 | **never scored** | nowhere | none | D | 09-18 |
| 26 | `T:SPP/outputs_mlp/{w1,wr}` (=`R:santander/outputs_mlp`) | Santander | shared-trunk MLP (256, 20 epochs, lr 1e-3) | 1 / r (pos_weight) | default bias | n/a | 20 epochs | full | MLP:44-46 | santander_mlp_ladder, whatif, metrics | main §3 (slippage), Supp S-L | W raw 0.1116, iso 0.5485; N 0.7659 | not registered | 09-08 |
| 27 | `R:santander/outputs_mlp_prior/{w1p,wrp}` (+ `T:SPP/outputs_mlp_prior_lr0.001`) | Santander | MLP | 1 / r | prior-initialized bias | n/a | 20 epochs | full | MLP:51-52 | santander_mlp_prior_ladder | Supp S8 T1 | N raw 0.7664, W raw 0.1876 | T1 registered, supplement only | 09-15 |
| 28 | MLP seeds 43/44 (second host, cuda; arrays `santander_mlp/seed4x/*`); `T:SPP/outputs_mlp_seed43/w1` is empty | Santander | MLP | 1 / r | default | n/a | 20 | seeds | MLP:44-46 + code/mlp_seeds.py | santander_mlp_seeds | Supp S8 MLP seeds | spread table | not registered | 09-13 (JSON) |
| 29 | `T:instacart_product/outputs_matched_pair/{weighted,unweighted}` (=`R:instacart/…`) | Instacart (4,000 labels) | LightGBM | r / 1 | default | none | 60 | full | IT:47-48 | instacart_ladder, whatif, tie, bootstrap, deploy, metrics, calsize, nonseparable_repair (G1a F2), ir_normalization, start_control | main §3, Table 1; Supp | W raw 0.0013, iso 0.2254, 19.36% at 1.0; N raw 0.1307, iso 0.2500 | released, not registered | 09-07 |
| 30 | `…/weighted_mds{0.3,0.7,1,2,5}` | Instacart | LightGBM | r | default | 0.3-5 | 60 | full | IT:49-53 | instacart_capsweep, ladder, tie, deploy, metrics, slippage_bootstrap, T4/T6, rpop (c=5) | main §3, Table 1 (c=5); Supp S7 | raw 0.070/0.090/0.114/0.194/0.215; T6 selects c=5 (validation 0.2225) | not registered; T4/T6 registered | 09-07/08 |
| 31 | `…/unweighted_mds{0.3,1,5}` | Instacart | LightGBM | 1 | default | 0.3, 1, 5 | 60 | full | IT:57-59 | instacart_capsweep_twins (E4), twins_bootstrap, slippage_bootstrap, start_control_c5, rpop | main §3; Supp S8 Instacart twins | ts iso gap +0.127/+0.127/+0.036 | not registered (dated) | 09-12/13 |
| 32 | `…/{weighted,unweighted}_sub{0,1,2}` | Instacart | LightGBM | r / 1 | default | none | 60 | 3 × 90% | IT:60-62, 68-70 | instacart_seeds | Supp S7 train-row draws | W iso 0.2244 ± 0.00008, N raw 0.1292 ± 0.0008 | not registered | 09-08/09 |
| 33 | `…/{weighted,unweighted}_t600` (checkpoints 200/400/600; `R:` holds t600 only) | Instacart | LightGBM | r / 1 | default | none | 200 / 400 / 600 | full | IT:66-67 | instacart_t200_{ladder,whatif,tie,bootstrap,metrics}; instacart_tuned_curve (raw only at 400/600) | Supp S8 "longer training" | T*=200: N raw 0.0778, iso 0.2493; W at 1.0: 22.2% → 25.1% | E7, rule fixed before results ("type b, reported as pre-registered") | 09-13/14 |
| 34 | `R:instacart/outputs_matched_pair/weighted_common` | Instacart | LightGBM | one w = 1101.60 | default | none | 60 | full | IT:73 | instacart_common_ladder | Supp S8 T5b | raw 0.0009, iso 0.1999, 21.11% at 1.0 | T5b registered (cdb6844); smoke test seen (C11) | 09-15 |
| 35 | `R:instacart/outputs_matched_pair_margin/{weighted,unweighted}` | Instacart | LightGBM | r / 1 | default | none | 60 | full, margins (EB retrain) | IT (`--save-margins`) | instacart_margin (T2) | Supp S8 T2 | byte-identical to the released arrays (C4); margin ranking changes W by −0.0008 | T2 registered | 09-15 |
| 36 | Instacart capsel draws `{weighted,unweighted}_mds5_sub{0..4}` (workstation A; run_meta not on this disk) | Instacart | LightGBM | r / 1 | default | 5 | 60 | 5 × 90% | IT:78 | instacart_capsel_draws, draw_slippage, draw_secondary_metrics | main §6, Fig 3 | dep Δ median 0.0392 (0.0390-0.0395), R1 | PREREG_v2 Exp. A | about 09-18 (handoff); result 09-24 |
| 37 | Instacart `weighted_bfa0`, `weighted_bfa0_mds5` (workstation A; a copy at `C:/dev/regpop_inputs/instacart_weighted_bfa0_mds5`) | Instacart | LightGBM | r | W0 | none / 5 | 60 | full | IT:79-80 | instacart_start_control(_c5); rpop_instacart_mds5 | main §3, Table 1; Supp S8 start control on Instacart | N−W0 dep −0.0253 uncapped, +0.0163 at c=5; W0 rare-tercile recall 0.144 against N 0.056 uncapped | not registered (dated, C40(c)/C41(a)) | copy's run_meta: 2026-09-18 23:33 (machine A) |
| 38 | `T:instacart_product/outputs_mlp/{w1,wr}` (=`R:`) | Instacart | MLP | 1 / r | default | n/a | 20 epochs | full | MLP:44-46 | instacart_mlp_ladder, whatif, metrics | main §3, Supp S-L | W raw 0.0075, iso 0.0813; N raw 0.0559, AUC 0.424 | not registered | 09-08 |
| 39 | `T:instacart_product/outputs_mlp_prior_lr{0.001,0.0003}{,_verifyB}/{w1p,wrp}` (`R:…/outputs_mlp_prior` = lr 1e-3) | Instacart | MLP | 1 / r | prior bias | n/a | 20 epochs | full | MLP:51-52 | instacart_mlp_prior_select (both lr), instacart_mlp_prior_ladder (lr 1e-3) | Supp S8 T1 | N raw 0.0560 = popularity, AUC 0.500 → outcome (b) | T1 registered | 09-15 |
| 40 | MLP seeds 43/44 + `cpu_pod_seed42` (second host / university pod) | Instacart | MLP | 1 / r | default | n/a | 20 | seeds | MLP + code/mlp_seeds.py | instacart_mlp_seeds | Supp S8 MLP seeds | spread table | not registered | 09-13 (JSON) |
| 41 | all-product MLP (49,688 labels; `.npy` memmaps) | Instacart | MLP | 1 / r | default | n/a | 20 | full | thesis `T:instacart_product/train_mlp_posweight.py` | instacart_mlp_all_ladder_w1 / _wr | Supp S7 "all-product MLP" | W AUC 0.810, N AUC 0.444 | not registered | 09-09 (JSON) |
| 42 | MULAN dose-response (no arrays kept) | 11 MULAN sets (emotions, scene, flags, yeast, birds, genbase, medical, enron, bibtex, corel5k, delicious) | lgbm_default (T=200), lgbm_strong (T=100, 15 leaves, λ=1), xgb (T=200, depth 5, **automatic intercept**), logreg, MLP (200 epochs) | 1, √r, r, 10r | LightGBM default; XGBoost weighted prior (see §2a) | none | 200 / 100 / 200 | MULAN train split 70/30 fit/cal, MULAN test | code/learners.py:11-12, 38-57, 124-132; mulan_dose.py:23, 37 | mulan_dose_response, mulan_twin_decision, mulan_cal_stats, mulan_tau_select | Supp S6 full table, S8 "public benchmarks", "decision on the public benchmarks" | 55 cells at w=r: twin ahead 20, weighted ahead 8, within ε 27 | not registered; twin decision D (C37) | about 09-06 to 09-09 (no _meta) |
| 43 | Corel16k001 dose-response | Corel16k001 (153 labels) | as #42 | as #42 | as #42 | none | as #42 | 3,632 / 1,556 / 1,744 | as #42 | mulan_dose_response_corel16k | Supp S8 "Corel16k" | 1,110 s wall time | D | 09-1x (second machine) |
| 44 | MULAN E1b retrain | 11 sets | lgbm_default, lgbm_strong, xgb, logreg, MLP | 1, r | as #42 | none | as #42 | 110 cells | code/run_experiment.py `--part mulan_metrics` | mulan_metrics | Supp S8 "MULAN under four metrics" | 8 collapse cells on MAP@7 | D | 09-12 (ecir_plan) |
| 45 | MULAN τ-selection (narrow and wide) | 11 sets | 5 learners | 1, r | as #42 | none | as #42 | K-fold within the cal split | mulan_dose.py:189-260 | mulan_tau_select(_wide) | Supp S2 Table S6, S8 wide grid | picks listed in Supp | D | arXiv era; wide grid 09-12 |
| 46 | leaf_check | enron, medical, scene | single tree; LightGBM 200 rounds, min_child ∈ {5, 20, 50, 200} | 1, r, 10r, 100r | default | none | 200 | MULAN split | code/leaf_check.py:26, 74 | leaf_check | Supp S4 tables | implementation check | D | 09-06 |
| 47 | synthetic_check | synthetic (L=20, 3 seeds, 1-3 prevalence decades) | xgb (T=200), MLP (40 epochs), logreg, lgbm_small (T=30, 4 leaves), lgbm_large (T=300, 31 leaves, lr 0.1) | r^e, e ∈ {0, 0.5, 1, 1.5} | LightGBM default; xgb automatic intercept | none | 30 / 200 / 300 | 20k / 20k | code/synthetic_check.py:89-160 | synthetic_check | Supp S5 synthetic table | 36 cells | D | 09-06 |
| 48 | dead_label_frequency, mulan_cal_stats, gate_check | MULAN, Santander, Instacart | no training (split statistics / gates) | – | – | – | – | 10 seeds × fractions | mulan_dose.py:355-383 | same-named JSONs | Supp S2, S8 dead-label | – | D | 09-09/10 |
| 49 | Thesis `T:SPP/outputs_real_full`, `outputs_real_2M(_v2)`, `outputs_enhanced`, `outputs_smoke_calib` | Santander (full / 2M / synthetic "enhanced") | OvR LightGBM, 100 estimators (60 in smoke) | none / sklearn `balanced` / scale_pos_weight | default | none | 100 | full / 888 k / 22 k | thesis `T:SPP/train_models.py:43-99` | thesis `metrics_summary.csv` only | not in ECIR | – | thesis | 2026-05-15/16 |
| 50 | Thesis `T:SPP/outputs_uq*` (uq, uq_enhanced, uq_real_2M, _h_pilot, uq_real_full_signfix, uq_regen) | Santander | WGBoost (4 particles, 30 iter) + LightGBM spw (60 trees) | spw / none | default | none | 60 | full (regen) | thesis `run_uq.py` | santander_ladder `W_wgboost`, `S_orig_lgbm_spw`; santander_calsize `W`; slate_max_bias | Supp Table S1/S4 (the "earlier run" and \Wm, "Wasserstein gradient boosting") | S_orig raw 0.1201, iso 0.7836; WGBoost raw 0.7759, iso 0.8278 | thesis / arXiv | 05-15 to 08-05 |
| 51 | Thesis `T:SPP/outputs_lgbm_baseline` | Santander | LightGBM, 100 trees, feature + bagging subsampling, per-label seeds | 1 | default | none | 100 | full | thesis `train_lightgbm_baseline.py` | santander_ladder `Nh_lgbm_unweighted_100`, bootstrap `Nh_*` | Supp Table S4 (\Nhm) | raw 0.8063, iso 0.8202 | arXiv | 05-21 |
| 52 | Thesis `T:SPP/outputs_cc`, `outputs_cc_enhanced`, `outputs_cc_real_2M` | Santander (2M) | classifier chains / ECC (4 chains), 60-80 estimators | – | – | none | 60/80 | 888 k | thesis `run_cc.py` | thesis CSV | not in ECIR | – | thesis | 05-15/16 |
| 53 | Thesis `T:SPP/outputs_cal_extra*` (L24_lgbm, L24_lgbm_spw, L24_wg_signfix, br, lgbm, extended, cal_compare_full); `T:instacart_calibration`, `T:instacart_aisle/outputs_cal_extra{,_nobal}` | Santander L24; Instacart department (21 labels) / aisle (134) | LightGBM ± spw (100 trees), WGBoost, BR | spw / none / is_unbalance | default | none | 100 | full | thesis `run_extra_calibrators.py` | thesis `compare_summary.csv` | not in ECIR (Instacart aisle/department frozen as "not for the paper") | L24 spw: raw MAP@7 0.120; per-label iso 0.501, Platt 0.495, temperature 0.129, beta 0.207, global Platt 0.122, pooled iso 0.260 | thesis | 05-22 |
| 54 | Thesis `shrinkage_l2/_pilot`, `prev_var_sweep`, `regen`, `bootstrap_ci`, `T:slate_max_bias`, `T:w_regime_generality` (MEKA: emotions, yeast, enron, medical), `T:instacart_w_witness`, `T:mulan_fallback_check`, `T:pooled_iso_reproduction`, `T:synthetic_regime_sweep`, `T:wgboost_audit` | various | WGBoost, LightGBM spw, MLP | various | – | none | – | – | thesis scripts | thesis JSON/CSV (e.g. `slate_max_bias/results/santander_slate_bias.json`: S_lgbm_spw, W_wgboost, N) | not in ECIR (instacart_w_witness frozen and deprecated) | – | thesis | 05-24 to 09-06 |
| 55 | Thesis binary tasks: `bank_marketing_*`, `securities_real`, `hm_personalized_proxy`, `uncertainty_gate_refinement`, `open_data_sales_allocation` | binary, not one-vs-rest top-K | LightGBM / WGBoost / MLP | some class weights; Bank "base-rate prior" WGBoost start (calibration_2x2) | symmetric vs logit(π) prior (Bank) | – | – | – | thesis | thesis outputs | not in ECIR | – | out of scope | May to Jul |
| 56 | Factorial (SEALED, listed from code only): Santander LightGBM `fx_{w,w0,n}_c{0.3,0.7,1,2,5,inf}_{full,h0..h4}` (108); XGBoost the same; four benchmarks (108 each); bookmarks; Instacart `fx_{w0,n}_cinf_h*` (v4), `fx_w_cinf_h*` (v5), `fx_n0_cinf_h*` (v6); `fx_{wh,w0h}_*` √r (v6) | – | – | – | – | – | checkpoints 60..600 (XGBoost 300) | full + 5 × 50% | ST:130-148; SX:79-85; IT:87-102; code/mulan_factorial.py | sealed | placeholders in main §6 | not opened | PREREG_v4-v6 | 09-24/25 |

Configs defined in code but never trained or found on disk:
- XGBoost PREREG_v2 draws at caps other than 2 (SX:67 defines all five caps; only mds2 draws exist in `outputs_capsel_draws_xgb`).
- The capped MULAN learners `lgbm_default_mds2`, `lgbm_strong_mds2`, `xgb_mds2` (learners.py:127-129; C39).
- T1b and T7 (C10, C17).
- The Santander draw-0 machine-sensitivity pair on workstation A (C40(c)). It had to start before 09-22 12:00 JST (handoff 2026-09-19). No result file exists, and whether it was trained cannot be verified from this disk.

---

## 2. Special sections

### (a) W0 and N0 (same-start) arms
1. **Santander LightGBM W0** (#11, #12, #14):
   - full data, uncapped and at c = 1, 2, 5;
   - five 90% draws at c = 2, the registered start control (Δ0 R3, 0.0032 to 0.0042 dep);
   - second computations in `_run2`.
2. **Santander LightGBM N0:**
   - c = 1, 2, 5 on the full data are scored (capsel_extra: N0−W0 −0.0004 / −0.0023 / −0.0025 dep; ts −0.0043 / −0.0069 / −0.0072).
   - **Uncapped N0 (#15) and the five c = 2 N0 draws (#16), each computed twice, were never scored.**
3. **Santander XGBoost:**
   - W0 = automatic intercept, uncapped and c = 2 (#23): N−W0 −0.0033 / +0.0034.
   - N0 at c = 2 (#24): N0−W0 +0.0034.
   - **The uncapped XGBoost N0 (#25) was never scored.**
4. **√r at margin 0** (#17): `weighted_sqrt_bfa0_mds2`. This is not the √r weighted prior, which would be logit(π)/2.
5. **Instacart W0**, uncapped and c = 5 (#37), from workstation A: N−W0 −0.0253 and +0.0163 dep. It is also R-POP's Instacart W0. **There is no Instacart N0 outside the sealed factorial** (confirmed: no `unweighted_bfa0` on disk or in any result file).
6. **Implicit W0-type starts not labelled as such anywhere.** Every XGBoost learner that sets `scale_pos_weight` without a base margin starts at the weighted prior (XGBoost 3.2's automatic intercept, Supp S8 "The shared initial score"; C33(a)). That covers:
   - the MULAN `xgb` cells at w = √r, r and 10r (#42, #43, #44) on all 11 datasets and Corel16k001, including three of the four factorial benchmarks' earlier runs;
   - the synthetic study's `xgb` (#47).

   The result files record no library version. requirements.txt pins xgboost 3.2.0.

   These cells show the start contrast on public data. Example (mulan_dose_response):
   - at w = r no `xgb` cell stores cells ≥ 1−1e-9;
   - default-start `lgbm_default` stores 7.7% on corel5k and 3.1% on delicious (raw 0.000 and 0.001);
   - `xgb` at w = r has raw 0.138 and 0.176 there.

   The confound: learner and depth differ.
7. **Factorial W0/N0 arms (sealed):** `fx_w0_*`, `fx_w0h_*`, Instacart `fx_n0_*`.

### (b) √r and other non-r weights

**Santander:**
- √r uncapped (#5, and its retrain); √r at c = 2 from both starts (#17);
- 10r (#6); common weight 2598.8 (#7).
- ir_normalization also scores √r and 10r (not shown in the paper).
- Thesis: sklearn `class_weight='balanced'` (#49), a different normalization with the same ratio.

**Instacart:** common weight 1101.6 (#34).

**Public benchmarks and synthetic data:**
- MULAN: w ∈ {1, √r, r, 10r} × 5 learners (#42 to #44); at √r, 6 of 55 cells cost more than 0.05 and none halves.
- leaf_check: {1, r, 10r, 100r} (#46).
- Synthetic: r^0.5 and r^1.5 (#47).

**Sealed:** PREREG_v6 √r arms Wh/W0h (#56).

### (c) More than 60 trees, or early stopping
- Santander LightGBM c = 2 at T = 300 / 600 (#18).
- Instacart uncapped W/N at T = 200 / 400 / 600 (#33; 400 and 600 raw only).
- MULAN: lgbm_default 200, lgbm_strong 100, xgb 200 (#42 to #45, including corel5k, bibtex, enron, corel16k001).
- leaf_check LightGBM 200 rounds (#46).
- Synthetic lgbm_large 300 and xgb 200 (#47).
- Thesis Santander LightGBM at 100 trees (#49, #51, #53) and ECC at 80 (#52).
- Factorial checkpoints to 600 (XGBoost 300), sealed.

**Early stopping:** no booster run used it. The only `early_stopping=True` is the thesis sklearn `MLPClassifier` pipeline (`T:SPP/train_models.py:219`; ported in `code/santander_train/train_models.py:269`). The ECIR MLP runs record `early_stopping: False`.

### (d) Repeated-draw runs
- Santander uncapped 90% draws, seeds 0 to 5 (#4; 0-2 on 09-08, 3-5 = P4).
- Instacart uncapped 90% draws, seeds 0 to 2 (#32).
- PREREG_v2 90% draws, seeds 0 to 4, with the same masks as the uncapped draws (v2 §4):
  - Santander LightGBM: W and N at five caps, W0 and N0 at c = 2;
  - XGBoost: W and N at c = 2;
  - Instacart: W and N at c = 5.
- MLP seeds 43 and 44 on both datasets, plus Instacart `cpu_pod` seed 42 (#28, #40).
- Resampling of calibration rows (no retraining):
  - calsize (fractions 0.3 to 0.03 × 5 seeds);
  - dead_label_frequency (10 seeds);
  - MULAN τ K-fold.
- Synthetic seeds 0 to 2 (#47).
- Customer-level runs: T3 customer-grouped calibration split (santander_custsplit, |Δ| 0.0004), the customer-cluster bootstraps (twins_bootstrap_customer, the capsel draws), and slippage_bootstrap.
- Sealed: the factorial's 50% draws h0 to h4 (seeds 10 to 14).

### (e) Calibrator variants

**Ladder rungs** (every `*_ladder.json`):
- per-label isotonic with identity, prior or exclude fallback;
- pooled (shared) isotonic;
- per-label intercept offset, Platt and beta;
- in-sample oracle isotonic;
- Elkan inversion with the known w;
- label-free prior-matching shift.

**Other calibrator comparisons:**
- MULAN supervised offset and the τ rule (per-label vs shared).
- Protocols: deployment vs test split; T3 customer split; calsize.
- IR normalizations: standard, sum, z-score (ir_normalization).
- G1a: row-dependent L2 stacker and separable LR ("sepLR"), on Santander and Instacart.
- G3a: frontier α ln w_j, p/π, p·w.
- Thesis (#53): per-label temperature, global Platt, global temperature, beta, pooled isotonic on LightGBM with and without spw at 100 trees, WGBoost and BR.
- slate_max_bias: pooled isotonic fitted on all cells vs on the selected cells.

### (f) MULAN and other public benchmarks
- #42 to #47 above. Learners: two LightGBM configurations (default start), XGBoost (automatic intercept, i.e. weighted-prior start), logistic regression, MLP. Weights: 1, √r, r, 10r (leaf: up to 100r). All uncapped; no MULAN run has a cap.
- Thesis: `w_regime_generality` part 4 (MEKA emotions, yeast, enron, medical), `mulan_fallback_check` (medical), `pooled_iso_reproduction` (scene).
- Sealed: the four benchmarks and bookmarks. No earlier bookmarks run exists (grep over results and thesis code).

### (g) Trained but never scored
- #15: Santander LightGBM uncapped N0, ×2 computations.
- #16: five c = 2 N0 draws, ×2 computations.
- #25: XGBoost uncapped N0.
- #20: the 10 clamped-intercept XGBoost arms.
- #5 retrain: `capsel_draws{,_run2}/weighted_sqrt` has no canonical result; its value appears only in C34 and the Supp text.
- #10: calibrated same-cap N−W at c ∈ {0.3, 0.7, 1, 5} in the 5 Santander draws. Only raw, slippage and validation scores exist.
- #33: Instacart T = 400 / 600 ladders; only the raw curve exists.
- `T:SPP/outputs_mlp_seed43/w1`: empty directory, an abandoned run of 09-13.
- `_run2` / `verifyB` directories: compared by hash only, by design.
- The workstation-A machine-sensitivity pair: status unknown, no result.

### (h) Scored but not reported in the ECIR paper
1. **MULAN XGBoost cells as weighted-prior starts** (in mulan_dose_response.json).

   The paper describes XGBoost as default-start ("Our XGBoost runs set the default start as a base margin", main §2), and C31's `nMulanBoostPosSlip` pools these cells with default-start LightGBM.

   Could strengthen: yes. They give a public-data, 11-dataset view of "from the weighted prior no saturation", confounded by learner. They also call for a correction of the pooled count's wording.
2. **The rest of capsel_extra.json:**
   - rare-tercile recall of every arm in the 2×2 at c = 1, 2, 5, √r and XGBoost (e.g. c = 2 dep: N0 0.620, W0 0.627, N 0.647, W 0.613);
   - round budget: T = 300 W 0.640 vs N 0.680; T = 600 0.653 vs 0.680;
   - the test-split values of every start contrast (only `StartSharedTsMax` is printed);
   - interaction and one-sided W_cal − N_raw for every variant.

   Could strengthen: yes. These give full-data references for the co-primary rare-label utility at longer budgets and same starts.
3. **G1a Instacart contrast C3 (N_stacker − N_iso = −0.0069 [−0.0076, −0.0062])** and C1 (+0.0004).

   C42(f) left C3 open. Could strengthen the separable-map discussion: the stacker hurts the Instacart twin.
4. **santander_ir_normalization √r and 10r arms**, and the santander_deploy deployment-protocol values of √r and 10r. Minor.
5. **Per-measure values of draw_secondary_metrics** (only the agreement count is printed), and **Experiment B's validation raw MAP@7 by cap per draw.** Minor, descriptive.
6. **Thesis calibrator families (#53):**
   - per-label temperature leaves the spw booster near raw (0.129 vs 0.120) while per-label isotonic gives 0.501.
   - Global Platt and temperature: 0.122.

   Could add a further separable family to Proposition 2's evidence, but on a thesis configuration (100 trees), not the released pair.
7. **slate_max_bias** (thesis; top-K selection bias amplified by S) and the **thesis `balanced`-weight runs** (#49): unreported, low relevance.
8. **WGBoost ladder values** (#50) appear only as a supplement table row. The instacart_t200 `whatif` and `tie` files are partly printed.

Counts:
- 349 run_meta files outside forbidden paths.
- 56 arm families in §1: 48 ECIR-era (including the sealed factorial as one row), 8 thesis-era or out of scope.
- 6 families trained but never scored, plus 2 partial.
- About 9 scored-but-unreported items.

---

## 3. Registrations and deviation records: omissions and misstatements

1. **PREREG_v6 §0(iv), N0.** "An unweighted booster started at margin 0 (N0) exists on Santander at c = 2, on the full data (N0 minus W0 −0.0023…) and on PREREG_v2's five 90% draws." It omits:
   - N0 at c = 1 (−0.0004) and c = 5 (−0.0025), both printed in Supp S8 (`StartLgbmCOneShared`, `StartLgbmCFiveShared`);
   - the XGBoost N0 at c = 2 (+0.0034, printed as `StartXgbShared`);
   - the trained uncapped N0 arms (LightGBM ×2, XGBoost), never scored;
   - under the test-split protocol, the weighted arm is ahead beyond the margin at c = 2 and c = 5 (up to −0.0072).

   It also does not say that the five N0 draws were never scored ("exists" is accurate only in the training sense).
2. **PREREG_v6 §0(iv), √r.** "nothing started at logit(π_j) + ln w_j for this weight". The MULAN `xgb|w=sqrt(r)` cells (on 11 datasets including corel5k, bibtex, enron, plus Corel16k001) and the synthetic `xgb` at exponent 0.5 used XGBoost's automatic intercept, which is the weighted prior. The learner is different, but the sentence is unqualified.

   The list of √r results also omits the synthetic study (exponents 0.5 and 1.5) and the √r scores in santander_ir_normalization / santander_deploy.
3. **PREREG_v4 §0(iv).** "Nothing about any configuration of section 2 … not at T above 60 other than the two full-data T = 300/600 runs."
   - **(a)** Section 2's Santander full-fit arms at the 60-tree checkpoint repeat existing full-data T = 60 arms: the same rows (FX_DRAWS "full" = no subsample), learning rate, leaves and seed. These are:
     - LightGBM: W at all caps and uncapped; N at all caps and uncapped; W0 at c ∈ {1, 2, 5, ∞};
     - XGBoost: W at all caps; N at {0.3, 1, 2, 5, ∞}; W0 at {2, ∞}.

     W's validation raw MAP@7 by cap (cap_select_validation.json: c = 2 on both learners) already fixed W's B60 selection over the capped grid. The twin's per-draw validation choice (c = 5 in every 90% draw) was known from Experiment B.
   - **(b)** Runs with T > 60 other than those two existed: Instacart W/N at T = 200 / 400 / 600 (printed in the supplement); MULAN LightGBM 200/100 and XGBoost 200 on the same four benchmarks (earlier 70/30 split); leaf_check 200 rounds; synthetic 300. §0(i) covers the printed ones; (iv) as written is inexact.
4. **PREREG_v4 / v5 / v6 §0 (start).** None discloses that the earlier MULAN (and synthetic) XGBoost weighted cells were weighted-prior starts, i.e. W0-type evidence on the benchmarks relevant to Q2.

   **PREREG_v2 §0** "no W0 (start-at-weighted-prior) value had been computed" is true for its settings S1 to S3 only.
5. **PREREG_v2 §0 (prior information).** It lists only the full-data gaps at the selected caps and the validation raw MAP@7 by cap. It omits:
   - the full-data twin gaps at the non-selected caps (Santander 0.3/0.7/1/5; XGBoost 0.3/1/5; Instacart 0.3/1), which C22 records and on which Experiment B and own-cap bear;
   - the uncapped deployment-protocol values of W and N (santander_deploy / instacart_deploy 09-09, *_metrics `deploy` 09-12), so "no deployment-protocol twin value" holds for capped twins only;
   - that the uncapped arms on the same draw masks (seeds 0 to 2, and 3 to 4 via P4 on 09-16) had been scored.

   The paper's Table 2 row ("the full-data gaps at the selected caps") is shorter still and omits the validation-by-cap values that v2 itself discloses.
6. **C37(a).** "N0 … completes the 2x2 … at c = 2 and in the five draws". The draw half of the 2×2 was never computed. Neither C37 nor C39's corrections record that uncapped N0 and the N0 draws are unscored. C41 and PREREG_v6 then cite them as existing.
7. **C40(c)** names a Santander draw-0 machine-sensitivity pair on workstation A. No later record (C43, handoffs, results) states whether it ran or what it gave.
8. **C34** quotes the √r retrain's raw MAP@7 (0.6880) and share at 1.0 (0.307%), but no canonical result file or `_meta.inputs` contains `capsel_draws/weighted_sqrt`. The computation is unpinned.
9. **C31 and main §2.** `nMulanBoostPosSlip` (13 of 33 "uncapped booster cells") mixes default-start LightGBM with automatic-intercept (weighted-prior) XGBoost cells. The main text says "Our XGBoost runs set the default start as a base margin", which is true only for the Santander XGBoost runs.
10. **PREREG_v5 §0(v)** lists, for Instacart, only the released uncapped W and the full-data W0 run. It omits the other known default-start uncapped W results: 90% draws, T = 200 to 600, the common weight, the margin retrain. They are covered only indirectly through v4 §0(i) "everything in the paper".
11. **PREREG_v1 §0 and v3 §0.** No omission found beyond what the v3 addendum already corrects (the printed tail-utility descriptives). T1b, T7, P2 and C1 are recorded as not run, and no downsampling code exists.
