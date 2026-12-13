# PREREG_v8_factorial

Plain-text registration of one extension of PREREG_v4-v6, filed after the first opening of the sealed factorial
results (deviation C60) and before any configuration listed here has been trained, before any Santander XGBoost
result and before any Santander milder-weight result of PREREG_v4/v6 has been read. The code that trains and analyses
it was committed first; this file's commit precedes the first training run.

```text
PREREG_v8_factorial - The twin started at the weighted prior (N0) on the four benchmarks, at W0's registered cells
                      (or at cap 2 with W0's trees)
Filed: 2026-09-27 (JST), before any configuration below was trained, after opening 1 (2026-09-26 19:16 UTC, C60) and
before any Santander XGBoost or Santander milder-weight result was read.

0. What was known at filing (disclosed in full)
(i)   Everything PREREG_v4, v5 and v6 section 0 list, and deviations C45-C60.
(ii)  The four PREREG_v4 benchmark results (corel5k, bibtex, corel16k, enron), opened 2026-09-24 22:00 UTC: the
      categories and per-draw test scores of W, W0 and the twin at their selected cells, the keep-weight verdicts,
      and every arm's validation MAP@7 at every cap and checkpoint of the full-data fits. The cells of section 2 are
      W0's registered selections read from those files; W0's side is known at its own cells, and at the moved cells
      its validation score only, not its draw test scores; which benchmarks 6 (c)'s clause can name (C46 (4)'s list
      of settings where W0 led) is fixed by those categories; the twin's opened draw scores (cap 2 at 60 trees on
      corel5k, corel16k and enron) are at no cell of this plan. N0's side is not known: no unweighted booster
      started at margin 0 has been trained on corel5k, bibtex, corel16k, enron or bookmarks under any plan or
      outside one.
(iii) Opening 1 (C60, first file 19:16 UTC): Santander LightGBM (PREREG_v4), Instacart W0 against the twin
      (PREREG_v4), Instacart N0 (PREREG_v6 (b): W0 against N0 is R3 on both utilities at its fixed cell), the four
      benchmarks with the milder weight (PREREG_v6 (a)), Instacart W (PREREG_v5 (b)) and bookmarks (PREREG_v5 (a)).
      The score-level diagnostic of C55 (6), the margin table of C55 (7) and the AUC diagnostic of C46 (6) have run
      on them.
(iv)  Santander LightGBM: an unweighted booster started at margin 0 exists on the full data at c = 1, 2, 5 (scored,
      single runs) and uncapped, and on PREREG_v2's five 90% draws at c = 2 (uncapped and the draws trained, never
      scored; C37, C57 (1), C58 (3)). This plan adds nothing on Santander: the author ruled on 2026-09-26 that a
      Santander N0 repeats known runs, and that ruling stands. Nothing on Santander XGBoost either: its arrays are on
      workstation B (busy with the registered queues until the cut-off), and an unweighted XGBoost twin started at
      margin 0 needs a fixed base margin of 0 (its automatic intercept is logit(pi_j), C58 (3)), which no registered
      trainer has. Nothing on bookmarks (its arrays are on workstation B).
(v)   PREREG_v7_factorial (E3), a draft on the same question, was withdrawn on 2026-09-26 and is recorded in C57 (1);
      it is not registered. This plan differs from it in four ways: N0 is placed at cells fixed by W0's registered
      selection and by the rule of (vii), and selects nothing (the draft re-selected W0 and N0 among a cap set fixed
      after values had been read); it has no Santander configuration; the Limitations sentence of PREREG_v6 6 (e)
      is changed by this registration, before N0 is trained (the draft would have made it false silently); and
      workstation A has been free since 2026-09-26 18:05 UTC (the draft would have queued behind the registered
      runs).
(vi)  A blind panel of the built paper (2026-09-27, filled with opening 1's results, before this plan was written):
      three of four readers named the confound of start and weight, a same-start twin existing on one Instacart cell
      only, as the paper's biggest weakness. This plan was written in answer to that reading. Its outcome is not
      predicted here in either direction; every printed form below is fixed for every category.
(vii) Found on synthetic data on 2026-09-27, before filing (code/mulan_factorial.py, selftest_v8_start; checked leaf
      by leaf by an independent script): from margin 0 the unweighted Newton step of a leaf is 4 p_leaf - 2, inside
      (-2, 2), so at a cap of 2 or more the first tree of N0 splits as usual; at a cap c below 2 every candidate leaf
      with fewer than (2 - c)/4 positives clips to -c, and a label none of whose candidate leaves reaches that rate
      has no split with gain, so LightGBM replaces its first tree by a constant (the label's prior logit(pi_j), after
      which the label continues as the default-start twin one tree behind, C58 (6); once, at cap 0.7, one clipped
      step that no later tree moved): such a label has no twin started at margin 0. Whether a real label is affected
      depends on how its positives concentrate in feature space, not on its prevalence alone, and is unknown for
      these datasets. W0 is not affected: its weighted gradient sums to 0 at margin 0, so its leaves clip in both
      directions and splits keep their gain. The comparison cells of section 2 follow from this rule (the smallest
      cap of the grid at which every label's first tree from margin 0 can split is 2) and from W0's registered
      selections, both known before any N0 was trained.

1. Question
Q6 From the weighted prior, at the cells W0's own validation selected (or, where its cap is below 2, at cap 2 with
   its trees), does the weighted arm trail, match or lead an unweighted twin started at the same point, on the four
   benchmarks, per cell and utility?

2. Settings, arm, cells, draws
Settings: corel5k, bibtex, corel16k, enron (PREREG_v4's files, split, 60/40 fit/validation split, draws h0..h4 and
labels; LightGBM). Arm N0: no weight, boost_from_average = False, so its initial score is 0, which for
w_j = n_-/n_+ is W0's start (the weighted prior logit(pi_j) + ln w_j = 0 for every label with a positive in the
draw; a label without one is constant in both arms, as in PREREG_v4). Trainer, trees (600), learning rate (0.05),
leaves (31), seed (42), checkpoints (every 60 trees), draws (h0..h4, the same rows as PREREG_v4's) and thread
settings exactly as PREREG_v4's benchmark runs; the analysis compares N0's and W0's run_meta (library versions,
thread settings) per draw and reports every difference (code/factorial_analysis.py, fixed_run_meta_check), refusing
nothing. Comparison cell, per setting and budget: W0's registered cell (cap, trees) when its cap is 2, 5 or
uncapped; otherwise cap 2 with W0's registered number of trees, both arms at cap 2 (W0's cap-2 configurations are
PREREG_v4's, trained and stored, never scored on the draws' test rows; 2 is the smallest cap of the grid at which
every label's first tree from margin 0 can split, 0 (vii)). N0 is trained at the comparison cells' caps and read at
their checkpoints; each configuration stores every checkpoint, but only the cell's checkpoint enters a comparison.
No full-data N0 is trained (no selection is made and the fixed mode's reference is not used). This table is
authoritative for the cells and for the "moved" mark:

    setting    W0's B60 cell   B60 comparison cell   W0's B* cell   B* comparison cell   N0 configurations (h0..h4)
    corel5k    inf, 60         inf, 60               5, 600         5, 600               fx_n0_cinf_h*, fx_n0_c5_h*
    bibtex     1, 60           2, 60 (moved)         0.7, 180       2, 180 (moved)       fx_n0_c2_h*
    corel16k   inf, 60         inf, 60               1, 600         2, 600 (moved)       fx_n0_cinf_h*, fx_n0_c2_h*
    enron      5, 60           5, 60                 0.7, 300       2, 300 (moved)       fx_n0_c2_h*, fx_n0_c5_h*

(enron's B60 cap is PREREG_v4 section 3's tie rule, the smaller cap of 5 and uncapped.) Thirty-five configurations
in all (five to ten per setting), in their own output root; W0 is PREREG_v4's (the same rows, caps and checkpoints),
not retrained. A label whose booster adds no further tree keeps its last margin at the later checkpoints
(code/mulan_factorial.py, checkpoint_margins), and run_meta records each label's fit as in PREREG_v4.

3.-5. Protocol, metrics, resampling, comparisons and decisions
Exactly as PREREG_v4 sections 3-5 in the fixed-cell mode of PREREG_v6 (b): per setting and comparison cell, W0
against N0, Delta = N0 minus W0 on MAP@7 and rare-tercile recall@7 (the rare tercile from PREREG_v4's full-data
twin run_meta, as in every benchmark analysis); deployment protocol; the paired bootstrap per draw with the rows as
clusters; margins 0.005 and 0.02; categorize() unchanged. Two analyses per setting, one per comparison cell
(budget "fixed"; settings mulan_{dataset}_n0_b60 and mulan_{dataset}_n0_bstar; outputs
mulan_{dataset}_n0_{b60|bstar}_factorial.json). No selection, no full-data reference. The keep-weight rule of C49
is not applied to W0 against N0 (as PREREG_v6 (b)); the categories are the result. Each cell carries its own draw
count: "(n = k)" as C60 (6) prints it, once per comparison. A comparison at a moved cell is a comparison of two arms
at cap 2 with W0's trees, not of W0's own selection; it is marked wherever it prints (6 (a), (b), (c)).

6. Sentences and where they print (the printing rules of C45, C46, C49, C51, C53, C54, C55, C60 (6) and (8) and
   PREREG_v6 6 apply; groups as predicate_statement() of scripts/make_factorial_display.py prints them)
(a) The body's category table (C55 (1)) adds, for the four benchmarks, the categories of W0 against N0 at the B60
    comparison cell and at the B* comparison cell (MAP@7 / rare-tercile recall@7, the cell forms of C55 (1)) in a
    column group headed "W0 vs N0" (C55 (1) (f)'s name), placed after the weighted-prior-start columns and before
    the selected cap and budget; a moved cell carries the superscript "c2" before its "(k)" and the caption's key
    reads "c2: both arms at cap 2 with W0's trees (W0's own cap is below 2, where a label's first tree can revert to
    its prior)"; an en dash for Santander LightGBM, Santander XGBoost, bookmarks and in Instacart's rows; Instacart's
    existing row "Instacart, twin N0" (C55 (1) (f)) stays as it is. N0's calibrated means print in the supplement's
    tables, not in the body. The kept column and the milder-weight column are unchanged in meaning and content.
(b) Supp. S8 prints, after PREREG_v6 6 (b)'s Instacart sentences (C55 (2); Section 6 points there), "With both arms
    started at the weighted arm's prior, at the B* comparison cells the weighted arm {p}." and "On rare-tercile
    recall@7, with both arms started at the weighted arm's prior, at the B* comparison cells the weighted arm {p}.",
    {p} over the four benchmarks in C45's predicate forms, grouped as predicate_statement() prints them in the plan's
    order ("on the four benchmarks" when all four share one predicate, followed by "({S} at cap 2)" naming the moved
    settings), "(at cap 2)" directly after a moved setting's name and before its "(n = k)". The same two sentences
    print for the B60 comparison cells after them. The body prints no sentence of this plan but 6 (c).
(c) One change to C46 (4), extending PREREG_v6 6 (c) as worded by C54 (1) from Instacart to the four benchmarks:
    when the start sentence names a benchmark or Instacart among the settings where the weight led its twin from
    its weighted prior, its first sentence ends with one clause "; on {S} it {p'}" over those settings, {p'}
    C54 (1)'s predicate for W0 against N0 on MAP@7 (benchmarks: the B* comparison cell; Instacart: its cell),
    grouped as predicate_statement(every=False) prints it, in the plan's order with Instacart last, "(at cap 2)"
    directly after a moved setting's name and before its "(n = k)"; a setting whose comparison is incomplete takes
    C54 (1)'s incomplete form. This prints wherever the start sentence prints (abstract, Introduction, Conclusion;
    the Contributions as C46 (4) provides unless a later deviation moves it). Its second sentence ("Whether a class
    weight pays therefore depends on where the booster starts.") counts a benchmark among the settings of its
    condition only if W0 against N0 on MAP@7 at its B* comparison cell is R2 there (with or without "(n = k)").
(d) The Limitations replace PREREG_v6 6 (e)'s first sentence by "In the factorial Instacart and the four benchmarks
    have a twin started at the weighted arm's prior (on the benchmarks at W0's cell, or at cap 2 where W0's cap is
    smaller and a label's first tree can revert to its prior); on Santander and bookmarks a lead from the weighted
    prior does not separate the weight from the start." and extend the timing statement: PREREG_v8 was filed after
    opening 1 and before any Santander XGBoost or Santander milder-weight result was read, with W0's categories and
    its side at its own cells known.
(e) Section 6's paragraph on what a verdict can and cannot separate states the counts as they stand after this
    plan (a same-start twin on five of the seven settings, the benchmarks' cells registered after W0's draw results
    were known; start and weight move together on Santander and bookmarks) and keeps its Instacart facts.
(f) The abstract gains no sentence of its own; (c) prints there when its condition holds, and C47 (4) and C60 (8)
    govern the 250-word limit as before.
(g) The supplement prints every category of this plan at both cells with the median difference over the draws
    (Table S-F), each sentence of (b) labelled "PREREG_v8 6 (b)", the draws' differences in the per-draw figure of
    the factorial, and the registration row in Table S-P; the diagnostics of C55 (6) and C46 (6) run on N0's cells
    as on every other opened arm (W0 against N0 at each cell) and print in their supplement tables, entering no
    rule.

7. Relation to the earlier registrations
PREREG_v4, v5 and v6 and their categories, verdicts and kept marks stand as registered; deviations C45-C60 stand;
C57 stands (PREREG_v7 is not registered; this is a new plan; C57 (3) describes the state before this plan). This
plan adds cells and the sentences of 6 (a), (b), (d) and (g); changes two rules of PREREG_v6 section 6, (c)
(extended, in C54 (1)'s wording) and (e) (replaced), both before any N0 was trained. W0 against N0 enters no
keep-weight verdict, no headline of C46 (1)-(3) and not PREREG_v4's override.

8. Execution
Workstation A, whose registered queues ended on 2026-09-26 18:05 UTC, in a new operational session from a worktree
at this plan's commit; the four benchmarks with PREREG_v4's benchmark settings (14 workers of one thread each);
one computation per configuration; provenance and dirty-tree refusal as before; the queue verifies PREREG_v4's
roots and W0's cells before training; the analyses run with --plan prereg/PREREG_v8_factorial.md once a setting's
configurations are complete. Expected duration (an estimate, not a rule): under an hour in all (PREREG_v4's 432
benchmark configurations took 2 h 18 min there). The outputs are sealed until an opening record in C60's form is
filed. The display code (scripts/make_factorial_display.py) implements 6 (a)-(e) on synthetic mocks, committed
before that opening record is filed; no output of this plan is read before it. Cut-off for training: 2026-10-02
12:00 JST; a setting with fewer than five draws by then is analysed with "(n = k)" or reported incomplete; nothing
is retrained after the cut-off; nothing of this plan runs on workstation B.
```
