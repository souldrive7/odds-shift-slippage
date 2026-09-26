# C58 verification, item by item (read-only, 2026-09-26)

Outcome blindness held: no forbidden path was opened, listed, grepped, previewed or hashed (see the last section). Nothing was sent to any external service. No repository file was edited; this file is the only thing written.

Abbreviations: M = `C:/dev/oss-d13/publications/ecir/main.tex` (627d2d7), SX = `.../supplement_extra.tex`, FXT = `.../fx_text.tex`, DEV = `C:/dev/odds-shift-slippage/prereg/deviations.md` (816b81a), REC = `docs/audits/2026-09-26_inventory/RECONCILED.md`, REF = `docs/audits/2026-09-26_inventory/refutation_claude.md`, NUM = `publications/shared/figures/numbers.tex`, CAN = `artifacts/results/canonical/`. All line numbers below were re-read from the current files in this session. Times are UTC.

Sources with a flag "[outside the enumerated allowed list]" are repository files or PREREG_v2 result files that are not sealed (PREREG_v2, PREREG_v1 and single full-data results were opened on or before 2026-09-24) but are not among the sources the task enumerates; I read them only to confirm a number that an allowed source already states, and the allowed source is cited first.

Verdict list: K1 UPHELD WITH CHANGE; K2 UPHELD; K3 UPHELD; K4 UPHELD; K6 UPHELD; K7 UPHELD WITH CHANGE; K8 UPHELD WITH CHANGE; K9 UPHELD WITH CHANGE; K10 UPHELD; K11 UPHELD WITH CHANGE; K12 UPHELD; K13 UPHELD; K14 UPHELD WITH CHANGE; K15 UPHELD; K16 UPHELD; K17 UPHELD WITH CHANGE; K18 UPHELD WITH CHANGE; K19 UPHELD; K20 UPHELD; K21 UPHELD WITH CHANGE (part (ii) is wrong as drafted); K22 UPHELD; K23 UPHELD WITH CHANGE; K24 UPHELD; K25 terminology note (see the item); K26 (ex-K5) note verified, B6's correction text refuted.

---

## K1 (B1): PREREG_v2 section 0 "no ... had been computed"

