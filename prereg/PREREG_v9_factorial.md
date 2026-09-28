# PREREG_v9_factorial

Plain-text registration of one extension of PREREG_v4 and v8, filed after the openings recorded in C60 and C65 and
before any configuration listed here has been trained, before any Santander XGBoost result and before any Santander
milder-weight result of PREREG_v4/v6 has been read. The code that trains and analyses it was committed first; this
file's commit precedes the first training run.

```text
PREREG_v9_factorial - The twin started at the weighted prior (N0) on Santander LightGBM, at W0's registered cells
Filed: 2026-09-27 (JST), before any configuration below was trained, after openings 1 (C60) and PREREG_v8 (C65) and
before any Santander XGBoost or Santander milder-weight result was read.

0. What was known at filing (disclosed in full)
(i)   Everything PREREG_v4, v5, v6 and v8 section 0 list, and deviations C45-C60 and C63-C65.
(ii)  Santander LightGBM (PREREG_v4), opened 2026-09-26 19:16 UTC (C60): the categories and per-draw test scores of W,
      W0 and the twin at their selected cells, the keep-weight verdicts (the twin kept from both starts), and every
      arm's validation MAP@7 at every cap and checkpoint of the full-data fits. The cells of section 2 are W0's
      registered selections read from that file: B60 at cap 5 and 60 trees, B* uncapped at 600 trees; both caps are
      2 or more, so no cell moves (PREREG_v8 0 (vii)). W0's side of both comparisons is known at its own cells
      (against its own-tuned twin, MAP@7 R3 at both budgets, rare-tercile recall@7 R5 at both). The default-start
      unweighted arm's draw scores at both configurations are known too: the twin's own B60 cell is cap 5 at 60
      trees (W0 within the margin, R3), and PREREG_v4's registered secondary comparison at B* is W0 against the twin
      uncapped at 600 trees, R2 on both utilities; N0 differs from those two arms by the start alone. W0 is not
      among the settings the same-start clauses of PREREG_v8 6 (c) or C63 (1) can name (R3; the twin kept from the
      weighted prior), so no clause prints for this setting whatever N0 shows. N0's side is not known.
(iii) PREREG_v8 (C65, opened 2026-09-27 01:07 UTC): W0 against the same-start twin on MAP@7, identical at the B60 and
      B* comparison cells, was R5 on corel5k, corel16k and enron and R4 on bibtex (at cap 2); on rare-tercile
      recall@7 R3 on corel5k and corel16k, R4 on bibtex, R5 on enron; Instacart's N0 (PREREG_v6 (b)) R3 on both.
      These results, and the blind panel's reading recorded in PREREG_v8 0 (vi), are the motive for extending the
      same-start twin to the primary setting; the outcome here is not predicted in either direction.
(iv)  Earlier unweighted boosters started at margin 0 on Santander LightGBM (C37, C57 (1), C58 (3)): on the full data
      at c = 1, 2 and 5 (60 trees; scored, single runs) and uncapped (60 trees; never scored), and on PREREG_v2's
      five 90% draws at c = 2 (never scored). The c = 5 arm is this plan's B60 configuration on the full rows, and
      its single-run difference is known: N0 minus W0 -0.0025 under the deployment protocol and -0.0072 under the
      test-split protocol (C58 (3)). Nothing exists at either cell on PREREG_v4's 50% draws. PREREG_v8 0 (iv)
      recorded the author's ruling of 2026-09-26 that a Santander N0 repeats known runs; on 2026-09-27, after the
      openings of (iii), the author lifted that ruling for the draws at W0's own cells; no full-data configuration
      is trained.
(v)   Nothing on Santander XGBoost: an unweighted XGBoost twin started at margin 0 needs a fixed base margin of 0
      (its automatic intercept is logit(pi_j), C58 (3)), which no registered trainer has. Nothing on bookmarks.
(vi)  PREREG_v7 (E3), withdrawn (C57 (1)), is not registered; as PREREG_v8, this plan selects nothing, places N0 at
      cells fixed by W0's registered selection, and trains no full-data configuration.
(vii) Workstation B is running the registered PREREG_v4 XGBoost draws and then the PREREG_v6 (a) Santander queue;
      this plan's ten configurations run beside them from their own worktree at LightGBM's default thread count (the
      physical cores, C52 (1); OMP_NUM_THREADS=20 is recorded as in PREREG_v4's runs and does not bind; scores are
      bit-identical across thread counts, C52 (3)), touching neither queue's scripts, logs or outputs.

1. Question
Q7 From the weighted prior, at the cells W0's own validation selected, does the weighted arm trail, match or lead an
   unweighted twin started at the same point, on Santander LightGBM, per cell and utility?

2. Setting, arm, cells, draws
Santander LightGBM (PREREG_v4's features cache, split, draws h0..h4 and customer clusters). Arm N0: no weight,
boost_from_average = False, so its initial score is 0, W0's start for w_j = n_-/n_+ (a label without a positive in
the draw is constant in both arms, as in PREREG_v4). Trainer, trees (600), learning rate (0.05), leaves (31),
checkpoints (every 60 trees), draws (h0..h4, the same rows) and recorded thread settings exactly as PREREG_v4's
Santander LightGBM runs; the analysis compares N0's and W0's run_meta per draw and reports every difference
(fixed_run_meta_check), refusing nothing. The code defines fx_n0_c2_* as well; it is not run under this plan.

    W0's B60 cell   B60 comparison cell   W0's B* cell      B* comparison cell   N0 configurations (h0..h4)
    5, 60           5, 60                 uncapped, 600     uncapped, 600        fx_n0_c5_h*, fx_n0_cinf_h*

Ten configurations, in their own output root (outputs_factorial_lgbm_v9); W0 is PREREG_v4's, not retrained; no
full-data N0; each configuration stores every checkpoint, only the cell's checkpoint enters a comparison. The
analyses record the cells as "fx_w0_c5_{draw}/T60" against "outputs_factorial_lgbm_v9/fx_n0_c5_{draw}/T60" and
"fx_w0_cinf_{draw}/T600" against "outputs_factorial_lgbm_v9/fx_n0_cinf_{draw}/T600".

3.-5. Protocol, metrics, resampling, comparisons and decisions
Exactly as PREREG_v8 sections 3-5 (PREREG_v4 in the fixed-cell mode): per comparison cell, W0 against N0, Delta =
N0 minus W0 on MAP@7 and rare-tercile recall@7; deployment protocol; the paired bootstrap per draw clustered by
customer (PREREG_v4's customer ids); margins 0.005 and 0.02; categorize() unchanged; two analyses (settings
santander_lgbm_n0_b60 and santander_lgbm_n0_bstar; outputs santander_lgbm_n0_{b60|bstar}_factorial.json in
workstation B's log folder, sealed). No keep-weight verdict for W0 against N0; the categories are the result;
"(n = k)" per cell as C60 (6) prints it.

6. Sentences and where they print (PREREG_v8 section 6 applies with Santander LightGBM added to its settings)
(a) The body's category table prints, in the "W0 vs N0" column group of PREREG_v8 6 (a), Santander LightGBM's two
    cells (no "c2" mark: no cell moves); the en dash stays for Santander XGBoost and bookmarks.
(b) Supp. S8 prints, after PREREG_v6 6 (b)'s Instacart sentences and before PREREG_v8 6 (b)'s, labelled
    "PREREG_v9 6 (b)": "With both arms started at the weighted arm's prior, on Santander LightGBM at the B*
    comparison cell the weighted arm {p}." and "On rare-tercile recall@7, with both arms started at the weighted
    arm's prior, on Santander LightGBM at the B* comparison cell the weighted arm {p}.", {p} in C45's predicate
    forms with "(n = k)" after the sentence; the same two for the B60 comparison cell after them.
(c) PREREG_v8 6 (c) and C63 (1) apply with Santander LightGBM among the settings a same-start clause can name; by
    the opened categories of (ii) neither clause names it (W0 R3 at B*; the twin kept from the weighted prior), so
    no clause prints for it; the second start sentence's condition counts Santander LightGBM only if W0 against N0
    on MAP@7 at the B* cell is R2 there, which cannot arise while W0 is not a setting where the weight led.
(d) The Limitations sentence of PREREG_v8 6 (d) reads "In the factorial Instacart, Santander LightGBM and the four
    benchmarks have a twin started at the weighted arm's prior (on the benchmarks at W0's cell, or at cap 2 where
    W0's cap is smaller and a label's first tree can revert to its prior); on Santander XGBoost and bookmarks a
    lead from the weighted prior does not separate the weight from the start." and the timing statement adds
    PREREG_v9, filed after the openings of C60 and C65 and before any Santander XGBoost or Santander milder-weight
    result was read, with W0's categories, its side at its own cells and the default-start twin's draw scores at
    both cells known.
(e) Section 6's confound paragraph counts by dataset as they stand after this plan (a same-start twin on six of
    the seven settings, on Santander with LightGBM only, at W0's own cells registered after W0's draw results and
    the benchmarks' N0 results were known; start and weight move together on Santander XGBoost and bookmarks); its
    list of same-start settings adds Santander LightGBM with that timing and keeps its Instacart and benchmark
    facts.
(f) The abstract gains no sentence of its own; C47 (4) and C60 (8) govern its length.
(g) The supplement prints both cells' categories with the median difference (Table S-F), the sentences of (b),
    the per-draw differences, the registration row in Table S-P, and the C55 (6) diagnostic on both cells (Table
    S-K, as the N0 rows of PREREG_v8); C46 (6) has no full-data N0 fit to read and is not run; C64's diagnostic
    is not run on these cells (shared start).

7. Relation to the earlier registrations
PREREG_v4-v6 and v8 and deviations C45-C60 and C63-C65 stand; C57 stands (PREREG_v7 is not registered; its (3)
describes the state before PREREG_v8); PREREG_v8 0 (iv)'s record of the 2026-09-26 ruling stands as a record, and
0 (iv) above records the ruling of 2026-09-27 that lifts it for these cells. This plan adds two cells and the
sentences of 6 (a), (b), (d) and (g), and extends PREREG_v8 6 (c) and (e) to Santander LightGBM, before any N0 was
trained on this setting. W0 against N0 enters no keep-weight verdict, no headline of C46 (1)-(3) and not PREREG_v4's
override.

8. Execution
Workstation B, from a worktree at this plan's commit, started right after registration beside the running
registered queues (which it does not touch; their scripts, logs and outputs are not read or written): the ten
configurations (OMP_NUM_THREADS=20 recorded; LightGBM's default thread count), then the two analyses with
--plan prereg/PREREG_v9_factorial.md and PREREG_v4's customer ids, writing santander_lgbm_n0_b60_factorial.json
and santander_lgbm_n0_bstar_factorial.json to workstation B's log folder, sealed until an opening record in C60's
form is filed; the display code that implements 6 (a)-(e) on synthetic mocks is committed before that record.
Expected duration (an estimate, not a rule): a few hours under the shared CPU. Cut-off for training: 2026-10-02
12:00 JST; fewer than five draws by then print "(n = k)" or incomplete; nothing is retrained after the cut-off.
```
