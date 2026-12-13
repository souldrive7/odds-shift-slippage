# PREREG_v6_factorial

Plain-text registration of two extensions of PREREG_v4/v5, filed before any configuration listed here has been
trained and before any Santander, bookmarks or Instacart result of PREREG_v4/v5 has been opened. The code that trains
and analyses them was committed first; this file's commit precedes the first training run.

```text
PREREG_v6_factorial - A milder weight, and the twin started at the weighted prior
Filed: 2026-09-25 (JST), before any configuration below was trained and before any Santander, bookmarks or Instacart
result of PREREG_v4/v5 was opened.

0. What was known at filing (disclosed in full)
(i)   Everything PREREG_v4 and PREREG_v5 section 0 list, and deviations C45-C53.
(ii)  The four PREREG_v4 benchmark results (corel5k, bibtex, corel16k, enron), opened on 2026-09-25. They include the
      twin's per-draw scores and the categories and keep-weight verdicts of W and W0 on four of the five settings of
      2 (a), so the twin side of those comparisons and the reference of 6 (d) are known there. The milder weight and
      the settings of 2 (a) were chosen after these results had been opened: Santander LightGBM as the primary
      setting, the four benchmarks as the cheapest to run; Santander XGBoost, bookmarks and Instacart are left out to
      keep the added training within about a day per workstation beside the registered runs.
(iii) A blind full-paper panel of the restructured paper with a HYPOTHETICAL outcome (2026-09-25): every reviewer named
      the single weight w_j = n_neg/n_pos as the main limitation, and the paired comparison named the confound of start
      and weight in Instacart's cell (no twin started at the weighted prior).
(iv)  Earlier results with w_j = sqrt(n_neg/n_pos), all outside the factorial, single runs, descriptive: on Santander
      the uncapped full-data arm of the paper (C31, C34: raw MAP@7 0.688, calibrated gap to the twin 0.013, and its
      slippage decomposition and within-label AUC) and, at c = 2 on the full data, the pair from the default start
      (twin minus weighted +0.0017) and from margin 0 (-0.0036; C37, C39); weighted_sqrt in PREREG_v2's draw
      directories (C39); on the MULAN benchmarks (earlier split, five learners), the w = sqrt(r) cells counted in C31
      (6 of 55 learner cells cost more than 0.05). An unweighted booster started at margin 0 (N0) exists on Santander
      at c = 2, on the full data (N0 minus W0 -0.0023, inside the margin) and on PREREG_v2's five 90% draws (C37).
      Nothing with this weight in any factorial configuration, nothing on the 50% draws, nothing started at
      logit(pi_j) + ln w_j for this weight, and nothing on Instacart's N0.
(v)   Training logs of PREREG_v4/v5 (wall times, configuration names, exit codes); no score or metric.
(vi)  Outputs of code/factorial_analysis.py may exist for PREREG_v4/v5 settings on both workstations and the project
      drive; none except the four benchmarks' has been opened.

1. Questions
Q1-Q3 of PREREG_v4 for the milder weight w_j = sqrt(n_neg,j/n_pos,j).
Q4 On Instacart, with both arms started at the same point, the weighted arm's prior, does the weight trail, match or
   lead its twin?

2. Settings, arms, draws
(a) Santander LightGBM and the four PREREG_v4 benchmarks (corel5k, bibtex, corel16k, enron), LightGBM, with
    w_j = sqrt(n_neg,j/n_pos,j) on the fitted rows: Wh from the default start (scale_pos_weight = w_j, start
    logit(pi_j)), and W0h started at its weighted prior logit(pi_j) + ln w_j (= logit(pi_j)/2 for this weight),
    implemented by per-row sample weights, w_j on each positive fitted row and 1 on each negative, with the default
    initial score; LightGBM's initial score is then the weighted prior, and the booster equals Wh's started there
    (tests/test_lightgbm_start_rule.py in the code commit this plan follows, for w_j = n_neg/n_pos and
    w_j = sqrt(n_neg/n_pos)). Caps, checkpoints, budgets (B60, B*), draws (full, h0..h4), trainers and every other
    setting exactly as PREREG_v4: 72 configurations per setting, 360 in all. The twin is PREREG_v4's (the same rows,
    caps and checkpoints), not retrained; the arms use the twin's library versions and thread settings, checked from
    run_meta (a mismatch is reported).
(b) Instacart: N0, the unweighted twin started at W0's start (boost_from_average = False; for w_j = n_neg/n_pos the
    weighted prior's logit is 0 for every label with a positive in the draw; for a label without one, W0 and N0 are
    the same booster), uncapped, 60 trees, on PREREG_v4's draws h0..h4 (5 configurations); compared with PREREG_v4's
    W0 at the same cell (fx_w0_cinf_h0..h4).

3.-5. Selection, protocol, metrics, resampling, comparisons and decisions
Exactly as PREREG_v4 sections 3-5 (each arm tuned on its own on the full fit rows; deployment protocol; MAP@7 and
rare-tercile recall@7 co-primary; margins 0.005 and 0.02; categorize() unchanged). (a): Wh and W0h against the twin at
the twin's own selection; the keep-weight rule of C49 applied to Wh and W0h at B*. (b): W0 against N0 at the fixed
cell, Delta = N0 minus W0 on both metrics.

6. Sentences and where they print
The printed forms of C45-C51 and C53 apply. In (a), "every setting" means its five settings, and group names count the
four PREREG_v4 benchmarks ("the four benchmarks", "k of the four benchmarks (names)").
(a) Section 6 prints, after the keep-weight sentence for W and W0 and without repeating its gloss, "With the milder
    weight sqrt(n_neg/n_pos) (Santander LightGBM and the four benchmarks), from the default start the rule keeps {X};
    from the weighted prior it keeps {Y}.", {X} and {Y} in C53's forms. Any R2 of Wh or W0h, on either utility at
    either budget, prints in Section 6 as "With the milder weight the weighted arm led its twin in every draw on
    {utility} {from the default start | from its weighted prior} at {budget} on {S}", further groups joined by "; on
    {utility} ...", ending with a period. The headline and rare-label statements
    for (a), in C45's forms, and every category of (a) are printed in the supplement. The body's category table adds
    a kept column for (a), with the marks of C51 (4) in the rows of the five settings and an en dash elsewhere.
(b) Section 6 prints, after PREREG_v5's Instacart sentences, "On Instacart, with both arms started at the weighted
    arm's prior, the weighted arm {p}." and "On Instacart's rare-tercile recall@7, with both arms started at the
    weighted arm's prior, the weighted arm {p}.", {p} in C45's predicate forms with "(n = k)"; the body's category
    table adds a row for W0 against N0, with an en dash in both kept columns.
(c) One change to C46 (4), so that Instacart's start comparison is read beside a twin with the same start:
    - When the start sentence names Instacart among the settings where the weight led its twin from its weighted
      prior, its first sentence ends "; on Instacart, with both arms started there, the weight {p}." with {p} for
      W0 against N0 on MAP@7 in C45's predicate forms and "(n = k)", whatever its category. This prints wherever the
      start sentence prints (abstract, Introduction, Contributions, Conclusion).
    - Its second sentence ("Whether a class weight pays therefore depends on where the booster starts.") counts
      Instacart among the settings of its condition only if W0 against N0 on MAP@7 is R2 (with or without
      "(n = k)").
(d) The abstract prints, after the keep-weight sentence, "The milder weight sqrt(n_neg/n_pos), run on five of these
    settings, gave the same verdicts there." when, for each of the five settings and each start, the verdict for
    Wh/W0h is decided and equals that for W/W0; otherwise "With the milder weight sqrt(n_neg/n_pos) (five settings),
    from the default start the rule keeps {X}; from the weighted prior it keeps {Y}.", in C53's forms. When (d)
    prints, the fixed sentence of C50 (d) is not printed.
(e) The Limitations state: "In the factorial only Instacart has a twin started at the weighted arm's prior; elsewhere a
    lead from the weighted prior does not separate the weight from the start." and extend C51 (1)'s timing statement:
    PREREG_v6, C52 and C53 were filed after the four smaller benchmarks' results and before any other.
The abstract stays within 250 words: first by C47 (4) (only unregistered text is shortened); if it still exceeds 250
words, the sentence of (d) moves to Section 6 and the Conclusion.

7. Relation to the earlier registrations
PREREG_v4 and PREREG_v5 and their categories stand as registered. This plan adds arms; adds the sentences of 6 (a),
(b), (d) and (e) to Section 6, the abstract (after C50 (c), in place of C50 (d) when it prints), the Limitations and
the tables; and changes one rule, the Instacart part of C46 (4) (6 (c)). Wh and W0h enter no sentence of C46 (4), no
headline and not PREREG_v4's override. The keep-weight verdict for n_neg/n_pos, including Instacart's, uses
PREREG_v4's twin as before.

8. Execution
(a) Santander LightGBM on workstation B after PREREG_v4's Santander XGBoost, with the trainer and thread settings of
PREREG_v4's Santander LightGBM runs (see C52: the effective thread count is LightGBM's default, the physical core
count); the four benchmarks on workstation A after (b), with PREREG_v4's benchmark settings (14 workers of one thread
each). (b) on workstation A after PREREG_v5's Instacart configurations, with 8 workers of one thread each, as
PREREG_v4's Instacart runs. Expected durations (estimates, not rules): (b) under a day, the four benchmarks a few
hours, Santander LightGBM about a day. Each setting on one machine; one computation per configuration;
provenance and dirty-tree refusal as before; the analysis runs with --plan prereg/PREREG_v6_factorial.md once a
setting's configurations are complete. Cut-off for training: 2026-10-02 12:00 JST; a setting with fewer than five
draws by then is analysed with "(n = k)" or reported incomplete; an arm whose six full-data configurations are not all
complete has no selection and is reported incomplete; nothing is retrained after the cut-off.
```