**Current text (verbatim).**
- `prereg/PREREG_v2_capsel.md:10-11`: "before this plan (deviation C22). No deployment-protocol twin value, no capped draw, no Santander XGBoost / c=2 twin value and no W0 (start-at-weighted-prior) value had been computed."
- SX:349 (last sentence; NOT the plan's wording, a paraphrase): "Prior information is disclosed: the full-data test-split gaps at the selected caps were known when the plan was written (deviation C22), so this is a registered replication of an effect already seen on the full data, while no deployment-protocol twin value, no capped draw, no Santander XGBoost twin at $c=\nScapSelected$ and no initial-score (start) control had been computed."

**Evidence.**
- REC:563 (B1) and REF:33 (B1 row): `santander_deploy.json /unweighted/per_label_iso_prior/map7` 0.8184, generated 2026-09-09T04:04 UTC; `instacart_deploy.json /unweighted` 0.2565, generated 2026-09-09T01:17 UTC. Confirmed in `CAN/santander_deploy.json` (/unweighted/per_label_iso_prior/map7 = 0.81840, /_meta/generated_at 2026-09-09T04:04:40Z) and `CAN/instacart_deploy.json` (/unweighted/per_label_iso_prior/map7 = 0.25653, /_meta/generated_at 2026-09-09T01:17:54Z) [outside the enumerated allowed list; they are pre-registration single-run files]. These are deployment-protocol values of the uncapped twins (per-label isotonic with prior fallback), so "no deployment-protocol twin value" is false for the uncapped twins; the plan's settings (capped) had none.
- MULAN XGBoost cells at w = r: `code/learners.py:49-53` (XGBClassifier with `scale_pos_weight=float(w[j])`, no base margin); `fable_stage1/agents/w1_07_theory/THEORY.md:393` (for w = n_-/n_+ the one-step intercept is 0 = the weighted prior; "confirmed"); `requirements.txt:10` pins xgboost==3.2.0; REF:37 (B6: the runtime version is not recorded; the result file predates both venvs' 3.2.0 dist-info).
- Thesis LightGBM 'balanced' arm (2026-05-16) and CatBoost `auto_class_weights=Balanced` (msc-thesis branch `origin/cikm-v4-extended-baselines`, 2026-05-25): REC:563 (B1) and REF:50 (extended sweep, C-1). Not verifiable from the sources allowed here; CatBoost's start rule is asserted by REF only.
- Also `docs/handoff_2026-09-26_next_session.md:90` records the same three starts [outside the enumerated allowed list].

**Verdict.** UPHELD WITH CHANGE. (1) SX:349 does not print the plan sentence verbatim (it says "no initial-score (start) control"); the correction must quote SX:349's own wording where it corrects the printed text. (2) The MULAN w = r cells started at the weighted prior only under the one-step intercept rule of the pinned XGBoost 3.2.0 (exact for w = n_-/n_+, THEORY.md:393); the runtime version is unrecorded, so say "under the pinned version". (3) CatBoost's start rule is not verified in any allowed source; name the run without calling its start "the weighted prior" unless the author verifies it.

**Suggested correction sentence.** "PREREG_v2 section 0 (and Supp. S8's paraphrase of it) is inexact: deployment-protocol values of the uncapped Santander and Instacart twins existed (single runs of 2026-09-09; 0.8184 and 0.2565 MAP@7); no deployment-protocol value of a capped twin, no capped draw, no Santander XGBoost c = 2 twin value and no W0 value in the plan's three settings had been computed. Three earlier runs had started a weighted arm at its weighted prior without being recorded as such: the XGBoost cells of the public-benchmark dose-response at w = n_-/n_+ (automatic intercept, which under the pinned XGBoost 3.2.0 is margin 0 for that weight; the runtime version was not recorded), the thesis LightGBM arm with class_weight='balanced' (2026-05-16), and a CatBoost pair with auto_class_weights='Balanced' (2026-05-25, thesis branch), whose start rule has not been checked."

---

## K2 (B2): PREREG_v4 0 (iv)

**Current text (verbatim).** `prereg/PREREG_v4_factorial.md:22-23`: "(iv)  Nothing about any configuration of section 2: not on the 50% draws, not at T above 60 other than the two / full-data T = 300/600 runs of (i), not with the 60/40 split of the benchmarks, not on Instacart's draws."

**Evidence.**
- `CAN/cap_select_validation.json` /learners/santander/selected_cap = 2.0, /learners/santander_xgb/selected_cap = 2.0, /_meta/generated_at 2026-09-15T10:55Z (W's validation-selected cap among the finite caps; the file predates the plan) [outside the enumerated allowed list; REC:564 cites it].
- `CAN/santander_lgbm_capsel_draws.json` /experiment_B_and_own_cap/{0,1,2,3,4}/selected_cap_twin = 5.0 in all five draws (the twin's own cap, PREREG_v2 result opened 2026-09-24 05:23) [outside the enumerated allowed list; REC:564 cites it]; the own-cap category and range are printed at SX:372 (\nCapselSlgbmOwnCapCategory, \nCapselSlgbmOwnCapMin/Max) and REC:564 gives them as R1, 0.0162 to 0.0239.
- REC:564 (B2) lists the earlier full-data arrays whose first 60 trees equal section 2's Santander full-fit 60-tree cells; REF:34 (B2): "PARTLY: 'inexact', not 'false'" because 0 (i) ("Everything in the paper as of tag ecir27-baseline-2026-09-24 (95c8670)", PREREG_v4:13-17) already discloses those runs.

**Verdict.** UPHELD (as "inexact", REF:34). The colon list of 0 (iv) is accurate; what it omits is that the Santander full-fit 60-tree cells repeat runs already in the paper and that W's cap (c = 2 on both libraries) and the twin's own cap (c = 5 in five of five 90% draws) were known.

**Suggested correction sentence.** "PREREG_v4 section 0 (iv) is inexact: the full-fit 60-tree Santander cells of its section 2 repeat single full-data runs of the same configurations that were already in the paper (0 (i)), whose validation and test scores were known; from them the weighted arm's 60-tree cap among the finite caps (c = 2 on both libraries) and, from PREREG_v2's draws, the twin's own cap (c = 5 in five of five 90% draws) were known, so unless an uncapped cell wins on validation the Santander LightGBM B60 comparison repeats PREREG_v2's own-cap secondary on 50% draws. Nothing was known on the 50% draws, above 60 trees except T = 300 and 600 at c = 2, on the 60/40 benchmark split, or on Instacart's draws."

---

## K3 (B3): PREREG_v4 0 (ii), rare-tercile recall

**Current text (verbatim).** `prereg/PREREG_v4_factorial.md:18-20`: "(ii)  Seen on 2026-09-24 after PREREG_v2's analysis: the calibrated rare-tercile recall@7 of N, W and W0 in the five / 90% draws at Santander LightGBM c = 2 (twin 0.647-0.667, W0 0.620-0.640, W 0.607-0.613), the secondary / metrics PREREG_v2 reports for those draws, and the R-POP results."

**Evidence.**
- NUM:2667-2668: `\nStartWzeroRareRecallTwoLgbm{0.63}`, `\nStartTwinRareRecallTwoLgbm{0.65}`; NUM:2697-2698: `\nStartWzeroRareRecallTwoXgb{0.63}`, `\nStartTwinRareRecallTwoXgb{0.65}`; NUM:2727-2728: `\nStartWzeroRareRecallFiveIc{0.14}`, `\nStartTwinRareRecallFiveIc{0.17}`. None of these six macros is used in M or SX (SX:280 and SX:284 print only the uncapped ones, `\nStartWzeroRareRecallUncLgbm` NUM:2652 and `\nStartWzeroRareRecallUncIc` NUM:2714 region).
- `CAN/capsel_extra.json` /_meta/generated_at 2026-09-18T11:30Z (the file exists before PREREG_v4); REC:565 (B3) gives the three-decimal values (0.647 vs 0.627; 0.653 vs 0.633; 0.168 vs 0.143 at the selected caps; uncapped W0 led 0.627 vs 0.147; 0.627 vs 0.047; 0.144 vs 0.056); REF:35: CONFIRMED, narrower (the uncapped values are printed, so 0 (i) covers them).

**Verdict.** UPHELD (narrowed to the c = 2 / c = 5 values, which existed in the macro file unprinted).

**Suggested correction sentence.** "PREREG_v4 section 0 (ii) omits single full-data values that existed before the plan: the calibrated rare-tercile recall@7 of W0 and the twin at the selected caps (Santander LightGBM c = 2: 0.63 against 0.65; Santander XGBoost c = 2: 0.63 against 0.65; Instacart c = 5: 0.14 against 0.17), computed on 2026-09-18/19 and held in the macro file without being printed; the uncapped values are printed in Supp. S8 and were covered by 0 (i)."

---

## K4 (B5): PREREG_v6 0 (iv), N0 "at c = 2"

**Current text (verbatim).** `prereg/PREREG_v6_factorial.md:28-29`: "An unweighted booster started at margin 0 (N0) exists on Santander / at c = 2, on the full data (N0 minus W0 -0.0023, inside the margin) and on PREREG_v2's five 90% draws (C37)."

**Evidence (numbers found).**
- `CAN/capsel_extra.json`:
  - /initial_score_variants/lgbm_c1/N0_minus_W0/deployment/delta/point = -0.000429; .../test_split/delta/point = -0.004334
  - /initial_score_2x2/N0_minus_W0/deployment/delta/point = -0.002329; .../test_split/delta/point = -0.006851
  - /initial_score_variants/lgbm_c5/N0_minus_W0/deployment/delta/point = -0.002458; .../test_split/delta/point = -0.007191
  So -0.0043 / -0.0069 / -0.0072 (test split, c = 1 / 2 / 5) and -0.0004 / -0.0023 / -0.0025 (deployment) are FOUND; the last two test-split values exceed the 0.005 margin in the weighted arm's favour (N0 minus W0 negative = W0 ahead).
- NUM:2730 `\nStartLgbmCOneShared{-0.0004}`, NUM:2732 `\nStartLgbmCFiveShared{-0.0025}`, NUM:2625 `\nStartTwinGapSameStart{-0.0023 ...}`, NUM:2739 `\nStartSharedTsMax{-0.0072}`; SX:282 prints them ("Under the test-split protocol the three LightGBM comparisons put the weighted arm ahead by up to $\nStartSharedTsMax$ (outside the margin at $c=2$ and $c=5$, inside it at $c=1$)"), so the paper already discloses what 0 (iv) omits.
- Uncapped N0 and N0 on the draws trained (twice) and never scored: REC:106 (S14), REC:107 (S15); REF:37 (B5 CONFIRMED).
- XGBoost "N0" keeps the twin's start: REC:118-119 (X06, X07); THEORY.md:392.

**Verdict.** UPHELD.

**Suggested correction sentence.** "PREREG_v6 section 0 (iv) understates what existed: N0 exists on Santander LightGBM on the full data at c = 1, 2 and 5 (N0 minus W0 -0.0004, -0.0023 and -0.0025 under the deployment protocol; -0.0043, -0.0069 and -0.0072 under the test-split protocol, the last two beyond the margin in the weighted arm's favour, as Supp. S8 prints), uncapped (trained twice, never scored) and on PREREG_v2's five 90% draws at c = 2 (trained twice, never scored). The XGBoost arm that C37 calls N0 keeps the automatic intercept of an unweighted booster, logit(pi_j), the twin's start."

---

## K6 (B7): "weighted_sqrt in PREREG_v2's draw directories"

**Current text (verbatim).** `prereg/PREREG_v6_factorial.md:26-27`: "weighted_sqrt in PREREG_v2's draw / directories (C39)".

**Evidence.** DEV:73 (C37, as corrected by C39): "outputs_capsel_draws and its second computation also hold weighted_sqrt, the C34 retrain, which the plan does not name; it is reported as exploratory and no registered rule reads it." DEV:70 (C34): "The Santander $w=\sqrt{r}$ arm ... was retrained twice on that workstation on 2026-09-18". REF:38 (B7 CONFIRMED: run_meta n_train 8,248,933, train_subsample null, weight_power 0.5). REC:569 (B7).

**Verdict.** UPHELD.

**Suggested correction sentence.** "In PREREG_v6 section 0 (iv), 'weighted_sqrt in PREREG_v2's draw directories' is the full-data retrain of the uncapped square-root arm (C34), stored in those directories, not a draw; no square-root arm had been trained on any draw before that plan."

---

## K7 (B8): PREREG_v6 6 (e) sentence incomplete

**Current text (verbatim).**
- `prereg/PREREG_v6_factorial.md:91-92`: "(e) The Limitations state: "In the factorial only Instacart has a twin started at the weighted arm's prior; elsewhere a / lead from the weighted prior does not separate the weight from the start." and extend C51 (1)'s timing statement:"
- M:267 (prints it verbatim): "In the factorial only Instacart has a twin started at the weighted arm's prior; elsewhere a lead from the weighted prior does not separate the weight from the start."
- M:251 (related): "These verdicts are about configurations, a weight with its start; only Instacart has a twin at the weighted prior (N0)."

**Evidence (numbers found).**
- The asymmetry: DEV:77 (C41 (b)): "the two same-start comparisons (N - W at LightGBM's default start, the registered primary, and N0 - W0 at the weighted prior) each start one arm ln w_j from the best constant of its own loss and are presented as such"; SX:278: "with both arms started there the difference is $\nStartTwinGapSameStart$, inside the margin the plan fixes, a comparison that starts the twin, not the weighted arm, away from its own best constant." `CAN/capsel_extra.json` /initial_score_2x2/N0_minus_N/deployment/delta/point = -0.005782 (NUM:2627 `\nStartTwinLoss{-0.0058 ...}`, printed at SX:278).
- Instacart cap asymmetry, 0.2565 vs 0.2979: `CAN/instacart_start_control.json` /start_control_full/lgbm_uncapped/N_minus_W0/deployment/arms/N_cal/map7 = 0.256532; `CAN/instacart_start_control_c5.json` /start_control_full/lgbm_c5/N_minus_W0/deployment/arms/N_cal/map7 = 0.297897; W0 (the block's W_cal key) 0.281834 uncapped and 0.281585 at c = 5. Printed to three decimals at SX:284 via NUM:2703-2704 (`\nStartWzeroCalUncIc{0.282}`, `\nStartTwinCalUncIc{0.257}`) and NUM:2718-2719 (`\nStartWzeroCalFiveIc{0.282}`, `\nStartTwinCalFiveIc{0.298}`): "the cap moves W0 by less than the margin and the twin by far more". REF:29 (row C5) and REF:40 (B8: "CONFIRMED; extend").

**Verdict.** UPHELD WITH CHANGE. The registered sentence stays; the addition is a Limitations sentence fixed before the N0 result is opened. Two changes to B8's proposed text: (a) "only a twin lead survives that reading" fixes a directional reading of a sealed comparison in a correction deviation; if the author wants it, it must be stated as a reading rule (it is one), not as a fact; (b) the Instacart cap asymmetry is already printed in Supp. S8 (SX:284), so the addition should point there rather than re-derive.

**Suggested correction sentence.** "PREREG_v6 6 (e)'s sentence stands. The Limitations add, before Instacart's N0 result is opened: 'A twin started at the weighted prior begins ln w_j away from the best constant of its own loss, as the weighted arm does at the default start (deviation C41 (b)); W0 against N0 therefore exchanges one start handicap for the other. On Instacart the registered cell is uncapped, where the unweighted arm scores 0.041 MAP@7 below its capped self while W0 does not move (Supp. S8), so an N0 lead or trail there is read with both facts.'"

---

## K8 (B11, B12): C37 (a) and C39

**Current text (verbatim).**
- DEV:73 (C37), in file order: "Three sets of arms were added after the plan, all outside its decision rules and reported as dated descriptive results: (a) N0, the unweighted arm started at the same non-prior point as W0 (`unweighted_bfa0*`), which completes the 2x2 of weight x initial score at c = 2 and in the five draws; (b) round-budget arms ..." and later "They are kept apart from the governed arrays: the N0 arms live in outputs_capsel_extra, its second computation and outputs_capsel_extra_xgb, and the round-budget arms in outputs_rounds_t300 / t600. Two corrections to this entry, found by the audit of 2026-09-18 (C39). First, the governed directories are not free of unnamed arms: outputs_capsel_draws and its second computation also hold weighted_sqrt, the C34 retrain, which the plan does not name; it is reported as exploratory and no registered rule reads it. outputs_capsel_extra also holds W0 at c = 1 and c = 5 and the two square-root arms, which Section 5 prints as descriptive. Second, the capped MULAN learners (c) were defined in code/learners.py but never run: there is no result file and the paper reports no capped MULAN cell |"
- DEV:75 (C39): "Corrected in these records: C33, C34 and C37 above."

**Evidence.**
- Never scored: REC:106 (S14, uncapped N0 x2, "never"), REC:107 (S15, N0 c = 2 draws 0-4 x2, "never"); `capsel_extra.py:172-205` and `capsel_draws.py:286-291` cited there.
- XGBoost "N0" = the twin's start: REC:118 (X06: "automatic intercept = logit(pi_j), the twin's start ... every stored metric equals the twin's"), REC:119 (X07); THEORY.md:392 ("Unweighted (N, 'N0'): logit pi_j ... Confirmed"); `CAN/capsel_extra.json` has /initial_score_variants/xgb_c2 (key present).
- The N0 move: REF:119 (S13-S15 row: "the N0 arms were first written into the governed directory outputs_capsel_draws/unweighted_bfa0* and later moved to outputs_capsel_extra; the move is recorded nowhere", citing `capsel_logs/n0_run1.log:125-863`; the log itself was not opened here). REF:248 (missing B row).
- B11's quote is spliced out of DEV order (REF:44, REF:236); the text above is the in-order quote.

**Verdict.** UPHELD WITH CHANGE: quote DEV:73 in file order; keep the three corrections (never scored; XGBoost start; the move).

**Suggested correction sentence.** "C37 (a) is corrected on three points. The N0 arms at c = 2 on PREREG_v2's five 90% draws and the uncapped N0 arm were trained twice and never scored, so the 2x2 of weight x start was completed on the full data at c = 1, 2 and 5 only. The XGBoost arm in outputs_capsel_extra_xgb keeps XGBoost's automatic intercept, which for an unweighted booster is logit(pi_j), the twin's start (at c = 2 every stored metric equals the twin's), so the XGBoost 2x2 was not completed and that arm is not a same-start control. The N0 arms were first written into PREREG_v2's governed directory (outputs_capsel_draws/unweighted_bfa0*) on 2026-09-18 and moved to outputs_capsel_extra afterwards; 'kept apart from the governed arrays' describes the state after the move. C39's 'Corrected in these records: C33, C34 and C37' did not cover these points."

---

## K9 (B13): C40 (c), the draw-0 pair

**Current text (verbatim).** DEV:76 (C40 (c)): "(c) Arms on workstation A outside the registered list: the Instacart W0 arms (`weighted_bfa0_mds5`, `weighted_bfa0`; Section 5 registers W0 for Santander only) and a Santander draw-0 pair for machine sensitivity; both are descriptive and decide nothing."

**Evidence.** REC:111 (S19): W, N at c = 2, 90% draw 0, "EB only", `SPP/outputs_capsel_draws_A/{weighted,unweighted}_mds2_sub0`, 09-19 02:35 / 02:30, "never (no CAN file or document names it)"; REC:575 (B13); REF:44 (B12-B14 CONFIRMED). Machine names: REC:17 "AW = workstation B (this machine), EB = workstation A", so "workstation A" in C40 (c) and "EB" in REC:111 are the same machine (consistent with SX:278 "whose weighted arm was trained on workstation A (deviation C33)"). The array check (unweighted arm identical to the other workstation's, weighted arm differs): `docs/handoff_2026-09-26_next_session.md:92` [outside the enumerated allowed list].

**Verdict.** UPHELD WITH CHANGE: write "workstation A" (C40's own name), not a machine nickname; the array-check claim rests on the handoff only.

**Suggested correction sentence.** "C40 (c)'s Santander draw-0 pair (W and N at c = 2, 90% draw 0) was trained on workstation A on 2026-09-19 (02:30 and 02:35 UTC) and never scored; the machine question is answered on the full data by the released and retrained c = 2 pairs (Supp. S8), so it will not be scored. A byte comparison found its unweighted array identical to workstation B's draw-0 twin and its weighted array different, as uncapped and capped weighted arms of this learner are across machines (C33 (b))."

---

## K10 (B14): C41 (i) "a single full-data intervention per setting"

**Current text (verbatim).** DEV:77 (C41 (i)): "The start control is a single full-data intervention per setting and does not separate the weight from the start; on Instacart the capped shortfall remains under the weighted-prior start."

**Evidence.** SX:349: "A secondary control trains, in the same Santander LightGBM draws and on the full data of both Santander pairs, a weighted arm started at its own weighted prior." REC:104 (S12: W0 on 90% draws 0-4, second computation, registered secondary, R3); SX:372 prints `\nCapselSlgbmWzeroCategory` with its range. REF:44 (B14 CONFIRMED).

**Verdict.** UPHELD (minor).

**Suggested correction sentence.** "C41 (i)'s 'a single full-data intervention per setting' reads 'single full-data runs per setting, apart from the five registered Santander LightGBM W0 draws at c = 2 (PREREG_v2 section 5)'."

---

## K11 (B15): "Our XGBoost runs set the default start ..." and the 13-cell count

**Current text (verbatim).**
- M:116: "Our XGBoost runs set the default start as a base margin; XGBoost's own automatic intercept starts a weighted arm at its weighted prior and so runs W0."
- SX:216: "For XGBoost it is a choice we impose: version 3.2 estimates the intercept from the weighted labels, which for $w_j=n_{-,j}/n_{+,j}$ is the weighted prevalence $\tfrac12$ (checked directly), except for labels with about one training positive, where that estimate stops short of it, and our runs override it with the per-label base margin $\operatorname{logit}\hat\pi_j$ so that both libraries share the start (\texttt{run\_meta.json} records it for every arm)."
- DEV:67 (C31): "and the MULAN count of uncapped booster cells (default and regularized LightGBM, XGBoost) at w=r whose raw score falls below the unweighted what-if (`nMulanBoostPosSlip` of `nMulanBoostCells`)."
- SX:341: "At $w{=}r$ the uncapped boosters lose more than the shifted twin predicts in only \nnMulanBoostPosSlip{} of their \nnMulanBoostCells{} cells."

**Evidence.** `code/learners.py:49-53` (public-benchmark XGBoost: `scale_pos_weight`, no base margin, depth 5, 200 trees); THEORY.md:393 (w = n_-/n_+: one-step intercept 0 = the weighted prior, "MULAN XGBoost w=r cells start at the weighted prior ... confirmed"); THEORY.md:394 and :404 (true only for w = n_-/n_+; M:116's general phrasing inexact); THEORY.md:396 (SX:216 "from the weighted labels" is imprecise: one Newton step whenever scale_pos_weight != 1); FABLE_NOTES.md:7-9 (synthetic check). The 9 / 4 of 13 split: REC:577 (B15, re-aggregation of `mulan_dose_response.json`) and REF:46 ("The 6/3/4 = 13 split is re-aggregated and confirmed"); not recomputed here. REF:46 and REF:244: M:116 is a clarification, not a falsehood (it sits in the Santander/Instacart "Data and models" paragraph).

**Verdict.** UPHELD WITH CHANGE: (a) scope M:116 as a clarification; (b) add that the automatic intercept reaches the weighted prior only for w = n_-/n_+ (THEORY.md:404), which K26 states; (c) SX:216's "estimates the intercept from the weighted labels" needs the one-step rule.

**Suggested correction sentence.** "Clarification of the main text and Supp. S8: our Santander XGBoost runs set the default start as a per-label base margin; the public-benchmark and synthetic XGBoost learner passes the weight as scale_pos_weight with no base margin and keeps XGBoost's automatic intercept, which in version 3.2.0 is one Newton step from margin 0 whenever scale_pos_weight differs from 1 and equals the weighted prior only for w_j = n_-/n_+ (margin 0). So the benchmark w = r XGBoost cells started at the weighted prior. Of the 13 uncapped booster cells at w = r that lose more than the shifted twin predicts, 9 are default-start LightGBM (of 22) and 4 weighted-prior XGBoost (of 11); the sentence beside the count now says so."

---

## K12 (B16): "XGBoost 3.2 stops at logit -2.0"

**Current text (verbatim).** DEV:69 (C33 (a)): "(a) XGBoost's automatic intercept equals the weighted prior logit(pi_j) + ln w_j (= 0) except for labels with about one training positive, where XGBoost 3.2 stops at logit -2.0 (checked on synthetic data); W0 on XGBoost is run as registered ("automatic intercept") and run_meta records each label's intercept." SX:216: "except for labels with about one training positive, where that estimate stops short of it".

**Evidence.** REC:578 (B16): in the Santander W0 runs every recorded `intercept_logit` is 0.0, including the label with one positive (run_meta of `outputs_capsel_draws_xgb/weighted_bfa0{,_mds2}`); REF:44 ("B16-B21 CONFIRMED"). THEORY.md:395: the -2.0 is the Newton-step floor of the one-step intercept. The run_meta files were not opened here.

**Verdict.** UPHELD (evidence as recorded by REC/REF).

**Suggested correction sentence.** "C33 (a)'s exception ('where XGBoost 3.2 stops at logit -2.0') was seen on synthetic data only; in the Santander W0 runs every label's recorded intercept is 0, the weighted prior for w_j = n_-/n_+. The value -2.0 is the floor of XGBoost 3.2.0's one-step intercept (K26)."

---

## K13 (B17): the C34 retrain values

**Current text (verbatim).** DEV:70 (C34): "raw MAP@7 0.6880 against the released 0.6881, cells at exactly 1.0 0.307% against 0.282%." SX:274: "The two new runs are byte-identical to each other and reproduce the released arm's raw $\mapseven$ and its share of cells at exactly $1.0$ to three decimals, although about a third of the test cells differ, as uncapped weighted arms of this learner do across runs; the exact values of both runs are in the deviations file."

**Evidence.** REC:579 (B17): no CAN file or `_meta.inputs` names `capsel_draws/weighted_sqrt`. Confirmed this session: a grep of `CAN/*.json` (factorial files excluded) for a `capsel_draws...weighted_sqrt` or `weighted_sqrt...run2` input finds nothing; `CAN/santander_deploy.json` holds only the released `weighted_sqrt` block (generated 2026-09-09, before the 2026-09-18 retrain). REF:44 (CONFIRMED).

**Verdict.** UPHELD.

**Suggested correction sentence.** "The two retrain values in C34 (raw MAP@7 0.6880; 0.307% of cells at exactly 1.0) were computed outside the canonical result files; no result file pins them, and Supp. S8's pointer to 'the exact values of both runs' refers to the deviations file only."

---

## K14 (B18): "computed twice for the initial-score arms and once for the round-budget arms"

**Current text (verbatim).** SX:282: "Each of these is one run per arm, computed twice for the initial-score arms and once for the round-budget arms; none of them enters the registered decision, which compares the arms as the libraries ship them (deviation C37)."

**Evidence.** REC:105 (S13: N0 c = 2 computed twice, W0/N0 at c = 1 and 5 once), REC:106 (S14 twice), REC:118-119 (X06, X07 once); REC:580 (B18: `outputs_capsel_extra_run2` holds only `unweighted_bfa0`, `_mds2`, `_mds2_sub0-4`); REF:238: B18's own correction is wrong for XGBoost W0, which was computed twice (`outputs_capsel_draws_xgb_run2/weighted_bfa0{,_mds2}`); only XGBoost N0 once.

**Verdict.** UPHELD WITH CHANGE: use the anchor map's K14 wording (which already has XGBoost W0 twice), not B18's sentence.

**Suggested correction sentence.** "Supp. S8's 'computed twice for the initial-score arms and once for the round-budget arms' reads: computed twice for the uncapped and c = 2 arms of the start control (W0 and N0 on LightGBM; W0 on XGBoost) and once for the c = 1 and c = 5 arms, the two square-root arms, the XGBoost unweighted control and the round-budget arms."

---

## K15 (B19): the c = 1 same-start value

**Current text (verbatim).** SX:282: "with a shared weighted prior the twin minus the weighted arm is $\nStartLgbmCOneShared$ at $c=1$ (its interval contains zero, so unresolved) and $\nStartLgbmCFiveShared$ at $c=5$ (deployment protocol)". NUM:2730 `\nStartLgbmCOneShared{-0.0004}`.

**Evidence.** `C:/dev/capsel_run_2026-09-24/v7_check/report.md:94` (below a cap of 2 an unweighted first tree from margin 0 can clamp; LightGBM 4.6 may replace it by the constant logit(pi_j); "found on synthetic data before filing"); REC:581 (B19: stored c = 1 N0 close to N, dep iso 0.8231 vs 0.8239); `CAN/capsel_extra.json` /initial_score_variants/lgbm_c1/N0_minus_W0/deployment/arms/N_cal/map7 = 0.823122 (the N0 value; the N value 0.8239 is from REC:581).

**Verdict.** UPHELD.

**Suggested correction sentence.** "The c = 1 same-start value in Supp. S8 is reported without a reading: below a cap of 2 an unweighted first tree started from margin 0 can be replaced by the prior constant (checked on synthetic data), so that arm may not be a twin started at the weighted prior; '(its interval contains zero, so unresolved)' is replaced by '(reported without a reading; see deviation C58)'."

---

## K16 (B20): M:96 "N0, a twin from W0's start (Instacart, ...)"

**Current text (verbatim).** M:96: "N0, a twin from W0's start (Instacart, \cref{sec:decision})."

**Evidence.** SX:278 ("N0 for the twin started at that same point"), SX:282 (c = 1, c = 5 N0 values) print Santander full-data N0 runs; REC:582 (B20).

**Verdict.** UPHELD (a paper edit that C58 records, not a registered-text correction).

**Suggested correction sentence (paper text).** "N0, a twin from W0's start (in the factorial on Instacart, \cref{sec:decision}; single full-data Santander runs in \Supp{S8})."

---

## K17 (B21): citations of the unfiled C55

**Current text (verbatim).**
- M:219: "PREREG\_v6 & 09-25 & the weight $\sqrt{n_-/n_+}$; Instacart's twin from W0's start; C48--C55 & as for PREREG\_v5; four benchmarks' results; earlier $\sqrt{\cdot}$ runs \\"
- M:271: "The printed sentences and the abstract's composition follow PREREG\_v4--v6 and deviations C45--C55, listed with the released code: C45--C47 were filed while PREREG\_v4 trained, before any factorial result had been read, and C48--C55 and PREREG\_v6 after the four smaller benchmarks' results and before any other; \cref{sec:decision} and \Supp{S8} print every statement."
- SX:485: "Deviations C45 to C55 fixed the printed sentences, where they print, the application of the keep-weight rule and the abstract's composition: C45 to C47 before any factorial result was read, C48 to C55 after the four benchmarks' results and before any other."
- SX:494: "\paragraph{The registered sentences, verbatim (deviation C55).} The main text's Section~6 prints the keep-weight sentence (C51 (4), C53) and C46 (4)'s utilities sentence, and its Introduction and Conclusion print C46 (4)'s budget and start sentences; every other registered statement of the factorial is printed here as generated from the analysis files, labelled with the rule that fixes it."
- Also M:9 (a TeX comment) names "Deviation C55".

**Evidence.** DEV has no C55 row: DEV:90 is C54, DEV:91 is C56, which opens "C55 is reserved for the print-location deviation drafted on 2026-09-25 and not yet filed." `C:/dev/capsel_run_2026-09-24/C55_draft.md` is the draft. REC:583 (B21).

**Verdict.** UPHELD WITH CHANGE: the list of places is M:9 (comment), M:219, M:271, SX:485, SX:494; the seen-before cell of M:219 gains the Santander N0 runs (K4). This is a sequencing constraint (file C55 before the PDF) rather than a C58 sentence, plus one paper edit.

**Suggested correction sentence.** "Draft 13 cites deviation C55 in Table 2, the Limitations and Supp. S8 before it is filed; C55 is filed before any PDF is built, and Table 2's PREREG_v6 row lists among what was seen before it 'the Santander N0 runs at c = 1, 2 and 5 (single full-data runs)'."

---

## K18: SX:372's label "Not registered (dated 2026-09-21)"

**Current text (verbatim).**
- SX:372: "\emph{Not registered (dated 2026-09-21)}, read as fixed before the analysis freeze and computed after it: precision@7, recall@7, NDCG@7 and the recall@7 of the rarest tercile of labels give the twin-minus-weighted difference the sign of that draw's $\mapseven$ difference in $\nCapselSecAgree$ of $\nCapselSecN$ comparisons (three settings, two protocols, four measures, five draws)."
- `prereg/PREREG_v2_capsel.md:62-65`: "Secondary metrics (direction only): raw MAP@7 of both arms, P@7, R@7, NDCG@7, recall@7 on the rarest- / prevalence third of labels, share of cells stored at exactly 1.0, the 2x2 calibration interaction / (W_cal - W_raw) - (N_cal - N_raw), the one-sided comparison W_cal - N_raw, and tie-rule sensitivity over / 5 label-column permutations (seeds 0-4)."
- DEV:78 (C42 (k)): "(k) Before T_a, with no draw read, with the author's approval of 2026-09-21: the registered analysis writes, per draw and for both calibrated arms, precision@7, recall@7, NDCG@7 and the recall@7 of the rare-label tercile, which no registered rule reads; the decision stays on MAP@7. `code/capsel_secondary_metrics.py` fixes what is reported from them: per setting and protocol, the per-draw difference twin minus weighted, its minimum, median and maximum over the kept draws, the number of draws in which it is positive and negative, and the number of draws in which its sign agrees with that draw's MAP@7 difference; point differences only, no interval, test, category or margin."

**Evidence.** The four measures are registered at PREREG_v2:62-63 as direction-only secondaries; C42 (k) fixed only the reading (sign agreement). REF:159-161 and REF:47 (D1.1). Note: REF:161 attributes the phrase "which no registered rule reads" to "C41 (k) (DEV:77)"; the phrase is in C42 (k) at DEV:78 (DEV:77 contains no such phrase), as the anchor map's K18 row already has it.

**Verdict.** UPHELD WITH CHANGE: cite C42 (k) at DEV:78 (not C41 (k)); "which no registered rule reads" holds for decisions.

**Suggested correction sentence.** "Supp. S8's label for precision@7, recall@7, NDCG@7 and rare-tercile recall@7 in the replication reads 'Registered, direction only (PREREG_v2 section 7); the sign-agreement count is the reading fixed on 2026-09-21 before the analysis freeze (C42 (k))' in place of 'Not registered (dated 2026-09-21)'. C42 (k)'s 'which no registered rule reads' means that no decision rule reads them; their direction is registered."

---

## K19: make_fig_capsel.py:12-13

**Current text (verbatim).** `publications/shared/make_fig_capsel.py:12-13` (identical in the d13 worktree copy): "The one-sided contrast of the result files (raw twin minus calibrated weighted arm) is not drawn: it is the / protocol mismatch the body warns against and stays in Supp. Table S-D."

**Evidence.** Table S-D (SX:351-370, body `tab_capsel_body.tex`) has the columns weighted calibrated, twin calibrated, Delta with interval, test-split Delta, selected c (first body line: "draw 0 & 0.8051 & 0.8274 & +0.0223~[...] & +0.0216 & 2"); no column carries W_cal - N_raw. REF:128 ("That is false: no column carries it"), REF:247.

**Verdict.** UPHELD (a code-comment correction; the value itself is K22's).

**Suggested correction sentence.** "The docstring of make_fig_capsel.py said the one-sided contrast W_cal - N_raw 'stays in Supp. Table S-D'; no table carried it. It is now printed per draw in Supp. S8 under K22, and the comment is corrected in the same commit."

---

## K20: the timing clause of C52, C53, C54, C56 and the C55 draft

**Current text (verbatim).**
- DEV:88 (C52) ends: "PREREG_v6 runs its Santander arms with the trainer of (1). Filed before any Santander, bookmarks or Instacart result was opened. |"
- DEV:89 (C53) ends: "The gloss, the two-clause structure, the kept marks and every decision are unchanged; only the wording of these edge cases is fixed. Filed before any Santander, bookmarks or Instacart result was opened. |"
- DEV:90 (C54) ends: "No category, rule, margin, arm, draw, metric, setting or condition changes. Filed before any Santander, bookmarks or Instacart result was opened. |"
- DEV:91 (C56) ends: "Only the start times differ, and the order on workstation A: PREREG_v6 (b), then PREREG_v6 (a), then PREREG_v5's Instacart W. Filed before any Santander, bookmarks or Instacart result was opened. |"
- `C:/dev/capsel_run_2026-09-24/C55_draft.md:1` ends: "No category, rule, margin, arm, draw, metric, setting, sentence form or condition changes, and no registered sentence leaves the paper and its supplement. Filed before any Santander, bookmarks or Instacart result was opened. |"

**Evidence.** SX:626 (P46): "P46 & 2026-09-24 22:00 & -- & -- & results of PREREG\_v4 on the four benchmarks (corel5k, bibtex, corel16k, enron) opened \\". Filing times: C52/C53 commit 3de57f2 2026-09-25 03:55:07 UTC (SX:631, P51 03:55); C54 commit 71c0f89 2026-09-25 06:19:51 UTC (P53 06:19); C56 commit 2bff950 2026-09-26 00:34:27 UTC. All four are after 22:00 UTC on 2026-09-24. M:271 and PREREG_v6:92-93 (6 (e): "PREREG_v6, C52 and C53 were filed after the four smaller benchmarks' results and before any other") already disclose it for the paper; the deviation rows do not. REC:572 (B10), REF:42 (PARTLY: already disclosed at M:271; same omission in C52-C54).

**Verdict.** UPHELD (true but incomplete; the record rows, not the paper, need the clause).

**Suggested correction sentence.** "The closing sentence of C52, C53, C54 and C56, 'Filed before any Santander, bookmarks or Instacart result was opened', is completed: each was filed after the four PREREG_v4 benchmark results had been opened (2026-09-24 22:00 UTC) and before any Santander, bookmarks or Instacart result was opened (C52 and C53 at 2026-09-25 03:55 UTC, C54 at 06:19 UTC, C56 at 2026-09-26 00:34 UTC). C55 carries the completed form when filed."

---

## K21: C54 (3)'s timestamp and the utilities sentence

**Current text (verbatim).** DEV:90 (C54 (3)): "(3) C46 (4) names "the Introduction, the Contributions and the Conclusion": the list of contributions is part of the Introduction, and the interpretive sentences (budget, start, utilities) print once there, in the paragraph that precedes the list, as they have since 2026-09-24 23:55 UTC (before any factorial result); PREREG_v6 6 (c)'s "Contributions" is read the same way."

**Evidence (git, `C:/dev/odds-shift-slippage`, times in UTC via `TZ=UTC git show -s --date=iso-local`).**
- Commit times: a0e54b8 2026-09-24 14:24:53; 176b104 2026-09-24 15:40:24 (the `--format=%ci` output prints the same instant as 2026-09-25 00:40:24 +0900); 05f1508 2026-09-24 23:55:07 (= 2026-09-25 08:55:07 +0900); 627d2d7 2026-09-25 10:18:39. C54's own commit 71c0f89: 2026-09-25 06:19:51. Benchmarks opened 2026-09-24 22:00 (SX:626, P46).
- `git show 176b104 --stat -- publications/ecir/main.tex`: 82 lines changed (58+, 24-). `git log --all -S FxInterpBudget -- publications/ecir/main.tex`: 176b104 is the first commit containing the macro; its parent f1111c5 has no `\FxInterp*` macro.
- Macro positions (`git show <c>:publications/ecir/main.tex | grep -n -o '\\FxInterp[A-Za-z]*'`):
  - 176b104: line 81 `\FxInterpBudget{} \FxInterpStart{}` (the Introduction paragraph "We separate three questions ..."; the "Contributions." heading is line 83); line 87 `\FxInterpStart{}` (Contributions item 3); line 280 all three (Section 6 "The factorial: result."). No `\FxInterpUtility` in the Introduction.
  - 05f1508: line 81 budget + start; line 272 all three (Section 6). The diff of 05f1508 (`git show 05f1508 -p -- publications/ecir/main.tex | head -80`) removes `\FxInterpStart{}` from Contributions item 3 and leaves line 81 unchanged. No `\FxInterpUtility` in the Introduction.
  - Intermediate d13 commits (all ancestors of 627d2d7): 6a90e8d (00:43), 786650e (01:20), fc5ff0d (01:34), cbe2edf (02:24), 1925c34 (04:27), 5ab12eb (04:29), aa707a2 (05:32), 08879ea (05:35) keep budget + start only at line 81. **603596f (2026-09-25 06:16:14) adds `\FxInterpUtility` to line 81**, and 72a0cbc (06:26), 4004f59 (08:55), 4cf3ec1 (09:09), c754275 (09:12), 3ffe4ab (09:13), 96ec919 (09:21) keep all three in the Introduction paragraph (line 81 or 90).
  - 627d2d7 (10:18:39): line 84 budget + start (Introduction, M:84 ends "A registered factorial answers the third question (\cref{sec:decision}). \FxInterpBudget{} \FxInterpStart{}"); line 251 `\FxInterpUtility` (Section 6 only); line 276 `\FxInterpStart` (Conclusion). The budget sentence no longer prints in Section 6 or the Conclusion.
- Draft 13's FXT holds the placeholders (FXT:39-41 per the anchor map; not re-read here).

**Verdict.** UPHELD WITH CHANGE.
- Part (i) UPHELD: the budget and start sentences have printed in that paragraph since 176b104 (2026-09-24 15:40:24 UTC, before any factorial result); 05f1508 (23:55:07 UTC) only removed the duplicate `\FxInterpStart` from Contributions item 3, and that commit is after the four benchmarks were opened (22:00 UTC). C54's "since 2026-09-24 23:55 UTC (before any factorial result)" is therefore wrong on both the time and the parenthetical.
- Part (ii) NOT UPHELD AS DRAFTED ("the utilities sentence never printed in the Introduction"): it did not print there at 176b104 or 05f1508, but it was added to the Introduction paragraph at 603596f (2026-09-25 06:16:14 UTC), three and a half minutes before C54 was committed (06:19:51 UTC), and stayed there through 96ec919 (09:21:21 UTC); 627d2d7 (10:18:39 UTC) moved it to Section 6 only. So C54 (3) described the working draft at its filing time correctly for "utilities" but not for "since 23:55 UTC"; draft 13 then departed from C54 (3) after the benchmarks were opened, which C55 must name.
- Note also that at 176b104 through 96ec919 the budget and start sentences printed in Section 6 as well; "print once there" was true of the Introduction (no repeat in the Contributions) from 05f1508 on, and "once in the paper" only from 627d2d7.

**Suggested correction sentence.** "C54 (3) is corrected on its dates. The budget and start sentences of C46 (4) have printed in the Introduction paragraph that precedes the contributions since the draft commit 176b104 (2026-09-24 15:40 UTC, before any factorial result); the commit of 2026-09-24 23:55 UTC (05f1508) only removed a repeat of the start sentence from the third contribution, after the four benchmark results had been opened at 22:00 UTC. The utilities sentence printed in that paragraph only from 2026-09-25 06:16 UTC (603596f, minutes before C54 was filed) until 10:18 UTC (627d2d7), when draft 13 moved it to Section 6; C55 records that placement and supersedes C54 (3) for the utilities sentence."

---

## K22: PREREG_v2 section 7 secondaries never printed

**Current text (verbatim).** PREREG_v2:62-65 (quoted under K18). SX:372 prints, of these, only the sign-agreement count for P@7, R@7, NDCG@7 and rare recall and the tie-rule sensitivity ("breaking score ties by five random label orders changes no draw's $\Delta$ by more than $\nCapselTieSpreadMax$"); Table S-D prints calibrated W, calibrated N, Delta, test-split Delta, selected c.

**Evidence (numbers found).**
- REC:722 (D1.1): interaction per draw, deployment: Santander LightGBM +0.0145 to +0.0226, XGBoost +0.0224 to +0.0262, Instacart +0.0335 to +0.0339; W_cal - N_raw negative in all 30 draw x protocol cells. REF:125-128 (CONFIRMED). Confirmed this session from `CAN/santander_lgbm_capsel_draws.json`, `CAN/santander_xgb_capsel_draws.json`, `CAN/instacart_capsel_draws.json` /draws/deployment/{0-4}/interaction/point (min/max +0.0145/+0.0226; +0.0224/+0.0262; +0.0335/+0.0339) and /draws/{deployment,test_split}/{0-4}/one_sided_Wcal_minus_Nraw/point (negative in 5 of 5 in every file and protocol = 30 of 30) [PREREG_v2 result files opened 2026-09-24; outside the enumerated allowed list]. So "+0.0145 to +0.0339" is FOUND (deployment protocol, over the three settings).
- Raw MAP@7 of both arms and the share at exactly 1.0 exist per draw in the same files (/draws/*/arms/{W_raw,N_raw}/map7, /draws/*/frac_cells_exact_1/{W,N}); REF:159 (item 7) lists them as omitted from D1.1.

**Verdict.** UPHELD. Printing them after the results is allowed because they are registered direction-only secondaries whose reading (direction) is fixed; the label must say "printed after the results".

**Suggested correction sentence.** "PREREG_v2 section 7's registered direction-only secondaries were computed by the registered analysis and not printed. Supp. S8 now prints, per draw and protocol: raw MAP@7 of both arms, the share of cells stored at exactly 1.0, the calibration interaction (W_cal - W_raw) - (N_cal - N_raw) (deployment protocol: +0.0145 to +0.0339 over the three settings) and the one-sided comparison W_cal - N_raw (negative in 30 of 30 draw x protocol cells), labelled 'registered, direction only, printed after the results (deviation C58)'; no rule reads them."

---

## K23: PREREG_v1 G3a descriptives and threats

**Current text (verbatim).**
- `prereg/PREREG_v1.md:115-118`: "Secondary (F2): Instacart. Descriptive: PSP_w@7 (π ∝ 1/w on labels with N_j ≥ 10), tail recall@7, coverage@7, exposure / Gini (Santander tail = 8 labels), the full frontier with intervals. / Threats stated: the critique of the Jain propensity model (Schultheis et al. 2022); the Instacart top-4,000 labels are / the tail of the head; ties in S."
- SX:448 (descriptive part): "Descriptively, the calibrated weighted model recalls the eight rarest labels more often (\nTailRecallW{} against \nTailRecallN) and covers less of the catalogue: coverage@7, the share of labels that appear in at least one row's top 7, is \nTailCoverW{} for it against \nTailCoverN{} for the calibrated unweighted model."

**Evidence.** `CAN/santander_tail_utility.json` /descriptive/W/exposure_gini 0.5820, /descriptive/N_iso/exposure_gini 0.5629; /W/psp_w_at_7 0.9701, /N_iso/psp_w_at_7 0.9753; /W/coverage_at_7 0.6667, /N_iso/coverage_at_7 0.875; /W/tail_recall_at_7 0.6869, /N_iso 0.1010; a /frontier key exists (REC:728 D1.7 gives the same values) [PREREG_v1 result, opened; outside the enumerated allowed list]. Printed: NUM:2474-2477 `\nTailRecallW{0.69}`, `\nTailRecallN{0.10}`, `\nTailCoverW{0.67}`, `\nTailCoverN{0.88}` at SX:448. Not printed: exposure Gini, PSP_w@7, the frontier. Bibliography: `tex/bibliography/references.bib` (and the arxiv/full-paper copies) contain no Schultheis 2022 entry (the only Schultheis entries are the Ullah, Schultheis et al. calibration paper and, in d13's main.bbl, Schultheis2023GenUtil cited at M:262 for a different point).

**Verdict.** UPHELD WITH CHANGE: coverage@7 IS printed at SX:448 (the anchor map's "coverage partly unprinted" is wrong); unprinted are exposure Gini, PSP_w@7 and the frontier; the Schultheis 2022 critique is uncited. Whether "the Instacart top-4,000 labels are the tail of the head" and "ties in S" are stated as threats was not checked here.

**Suggested correction sentence.** "Of PREREG_v1 section 4's descriptive quantities for the tail-utility test, tail recall@7 and coverage@7 are printed in Supp. S8; the exposure Gini (0.58 for the calibrated weighted model against 0.56 for the reranked calibrated unweighted model), PSP_w@7 (0.970 against 0.975) and the frontier were computed and not printed, and the registered threat about the propensity model's critique was not cited. Supp. S8's G3a paragraph now prints the two values and cites the critique; the frontier stays in the result file."

---

## K24: records note (the timing-benchmark pilot pair; the MLP seed-42 CPU rerun)

**Current text.** None to correct (a records note).

**Evidence.** `data/instacart/results/eda.json` top keys include `timing_benchmark` with sub-keys `configs`, `parity_checks`, `init_score_check` (and others), `_meta.generated_at` 2026-09-07T09:12:26Z; SX:216 cites `init_score_check` in `data/instacart/results/eda.json`. REF:145-150 (a trained, scored W/N LightGBM pair on 100 Instacart labels, filed in the inventory as infrastructure; a pilot and subset of I01). `CAN/instacart_mlp_seeds.json` /seeds keys: 43, 44, 42_cpu_pod, 42 (generated 2026-09-13T15:00Z); REF:148 (item 2).

**Verdict.** UPHELD (records-only; no registered text changes; both are pre-registration and decide nothing).

**Suggested correction sentence.** "Records note: the inventory of past runs lists two scored runs that earlier records filed elsewhere: a 100-label Instacart LightGBM pilot pair of 2026-09-07 (the `timing_benchmark` block of the released eda.json, whose start check Supp. S8 cites) and a second computation of the Instacart MLP at seed 42 on another host's CPU (instacart_mlp_seeds.json, `42_cpu_pod`). Both predate every plan and decide nothing."

---

## K25: terminology note, "slippage" at score level and at metric level

**Current text (verbatim), draft 13.**
- M:84: "For the first, the logits of an unweighted twin with the same configuration plus $\ln w_j$ give the \emph{shifted-twin prediction}, and its signed top-$K$ gap to the trained weighted ranker is \emph{class-weight slippage}, an audit residual (\cref{def:slippage})."
- M:103-110 (Definition 1): "Fix the evaluation rows, $K$ and the tie order, and let $M$ be a top-$K$ metric where larger is better. $M_0$ and $M_w$ score the twin and the trained weighted ranker, $\Msh$ the twin's logits plus $\ln w_j$ (\cref{prop:odds}(b)). Then / \underbrace{M_0-M_w}_{\text{total effect}}=\underbrace{(M_0-\Msh)}_{\text{promised shift}}+\underbrace{(\Msh-M_w)}_{\text{class-weight slippage}}. / Slippage is positive when the trained ranker loses more than the promise predicts and negative when it loses less."
- M:96 (sign convention): "\emph{Sign convention}: every signed difference is taken so that a positive value means the weighted arm did worse (twin minus weighted; predicted minus realized), and the text names the leader."
- M:133 (Table 1 caption): "Realized share: median over labels of the logit shift over $\ln w_j$ (a logit-level reading); slippage is metric-level (test-split protocol when capped), so the two can disagree."
- M:88 (Contribution 1): "An audit instrument, the shifted twin and class-weight slippage". Other metric-level uses: M:112, 124, 128, 130, 146, 149, 155, 255; SX:280, 284, 286, 289, 320, 372 (e.g. SX:372 "the class-weight slippage of each draw at the selected cap ranges from ... negative in every draw"). FXT: no occurrence.
- Earlier ECIR baseline (ecir27 `publications/ecir/main.tex:105, 112`) and the arXiv paper use the same metric-level definition and sign.

**Current text, PREREG_v1.** `prereg/PREREG_v1.md` has no definition of slippage. Uses: :47 "Question: are the saturation and the slippage of the Santander XGBoost pair specific to the released settings"; :61 "the XGBoost slippage is specific to the released settings."; :90 "part of the slippage is order stored across labels that only a non-separable map reaches." Its score-level quantities are named separately at :57-58: "R_inv = (inversion − S raw)/(N raw − S raw); ρ = median over labels of the median over / rows of (m^w − m^0)/ln w_j". PREREG_v2 and PREREG_v4 do not use the word; PREREG_v6:25 says "slippage decomposition" (metric level, C31).

**Evidence for the proposed change.** `fable_stage1/out/00_EXECUTIVE_SUMMARY.md:9`: "Slippage is defined at score level (promised shift ln w_j minus the realized shift against the same-configuration twin); draft 13's metric-level quantity becomes the ranking consequence; the sign convention changes (correction note K25)." `07_CLAIM_EVIDENCE_MATRIX.md:252, :321, :749` (Definition 1's identity kept as "the ranking consequence"; the left side relabelled "total gap").

**Sign conventions, stated for the note.**
- Metric level (every registered and printed use so far): slippage = M_sh - M_w; positive = the trained ranker loses more top-K utility than the shifted twin predicts (M:110; M:96 "predicted minus realized").
- Score level (proposed): slippage_j = ln w_j - (realized logit shift of the weighted arm over its twin); positive = the arm falls short of the promised shift; negative = it overshoots.
- These two signs do not track each other; M:133 says so ("so the two can disagree"), and the printed cases show it: uncapped Santander has positive metric-level slippage (M:128, "loses more than predicted") while the default-start arm overshoots ln w_j (M:128, the Newton step "far above the ln w_j the inverse assumes"), i.e. negative score-level slippage; capped Santander has negative metric-level slippage (M:130, "loses less than predicted") with a realized share below one (M:130), i.e. positive score-level slippage.

**Verdict.** Terminology note only; nothing registered defines "slippage" at score level, so the redefinition is free of registration constraints in the plans, but every printed macro (`\nSslip`, `\nSmdsTwoslip`, `\nStartWzeroSlip*`, `\nDrawSlip*`, Table S-L, Table S-D's caption language, Figure 1's rows) is metric-level with the metric-level sign. A rename must keep those values under the new name ("the ranking consequence") with their existing sign, and must not re-sign any registered sentence (C31, C41 (a), C43 (b) describe the metric-level quantity). PREREG_v1's three uses refer to the metric-level decomposition and need no correction, only a note.

**Suggested note (English).** "Terminology: from this record, 'class-weight slippage' names the score-level residual, the promised shift ln w_j minus the shift the trained weighted arm realizes over its same-configuration twin (positive when the arm falls short of the promise, negative when it overshoots), and the metric-level identity of Definition 1, the gap between the shifted twin's and the trained arm's top-K utility, is 'the ranking consequence' (positive when the trained arm loses more than the shifted twin predicts). Every number printed under the old name (the decompositions of C31 and C41 (a), the per-draw values of C43, Tables 1, S-D and S-L) is the ranking consequence with its printed sign; PREREG_v1 sections 2 and 3 use the word in that metric-level sense. No value, rule, margin or category changes."

---

## K26 (replacing the dropped K5): XGBoost 3.2.0's automatic intercept

**Registered text that motivated K5 (verbatim).** `prereg/PREREG_v6_factorial.md:30-31`: "Nothing with this weight in any factorial configuration, nothing on the 50% draws, nothing started at / logit(pi_j) + ln w_j for this weight, and nothing on Instacart's N0."

**What the notes state (verbatim, with lines).**
- `fable_stage1/packs/FABLE_NOTES.md:7`: "`scale_pos_weight = n_-/n_+` (the paper's weight): intercept = logit 0 = the weighted prior EXACTLY (the balancing weight makes the weighted prior 0, which is also the estimator's starting point). Same for per-row sample weights n_-/n_+."
- FABLE_NOTES.md:8: "other weights (sqrt(n_-/n_+), 2, 3 n_-/n_+): intercept is NOT the weighted prior (e.g. pi = 0.02, spw = 2: logit -1.84 vs weighted prior -3.18; spw = 145: 1.00 vs 1.10, i.e. a one-step estimate bounded at 1.0)."
- FABLE_NOTES.md:9: "Literature auditor reports XGBoost PR #12549 (merged 2026-09-11, after the 3.2.0 pin) adds an exact class-weighted intercept — future versions differ; pin the version in the paper."
- `fable_stage1/agents/w1_07_theory/THEORY.md:389`: "`RegLossObj::InitEstimation` calls `FitIntercept` when `scale_pos_weight != 1`. That is **one Newton step from margin 0** (dummy prediction 0; `FitStump`; `PredTransform`)." :390: "Otherwise it calls `FitInterceptGlmLike`: the (weighted) sample mean of labels." :393: "`w = n_-/n_+`: the Newton step from 0 is `2(w n_+ - n_-)/(w n_+ + n_-) = 0`, which **is** the weighted prior." :394: "**Any other `w`:** the intercept is `2(w n_+ - n_-)/(w n_+ + n_-)`, confined to (-2, 2) nat. It is not the weighted prior `ln(w n_+/n_-)`. Synthetic checks at `w = sqrt(r)`: at `pi = 1e-3` it gives -1.88 against -3.45 (weighted prior) and -6.91 (default); at `pi = 1e-5` it gives -1.99 against -5.76 and -11.51." :399: "PR #10298 (merged 2024-11-07) introduced the closed-form mean". :400: "Issue #12547 (opened 2026-09-09, closed with PR #12549) makes the `scale_pos_weight` intercept exact in a later release". :403: "RECONCILED.md:568 (B6). Its proposed replacement text, 'under the pinned version 3.2.0 is that weighted prior', is **false for `sqrt(r)`**. ... So PREREG_v6's 'nothing started at `logit pi_j + ln w_j` for this weight' (PREREG_v6_factorial.md:30-31) stays **true** for XGBoost `sqrt(r)` under 3.2.0, if 3.2.0 was the runtime version, which RECONCILED.md:530 says is unrecorded." :535: "The version that ships PR #12549: NOT VERIFIED." THEORY.md:46-47 repeat the one-step statement.
- `fable_stage1/agents/w1_09_literature/NOVELTY.md:138`: PR #12549 "Restrict scale_pos_weight to logistic objectives" (merged 2026-09-11 to master). `requirements.txt:10`: `xgboost==3.2.0`.

**So the exact statement is:** under the pinned XGBoost 3.2.0, with `scale_pos_weight` different from 1 and no base margin, the automatic intercept is one Newton step from margin 0, 2(w n_+ - n_-)/(w n_+ + n_-), confined to (-2, 2) nat; it equals the weighted prior logit(pi_j) + ln w_j only for w = n_-/n_+ (both are then 0); for w = sqrt(n_-/n_+) it is neither the default start nor the weighted prior; for an unweighted booster it is the label mean, logit(pi_j). The PR quoted is dmlc/xgboost #12549 (closing issue #12547 opened 2026-09-09), merged 2026-09-11 to master, after the 3.2.0 pin; which release ships it is not verified. (PR #10298, merged 2024-11-07, gave the closed-form unweighted mean.)

**Verdict on K5's drop.** Correct to drop: REC:568 (B6)'s correction ("under the pinned version 3.2.0 is that weighted prior") is false for sqrt(r); PREREG_v6:30-31 stands. K26 is a note that also grounds K1 (w = r cells did start at the weighted prior), K11 (M:116 is true only for w = n_-/n_+), K12 (the -2.0 floor) and K8 (XGBoost "N0" = logit(pi_j)).

**Suggested note (English).** "Note on XGBoost's start (version 3.2.0, as pinned): with scale_pos_weight different from 1 and no base margin the automatic intercept is one Newton step from margin 0, 2(w n_+ - n_-)/(w n_+ + n_-), confined to (-2, 2) nat. It equals the weighted prior logit(pi_j) + ln w_j only for w_j = n_-/n_+, where both are 0; for w_j = sqrt(n_-/n_+) it is neither the default start nor the weighted prior; for an unweighted booster it is the label mean, logit(pi_j). PREREG_v6 section 0 (iv)'s 'nothing started at logit(pi_j) + ln w_j for this weight' therefore stands; the earlier public-benchmark XGBoost cells at w = sqrt(n_-/n_+) started at that one-step value, and their runtime version was not recorded. A later XGBoost change (pull request 12549, merged to the development branch on 2026-09-11) makes the class-weighted intercept exact; the paper names the pinned version wherever it describes the start."

---

## Also verified

### A1. SX:372 "Figure~3 of the main text"
**Text (verbatim).** SX:372: "Figure~3 of the main text draws every draw." **Draft 13.** M:237-249: the PREREG_v2 figure `fig3_capsel_ecir.pdf` is only the fallback branch of an `\IfFileExists{../shared/figures/fig_factorial_map_ecir.pdf}`; once the factorial figure exists, Figure 3 (`fig:factorial`) is the factorial's per-draw figure, and the fallback caption reads "[FX placeholder: the factorial figure replaces this one.]". **Finding.** The SX:372 sentence becomes false in the built PDF; it belongs to the C59/restore decision (anchor map V2-07), not to C58, unless C58 is chosen to carry the S8 fix.

### A2. PREREG_v4 0 (iv) and PREREG_v6 0 (iv), exact text
- PREREG_v4:22-23 quoted under K2.
- PREREG_v6:23-31 (the whole of 0 (iv)): "(iv)  Earlier results with w_j = sqrt(n_neg/n_pos), all outside the factorial, single runs, descriptive: on Santander / the uncapped full-data arm of the paper (C31, C34: raw MAP@7 0.688, calibrated gap to the twin 0.013, and its / slippage decomposition and within-label AUC) and, at c = 2 on the full data, the pair from the default start / (twin minus weighted +0.0017) and from margin 0 (-0.0036; C37, C39); weighted_sqrt in PREREG_v2's draw / directories (C39); on the MULAN benchmarks (earlier split, five learners), the w = sqrt(r) cells counted in C31 / (6 of 55 learner cells cost more than 0.05). An unweighted booster started at margin 0 (N0) exists on Santander / at c = 2, on the full data (N0 minus W0 -0.0023, inside the margin) and on PREREG_v2's five 90% draws (C37). / Nothing with this weight in any factorial configuration, nothing on the 50% draws, nothing started at / logit(pi_j) + ln w_j for this weight, and nothing on Instacart's N0."

### A3. The closing sentences of C52, C53, C54, C56
Quoted with DEV line numbers under K20 (DEV:88, :89, :90, :91). All four are identical: "Filed before any Santander, bookmarks or Instacart result was opened."

### A4. Supp. Table S-P row P46 (benchmark opening time)
SX:626: "P46 & 2026-09-24 22:00 & -- & -- & results of PREREG\_v4 on the four benchmarks (corel5k, bibtex, corel16k, enron) opened \\". Neighbouring rows for the filing times: SX:631 P51 "2026-09-25 03:55 ... deviations C52 ... and C53"; SX:632 P52 "2026-09-25 03:56 ... PREREG_v6"; SX:633 P53 "2026-09-25 06:19 ... deviation C54".

---

## Sources read
- `C:/dev/capsel_run_2026-09-24/fable_stage1/out/08_PREREG_ANCHOR_MAP.md` (lines 1-400: digest, ledger, anchor table, section 4.1-4.5)
- `C:/dev/odds-shift-slippage/docs/audits/2026-09-26_inventory/RECONCILED.md` (lines 14-18, 104-119, 216-233, 429-443, 481, 527-532, 550-600, 715-735)
- `C:/dev/odds-shift-slippage/docs/audits/2026-09-26_inventory/refutation_claude.md` (lines 21-50, 115-130, 143-163, 230-250)
- `C:/dev/odds-shift-slippage/prereg/deviations.md` (rows at lines 67, 69, 70, 73, 75, 76, 77, 78, 88, 89, 90, 91; targeted substrings with context)
- `C:/dev/odds-shift-slippage/prereg/PREREG_v1.md` (44-62, 110-125; grep slippage), `PREREG_v2_capsel.md` (1-20, 58-70, 82-84, 104-118), `PREREG_v4_factorial.md` (8-26, 60-75, 85-97), `PREREG_v6_factorial.md` (1-35, 60-96)
- `C:/dev/oss-d13/publications/ecir/main.tex` (lines 84, 96, 103-112, 116, 219, 237-249, 251, 267, 271; grep slippage, C55), `supplement_extra.tex` (216, 274, 278-284, 341, 349, 351-360, 372, 448, 485, 494-500, 620-634; grep slippage, C55), `fx_text.tex` (grep slippage: none)
- `C:/dev/oss-d13/publications/shared/figures/tab_capsel_body.tex` (first 300 characters)
- `C:/dev/odds-shift-slippage/publications/shared/make_fig_capsel.py` (1-20) and the identical d13 copy
- `C:/dev/odds-shift-slippage/publications/shared/figures/numbers.tex` (grep of the named macros; lines 546, 2474-2477, 2625, 2627, 2650-2739)
- `C:/dev/odds-shift-slippage/code/learners.py` (45-56), `requirements.txt` (9-10), `tex/bibliography/references.bib` and the arxiv/full-paper `refs.bib` (grep Schultheis), d13 `main.aux`/`main.bbl` (grep Schultheis)
- `C:/dev/odds-shift-slippage/artifacts/results/canonical/`: `capsel_extra.json`, `instacart_start_control.json`, `instacart_start_control_c5.json`, `santander_lgbm_capsel_draws.json`, `santander_xgb_capsel_draws.json`, `instacart_capsel_draws.json`, `santander_tail_utility.json`, `instacart_mlp_seeds.json`, `cap_select_validation.json`, `santander_deploy.json`, `instacart_deploy.json` (named paths only; no factorial file)
- `C:/dev/odds-shift-slippage/data/instacart/results/eda.json` (top-level keys, `timing_benchmark` sub-keys, `_meta.generated_at` only)
- `C:/dev/odds-shift-slippage/docs/handoff_2026-09-26_next_session.md` (lines 90-93)
- `C:/dev/capsel_run_2026-09-24/v7_check/report.md` (15-30, 90-105), `C:/dev/capsel_run_2026-09-24/C55_draft.md` (line 1)
- `C:/dev/capsel_run_2026-09-24/fable_stage1/packs/FABLE_NOTES.md` (1-19), `agents/w1_07_theory/THEORY.md` (grep hits; lines 386-405), `agents/w1_09_literature/NOVELTY.md` and `agents/w3_18_adversarial/ADVERSARIAL.md` (grep 12549 hits only), `out/00_EXECUTIVE_SUMMARY.md:9`, `out/05_LITERATURE_NOVELTY_MAP.md` and `out/07_CLAIM_EVIDENCE_MATRIX.md` (grep "ranking consequence" hits only)
- Git (read-only, repo `C:/dev/odds-shift-slippage`): `show -s` times of a0e54b8, 176b104, 05f1508, 627d2d7, 603596f, 2bff950, 71c0f89, 3de57f2 and the d13 commits in 05f1508..627d2d7; `show 176b104 --stat -- publications/ecir/main.tex`; `show 05f1508 -p -- publications/ecir/main.tex | head -80`; `show <c>:publications/ecir/main.tex` grep of `\FxInterp*` and section markers at f1111c5, 176b104, 05f1508, 627d2d7 and the intermediate commits; `log --all -S FxInterpBudget/FxInterpUtility`; `log -- prereg/deviations.md`; `merge-base --is-ancestor 603596f 627d2d7`

## Sources NOT read
- `C:/dev/capsel_run_2026-09-24/capsel_logs/n0_run1.log` (K8's move: cited through REF:119 only)
- run_meta files of `outputs_capsel_draws_xgb*`, `outputs_capsel_extra*`, `outputs_capsel_draws_A` (K8, K9, K12, K14: cited through REC/REF)
- `mulan_dose_response.json` and `mulan_twin_decision.json` (K11's 9/4 split: REC/REF only)
- msc-thesis branches (thesis 'balanced' arm, CatBoost pair: REF:50 only)
- `fx_text.tex` placeholder lines 39-53 (macro names taken from the anchor map)
- `docs/ecir_capsel_case_sentences.md`, `docs/ecir_capsel_hand_wording.md`, `code/fill_case_sentences.py`, `scripts/make_factorial_display.py`
- The XGBoost sources and GitHub pages cited by THEORY.md (no external access was used)
- `supplement.tex` (the +322 mapping was not re-checked)

## Forbidden areas (confirm none opened)
None opened, listed, grepped, previewed or hashed: `C:/dev/capsel_run_2026-09-24/fx_results/`, `fx_logs/*.json`, `fx_logs/analysis_*.log`, `fx_logs/queue_*.out`, `fx_display_real_partial/`, `G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/factorial/`, any `C:/dev/msc-thesis/experiments/*factorial*`, and any file that would print a Santander, bookmarks or Instacart result of PREREG_v4/v5/v6. The canonical directory was globbed by name and every file whose name contains "factorial" was excluded before reading; the JSON paths read are listed above. No sealed content was exposed. Nothing was sent to an external service.
