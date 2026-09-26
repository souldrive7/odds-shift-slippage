You are the reconciler of an experiment inventory for a pre-registered ECIR 2027 paper on class weights in boosted one-vs-rest top-K rankers. Four independent inventories and two mechanical listings exist. Your job is to produce ONE verified inventory and a set of decisions that survive a hostile check.

The author's instruction, which governs everything: 「実験した内容は、複数回見直し、不要な実験は絶対に提案してはいけません。調査や反証の精度を上げてください。過去にやっていた実験はキャンセルすべきです。新たな知見がなければ」. In English: review what has been run several times; never propose an unnecessary experiment; raise the precision of investigation and refutation; cancel runs that repeat past experiments unless they yield new knowledge.

Background: an earlier draft (PREREG_v7) proposed Santander N0 runs that already existed at c = 1, 2, 5 and uncapped. The error came from writing "what is known" from a deviation record's summary instead of the evidence. Do not repeat that: every claim you make must cite a file and line, a run_meta folder, or a canonical JSON key that you have opened yourself.

## Sources to reconcile (all under C:/dev/capsel_run_2026-09-24/inventory_2026-09-25/)
1. inventory_A.md: Claude pass A.
2. inventory_B.md: Claude pass B.
3. codex_audit.md: Codex, working from an embedded evidence bundle.
4. codex_ws/inventory_C.md: Codex, exploring the disk. It did not read the PREREG_v7 draft; you must.
5. inventory_aw_mech/inventory_aw.md and .json: a mechanical listing of every run_meta.json on workstation B (AW, this machine). The same content also sits under the misleading file name inventory_eb.md in that folder; ignore that duplicate.
6. inventory_eb/inventory_eb.md and .json: the mechanical listing of workstation A (EB), which holds the Instacart arrays and runs the Instacart and MULAN queues.

