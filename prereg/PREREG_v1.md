# PREREG_v1 — analysis plans for the post-T experiments (ECIR 2027 submission, branch `ecir27`)

Committed before any run it governs (G1a, G3a, XGB-default, P4). Self-registered in the private development
repository, not filed with a third-party registry. Source: the external audit session's draft
`docs/audits/cowork_2026-09-15/PREREG_v1_scoped_2026-09-16.md`, adopted with the changes listed in §7.

## 0. Relation to the earlier registrations (cite by commit hash and heading, not by line number)

| Item | Record (heading in `docs/ecir_plan.md` unless noted) | Commit | Time (JST) |
|---|---|---|---|
| T1–T7 decision rules | "2026-09-15 PRE-REGISTRATION OF THE PRE-FREEZE EXPERIMENTS" | 189925a91f29055544609bd82760205f32222059 | 09-15 18:03 |
| Amendment (flush subnormal floats in T1; double computation on AW; T2 on EB with hash-dependent handling; T1b, T5b added) | "2026-09-15 AMENDMENT TO THE PRE-REGISTRATION" | cdb68442bac95af5c676fb3ca512192c925c018d | 09-15 19:16 |
| T4 and T6 results | "2026-09-15 RESULTS T4 AND T6" (branch `e46-derived`, merged into `ecir27` before the paper cites them) | 94eac341d5a9a5dfcd04ae87f4ac662953033f17 | 09-15 20:07 |
| T1 result, outcome (b) | "2026-09-15 RESULT T1" | 8bcb26674f9594ed40a1931e323ed3aaaee34ab2 | 09-15 23:11 |
| Relaxation of the double computation; T5 result; T1 Santander result | "2026-09-15 AUTHOR DECISION ON THE DOUBLE COMPUTATION", "RESULT T5", "RESULT T1, SANTANDER" | 8edf50fba4c612f8cc1d39692ee4d42370195aff | 09-15 23:47 |
| T3 stricter guard (one label retrained, byte-identical test column) | commit message and `code/santander_train/customer_ids.py` docstring | 93e6d09f7dd5c59ee527cf362e3f7fdebd5c7807 | 09-15 19:31 |

Rules:
- T1–T7 (with T1b and T5b) stay governed by 189925a and cdb6844 alone; this file changes none of their rules,
  margins or resampling schemes. Both registrations precede every T result (first result 09-15 20:07).
- The T3 guard of 93e6d09 is stricter than registered; it is a documented strengthening, not a relaxation.
- The author's relaxation of the double computation was committed (8edf50f) before this file; every run that used it
  is listed in `prereg/deviations.md`.
- T5b is reported with the flag "prior information seen (smoke test)": a 20-label smoke test left 24% of cells at 1.0.
- Withdrawn from the source draft: P2 (common weight; duplicates T5/T5b). Not registered: C1 (per-label negative
  downsampling with recalibration); it is not run before the freeze and appears in the paper only as an open question.

## 1. Global rules for G1a, G3a, XGB-default and P4

| Rule | Value |
|---|---|
| Primary protocol | test-split: calibration = random 30% of the test rows (`numpy.random.default_rng(42)`), evaluation = the other 70%, rows with at least one positive. The deployment protocol is a secondary replication |
| Primary metric | MAP@7 from `code/topk_metrics.row_metrics` (G3a also P@7 and PSP@7, §4) |
| Tie rule | stable argsort, ties by label column index; sensitivity for each primary contrast: 5 random column permutations (seeds 0–4) |
| Resampling | paired bootstrap, B = 2000, seed 42. Santander: customer-cluster bootstrap with the customer ids written by `code/santander_train/customer_ids.py` after both of its guards pass. If those ids are not available at run time, the Santander contrast uses a row bootstrap and is reported as exploratory. Instacart: one test row per user, so the row bootstrap is a user bootstrap |
| Margin δ | Santander 0.005 MAP@7. Instacart 0.0015 MAP@7 = 2 × the larger seed SD of the two repaired arms in `instacart_seeds.json` (S 0.0000768, N 0.000739). The same rule gives 0.0057 on Santander (S 0.00283), consistent with its 0.005 |
| Decision per contrast Δ | "supported" if the bootstrap one-sided p-value of H0: Δ ≤ δ (or Δ ≥ −δ for the registered direction) is below its Holm-adjusted α; "equivalent" if the 90% percentile interval lies inside (−δ, +δ); otherwise "inconclusive". The achieved power to detect 2δ (from the bootstrap SE) is reported |
| Multiplicity | F1 = {G1a primary (C4, Santander), G3a primary (Santander)}: Holm at α = 0.05. F2 = the secondary contrasts, interpreted only if the corresponding F1 contrast is supported or equivalent, otherwise exploratory. XGB-default and P4 are descriptive (no tests) |
| Computation | F1 contrasts: computed twice on AW with identical results, or once on EB. Descriptive items: once |
| Confirmatory condition | this file's commit precedes the result file's `_meta.generated_at`; the result file records `_meta.prereg_commit`; the decision is applied by the script, not by hand |
| Cutoff | results generated after 2026-09-24 23:59 JST are not reported before the 09-26 freeze |
| Deviations | `prereg/deviations.md`. A crashed run is rerun once with the same seed. Any change to a rule after this commit makes the affected item exploratory |
| Abstract | confirmatory outcomes only, stated as supported / equivalent / inconclusive; numbers seen before registration are labelled exploratory in Supp. Table S-P |

