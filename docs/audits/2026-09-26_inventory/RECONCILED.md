# RECONCILED: one verified inventory of the class-weight experiments, and the run decisions (2026-09-26)

Reconciler's pass over `inventory_A.md`, `inventory_B.md`, `codex_audit.md`, `codex_ws/inventory_C.md` and the two
mechanical run_meta listings. Every claim below cites a file and line, a run_meta folder (through the listings or the
file itself), or a canonical JSON key that this pass opened. Nothing sealed was opened: no path under
`C:/dev/msc-thesis/experiments/` containing "factorial", nothing in `fx_results` or `fx_logs`, nothing under G:/.
No metric was computed from an array. A few numbers below are differences or counts of values already stored in
canonical JSON files; each is marked **re-aggregation** and is descriptive. Besides the permitted sources I read, as
plain text, the queue shell scripts `C:/dev/capsel_run_2026-09-24/fx_queue_*.sh` (configuration lists and wait
conditions only, no outputs) to see how the queues are chained.

Abbreviations. REPO = `C:/dev/odds-shift-slippage` (branch ecir27, HEAD 71c0f89). CAN = `REPO/artifacts/results/canonical/`.
SPP = `C:/dev/msc-thesis/experiments/santander_product_proxy/`, IP = `.../instacart_product/`. ST, SXG, IT = the trainers
`REPO/code/santander_train/train_matched_pair.py`, `.../train_matched_pair_xgb.py`, `REPO/code/instacart_train/train_matched_pair.py`.
DEV = `REPO/prereg/deviations.md` (rows C20-C54 sit on line *n*+36, C1-C19 on line *n*+27). MAIN, S8, SUPP = `C:/dev/oss-d13/publications/ecir/`
`main.tex`, `supplement_extra.tex` (inlined as Supp. S8), `supplement.tex` (S1-S7, S9). AW = workstation B (this
machine), EB = workstation A. AWL / EBL = the listings `inventory_aw_mech/inventory_aw.json` / `inventory_eb/inventory_eb.json`.
W = weighted (w = r = n-/n+), default start logit(pi); W0 = same weight at its weighted prior (margin 0 for w = r);
N = unweighted twin, default start; N0 = unweighted at margin 0; Wh/W0h = sqrt(r) from the two starts. Gaps are twin
minus weighted unless both arms are named. dep = deployment protocol, ts = test-split protocol.

---

## Summary (one page)

**Decisions on the queued and planned runs**

