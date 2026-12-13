# Refutation of RECONCILED.md (independent pass, Claude, 2026-09-26)

Target: `C:/dev/capsel_run_2026-09-24/inventory_2026-09-25/RECONCILED.md`, sections A1, A3, B, C, D and E as they stood at
08:02 JST. Section A2 is checked only against the two machine listings (task 6). Task 7 (the extended sweep) was
classified independently from `extended/*.json` and `extended/git_result_paths.md`. The reconciler's new A2 text was not read.

Rules kept:
- No sealed path was opened or listed:
  - nothing under `msc-thesis/experiments/*factorial*`;
  - nothing in `fx_results` or `fx_logs`;
  - nothing under `G:/.../eb_results/factorial`;
  - no Git result file whose path contains "factorial".
- No `.npy`/`.npz` file was loaded. Every number below is read from a canonical JSON, a run_meta, a CSV summary or a log line.
- Besides the permitted sources I read, as plain text:
  - the queue scripts `C:/dev/capsel_run_2026-09-24/fx_queue_*.sh` and `fx_resume_eb_2026-09-26.sh` (configuration lists and wait conditions only);
  - `santander_product_proxy/capsel_logs/n0_run1.log` (training log of the N0 arms, 2026-09-18).
- Abbreviations as in RECONCILED.md (REPO, CAN, SPP, IP, ST, SXG, DEV, MAIN, S8, SUPP, AWL, EBL).
- NUM = `C:/dev/oss-d13/publications/shared/figures/numbers.tex`.
- Two helper agents did the mechanical parts of task 6 (reproducing A2 and opening all 278 AW run_meta files) and of task 7 (classifying the extended sweep). Every item below that they found and that feeds a verdict was reopened by me; the rest is marked as the agent's.

## Verdict table

