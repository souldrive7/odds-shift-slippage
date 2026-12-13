# PREREG_v12_folds

Plain-text plan of two further extensions, filed on 2026-09-29 (JST) after every registered result, after the paper's
submission and after the opening of PREREG_v11's benchmark group (C73), and before any configuration listed here has been
trained. Self-registered; post-result; nothing here is confirmatory or replaces a registered verdict. The code was
committed first; this file's commit precedes the first training run.

```text
PREREG_v12_folds - Bookmarks' same-start twin tuned like every other arm, and Santander LightGBM on disjoint folds
Filed: 2026-09-29 (JST), after PREREG_v11's benchmark group was opened (C73) and before its Santander LightGBM and
Instacart groups were opened; before any configuration below was trained.

0. What was known at filing
(i)   Everything PREREG_v11 section 0 lists, deviations C1-C74, and PREREG_v11's benchmark results (C73): with N0 tuned,
      the rule kept the twin over the weight on corel5k, bibtex, corel16k and enron; on bibtex N0 led the default-start
      twin N at B* on both utilities. These results, and the author's request of 2026-09-29, are the motive: (a) makes the
      same-start comparison cover six of the seven tuned settings; (b) answers the objection that the five draws are
      overlapping subsamples of one training set. Neither outcome is predicted.
(ii)  Bookmarks (PREREG_v5): W, W0 and N tuned on PREREG_v4's grid; registered selections W B60 c5/60, B* c0.7/480;
      W0 B60 c5/60, B* c0.3/600; N B60 c5/60, B* c0.3/480; no N0 exists.
(iii) Santander LightGBM: registered selections W c2/60 (both budgets), W0 c5/60 and uncapped/600, N c5/60 and
      c0.7/420; N0's selections are fixed by PREREG_v11's analysis (sealed at filing). No model has been trained on a
      disjoint part of the fit rows.

1. Questions
Q11 Bookmarks: PREREG_v11 Q8 and Q9 (W0 against the tuned N0; the tuned N0 against N).
Q12 Santander LightGBM: with every arm retrained at its registered cell on five disjoint folds of the fit rows (no
    training row shared between folds; test and calibration rows unchanged), do the signs of W - N, W0 - N, W0 - N0 and
    N0 - N agree across folds, and what are their per-fold values?

2. Design
(a) Bookmarks: N0 (no weight, boost_from_average False) on PREREG_v4's whole grid (36 configurations, bookmarks' split
    and draws), trained on workstation B, where bookmarks' W, W0 and N arrays are, with PREREG_v5's thread setting
    (single-threaded independent processes); analysed exactly as PREREG_v11 section 4 (i) and (ii) (--roles, --plan this
    file); keep rule C49 at B* with N0 as the twin.
(b) Santander LightGBM: folds k0..k4 = permutation(n_fit, seed 20)[k::5]; configurations fx_{arm}_c{cap}_k{k} at the
    registered cells: W c2, W0 c5 and uncapped, N c5 and c0.7, N0 at the caps of its B60 and B* selections in PREREG_v11's
    Santander analysis; 600 trees with checkpoints every 60; everything else as PREREG_v4. All configurations of (b) are
    trained on workstation A (one machine for every arm). Analyses (fixed mode, draws k0..k4, customers resampled):
    at B*: W and W0 against N; W0 against N0; N0 against N; the same at B60.
    Reported per fold (weighted-role arm minus twin, calibrated MAP@7 and rare-tercile recall@7), with the number of folds
    of each sign and the median; the R1-R5 categories are printed beside them as descriptive labels. No decision rule
    changes; no registered verdict is replaced. The folds are called "disjoint training subsamples", never independent
    replications (the test rows, the calibration rows and the customers are shared).

3. Missing runs, timing
A group enters the paper only with every configuration it needs, complete by 2026-10-02 06:00 JST (21:00 UTC on
2026-10-01); otherwise it is reported as incomplete. Each group is opened once, after a deviation that records its files'
SHA-256 is committed. The display generator for (b) is committed before (b) is opened.
```