| # | run | decision | one-line reason |
|---|---|---|---|
| 1 | v4 Santander XGBoost (not started) | **KEEP** as registered (draws only at the selected cells, PREREG_v4_factorial.md:108-110) | the only budget-tuned run of the second library and a registered primary setting; cancelling it after four v4 results were opened would read as outcome-driven |
| 2 | v5 bookmarks (running) | **KEEP** | no bookmarks model existed (PREREG_v5_factorial.md:20-21); the only setting whose test set can reach R3; a mid-run shrink saves an unmeasured, partly sunk amount |
| 3 | v5 Instacart W (not started) | **KEEP, moved to the end of the EB queue** | no new estimand (full data: twin ahead by 0.0294 dep; three 90% draws: +0.0247/+0.0262/+0.0259 ts), but its category fills registered abstract slots (PREREG_v5:55-56, C48, C53); cancelling costs more integrity than the 12-18 EB hours it would save, which bind nothing once it runs last |
| 4 | v6 (a) Wh/W0h, Santander LightGBM + 4 benchmarks | **SHRINK** Santander LightGBM only: draws at the selected cells (PREREG_v4 section 8's XGBoost procedure); the four benchmarks as registered | W0h at its own weighted prior has never been run on LightGBM; at least 40 of Santander's 60 draw fits are read by no registered analysis (factorial_analysis.py:14-24, :510-514) |
| 5 | v6 (b) Instacart N0 (not started) | **KEEP, first after v4 on EB** | no Instacart N0 exists anywhere (EBL, AWL, CAN); the only new same-start comparison on the 4,000-label data; its reading must carry C41 (b)'s asymmetry |
| 6 | v7 E3 (draft) | **CANCEL** (do not commit PREREG_v7; its queues exit without a committed plan, fx_queue_aw_v7.sh:27, fx_queue_eb_v7.sh:27) | Santander's 60-tree cells repeat trained arrays; N0 and W0 are cap-invariant at c >= 2, so the cap grid is nearly degenerate; on the four benchmarks the W0 side is known and R3 unreachable; it can change no registered verdict |

**EB order.** v4 Instacart (running) -> v6 (b) N0 -> v6 (a) four benchmarks -> v5 Instacart W. This needs one short
execution-order deviation, because PREREG_v6_factorial.md:108 fixes "(b) on workstation A after PREREG_v5's Instacart
configurations"; file it before the EB v4 queue ends and before any Instacart factorial output is opened. No
configuration, seed, draw or rule changes; each configuration is deterministic given its seed.

**Cut-off.** PREREG_v4's registered training cut-off is **2026-10-01 12:00 JST** (PREREG_v4_factorial.md:118), not
10-02 (that is v5/v6: PREREG_v5:70, PREREG_v6:112). It governs v4 Santander XGBoost, which waits behind the v4
LightGBM draws on AW.

**Three most important corrections** (section B; each needs a correction deviation, registered files unchanged)
1. **The N0 record.** C37 (DEV:73) says the N0 arms "complete the 2x2 ... in the five draws" and were "reported":
   the five N0 draws and the uncapped N0 were trained twice and never scored (no script reads them:
   capsel_extra.py:172-205, capsel_draws.py:286-291; no CAN file names them). The XGBoost "N0" is not a same-start
   control: XGBoost's automatic intercept for the unweighted arm is logit(pi_j) (run_meta per_label intercept_logit
   of SPP/outputs_capsel_extra_xgb/*), and its c = 2 metrics equal the twin's to full precision
   (`capsel_extra.json /initial_score_variants/xgb_c2/N0_minus_W0` = `/start_control_full/xgb_c2/N_minus_W0`).
   PREREG_v6 0(iv) (lines 28-29) and the v7 draft 0(iii) repeat the gaps; the draft states N0-draw "values in the
   supplement" that do not exist.
2. **PREREG_v4 0(iv) (lines 22-23) is false for the Santander full-fit 60-tree cells.** They have the configuration of
   arrays trained earlier (most on workstation B); among the five finite caps W's 60-tree choice (c = 2) and the twin's
   (c = 5 in 5 of 5 90% draws) were known, so unless an uncapped cell wins on validation Santander LightGBM's B60
   primary comparison is PREREG_v2's own-cap secondary (R1, 0.0162-0.0239) on other rows.
3. **XGBoost start labels on the public benchmarks.** The MULAN XGBoost learner passes scale_pos_weight with no base
   margin (learners.py:49-53), so at w = r it starts at margin 0, the weighted prior, under any XGBoost version.
   MAIN:116 ("Our XGBoost runs set the default start as a base margin") and S8:216 ("our runs override it") are false
   for those cells; C31's pooled count (13 of 33 booster cells lose more than predicted, S8:341) mixes 22
   default-start LightGBM cells with 11 weighted-prior XGBoost cells (4 of the 13); PREREG_v2's "no W0 value had been
   computed" (line 11) and PREREG_v6's "nothing started at logit(pi_j) + ln w_j for this weight" (line 30-31) need scope.

**Most valuable scored-but-unused results** (section D)
- Two **registered** PREREG_v2 secondaries never printed (PREREG_v2_capsel.md:63-64): the calibration interaction
  (Santander LightGBM +0.0145 to +0.0226 dep; XGBoost +0.0224 to +0.0262; Instacart +0.0335 to +0.0339) and
  W_cal - N_raw, **negative in all 30 draw x protocol cells**: the raw twin beats the calibrated weighted arm in every
  draw of all three settings.
- **W0 is cap-invariant, W is not** (re-aggregation, single runs): calibrated dep MAP@7 of W0 at c = 1, 2, 5, uncapped
  0.8236-0.8244; of W 0.6541-0.8242 over the same caps; Instacart W0 0.2818 / 0.2816 (uncapped / c = 5).
- **Round budget closes MAP@7 but not rare-label recall**: at T = 300 / 600 the twin leads by +0.0008 / +0.0021 MAP@7
  but by 0.040 / 0.027 in rare-tercile recall@7 (0.680 vs 0.640 / 0.653), above the factorial's 0.02 margin.
- **MULAN XGBoost at w = r (weighted-prior start): no saturated cell on any of 12 datasets**, against 4 of 11 datasets
  for default-start lgbm_default; but calibrated, the twin still leads in 5 of its 11 cells (confounded by learner).

**Trained but never scored: score nothing.** Each candidate is predictable from stored values, a repeat on other rows,
superseded, or identical to a scored arm (section D2). **Coverage** (section A2): AW 396 folders = 317 mapped + 79 out of
scope + 0 unexplained (278 run_meta = 273 + 5 + 0); EB 192 folders = 97 + 95 + 0 (81 run_meta = 71 + 10 + 0). **Extended sweep** (section A2b): 6,477 readable run_meta of 1,108 distinct contents + 3 unreadable, and 280 evidence directories without a run_meta, from C:/dev, user folders, scratchpads, G: and Git history: every one is an A1 run, a copy or earlier version of one, a smoke or tooling check, or out of scope; 0 unexplained. One real experiment was missing, only in Git: a CatBoost class-weight pair of 2026-05-25 at smoke scale (new row G01); it changes no decision and no correction.

---

## A. The verified inventory

### A1. One row per trained arm family

Columns as requested; "machine" = where its run_meta sits (AWL/EBL); dates are run_meta `generated_at` (UTC).
Registered = decided by a registered rule; descriptive = everything else.

| id | dataset | learner | arm | weight | start | cap | T | rows / draws | machine | output folder | run_meta date | config | scored where (CAN key) | reported where | key value (source) | reg. / descr. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S01 | Santander | LightGBM | W, N | r / 1 | default | none | 60 | full, 8,248,933 rows | AW + EB (same stamps) | SPP/outputs_matched_pair/{weighted,unweighted} | 09-07 04:26 / 04:21 | ST:62-63 | santander_ladder.json /S_lgbm_spw, /N_lgbm_unweighted; santander_deploy.json /weighted, /unweighted | MAIN:112, 128, Table 1 (MAIN:145-147); SUPP S1-S7 | raw W 0.1174, N 0.8077; ts iso W 0.7839, N 0.8195 (santander_ladder.json); dep iso W 0.7803, N 0.8184 (santander_deploy.json .../per_label_iso_prior/map7) | descriptive (released pair) |
| S02 | Santander | LightGBM | W | r | default | 0.3, 0.7, 1, 2, 5 | 60 | full | AW + EB | .../weighted_mds{c} | 0.7, 2: 09-07; 0.3, 1, 5: 09-08 | ST:64-69 | santander_capsweep.json; cap_select_validation.json /learners/santander | MAIN:130, Fig. 2; SUPP:281 | validation raw 0.6416 / 0.6493 / 0.6603 / 0.7870 / 0.7343, c = 2 selected (cap_select_validation.json .../validation_raw_map7_by_cap) | selection registered (T6); arms descriptive |
| S03 | Santander | LightGBM | N | 1 | default | 0.3, 0.7, 1, 2, 5 | 60 | full | AW | .../unweighted_mds{c} | 09-11 22:53-23:04 | ST:87-91 | santander_capsweep_twins_bootstrap(_customer).json | MAIN:130, 195; S8:303 | c = 2: twin - W ts +0.01456 [0.01322, 0.01585] (cap_select_validation.json /learners/santander/twin) | descriptive, dated (C28) |
| S04 | Santander | LightGBM | W | sqrt(r); 10r | default | none | 60 | full | AW + EB | .../weighted_sqrt, .../weighted_10r | 09-08 07:25 / 07:32 | ST:70-71 | santander_ladder.json /S_weighted_sqrt, /S_weighted_10r; santander_deploy.json | S8:272, 320 | sqrt(r) raw 0.6876, ts iso 0.8064; 10r raw 0.0357, ts iso 0.7720 (santander_ladder.json) | descriptive (C31) |
| S05 | Santander | LightGBM | W | one w = 2598.8 | default | none | 60 | full; second computation | AW | .../weighted_common, SPP/outputs_matched_pair_verifyB/weighted_common | 09-15 14:38 / 14:40 | ST:94 | santander_common_ladder.json | MAIN:128; S8:410 | 10.67% of cells at 1.0 (numbers.tex `\nScommonSatOne`) | T5 registered |
| S06 | Santander | LightGBM | W, N | r / 1 | default | none | 60 | 90% draws, seeds 0-2 | AW + EB | .../{weighted,unweighted}_sub{0,1,2} | 09-08 07:39-08:15 | ST:72-77 | santander_seeds.json /summary | SUPP:320 | ts iso W 0.7889 / 0.7853 / 0.7909, N 0.8188 / 0.8166 / 0.8194 (santander_seeds.json /summary/*_per_label_iso_prior_te) | descriptive |
| S07 | Santander | LightGBM | W, N | r / 1 | default | none | 60 | 90% draws, seeds 3-5 (P4) | EB only | .../{weighted,unweighted}_sub{3,4,5} | 09-16 05:40-06:03 | ST:79-84 | santander_odds_share_draws.json (raw and what-if only) | MAIN:124, 128; S8:466 | promised-shift share 0.176-0.229 over six draws (santander_odds_share_draws.json /odds_shift_share) | P4 registered (PREREG_v1 section 5), descriptive |
| S08 | Santander | LightGBM | W, N with margins | r / 1 | default | none | 60 | full | AW | SPP/outputs_matched_pair_margin/* | 09-12 10:30 / 10:23 | ST:190, 423-425 | santander_margin.json /recovery | S8:63 | ranking W by margin changes MAP@7 by -0.0106 (/recovery/S_delta_map7_te/m64) | descriptive (E6) |
| S09 | Santander | LightGBM | W, N | r / 1 | default | 2 | 60 | 90% draws 0-4 + full reference; second computation | AW | SPP/outputs_capsel_draws{,_run2}/{weighted,unweighted}_mds2{,_sub0-4} | 09-17 15:39-16:16 (run2 18:10-18:47) | ST:100 | santander_lgbm_capsel_draws.json /summary_A | MAIN:226; S8:349-372 | dep Delta 0.0164-0.0242, R1 (/summary_A/deployment) | **registered** (PREREG_v2 Exp. A) |
| S10 | Santander | LightGBM | W, N | r / 1 | default | 0.3, 0.7, 1, 5 | 60 | 90% draws 0-4 (40 arms); second computation | AW | .../*_mds{0.3,0.7,1,5}_sub* | 09-17 20:41-22:21 (run2 09-18 23:11 to 09-19 00:54) | ST:100 | santander_lgbm_capsel_draws.json /experiment_B_and_own_cap; santander_lgbm_draw_slippage.json /over_draws_by_cap | S8:372 | W selects c = 2, twin c = 5 in 5 of 5; own-cap Delta 0.0224 / 0.0220 / 0.0231 / 0.0239 / 0.0162 (/experiment_B_and_own_cap/*/own_cap_deployment/delta/point). Calibrated same-cap W vs N at c != 2: never computed | **registered** secondary (B, own-cap) |
| S11 | Santander | LightGBM | W0; retrained W, N | r / 1 | W0 margin 0 (= weighted prior) | none, 2 | 60 | full; second computation | AW | .../outputs_capsel_draws{,_run2}/{weighted_bfa0, weighted_bfa0_mds2, weighted, unweighted} | 09-17 16:08-16:19 | ST:102-103 | capsel_extra.json /start_control_full/lgbm_* | MAIN:145-155; S8:278-280 | N - W0 dep -0.0058 uncapped, +0.0035 at c = 2; W0 0.0% at 1.0 (/start_control_full/lgbm_uncapped_released_pair, /lgbm_c2_released_pair) | **registered** full-data W0 contrasts (PREREG_v2:48-49), computed before T_a (C41 (a)) |
| S12 | Santander | LightGBM | W0 | r | margin 0 | 2 | 60 | 90% draws 0-4; second computation | AW | .../weighted_bfa0_mds2_sub{0-4} | 09-17 16:21-16:32 | ST:101 | santander_lgbm_capsel_draws.json /summary_W0 | MAIN:226; S8:372 | N - W0 dep 0.0032-0.0042, R3 (/summary_W0/deployment/N_minus_W0) | **registered** secondary |
| S13 | Santander | LightGBM | W0, N0 | r / 1 | margin 0 | 1, 2, 5 | 60 | full; N0 c = 2 computed twice, the rest once | AW | SPP/outputs_capsel_extra/{weighted,unweighted}_bfa0_mds{1,5}, unweighted_bfa0_mds2 (+run2) | 09-18 07:33-09:21 | ST:112, 115-118 | capsel_extra.json /initial_score_2x2, /initial_score_variants/lgbm_c1, lgbm_c5 | S8:278, 282 | N0 - W0 dep -0.0004 / -0.0023 / -0.0025; ts -0.0043 / -0.0069 / -0.0072 (c = 1 / 2 / 5) | descriptive (C37); the c = 1 N0 may be degenerate (B19) |
| S14 | Santander | LightGBM | N0 | 1 | margin 0 | none | 60 | full; second computation | AW | .../outputs_capsel_extra{,_run2}/unweighted_bfa0 | 09-18 07:31 / 07:47 | ST:111 | **never** (capsel_extra.py:172-205 reads no uncapped N0) | not reported | - | descriptive, trained not scored |
| S15 | Santander | LightGBM | N0 | 1 | margin 0 | 2 | 60 | 90% draws 0-4; second computation | AW | .../outputs_capsel_extra{,_run2}/unweighted_bfa0_mds2_sub{0-4} | 09-18 07:36-08:01 | ST:121 | **never** (capsel_draws.py:286-291 reads W0 draws only) | not reported | - | descriptive, trained not scored |
| S16 | Santander | LightGBM | W (sqrt(r)) at default and at margin 0 | sqrt(r) | default; margin 0 (not sqrt(r)'s prior) | 2 | 60 | full | AW | .../outputs_capsel_extra/weighted_sqrt{,_bfa0}_mds2 | 09-18 09:23 / 09:26 | ST:119-120 | capsel_extra.json /initial_score_variants/lgbm_sqrt_c2 | S8:282 | N - W +0.0017; N0 - (sqrt(r) at 0) -0.0036 dep | descriptive (C37) |
| S17 | Santander | LightGBM | W | sqrt(r) | default | none | 60 | full; second computation | AW | .../outputs_capsel_draws{,_run2}/weighted_sqrt | 09-17 22:23 / 22:26 | ST:70 | none in CAN (values only in DEV:70) | S8:274 | raw 0.6880 vs released 0.6881; 0.307% vs 0.282% at 1.0 (DEV:70) | descriptive (C34), unpinned |
| S18 | Santander | LightGBM | W, N | r / 1 | default | 2 | 300; 600 | full; one computation | AW | SPP/outputs_rounds_t{300,600}/{weighted,unweighted}_mds2 | 09-18 08:11-08:50 | ST:197 with ST:65, 90 | capsel_extra.json /round_budget/{300,600} | MAIN:155; S8:282 | N - W dep +0.0008 / +0.0021 (/round_budget/*/deployment/delta/point) | descriptive (C37 (b)) |
| S19 | Santander | LightGBM | W, N | r / 1 | default | 2 | 60 | 90% draw 0 | EB only | SPP/outputs_capsel_draws_A/{weighted,unweighted}_mds2_sub0 | 09-19 02:35 / 02:30 | ST:100 | **never** (no CAN file or document names it) | not reported | - | descriptive (C40 (c)), trained not scored |
| S20 | Santander | LightGBM (earlier unweighted, 100 trees, subsampling) | N-like | 1 | default | none | 100 | full | AW + EB | SPP/outputs_lgbm_baseline | 05-21 15:17 | thesis train_lightgbm_baseline.py (ST:5-9) | santander_ladder.json /Nh_lgbm_unweighted_100 | SUPP Table S4 | raw 0.8063 | descriptive |
| X01 | Santander | XGBoost 3.2.0 (lossguide 31, lambda 0) | W; N | r / 1 | base margin logit(pi) | W: none + 5 caps; N: none, 0.3, 1, 5 | 60 | full | AW | SPP/outputs_matched_pair_xgb/* | 09-12 12:08-13:39 | SXG:49-60 | santander_xgb_{ladder,capsweep,deploy,...}.json; cap_select_validation.json /learners/santander_xgb | MAIN:116, 128; S8:130-149 | raw W 0.1335, N 0.8079; ts iso W 0.7836, N 0.8216 (santander_xgb_ladder.json); c = 2 selected (validation 0.7847) | descriptive; selection registered (T6) |
| X02 | Santander | XGBoost | W; N | r / 1 | clamped base_score (superseded) | as X01 | 60 | full | AW | SPP/outputs_matched_pair_xgb_clamped/* (10 arms) | 09-12 10:22-11:53 | SXG:225-227 (why it was replaced) | **never** ("enters no result", docs/ecir_plan.md:99-100) | not reported | - | superseded |
| X03 | Santander | XGBoost, lambda 1, min_child_weight 1 | W, N | r / 1 | base margin | none | 60 | full | AW | SPP/outputs_matched_pair_xgb_default/* | 09-15 17:09 / 17:01 | SXG:135-136; DEV:35 (C8) | santander_xgb_default_summary.json | S8:450 | raw W 0.0552, N 0.8222; ts iso W 0.7876 (/map7_te) | registered descriptive check (PREREG_v1) |
| X04 | Santander | XGBoost | W, N | r / 1 | base margin | 2 | 60 | 90% draws 0-4 + full twin; second computation | AW | SPP/outputs_capsel_draws_xgb{,_run2}/{weighted,unweighted}_mds2{,_sub0-4} | 09-17 16:39-18:08 | SXG:66-67 | santander_xgb_capsel_draws.json /summary_A | MAIN:226; S8:372 | dep Delta 0.0150-0.0176, R1 | **registered** (PREREG_v2 Exp. A) |
| X05 | Santander | XGBoost | W0 | r | automatic intercept: logit 0 for all 24 labels (run_meta per_label intercept_logit) | none, 2 | 60 | full; second computation | AW | .../outputs_capsel_draws_xgb{,_run2}/weighted_bfa0{,_mds2} | 09-17 16:48 / 16:56 | SXG:68-69 | capsel_extra.json /start_control_full/xgb_uncapped, /xgb_c2 | MAIN:155; S8:280, 284 | N - W0 dep -0.0033 uncapped, +0.0034 at c = 2 | **registered** full-data W0 contrasts (S2) |
| X06 | Santander | XGBoost | "N0" | 1 | automatic intercept = logit(pi_j), the twin's start (run_meta per_label intercept_logit) | 2 | 60 | full; one computation | AW | .../outputs_capsel_extra_xgb/unweighted_bfa0_mds2 | 09-18 09:33 | SXG:73 | capsel_extra.json /initial_score_variants/xgb_c2/N0_minus_W0 | S8:282 (`\nStartXgbShared`) | +0.00336 dep; every stored metric equals the twin's (N_raw MAP@7 0.8230681598 in both blocks) | descriptive; **not a same-start control** |
| X07 | Santander | XGBoost | "N0" | 1 | as X06 | none | 60 | full; one computation | AW | .../outputs_capsel_extra_xgb/unweighted_bfa0 | 09-18 09:40 | SXG:72 | **never** | not reported | - | descriptive, trained not scored |
| M01 | Santander; Instacart (top 4,000 and all 49,688 products) | shared-trunk MLP | wr, w1 | pos_weight r / 1 | default bias | - | 20 epochs | full | AW + EB | SPP/outputs_mlp/{w1,wr}; IP/outputs_mlp/{w1,wr} | 09-08 | train_mlp_posweight.py:44-46 | santander_mlp_*.json; instacart_mlp_*.json; instacart_mlp_all_ladder_{w1,wr}.json | MAIN:130; S8:182 | Santander wr raw 0.1116 (santander_mlp_ladder.json /S_mlp_posweight/raw/map7_te) | descriptive |
| M02 | both | MLP | w1p, wrp | r / 1 | bias at logit(pi) for both arms (the unweighted prior) | - | 20 epochs | full; lr 1e-3 (both), 3e-4 (Instacart, validation only); verifyB = second computation | AW | *_mlp_prior_lr*{,_verifyB}/* | 09-15 | train_mlp_posweight.py:51-52 | *_mlp_prior_select.json, *_mlp_prior_ladder.json | S8:374 | Instacart outcome (b): the unweighted arm stays at the popularity level (S8:374) | T1 registered |
| M03 | both | MLP | seeds 43, 44 | r / 1 | default | - | 20 epochs | seeds | pod (local seed-43 folder empty, aborted) | SPP/outputs_mlp_seed43/w1 (empty) | 09-13 (folder) | code/mlp_seeds.py | *_mlp_seeds.json | S8:182 | spread tables | descriptive |
| I01 | Instacart | LightGBM | W, N | r / 1 | default | none | 60 | full, 131,209 users | AW + EB | IP/outputs_matched_pair/{weighted,unweighted} | 09-07 16:12 / 13:21 | IT:47-48 | instacart_ladder.json; instacart_deploy.json | MAIN:128, 145-147 | raw W 0.0013, N 0.1307; dep iso W 0.2271, N 0.2565 (instacart_deploy.json) | descriptive (released) |
| I02 | Instacart | LightGBM | W | r | default | 0.3, 0.7, 1, 2, 5 | 60 | full | AW + EB | .../weighted_mds{c} | 09-07 20:25 to 09-08 12:39 | IT:49-53 | instacart_capsweep.json; cap_select_validation.json /learners/instacart | MAIN:130; SUPP:297 | validation raw 0.0692 / 0.0888 / 0.1127 / 0.1959 / 0.2225, c = 5 selected | selection registered (T6) |
| I03 | Instacart | LightGBM | N | 1 | default | 0.3, 1, 5 | 60 | full | AW (c = 5 also on EB) | .../unweighted_mds{0.3,1,5} | 09-12 18:43 to 09-13 00:52 | IT:57-59 | instacart_capsweep_twins(_bootstrap).json | S8:164 | c = 5 twin - W ts +0.0363 [0.0353, 0.0374] (cap_select_validation.json /learners/instacart/twin) | descriptive, dated |
| I04 | Instacart | LightGBM | W, N | r / 1 | default | none | 60 | 90% draws 0-2 | AW + EB | .../{weighted,unweighted}_sub{0,1,2} | 09-08 10:36 to 09-09 05:18 | IT:60-62, 68-70 | instacart_seeds.json /summary | SUPP:320 | ts iso W 0.2244 / 0.2243 / 0.2244, N 0.2491 / 0.2505 / 0.2503 | descriptive |
| I05 | Instacart | LightGBM | W, N | r / 1 | default | none | 600 (checkpoints 200/400/600) | full | AW | .../{weighted,unweighted}_t{200,400,600} | 09-13 20:18 to 09-14 02:19 | IT:66-67 | instacart_tuned_curve.json (raw curve); instacart_t200_*.json (ladder at T* = 200 only) | S8:238 | twin raw 0.1309 / 0.0779 / 0.0628 / 0.0643 at 60 / 200 / 400 / 600 (/checkpoints/*/N/map7_te_all) | pre-specified (E7) |
| I06 | Instacart | LightGBM | W | one w = 1101.6 | default | none | 60 | full | EB only | IP/outputs_matched_pair/weighted_common | 09-15 17:59 | IT:73 | instacart_common_ladder.json | S8:410 | 21.11% at 1.0, raw 0.001, iso 0.200 (numbers.tex `\nIScommon*`) | T5b registered |
| I07 | Instacart | LightGBM | W, N with margins | r / 1 | default | none | 60 | full | EB only | IP/outputs_matched_pair_margin/* | 09-15 15:43 / 13:33 | IT (`--save-margins`) | instacart_margin.json | S8:376 | probability files byte-identical to the released pair (S8:376) | T2 registered |
| I08 | Instacart | LightGBM | W, N | r / 1 | default | 5 | 60 | 90% draws 0-4 | EB only | IP/outputs_capsel_draws/{weighted,unweighted}_mds5_sub{0-4} | 09-17 18:14 to 09-18 20:07 | IT:78 | instacart_capsel_draws.json /summary_A | MAIN:226; S8:372 | dep Delta 0.0390-0.0395, R1 | **registered** (PREREG_v2 Exp. A) |
| I09 | Instacart | LightGBM | W0 | r | margin 0 | none, 5 | 60 | full | EB only (copy of c = 5 at C:/dev/regpop_inputs) | IP/outputs_capsel_draws/weighted_bfa0{,_mds5} | 09-19 02:25; 09-18 23:33 | IT:79-80 | instacart_start_control.json, instacart_start_control_c5.json /start_control_full | MAIN:145-155; S8:284 | N - W0 dep -0.0253 uncapped, +0.0163 at c = 5; rare recall W0 0.144 vs N 0.056 uncapped | descriptive, dated (C40 (c), C41 (a)) |
| H01 | Santander | LightGBM via MultiOutputClassifier | unweighted; class_weight='balanced'; per-label spw | 1; r as sample weights; r | default; **balanced = weighted prior** (sample weights enter the initial score: tests/test_lightgbm_start_rule.py:37-45); default | none | 100 | full; 887,836 subsample; synthetic 22k; smoke | AW + EB | SPP/outputs_real_full, outputs_real_2M(_v2), outputs_enhanced, outputs_smoke_calib (+ combined tables) | 05-15 / 05-16 | SPP/train_models.py:75-104 (class_weight :93-99); SPP/run_experiment.py:155-157 | thesis metrics_summary.csv only | not reported | full data raw P@7 unweighted 0.005070, balanced 0.004914, spw 0.002633 (outputs_real_full/metrics_summary.csv) | thesis; no prediction arrays kept (AWL: 0 arrays) |
| H02 | Santander | WGBoost; per-label spw LightGBM (60 trees) | S_orig (W), W_wgboost | r | default | none | 60 | full / 2M | AW + EB | SPP/outputs_uq* | 05-15 to 08-05 | SPP/run_uq.py | santander_ladder.json /S_orig_lgbm_spw, /W_wgboost | SUPP Table S4 | S_orig raw 0.1201; WGBoost raw 0.7759 (santander_ladder.json) | descriptive |
| H03 | Santander | classifier chains, spw | chains | r | default | none | 60-80 | 888k / full | AW + EB | SPP/outputs_cc* | 05-15 / 05-16 | SPP/run_cc.py | thesis CSV | not reported | - | thesis |
| H04 | Instacart aisles (134) | LightGBM | with / without spw | r / 1 | default | none | thesis | user split | AW + EB (no run_meta) | instacart_aisle/outputs_cal_extra{,_nobal} | frozen 2026-09-07 (instacart_aisle/README.md:1) | instacart_aisle/train_lightgbm.py:42, 90-91 | thesis CSV | not reported | - | thesis, frozen |
| H05 | MULAN scene; synthetic | LightGBM 200 trees | W only (no twin) | r | default | none | 200 | benchmark split | AW + EB (no run_meta) | pooled_iso_reproduction/outputs_* | 08-30 (mtime) | pooled_iso_reproduction/multilabel_benchmark_runner.py:246-254 | summary.json (thesis) | not reported | - | thesis |
| G01 | Santander L24, smoke scale (3,000,000 panel rows, 1,533,627 training rows) | CatBoost (Logloss, 50 iterations, depth 6); also MLP and EDL-MLP witnesses | W (auto_class_weights=Balanced), N (None); MLP W with an unrecorded flag, probably --pos-weight | Balanced; 1 | not recorded | none | 50 | smoke scale | Git only: branch origin/cikm-v4-extended-baselines (dd45feb); on no disk | experiments/cikm_v4_catboost_w_witness/outputs_smoke{,_W} (+ outputs_smoke_S; cikm_v4_mlp_w_witness, cikm_v4_edlmlp_w_witness) | 2026-05-25 02:02 / 03:20 | train_catboost_w_witness.py (same branch) | compare_summary.csv on the branch (thesis protocol) | not reported | MAP@7 raw N 0.7917, W 0.6758; per-label iso N 0.7922, W 0.7925 | thesis-era CIKM v4 regime witness, descriptive, smoke scale; found by the extended sweep (A2b) |

Results-only rows (no training folder kept; arrays not stored):

| id | dataset | learner | arm / weights | start | T | rows | when | config | scored where | reported | key value | reg. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P01 | 11 MULAN sets | lgbm_default (200 trees), lgbm_strong (100), xgb (200, depth 5), logreg, MLP | w in {1, sqrt(r), r, 10r} | LightGBM default; **xgb: automatic intercept, margin 0 at w = r under any version** | 200 / 100 / 200 | train file 70/30 fit/cal, test file | 8 sets 2026-09-06 16:56 UTC (12b0fcd results/mulan_dose_response.json /_meta, cells identical to CAN); bibtex, corel5k, delicious by c95965d (2026-09-10 JST) | code/mulan_dose.py:20-37; learners.py:11-57, 124-133 | mulan_dose_response.json /datasets/*/cells/{learner}\|{w}; mulan_twin_decision.json | SUPP:256 (S6); S8:339-343 | w = r: twin ahead 20, weighted 8, within 27 of 55 cells (mulan_twin_decision.json) | descriptive |
| P02 | Corel16k001 | same five | same four | same | same | 3,632 / 1,556 / 1,744 | second machine, 1,109.8 s (/_meta_run) | mulan_dose.py:36 | mulan_dose_response_corel16k.json | S8:220 | xgb w = r: no cell within 1e-9 of 1 | descriptive |
| P03 | 11 MULAN sets | five learners | w in {1, r} refit; tau selection | as P01 | as P01 | K-fold on cal rows | 09-09 to 09-12 | mulan_dose.py:188-300, 312 | mulan_metrics.json, mulan_tau_select(_wide).json, mulan_cal_stats.json | S8:94, 112; SUPP:158 | 8 collapse cells on MAP@7 (numbers.tex `\nnCollapseCellsMapMetrics`) | descriptive |
| P04 | enron, medical, scene | single tree; LightGBM 200 | w in {1, r, 10r, 100r} | default | 200 | train split | 2026-09-06 16:47 | code/leaf_check.py | leaf_check.json | SUPP:208 (S4) | exact leaf check | descriptive |
| P05 | synthetic (L = 20, 3 seeds) | xgb, MLP, logreg, lgbm small / large | w = r^e, e in {0, 0.5, 1, 1.5} | LightGBM default; xgb automatic intercept | 30 / 200 / 300 | 20k / 20k | 2026-09-06 16:53 | code/synthetic_check.py | synthetic_check.json | SUPP:239 (S5) | 36 cells | descriptive |
| P06 | MULAN | lgbm_default_mds2, lgbm_strong_mds2, xgb_mds2 | c = 2 | - | - | - | never run | learners.py:121-129 | - | - | defined, never trained (DEV:73, C37 correction) | - |

Analyses of existing arrays (no training; listed so that nothing is counted twice): T3 customer split
(santander_custsplit.json), G1a (santander_/instacart_nonseparable_repair.json), G3a (santander_tail_utility.json), T4
(twin_realized_shift*.json), T6 (cap_select_validation.json), IR normalizations (*_ir_normalization.json), slippage and
customer bootstraps (*_slippage_bootstrap.json, *_capsweep_twins_bootstrap_customer.json), R-POP
(REPO/artifacts/results/regpop/), repeat-purchase baselines (instacart_ptopfreq.json), draw slippage and secondary
metrics (*_draw_slippage.json, *_draw_secondary_metrics.json), dead-label frequency and gates.

Sealed factorial (configuration only; nothing opened): F1 Santander LightGBM W/W0/N x 6 caps x (full + h0-h4), 600
trees (ST:128-135); F2 Santander XGBoost, 300 trees, draws at the selected cells only (SXG:79-84;
PREREG_v4_factorial.md:108-110); F3 corel5k, bibtex, corel16k, enron, 108 configurations each (mulan_factorial.py),
**finished and opened** (PREREG_v6_factorial.md:14-15); F4 Instacart W0/N uncapped 60 trees on h0-h4 (IT:87-89);
F5 bookmarks (PREREG_v5); F6 Instacart W (IT:95); F7 Wh/W0h (ST:142-147; mulan_factorial.py); F8 Instacart N0 (IT:101).

### A2. Coverage

**First pass: the two machine listings.** The second pass over the author's extended sweep is section A2b below.

Generated by `coverage_A2.py` in this folder, which reads only the two listing JSONs and maps each folder (depth <= 3)
by an ordered list of path rules to a row of A1 or to an out-of-scope family with a one-line reason. Every run_meta
folder is also in the folder list (checked: none missing, none duplicated), so the run_meta counts are the subset
of the folder counts that hold a run_meta.json. Second computations (`_run2`, `_verifyB`) are mapped to the row of
their first computation; container folders map to the rows of their children ("S01-S08").

| listing | folders | mapped | out of scope | unexplained | run_meta | mapped | out of scope | unexplained |
|---|---|---|---|---|---|---|---|---|
| AW (workstation B) | 396 | 317 | 79 | **0** | 278 | 273 | 5 | **0** |
| EB (workstation A) | 192 | 97 | 95 | **0** | 81 | 71 | 10 | **0** |

The out-of-scope run_meta are: instacart_calibration (unweighted department model, run_meta `is_unbalance` False),
outputs_cal_extra_L24_lgbm and _L24_lgbm_spw (calibrator comparisons on existing arrays; their run_meta records
`source_npz`, no training), outputs_shrinkage_l2 and _pilot (WGBoost shrinkage study), and on EB the five
synthetic_regime_sweep outputs (synthetic score-distortion sweep).

#### AW (workstation B): 396 folders, 278 run_meta.json

- folders mapped to a row: 317; out of scope: 79; unexplained: 0
- run_meta mapped to a row: 273; out of scope: 5; unexplained: 0

| row | folders (run_meta) | examples |
|---|---|---|
| H01 | 12 (5) | santander_product_proxy/outputs_combined; santander_product_proxy/outputs_enhanced; santander_product_proxy/outputs_enhanced/figures ... |
| H02 | 9 (6) | santander_product_proxy/outputs_uq; santander_product_proxy/outputs_uq/figures; santander_product_proxy/outputs_uq_enhanced ... |
| H03 | 4 (3) | santander_product_proxy/outputs_cc; santander_product_proxy/outputs_cc/figures; santander_product_proxy/outputs_cc_enhanced ... |
| H04 | 3 (0) | instacart_aisle; instacart_aisle/outputs_cal_extra; instacart_aisle/outputs_cal_extra_nobal |
| H05 | 5 (0) | pooled_iso_reproduction; pooled_iso_reproduction/figures; pooled_iso_reproduction/outputs_scene ... |
| I01 | 2 (2) | instacart_product/outputs_matched_pair/unweighted; instacart_product/outputs_matched_pair/weighted |
| I01-I07 | 1 (0) | instacart_product/outputs_matched_pair |
| I02 | 5 (5) | instacart_product/outputs_matched_pair/weighted_mds0.3; instacart_product/outputs_matched_pair/weighted_mds0.7; instacart_product/outputs_matched_pair/weighted_mds1 ... |
| I03 | 3 (3) | instacart_product/outputs_matched_pair/unweighted_mds0.3; instacart_product/outputs_matched_pair/unweighted_mds1; instacart_product/outputs_matched_pair/unweighted_mds5 |
| I04 | 6 (6) | instacart_product/outputs_matched_pair/unweighted_sub0; instacart_product/outputs_matched_pair/unweighted_sub1; instacart_product/outputs_matched_pair/unweighted_sub2 ... |
| I05 | 6 (6) | instacart_product/outputs_matched_pair/unweighted_t200; instacart_product/outputs_matched_pair/unweighted_t400; instacart_product/outputs_matched_pair/unweighted_t600 ... |
| M01 | 6 (4) | instacart_product/outputs_mlp; instacart_product/outputs_mlp/w1; instacart_product/outputs_mlp/wr ... |
| M02 | 15 (10) | instacart_product/outputs_mlp_prior_lr0.0003; instacart_product/outputs_mlp_prior_lr0.0003/w1p; instacart_product/outputs_mlp_prior_lr0.0003/wrp ... |
| M03 | 2 (0) | santander_product_proxy/outputs_mlp_seed43; santander_product_proxy/outputs_mlp_seed43/w1 |
| S01 | 2 (2) | santander_product_proxy/outputs_matched_pair/unweighted; santander_product_proxy/outputs_matched_pair/weighted |
| S01-S08 | 1 (0) | santander_product_proxy/outputs_matched_pair |
| S02 | 5 (5) | santander_product_proxy/outputs_matched_pair/weighted_mds0.3; santander_product_proxy/outputs_matched_pair/weighted_mds0.7; santander_product_proxy/outputs_matched_pair/weighted_mds1 ... |
| S03 | 5 (5) | santander_product_proxy/outputs_matched_pair/unweighted_mds0.3; santander_product_proxy/outputs_matched_pair/unweighted_mds0.7; santander_product_proxy/outputs_matched_pair/unweighted_mds1 ... |
| S04 | 2 (2) | santander_product_proxy/outputs_matched_pair/weighted_10r; santander_product_proxy/outputs_matched_pair/weighted_sqrt |
| S05 | 3 (2) | santander_product_proxy/outputs_matched_pair/weighted_common; santander_product_proxy/outputs_matched_pair_verifyB; santander_product_proxy/outputs_matched_pair_verifyB/weighted_common |
| S06 | 6 (6) | santander_product_proxy/outputs_matched_pair/unweighted_sub0; santander_product_proxy/outputs_matched_pair/unweighted_sub1; santander_product_proxy/outputs_matched_pair/unweighted_sub2 ... |
| S08 | 3 (2) | santander_product_proxy/outputs_matched_pair_margin; santander_product_proxy/outputs_matched_pair_margin/unweighted; santander_product_proxy/outputs_matched_pair_margin/weighted |
| S09 | 24 (24) | santander_product_proxy/outputs_capsel_draws/unweighted_mds2; santander_product_proxy/outputs_capsel_draws/unweighted_mds2_sub0; santander_product_proxy/outputs_capsel_draws/unweighted_mds2_sub1 ... |
| S09-S12,S17 | 2 (0) | santander_product_proxy/outputs_capsel_draws; santander_product_proxy/outputs_capsel_draws_run2 |
| S10 | 80 (80) | santander_product_proxy/outputs_capsel_draws/unweighted_mds0.3_sub0; santander_product_proxy/outputs_capsel_draws/unweighted_mds0.3_sub1; santander_product_proxy/outputs_capsel_draws/unweighted_mds0.3_sub2 ... |
| S11 | 8 (8) | santander_product_proxy/outputs_capsel_draws/unweighted; santander_product_proxy/outputs_capsel_draws/weighted; santander_product_proxy/outputs_capsel_draws/weighted_bfa0 ... |
| S12 | 10 (10) | santander_product_proxy/outputs_capsel_draws/weighted_bfa0_mds2_sub0; santander_product_proxy/outputs_capsel_draws/weighted_bfa0_mds2_sub1; santander_product_proxy/outputs_capsel_draws/weighted_bfa0_mds2_sub2 ... |
| S13 | 6 (6) | santander_product_proxy/outputs_capsel_extra/unweighted_bfa0_mds1; santander_product_proxy/outputs_capsel_extra/unweighted_bfa0_mds2; santander_product_proxy/outputs_capsel_extra/unweighted_bfa0_mds5 ... |
| S13-S16 | 2 (0) | santander_product_proxy/outputs_capsel_extra; santander_product_proxy/outputs_capsel_extra_run2 |
| S14 | 2 (2) | santander_product_proxy/outputs_capsel_extra/unweighted_bfa0; santander_product_proxy/outputs_capsel_extra_run2/unweighted_bfa0 |
| S15 | 10 (10) | santander_product_proxy/outputs_capsel_extra/unweighted_bfa0_mds2_sub0; santander_product_proxy/outputs_capsel_extra/unweighted_bfa0_mds2_sub1; santander_product_proxy/outputs_capsel_extra/unweighted_bfa0_mds2_sub2 ... |
| S16 | 2 (2) | santander_product_proxy/outputs_capsel_extra/weighted_sqrt_bfa0_mds2; santander_product_proxy/outputs_capsel_extra/weighted_sqrt_mds2 |
| S17 | 2 (2) | santander_product_proxy/outputs_capsel_draws/weighted_sqrt; santander_product_proxy/outputs_capsel_draws_run2/weighted_sqrt |
| S18 | 6 (4) | santander_product_proxy/outputs_rounds_t300; santander_product_proxy/outputs_rounds_t300/unweighted_mds2; santander_product_proxy/outputs_rounds_t300/weighted_mds2 ... |
| S20 | 1 (1) | santander_product_proxy/outputs_lgbm_baseline |
| X01 | 11 (10) | santander_product_proxy/outputs_matched_pair_xgb; santander_product_proxy/outputs_matched_pair_xgb/unweighted; santander_product_proxy/outputs_matched_pair_xgb/unweighted_mds0.3 ... |
| X02 | 11 (10) | santander_product_proxy/outputs_matched_pair_xgb_clamped; santander_product_proxy/outputs_matched_pair_xgb_clamped/unweighted; santander_product_proxy/outputs_matched_pair_xgb_clamped/unweighted_mds0.3 ... |
| X03 | 3 (2) | santander_product_proxy/outputs_matched_pair_xgb_default; santander_product_proxy/outputs_matched_pair_xgb_default/unweighted; santander_product_proxy/outputs_matched_pair_xgb_default/weighted |
| X04 | 22 (22) | santander_product_proxy/outputs_capsel_draws_xgb/unweighted_mds2; santander_product_proxy/outputs_capsel_draws_xgb/unweighted_mds2_sub0; santander_product_proxy/outputs_capsel_draws_xgb/unweighted_mds2_sub1 ... |
| X04-X05 | 2 (0) | santander_product_proxy/outputs_capsel_draws_xgb; santander_product_proxy/outputs_capsel_draws_xgb_run2 |
| X05 | 4 (4) | santander_product_proxy/outputs_capsel_draws_xgb/weighted_bfa0; santander_product_proxy/outputs_capsel_draws_xgb/weighted_bfa0_mds2; santander_product_proxy/outputs_capsel_draws_xgb_run2/weighted_bfa0 ... |
| X06 | 1 (1) | santander_product_proxy/outputs_capsel_extra_xgb/unweighted_bfa0_mds2 |
| X06-X07 | 1 (0) | santander_product_proxy/outputs_capsel_extra_xgb |
| X07 | 1 (1) | santander_product_proxy/outputs_capsel_extra_xgb/unweighted_bfa0 |

| out-of-scope family | folders (run_meta) | folders and reason |
|---|---|---|
| analysis of thesis arrays (H01/H02) | 22 (2) | santander_product_proxy/outputs_bootstrap_ci, santander_product_proxy/outputs_prev_var_sweep, santander_product_proxy/outputs_prev_var_sweep_smoke: bootstrap / prevalence-dispersion re-analysis; no model trained / santander_product_proxy/outputs_cal_compare_full, santander_product_proxy/outputs_cal_compare_full/figures, santander_product_proxy/outputs_cal_extra, santander_product_proxy/outputs_cal_extra_L24_lgbm, santander_product_proxy/outputs_cal_extra_L24_lgbm_spw, santander_product_proxy/outputs_cal_extra_L24_wg_signfix, santander_product_proxy/outputs_cal_extra_br, santander_product_proxy/outputs_cal_extra_extended, santander_product_proxy/outputs_cal_extra_lgbm, santander_product_proxy/outputs_cal_map7_analysis, santander_product_proxy/outputs_cal_map7_analysis/figures: calibrator comparisons on existing thesis arrays; no model trained / santander_product_proxy/outputs_regen, santander_product_proxy/outputs_regen/N, santander_product_proxy/outputs_regen/S, santander_product_proxy/outputs_regen/W: calibrator comparison per regenerated arm (N, S, W); no model trained / santander_product_proxy/outputs_report, santander_product_proxy/outputs_report/figures: thesis report figures / slate_max_bias, slate_max_bias/results: top-K selection-bias analysis of the S and N arrays; no model trained |
| infrastructure | 20 (0) | .: experiments root / arxiv_v2_rederive, arxiv_v2_rederive/results, arxiv_v3_rederive, arxiv_v3_rederive/oddslip, arxiv_v3_rederive/results: arXiv v2/v3 re-derivation snapshot (code and results duplicating the canonical files) / instacart_product, santander_product_proxy: project folder (scripts); its outputs are mapped / instacart_product/data, instacart_product/data/processed, instacart_product/data/raw, santander_product_proxy/data, santander_product_proxy/data/raw: input data (Kaggle CSV, processed features) / instacart_product/results: eda.json (init-score check, dataset EDA) / instacart_product/__pycache__, santander_product_proxy/__pycache__: Python bytecode cache / logs_ecir27: training logs of the T1/G3a runs / santander_product_proxy/capsel_logs: training logs of rows S09-S18, X04-X07 / santander_product_proxy/customer_ids: customer ids of the test rows (input of T3 and the cluster bootstraps) / santander_product_proxy/outputs_matched_pair/features_cache: preprocessed feature matrices (input of every Santander arm; no model) |
| thesis EDA / data | 4 (0) | santander_product_proxy/outputs_eda_2M, santander_product_proxy/outputs_eda_2M/figures, santander_product_proxy/outputs_eda_full, santander_product_proxy/outputs_eda_full/figures: exploratory data analysis, no model |
| thesis UQ / WGBoost studies | 7 (2) | santander_product_proxy/outputs_shrinkage_l2, santander_product_proxy/outputs_shrinkage_pilot: L2 shrinkage study of WGBoost, not a class-weight arm / shrinkage_audit, wgboost_audit, wgboost_audit/figures: WGBoost sign-bug and shrinkage audits, not a class-weight arm / uncertainty_gate_refinement, uncertainty_gate_refinement/slides: uncertainty-gate policies, not a class-weight arm |
| thesis binary tasks | 15 (0) | bank_marketing_ab_experiment, bank_marketing_ab_experiment/outputs_eda, bank_marketing_ab_experiment/outputs_eda/figures, bank_marketing_ab_experiment/outputs_oof_20260502, bank_marketing_ab_experiment/outputs_oof_20260502/gate_topb_four_models_deepdive, bank_marketing_ab_experiment/outputs_oof_20260519_gpu, bank_marketing_ab_experiment/outputs_oof_20260519_gpu/dirichlet_decision, bank_marketing_ab_experiment/outputs_restore_20260707: UCI Bank Marketing (binary), not one-vs-rest top-K / bank_marketing_tabular_baseline: UCI Bank Marketing tabular baselines (binary) / hm_personalized_proxy: H&M customer-article pair proxy (binary) / open_data_sales_allocation, open_data_sales_allocation/snapshots, open_data_sales_allocation/snapshots/v1.0_uci-bank-marketing: contact-budget allocation on Bank Marketing (binary) / securities_real, securities_real/configs: securities L3 design / EDA; no class-weight arm |
| thesis calibration witnesses (no class-weight arm trained) | 9 (1) | instacart_calibration, instacart_calibration/outputs_cal_extra: unweighted department-level LightGBM (run_meta is_unbalance False) and its calibrator comparison / instacart_w_witness, instacart_w_witness/outputs: witness analysis of the H04 aisle spw predictions (no model trained); frozen and deprecated / mulan_fallback_check: per-label vs pooled isotonic on MULAN medical / synthetic_regime_sweep, synthetic_regime_sweep/configs: synthetic score-distortion sweep (W/N/S regimes); no trained class-weight arm / w_regime_generality, w_regime_generality/outputs: regime-generality analysis (synthetic, MLP witness, MEKA); reuses calibrator outputs, trains no class-weight arm |
| thesis figures and summaries | 2 (0) | action_change: action-change tables of the thesis / retail_proxy_charts: plotting script only |

Unexplained: none

#### EB (workstation A): 192 folders, 81 run_meta.json

- folders mapped to a row: 97; out of scope: 95; unexplained: 0
- run_meta mapped to a row: 71; out of scope: 10; unexplained: 0

| row | folders (run_meta) | examples |
|---|---|---|
| H01 | 12 (5) | santander_product_proxy/outputs_combined; santander_product_proxy/outputs_enhanced; santander_product_proxy/outputs_enhanced/figures ... |
| H02 | 9 (6) | santander_product_proxy/outputs_uq; santander_product_proxy/outputs_uq/figures; santander_product_proxy/outputs_uq_enhanced ... |
| H03 | 4 (3) | santander_product_proxy/outputs_cc; santander_product_proxy/outputs_cc/figures; santander_product_proxy/outputs_cc_enhanced ... |
| H04 | 3 (0) | instacart_aisle; instacart_aisle/outputs_cal_extra; instacart_aisle/outputs_cal_extra_nobal |
| H05 | 5 (0) | pooled_iso_reproduction; pooled_iso_reproduction/figures; pooled_iso_reproduction/outputs_scene ... |
| I01 | 2 (2) | instacart_product/outputs_matched_pair/unweighted; instacart_product/outputs_matched_pair/weighted |
| I01-I07 | 1 (0) | instacart_product/outputs_matched_pair |
| I02 | 5 (5) | instacart_product/outputs_matched_pair/weighted_mds0.3; instacart_product/outputs_matched_pair/weighted_mds0.7; instacart_product/outputs_matched_pair/weighted_mds1 ... |
| I03 | 1 (1) | instacart_product/outputs_matched_pair/unweighted_mds5 |
| I04 | 6 (6) | instacart_product/outputs_matched_pair/unweighted_sub0; instacart_product/outputs_matched_pair/unweighted_sub1; instacart_product/outputs_matched_pair/unweighted_sub2 ... |
| I06 | 1 (1) | instacart_product/outputs_matched_pair/weighted_common |
| I07 | 3 (2) | instacart_product/outputs_matched_pair_margin; instacart_product/outputs_matched_pair_margin/unweighted; instacart_product/outputs_matched_pair_margin/weighted |
| I08 | 10 (10) | instacart_product/outputs_capsel_draws/unweighted_mds5_sub0; instacart_product/outputs_capsel_draws/unweighted_mds5_sub1; instacart_product/outputs_capsel_draws/unweighted_mds5_sub2 ... |
| I08-I09 | 1 (0) | instacart_product/outputs_capsel_draws |
| I09 | 2 (2) | instacart_product/outputs_capsel_draws/weighted_bfa0; instacart_product/outputs_capsel_draws/weighted_bfa0_mds5 |
| M01 | 6 (4) | instacart_product/outputs_mlp; instacart_product/outputs_mlp/w1; instacart_product/outputs_mlp/wr ... |
| S01 | 2 (2) | santander_product_proxy/outputs_matched_pair/unweighted; santander_product_proxy/outputs_matched_pair/weighted |
| S01-S08 | 1 (0) | santander_product_proxy/outputs_matched_pair |
| S02 | 5 (5) | santander_product_proxy/outputs_matched_pair/weighted_mds0.3; santander_product_proxy/outputs_matched_pair/weighted_mds0.7; santander_product_proxy/outputs_matched_pair/weighted_mds1 ... |
| S04 | 2 (2) | santander_product_proxy/outputs_matched_pair/weighted_10r; santander_product_proxy/outputs_matched_pair/weighted_sqrt |
| S06 | 6 (6) | santander_product_proxy/outputs_matched_pair/unweighted_sub0; santander_product_proxy/outputs_matched_pair/unweighted_sub1; santander_product_proxy/outputs_matched_pair/unweighted_sub2 ... |
| S07 | 6 (6) | santander_product_proxy/outputs_matched_pair/unweighted_sub3; santander_product_proxy/outputs_matched_pair/unweighted_sub4; santander_product_proxy/outputs_matched_pair/unweighted_sub5 ... |
| S19 | 3 (2) | santander_product_proxy/outputs_capsel_draws_A; santander_product_proxy/outputs_capsel_draws_A/unweighted_mds2_sub0; santander_product_proxy/outputs_capsel_draws_A/weighted_mds2_sub0 |
| S20 | 1 (1) | santander_product_proxy/outputs_lgbm_baseline |

| out-of-scope family | folders (run_meta) | folders and reason |
|---|---|---|
| analysis of thesis arrays (H01/H02) | 22 (2) | santander_product_proxy/outputs_bootstrap_ci, santander_product_proxy/outputs_prev_var_sweep, santander_product_proxy/outputs_prev_var_sweep_smoke: bootstrap / prevalence-dispersion re-analysis; no model trained / santander_product_proxy/outputs_cal_compare_full, santander_product_proxy/outputs_cal_compare_full/figures, santander_product_proxy/outputs_cal_extra, santander_product_proxy/outputs_cal_extra_L24_lgbm, santander_product_proxy/outputs_cal_extra_L24_lgbm_spw, santander_product_proxy/outputs_cal_extra_L24_wg_signfix, santander_product_proxy/outputs_cal_extra_br, santander_product_proxy/outputs_cal_extra_extended, santander_product_proxy/outputs_cal_extra_lgbm, santander_product_proxy/outputs_cal_map7_analysis, santander_product_proxy/outputs_cal_map7_analysis/figures: calibrator comparisons on existing thesis arrays; no model trained / santander_product_proxy/outputs_regen, santander_product_proxy/outputs_regen/N, santander_product_proxy/outputs_regen/S, santander_product_proxy/outputs_regen/W: calibrator comparison per regenerated arm (N, S, W); no model trained / santander_product_proxy/outputs_report, santander_product_proxy/outputs_report/figures: thesis report figures / slate_max_bias, slate_max_bias/results: top-K selection-bias analysis of the S and N arrays; no model trained |
| infrastructure | 25 (0) | .: experiments root / arxiv_v2_rederive, arxiv_v2_rederive/manuscript, arxiv_v2_rederive/manuscript/arxiv_v2, arxiv_v2_rederive/results, arxiv_v3_rederive, arxiv_v3_rederive/oddslip, arxiv_v3_rederive/results: arXiv v2/v3 re-derivation snapshot (code and results duplicating the canonical files) / arxiv_v2_rederive/__pycache__, arxiv_v3_rederive/__pycache__, arxiv_v3_rederive/oddslip/__pycache__, instacart_product/__pycache__, pooled_iso_reproduction/__pycache__, santander_product_proxy/__pycache__, w_regime_generality/__pycache__: Python bytecode cache / instacart_product, santander_product_proxy: project folder (scripts); its outputs are mapped / instacart_product/data, instacart_product/data/processed, instacart_product/data/raw, santander_product_proxy/data, santander_product_proxy/data/raw: input data (Kaggle CSV, processed features) / instacart_product/results: eda.json (init-score check, dataset EDA) / santander_product_proxy/customer_ids: customer ids of the test rows (input of T3 and the cluster bootstraps) / santander_product_proxy/outputs_matched_pair/features_cache: preprocessed feature matrices (input of every Santander arm; no model) |
| thesis EDA / data | 4 (0) | santander_product_proxy/outputs_eda_2M, santander_product_proxy/outputs_eda_2M/figures, santander_product_proxy/outputs_eda_full, santander_product_proxy/outputs_eda_full/figures: exploratory data analysis, no model |
| thesis UQ / WGBoost studies | 7 (2) | santander_product_proxy/outputs_shrinkage_l2, santander_product_proxy/outputs_shrinkage_pilot: L2 shrinkage study of WGBoost, not a class-weight arm / shrinkage_audit, wgboost_audit, wgboost_audit/figures: WGBoost sign-bug and shrinkage audits, not a class-weight arm / uncertainty_gate_refinement, uncertainty_gate_refinement/slides: uncertainty-gate policies, not a class-weight arm |
| thesis binary tasks | 19 (0) | bank_marketing_ab_experiment, bank_marketing_ab_experiment/outputs_eda, bank_marketing_ab_experiment/outputs_eda/figures, bank_marketing_ab_experiment/outputs_oof_20260502, bank_marketing_ab_experiment/outputs_oof_20260502/gate_topb_four_models_deepdive, bank_marketing_ab_experiment/outputs_oof_20260519_gpu, bank_marketing_ab_experiment/outputs_oof_20260519_gpu/dirichlet_decision, bank_marketing_ab_experiment/outputs_restore_20260707: UCI Bank Marketing (binary), not one-vs-rest top-K / bank_marketing_tabular_baseline: UCI Bank Marketing tabular baselines (binary) / hm_personalized_proxy: H&M customer-article pair proxy (binary) / open_data_sales_allocation, open_data_sales_allocation/snapshots, open_data_sales_allocation/snapshots/v1.0_uci-bank-marketing: contact-budget allocation on Bank Marketing (binary) / securities_real, securities_real/__pycache__, securities_real/configs, securities_real/outputs_l3_dead_products, securities_real/outputs_l3_diagnose, securities_real/outputs_l3_eda: securities L3 design / EDA; no class-weight arm |
| thesis calibration witnesses (no class-weight arm trained) | 16 (6) | instacart_calibration, instacart_calibration/outputs_cal_extra: unweighted department-level LightGBM (run_meta is_unbalance False) and its calibrator comparison / instacart_w_witness, instacart_w_witness/outputs: witness analysis of the H04 aisle spw predictions (no model trained); frozen and deprecated / mulan_fallback_check: per-label vs pooled isotonic on MULAN medical / synthetic_regime_sweep, synthetic_regime_sweep/__pycache__, synthetic_regime_sweep/configs, synthetic_regime_sweep/outputs, synthetic_regime_sweep/outputs/b_accept, synthetic_regime_sweep/outputs/b_inflation, synthetic_regime_sweep/outputs/b_repro, synthetic_regime_sweep/outputs/b_repro_stage3, synthetic_regime_sweep/outputs/fast: synthetic score-distortion sweep (W/N/S regimes); no trained class-weight arm / w_regime_generality, w_regime_generality/outputs: regime-generality analysis (synthetic, MLP witness, MEKA); reuses calibrator outputs, trains no class-weight arm |
| thesis figures and summaries | 2 (0) | action_change: action-change tables of the thesis / retail_proxy_charts: plotting script only |

Unexplained: none

### A2b. Coverage, second pass: the extended sweep (C:/dev, user folders, scratchpads, G:, Git history)

Generated by `extended_coverage.py` in this folder from `extended/extended_sweep.json` (6,760 evidence directories,
6,477 readable run_meta.json of 1,108 distinct contents, 3 unreadable). The script reads each run_meta.json as JSON
(never an array; no path containing "factorial"; nothing under G:/.../transfer/eb_results/factorial) and assigns each
distinct content one class: **row** (the original in C:/dev/msc-thesis/experiments, mapped in the first pass),
**copy** (b: equal JSON, or the same `config` and `generated_at`; the paper repository's copies differ only in the
field `dataset`, "instacart" for "instacart_product"; the canonical copy is the AW original, or the EB original where
the run lives on EB), **earlier** (b: an earlier version of an A1 run), **smoke** (a: smoke test or tooling check),
**missing** (c), or **out of scope**. Copies with the same sha1 count once, as one distinct content.

| class | distinct run_meta | files incl. copies |
|---|---|---|
| row (A1 run, AW original) | 273 | 1,627 |
| (b) copy of an A1 run | 97 (+3 unreadable) | 4,111 (+3) |
| (b) earlier version | 1 | 1 |
| (a) smoke or tooling | 730 | 731 |
| (c) missing from A1, on disk | **0** | 0 |
| out of scope | 7 | 7 |
| **unexplained** | **0** | **0** |

The 280 evidence directories without a run_meta: 199 copies (108 copies of the canonical / R-POP result files in the
28 worktrees of the paper repository, its mirror exports and audit clones; 82 copies of the Instacart eda.json; 9 EB
reports and listings on the Drive), 64 out of scope (other projects: corpdocs, farm, nsamp-eval-workspace, old
code; thesis binary tasks and EDA; infrastructure), 6 subfolders of A1 rows, 11 smoke or verification outputs;
**0 unexplained**.

Where the 1,108 distinct contents sit: 666 in this session's scratchpad `synth/` (synthetic arrays), 35 in
`smoke_fx*`, 8 in `tier0/`, 20 in other scratchpad smoke folders, 3 in `C:/dev/msc-thesis/_archive`, 1 in
`manuscript/figures`; everything else is an AW or EB original or a copy of one: the paper repository's `data/`
folder (70 run_meta, committed; the same 70 or an older 37-64 in each of its 28 worktrees, in wtslip-anon-src, in
`table3_2026-09-25/wt` and in 51 mirror, clone or audit folders in scratchpads), 32 Drive transfer copies, `C:/dev/regpop_inputs` (I09) and one stray copy in OneDrive
"Lost and Found" (M01). The 70 configuration names of the repository's `data/` folder map one to one to rows S01-S08, X01, X03, I01-I07,
M01 and M02 (table "Copies and listing rows, by row of A1" below).

**Large groups, by configuration name** (all class (a) except where noted):
- `synth/arr_lead`, `synth/arr_flat` (666): `fx_{w,w0,n}_c{0.3,0.7,1,2,5,inf}_{full,h0..h4}` with checkpoint
  subfolders `T60..T300`, and `unweighted`, `weighted`, `weighted_bfa0`; 5,000 or 10,000 rows, no provenance; the
  inputs of the factorial analysis self-test and of the display mocks (`synth/fixed_factorial.json`,
  `synth/sel_factorial.json`). No real data.
- `smoke_fx`, `smoke_fx_xgb` (35): `fx_n_c0.3_*`, `fx_n_c0.7_*`, `fx_w0_cinf_*`, `fx_w_c2_*`, `unweighted_sub0`,
  `weighted_bfa0`, `weighted_mds2`; 2,707-3,000 rows, 4-5 labels, 2026-09-24 12:53-12:57 UTC.
- `tier0/` (8), real Santander data, all under PREREG_v2 provenance (commit d070f8b, plan 3a60297), 2026-09-17
  15:22-15:36 UTC, before the governed runs: `lgbm_anchor/weighted_sub0` and `lgbm_anchor2/{un,}weighted_mds2` are
  the determinism anchors that deviation C33 (b) reports (retrains of S06 draw 0 and of the S02/S03 c = 2 pair,
  compared by hash); `lgbm_smoke/{unweighted_mds2_sub1, weighted_bfa0_mds2_sub1}` a full-scale pipeline smoke of the
  S09/S12 configurations; `xgb_anchor`, `xgb_smoke` 1-2 labels (C33 (a)). No analysis reads any of them.
- Other scratchpad smokes: `det_mlp` (T1 determinism, 20,000 rows, 200 labels), `smoke_mlp`, `smoke_flush` (T1 and
  the flush-denormal amendment, DEV:8), `smoke_tuned`, `smoke_tuned2` (E7, 3 labels, 2-6 trees), `smoke_e2_arrays`
  (T2, 20 labels), `smoke_t5b` (the disclosed T5b 20-label smoke test, DEV:18 row 11, PREREG_v1.md:24, S8:410),
  `xgb_smoke`, `xgb_smoke2` (2026-09-12, 400,000 rows, 3 labels; the run that exposed base_score clamping,
  SXG:225-227). `smoke_g1a_sat`, `smoke_g3a` hold JSON-equal copies of S01's run_meta (class b).
- `C:/dev/msc-thesis/_archive/experiments`: `outputs_uq_real_full_presignfix` = **(b) earlier version of H02**
  (2026-05-17, superseded by `outputs_uq_real_full_signfix`); `outputs_cal_extra_L24_wg_presignfix` out of scope
  (calibrator analysis); `cikm_v3_xgboost_w_witness/outputs_smoke{,_sharpened}` (a) smoke of an unweighted XGBoost
  regime witness (its RESULTS.md: "smoke scale", `--max-rows 3_000_000`).
- `C:/dev/msc-thesis/manuscript/figures/run_meta.json`: Bank Marketing (41,188 samples), out of scope.
- The three unreadable run_meta are empty Drive files in `transfer/outputs_matched_pair/weighted_mds{1,5}` and
  `transfer/instacart_outputs_mlp/wr`: (b) copies of I02 and M01 (their siblings are JSON-equal to I01/I02/I04/M01).

**Git history** (names from `extended/git_result_paths.md` and `git ls-tree` / `git log` per ref; blobs read only
for non-factorial run_meta and summary files):
- Paper repository (45 refs, 28 worktrees): 172 result-like paths on ecir27; **no result path exists only on another
  ref**. Removed in history: 29 `results/*.json` moved to `artifacts/results/canonical/` at af21208 (2026-09-11
  refactor; earlier versions of the canonical files), and `data/matched_pair/{unweighted,weighted,weighted_mds0.7,
  weighted_mds2}/run_meta.json` plus `data/santander_run_meta.json`, removed at c95965d (2026-09-10): (b) copies of
  S01 and S02 (same config and generated_at, 2026-09-07 04:21-04:39) and of S20 (2026-05-21 15:17, 100 trees). The
  only factorial-named result path on any ref is `artifacts/results/factorial_invocations.log` (name only; not opened).
- msc-thesis (32 refs): 86 result-like paths on main, 90 only on other refs. Branches thesis/wgboost-dirichlet-uq and
  aw-local-20260908 track copies of the matched-pair run_meta (S01-S06, I01-I05, M01) and the arXiv re-derivation
  results (b). `cikm_v3_xgboost_w_witness/outputs_smoke`, `outputs_cal_extra_L24_wg` and `outputs_uq_real_full` were
  moved to `_archive/` at 702d13e (2026-05-27): the archived copies above. **origin/cikm-v4-extended-baselines**
  (dd45feb, 2026-05-25, "N/W/S regime sweep across CatBoost / MLP / EDL-MLP") holds 10 witness runs that exist on no
  disk; they include a class-weighted CatBoost arm and its unweighted twin: **(c), added to A1 as row G01**.
- farm (143 paths; Kaggle competitions, many deleted 2026-07-17 to 07-23), nsamp-eval-workspace (2; RAG evaluation),
  wtslip-anon-src (165; the anonymised mirror of the paper repository: copies of the canonical files and of `data/`),
  claude-skills and corpdocs (0): out of scope or copies.

**The one experiment missing from the first pass (c), row G01.** On branch origin/cikm-v4-extended-baselines only,
Santander L24 at smoke scale (3,000,000 panel rows; 1,533,627 training rows), 2026-05-25:
`cikm_v4_catboost_w_witness/outputs_smoke` (CatBoost Logloss, 50 iterations, depth 6, `auto_class_weights=None`) and
`outputs_smoke_W` (the same with `auto_class_weights=Balanced`) form a matched class-weight pair on a third boosting
library: MAP@7 raw 0.7917 vs 0.6758, per-label isotonic 0.7922 vs 0.7925 (the branch's `compare_summary.csv`, thesis
calibration protocol, not the ECIR protocols). `outputs_smoke_S` is a 5-iteration, depth-3 unweighted CatBoost. The
MLP witness `outputs_smoke_W` differs from `outputs_smoke` only by an unrecorded flag; the script's `--pos-weight`
(train_mlp_w_witness.py:95-99, default 1.0, "e.g. 50") is the likely one, and its raw ECE (0.0348 against 0.0005)
fits a common positive weight, but the run does not record it. The EDL-MLP variants change the evidence cap or the
network size, not a class weight. Neither run records its start (CatBoost's initial score for Logloss depends on
`boost_from_average`, not recorded). **Effect on sections B-E: none.** It is a thesis-era smoke-scale study on
another learner and protocol; it bears on no registered comparison, cannot change a decision of C, and adds no
correction to B (it is not a W0 run on record, so B1 stands as written). If the paper ever mentions other libraries,
it is a single smoke-scale run, descriptive.

#### Generated tables (extended_coverage.md)

run_meta.json files: 6477 readable (1108 distinct by content) + 3 unreadable.

| class | distinct run_meta | files incl. copies |
|---|---|---|
| row | 273 | 1627 |
| copy | 97 | 4111 |
| earlier | 1 | 1 |
| smoke | 730 | 731 |
| missing | 0 | 0 |
| oos | 7 | 7 |
| unexplained | 0 | 0 |
| unreadable (classified by path) | 3 | 3 |

Evidence directories without a run_meta: 280: copy 199, oos 64, row 6, smoke 11

#### Copies and listing rows, by row of A1

| row | distinct run_meta | files | canonical copy (example) |
|---|---|---|---|
| H01 | 5 | 5 | EXP/santander_product_proxy/outputs_enhanced |
| H02 | 6 | 6 | EXP/santander_product_proxy/outputs_uq |
| H03 | 3 | 3 | EXP/santander_product_proxy/outputs_cc |
| I01 | 6 | 168 | EXP/instacart_product/outputs_matched_pair/unweighted |
| I02 | 15 | 418 | EXP/instacart_product/outputs_matched_pair/weighted_mds0.3 |
| I03 | 6 | 247 | EXP/instacart_product/outputs_matched_pair/unweighted_mds0.3 |
| I04 | 18 | 504 | EXP/instacart_product/outputs_matched_pair/unweighted_sub0 |
| I05 | 8 | 166 | EXP/instacart_product/outputs_matched_pair/unweighted_t600 |
| I06 | 1 | 65 | EB:EXP/instacart_product/outputs_matched_pair/weighted_common |
| I07 | 2 | 128 | EB:EXP/instacart_product/outputs_matched_pair_margin/unweighted |
| I09 | 1 | 2 | EB:EXP/instacart_product/outputs_capsel_draws/weighted_bfa0_mds5 |
| M01 | 8 | 336 | EXP/instacart_product/outputs_mlp/w1 |
| M02 | 10 | 266 | EXP/instacart_product/outputs_mlp_prior_lr0.001/w1p |
| S01 | 4 | 172 | EXP/santander_product_proxy/outputs_matched_pair/unweighted |
| S02 | 13 | 420 | EXP/santander_product_proxy/outputs_matched_pair/weighted_mds0.3 |
| S03 | 10 | 415 | EXP/santander_product_proxy/outputs_matched_pair/unweighted_mds0.3 |
| S04 | 6 | 168 | EXP/santander_product_proxy/outputs_matched_pair/weighted_10r |
| S05 | 3 | 66 | EXP/santander_product_proxy/outputs_matched_pair/weighted_common |
| S06 | 18 | 504 | EXP/santander_product_proxy/outputs_matched_pair/unweighted_sub0 |
| S07 | 12 | 378 | EB:EXP/santander_product_proxy/outputs_matched_pair/unweighted_sub3 |
| S08 | 4 | 164 | EXP/santander_product_proxy/outputs_matched_pair_margin/unweighted |
| S09 | 24 | 24 | EXP/santander_product_proxy/outputs_capsel_draws/unweighted_mds2 |
| S10 | 80 | 80 | EXP/santander_product_proxy/outputs_capsel_draws/unweighted_mds0.3_sub0 |
| S11 | 8 | 8 | EXP/santander_product_proxy/outputs_capsel_draws/unweighted |
| S12 | 10 | 10 | EXP/santander_product_proxy/outputs_capsel_draws/weighted_bfa0_mds2_sub0 |
| S13 | 6 | 6 | EXP/santander_product_proxy/outputs_capsel_extra/unweighted_bfa0_mds1 |
| S14 | 2 | 2 | EXP/santander_product_proxy/outputs_capsel_extra/unweighted_bfa0 |
| S15 | 10 | 10 | EXP/santander_product_proxy/outputs_capsel_extra/unweighted_bfa0_mds2_sub0 |
| S16 | 2 | 2 | EXP/santander_product_proxy/outputs_capsel_extra/weighted_sqrt_bfa0_mds2 |
| S17 | 2 | 2 | EXP/santander_product_proxy/outputs_capsel_draws/weighted_sqrt |
| S18 | 4 | 4 | EXP/santander_product_proxy/outputs_rounds_t300/unweighted_mds2 |
| S20 | 1 | 1 | EXP/santander_product_proxy/outputs_lgbm_baseline |
| X01 | 20 | 820 | EXP/santander_product_proxy/outputs_matched_pair_xgb/unweighted |
| X02 | 10 | 10 | EXP/santander_product_proxy/outputs_matched_pair_xgb_clamped/unweighted |
| X03 | 4 | 130 | EXP/santander_product_proxy/outputs_matched_pair_xgb_default/unweighted |
| X04 | 22 | 22 | EXP/santander_product_proxy/outputs_capsel_draws_xgb/unweighted_mds2 |
| X05 | 4 | 4 | EXP/santander_product_proxy/outputs_capsel_draws_xgb/weighted_bfa0 |
| X06 | 1 | 1 | EXP/santander_product_proxy/outputs_capsel_extra_xgb/unweighted_bfa0_mds2 |
| X07 | 1 | 1 | EXP/santander_product_proxy/outputs_capsel_extra_xgb/unweighted_bfa0 |

#### Smoke tests, tooling checks, earlier versions and out of scope (run_meta)

| class | group | distinct | files | configuration names | reason |
|---|---|---|---|---|---|
| earlier | H02 | 1 | 1 | outputs_uq_real_full_presignfix | pre-sign-fix WGBoost / spw run of 2026-05-17, superseded by outputs_uq_real_full_signfix (row H02) |
| oos | analysis of thesis arrays | 1 | 1 | outputs_cal_extra_L24_wg_presignfix | calibrator comparison on the pre-sign-fix WGBoost arrays; no model trained |
| oos | analysis of thesis arrays (H01/H02) | 2 | 2 | outputs_cal_extra_L24_lgbm, outputs_cal_extra_L24_lgbm_spw | AW listing (section A2 first pass): calibrator comparisons on existing thesis arrays; no model trained |
| oos | thesis UQ / WGBoost studies | 2 | 2 | outputs_shrinkage_l2, outputs_shrinkage_pilot | AW listing (section A2 first pass): L2 shrinkage study of WGBoost, not a class-weight arm |
| oos | thesis binary tasks | 1 | 1 | figures | Bank Marketing run_meta (41,188 samples) behind thesis figures |
| oos | thesis calibration witnesses (no class-weight arm trained) | 1 | 1 | instacart_calibration | AW listing (section A2 first pass): unweighted department-level LightGBM (run_meta is_unbalance False) and its calibrator comparison |
| smoke | S-cikm | 1 | 1 | outputs_smoke | CIKM v3 XGBoost regime witness, smoke scale (3,000,000 panel rows), unweighted, archived (RESULTS.md) |
| smoke | S-e2 | 2 | 3 | unweighted, weighted | T2 margin smoke: 20 Instacart labels |
| smoke | S-mlp | 4 | 4 | w1p, wrp | MLP determinism check for T1 (20,000 rows, 200 labels) |
| smoke | S-mlp | 5 | 5 | w1, w1p, wrp | T1 smoke and the flush-denormal check of the amendment (DEV:8): 3,000 rows, 50 labels |
| smoke | S-smoke-fx | 35 | 35 | T120, T20, T40, T60, fx_n_c0.3_{full,h*}, fx_n_c0.7_{full,h*}, fx_w0_cinf_{full,h*}, fx_w_c2_{full,h*}, unweighted_sub0, weighted_bfa0, weighted_mds2 | factorial trainer smoke on 2,707-3,000 rows and 4-5 labels (2026-09-24 12:53-12:57 UTC), before PREREG_v4 was filed |
| smoke | S-synth | 666 | 666 | T120, T180, T240, T300, T60, fx_n_c0.3_{full,h*}, fx_n_c0.7_{full,h*}, fx_n_c1_{full,h*}, fx_n_c2_{full,h*}, fx_n_c5_{full,h*}, fx_n_cinf_{full,h*}, fx_w0_c0.3_{full,h*}, fx_w0_c0.7_{full,h*}, fx_w0_c1_{full,h*}, fx_w0_c2_{full,h*}, fx_w0_c5_{full,h*}, fx_w0_cinf_{full,h*}, fx_w_c0.3_{full,h*}, fx_w | synthetic arrays (5,000-10,000 rows, no provenance) written for the factorial analysis self-test and display mocks; configs fx_{w,w0,n}_c{0.3..inf}_{full,h0-h4} and unweighted/weighted/weighted_bfa0 |
| smoke | S-t5b | 1 | 1 | weighted_common | the T5b 20-label smoke test, disclosed as prior information (DEV:18, row 11; PREREG_v1.md:24; S8:410) |
| smoke | S-tier0-anchor | 3 | 3 | unweighted_mds2, weighted_mds2, weighted_sub0 | deviation C33 (b) determinism anchors: full-scale AW retrains of S06 draw 0 (weighted_sub0) and of the S02/S03 c = 2 pair, compared by hash only (2026-09-17 15:25-15:36 UTC) |
| smoke | S-tier0-smoke | 2 | 2 | unweighted_mds2_sub1, weighted_bfa0_mds2_sub1 | PREREG_v2 pipeline smoke at full scale (unweighted_mds2_sub1, weighted_bfa0_mds2_sub1 = S09/S12 draw-1 configurations) before the governed runs (15:27-15:30 UTC); read by no analysis |
| smoke | S-tier0-xgb | 3 | 3 | unweighted_mds2_sub0, weighted_bfa0_mds2, weighted_mds2 | C33 (a) XGBoost intercept check: 1-2 labels, 270k-300k rows or full rows |
| smoke | S-tuned | 4 | 4 | unweighted, unweighted_t2, unweighted_t4, unweighted_t6 | E7 tuned-pair smoke: 3 labels, 2-6 trees |
| smoke | S-xgb | 4 | 4 | unweighted, weighted_mds0.3 | XGBoost smoke of 2026-09-12 (400,000 rows, 3 labels) that exposed base_score clamping (SXG:225-227) |

#### Unreadable run_meta (empty files on the Drive)

| class | row | path | reason |
|---|---|---|---|
| copy | I02 | G:/マイドライブ/06_研究/00_msc_Thesis/transfer/outputs_matched_pair/weighted_mds1/run_meta.json | empty Drive copy of an Instacart W cap arm (siblings in this folder are JSON-equal to I01/I02/I04) |
| copy | I02 | G:/マイドライブ/06_研究/00_msc_Thesis/transfer/outputs_matched_pair/weighted_mds5/run_meta.json | empty Drive copy of an Instacart W cap arm (siblings in this folder are JSON-equal to I01/I02/I04) |
| copy | M01 | G:/マイドライブ/06_研究/00_msc_Thesis/transfer/instacart_outputs_mlp/wr/run_meta.json | empty Drive copy of the Instacart MLP wr arm (sibling w1 is JSON-equal to M01) |

#### Evidence directories without a run_meta

| class | group | directories | reason | examples |
|---|---|---|---|---|
| copy | CAN | 108 | copy of the canonical / R-POP result files at some commit (worktree of the paper repository) | C:/dev/capsel-aw/artifacts/results/canonical; C:/dev/capsel-extra/artifacts/results/canonical ... |
| copy | EBL | 1 | the EB mechanical listing itself | G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/inventory_eb |
| copy | I06-I07 | 1 | EB report of 2026-09-15 (T2, T5b runs) | G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/2026-09-15 |
| copy | I08 | 1 | EB report of the registered Instacart draw analysis | G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/2026-09-24_capsel_analysis |
| copy | I09 | 1 | EB report of the Instacart W0 arms | G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/2026-09-19_instacart_w0 |
| copy | S07 | 1 | EB report of the P4 draws 3-5 | G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/2026-09-16/P4 |
| copy | V0 | 1 | EB report of the V0 verification (recomputed arXiv files); no training | G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/2026-09-15/V0 |
| copy | analysis | 3 | EB report of the gates and of G1a on Instacart (analyses of I01) | G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/2026-09-16/G; G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/2026-09-16/G1aI ... |
| copy | infra | 82 | copy of the Instacart eda.json (init-score check, dataset EDA) in a worktree or mirror of the paper repository | C:/dev/capsel-aw/data/instacart/results; C:/dev/capsel-extra/data/instacart/results ... |
| oos | analysis of thesis arrays (H01/H02) | 3 | AW listing: bootstrap / prevalence-dispersion re-analysis; no model trained | C:/dev/msc-thesis/experiments/santander_product_proxy/outputs_bootstrap_ci; C:/dev/msc-thesis/experiments/santander_product_proxy/outputs_prev_var_sweep ... |
| oos | analysis of thesis arrays (H01/H02) | 4 | AW listing: calibrator comparison per regenerated arm (N, S, W); no model trained | C:/dev/msc-thesis/experiments/santander_product_proxy/outputs_regen; C:/dev/msc-thesis/experiments/santander_product_proxy/outputs_regen/N ... |
| oos | analysis of thesis arrays (H01/H02) | 6 | AW listing: calibrator comparisons on existing thesis arrays; no model trained | C:/dev/msc-thesis/experiments/santander_product_proxy/outputs_cal_extra; C:/dev/msc-thesis/experiments/santander_product_proxy/outputs_cal_extra_br ... |
| oos | analysis of thesis arrays (H01/H02) | 1 | AW listing: top-K selection-bias analysis of the S and N arrays; no model trained | C:/dev/msc-thesis/experiments/slate_max_bias/results |
| oos | infrastructure | 1 | AW job-chain logs of 2026-09-08 (aw_chain_summary.json lists exports, no result) | C:/dev/msc-thesis/outputs/aw |
| oos | infrastructure | 2 | AW listing: arXiv v2/v3 re-derivation snapshot (code and results duplicating the canonical files) | C:/dev/msc-thesis/experiments/arxiv_v2_rederive/results; C:/dev/msc-thesis/experiments/arxiv_v3_rederive/results |
| oos | infrastructure | 1 | AW listing: customer ids of the test rows (input of T3 and the cluster bootstraps) | C:/dev/msc-thesis/experiments/santander_product_proxy/customer_ids |
| oos | infrastructure | 1 | AW listing: eda.json (init-score check, dataset EDA) | C:/dev/msc-thesis/experiments/instacart_product/results |
| oos | infrastructure | 1 | AW listing: input data (Kaggle CSV, processed features) | C:/dev/msc-thesis/experiments/instacart_product/data/processed |
| oos | infrastructure | 1 | AW listing: preprocessed feature matrices (input of every Santander arm; no model) | C:/dev/msc-thesis/experiments/santander_product_proxy/outputs_matched_pair/features_cache |
| oos | infrastructure | 1 | AW listing: project folder (scripts); its outputs are mapped | C:/dev/msc-thesis/experiments/santander_product_proxy |
| oos | infrastructure | 1 | Instacart processed features (input data) | G:/マイドライブ/06_研究/00_msc_Thesis/transfer/instacart_processed |
| oos | other projects | 16 | corpdocs (document-processing project) | C:/dev/corpdocs/data_open/far_trans; C:/dev/corpdocs/data_open/far_trans/cache ... |
| oos | other projects | 6 | farm (Kaggle competitions) | C:/dev/farm/rogii-wellbore/experiments; C:/dev/farm/rogii-wellbore/experiments/cnn_mtp_summaries/field_t32 ... |
| oos | other projects | 2 | nsamp-eval-workspace (RAG evaluation) | C:/dev/nsamp-eval-workspace/experiments/rag_eval; C:/dev/nsamp-eval-workspace/experiments/rag_eval/results |
| oos | other projects | 2 | old unrelated code (svi_mssm) data | G:/マイドライブ/06_研究/old/code/svi_mssm-main/data; G:/マイドライブ/06_研究/old/code/svi_mssm-main_1/data |
| oos | thesis EDA / data | 2 | AW listing: exploratory data analysis, no model | C:/dev/msc-thesis/experiments/santander_product_proxy/outputs_eda_2M; C:/dev/msc-thesis/experiments/santander_product_proxy/outputs_eda_full |
| oos | thesis UQ / WGBoost studies | 1 | AW listing: WGBoost sign-bug and shrinkage audits, not a class-weight arm | C:/dev/msc-thesis/experiments/wgboost_audit |
| oos | thesis binary tasks | 5 | AW listing: UCI Bank Marketing (binary), not one-vs-rest top-K | C:/dev/msc-thesis/experiments/bank_marketing_ab_experiment/outputs_eda; C:/dev/msc-thesis/experiments/bank_marketing_ab_experiment/outputs_oof_20260502 ... |
| oos | thesis binary tasks | 1 | AW listing: contact-budget allocation on Bank Marketing (binary) | C:/dev/msc-thesis/experiments/open_data_sales_allocation/snapshots/v1.0_uci-bank-marketing |
| oos | thesis binary tasks | 1 | Bank Marketing recovery record | G:/マイドライブ/06_研究/00_msc_Thesis/06_復元記録/bank_outputs_20260707_原本 |
| oos | thesis binary tasks | 1 | securities L3 EDA | G:/マイドライブ/06_研究/L3/outputs_l3_eda |
| oos | thesis calibration witnesses (no class-weight arm trained) | 1 | AW listing: per-label vs pooled isotonic on MULAN medical | C:/dev/msc-thesis/experiments/mulan_fallback_check |
| oos | thesis calibration witnesses (no class-weight arm trained) | 1 | AW listing: regime-generality analysis (synthetic, MLP witness, MEKA); reuses calibrator outputs, trains no class-weight arm | C:/dev/msc-thesis/experiments/w_regime_generality/outputs |
| oos | thesis calibration witnesses (no class-weight arm trained) | 1 | AW listing: unweighted department-level LightGBM (run_meta is_unbalance False) and its calibrator comparison | C:/dev/msc-thesis/experiments/instacart_calibration/outputs_cal_extra |
| oos | thesis calibration witnesses (no class-weight arm trained) | 1 | AW listing: witness analysis of the H04 aisle spw predictions (no model trained); frozen and deprecated | C:/dev/msc-thesis/experiments/instacart_w_witness/outputs |
| row | H02 | 1 | AW listing: thesis WGBoost + per-label spw LightGBM (60 trees); uq_regen feeds S_orig and W_wgboost of the ladder | C:/dev/msc-thesis/experiments/santander_product_proxy/outputs_uq_real_full_signfix/dirichlet_decision |
| row | H04 | 2 | AW listing: thesis Instacart aisles: LightGBM with and without spw (frozen 2026-09-07) | C:/dev/msc-thesis/experiments/instacart_aisle/outputs_cal_extra; C:/dev/msc-thesis/experiments/instacart_aisle/outputs_cal_extra_nobal |
| row | H05 | 3 | AW listing: thesis pooled-isotonic reproduction: per-label spw LightGBM (200 trees) on MULAN scene and synthetic data | C:/dev/msc-thesis/experiments/pooled_iso_reproduction/outputs_scene; C:/dev/msc-thesis/experiments/pooled_iso_reproduction/outputs_synthetic ... |
| smoke | S-cikm | 1 | CIKM v3 witness smoke outputs (unweighted XGBoost) | C:/dev/msc-thesis/_archive/experiments/cikm_v3_xgboost_w_witness/outputs_smoke_sharpened |
| smoke | S-tooling | 10 | smoke or verification outputs of analysis scripts (no training) | <home>/AppData/Local/Temp/claude/c--dev-odds-shift-slippage/4d91a960-3607-4cc1-9b30-c82235b31133/scratchpad/eb_phase2; <home>/AppData/Local/Temp/claude/c--dev-odds-shift-slippage/4d91a960-3607-4cc1-9b30-c82235b31133/scratchpad/smoke_e2_results ... |

Unexplained: none

### A3. Disagreements between the sources, and how each was settled

| # | item | Pass A | Pass B | Codex audit | Codex explore | mechanical | verdict and evidence |
|---|---|---|---|---|---|---|---|
| 1 | Uncapped Santander draws 0-2: calibrated scores? | "partly scored (no per-label prior-fallback calibrated score)" | santander_seeds (0-2) | odds share only | seeds + odds share | AWL/EBL: sub0-2 on both, sub3-5 on EB only | **Scored for 0-2**: santander_seeds.json /summary/S_per_label_iso_prior_te [0.7889, 0.7853, 0.7909], N [0.8188, 0.8166, 0.8194], printed SUPP:320. Draws 3-5: raw and what-if only (santander_odds_share_draws.json). Pass A wrong |
| 2 | Machine-sensitivity pair on EB | trained, never scored | "status unknown" | not listed | not listed | EBL: SPP/outputs_capsel_draws_A/{weighted,unweighted}_mds2_sub0, 09-19 02:35 / 02:30 | **Trained, never scored** (no CAN file or doc names it; grep) |
| 3 | XGBoost "N0" start | = twin (metrics identical) | "automatic intercept (= its own prior)" | treated as an N0 control (+0.00336) | "0/automatic-control start" | - | **It is the twin's start**: run_meta per_label intercept_logit = logit(pi_j) for every label of outputs_capsel_extra_xgb/*; /initial_score_variants/xgb_c2/N0_minus_W0 equals /start_control_full/xgb_c2/N_minus_W0 at full precision. S8:282 already says so; C37 and SXG:70-71 do not |
| 4 | MULAN XGBoost start | probably weighted prior; version unrecorded | weighted prior (3.2) | not addressed | "learner default" | - | **At w = r, margin 0 = weighted prior under any version**: pre-2.0 base_score 0.5 is margin 0; 3.2.0's automatic intercept is logit 0 for w = r (X05 run_meta: 0.0 for all 24 labels, including a label with one positive). At sqrt(r) and w = 1 the start depends on the version, which no result records; requirements.txt:1-3, 10 pin 3.2.0 as "used to compute every result file"; the 8-set cells date from 2026-09-06 16:56 UTC, before the AW thesis .venv got xgboost 3.2.0 (dist-info 2026-09-08 13:00 JST), so the runtime version is unverified |
| 5 | Thesis class_weight='balanced' arm | weighted-prior start; would need rescoring | "same ratio, different normalization" | out of scope | out of scope | AWL: outputs_real_full has 0 arrays | **Weighted-prior start**: LGBMClassifier(class_weight='balanced') (SPP/train_models.py:93-99) turns the class weight into sample weights, which set LightGBM's initial score to the weighted prior (tests/test_lightgbm_start_rule.py:37-45). **Rescoring is impossible without retraining**: no prediction arrays were kept |
| 6 | Instacart common weight reported? | yes (Supp T5) | yes (S8 T5b) | - | "not found in the ECIR TeX" | EBL: IP/outputs_matched_pair/weighted_common 09-15 17:59 | **Reported**: S8:410 (21.11% at 1.0, raw 0.001, iso 0.200). Codex explore wrong; its run_meta is on EB, not AW |
| 7 | Uncapped N0 and the N0 draws | never scored | never scored | never scored | never scored | AWL: both, with run2 | **Never scored**: no script reads them (capsel_extra.py:172-205; capsel_draws.py:286-291); no CAN `_meta.inputs` names them |
| 8 | "computed twice for the initial-score arms" (S8:282) | inexact | - | - | - | AWL: outputs_capsel_extra_run2 holds only unweighted_bfa0, _mds2, _mds2_sub0-4 | **False for** W0/N0 at c = 1 and 5, both sqrt(r) arms and both XGBoost N0 arms (one computation each) |
| 9 | Experiment B arms | partly scored | calibrated same-cap never scored | "five-cap grid trained" | "draws ... per cap" | 40 arms + run2 | **Scored**: validation raw by cap, own-cap calibrated (W c = 2 vs N c = 5), raw slippage at every cap. **Never**: calibrated same-cap W vs N at c != 2 |
| 10 | PREREG_v2 interaction and W_cal - N_raw printed? | never printed | (in capsel_extra) | "no scored-but-unreported result" | - | - | **Registered (PREREG_v2_capsel.md:63-64), scored (*_capsel_draws.json /draws/{proto}/{s}/interaction, /one_sided_Wcal_minus_Nraw), not printed** (S8:372 lists the other registered items; MAIN:202 quotes two full-data single runs). Codex audit D.1 wrong |
| 11 | PREREG_v4 0(iv) | inexact (Santander T = 60 cells) | false (a) and (b) | false: omits Instacart T > 60 | "no direct falsehood" | - | **False for the Santander full-fit 60-tree cells** (B2). Not false for Instacart T > 60: Instacart's section-2 cell is 60 trees (PREREG_v4:38-40), and the curve is "in the paper" ((i)) |
| 12 | PREREG_v2 header | "no W0 value" inexact | omits uncapped deployment twin values | - | "no contradiction" | - | **False as worded, true for S1-S3** (B1): santander_deploy.json /unweighted (2026-09-09 04:04 UTC) is a deployment-protocol twin value |
| 13 | v7 draft opening vs 0(ii) | - | - | conflict | not read | - | **No conflict**: the opening (draft:3-4, 9-10) excludes only "Santander, bookmarks or Instacart" results; 0(ii) discloses the four benchmarks |
| 14 | C37 omits N0 c = 1, 5, uncapped | - | - | yes | - | - | **Refuted**: C37 names `unweighted_bfa0*` (DEV:73), which covers them; its real errors are B11 |
| 15 | C41 (a) "0.036 at the default start" | - | - | misstatement | - | - | **Already corrected** by C41 (k) (0.0389 dep) |
| 16 | PREREG_v4/v5 section 8 threads and workers | - | - | false | - | - | **Already corrected** by C52 (1), (2) (DEV:88) |
| 17 | "weighted_sqrt in PREREG_v2's draw directories" (PREREG_v6:26-27) | - | full-data retrain | misleading | implies sqrt(r) draws | AWL: capsel_draws{,_run2}/weighted_sqrt, n_train 8,248,933 | **Misleading**: a full-data retrain (C34); no sqrt(r) draw exists (B7) |
| 18 | sqrt(r) retrain scored? | outside CAN | no CAN file | - | "scored" (conflated with the released arm) | - | **No CAN file names capsel_draws/weighted_sqrt** (grep); values only DEV:70 |
| 19 | Instacart T = 400 / 600 | raw only | raw only | - | "every checkpoint scored" | - | **Raw curve only** at 400/600 (instacart_tuned_curve.json /checkpoints/*/{N,S}/map7_te_all); ladder at T* = 200 only |
| 20 | XGBoost clamped family | superseded | clamped base_score | - | "forced shared default" | 10 arms, AW | **Clamped base_score** (SXG:225-227 explains the replacement); never scored (ecir_plan.md:99-100) |
| 21 | Training cut-off | - | - | - | - | - | **v4: 2026-10-01 12:00 JST** (PREREG_v4:118); v5, v6: 10-02 12:00 JST |
| 22 | v5 bookmarks | - | - | KEEP | SHRINK | - | **KEEP** (C2) |
| 23 | v5 Instacart W | - | - | KEEP | CANCEL | - | **KEEP, run last** (C3) |
| 24 | v6 (a) | - | - | SHRINK (selection-only draws) | SHRINK (drop the four benchmarks) | - | **SHRINK Santander to selection-only draws; benchmarks as registered** (C4) |
| 25 | E3 | - | - | score the N0 assets; benchmarks only | benchmark N0 at W0's B* cells only | - | **CANCEL all; score nothing** (C6, D2) |
| 26 | Uncapped N0 worth scoring? | yes | - | "highest information gain" | - | - | **No**: predictable from cap invariance (D2-U1) |

---

## B. Misstatements and omissions in the registrations and records

Registered files are not edited; every correction goes into one new correction deviation. **R** = a reviewer would
care, **P** = a replicator would care.

| # | where (file:line) | current text (exact) | kind | evidence | proposed correction sentence | R / P |
|---|---|---|---|---|---|---|
| B1 | PREREG_v2_capsel.md:10-11 (repeated at S8:349) | "No deployment-protocol twin value, no capped draw, no Santander XGBoost c=2 twin value and no W0 (start-at-weighted-prior) value had been computed." | **FALSE** as worded (true for S1-S3) | santander_deploy.json /unweighted/per_label_iso_prior/map7 0.8184 and instacart_deploy.json /unweighted 0.2565 (generated 2026-09-09) are deployment-protocol values of the uncapped twins; weighted-prior starts existed in the MULAN xgb cells at w = r (learners.py:49-53; 8 sets 2026-09-06) and the thesis balanced arm (2026-05-16) | "No deployment-protocol value of a capped twin, no capped draw, no Santander XGBoost c = 2 twin value and no W0 value in settings S1-S3 had been computed; deployment-protocol values of the uncapped Santander and Instacart twins existed (2026-09-09), and two earlier runs started a weighted arm at its weighted prior without being recognised as such: the XGBoost cells of the MULAN dose-response at w = r (automatic intercept, margin 0) and the thesis LightGBM arm with class_weight='balanced'." | R low, P low |
| B2 | PREREG_v4_factorial.md:22-23 | "(iv) Nothing about any configuration of section 2: not on the 50% draws, not at T above 60 other than the two full-data T = 300/600 runs of (i), not with the 60/40 split of the benchmarks, not on Instacart's draws." | **FALSE** | The full-fit 60-tree cells of section 2 on Santander have the configuration of arrays trained earlier (on workstation B for the PREREG_v2 and C37 arms; the released W arms' machine is recorded only for c = 2, workstation A, C33 (b)): LightGBM W at c in {0.3, 1, 5} (S02), W and N at c = 2 and uncapped (S11, S09 reference), N at every cap (S03), W0 at 1, 2, 5, uncapped (S11, S13); XGBoost W at every cap and uncapped, N at 0.3, 1, 5, uncapped (X01) and 2 (X04), W0 at 2 and uncapped (X05) (ST:130-135 vs ST:62-121; one fit's first 60 trees do not depend on later trees). Among the five finite caps their validation scores gave W's 60-tree cap on both libraries (c = 2, cap_select_validation.json; the uncapped candidate was not scored on validation, but uncapped W's test raw MAP@7 is 0.117), and the twin's own 60-tree cap was c = 5 in 5 of 5 90% draws (santander_lgbm_capsel_draws.json /experiment_B_and_own_cap/*/selected_cap_twin) | "Section 0 (iv) is inexact: the full-fit 60-tree cells of section 2 on Santander repeat single full-data runs of the same configuration trained earlier, whose validation and test scores were known; from them W's 60-tree cap among the finite caps (c = 2 on both libraries) and, from PREREG_v2's draws, the twin's (c = 5 in five of five 90% draws) were known, so unless an uncapped cell wins on validation the Santander LightGBM B60 comparison repeats PREREG_v2's own-cap secondary (R1, 0.0162 to 0.0239) on 50% draws. Nothing was known on the 50% draws, above 60 trees except T = 300/600 at c = 2, on the 60/40 benchmark split, or on Instacart's draws." | **R yes**; P yes (a reproduction check is free) |
| B3 | PREREG_v4_factorial.md:18-20 | "(ii) Seen on 2026-09-24 after PREREG_v2's analysis: the calibrated rare-tercile recall@7 of N, W and W0 in the five 90% draws ..." | INCOMPLETE | Full-data rare-tercile recall by start and cap existed since 2026-09-18/19 (capsel_extra.json /start_control_full/*/N_minus_W0/deployment/arms/*/rare_tercile_recall7, /round_budget; instacart_start_control*.json) and in the macro file (numbers.tex:2652-2728); only the uncapped W0 values are printed (S8:280, 284) | "Also existing before this plan, single full-data runs: calibrated rare-tercile recall@7 of W, W0 and N on Santander LightGBM and XGBoost (uncapped and c = 2), Instacart (uncapped and c = 5) and of W and N at T = 300 and 600; at the selected caps the twin led W0 on this utility (0.647 vs 0.627; 0.653 vs 0.633; 0.168 vs 0.143), uncapped W0 led (0.627 vs 0.147; 0.627 vs 0.047; 0.144 vs 0.056)." | **R yes** (co-primary chosen with this in view) |
| B4 | PREREG_v5_factorial.md:22-23 | "(v) On Instacart, the released full-data uncapped weighted arm from the default start (...) and the full-data W0 run; nothing on the 50% draws with any arm." | INCOMPLETE | Three 90% uncapped draws of W and N (I04: twin ahead +0.0247 / +0.0262 / +0.0259 ts, instacart_seeds.json), T = 200-600 (I05), the common weight (I06), the margin retrain (I07) | "Also known: the default-start pair on three 90% draws (twin ahead after calibration by 0.025 to 0.026 in each, test-split protocol), at 200 to 600 trees, with a common weight and retrained with margins; section (b)'s default-start comparison therefore rechecks a known, stable deficit." | R moderate |
| B5 | PREREG_v6_factorial.md:28-29 | "An unweighted booster started at margin 0 (N0) exists on Santander at c = 2, on the full data (N0 minus W0 -0.0023, inside the margin) and on PREREG_v2's five 90% draws (C37)." | INCOMPLETE (selective) | N0 also at c = 1 and 5 (S13: -0.0004 / -0.0025 dep; ts -0.0043 / -0.0072, printed S8:282); the c = 2 ts value -0.0069 is beyond the margin; uncapped N0 (S14) and the draws (S15) trained, never scored; XGBoost "N0" (X06, X07) has the twin's start | "N0 exists on Santander LightGBM on the full data at c = 1, 2 and 5 (N0 minus W0 -0.0004, -0.0023, -0.0025 under the deployment protocol; -0.0043, -0.0069, -0.0072 under the test-split protocol, the last two beyond the margin in the weighted arm's favour), uncapped and on PREREG_v2's five 90% draws at c = 2 (trained twice, never scored). The XGBoost arm named N0 in C37 keeps the automatic intercept of an unweighted booster, logit(pi_j), which is the twin's start; at c = 2 every stored metric equals the twin's." | **R yes** (6 (b)-(c) rest on N0); P yes |
| B6 | PREREG_v6_factorial.md:30-31 | "... nothing started at logit(pi_j) + ln w_j for this weight, and nothing on Instacart's N0." | **FALSE under the pinned version** (probable; unverifiable per run) | The MULAN xgb cells at w = sqrt(r) (corel5k, bibtex, enron in mulan_dose_response.json; corel16k in _corel16k.json) use scale_pos_weight with no base margin (learners.py:49-53); XGBoost >= 2.0 then starts at the weighted prior; requirements.txt:10 pins 3.2.0; no result records the runtime version | "... nothing with LightGBM started at logit(pi_j) + ln w_j for this weight: the earlier MULAN XGBoost cells at w = sqrt(r) (depth 5, 200 trees, 70/30 split) used XGBoost's automatic intercept, which under the pinned version 3.2.0 is that weighted prior; their runtime version is not recorded." | R moderate, **P yes** |
| B7 | PREREG_v6_factorial.md:26-27 | "weighted_sqrt in PREREG_v2's draw directories (C39)" | INCOMPLETE (misleading) | SPP/outputs_capsel_draws{,_run2}/weighted_sqrt, n_train 8,248,933 (AWL), 09-17 22:23 / 22:26: a full-data retrain (C34); no sqrt(r) draw exists | "weighted_sqrt in PREREG_v2's directories is a full-data retrain of the uncapped sqrt(r) arm (C34), not a draw; no sqrt(r) arm was trained on any draw before this plan." | P yes |
| B8 | PREREG_v6_factorial.md:91-92 (6 (e)), printed at MAIN:267; also MAIN:251 | "In the factorial only Instacart has a twin started at the weighted arm's prior; elsewhere a lead from the weighted prior does not separate the weight from the start." | INCOMPLETE | A twin started at the weighted prior starts ln w_j from the best constant of its own loss, as W does at the default start: C41 (b) (DEV:77) and S8:278 say so; the Santander handicap measured at c = 2 is N0 - N = -0.0058 dep (`/initial_score_2x2/N0_minus_N`) | Add to the Limitations (the registered sentence stays): "A twin started at the weighted prior begins ln w_j away from the best constant of its own loss, as the weighted arm does at the default start (deviation C41 (b)); W0 against N0 therefore trades one start handicap for the other, and only a twin lead survives that reading." | **R yes** |
| B9 | PREREG_v7_factorial_DRAFT.md:17-19, 3-4, 9-10, 13, 35 | (iii) "... and on PREREG_v2's five 90% draws (values in the supplement's start-control paragraph). Nothing on the 50% draws, at another cap, or with a selected budget."; "before any configuration listed here has been trained"; "(i) ... deviations C45-C55"; "an arm whose six full-data configurations" | **FALSE** x4 (moot if E3 is cancelled) | No N0-draw value exists (B11); c = 1, 5 exist (S13); fx_n0_c{2,5,inf}_full at T = 60 repeat S13/S14 (ST:111-118); C55 is not in DEV (last row C54, DEV:90); three caps, so three full-data configurations (v7_check/report.md:83) | Not needed if the draft is withdrawn; if revived, use v7_check/report.md:37-38 verbatim for (iii) and state that the cap set was fixed after (iii) was read | R yes |
| B10 | C55_draft.md:1 | "... Filed before any Santander, bookmarks or Instacart result was opened." | INCOMPLETE | It was written after the four PREREG_v4 benchmark results were opened (MAIN:271 says C48-C55 were); it moves PREREG_v4 section 6's thesis sentence (PREREG_v4:87-91) out of the Conclusion without saying so (v7_check/report.md:23, 100) | Use the replacement row at v7_check/report.md:100, which adds "Filed after the four PREREG_v4 benchmark results had been opened and before any Santander, bookmarks or Instacart result was opened" and names the superseded rules | R yes |
| B11 | DEV:73 (C37) | "(a) N0, the unweighted arm started at the same non-prior point as W0 (`unweighted_bfa0*`), which completes the 2x2 of weight x initial score at c = 2 and in the five draws; ... reported as dated descriptive results ... the N0 arms live in outputs_capsel_extra, its second computation and outputs_capsel_extra_xgb" | **FALSE** x2 | (1) the five draws and the uncapped arm were never scored or reported (A3 #7); (2) the XGBoost arm starts at logit(pi_j), not at W0's point (A3 #3); the same claim is in the code comment SXG:70-71 | "C37 (a) is corrected: the N0 draws at c = 2 and the uncapped N0 were trained twice and never scored, so the 2x2 was completed on the full data at c = 1, 2 and 5 only; the XGBoost arm in outputs_capsel_extra_xgb keeps XGBoost's automatic intercept, which for an unweighted booster is logit(pi_j), the twin's start (at c = 2 every stored metric equals the twin's), so the XGBoost 2x2 was not completed." | **R yes, P yes** |
| B12 | DEV:75 (C39) | "Corrected in these records: C33, C34 and C37 above." | INCOMPLETE | C37 still carries both errors of B11 | covered by B11's sentence | P |
| B13 | DEV:76 (C40 (c)) | "... and a Santander draw-0 pair for machine sensitivity; both are descriptive and decide nothing." | INCOMPLETE | EBL: trained 2026-09-19 02:30 / 02:35 UTC; never scored; the machine effect at c = 2 is already measured on the full data (S8:278: released vs retrained ts gap) | "The draw-0 pair was trained on workstation A on 2026-09-19 and never scored; the full-data comparison of the released and retrained c = 2 pairs (Supp. S8) answers the machine question, so it is not scored." | P |
| B14 | DEV:77 (C41 (i)) | "The start control is a single full-data intervention per setting ..." | INCOMPLETE (minor) | Santander LightGBM also has the registered W0 draws (S12, R3) | "... single full-data runs per setting, apart from the five registered Santander LightGBM W0 draws at c = 2." | R low |
| B15 | MAIN:116; S8:216; DEV:67 (C31) with S8:341 | "Our XGBoost runs set the default start as a base margin"; "our runs override it with the per-label base margin"; `nMulanBoostPosSlip` "of their nnMulanBoostCells cells" | **FALSE** (the first two, for the MULAN and synthetic XGBoost runs); INCOMPLETE (the count) | learners.py:49-53 (no base margin); the 13 of 33 split by learner is lgbm_default 6, lgbm_strong 3, xgb 4 (**re-aggregation** of mulan_dose_response.json /datasets/*/cells/*\|w=r: map_raw < map_whatif_unweighted_plus_lnw) | "Our Santander XGBoost runs set the default start as a base margin; the public-benchmark and synthetic XGBoost learner keeps the automatic intercept, so its weighted cells start at the weighted prior (at w = r, margin 0). Of the 13 booster cells that lose more than predicted, 9 are default-start LightGBM (of 22) and 4 weighted-prior XGBoost (of 11)." | **R yes, P yes** |
| B16 | DEV:69 (C33 (a)); S8:216 | "... except for labels with about one training positive, where XGBoost 3.2 stops at logit -2.0 (checked on synthetic data)" | INCOMPLETE (minor) | In the Santander W0 runs every recorded intercept_logit is 0.0, including the label with one positive (run_meta of outputs_capsel_draws_xgb/weighted_bfa0{,_mds2}, per_label) | "... (seen on synthetic data only; in the Santander W0 runs every label's recorded intercept is 0)." | P |
| B17 | DEV:70 (C34); S8:274 | "raw MAP@7 0.6880 against the released 0.6881, cells at exactly 1.0 0.307% against 0.282%" | INCOMPLETE | No CAN file or `_meta.inputs` names capsel_draws/weighted_sqrt (grep); the computation is unpinned | "These two values were computed outside the canonical result files; no result file pins them." | P yes |
| B18 | S8:282 | "Each of these is one run per arm, computed twice for the initial-score arms and once for the round-budget arms" | **FALSE** | outputs_capsel_extra_run2 holds only unweighted_bfa0, _mds2 and _mds2_sub0-4 (AWL); W0/N0 at c = 1, 5, both sqrt(r) arms and both XGBoost N0 arms were computed once | "... computed twice for the uncapped and c = 2 arms and once for the c = 1 and c = 5 arms, the square-root arms, the XGBoost control and the round-budget arms." | P yes |
| B19 | S8:282 (`\nStartLgbmCOneShared`) | "with a shared weighted prior the twin minus the weighted arm is ... at c = 1 (its interval contains zero, so unresolved)" | INCOMPLETE | Below c = 2 an N0 first tree from margin 0 cannot split for rare labels and LightGBM may replace it by logit(pi_j) (v7 draft:31-34, found on synthetic data; v7_check/report.md:94); the stored c = 1 N0 is close to N (dep iso 0.8231 vs 0.8239; raw 0.8059 vs 0.8065) | "At c = 1 the arm started at zero may not be a same-start control: below a cap of 2 an unweighted first tree from zero can be replaced by the prior constant (checked on synthetic data), so the c = 1 value is reported without a reading." | R moderate |
| B20 | MAIN:96 | "N0, a twin from W0's start (Instacart, \cref{sec:decision})" | INCOMPLETE | Santander N0 full-data runs are printed in S8:278-282 | "(in the factorial on Instacart; full-data Santander runs in Supp. S8)" | R low |
| B21 | MAIN:219 (Table 2, PREREG_v6 row) | "C48--C55"; "four benchmarks' results; earlier sqrt runs" | INCOMPLETE (FALSE until C55 is filed) | C55 exists only as C55_draft.md; the row omits the N0 values of B5 | file C55 before the PDF; add "the Santander N0 runs" to the seen-before column | R low |

Checked and **not** upheld as misstatements: PREREG_v1 section 0 (line 24-25: P2 withdrawn as a proposal; T5 ran under
its own registration); PREREG_v3 section 0 (lines 10-33, accurate); PREREG_v4 0(iv) for Instacart T > 60 (A3 #11);
PREREG_v4/v5 section 8 threads (already C52); C41 (a)'s 0.036 (already C41 (k)); C37 omitting N0 at c = 1/5 (A3 #14);
the v7 opening (A3 #13).

---

## C. Keep, shrink or cancel

Timing basis (estimates, not measured on the sealed logs): Santander LightGBM 600-tree full fit 662.8-862.2 s
(run_meta total_fit_sec of SPP/outputs_rounds_t600/*), 60-tree 90% draw 120-125 s; XGBoost 60-round full fit
399.8-579.4 s (outputs_capsel_extra_xgb/unweighted_bfa0, outputs_matched_pair_xgb/weighted); Instacart full-data
60-tree arm 9,997.8-12,495.5 s wall (instacart_tuned_curve.json /checkpoints/60/*/wall_sec_of_training_run); EB's
10 v4 Instacart configurations have run more than 30 h (09-24 16:28 to 09-25 22:26 UTC, no end line). Checkpoint
predictions add minutes per configuration. AW is oversubscribed: bookmarks runs six processes whose LightGBM models
each use 24 threads, beside the v4 LightGBM draws (DEV:88, C52 (2)). Hours left at 09-25 22:26 UTC: 124.6 to the v4
cut-off (10-01 03:00 UTC), 148.6 to the v5/v6 cut-off (10-02 03:00 UTC).

### C1. v4 Santander XGBoost (not started) - KEEP
- (i) Known: full-data W at every cap and N at 0.3, 1, 5, uncapped (X01), W's 60-tree validation choice c = 2
  (cap_select_validation.json /learners/santander_xgb), five 90% draws at c = 2 R1 0.0150-0.0176 (X04), full-data
  W0 -0.0033 uncapped / +0.0034 at c = 2 (X05). No XGBoost run above 60 rounds and none on 50% draws.
- (ii) New estimand: W, W0 and N each at its own validation-chosen cap **and budget up to 300 rounds** (B*), on the
  independently implemented library; W0 tuned on its own; draw-level W0 vs N on XGBoost.
- (iii) Can change: yes. It is one of the registered settings of the headline and keep-weight sentences
  (PREREG_v4:87-95; C49, C53), which print in the abstract.
- (iv) Cost: 18 full fits x about 35-50 min (5 x the 60-round fit) = 10-15 h, then at most 10 (arm, cap) pairs x 5
  draws at about half the rows (factorial_analysis.py:510-514 lists the twin at the weighted arms' cells too) = up to
  15-20 h, usually fewer: about 15-35 AW hours uncontended. It delays v6 (a) Santander, which waits for the v4 AW
  queue (fx_queue_aw_v6.sh:33).
- (v) Cancelling would remove a registered primary setting (PREREG_v4:33) after four of its settings' results were
  opened: the clearest outcome-driven pattern a reviewer could name.
- (vi) **KEEP**, unchanged (it already trains draws only at the selected cells, fx_queue_aw.sh:46-52).

### C2. v5 bookmarks (running) - KEEP
- (i) Known: nothing on bookmarks with any learner (PREREG_v5:20-21; no folder in AWL/EBL outside the sealed tree).
  On the four smaller benchmarks R3 is out of reach (PREREG_v5:16-19, C46 (3), MAIN:224).
- (ii) New: a benchmark whose test set can resolve the 0.005 margin, with the full W/W0/N factorial.
- (iii) Can change: yes; it is the seventh setting of the headline, across-settings and keep-weight sentences (PREREG_v5:52-54).
- (iv) Cost: running since 09-24 22:18 UTC; remaining time unknown to this pass (logs sealed). Its six 24-thread
  processes compete with the v4 LightGBM draws.
- (v) A shrink to selection-only draws would preserve the estimand (the analysis reads only selected cells,
  factorial_analysis.py:14-24) but needs a deviation for a running setting whose 107 remaining configurations are
  split round-robin over six processes (DEV:88); the full fits and draws are interleaved, so the selection could not
  run until every full fit is done, and part of the saving is already spent.
- (vi) **KEEP**. Fallback if the author's progress check shows the v4 XGBoost cut-off (10-01 03:00 UTC) at risk:
  pause or lower the priority of the bookmarks processes (an execution change, no configuration change) rather than
  alter its registered grid.

### C3. v5 Instacart W (not started) - KEEP, run last on EB
- (i) Known: full-data twin ahead of W by 0.0294 dep (instacart_deploy.json: 0.2565 vs 0.2271), W stores 19.36% of
  cells at 1.0 (instacart_tuned_curve.json /checkpoints/60/S/frac_exact_1_te); three 90% draws: twin ahead
  +0.0247 / +0.0262 / +0.0259 ts (instacart_seeds.json); rare recall W 0.001 vs N 0.056 (instacart_start_control.json).
  The paper says these draws "recheck known full-data results" (MAIN:267).
- (ii) New estimand: none. The same comparison on 50% rows; the per-draw W0 - W on identical masks is a by-product
  whose full-data value (+0.0547 dep) is 11 times the margin.
- (iii) Could change: only a registered print, not knowledge. Its category fills PREREG_v5's Instacart sentence
  (PREREG_v5:55-56), printed in the abstract (C48, DEV:84), and Instacart "counts from both starts" in the
  default-start keep verdict (C53, DEV:89). A non-R1 outcome is implausible given the stable 5x-margin deficit.
- (iv) Cost: 5 configurations, about 12-18 EB hours. Run last, it delays nothing that carries new knowledge; the EB
  queue then ends about 2026-09-28, well before 10-02 03:00 UTC.
- (v) Cancelling removes a registered primary comparison (PREREG_v5:38-41, 45-46) and needs changes to three
  registered print rules (PREREG_v5 section 6, C48, C53) filed after four registered results were opened. Because the
  expected outcome supports the paper's own reading, cancellation would not look self-serving, but it would look
  like editing a registration's print rules mid-stream.
- (vi) **KEEP, moved to the end of the EB queue.** Needs the execution-order deviation of the EB-order paragraph.

### C4. v6 (a) Wh/W0h on Santander LightGBM and the four benchmarks - SHRINK (Santander only)
- (i) Known: sqrt(r) uncapped full data (S04: raw 0.6876, calibrated gap to the twin 0.013; PREREG_v6:25, S8:272, 343); at c = 2 from
  the default start N - W +0.0017 dep and from margin 0 (not sqrt(r)'s prior) -0.0036 (S16); retrain (S17); MULAN
  sqrt(r) cells: 6 of 55 cost > 0.05, none halves (C31; numbers.tex:2603); on the four benchmarks lgbm_default at
  sqrt(r) (mulan_dose_response.json). No LightGBM arm was ever started at sqrt(r)'s weighted prior; the MULAN XGBoost
  sqrt(r) cells probably were (B6), with another learner.
- (ii) New estimand: **W0h** (sqrt(r) at its own weighted prior, both arms at their own best constants), B* for
  sqrt(r), and the registered keep verdict for the milder weight.
- (iii) Can change: yes; PREREG_v6 6 (d) prints in the abstract (PREREG_v6:86-90). It cannot change the verdicts for r.
- (iv) Cost: Santander 12 full 600-tree fits (about 15-20 min each, 3-4 h) + 60 draw fits at half the rows (about
  8-11 min each, 8-11 h), about 11-15 AW hours; the four benchmarks "a few hours" on EB (PREREG_v6:109-110).
  With the shrink, Santander trains at most 20 draw fits (Wh and W0h at most two caps each x 5), saving about 5-7 AW
  hours and freeing AW for the paper deadline (2026-10-06 11:59 UTC).
- (v) The shrink changes execution, not an estimand: the registered comparisons read each arm's selected cell and
  the twin (PREREG_v4's, already trained at every cap) at that cell (factorial_analysis.py:14-24, 500-514); the
  selection reads validation rows only, the procedure PREREG_v4 registered for XGBoost (PREREG_v4:108-110). File it
  before any v6 configuration is trained. Dropping the four benchmarks (Codex explore) would instead change the
  registered setting list after their r results were opened: rejected.
- (vi) **SHRINK** Santander LightGBM v6 (a) to: `fx_wh_c{0.3,0.7,1,2,5,inf}_full`, `fx_w0h_c{0.3,0.7,1,2,5,inf}_full`;
  then `factorial_analysis.py --setting santander_lgbm_mild --arms wh,w0h --twin-arrays <v4 root> --selection-only
  --plan prereg/PREREG_v6_factorial.md`; then `fx_{arm}_c{cap}_h{0..4}` only for the `fx_wh_*` / `fx_w0h_*` entries of
  its `configs_for_draws` (the pattern of fx_queue_aw.sh:49-52 inserted between fx_queue_aw_v6.sh:42 and :43). Keep
  the four benchmarks' 72 configurations each as registered. If the deviation is not filed before the AW v6 queue
  starts, run v6 (a) as registered.

### C5. v6 (b) Instacart N0 (not started) - KEEP, first after v4 on EB
- (i) Known: none on Instacart (no `unweighted_bfa0` in EBL, AWL or CAN). Instacart W0 leads N uncapped by 0.0253 dep
  and trails at c = 5 by 0.0163 (I09); on Santander the analogous N0 costs the twin 0.0058 at c = 2 (B8).
- (ii) New estimand: W0 against a twin started at the same point on the 4,000-label data, on five draws.
- (iii) Can change: yes; its category prints in Section 6 and, through PREREG_v6 6 (c) and C54 (1), in the start
  sentence of the abstract, Introduction and Conclusion (PREREG_v6:78-85; DEV:90).
- (iv) Cost: 5 configurations, about 12-18 EB hours; delays v6 (a)'s benchmarks by the same time (PREREG_v6:107-108).
- (v) Cancelling would remove the comparison the blind panel asked for (PREREG_v6:20-22) and a registered one.
- (vi) **KEEP, run first after v4.** Its reading needs B8's sentence: at 60 uncapped trees a pure-negative leaf moves
  a margin-0 twin by at most about 0.05-0.1 nat per tree (Newton step -1/(1-p) times eta = 0.05), so about 3-6 nat
  in 60 trees, while Instacart's ln w_j reaches 7.74 (PREREG_v3_rpop.md:29).

### C6. v7 E3 (draft) - CANCEL
- (i) Known on Santander: N0 at c = 1, 2, 5 (S13); uncapped and draws trained (S14, S15). N0 and W0 barely move with
  the cap at c >= 2: calibrated dep N0 0.82189 (c = 2) vs 0.82195 (c = 5), W0 0.82418 / 0.82422 / 0.82441 (uncapped,
  2, 5) (capsel_extra.json /initial_score_2x2/N0_minus_W0/deployment/arms, /initial_score_variants/lgbm_c5/...,
  /start_control_full/lgbm_uncapped/...; **re-aggregation**). The 60-tree checkpoints of fx_n0_c{2,5,inf}_full repeat
  S13 and S14 (same _cfg, trainer, rows, seed and workstation: ST:111-118). On the four benchmarks: W0's selections
  and per-draw test scores are known (draft:14-16), and R3 is unreachable there (C46 (3); MAIN:224).
- (ii) New: N0 on the benchmarks, N0 above 60 trees, N0 on 50% draws. None isolates the weight: N0 starts ln w_j
  from its own best constant (C41 (b)); W0 vs N already puts each arm at its own best constant.
- (iii) Can change: no registered verdict (draft section 7: "an additional display"); an abstract sentence only
  through print rules the draft itself would add (draft 6 (b)-(c)).
- (iv) Cost: Santander 18 configurations on AW after v6 (about 3-4 h), benchmarks 72 on EB after v6, plus the new
  plan, code and print rules the check requires (v7_check/report.md:6-25: two P0, ten P1).
- (v) Cancelling a draft needs no deviation (nothing filed; its queues refuse to run without a committed plan,
  fx_queue_aw_v7.sh:27, fx_queue_eb_v7.sh:27). Filing it would register a comparison whose W0 side is already known
  on four of five settings, with the cap set fixed after the Santander N0 values were read (v7_check/report.md:53, 112-118).
- (vi) **CANCEL**: do not commit PREREG_v7 or start its queues; answer the reviewers' confound with B8's sentence.

**The two Codex passes, settled.** Bookmarks: Codex audit's KEEP stands for the reasons of C2 (running, round-robin,
estimand-preserving shrink not worth a mid-run deviation); Codex explore's SHRINK premise (most draw cells unread) is
correct but the saving is unmeasured and partly spent. Instacart W: Codex explore is right that it measures nothing
new (C3 (i)-(ii)); Codex audit is right that it closes a registered display; the evidence that decides is the cost
side (C3 (iv)-(v)): run last. E3: neither variant survives C6: Codex audit's "score the existing assets" fails D2
(U1-U3), and Codex explore's "N0 at W0's B* cells" fails C6 (ii) and (v).

---

## D. Useful past results the paper does not yet use

### D1. Scored, not printed (or printed only in part)

| # | claim it bears on | value (source) | where it should go | label |
|---|---|---|---|---|
| D1.1 | keep-weight decision | PREREG_v2 secondaries: calibration interaction (W_cal - W_raw) - (N_cal - N_raw) per draw, dep: Santander LightGBM +0.0145 to +0.0226, XGBoost +0.0224 to +0.0262, Instacart +0.0335 to +0.0339; W_cal - N_raw negative in all 30 draw x protocol cells (dep: -0.0193 to -0.0119, -0.0127 to -0.0101, -0.0283 to -0.0277) (*_capsel_draws.json /draws/{deployment,test_split}/{0-4}/interaction, /one_sided_Wcal_minus_Nraw) | S8:372 under "Registered", one sentence; optionally MAIN:202's two single-run examples become "in every draw of the three registered settings" | **registered** secondary, direction only (PREREG_v2_capsel.md:63-64) |
| D1.2 | start rule; step budget | W0 is cap-invariant, W is not: calibrated dep MAP@7 W0 0.8236 / 0.8242 / 0.8244 / 0.8242 (c = 1, 2, 5, uncapped) against W 0.6541 / 0.8118 / 0.8242 / 0.7813 (capsel_extra.json /initial_score_variants/lgbm_c1, lgbm_c5, /initial_score_2x2, /start_control_full/lgbm_uncapped: .../deployment/arms/W_cal/map7); XGBoost W0 0.8236 / 0.8241 (uncapped, c = 2); Instacart W0 0.2818 / 0.2816 vs W 0.2271 / 0.2590 (instacart_start_control*.json) | S8:282, one sentence; optionally a clause in MAIN:155 | single full-data runs, descriptive, **re-aggregation** chosen after the results |
| D1.3 | step budget (scope) | Round budget: MAP@7 gap +0.0008 / +0.0021 but rare-tercile recall@7 W 0.640 / 0.653 vs N 0.680 at T = 300 / 600; raw MAP@7 W 0.7075 / 0.7256 vs N 0.8273 / 0.8281 (capsel_extra.json /round_budget/{300,600}/deployment/arms) | S8:282 after the round-budget clause | single runs, descriptive (C37 (b)) |
| D1.4 | start rule (prior disclosure) | Rare-tercile recall at the selected caps: twin ahead of W0 (Santander LightGBM 0.647 vs 0.627; XGBoost 0.653 vs 0.633; Instacart c = 5 0.168 vs 0.143); uncapped XGBoost W0 0.627 vs N 0.047 vs W 0.193 (capsel_extra.json /start_control_full/*; instacart_start_control_c5.json) | S8:280 and 284, one clause each; and B3's correction | single runs, descriptive; seen before PREREG_v4 |
| D1.5 | start rule (public data) | MULAN XGBoost at w = r (weighted-prior start): no cell within 1e-9 of 1 on 11 sets and Corel16k (/cells/xgb\|w=r/sat_ge_1m1e9 = 0), against saturated cells in 4 of 11 sets for lgbm_default and 2 of 11 for lgbm_strong; calibrated, the twin still leads in 5, trails in 3 and is within the margin in 3 of the 11 xgb cells (mulan_twin_decision.json /cells by learner) | S8:341, one sentence carrying both halves, beside B15's correction | descriptive, **re-aggregation**, confounded by learner (depth 5, lambda 1, min_child_weight 1) |
| D1.6 | start rule (reading of N0) | The twin's start handicap: N0 - N dep -0.0058 at c = 2 (printed), -0.0060 at c = 5 (0.8220 vs 0.8280), -0.0008 at c = 1 (0.8231 vs 0.8239) (capsel_extra.json arms) | supports B8's Limitations sentence; S8:278 | single runs, descriptive, **re-aggregation** |
| D1.7 | registration completeness | PREREG_v1 G3a descriptives (PREREG_v1.md:115-116): exposure Gini W 0.582 vs N+iso 0.563, PSP_w@7 0.970 vs 0.975, coverage@7 0.667 vs 0.875 (santander_tail_utility.json /descriptive); tail recall is printed (S8:448) | one row in the G3a paragraph (S8:448) | **registered** descriptive |

### D2. Trained but never scored: score nothing

| # | asset | new unregistered analysis? | what it would add | cost | recommendation |
|---|---|---|---|---|---|
| U1 | S14 uncapped Santander N0 (x2) | yes | little: N0 at c = 2 and 5 differ by 0.00006 and W0 uncapped / c = 2 / c = 5 by 0.0002, so uncapped N0 - W0 is predicted near -0.002 dep; confounded by the start handicap (B8) | about 10 lines added to capsel_extra.py (no option covers it) + one pair() call, under an hour on AW (estimate) | **do not score** |
| U2 | S15 N0 c = 2 on five 90% draws (x2) | yes | the full-data value on other rows; W0 - N varies by 0.00044 SD over these draws (santander_lgbm_capsel_draws.json /summary_W0/deployment/N_minus_W0/sd_draws) | about 10 lines in capsel_draws.py, one to two AW hours | **do not score** |
| U3 | X07 XGBoost "N0" uncapped | yes | nothing: its start is the twin's (run_meta intercept_logit = logit(pi_j)); at c = 2 every metric equals the twin's, so it would reproduce N - W0 = -0.0033 (printed) | same as U1 | **do not score** |
| U4 | X02 clamped XGBoost (10 arms) | yes | nothing: a superseded implementation (SXG:225-227; ecir_plan.md:99-100) | ladder script, hours | **do not score** |
| U5 | S19 machine-A pair | yes | the machine effect on one draw; the full-data c = 2 comparison already shows it is small (S8:278) | capsel_draws.py on one draw | **do not score**; record it (B13) |
| U6 | S10 calibrated same-cap W vs N at c != 2 (40 arms) | yes | at c <= 1 predictable (full-data gaps +0.14 to +0.20); at c = 5 would sharpen a Section 5 sentence (MAIN:195, "unresolved"), no abstract, Introduction or Conclusion claim | capsel_draws.py loop, a few AW hours | **do not score** |
| U7 | S07 calibrated scores of draws 3-5 | yes | draws 0-2 are printed (SUPP:320) and stable | seeds script | **do not score** |
| U8 | S17 sqrt(r) retrain in a CAN file | no (bookkeeping) | pins C34's two values for replicators | minutes | optional; covered by B17's sentence |
| U9 | I05 ladders at T = 400/600; M02 lr 3e-4 test ladder; X01 margins | yes | nothing a rule reads (T* = 200; lr chosen on validation) | hours | **do not score** |
| U10 | H01 balanced arm on MAP@7 | would need retraining (no arrays kept) | an old, differently configured weighted-prior instance | a new experiment | **do not** (cite it in B1 only) |

---

## E. Self-refutation

| item | strongest argument against my recommendation | does the recommendation stand? |
|---|---|---|
| C1 KEEP v4 XGBoost | XGBoost's B60 is largely predictable (W's cap c = 2; R1 on 90% draws at c = 2), and 15-35 AW hours push v6 Santander later | **Stands**: B* up to 300 rounds and W0's own selection are unmeasured on this library, the setting is registered as primary, and the v4 cut-off leaves about 124 h |
| C2 KEEP bookmarks | Up to about 40 of its 90 draw fits are read by no analysis, and its six 24-thread processes slow the registered primary LightGBM draws | **Stands**, with the pause fallback: the saving is unmeasured and partly spent, and a round-robin mid-run switch risks the setting |
| C3 KEEP v5 Instacart W (last) | The author's rule says cancel repeats without new knowledge; this one has none, and it spends 12-18 EB hours to print a foregone R1 | **Stands narrowly**: the knowledge argument is right, but cancelling needs three print-rule changes after four registered results were opened, while running it last costs no new knowledge. If the author puts the rule first, the clean alternative is CANCEL with a deviation that restores PREREG_v4's Instacart sentence (PREREG_v4:92-93) and drops Instacart from the default-start verdict (C53), filed before any Instacart output is opened |
| C4 SHRINK v6 Santander | A deviation to a plan filed a day earlier, for 5-7 AW hours the cut-off does not need; the two-phase handoff is a new failure point | **Stands weakly**: the unread fits are unnecessary training by the author's rule, and the procedure is the registered XGBoost one; the fallback (run as registered) costs nothing |
| C5 KEEP v6 (b) N0 | A margin-0 twin cannot reach its own prior on rare Instacart labels in 60 trees, so a W0 lead would mostly measure the twin's handicap, yet 6 (c) would print it as "depends on where the booster starts" | **Stands with B8**: the comparison is new, registered and requested; the asymmetry sentence prevents the misreading, and a twin lead would still be informative |
| C6 CANCEL E3 | The panel's most frequent weakness is the start/weight confound on six of seven settings, and only N0 can address it outside Instacart | **Stands**: N0 does not separate them either (C41 (b)); W0 vs N already puts both arms at their own best constants; the W0 side is known on four settings; the Santander cells repeat trained arrays |
| EB reorder | An extra deviation for results that arrive a day earlier | **Stands**: execution-only, filed before any Instacart output; it puts the only new Instacart comparison first |
| D1.1 | Printing registered secondaries after the results adds nothing; MAIN:202 already makes the point | **Stands**: a registered item must be reported, and it costs one sentence |
| D1.2 | Chosen after the results; W's cap sensitivity is already visible in the cap-sweep tables | **Stands as a labelled supplement sentence**, not a body claim |
| D1.3 | Single runs; the 0.02 rare margin belongs to PREREG_v4, applied here after the fact | **Stands** with the label; it scopes the step-budget claim honestly |
| D1.4 | Printing it highlights that the co-primary was chosen with this in view | **Stands**: that is why it must be disclosed (B3) |
| D1.5 | Confounded by learner, and calibrated MAP@7 does not favour the weight (twin ahead in 5 of 11) | **Stands only with both halves printed**; no stronger claim than "no saturation" |
| D1.6 | Differences of values from different blocks | **Stands**: same rows, protocol and machine (B); it is the arithmetic of C41 (b) |
| D1.7 | Low value | **Stands** as completeness only |
| D2 score nothing | U1 is the cheapest direct control of Table 1's printed uncapped W0 lead | **Stands**: predicted within about 0.0003 by the cap invariance, and confounded by the twin's handicap |
