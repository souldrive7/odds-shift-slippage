# PREREG_v4_factorial

Plain-text registration of the weight x start x budget factorial. Filed before any configuration listed here has been
trained. The code that trains and analyses it was committed first (branch factorial: the Santander trainers with
checkpoints, the Instacart trainer's draw configurations, code/mulan_factorial.py, code/factorial_analysis.py;
self-tests on synthetic data only); this file's commit precedes the first training run.

```text
PREREG_v4_factorial - Does a per-label class weight pay once both arms are tuned and calibrated alike?
Filed: 2026-09-24 (JST), before any configuration below was trained.

0. What was known at filing (disclosed in full)
(i)   Everything in the paper as of tag ecir27-baseline-2026-09-24 (95c8670), including the registered replication
      of PREREG_v2_capsel (R1 in three settings; the start control Delta0 R3 on Santander LightGBM), the single
      full-data runs of Table 1 (uncapped W0 ahead of its calibrated twin: Santander +0.0058, Instacart +0.0253;
      Santander c=2 at T = 300 / 600: the twin ahead by +0.0008 / +0.0021), and the earlier results on the public
      benchmarks (a 70/30 split, other learners and weight schemes; artifacts/results/canonical/mulan_*.json).
(ii)  Seen on 2026-09-24 after PREREG_v2's analysis: the calibrated rare-tercile recall@7 of N, W and W0 in the five
      90% draws at Santander LightGBM c = 2 (twin 0.647-0.667, W0 0.620-0.640, W 0.607-0.613), the secondary
      metrics PREREG_v2 reports for those draws, and the R-POP results.
(iii) Four blind reviews and a meta-review of the baseline PDF (2026-09-24), which motivate this plan.
(iv)  Nothing about any configuration of section 2: not on the 50% draws, not at T above 60 other than the two
      full-data T = 300/600 runs of (i), not with the 60/40 split of the benchmarks, not on Instacart's draws.

1. Questions
Q1 (budget) At the default start, does the weighted arm trail its twin when each arm's cap and training budget are
   chosen on validation, as it does at the fixed 60-tree budget?
Q2 (start) Started at its weighted prior, does the weighted arm trail, match or lead its twin, at either budget?
Q3 (utility) Do Q1 and Q2 come out the same on the rare-label utility as on MAP@K?

2. Settings, arms, caps, budgets, draws
Settings:
  Santander LightGBM (the primary setting) and Santander XGBoost: the full factorial below.
  Four public multi-label benchmarks with LightGBM, the full factorial below, chosen by a rule fixed here: the four
  MULAN datasets with the most labels among those whose earlier run (the dose-response files of 0(i), elapsed_sec)
  finished in under 1,200 s: corel5k (374 labels), bibtex (159), corel16k sample 001 (153), enron (53). Labels
  without a positive in a fitted split are constant and take the prior fallback (corel5k has such labels).
  Instacart LightGBM, the start contrast only (4,000 labels; hours per configuration): W0 against N, uncapped, at
  the fixed 60 trees, on the five 50% draws; no cap or budget selection. The released full-data pair
  (weighted_bfa0 / unweighted) is the reference.
Arms: W weighted (scale_pos_weight = n_neg/n_pos on the fitted rows), default start (LightGBM boost_from_average;
XGBoost base margin logit(pi_j)); W0 the same weight started at its weighted prior (LightGBM boost_from_average =
False; XGBoost's automatic intercept); N the unweighted twin, default start.
Caps: max_delta_step in {0.3, 0.7, 1, 2, 5, uncapped}. Learning rate 0.05, 31 leaves, other settings as released.
Budgets: every fit runs to T_max (LightGBM 600, XGBoost 300 trees) and stores predictions at the checkpoints 60, 120,
..., T_max. B60 = the fixed 60-tree budget of the released pairs; B* = the checkpoint chosen on validation (section 3).
Draws: the full fit rows (used for selection and as a reference) and five 50% row draws h0..h4
(mask = default_rng(10 + s).random(n_fit) < 0.5; any two share about 25% of the rows, against 81% in PREREG_v2).
Public benchmarks: the MULAN train file split 60% fit / 40% validation (seed 42), the MULAN test file as the test set;
draws on the fit rows as above.

3. Selection (validation rows only, raw scores, MAP@K over rows with a positive; full-data fits only)
For each arm and budget separately: B60 selects the cap with the best validation MAP@K at T = 60; B* selects the
(cap, checkpoint) pair with the best validation MAP@K. Ties: the smaller checkpoint, then the smaller cap, uncapped
counting as the largest. K = 7 in every setting (every benchmark has more than 7 labels). Instacart: no selection.

4. Protocol, metrics, resampling
Deployment protocol: per-label isotonic regression with the prior fallback, fitted on the validation rows and applied
to the test rows, identically for both arms; test rows with at least one positive.
Metrics: MAP@K (primary) and the rare-label utility, micro recall@K over the positives of the rarest third of labels
by training prevalence (co-primary). Paired cluster bootstrap, B = 2000, seed 42; clusters = customers on Santander,
rows on the benchmarks and on Instacart (one test row per user).
Secondary metrics, descriptive only: MAP@3, MAP@5, MAP@10, NDCG@K, P@K and PSP@K (normalized propensity-scored
precision, Jain et al. 2016, A = 0.55, B = 1.5, propensities from the full-data unweighted fit's label counts), on
the same calibrated arms and rows. For each: the per-draw point difference twin minus weighted, its minimum, median
and maximum over the draws, the number of positive and negative draws, and the number of draws whose sign agrees
with MAP@K's. No interval, category, margin or decision; no sentence of section 6 is chosen by them.

5. Comparisons and decisions
Primary: each arm at its own selected configuration for the budget ("each arm tuned on its own"):
  Delta_W  = N - W   and   Delta_W0 = N - W0,   positive = the twin leads,
  for each setting, budget (B60, B*) and metric, over the five draws. Instacart: Delta_W0 at its one fixed cell.
Secondary: the twin at the same configuration as the weighted arm (as in PREREG_v2).
Decision per (setting, comparison, budget, metric): the registered categorize() of code/capsel_draws.py, unchanged
(R1 stable twin advantage, R2 weighted advantage, R3 practically equivalent, R4 directional twin advantage, R5
unresolved; "(n = k)" below five draws, incomplete below three). Margins, the same in every setting: 0.005 MAP@K (as
registered in PREREG_v2); 0.02 recall@K for the rare-label utility (three positives of Santander's rare tercile on the
test rows, the smallest difference that is not a single hit or two). No test across draws; no multiplicity
adjustment; the words "significant", "confirmed", "equivalent" are not used for R3.

6. Sentences fixed now (the paper prints the one the category selects; nothing is re-worded after the analysis)
Per comparison (setting, arm, budget, metric):
  R1/R4 "the twin led in every draw"; R3 "the two stayed within the margin in every draw"; R2 "the weighted arm led
  in every draw"; R5 "the direction depended on the draw"; incomplete "too few draws were analysed".
Across settings: a statement "in every setting" only if all settings of that comparison share the category;
otherwise the settings are grouped by category and each group is named; no "at least one setting".
Thesis sentence of the abstract and conclusion, assembled from the categories of the primary comparisons on MAP@K
over the six factorial settings (grouped as above when they differ):
  default start, B60 -> "From the default start with a fixed 60-tree budget the weighted arm {sentence}";
  default start, B*  -> "with its cap and budget chosen on validation it {sentence}";
  weighted-prior start, B* -> "Started at its weighted prior it {sentence}".
  Instacart is reported beside it in its own sentence: "On Instacart, started at its weighted prior, uncapped, with
  60 trees, the weighted arm {sentence}". The rare-label utility is reported in the same form beside each. If W0 is
  R2 in any setting, the abstract says "the weighted arm led its twin when started at its weighted prior" for those
  settings, whatever the rest shows.
Words not used for any outcome: "causes", "explains", "is responsible for" (for the start or the budget), "fails"
without "from the default start", "never", "free", "harmful" without its margin, "replication" for these draws.

7. Relation to the earlier registrations
PREREG_v2's comparison (fixed cap c=2 selected for W, 60 trees, 90% draws) and its categories stand as registered;
this plan adds contrasts, it does not re-decide them. The registered tail test of PREREG_v1 (G3a: uncapped full-data
pair, the twin reranked by alpha ln w_j against the calibrated weighted arm, P@7 and PSP@7, indeterminate) is a
different comparison from the rare-label utility and the descriptive PSP@K here (both arms calibrated, no
reranking); the paper says so where both appear.

8. Execution
Machines: workstation B runs Santander LightGBM, all 108 configurations, with LightGBM held to 20 threads
(OMP_NUM_THREADS, recorded), then Santander XGBoost (nthread 16): the 18 full-data configurations, then the draws at
the configurations that code/factorial_analysis.py --selection-only lists (validation rows of the full-data fits
only; no test row is scored). Workstation A runs the four benchmarks (108 configurations each), then the ten
Instacart configurations on its hash-verified Instacart arrays (8 workers, 1 thread each), and analyses those five
settings; workstation B analyses the two Santander settings. Each setting runs on one machine only; the benchmark
files are checked against their pinned SHA-256 before use. One computation per configuration (the author's decision
of 2026-09-24; deviations row 2 does not apply to this plan). Every run records the code commit, this file's commit,
the machine code, versions, the thread settings and the training-mask hash, and refuses a dirty tree. The analysis
script refuses to run before this file is committed and logs every invocation.
Order and timing: training starts after this file is committed and pushed; the analysis of a setting runs once all
of its configurations are complete. Cut-off for training: 2026-10-01 12:00 JST; a setting with fewer than five draws
by then is analysed with "(n = k)" or reported incomplete; nothing is retrained after the cut-off.
```
