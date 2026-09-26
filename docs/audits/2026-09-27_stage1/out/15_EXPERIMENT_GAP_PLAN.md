# 15 Experiment gap plan (proposals only; nothing is run in Stage 1)

Stage 1 deliverable (Fable 5.1, integrator), 2026-09-26. Internal. Nothing here was derived from a sealed result. The experiment queues on both workstations continue untouched (author's instruction); training cut-offs 2026-10-01 12:00 (PREREG_v4) and 2026-10-02 12:00 (PREREG_v5/v6), local time of the author.

**Sources:** W1-08 Experiment and Statistics Auditor (`agents/w1_08_experiment_stats/STATS.md` Part 3, verbatim below), W1-11 Figure/Table Architect §3.4 (registered descriptive diagnostics, verbatim below), W1-06 Matrix B ("closable without training" column, `agents/w1_06_claim_evidence/CLAIMS.md`), the reconciled inventory (docs/audits/2026-09-26_inventory/) for the no-duplicate rule.

## Integrator summary
| class | item | target reject reason | needs | cost | registration |
|---|---|---|---|---|---|
| MUST (reporting only) | M1 print the two registered PREREG_v2 secondaries (calibration interaction; raw twin vs calibrated W in 30/30 cells) and fix the supplement's "not registered" label (S8:372) | unused registered evidence; falsifiable registration statement | none (values stored) | 0 compute | correction deviation (C58) |
| MUST (reporting only) | M2 print the per-draw capped slippage in the body (negative in 25/25 draw x cap cells on Santander LightGBM) with the Instacart c = 5 sign reversal disclosed | single-run mechanism claims while multi-draw evidence exists | none (values stored) | 0 compute | none (opened T2) |
| SHOULD | S1 supplement table re-running the categories at half and double the margins, with rare-positive counts and the spread over draws per setting | margin arbitrariness; "R3 rarely reachable" | analysis of stored factorial outputs after opening | hours | file BEFORE the first sealed output is opened (with C55) |
| SHOULD | S2 score-level slippage display from stored per-label ratios (Fig. 1 design C needs only opened canonical JSON; the factorial arms would need per-checkpoint predictions) | the central phenomenon is measured only in T3 single runs | no training; factorial part needs a registered descriptive diagnostic | hours | FIGURES §3.4: register before opening to count as registered; otherwise label exploratory |
| SHOULD (author decision) | S3 uncapped score-level slippage from the margin retrains S08/I07 and realized share at T = 300/600 from the S18 arrays (CLAIMS Matrix B) | float32 censoring of the uncapped measure | re-aggregation of stored arrays | hours | unregistered analysis of stored arrays: author approval, label T3/T4 |
| DO_NOT_RUN | Santander uncapped N0 and the 90% N0 draws (single runs; cannot change a registered verdict; would need registration first); realized-share curves (already plotted); seed variation (no subsampling, seeds change nothing); customer-clustered bootstrap (done); a second time window; more labels; head-tail utility frontier (a reranking baseline the author excluded); clamped XGBoost family; scoring the EB draw-0 pair | | | | |

No new training run qualifies as MUST. The start/weight confound on 6 of 7 settings cannot be removed before the deadline and must be limited in wording (E3 is cancelled; PREREG_v7 will not be registered).

Safe limiting sentences if nothing beyond M1/M2 is done: "Outside the registered analyses each capped pair and each full-data W0 lead is one run"; "In the factorial only Instacart has a twin started at the weighted arm's prior; elsewhere a lead from the weighted prior does not separate the weight from the start" (PREREG_v6 6 (e), registered, verbatim); "Score-level slippage is reported for the released full-data pairs; the factorial's registered comparisons are metric-level".

---

## W1-08 Part 3 (verbatim)

## Part 3. Additional experiments (proposals only; none is run in Stage 1)

Premises (verified):
- E3 is cancelled (v7_check/report.md; RECONCILED C6).
- Trained but never scored (RECONCILED.md:106-107, 111, 114, 119; D2 at :730-743; refutation_claude.md:252-262):
  - the uncapped Santander N0 (S14);
  - the five 90% N0 draws at c = 2 (S15);
  - the XGBoost "N0", whose start is the twin's (X06/X07);
  - the clamped XGBoost family (X02, superseded);
  - the workstation A (EB) draw-0 pair (S19);
  - the calibrated same-cap W vs N at c ≠ 2 in the draws (S10);
  - the calibrated scores of P4 draws 3-5.
- Refutation of the "predictable" argument: the uncapped N0 is not predictable, because the default-start twin drops 0.0097 uncapped (refutation_claude.md:32).
- Machines and cut-offs: AW (workstation B) is busy until about 10-01 and EB (workstation A) until about 10-02. Training cut-offs are 2026-10-01 12:00 JST (PREREG_v4:118) and 2026-10-02 12:00 JST (PREREG_v5:70, PREREG_v6:112). The paper is due 2026-10-05 23:59 AoE (PRECHECK.md:11).
- Timing basis (RECONCILED.md:594-598):
  - Santander 60-tree 90% draw: 120-125 s;
  - 600-tree full fit: 11-14 min;
  - XGBoost 60-round full fit: 7-10 min;
  - Instacart full-data 60-tree arm: 2.8-3.5 h.

| ID | Proposal | Reject reason it targets | Claim it serves | Can existing assets substitute? | Outcome-blind design | Registration / deviation | Time and compute | Paper if success / null / reverse | Safe limiting sentence if not run | Class |
|---|---|---|---|---|---|---|---|---|---|---|
| **M1** | Print PREREG_v2's registered secondaries and correct supp:694's label | Registration completeness (a reviewer checks the plan against the paper). "Calibrating only the weighted arm" rests on two single runs (main:202) | §5/§6: the calibrator lifts the twin too, so both arms must be calibrated | **Yes, fully.** Values in `run1_*.json` /draws/*/interaction and /one_sided_Wcal_minus_Nraw, and in `*_draw_secondary_metrics.json`: interaction +0.0145 to +0.0339 in every draw; W_cal - N_raw negative in 30 of 30 draw × protocol cells; P@7/R@7/NDCG@7/rare recall sign agreement 120 of 120 | Already registered (PREREG_v2:62-65) as direction-only | A correction record for supp:694's "Not registered" label (in the correction deviation the inventory already plans) | < 1 h of text; no compute | main:202's two single-run examples become "in every draw of the three registered settings (registered secondary, direction only)". No null or reverse case: the values are known | None acceptable: a registered item must be reported | **MUST (reporting only)** |
| **M2** | Put the per-draw capped slippage into the body | "Single runs behind the deciding differences" (the blind-review reasons recorded in C41 (n), deviations.md:77) | §3 capped slippage sign (main:130); Table 1 capped slippage row | **Yes, fully.** `run1_santander_lgbm_draw_slippage.json`: negative in 5 of 5 draws at each of the 5 caps. XGBoost c = 2: 5 of 5 negative. Instacart c = 5: 5 of 5 **positive**, against -0.002 on the full data | Fixed before T_a with no draw read (C42 (j); runbook 2c, `docs/ecir_capsel_analysis_runbook.md:173-200`) | None new (C43 (d) records it) | < 1 h of text; no compute | main:130: "negative in the full-data run and in each of five 90% training draws at every cap (LightGBM; XGBoost at c = 2)". Table 1 gains a clause on Instacart c = 5's sign. No null or reverse case | "Capped slippage values are single full-data runs; their intervals hold both models fixed." | **MUST (reporting only)** |
| **S1** | Margin sensitivity, rare-positive denominators and SD over draws, as supplement columns | "The margin's justification" (C41 (n)); the "three positives" attack; fixed-model versus training variation | Every category; the keep-weight verdict | Partly. Per-draw points and intervals are stored (factorial JSON sealed; PREREG_v2 opened). The factorial output already stores `n_rare_positives` and per-draw points; `sd_draws` is computed for PREREG_v2 | File **before any Santander, bookmarks or Instacart factorial output is opened**: (i) re-apply the unchanged `categorize()` at ε_MAP ∈ {0.0025, 0.005, 0.01} and ε_rare ∈ {0.01, 0.02, 0.04}, supplement only; decisions and every printed sentence stay at the registered margins. (ii) S-I adds the SD over draws and P_rare per setting. (iii) The same re-categorization of PREREG_v2 is labelled "chosen after the results" (its results are known: W0's R3 would fail at 0.0045) | A dated descriptive deviation (in the manner of C42 (h)/(j)). It changes no rule, sentence or category | 2-3 h of code in `scripts/make_factorial_display.py` with synthetic tests; zero training; no machine contention | The supplement prints whatever comes out. The body gains one clause: "categories are unchanged (or: change at ...) when the margins are halved or doubled (Supp.)". Stable → answers the attack. Unstable → an honest limitation beats a reviewer finding it | "The margins were fixed before the runs as decision resolutions; categories near a margin (for example, the start control's largest 90% bound, 0.0049) would change with it." | **SHOULD** (time-critical: before the first sealed output is opened) |
| **S2** (= b) | Score-level slippage display from stored predictions | Fig. 1 misread; the metric-level definition conflicts with the redesign's score-level central phenomenon (EVIDENCE_PACK A3) | "A class weight's promised shift need not equal the realized shift" (the existence claim) | **Minimal version: yes, with no array read.** The per-label median score-level slippage is ln w_j·(1 - r_j), from the stored `ratio_per_label` in `artifacts/results/canonical/twin_realized_shift.json` (11 capped settings) and ln w_j from the capsweep files. The per-cell distribution needs arrays: capped settings from probabilities (no saturation under caps); uncapped from stored margins (S08: a separate Santander run, supp:385; I07: Instacart margins whose probability files are byte-identical to the released pair, supp:698) | The statistic is fixed in advance: the per-label quantiles (10/25/50/75/90) over test cells of ln w_j - (f^W - f^N), saturated cells flagged. Arrays pinned by hash. Record beforehand what is already known (the realized-share medians, the saturation shares, the maximum margin) | A dated descriptive record before computing (in the manner of C42 (h)) | Minimal version: 1 h, zero compute. Full version: 2-4 h of code (reusing `code/twin_shift.py` pair_ratio), minutes of compute for Santander (AW, reading only). The Instacart margins are on EB only (about 2 GB per arm): after about 10-02 or by drive copy | Success: Fig. 1/2 show slippage in nats per label (uncapped overshoot, capped shortfall), which matches the score-level definition. If cells concentrate slippage at the representation limit, the text says so. There is no null (descriptive) | "Score-level slippage is summarized per label by the median realized share of ln w_j (Fig. 2); its spread over cells is not reported." | **SHOULD** (stored predictions only; conditional on the Theory Auditor adopting the score-level definition; if adopted, at least the minimal version is needed) |
| D1 (= a) | Score the uncapped Santander N0 (S14) under a registered reading | The start/weight confound; the uncapped W0 lead in Table 1 | main:155's uncapped W0 lead | No: never scored, and not predictable (refutation_claude.md:32) | Plan before scoring: N0 - W0 under both protocols, customer bootstrap, reported whatever it shows. Readings: N0 ahead beyond ε means "the uncapped W0 lead does not survive a same-start twin"; within ε means "not separable from the start"; W0 ahead means "expected from N0's own start handicap (C41 (b); RECONCILED B8): uninformative" | A new dated plan, filed after four benchmark results were opened, and it must say so | Under 1 h on AW plus about 10 lines of code (RECONCILED.md:734) | Twin ahead: Table 1's uncapped W0 lead is withdrawn. Within ε: one clause. W0 ahead: uninformative by construction. **Only one of three outcomes is informative, it is a single run, and it cannot change a registered verdict** | "The uncapped W0 lead is one run against an uncapped twin, which trails the capped twins by more than that lead; a twin started at W0's point was trained uncapped but not scored." | **DO_NOT_RUN** |
| D2 | Score the five 90% N0 draws at c = 2 (S15) | Same confound | Start control | No | as D1 | New plan | 1-2 AW hours (RECONCILED.md:735) | At c = 2, W0 against N is already R3 in the draws. A W0 lead over N0 is expected (start handicap) | "N0 draws were trained and not scored; the full-data N0 values are in Supp. S8." | **DO_NOT_RUN** |
| D3 (= c) | Per-label realized share against ln w_j from existing checkpoints | Theorem 1(b) (step-budget bound) looks modest | Diagnostic axis | **Largely yes.** `fig2_mechanism_ecir.pdf` (the main:176-181 fallback) already plots per-label realized share against ln w_j with the Tηc line for W and W0 at c = 2; Supp. Fig. S1 does the uncapped case. The factorial checkpoints are **sealed** and not usable | Only a released-array extension (T = 300/600 at c = 2, S18) would be new | A dated descriptive record | Hours of code, minutes of compute; no page room in the body | A supplement panel at most | "Figure 2 and Supp. Fig. S1 show the realized share per label against ln w_j." | **DO_NOT_RUN** (supplement-only option) |
| D4 (= d) | Seed / training-variability estimate on one small setting (needs training) | "Single runs" | All single-run statements | **Yes.** LightGBM without subsampling is deterministic given the rows (C52 (3)), so a seed changes nothing. Training variation is already measured by row draws (PREREG_v2, P4, the factorial). Machine variation is documented (C33 (b), C34) | – | – | New training on busy machines | Would duplicate the draws | "The boosters use no subsampling, so a seed changes nothing; training variation is measured by row draws (five per setting), and differences between machines by the retrains reported in Supp. S7-S8." | **DO_NOT_RUN** |
| D5 (= e) | Customer-cluster bootstrap for the twin-minus-weighted intervals | Clustered test rows | Every interval | **Yes, done.** Registered analyses cluster by customer (PREREG_v2:71; PREREG_v4:61); the full-data W0 contrasts use the same `compare()` (`code/capsel_extra.py:121-129`); the capped twins were redone by customer (supp:625-640; 24 of 24 verdicts kept) | – | – | – | – | – | **DO_NOT_RUN** (exists) |
| D6 (= f) | A second period / time window | "Draws are row subsamples of one period" (main:269; panel weakness (c), FABLE_BRIEF.md:49) | External validity of PREREG_v2 R1 and the W0 readings | No | A registered plan before training: shift the split back by k months; W, N and W0 at c = 2 and uncapped; report N - W and N - W0 | A new plan | A new feature/split build (effort unknown), at least 6 full fits, analysis, and page space. Machines free only after 10-01/02 | Same direction: the Limitations soften. Reverse: a new limitation. Either way it is **one more single run** | "The draws are row subsamples of one period; a second time window was not run." | **DO_NOT_RUN** |
| D7 (= g) | More labels at scale | Scale (FABLE_BRIEF.md:49) | Scope | No | – | – | An Instacart-size arm takes 2.8-3.5 h; larger label sets are infeasible before 10-05 on the free machine time | – | main:267 already states the scope | **DO_NOT_RUN** |
| D8 (= h) | Head-tail utility frontier from stored predictions (exploratory) | "Does the weight buy tail utility?" | Keep-weight decision | **Partly.** Registered G3a (PREREG_v1 §4) already compared the twin reranked by α ln w_j with the calibrated W (α* = 0, indeterminate; supp:770), and `santander_tail_utility.json` holds its frontier. A new c = 2 frontier on rare-tercile recall would be a reranking (logit-adjustment) baseline, which the author excluded ("no new competing-method baselines", EVIDENCE_PACK A4.8) | – | – | Hours; no page room | T4 at best | "A registered tail-utility test (G3a) is indeterminate; reranking frontiers are not otherwise explored." | **DO_NOT_RUN** |
| D9 | Score the clamped XGBoost family (X02) | – | – | Superseded implementation (`train_matched_pair_xgb.py:225-227`) | – | – | – | – | – | **DO_NOT_RUN** |
| D10 | Score the EB draw-0 pair (S19) | Machine sensitivity | – | The full-data released-versus-retrained comparison at c = 2 already shows it (supp:600) | An array-hash check against AW computes no metric (optional, for the records only) | Record only (RECONCILED B13) | Minutes | – | – | **DO_NOT_RUN** (hash check optional) |
| D11 | Verify the "83%" ordering by counting stored rankings | A reviewer asks whether it was observed | main:183 | The theorem guarantees it under its conditions | – | – | – | – | The (g) rewording of Part 2.3 | **DO_NOT_RUN** (reword instead) |

Registered runs in progress: no change is proposed. v6 (b) Instacart N0 must be read with both of these asymmetries:
- the start handicap (RECONCILED B8);
- the cap asymmetry: the uncapped twin loses 0.041 against c = 5, while W0 does not move (refutation_claude.md:29).

Otherwise a W0 lead over N0 (scenario S-E's complement) would be over-read.

**Summary.**
- MUST: M1 and M2, both reporting of results that are already computed, with zero compute.
- SHOULD: S1 (before any sealed output is opened) and S2 (stored predictions only).
- DO_NOT_RUN: everything that needs training, every unregistered scoring of the N0 assets, and every duplicate.

The start/weight confound on 6 of 7 settings cannot be removed honestly before the deadline. It must be limited in wording (PREREG_v6 6 (e)'s registered sentence plus RECONCILED B8's asymmetry sentence).

---


---

## W1-11 §3.4 Optional registered descriptive diagnostics (verbatim)

### 3.4 Optional, author decision: registered descriptive diagnostics for the factorial arms

- **Why.** Without it, the body links diagnosis (T3 full-data runs) to decision (T1 factorial) only across tiers and
  across configurations (60-tree released pairs against arms tuned on their own).
- **What.** Before any opening, file a dated clause, for example inside C55 or a new deviation: "for every factorial
  arm at its selected B60/B* checkpoint and each draw, the median over labels of the arm-minus-same-configuration-twin
  logit shift over ln w_j and the share of test scores at 1.0, computed by `code/twin_shift.py` from the stored
  predictions; descriptive; enters no rule; printed in Supp. Table S-F".
- **What exists for it.** The same-configuration twin is PREREG_v4's registered secondary comparison
  (PREREG_v4_factorial.md:73); the predictions are stored per checkpoint (PREREG_v4_factorial.md:45-46).
- **Costs and risks.** Code and tests on the mocks, author approval, and one more deviation in an already crowded log.
  Recommendation: decide it together with C55. If filed, print the values in the supplement, not in the body table:
  the width is not there.

---