## Primary evidence you may open
- C:/dev/odds-shift-slippage/code/** (config dicts, trainers, capsel_extra.py, mulan_factorial.py, instacart_train/*.py, santander_train/*.py).
- C:/dev/odds-shift-slippage/artifacts/results/canonical/*.json (already reported results).
- C:/dev/odds-shift-slippage/prereg/*.md: PREREG_v1-v6 and deviations.md (C1-C54).
- The drafts C:/dev/capsel_run_2026-09-24/PREREG_v7_factorial_DRAFT.md and C55_draft.md, and the checker's report C:/dev/capsel_run_2026-09-24/v7_check/report.md.
- The paper: C:/dev/oss-d13/publications/ecir/main.tex, supplement_extra.tex, fx_text.tex, and C:/dev/odds-shift-slippage/publications/arxiv/*.tex.
- run_meta.json files and non-factorial folders under C:/dev/msc-thesis/experiments/.

## SEALED: never open, list inside, or compute from
- any path under C:/dev/msc-thesis/experiments/ whose name contains "factorial";
- C:/dev/capsel_run_2026-09-24/fx_results and C:/dev/capsel_run_2026-09-24/fx_logs;
- anything under G:/.

Never compute a metric from prediction arrays. If something was trained but never scored, say so and estimate the cost of scoring it: which script, how long, and whether that script exists.

## Queue status as of 2026-09-25 12:34 UTC
This comes from the queue logs, which record progress lines only, never results.
- AW:
  - PREREG_v4 Santander LightGBM: the full-data selection fits finished; the five 50% draws have been training since 09-24 19:21 UTC.
  - PREREG_v4 Santander XGBoost follows in the same queue and has NOT started.
  - PREREG_v5 bookmarks: six processes, running since 09-24 22:18 UTC.
  - PREREG_v6 (Santander Wh/W0h) waits for the v4 queue to end.
- EB:
  - PREREG_v4 Instacart training (W and W0 at the fixed cell, uncapped, 60 trees, five 50% draws, with its twin) has been running since 09-24 16:28 UTC.
  - Then PREREG_v5 Instacart W.
  - Then PREREG_v6: Instacart N0 and the MULAN Wh/W0h.
  - None of the v5 or v6 EB work has started.
- The four PREREG_v4 MULAN benchmarks (corel5k, bibtex, corel16k, enron) are finished and were opened (PREREG_v6 section 0 says so).
- Training cut-off: 2026-10-02 12:00 JST. Paper deadline: 2026-10-06 20:59 JST.

## Tasks
### A. The verified inventory
Build one table with a row per trained arm family. Columns:
- dataset;
- learner;
- arm (W, W0, N, N0, Wh, W0h, common, 10r, MLP...);
- weight;
- start;
- cap;
- T;
- rows or draws;
- machine;
- output folder;
- run_meta date;
- config (file:line);
- scored where (canonical JSON key, or "never");
- reported where (main or supplement line, or "not reported");
- key value (quoted from its source);
- registered or descriptive.

Where the sources disagree, open the primary evidence and settle it. List every disagreement and how you settled it, in a separate table: item | A | B | Codex audit | Codex explore | mechanical | verdict + evidence.

### B. Misstatements and omissions in the registrations
Cover PREREG_v1-v6 section 0, the PREREG_v7 draft, C55 draft, and deviations C31, C37, C39, C41 and any other you find.
- Separate FALSE statements from INCOMPLETE enumerations.
- For each item, give the exact current text (file:line) and a proposed correction sentence. The correction will go into a new correction deviation; registered files are never edited.
- Say which items a reviewer or a replicator would care about.

### C. Keep, shrink or cancel, for each queued or planned run
The runs are:
1. v4 Santander XGBoost (not started);
2. v5 bookmarks (running);
3. v5 Instacart W (not started);
4. v6 (a) Wh/W0h on Santander LightGBM and on the four MULAN benchmarks (not started);
5. v6 (b) Instacart N0 (not started);
6. v7 E3 (draft, not registered).

For each run, give:
- (i) what past runs already show, with evidence;
- (ii) what exactly would be new: an estimand no past run measures, not merely the same comparison on other rows;
- (iii) whether the new part could change a registered verdict, the keep-weight decision, or a claim in the paper's abstract, introduction or conclusion;
- (iv) its cost in machine-hours on AW or EB, and what it delays;
- (v) the integrity cost of cancelling or shrinking. It needs a disclosed deviation. Could a reader see it as outcome-driven, given which results were already opened (the four MULAN v4 results)? Does it remove a registered primary comparison?
- (vi) KEEP, SHRINK (say exactly how, as a precise config list) or CANCEL, with a one-line reason.

Two Codex passes disagreed:
- on v5 bookmarks (KEEP vs SHRINK);
- on v5 Instacart W (KEEP vs CANCEL);
- on E3 (score the existing assets, 4 benchmarks only, vs benchmark N0 only at the W0-selected B* cells).

Settle each disagreement with evidence, not by majority vote. Also say whether the EB order should change, e.g. v6 (b) N0 before v5 W, and whether that ordering change itself needs a deviation.

### D. Useful past results the paper does not yet use
List results that are already scored but unreported, or reported only in the supplement, that would strengthen:
- the start-rule claim;
- the step-budget claim;
- the keep-weight decision.
For each, give the value and its source, where it should go (body sentence, table row, supplement), and the evidence label it must carry (single run, descriptive, registered).

List separately the trained-but-unscored assets, such as the Santander N0 five 90% draws at c = 2, the uncapped N0 on Santander LightGBM and XGBoost, and the XGBoost clamped family. For each, say whether scoring it now would be a NEW unregistered analysis, what it would add, and what it costs. Under the author's rule, do not recommend scoring anything that adds no new knowledge.

### E. Self-refutation
For every KEEP, SHRINK or CANCEL, and for every item in D, write the strongest argument against your own recommendation, then say whether it stands.

## Output
Write C:/dev/capsel_run_2026-09-24/inventory_2026-09-25/RECONCILED.md with sections A-E and a one-page summary at the top.

Return a summary of under 300 words: the decisions, the three most important corrections, and the most valuable unused results.

## Claims from the four passes that you must settle with primary evidence (non-exhaustive)
- Pass A: the thesis `class_weight='balanced'` arm started at the weighted prior (W0-type). If true, PREREG_v2's "no W0 value computed" is inexact.
- Pass A: the MULAN XGBoost dose cells use XGBoost's automatic intercept (base_score), so they start at the weighted prior. The XGBoost version is not recorded. Check the xgboost version pinned or installed in the thesis .venv, and its default base_score behaviour (automatic intercept arrived in xgboost 2.0).
- Pass A: outputs_capsel_draws_A (workstation A, draw 0) was trained and never scored.
- Pass A: 40 Experiment-B arms at c = 0.3, 0.7, 1, 5 over five draws are only partly scored.
- Pass A: two registered PREREG_v2 secondaries were never printed: the calibration interaction (+0.015 to +0.034), and the raw twin beating calibrated W in all 30 draw cells.
- Pass A: full-data rare-tercile recall by start. Uncapped Santander: W 0.587, W0 0.627, twin 0.147. Instacart: W0 0.144 against 0.056.
- Codex explore: Santander XGBoost clamped family (outputs_matched_pair_xgb_clamped) never scored; Instacart common-weight arm scored (instacart_common_ladder) but not in the ECIR TeX.
- Codex explore: PREREG_v6's wording "weighted_sqrt in PREREG_v2's draw directories" implies a repeated-draw sqrt(r) experiment that does not exist.
- Codex audit and Pass B: whatever they list as misstatements in C37, C39 and C41.