| item | reconciler | refuter | evidence |
|---|---|---|---|
| C1 v4 Santander XGBoost | KEEP | **AGREE** (wording fix) | PREREG_v4:33 calls Santander *LightGBM* "the primary setting"; XGBoost is one of the six factorial settings, not "a registered primary setting". The queue already trains draws only at the selected cells (fx_queue_aw.sh:46-54). |
| C2 v5 bookmarks | KEEP | **AGREE** | PREREG_v5:20-21 (no earlier bookmarks result); fx_queue_aw_v5b.sh:24-35 (round-robin over 6 processes); C52 (2) (DEV:88) |
| C3 v5 Instacart W | KEEP, run last | **AGREE WITH CHANGES** | The decision stands, but its reason (iii) cites a superseded rule and its timing premise is wrong. (iii) cites C48 for "printed in the abstract"; C50 (DEV:86) took the headline and the Instacart sentences out of the abstract. Instacart W now reaches the abstract only through C46 (4)'s budget sentence (C51 (2), DEV:87) and the keep-weight sentence (C49/C51 (4)/C53, DEV:85, 87, 89). The EB timing premise is wrong: see row "EB status". |
| C4 v6 (a) SHRINK Santander | SHRINK | **AGREE WITH CHANGES** | The shrink keeps every registered comparison (factorial_analysis.py:14-24, 497-514; C49 reads B* only). Three conditions are missing. (1) The `--selection-only` path in the v6 mode (`--arms wh,w0h --twin-arrays`) has no test: tests/test_factorial_analysis.py:494-537 tests only the full v6 analysis. (2) `configs_for_draws` also lists the twin's `fx_n_c*` cells (factorial_analysis.py:511-512), so the queue must filter them. (3) The selection run writes PREREG_v4's Santander LightGBM twin selection to a log before that setting is analysed. The deviation must therefore be filed before any v4 Santander output is opened, not only before v6 trains. The saving (5-7 AW h) does not bind the 10-02 cut-off, so "run as registered" is an equally good fallback. |
| C5 v6 (b) Instacart N0 | KEEP, first after v4 on EB | **AGREE WITH CHANGES** | The reading also needs the cap asymmetry. On Instacart the uncapped twin loses 0.041 against c = 5 (N_cal 0.2565 vs 0.2979), while W0 does not move (0.2818 vs 0.2816) (instacart_start_control*.json /start_control_full/*/N_minus_W0/deployment/arms). The registered cell is uncapped, so an N0 lead or trail there confounds the start with the unweighted arm's cap sensitivity, not only with C41 (b)'s start asymmetry. The reorder is already scripted and author-approved (fx_resume_eb_2026-09-26.sh:7-10). Its deviation must be committed before that script runs, because the script's step 1 ends the v4 queue and writes the v4 Instacart output. |
| C6 v7 E3 | CANCEL | **AGREE** (one reason fails) | The reason "N0 and W0 are cap-invariant at c >= 2, so the cap grid is nearly degenerate" is unsupported for N0 uncapped and for B* above 60 trees (see D2 row). The cancel still stands on v7_check/report.md:6-25, :111-118 and C41 (b). A dated note that E3 was drafted and withdrawn before any Santander result was opened is advisable. |
| EB status and timing basis (C, summary "EB order") | "v4 Instacart (running)"; "more than 30 h, no end line" | **WRONG** | fx_resume_eb_2026-09-26.sh:2-4 says the ten v4 Instacart configurations "had finished (09-25 12:49 UTC)". Bash then failed to read line 55 of its script from the drive ("No such device"), so the queue stalled; it was not training. That is about 20 h for 10 configurations. |
| D2 "score nothing" | do not score U1-U10 | **AGREE WITH CHANGES** | U1's rationale is false. "Predicted within about 0.0003 by the cap invariance" does not follow: the default-start twin is flat from c = 2 to 5 (0.82767 / 0.82796) yet drops 0.0097 uncapped (0.8183) (capsel_extra.json /initial_score_2x2/N_minus_W, /initial_score_variants/lgbm_c5/N_minus_W, /start_control_full/lgbm_uncapped/N_minus_W0, deployment arms N_cal). N0's c = 2/5 flatness therefore says nothing about uncapped N0. "Do not score" may stand on the confound (B8) and on the rule against unregistered analyses, not on predictability. |
| B1 | FALSE as worded | **CONFIRMED; correction incomplete** | PREREG_v2_capsel.md:10-11 is quoted exactly. santander_deploy.json /unweighted/per_label_iso_prior/map7 = 0.8184, generated 2026-09-09T04:04 UTC. instacart_deploy.json /unweighted 0.2565, generated 01:17 UTC. The correction's "two earlier runs" should be three: add CatBoost `auto_class_weights=Balanced` (section 7, C-1). |
| B2 | FALSE | **PARTLY**: "inexact", not "false" | 0(iv) is quoted exactly. Its colon list (50% draws, T > 60, 60/40 split, Instacart draws) is accurate. The full-fit 60-tree cells are disclosed by 0(i) ("Everything in the paper as of tag ... 95c8670", PREREG_v4:13-17), because the cap sweep, Table 1 and S8:282 print them. B2 marks the item "FALSE", while its own correction sentence says "inexact". The substantive point stands: the ST:128-135 configurations equal ST:62-121 at T = 60, and W's cap is c = 2 (cap_select_validation.json). |
| B3 | INCOMPLETE | **CONFIRMED** (narrower) | The c = 2 and c = 5 rare-recall macros exist but are not printed (NUM:2667-2668, 2697-2698, 2727-2728). The uncapped ones are printed (S8:280, 284), so 0(i) already covers them. |
| B4 | INCOMPLETE | **NOT UPHELD** | Every item B4 adds is printed in the paper (SUPP:320 draws; S8:238 T = 200-600; S8:410 common weight; S8:376 margins). PREREG_v5 0(i) (PREREG_v5:12) takes in PREREG_v4 0(i), which covers "Everything in the paper". |
| B5 | INCOMPLETE (selective) | **CONFIRMED** | PREREG_v6:28-29 is quoted exactly. N0 minus W0 at test split is c = 1 -0.00433, c = 2 -0.00685, c = 5 -0.00719 (capsel_extra.json). |
| B6 | FALSE, probable | **CONFIRMED** (probable) | learners.py:49-53 passes no base margin; requirements.txt:10 pins xgboost==3.2.0; mulan_dose_response.json in 12b0fcd has `_meta.generated_at` 2026-09-06T16:56:43Z, which predates both venvs' xgboost-3.2.0 dist-info (thesis 09-08 13:00 JST, repo 09-11 11:58 JST). |
| B7 | INCOMPLETE | **CONFIRMED** | capsel_draws{,_run2}/weighted_sqrt/run_meta.json: n_train 8,248,933, train_subsample null, weight_power 0.5 |
| B8 | INCOMPLETE | **CONFIRMED; extend** | Quoted exactly (PREREG_v6:91-92). /initial_score_2x2/N0_minus_N dep = -0.00578. Add the Instacart cap asymmetry (row C5). |
| B9 | FALSE x4 | **PARTLY** | Confirmed: (iii) "values in the supplement" (no N0-draw value exists); "at another cap" (c = 1 and 5 exist); "C45-C55" (C55 is not in DEV, whose last row is C54 at DEV:90); "six" full-data configurations. That last text is at draft:68, not :35. Overstated: "before any configuration listed here has been trained". By the same reasoning PREREG_v4:3, 10 and PREREG_v6:3, 9 would be "false" too, yet B does not flag them. |
| B10 | INCOMPLETE | **PARTLY** | MAIN:271 already says "C48--C55 ... after the four smaller benchmarks' results". Committed C52, C53 and C54 (DEV:88-90) share the same ending without the benchmarks clause. |
| B11 | FALSE x2 | **CONFIRMED** (quote not exact) | Both errors hold. The quoted "current text" splices DEV:73 out of order: "reported as dated descriptive results" comes before "(a)". |
| B12-B14 | INCOMPLETE | **CONFIRMED** | DEV:75, 76, 77 quoted exactly |
| B15 | FALSE / INCOMPLETE | **PARTLY** | MAIN:116 sits in "Data and models" for Santander/Instacart (31 leaves). The MULAN XGBoost (depth 5) is not the booster it describes, so MAIN:116 is ambiguous rather than false. S8:216 is a general claim and misleads for the MULAN cells. The 6/3/4 = 13 split is re-aggregated and confirmed. |
| B16-B21 | as listed | **CONFIRMED** | See section 4. |
| D1.1 | registered secondaries never printed | **CONFIRMED; incomplete** | Also unprinted per draw: raw MAP@7 of both arms and the share of cells at 1.0, both registered at PREREG_v2:62-63. S8:372 labels P@7, R@7, NDCG@7 and rare-tercile recall "Not registered (dated 2026-09-21)", yet PREREG_v2:62-63 registers them as direction-only secondaries. |
| D1.2-D1.7 | values | **CONFIRMED** | All values reproduce from CAN (section 1). |
| A2 coverage | 0 unexplained | **COUNTS CONFIRMED; one mis-filing** | `instacart_product/results/eda.json /timing_benchmark` is a trained, scored W/N LightGBM pair (100 labels, 2026-09-07) filed as "infrastructure". Several out-of-scope reasons are misworded (section 6). |
| Extended sweep (task 7) | pending | **one real experiment is missing (C-1), no decision changes** | CatBoost W (auto_class_weights=Balanced) and N on Santander, a thesis run on msc-thesis branch `origin/cikm-v4-extended-baselines` only (ec6bb54, dd45feb, 2026-05-25). It adds a third earlier weighted-prior start to B1's list. Everything else is (a) or (b) (section 7). |

## 1. Factual claims of sections A and D

Checked against the primary source; CONFIRMED unless stated otherwise.

**Decision-feeding claims**
- XGBoost "N0" = twin. CONFIRMED.
  - `outputs_capsel_extra_xgb/unweighted_bfa0{,_mds2}/run_meta.json` per_label intercept_logit equals logit(n_pos/n_train) for all 24 labels (max abs difference 0.0). SXG:253-256 reads it from `bst.save_config()`, so it is measured, not computed.
  - `/initial_score_variants/xgb_c2/N0_minus_W0` is JSON-identical to `/start_control_full/xgb_c2/N_minus_W0` (every key).
- X05 intercept_logit is 0.0 for all 24 labels, including n_pos = 1 (`outputs_capsel_draws_xgb/weighted_bfa0{,_mds2}`). CONFIRMED.
- Never read by any script. CONFIRMED.
  - Uncapped N0 and the N0 draws: capsel_extra.py:172-205 reads `unweighted_bfa0_mds{1,2,5}` only; capsel_draws.py:286 reads `weighted_bfa0_mds*_sub*` only.
  - A grep of REPO (non-factorial files) and of every CAN `_meta.inputs` finds no `unweighted_bfa0/`, `_mds2_sub`, `capsel_extra_run2`, `capsel_extra_xgb/unweighted_bfa0/`, `capsel_draws_A` or `xgb_clamped`.
- PREREG_v4:118 cut-off 2026-10-01 12:00 JST; PREREG_v5:70 and PREREG_v6:112 give 10-02. CONFIRMED.
  - 124.6 h and 148.6 h from 09-25 22:26 UTC. CONFIRMED arithmetic.
- The v7 queues refuse without a committed plan (fx_queue_aw_v7.sh:27, fx_queue_eb_v7.sh:27). CONFIRMED.
- factorial_analysis.py:14-24 (own / same_config) and :497-514 (`configs_for_draws`). CONFIRMED.
  - Addition: the list includes twin cells.
- **WRONG:** "EB's 10 v4 Instacart configurations have run more than 30 h (... no end line)" and "v4 Instacart (running)".
  - fx_resume_eb_2026-09-26.sh:2-4: finished 09-25 12:49 UTC; the queue stalled on a drive read error.
  - The same script (lines 7-10) already orders v6 (b) before v5 W "approved by the author on 2026-09-26, 07:50 JST" and holds v5 W and v6 (a) for the author.

**A1 rows: key values reproduced exactly from CAN**
- S01 (ladder raw 0.1174 / 0.8077, ts iso 0.7839 / 0.8195; deploy 0.7803 / 0.8184).
- S02 (validation 0.6416 / 0.6493 / 0.6603 / 0.7870 / 0.7343, c = 2).
- S03 (+0.01456 [0.01322, 0.01585]).
- S04 (0.6876 / 0.8064; 0.0357 / 0.7720).
- S06 (seeds values).
- S07 (0.176-0.229, n_draws 6).
- S08 (m64 -0.01063).
- S09 (0.01639-0.02424, R1).
- S10 (own-cap 0.0224 / 0.0220 / 0.0231 / 0.0239 / 0.0162; W c = 2 and twin c = 5 in 5 of 5).
- S11 (released-pair blocks: -0.00578, +0.00345; W0 saturation 0.0).
- S12 (0.00315-0.00423, R3; sd 0.000439).
- S13 (dep -0.00043 / -0.00233 / -0.00246; ts -0.00433 / -0.00685 / -0.00719).
- S16 (+0.00166; -0.00358).
- S18 (+0.00080 / +0.00207).
- S20 (0.8063).
- X01 (0.1335 / 0.8079; 0.7836 / 0.8216; validation c = 2 0.7847).
- X03 (0.0552 / 0.8222; 0.7876).
- X04 (0.01504-0.01762).
- X05 (-0.00329 / +0.00336).
- M01 (0.1116).
- I01 (0.0013 / 0.1307; 0.2271 / 0.2565).
- I02 (0.0692 / 0.0888 / 0.1127 / 0.1959 / 0.2225, c = 5).
- I03 (+0.0363).
- I04 (+0.0247 / +0.0262 / +0.0259).
- I05 (0.1309 / 0.0779 / 0.0628 / 0.0643).
- I06 (NUM:2426-2428).
- I08 (0.03903-0.03952).
- I09 (-0.0253, +0.0163; rare 0.1439 / 0.0557).
- H01 (metrics_summary.csv P@7 0.005070 / 0.004914 / 0.002633).
- H02 (0.1201 / 0.7759).
- P01 (20 / 8 / 27 of 55).

**A1 rows: dates and n_train from run_meta and EBL**
- Every stamp in rows S09, S12-S18, X01-X07, S05, S07, S19 and I06-I09 matches.

**A1 errors found**

| row | claim | correct fact | evidence |
|---|---|---|---|
| S11 | run_meta "09-17 16:08-16:19" | starts 16:05 | outputs_capsel_draws/unweighted: 16:05:50Z |
| S11, S12, X04, X05 | second-computation stamps | missing (not an error, a gap) | run2 18:36-19:03 (S11/S12); X04 run2 19:10-20:39; X05 run2 19:18 / 19:27 |
| H03 | "888k / full" | no full-data chains run_meta exists on either machine; only 2,340 / 22,100 / 887,836 | helper agent (all AW run_meta opened) |
| H01 | T = 100 | outputs_smoke_calib has n_estimators 60; train_models.py:79 default is 80 | helper agent; train_models.py:75-82 |
| M02 | "verifyB = second computation" (both datasets) | Instacart only | helper agent |
| M03 | seeds 43, 44 on the pod | also a scored CPU-pod rerun of seed 42 | instacart_mlp_seeds.json /seeds/42_cpu_pod and `_meta.inputs` instacart_mlp/cpu_pod_seed42/{w1,wr} |
| S13-S15 | locations | the N0 arms were first written into the **governed** directory `outputs_capsel_draws/unweighted_bfa0*` and later moved to outputs_capsel_extra; the move is recorded nowhere, and C37's "kept apart from the governed arrays" omits it | capsel_logs/n0_run1.log:125-863 ("wrote ...\outputs_capsel_draws\unweighted_bfa0...\predictions.npz"), same second as capsel_extra run_meta generated_at 07:31:17Z |

**A3, D1, D2 values**
- A3 #1-#26: the facts are CONFIRMED except #26 (see D2).
- D1.1: CONFIRMED.
  - Interaction dep per draw: LightGBM 0.0145-0.0226; XGBoost 0.0224-0.0262; Instacart 0.0335-0.0339.
  - W_cal - N_raw is negative in 30 of 30 draw x protocol cells.
  - Not printed: Table S-D prints calibrated W and N only (tab_capsel_body.tex columns).
  - make_fig_capsel.py:12-13 says the one-sided contrast "stays in Supp. Table S-D". **That is false**: no column carries it.
- D1.2: CONFIRMED.
  - W0 0.82355 / 0.82422 / 0.82441 / 0.82418.
  - W 0.65406 / 0.81184 / 0.82425 / 0.78133.
  - XGBoost W0 0.82356 / 0.82414.
  - Instacart W0 0.2818 / 0.2816 vs W 0.2271 / 0.2590.
  - Note: W at c = 5 (0.82425) equals W0, so the start matters only at small caps and uncapped.
- D1.3: CONFIRMED. Rare W 0.640 / 0.653 vs N 0.680 / 0.680; raw 0.7075 / 0.7256 vs 0.8273 / 0.8281.
- D1.4: CONFIRMED.
- D1.5: CONFIRMED.
  - Saturated sets: lgbm_default 4 (genbase, enron, corel5k, delicious); lgbm_strong 2; xgb 0; Corel16k 0 for all three.
  - mulan_twin_decision xgb: twin 5 / weighted 3 / within 3.
- D1.6: CONFIRMED (-0.00578, -0.00601, -0.00079).
- D1.7: CONFIRMED (santander_tail_utility.json /descriptive).
- D2: U2 CONFIRMED (sd 0.000439); U3-U5, U7-U10 CONFIRMED as trained and unscored. U1: the rationale is refuted, see the verdict table.

## 2. Runs the reconciliation still misses

1. **`IP/results/eda.json /timing_benchmark`** (AW; filed in A2 as "infrastructure").
   - What: a trained W/N LightGBM pair on 100 Instacart labels, n_train 131,209, `_meta.generated_at` 2026-09-07T09:12Z.
   - Scored: test MAP@7 on the benchmark labels W 0.0180 vs N 0.6717; saturation_test W 17.13% vs N 0.047%; parity checks; the `init_score_check` that S8:216 cites.
   - It is a pilot and subset of I01. It is used in the paper (S8:216; docs/ecir_plan.md:612). No A1 row.
   - Changes no decision.
2. **Instacart MLP seed 42 on the pod CPU**: `instacart_mlp_seeds.json /seeds/42_cpu_pod`, a scored second computation on another host. Not in M03.
3. **N0 arms first written into PREREG_v2's governed directory** (see the S13-S15 row above). This is a records gap that a replicator would hit (P). It fits into C37's correction (B11).
4. **Canonical keys nothing cites.** Every array folder named in any CAN `_meta.inputs` maps to an A1 row, except item 2 above and `instacart_ptopfreq.json`'s `features.npz` / `labels_topN.npz` inputs (inputs, not arms).
5. **Other machine (EBL).**
   - EB copies match A1's machine column.
   - EB holds files the listing does not name: `arxiv_v3_rederive/results` (87 files vs 29), `IP/results` (3 vs 1), `outputs_regen{,/N,/S,/W}` (+1 each).
   - These could not be opened from AW (helper agent). A check on EB is needed before "no EB-only arm" is final.
6. **Supplement paragraphs.** Every S8 and SUPP paragraph that reports a trained run maps to an A1 row (headings at S8:8-494, SUPP:312-320).
   - The T5b 20-label smoke test that S8:410 discloses as prior information lives in a scratchpad (section 7).
7. **Registered secondaries** that D1.1 omits: raw MAP@7 of both arms and the share at 1.0 per draw (PREREG_v2:62-63).
   - S8:372's label "Not registered (dated 2026-09-21)" for P@7, R@7, NDCG@7 and rare recall conflicts with PREREG_v2:62-63, which registers those four as direction-only secondaries.
   - C41 (k) (DEV:77) calls them values "which no registered rule reads". That holds for decisions, but PREREG_v2 registers their direction.

## 3. Keep, shrink, cancel

**C1, KEEP v4 XGBoost: AGREE.**
- Case for cancelling:
  - W's B60 cap (c = 2 on validation) is known.
  - R1 at c = 2 on 90% draws (0.0150-0.0176) makes the B60 default-start comparison predictable.
  - It costs 15-35 AW hours.
- Rebuttal:
  - B* up to 300 rounds and W0's own selection have never been measured on XGBoost.
  - The setting is one of the six in PREREG_v4 section 6's headline and verdict sentences.
  - Cancelling it after the four benchmark results were opened is exactly check (d)'s pattern.
- (c) It is not only a repeat on other rows: W0 is re-selected, and budgets above 60 trees are new.
- Minor: the XGBoost 300-round cost upper bound is about 58 min per full fit, not 50. `outputs_matched_pair_xgb/weighted_mds5` total_fit_sec is 695.7 s x 5.

**C2, KEEP bookmarks: AGREE.**
- Case for shrinking: about 40 of its 90 draw fits are unread, and its 6 x 24 threads (C52 (2)) slow the primary LightGBM draws.
- A mid-run switch of a round-robin split (fx_queue_aw_v5b.sh:28-34) risks the only R3-capable setting.
- The pause fallback is the right lever.

**C3, v5 Instacart W, KEEP (last): AGREE WITH CHANGES.**
- Case for cancelling:
  - No new estimand: R1 is near certain (full data +0.0294; three 90% draws +0.025 to +0.026 ts, 5x margin).
  - The author's rule says cancel.
- Rebuttal:
  - It is a registered primary cell (PREREG_v5:38-41).
  - It feeds Instacart's default-start verdict (C51 (2), C53).
  - Cancelling it now would need a deviation that edits registered print rules.
  - Run last, it costs EB idle time only.
- Fix the reason. C48 no longer puts the Instacart sentence in the abstract (C50, DEV:86). The abstract dependence is through C46 (4)'s budget sentence and the keep-weight sentence.
- Fix the timing: v4 finished 09-25 12:49 UTC, and 10 configurations took about 20 h, so 5 take about 10 h.
- (d) Cancelling would not look self-serving (the expected outcome supports the paper), but it would edit print rules mid-stream.

**C4, SHRINK v6 Santander LightGBM: AGREE WITH CHANGES.**
- (a) Every registered comparison survives.
  - Primary "own" and secondary "same_config" read only each weighted arm's selected cells and PREREG_v4's twin, which is trained at every cap (factorial_analysis.py:497-514).
  - C49 reads B* categories only.
  - PREREG_v6 6 (a) prints categories only.
- Case against the shrink:
  - It is a deviation to a plan filed one day earlier.
  - It saves 5-7 AW hours that the 10-02 cut-off does not need.
  - It runs through a path that is not tested (tests/test_factorial_analysis.py:494-537 covers only the full v6 analysis, not `--selection-only` with `--arms/--twin-arrays`).
  - Its selection step computes and logs PREREG_v4's Santander LightGBM twin selection (validation rows) before that setting is analysed.
- Keep the shrink only if:
  - a synthetic self-test of the v6 selection-only path, and of a full analysis on a root with draws at the selected cells only, passes;
  - the queue filters `configs_for_draws` to `fx_wh_*` / `fx_w0h_*`;
  - the deviation is committed before v6 trains **and** before any v4 Santander output is opened.
- Otherwise run as registered.

**C5, KEEP Instacart N0, first: AGREE WITH CHANGES.**
- Case for cancelling:
  - A margin-0 twin cannot reach its prior on rare labels in 60 uncapped trees (C5 (vi)).
  - The registered cell is uncapped, where the unweighted arm is at its worst: N 0.2565 uncapped vs 0.2979 at c = 5, while W0 is flat (0.2818 / 0.2816) (instacart_start_control*.json).
  - A W0 lead over N0 is therefore likely and would not isolate the weight.
- Rebuttal:
  - It is registered (PREREG_v6 2 (b)) and requested (PREREG_v6:20-22).
  - A twin lead would be informative, and it is cheap on an otherwise idle EB.
- Add the cap asymmetry to B8's sentence.
- Commit the order deviation before `fx_resume_eb_2026-09-26.sh` is launched.

**C6, CANCEL E3: AGREE.**
- Case for keeping: it is the only arm that addresses the panel's most frequent weakness outside Instacart.
- The cancel stands, for these reasons:
  - two P0 and ten P1 defects (v7_check/report.md:6-19);
  - the cap set was fixed after the Santander N0 values (:53, :112);
  - the W0 side is known on four settings (draft:14-16);
  - N0 carries its own start handicap (C41 (b)).
- (d) A never-committed draft cannot look like a cancelled registration, but it is visible in the records (C55_draft.md, v7_check). A one-line dated withdrawal note is advisable.
- Drop the "cap grid nearly degenerate" argument: it is unsupported (D2 row).

## 4. Section B: quotes and corrections

- Quoted exactly: B1, B2, B5, B6, B7, B8, B12, B13, B14, B16, B17, B18, B20, B21.
- Quoted with an ellipsis, faithful: B3, B4, B9, B19.
- **B11 is not exact**: it reorders DEV:73.
- Corrections true: B1, B3, B5, B6, B7, B11, B12, B13, B14, B16, B17, B19, B20, B21.
- B18: true except "once for ... the XGBoost control". XGBoost W0 was computed twice (`outputs_capsel_draws_xgb_run2/weighted_bfa0{,_mds2}`); only XGBoost N0 was computed once.
- B2: the correction is true, but the "FALSE" label contradicts its own "inexact".
- B4: not needed (see the verdict table).
- B8: true; extend it with the Instacart cap asymmetry.
- B9: fix the line reference (draft:68) and drop "FALSE" for "before any configuration ... trained", or apply the same reading to PREREG_v4 and v6.
- B10: already disclosed at MAIN:271. The same omission is in C52-C54.
- B15: keep the count correction. Scope MAIN:116's fix as a clarification, not as a falsehood.
- Missing B rows:
  - S8:372's "Not registered" label (section 2, item 7);
  - make_fig_capsel.py:12-13 (false comment);
  - C37's "kept apart from the governed arrays" omits the N0 move (n0_run1.log:125).

## 5. Trained but unscored

| asset | run_meta exists | never scored |
|---|---|---|
| S14 | yes (capsel_extra{,_run2}/unweighted_bfa0, 07:31 / 07:47Z) | yes |
| S15 | yes (10 run_meta) | yes |
| X07 | yes (09:40Z, intercepts = logit(pi_j)) | yes |
| X02 | yes (10 arms, 09-12 10:22-11:53Z) | yes. ecir_plan.md:99-100: the numbers after the colon belong to the base-margin pair. |
| S19 | yes (EBL 02:30 / 02:35Z) | yes; no mention in REPO or in capsel_run docs |
| S07 draws 3-5 calibrated | yes | yes; santander_odds_share_draws.json holds odds shares only |
| I05 ladders at T = 400/600 | yes | yes; tuned_curve holds raw only |

Evidence for "never scored": no CAN `_meta.inputs` and no non-factorial REPO file names any of these assets.
- Addition: eda.json's 100-label pair is trained **and** scored, and is missing from A1 (section 2).

## 6. Coverage (task 6)

- A2's counts reproduce exactly (AW 396 = 317 + 79 + 0, run_meta 278 = 273 + 5 + 0; EB 192 = 97 + 95 + 0, run_meta 81 = 71 + 10 + 0). All per-row cells match `coverage_A2.md`. Unmapped items: none.
- `inventory_aw_mech/inventory_eb.json` is a byte-identical, mislabelled copy of `inventory_aw.json` (aw_inventory.py still writes that name). coverage_A2.py read the correct EB file.
- 47 out-of-scope folders were sampled. The helper agent opened the list; the rows that decide verdicts I reopened: eda.json, instacart_w_witness/run_experiment.py:100-121, w_regime_generality/*.py, capsel_logs.
  - **Fails:** `instacart_product/results` is a trained W/N pair (section 2, item 1).
  - **Wording fails, conclusion holds** (these train models, but none has a class weight):
    - `instacart_w_witness` ("no model trained"): it trains an unweighted MLPClassifier (128, 64);
    - `w_regime_generality` ("reuses calibrator outputs"): it trains unweighted MLPs on synthetic data and four MULAN sets;
    - `mulan_fallback_check`: it retrains an unweighted MLP;
    - `arxiv_v{2,3}_rederive/results` ("duplicating the canonical files"): these are older subsets whose files differ in sha1;
    - `logs_ecir27`: it also holds the T5 and X03 training logs.
  - No hidden class-weight, start or step-budget arm was found in any legacy or out-of-scope folder.
  - Code-only weighted arms exist with no outputs: securities_real/train_models.py, hm_personalized_proxy, bank_marketing_tabular_baseline, and instacart_calibration `--is-unbalance`.
- Blind spots of the listings:
  - only files named `run_meta.json` are counted (`*.run_meta.json`, `model_meta.json` and result JSONs that record training are invisible);
  - the root is `experiments/` only, so `msc-thesis/_archive/experiments` is outside it (section 7).

## 7. Extended sweep (independent classification)

Sources: `extended/extended_sweep.json`, `extended/not_in_aw_experiments.json` and `extended/git_result_paths.md`, plus Git.
- A helper agent opened at least one run_meta per distinct configuration name.
- I reopened the (c) item and the full-size tooling runs myself.

**Counts reproduced.**
- 830 distinct not-in-AW contents; 278 run_meta under `msc-thesis/experiments`, equal to AWL.
- 701 in this session's scratchpad: synth 666, smoke_fx 16, smoke_fx_xgb 19.
- 53 whose hashes appear in `C:/dev/capsel-aw/data`; the same 70-file set sits in 22 other worktrees and 34 scratchpad mirrors.
- 76 elsewhere.
- Input defects:
  - the G: paths inside `not_in_aw_experiments.json` are mojibake (`extended_sweep.json` has them right);
  - `extended_sweep.py` runs `git log` with rename detection, so a deletion paired with a rename never shows as D;
  - three G: run_meta files are 0 bytes on the mount (their OneDrive "Lost and Found" copies are byte-equal to AW).

**Groups**

| group | n | class | evidence | A1 row if (b) |
|---|---|---|---|---|
| SP/849c0656/synth | 666 | (a) | `synth/arr_lead/fx_w_c2_h0/run_meta.json`: `"synthetic": true`, 5,000 / 10,000 rows, 12 labels, fit_sec 0.0; written by `mk_synth.py` through factorial_analysis.py's synthetic writer (no learner). The v7 synthetic check and the C52 thread check write no run_meta. | – |
| SP/849c0656/smoke_fx, smoke_fx_xgb | 16 + 19 | (a) | `synthetic.csv`, 3,000 rows, 4-5 labels, 20-120 trees, 2026-09-24 12:53 / 12:57Z | – |
| repo `data/` copies (capsel-aw and 22 other worktrees, table3 wt, 34 scratchpad mirrors, s0919, 06aefc83/mir, 4d91a960/mirror_*) | 53 (+ mirrors) | (b) | Line endings (CRLF vs LF), or `dataset` "instacart" vs "instacart_product"; 9 match EBL `generated_at` | S01-S08, X01, X03, I01, I02, I04, I06, I07, M01 |
| `C:/dev/regpop_inputs` (+ G: `eb_to_aw`) | 1 | (b) | weighted_bfa0_mds5, 2026-09-18T23:33:50Z, machine A | I09 |
| G: `transfer` | 32 | (b) | 30 byte-equal to AW; T5b = I06, eb_to_aw = I09. Every G: run_meta, including non-standard names in `eb_reports/capsel_2026-09-18`, matches an EBL row by `generated_at`. | I06-I09, S07, S19 |
| `msc-thesis/_archive/experiments` | 3 | (b), or out of scope | outputs_uq_real_full_presignfix (2026-05-17; the H02 source that `outputs_cal_extra_L24_lgbm_spw` names); its calibrator analysis; cikm_v3_xgboost_w_witness (XGBoost, **unweighted**, 1.53 M rows) | H02 |
| `msc-thesis/manuscript/figures`, OneDrive | 1 + 1 | outside scope / (b) | bank-marketing UQ figure; Drive conflict copy of AW M01 | M01 |
| SP/f3732514/tier0 | 8 | (a), tooling, but **5 are full-size trained arrays** | Checked myself (run_meta):<br>- `lgbm_smoke/weighted_bfa0_mds2_sub1` 15:27:52Z and `unweighted_mds2_sub1` 15:30:23Z: `max_rows` 300000 had no effect, n_train 7,424,681, so these are full draw-1 fits of the S12 and S09 configurations.<br>- `lgbm_anchor/weighted_sub0` 15:25Z (the S06 configuration).<br>- `lgbm_anchor2/{un,}weighted_mds2` 15:33 / 15:36Z (full data, the S09 reference).<br>All on 2026-09-17, minutes before the governed runs. The anchors are C33 (b)'s byte checks. The two draw-1 fits are named nowhere and read by no script. | duplicates of S06, S09, S12 configurations |
| SP/4d91a960 det_mlp, smoke_mlp, smoke_flush, smoke_e2_arrays, smoke_t5b, smoke_g1a_sat, smoke_g3a | 4 + 3 + 2 + 3 + 4 | (a) | ≤ 20,000 rows or ≤ 200 labels, 1-3 epochs. The Instacart 20-label, 60-tree smoke runs include smoke_t5b, the prior information S8:410 discloses. The g1a / g3a folders hold S01 run_meta beside cut-down arrays. | – |
| SP/a493f047 smoke_tuned(2), xgb_smoke(2) | 4 + 4 | (a) | Instacart 3 labels, 5-6 rounds (`unweighted_t2/t4/t6` are checkpoints of one run); Santander 400k rows, 3 labels | – |
| EB `C:\dev\capsel_scratch\ic_anchor` (not in the sweep) | 1 | (a) | Instacart weighted_mds5, 50 labels, byte-identical to I02's first 50 columns (eb_reports/capsel_2026-09-18/tier0_2026-09-18.md:27) | – |

**Class (c), reported in full**

- **C-1, CatBoost weighted arm and unweighted twin (thesis, 2026-05-25). Real, scored, absent from A1.**
  - Location: Git only, msc-thesis branch `origin/cikm-v4-extended-baselines`, commits ec6bb54 and dd45feb. Folder `experiments/cikm_v4_catboost_w_witness/outputs_smoke{,_W,_S}/run_meta.json`.
  - Dataset: Santander `train_ver2.csv`, max_rows 3,000,000, random split seed 42 (n_train 1,533,627 / val 353,913 / test 471,885), 24 labels.
  - Learner: CatBoost 1.2.10 (uv.lock at ec6bb54), Logloss, 50 iterations, lr 0.1, depth 6.
  - Arms: W `auto_class_weights=Balanced`, i.e. positives weighted n_neg/n_pos (generated 2026-05-25T03:20:25Z); N `auto_class_weights=None` (02:02:29Z). S is a 5-iteration unweighted probe.
  - No cap, no draws, one seed.
  - Scored inside the branch (`compare_summary.csv`, `calibrator_params.json`, `cikm_v4_extended/COMPARISON_smoke.md`); not in CAN; no arrays anywhere visible.
  - Start (not recorded; the trainer sets no `boost_from_average`):
    - W starts at its weighted prior under either CatBoost default. The balanced weighted prevalence is 1/2, so both the zero start and the weighted best constant give margin 0.
    - N starts at 0 if Logloss's default leaves boost_from_average off (the CatBoost documentation's default, not verified here), otherwise at logit(pi).
    - So C-1 is an earlier, unrecognised weighted-prior-start run on a third library, possibly a same-start pair.
- **C-2, borderline: MLP with a constant pos_weight.** Same branch, `cikm_v4_mlp_w_witness`; the value is not recorded, so it is not w = r. Outside the class-weight-r study.

**Git.**
- REPO: its only deletions are renames:
  - `results/*.json` to CAN in af21208;
  - `data/matched_pair/*` to `data/santander/outputs_matched_pair/*` in c95965d;
  - `data/santander_run_meta.json` (S20).
- No result path exists only on a branch.
- No path containing "factorial" was ever committed with contents that I opened (names only).
- msc-thesis: deletions are the 702d13e move to `_archive`. Branch-only folders: cikm_v3 (unweighted) and cikm_v4 (C-1, C-2).
- wtslip-anon-src: its 143 result paths are all in REPO. The other repositories are unrelated.

**Sweep leaks into sealed paths:** none. No sweep directory or run_meta path contains factorial, fx_results or fx_logs.
- `synth/sel_factorial.json` and `synth/fixed_factorial.json` are synthetic and were seen by name only.

**Does any (c) item change a decision or a B correction?**
- No KEEP, SHRINK or CANCEL changes.
- B1's correction should say "three earlier runs": the MULAN XGBoost cells at w = r, the thesis LightGBM `class_weight='balanced'` arm, and the thesis CatBoost `auto_class_weights=Balanced` arm (msc-thesis origin/cikm-v4-extended-baselines, dd45feb). Any sentence that presents the weighted-prior start as first seen in this project should carry that scope.
- The tier0 draw-1 fits of the S09 and S12 configurations belong in C33's record (P only). They are unscored, so they do not touch PREREG_v2 section 9.
