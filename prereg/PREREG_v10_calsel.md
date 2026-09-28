# PREREG_v10_calsel

Plain-text registration of two sensitivity analyses of PREREG_v4 and v5, filed after their results had been read and
before any quantity listed here has been computed. No model is trained. The code that computes them was committed
first (factorial_calsel.py, commit d4ac561; the fill script make_calsel_display.py, commit dd4a844); this
file's commit precedes the first run.

```text
PREREG_v10_calsel - Calibrated selection (E2) and an inference-time adjustment of the calibrated twin (I1)
Filed: 2026-09-28 (JST), after openings 1 and 2 (every main-weight result of PREREG_v4 and v5 read) and before
opening 3 (the Santander milder weight), before any quantity below was computed.

0. What was known at filing (disclosed in full)
(i)   Everything PREREG_v4, v5, v6, v8 and v9 section 0 list, and deviations C45-C70.
(ii)  Every registered result of the main weight: the categories of W and W0 against the own-tuned twin at B60 and
      B* in the seven tuned settings and at Instacart's fixed cell, and the keep-weight verdicts (the twin kept from
      the default start in every setting; from the weighted prior the weight kept on bibtex and Instacart, the twin
      elsewhere); the per-draw test scores at the registered cells; every arm's raw validation MAP@7 at every cap
      and checkpoint of the full-data fits (stored in the analysis files). No calibrated validation score of any
      cell, and no test score of any factorial cell other than the registered ones, has been computed.
(iii) The motive, from single full-data runs (Supp. Table S22, not registered): on Santander at c = 5 (60 trees) the
      calibrated default-start arm is within 0.002 MAP@7 of its same-cap twin for both learners (test-split
      protocol), while raw it trails by about 0.1; the registered replication's raw rule chose c = 2 there. The
      Area Chair assessment of 2026-09-28 named the raw-validation selection as the main fairness concern. The
      outcome of E2 is not predicted in either direction.
(iv)  I1: no inference-time adjustment of a calibrated twin has been scored on any setting. Known: the raw shifted
      twin (the twin's raw logits plus ln w_j, alpha = 1 without calibration) on the released single runs (the
      promise's predicted cost, Section 3), and R-POP (subtracting ln w_j from a weighted arm moves its lists toward
      prevalent labels). The supplement lists "the calibrated twin with inference-time prior reweighting" among the
      registered extensions (planned, not run).
(v)   Santander XGBoost trained its draws at its registered selections only (the XGBoost queue's --selection-only
      route); every other setting stored every cap, checkpoint and draw.

1. Questions
Q8 (E2) Selected on a calibrated rather than the raw validation MAP@7, which weighted configurations does the
   registered keep-weight rule keep against the own-tuned twin, per setting and start?
Q9 (I1) Does the calibrated twin moved by alpha * ln w_j at serving (no training) beat the twin under the registered
   rule, per setting?

2. Settings and arrays (the main weight only: arms W, W0 and the twin N)
The four MULAN benchmarks (PREREG_v4; workstation A, outputs/<dataset>), bookmarks (PREREG_v5; workstation B,
outputs_v5/bookmarks), Santander LightGBM (PREREG_v4; workstation B, outputs_factorial_lgbm; customer clusters) and
Santander XGBoost (PREREG_v4; workstation B, outputs_factorial_xgb, checkpoints 60-300; customer clusters). Not
re-analysed: Instacart (a fixed cell, no selection) and the milder weight (PREREG_v6).

3. The validation split (E2 and I1)
One split per setting: np.random.default_rng(1010).permutation of the validation rows; the first half fits the
calibrator, the second half selects. Rows, not customers (Santander stores customer ids for test rows only).

4. E2
Per arm (W, W0, N), on the full-data fits: per-label isotonic regression with the prior fallback fitted on the
calibration half, MAP@7 of the calibrated scores on the selection half; B60 (the cap at 60 trees) and B* (cap and
trees) chosen by factorial_analysis.select (maximum; ties to fewer trees, then the smaller cap). After the
selection the registered analysis runs unchanged (factorial_analysis._score): the five draws at the selected cells,
the deployment protocol (calibration fitted on the whole validation period), the paired cluster bootstrap, the
categories R1-R5 of capsel_draws.categorize, the margins 0.005 MAP@7 and 0.02 rare-tercile recall@7, and C49's
keep-weight rule at B*, own twin (kept: one utility R2 and the other R2 or R3; undecided: either utility in fewer
than three draws; otherwise the twin). A selected cell without trained draws (possible on Santander XGBoost) makes
that comparison incomplete by this rule; its full-data reference is still reported.

5. I1
The twin at its registered B* cell. Its calibrated probabilities (deployment protocol) become the scores
logit(q_ij) + alpha * ln w_j, ln w_j = ln((n_train - n_pos,j) / n_pos,j) from the prior meta (n_pos clipped to
[1, n_train - 1]). alpha is chosen once per setting from {0, 0.1, 0.25, 0.5, 0.75, 1} on the split of section 3
(calibrator fitted on the calibration half, the twin's full-data cell): among the alphas whose selection-half MAP@7
is at least that of alpha = 0 minus 0.005, the one with the largest selection-half rare-tercile recall@7; ties to
the smaller alpha. In every draw the adjusted twin plays the weighted arm against the twin (Delta = twin minus
adjusted twin) with the categories, margins and keep-weight rule of section 4. alpha = 0 makes the two identical,
and the twin is then kept.

6. Sentences and where they print (label: "a sensitivity analysis registered after the results (PREREG_v10)";
   it changes no registered category, verdict or sentence)
(a) E2, in C49's form over the seven tuned settings, with C46's group names: "Re-selected on calibrated validation
    MAP@7, the rule keeps the weight from the default start {in no setting | on S} and from its weighted prior
    {in no setting | on S}{, and it is undecided on U}." Supp. S8 prints it with the label, a table (per setting
    and start: the registered and the calibrated B* cells, both categories at B*, the keep verdict) and the per-draw
    differences. The Introduction's paragraph on the three configuration choices prints it, labelled, in its
    selection clause in place of that clause's single-run example (Santander at c = 5).
(b) I1: "Adding alpha ln w_j to the calibrated twin's logits at serving (alpha chosen on validation), the rule keeps
    the adjusted twin over the twin {in no setting | on S}{, and it is undecided on U}." Supp. S8 prints it with
    the label, the chosen alphas and the categories; in the body the Limitations' sentence on the registered
    extensions adds a pointer to it without outcome words.
(c) Supp. Table S-E (the evidence map) adds one row each for E2 and I1, class F (chosen and registered after the
    results).
(d) The fill script (scripts/make_calsel_display.py, commit dd4a844) was committed, tested on synthetic
    outputs, before this plan; no output of this plan existed then.

7. Relation to the earlier registrations
PREREG_v4-v6, v8, v9 and deviations C45-C70 stand. The registered selection, categories, keep-weight verdicts and
every registered sentence, the abstract's included, are unchanged; E2 and I1 are reported beside them and never in
their place.

8. Execution
Workstation A: the four benchmarks, from a clone at this plan's commit (branch e2code on the development remote),
writing calsel_<dataset>.json to a new transfer folder (eb_results/calsel), not the sealed factorial folder.
Workstation B: bookmarks, Santander LightGBM and Santander XGBoost, after opening 3 has landed (the queue, its
waiter and their outputs are not touched before that), writing to a new folder next to the factorial's log folder.
Each run appends its invocation to factorial_invocations.log (lines beginning "calsel"). Outputs are read when the
fill script of 6 (d) is committed; no opening record. Expected duration (an estimate, not a rule): under an hour
per benchmark, one to three hours per Santander learner. Cut-off: 2026-10-02 12:00 JST; a setting not computed by
then is reported as not computed.
```
