# PREREG_v5_factorial

Plain-text registration of two extensions of PREREG_v4_factorial, filed before any configuration listed here has been
trained and before any output of PREREG_v4's analysis has been opened. The code that trains and analyses them was
committed first (branch v5code); this file's commit precedes the first training run.

```text
PREREG_v5_factorial - A benchmark that can resolve the margins, and both starts on the 4,000-label data
Filed: 2026-09-25 (JST), before any configuration below was trained and before any PREREG_v4 result was read.

0. What was known at filing (disclosed in full)
(i)   Everything PREREG_v4 section 0 lists, and PREREG_v4 itself with deviations C45 and C46.
(ii)  PREREG_v4 is training on both workstations. Outputs of code/factorial_analysis.py may already exist for some of
      its settings on workstation A and on the project drive; none has been opened, and none is opened before this
      file is committed and pushed.
(iii) An internal area-chair reading of three HYPOTHETICAL outcome mocks of the paper (2026-09-25): on the four
      PREREG_v4 benchmarks, test sets of 500 to 2,515 rows make a draw's 90% interval wider than the MAP@7 margin, so
      R3 is out of reach there and near-zero comparisons print as R5 (deviation C46 (3) states this). This plan adds
      a benchmark whose test set is large enough, chosen by a rule on size alone.
(iv)  The shape of bookmarks (rows, features, labels, label cardinality) parsed from the data file; no model was
      trained on it with any learner, and no earlier result on it exists in this project.
(v)   On Instacart, the released full-data uncapped weighted arm from the default start (Table 1: calibrated twin
      ahead by +0.0294, scores stored at 1.0) and the full-data W0 run; nothing on the 50% draws with any arm.

1. Questions
The questions of PREREG_v4 (Q1 budget, Q2 start, Q3 utility), asked on
(a) a benchmark on which the registered rule can resolve the margins, and
(b) Instacart, with both starts at PREREG_v4's fixed cell.

2. Settings, arms, draws
(a) bookmarks (MULAN; tag suggestion; 208 labels), chosen by a rule fixed here: the datasets of the MULAN repository
    (github.com/tsoumakas/mulan, data/multi-label) with at least 100 labels whose test set holds at least 10,000 rows.
    A dataset without a test file (bookmarks has one file) is split by a rule fixed in code: rows permuted with
    default_rng(42), the first 70% the train file, the last 30% the test set. Everything else exactly as for
    PREREG_v4's four benchmarks: LightGBM, the 60/40 fit/validation split (seed 42), arms W, W0, N, caps
    {0.3, 0.7, 1, 2, 5, uncapped}, checkpoints 60..600, the full fit rows and five 50% draws h0..h4
    (default_rng(10 + s)), 108 configurations. The file's SHA-256 is pinned in code/mulan_factorial.py.
(b) Instacart: the weighted arm from the DEFAULT start (W), uncapped, 60 trees, on the five 50% draws h0..h4 of
    PREREG_v4 (configurations fx_w_cinf_h0..h4), compared with PREREG_v4's twin arms fx_n_cinf_h0..h4. The full-data
    reference is the released pair (weighted / unweighted). PREREG_v4's W0 comparison on these draws is unchanged and
    stays PREREG_v4's result.

3.-5. Selection, protocol, metrics, resampling, comparisons and decisions
Exactly as PREREG_v4 sections 3-5 (bookmarks: rows are the clusters; K = 7; margins 0.005 MAP@7 and 0.02
rare-tercile recall@7; categorize() unchanged). Instacart (b): the fixed-cell mode, comparison W against N at the
fixed cell, both metrics, the same margins.

6. Sentences
The printed forms of PREREG_v4 section 6 with deviations C45 and C46 apply unchanged, with these additions:
- bookmarks is a benchmark for the group names of C46 (1): "the five benchmarks" when all five share a sentence,
  "k of the five benchmarks (names)" otherwise.
- The headline sentence of the abstract and the Conclusion, the across-settings statements and the interpretive
  sentences of C46 (4) are assembled over the seven factorial settings (PREREG_v4's six and bookmarks). PREREG_v4's
  six-setting categories are all printed, unchanged, in the category table.
- Instacart's sentence becomes: "On Instacart, uncapped with 60 trees, from the default start the weighted arm {p};
  started at its weighted prior it {p}." with the predicates of C45; the rare-label form as in C45.
- C46 (3) (reachability) names bookmarks as the benchmark whose test set can resolve the margins.

7. Relation to the earlier registrations
PREREG_v4 and its categories stand as registered; this plan adds one setting and one arm and changes no rule of
PREREG_v4. PREREG_v2's comparison and categories stand as registered.

8. Execution
Workstation B runs (a) at once, 8 parallel single-thread jobs beside PREREG_v4's Santander runs (whose thread
settings are unchanged); workstation A runs (b) after PREREG_v4's queue on it has ended. Each setting on one machine
only. One computation per configuration.
Every run records the code commit, this file's commit, the machine code, versions, thread settings and the
training-mask hash, and refuses a dirty tree. The analysis (code/factorial_analysis.py with
--plan prereg/PREREG_v5_factorial.md) runs once all configurations of a setting are complete.
Cut-off for training: 2026-10-02 12:00 JST; a setting with fewer than five draws by then is analysed with "(n = k)"
or reported incomplete; nothing is retrained after the cut-off.
```