## 2. XGB-default (descriptive, report only)

Question: are the saturation and the slippage of the Santander XGBoost pair specific to the released settings
reg_lambda = 0, min_child_weight = 0.001? No directional prediction.

Arms: XGB-w-def and XGB-0-def with the library defaults reg_lambda = 1, min_child_weight = 1 (reported as "library
defaults"; effects are not attributed to λ alone). Everything else as the released pair: T = 60, η = 0.05, lossguide
with 31 leaves, max_bin 255, hist, seed 42, nthread 16, per-row base margin logit(training prior) in both arms,
xgboost 3.2.0. Implementation: `train_matched_pair_xgb.py` gains `--reg-lambda` and `--min-child-weight` (defaults =
the released values); output directory `outputs_matched_pair_xgb_default`.

Quantities: MAP@7 raw, analytic inversion, per-label isotonic (prior fallback), pooled isotonic; σ = share of weighted
cells at exactly 1.0 (float32); R_inv = (inversion − S raw)/(N raw − S raw); ρ = median over labels of the median over
rows of (m^w − m^0)/ln w_j; b_j and the share at the search bound; max margin; within-label AUC; odds-shift share.

Interpretation (first match): E: N raw − S raw < 0.05 → nothing to decompose. A: σ ≤ max(1e-4, σ_N) and R_inv ≥ 0.5 →
the XGBoost slippage is specific to the released settings. B: σ ≤ max(1e-4, σ_N) and R_inv < 0.5 → removing ties does
not realize the promised shift (report ρ). C: max(1e-4, σ_N) < σ < 1e-2 → partial, no causal reading. D: σ ≥ 1e-2 →
robust to library defaults. "Borderline" when the bootstrap interval of σ or R_inv straddles a threshold.
Stated: min_child_weight is a hessian sum, scaled by w in the weighted arm. The LightGBM pairs already use library
defaults except T and η (the booster parameters of one label are dumped to the supplement).

## 3. G1a — non-separable repair (confirmatory, one draw)

Question: does a row-dependent calibrator fitted on calibration rows recover order that separable maps cannot?

Stacker: per-label L2 logistic regression on (a) the own-label isotonic score logit, cross-fitted identically on
calibration and evaluation rows (5 folds, seed 42; evaluation rows use the fold average); (b) the own-cell flag
1[p = 1.0]; (c) the row maximum logit; (d) the row share of saturated cells; (e) row context: all 24 clipped logits
(Santander) / a rank-32 randomized PCA fitted on calibration rows, random_state 42 (Instacart). Logits clipped to
[float32 floor, 17.33 nat]; standardization from calibration rows; C ∈ {0.01, 0.1, 1, 10} by out-of-fold log-loss
inside the calibration split (Instacart: 400 labels with ≥ 20 positives, seed 42), ties → smaller C; labels without
calibration positives → prior; 1–19 positives or non-convergence (lbfgs, 1000 iterations) → isotonic (counts
reported); at most 1e6 calibration rows (seed 42).

Arms: S raw, S+iso, S+stacker, S+sepLR (features a and b only), N+iso, N+stacker; descriptive S-margin+stacker.
Data: the released Santander pair only. Further draws, if run, are exploratory.

Primary (F1): C4 = MAP@7(S+stacker) − MAP@7(S+sepLR), Santander, test-split, direction Δ > 0.
Secondary (F2): C1 = S+stacker − S+iso; C2 = N+stacker − S+stacker; C3 = N+stacker − N+iso; the deployment protocol;
Instacart (run only if it finishes before the cutoff).
Descriptive: tied-cell AUC (exactly 0.5 under any separable map; code check; number of tied pairs reported); share of
saturated within-row pairs reordered.

Sentences printed by outcome: C4 supported → "a row-dependent stacker adds [Δ] [CI] MAP@7 over a separable model fitted
the same way: part of the slippage is order stored across labels that only a non-separable map reaches." C4 equivalent
→ "no pre-registered row-dependent stacker improves on a matched separable model by more than 0.005 MAP@7." C2
supported → "given the same stacker, LGBM-0 stays ahead by [Δ] [CI]; this loss is not recoverable by a per-label
logistic stacker with row context." Inconclusive → stated as such. "Information loss" is used only for cells stored
at exactly equal float32 values.

## 4. G3a — tail utility (confirmatory)

Question: does the per-label training weight buy tail utility that inference-time reranking of the unweighted model
does not?

W = S+iso (primary); WGB+iso and S+stacker secondary if available; S raw and S+inversion descriptive only.
Frontier from N+iso (N raw as sensitivity): s = logit(p) + α ln w_j with α ∈ {0, 0.1, …, 1.0}; α ∈ {1.25, 1.5}
labelled as a policy extension; also p/π_j and p·w_j.
PSP@7: normalized propensity-scored precision (Jain et al. 2016), propensity π_j = 1/(1 + C (N_j + B)^(−A)) with
A = 0.55, B = 1.5, C = (ln N − 1)(B + 1)^A, N_j the training positives of label j and N the training rows; each row's
PSP@7 is divided by the best achievable PSP@7 of that row.
α* is chosen on the calibration rows: maximize PSP@7 subject to P@7(α) ≥ P@7(W) − 0.001; ties → smaller α.

Primary (F1): on the evaluation rows, Santander, the pair (ΔP@7, ΔPSP@7) = N+iso reranked at α* − W.
Decisions: H_dom (ΔP@7 not below −0.001 by TOST and ΔPSP@7 supported > 0) → "an unweighted model reranked at inference
time matches the weighted model on P@7 and exceeds it on PSP@7; the weight buys no tail utility that reranking does
not." H_trade (W better on PSP@7 at equal P@7) → the abstract is made conditional: "the weight trades precision for
propensity-scored tail utility not reached by reranking." W ahead on both → "weighted training plus calibration yields
utility not attainable by reranking the unweighted model; the mechanism is not identified." Otherwise indeterminate.
Secondary (F2): Instacart. Descriptive: PSP_w@7 (π ∝ 1/w on labels with N_j ≥ 10), tail recall@7, coverage@7, exposure
Gini (Santander tail = 8 labels), the full frontier with intervals.
Threats stated: the critique of the Jain propensity model (Schultheis et al. 2022); the Instacart top-4,000 labels are
the tail of the head; ties in S.

## 5. P4 — odds-share stability (descriptive, when CPU is idle)

Three further 90% train-row draws of the Santander LightGBM pair (subsample seeds 3, 4, 5; the released draws are
0–2), each arm trained with the released configuration. Reported: the odds-shift share over draws 0–5 as a range. The
abstract uses a range or "about one fifth", not a point value. Labelled a stability replication whose expectation was
informed by draws 0–2.

## 6. Paper wording (fixed)

> Before computing the corresponding results, we committed written analysis plans (hypotheses, primary contrast,
> margin, decision rule) to our development repository; each plan's commit precedes the result files it governs. The
> review mirror is a single anonymous snapshot, so Supp. Table S-P lists every plan file with its SHA-256 and the
> commit order. The plans were self-registered rather than filed with a third-party registry. Results seen before
> registration are labelled exploratory in Supp. Table S-P, and deviations are listed there.

## 7. Changes from the source draft

1. Instacart δ fixed at 0.0015: the literal rule (2 × seed SD of the repaired weighted arm) gives 0.00015, too small for
   an equivalence decision to be reachable; the larger of the two repaired arms is used, which reproduces the
   Santander margin.
2. The row-bootstrap inflation "SE × √2.7" is removed (no source for 2.7): without customer ids a Santander contrast is
   exploratory.
3. The decision rule is written as explicit bootstrap tests; the F2 gate follows the F1 outcome of the same item.
4. §6: the anonymous mirror keeps no commit history (one anonymous commit), so the supplement lists plan hashes.
5. §0 adds the T5 / relaxation commit; C1 is recorded as not registered.
6. P4 draws are defined (subsample seeds 3–5); XGB-default names its implementation and output directory.
7. A result-generation cutoff (09-24) is added.
