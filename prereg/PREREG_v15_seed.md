# PREREG_v15_seed

Plain-text plan of a post-result sensitivity analysis, filed on 2026-10-01 (JST) after every result of PREREG_v1-v13 had been
opened (C1-C90) and after a feasibility pilot of five cells (section 0), before any registered cell was retrained under a
second seed. Self-registered; nothing here is confirmatory or replaces a registered verdict. Code committed first.

```text
PREREG_v15_seed - a second learner seed at the registered cells: (a) Santander LightGBM, where the seed re-samples the
bin boundaries; (b) the benchmarks, where the fit is expected to be seed-invariant (a determinism check)
Filed: 2026-10-01 (JST), before any configuration below was trained.

0. What was known at filing
(i)   Everything PREREG_v11-v13 section 0 list, C1-C90, every opened result (Table 1, Supp. S-G to S-Z), and the Limitations
      sentence of the ECIR submission "Independent seeds were not run."
(ii)  The pilot of 2026-10-01 05:23-05:32 UTC (not registered; scratch outputs; deviation C91): with random_state 2 instead
      of 42, LightGBM reproduced enron and corel5k (fx_n_c2_full and fx_w_c1_h0 at 60 and 600 trees) byte for byte, and
      Instacart's unweighted arm on its first three labels (full rows) byte for byte; XGBoost reproduced Santander
      fx_n_c5_h0/T60 byte for byte (content SHA-256 613ce3fce62d7168); LightGBM on Santander fx_n_c2_h0/T60 did not
      (registered 29b9eaa565fb1bcd, seed 2 30b8362dba1bdfa6; 82% of test cells changed by at most 0.046, 24% of rows
      changed their top-7 list).
(iii) The mechanism (LightGBM 4.6.0, XGBoost 3.2.0): with no bagging, feature_fraction 1.0 and force_row_wise, LightGBM
      uses random_state only to sample at most bin_construct_sample_cnt = 200,000 rows for the bin boundaries, so a fit on
      fewer rows is seed-invariant (the four benchmarks; bookmarks, 87,856 rows; Instacart, 131,209 rows) and Santander's
      draws (4.1 M rows) and full fit (8.2 M rows) are not; XGBoost's hist method without subsampling does not read the
      seed. The expected outcome of (b) is therefore byte identity; (a) has no predicted outcome.
(iv)  Instacart's registered fixed cell is not retrained: 27.6 h per full-data arm on workstation B (run_meta
      total_fit_sec), out of reach before the submission closes.
(v)   Wording: "a second learner seed", "seed sensitivity"; never "independent replication", "independent seeds" or
      "independent training sets": the rows, draw masks, caps, trees, calibration and rule are the registered ones.

1. (a) Santander LightGBM at the registered cells (workstation B, the machine of the registered runs)
Retrain with random_state 2 (--seed 2), the same features cache, the same rows and the same five 50% draw masks (h0..h4,
seeds 10-14) plus the full fit, each configuration to its registered cell's checkpoint only:
  W   fx_w_c2     T60   (B60 and B*: PREREG_v4's selection)
  W0  fx_w0_c5    T60   (B60)          fx_w0_cinf  T600  (B*)
  N   fx_n_c5     T60   (B60)          fx_n_c0.7   T420  (B*)      [the own-tuned twin]
  N0  fx_n0_c2    T60   (B60)          fx_n0_c5    T600  (B*)      [PREREG_v11's tuned same-start twin]
42 fits (7 configurations x 6), about 4 h. Output root outputs_factorial_lgbm_v15_seed2 (run_meta records random_state 2,
plan PREREG_v15, machine B). Analyses (factorial_analysis.py, fixed mode, --flat-layout with the cell's T directory in the
template, customers resampled, eps as PREREG_v4, five draws), six contrasts:
  B60: W - N (c2/60 vs c5/60); W0 - N (c5/60 vs c5/60); W0 - N0 (c5/60 vs c2/60)
  B*:  W - N (c2/60 vs c0.7/420); W0 - N (cinf/600 vs c0.7/420); W0 - N0 (cinf/600 vs c5/600)
The same rule, margins and categories R1-R5 as PREREG_v4 section 6 (and PREREG_v11 section 4 for W0 - N0). Each contrast is
reported as: seed-42 category (the registered file) | seed-2 category | seed-2 median difference and the range of the five
draws' point estimates, for MAP@7 and rare-tercile recall@7 (12 categories in all). The keep verdict of each start (W, W0)
under seed 2 is read with the registered rule from the seed-2 B* categories exactly as PREREG_v4 reads it from the seed-42
ones (2 keep verdicts).

2. (b) The benchmarks: a determinism check against the registered files (workstation A)
Retrain with random_state 2 the registered cells of corel5k, bibtex, corel16k and enron (W, W0, N at PREREG_v4's B60 and
B* selections; N0 at PREREG_v11's; the cells PREREG_v13 section 1 lists, full fit and h0..h4) and, on bookmarks, one cell
(fx_n_c5, h0). Compare each (configuration, draw, T) predictions file with the registered file by content SHA-256
(capsel_draws.load). Report the count identical / compared. A cell that differs is reported as such and the six
contrasts of section 1 are then computed for that dataset with the seed-2 files; nothing else changes.

3. What prints and where (fixed now; scripts/make_seed_display.py, committed with this plan, before any result is read)
Macros (publications/shared/figures/seed_numbers.tex): \nSeedContrasts (6), \nSeedCategories (12), \nSeedCatSame,
\nSeedKeeps (2), \nSeedKeepSame, \nSeedBenchCells, \nSeedBenchIdentical, and the sentence \nSeedSentence. The supplement
gets one table (S-AA): the six contrasts of section 1 as above, and one paragraph with (b)'s count and the pilot's hashes.
The body prints \nSeedSentence{} once, in the Limitations, in place of "Independent seeds were not run.":
  all unchanged:  "A second learner seed changes nothing but LightGBM's bin-boundary sample on Santander (the other fits
                   are deterministic given their rows: \nSeedBenchIdentical{} of \nSeedBenchCells{} registered benchmark
                   cells reproduced byte for byte), and there it left every registered category and keep verdict unchanged
                   (\Supp{S-AA})."
  otherwise:      "... and there it left \nSeedCatSame{} of \nSeedCategories{} registered categories and \nSeedKeepSame{} of
                   \nSeedKeeps{} keep verdicts unchanged (\Supp{S-AA})."
  (b) not identical: the parenthesis ends "reproduced byte for byte; the rest: \Supp{S-AA})" and the benchmark contrasts
                   join the table.
  (a) not run:    "The fits are deterministic given their rows except for LightGBM's bin-boundary sample on Santander
                   (...); a second seed there was not run."
  (b) not run:    the parenthesis is omitted.
Any line the sentence costs on page 12 is paid inside the Limitations by free text only; no registered sentence, macro,
Table 1 value, margin, rule or category changes whatever the outcome. A changed category or verdict under seed 2 is
reported as seed sensitivity, never as a new verdict.

4. Code (committed before this plan)
code/santander_train/train_matched_pair.py: --plan prereg/PREREG_v15_seed.md accepts the PREREG_v4, v9 and v11
configurations in one invocation when --seed differs from 42 and --checkpoints is given; under every other plan a
registered run (--machine-code) refuses a seed other than 42. code/mulan_factorial.py: a --seed option (default 42, the
registered value) carried into every label's LightGBM random_state and into run_meta; under PREREG_v15 any PREREG_v4, v5,
v8 or v11 configuration of any dataset may run with another seed, and under every other plan another seed is refused.
code/factorial_analysis.py: PREREG_v15 in PLANS and in the path-template guard. Tests: tests/test_v15_seed.py.

5. Missing runs and opening
Group (a) must finish by 2026-10-03 12:00 JST and group (b) by 2026-10-02 12:00 JST; a group not finished is reported as
not run and \nSeedSentence prints only what was run. Each group is opened once, after a deviation that records its files'
SHA-256 is committed (C92 for (a), C93 for (b)). Results that are partial or unexplained are not used.
```
