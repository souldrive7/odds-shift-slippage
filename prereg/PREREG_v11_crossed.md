# PREREG_v11_crossed

Plain-text plan of an extension of PREREG_v4, v5, v8 and v9, filed on 2026-09-29 (JST) after every registered result
had been read and after the submission of the paper (version B3.2), and before any configuration listed here has been
trained or any quantity listed here has been computed. It is self-registered in this repository, not filed with a
third-party registry, and it is a post-result extension: nothing here is confirmatory, and no registered verdict is
replaced by it. The code that trains and analyses it was committed first; this file's commit precedes the first
training run.

```text
PREREG_v11_crossed - The same-start twin tuned like every other arm (five settings), and Instacart's capped cell
Filed: 2026-09-29 (JST), after every opening of PREREG_v4-v10 and after the paper was submitted, before any
configuration below was trained and before any quantity below was computed.

0. What was known at filing (disclosed in full)
(i)   Everything PREREG_v4, v5, v6, v8, v9 and v10 section 0 list, deviations C1-C71, and every registered result
      (the categories, verdicts and per-draw scores printed in the submitted paper and its supplement).
(ii)  The motive: the paper's Limitations say that the design does not separate the weight from its start and tuning
      and that a crossed weight x start design with every arm tuned was not run. W, W0 and the twin N are each tuned
      on PREREG_v4's grid (caps 0.3, 0.7, 1, 2, 5, uncapped; 60 to 600 trees in steps of 60; B60 and B* on raw
      validation MAP@7 of the full-data fits); N0 (no weight, started at margin 0, W0's start for w_j = n_-/n_+) was
      only placed at W0's registered cells (PREREG_v8, v9), never selected by the rule. On bibtex W0's kept cell has no
      twin started at the same point (PREREG_v8 placed N0 at cap 2). The simulated reviews of 2026-09-28/29 named the
      untuned N0 and Instacart's uncapped twin as the main identification objections.
(iii) Known N0 values: PREREG_v8 (the four benchmarks, at W0's cells or cap 2, h0..h4) and PREREG_v9 (Santander
      LightGBM at cap 5 / 60 trees and uncapped / 600 trees, h0..h4), with their categories against W0; the
      unregistered full-data single runs of C37/C58 (3) on Santander at caps 1, 2, 5 and 60 trees (N0 minus W0
      -0.0004, -0.0023, -0.0025; N0 minus N -0.0008, -0.0058, -0.0060, deployment protocol). No N0 full-data fit
      exists on PREREG_v4's grid, so N0's selection is not known; its test scores at any cell other than the PREREG_v8
      and v9 cells are not known. The Santander N0 is expected near W0 at its own cells; the benchmarks' outcome is not
      predicted in either direction.
(iv)  Instacart, known: the registered uncapped cell (W0, W, N, N0 at 60 trees on h0..h4) and its categories; the
      full-data single runs at cap 5 (calibrated MAP@7: twin 0.298, W0 0.282; uncapped twin 0.257, W0 0.282), which
      put the twin ahead of W0 at cap 5; PREREG_v2's five 90% draws at cap 5 for the weighted and unweighted arms from
      the default start (the twin ahead, R1). No 50% draw has been trained at cap 5 for any arm.
(v)   Nothing on Santander XGBoost or bookmarks (no trainer for an XGBoost twin started at margin 0; bookmarks has no
      N0). They stay outside this plan.
(vi)  Mechanism noted before filing (PREREG_v8 0 (vii)): below a cap of 2 a label's first unweighted tree from margin 0
      can be constant, so that label restarts from its prior rather than from margin 0. This plan keeps those cells in
      N0's grid (the same grid as every other arm) and records per label whether the first tree was constant.

1. Questions
Q8  With every arm tuned by the same rule on the same grid, does the weight lead, match or trail the unweighted arm
    started at the same point, per setting, budget and utility? (W0 against the tuned N0, "N0*".)
Q9  With both unweighted arms tuned, does the start alone move the unweighted booster? (N0* against N.)
Q10 On Instacart, with both arms capped at 5, does W0 still lead the twin? (W0_c5 against N_c5.)

2. Settings, arms, cells, draws
(a) Santander LightGBM and the four PREREG_v4 benchmarks (corel5k, bibtex, corel16k, enron), LightGBM.
    Arm N0: no weight, boost_from_average = False (initial score 0), everything else exactly as PREREG_v4's twin N at
    the same cell (trainer, features, rows, split, draws h0..h4, 600 trees, learning rate 0.05, 31 leaves,
    checkpoints every 60 trees, seed 42, bagging off). Configurations: fx_n0_c{0.3,0.7,1,2,5,inf}_{full,h0..h4}.
    Santander: the 26 configurations PREREG_v9 did not run (its ten cells, caps 5 and uncapped on h0..h4, are reused;
    the pilot of section 8 checks one of them byte for byte). Benchmarks: all 36 per dataset, written under a new root;
    the PREREG_v8 cells are recomputed there and must equal PREREG_v8's predictions byte for byte (deterministic fits).
(b) Instacart: fx_n_c5_h{0..4} (the twin, default start) and fx_w0_c5_h{0..4} (W0, started at its weighted prior), cap 5
    (max_delta_step 5, the cap PREREG_v2 selected for the weighted arm on validation), 60 trees, the registered
    features, rows and draws; no selection. W and N0 at cap 5 are not run.
(c) Code: code/santander_train/train_matched_pair.py, code/mulan_factorial.py, code/instacart_train/train_matched_pair.py
    (configurations FACTORIAL_V11_CONFIGS / V11_CONFIGS, guard PLAN_V11) and code/factorial_analysis.py (--roles,
    --role-arrays), committed before this file (commit 41954a831c52).

3. Selection
N0's B60 and B* cells are selected exactly as PREREG_v4 selects every arm's: code/factorial_analysis.py select() on the
raw validation MAP@7 of N0's full-data fits over the whole grid (ties to fewer trees, then the smaller cap). No other
selection is made. Recorded beside it, never a comparison: the number of labels whose first tree was constant in N0's
selected configurations (0 (vi)); if a selected cap is below 2, every sentence reporting that cell states the count.

4. Comparisons and decision
Per setting and budget (B60, B*), on MAP@7 and rare-tercile recall@7, both arms calibrated under the deployment
protocol, paired cluster bootstrap (customers on Santander, rows elsewhere), margins 0.005 (MAP@7) and 0.02 (rare-tercile
recall@7), categories R1-R5 exactly as PREREG_v4 section 5 (factorial_analysis.py, unchanged):
(i)   W0 against N0* ("own": W0's selected cell against N0's selected cell), with N0 in the twin's role
      (--roles "w=w,w0=w0,n=n0"). The registered keep-weight rule (C49; factorial_calsel.keep_verdict at B*) is
      applied with N0* as the twin: "kept" or "twin".
(ii)  N0* against N (--roles "w=w,w0=n0,n=n"): the start contrast of the unweighted booster; categories only, no
      keep verdict.
(iii) W0 against W and W against N at their selected cells are read from the same analysis files where they exist;
      W against N is the registered comparison and is only reprinted.
(iv)  Instacart (fixed mode, --fixed "w0=fx_w0_c5_{draw},n=fx_n_c5_{draw}" --flat-layout): W0_c5 against N_c5, the
      keep-weight rule applied; the registered uncapped cell is printed beside it.
(v)   Descriptive, supplement only: the fixed-cell contrasts of Santander LightGBM at cap 2 / 60 trees (W's registered
      B60 and B* cell), per draw: W - N, W0 - N0, N0 - N, W0 - W and (W0 - N0) - (W - N) on calibrated MAP@7 and
      rare-tercile recall@7, from fixed-mode analyses at that cell; no interval for the difference of differences, no
      test across draws (the draws overlap).
Multiplicity: (i) makes 20 categories (5 settings x 2 budgets x 2 utilities). A single setting whose verdict differs
from the others is reported as that setting's result and as fragility, never generalised.

5. Missing runs and failures
A setting enters a summary only with every configuration it needs; otherwise it is reported as incomplete and its
comparisons are not printed as results. Instacart's comparison needs all ten configurations. A failed run is rerun
unchanged (same configuration, same code); a run is never replaced by another cell. Every configuration of one arm runs
on one machine; the machine is recorded in its run_meta (workstation A: the eight-core laptop; B: the 24-core
workstation).

6. Opening and reporting
The display generator is committed before any result file of this plan is opened. Results are opened once per group
(the benchmarks; Santander LightGBM; Instacart) after every configuration of the group has finished, and the opening
time, the analysis files' SHA-256 and the configurations are recorded in a deviation filed at opening. Nothing of the
design (cells, metrics, margins, rules, groups) changes after an opening. Every sentence that reports a result of this
plan says that the analysis was planned after the registered results were known ("filed after the results"); it is
printed beside the registered verdicts, never in their place. The words "replication" and "independent" are not used
for the draws or the seed. A result that contradicts a registered table or Theorem 1 is investigated (implementation,
estimand, versions) before it is reported; an unexplained contradiction is reported as such and the result is not used
in the paper's conclusions.

7. What the paper may say (fixed before any result)
- If W0 is not kept against N0* in a setting: "with the same-start twin tuned like every other arm, the weight [did not
  lead it | trailed it] on [setting]".
- If W0 is kept against N0* in a setting: that setting's keep is reported as a keep against the tuned same-start twin,
  and the paper's conclusion is revised accordingly.
- N0* against N is described as the start's contrast for the unweighted booster, not as a cause.
- Instacart: "with both arms capped at 5, W0 [led | stayed within the margin of | trailed] the twin".
- The extension covers five of the seven tuned settings (not Santander XGBoost or bookmarks) and one fixed Instacart
  cell; the paper says so wherever it reports it.

8. Pilot and checks before the main runs
(a) Santander: fx_n0_c5_h0 retrained under PREREG_v9's configuration must reproduce the SHA-256 of PREREG_v9's
    T60 predictions.npz recorded in the opened analysis file (18544ff6...); otherwise no Santander run starts.
(b) Benchmarks: the recomputed PREREG_v8 cells equal PREREG_v8's predictions byte for byte (checked after the run and
    reported; a mismatch is investigated before opening).
(c) Instacart: each configuration's train_mask_sha256 equals the registered uncapped cell's for the same draw.
```
