# PREREG_v1 — pre-registration of the post-T analyses (ECIR 2027 Submission 75)

To be committed by the mothership session as `prereg/PREREG_v1.md` in souldrive7/odds-shift-slippage-dev, branch ecir27, BEFORE any governed run (G1a, G3a, XGB-default, P4). Self-registered in a private repository; not a third-party registry.

## 0. Relation to existing registrations (reference by commit hash and heading, not line number)

| Item | Record | Commit | Time (JST) | Branch |
|---|---|---|---|---|
| T1–T7 decision rules | docs/ecir_plan.md "2026-09-15 PRE-REGISTRATION OF THE PRE-FREEZE EXPERIMENTS" | 189925a91f29055544609bd82760205f32222059 | 09-15 18:03 | ecir27 and all work branches |
| Amendment (denormals to zero for T1; double computation on AW; T2 on EB with hash-dependent handling; add T1b, T5b) | docs/ecir_plan.md "2026-09-15 AMENDMENT TO THE PRE-REGISTRATION" | cdb68442bac95af5c676fb3ca512192c925c018d | 09-15 19:16 | ecir27 and all work branches |
| T1 result, judgement (b) | "2026-09-15 RESULT T1" | 8bcb26674f9594ed40a1931e323ed3aaaee34ab2 | 09-15 23:11 | ecir27 |
| T4 and T6 results | "2026-09-15 RESULTS T4 AND T6" | 94eac341d5a9a5dfcd04ae87f4ac662953033f17 | 09-15 20:07 | e46-derived (not yet merged into ecir27) |
| T3 stricter guard (1-label retrain, byte-identical predictions) | commit message + code/santander_train/customer_ids.py docstring | 93e6d09f7dd5c59ee527cf362e3f7fdebd5c7807 | 09-15 19:31 | — |

Rules:
- T1–T7 (incl. T1b, T5b) are governed by 189925a + cdb6844 only. PREREG_v1 does not change their rules, margins or bootstrap schemes.
- Both registrations precede every T result (first result 20:07).
- The T3 guard in 93e6d09 is stricter than registered; it is recorded here as a documented strengthening, not a deviation that relaxes a rule.
- The author's decision to relax double computation "when other work has priority" (09-15 night) must be appended to docs/ecir_plan.md and committed BEFORE this file; any T run that used the relaxation is listed in `prereg/deviations.md`.
- T5b: a 20-label smoke test (24% of cells at exactly 1.0) was seen before the full run. T5b is therefore reported with the flag "prior information seen (smoke test)".
- P2 (common weight) from the earlier draft is withdrawn: it duplicates T5/T5b.
- Before the paper cites T4/T6, merge e46-derived into ecir27; cite by commit hash.

## 1. Global rules for the items registered here (G1a, G3a, XGB-default, P4)

| Rule | Value |
|---|---|
| Primary protocol | test-split: calibration = random 30% of test rows (seed 42), evaluation = remaining 70%, rows with ≥1 positive. Deployment protocol = secondary replication |
| Primary metric | MAP@7 (`topk_metrics.row_metrics`) |
| Tie rule | stable argsort by column index; sensitivity = 5 random column permutations (seeds 0–4) |
| Resampling | paired bootstrap B=2000, seed 42. Santander: customer-cluster bootstrap using the customer IDs from `code/santander_train/customer_ids.py` (T3 guard) if available at run time; otherwise row bootstrap with SE × √2.7 (stated). Instacart: row = user |
| Margin δ | Santander 0.005 MAP@7. Instacart: 2 × seed SD of the repaired arm from `instacart_seeds.json`, entered as a number at commit time |
| Test per contrast | minimum-effect test (H0 |Δ| ≤ δ) and TOST (H0 |Δ| ≥ δ) in one α slot → supported / equivalent / inconclusive; achieved power reported |
| Multiplicity | F1 = {G1a primary, G3a primary Santander}: Holm α=0.05. F2 = secondary contrasts, interpreted only if F1 passes; else exploratory. XGB-default and P4 are descriptive (no tests) |
| Confirmatory | this file's commit precedes the result JSON `_meta.generated_at`; decision applied by script |
| Deviations | `prereg/deviations.md`; crashed run rerun once with same seed; changes after commit → exploratory |
| Abstract | confirmatory PASS or stated FAIL only; seen numbers labelled exploratory in Supp. Table S-P |

## 2. XGB-default (descriptive, report-only)

Question: are saturation and slippage of the Santander XGBoost pair specific to reg_lambda=0, min_child_weight=1e-3? No directional prediction.
Arms: XGB-w-def and XGB-0-def with library defaults reg_lambda=1, min_child_weight=1 ("library defaults"; effects not attributed to λ alone); T=60, η=0.05, lossguide 31 leaves, max_bin 255, hist, seed 42, nthread 16, base_margin = logit(train prior) in both arms. xgboost version must equal the λ=0 run.
Quantities: MAP@7 raw / inversion / per-label iso (prior) / pooled iso; σ = share of weighted cells at exactly 1.0 (float32); R_inv = (inv − S raw)/(N raw − S raw); ρ = median_j median_i(m^w − m^0)/ln w_j; b_j and share at search bound; max margin; within-label AUC; odds-shift share.
Interpretation (first match): E N raw − S raw < 0.05 → nothing to decompose (single run). A σ ≤ max(1e-4, σ_N) and R_inv ≥ 0.5 → XGBoost slippage specific to λ=0. B σ ≤ max(1e-4, σ_N) and R_inv < 0.5 → removing ties does not realize the promised shift (report ρ). C max(1e-4, σ_N) < σ < 1e-2 → partial, no causal reading. D σ ≥ 1e-2 → robust to library defaults. "Borderline" if the bootstrap CI straddles a threshold.
State: min_child_weight is a hessian sum scaled by w in the weighted arm. LightGBM pairs already use library defaults except T and η (dump booster params for one label to the supplement).

## 3. G1a non-separable repair (confirmatory, one draw)

Question: does a row-dependent calibrator fitted on calibration rows recover order that separable maps cannot?
Stacker: per-label L2 logistic regression; features (a) own-label isotonic score logit, cross-fitted identically on calibration and evaluation rows (5 folds, seed 42; evaluation rows use the fold-average), (b) own-cell flag 1[p=1.0], (c) row max logit, (d) row saturated share, (e) row context: all 24 clipped logits (Santander) / rank-32 randomized PCA fitted on calibration rows, random_state 42 (Instacart). Logit clip [float32 floor, 17.33 nat]; standardization from calibration rows; C ∈ {0.01, 0.1, 1, 10} by out-of-fold log-loss inside the calibration split (Instacart: 400 labels with ≥20 positives, seed 42), ties → smaller C; dead labels → prior; 1–19 positives or non-convergence (lbfgs, 1000 iter) → isotonic (counts reported); row cap 1e6 (seed 42).
Arms: S raw, S+iso, S+stacker, S+sepLR (features a,b only), N+iso, N+stacker; descriptive S-margin+stacker.
Data: Santander canonical pair (draw = released pair only). Additional draws are exploratory if run.
Primary (F1): C4 = MAP@7(S+stacker) − MAP@7(S+sepLR), Santander, test-split.
Secondary (F2): C1 = S+stacker − S+iso; C2 = N+stacker − S+stacker; C3 = N+stacker − N+iso; deployment protocol; Instacart.
Descriptive: tied-cell AUC (exactly 0.5 under any separable map; code check; number of tied pairs reported); share of saturated within-row pairs reordered.
Printed sentences: C4 supported → "a row-dependent stacker adds [Δ][CI] MAP@7 over a separable model fitted the same way: part of the slippage is order stored across labels that only a non-separable map reaches." C4 equivalent → "no pre-registered row-dependent stacker improves on a matched separable model by more than 0.005 MAP@7." C2 supported → "given the same stacker, LGBM-0 stays ahead by [Δ][CI]; this loss is not recoverable by a per-label logistic stacker with row context." Inconclusive → stated as such. The phrase "information loss" is used only for cells stored at exactly equal float32 values.

## 4. G3a tail utility (confirmatory)

Question: does the per-label training weight buy tail utility that inference-time reranking of the unweighted model does not?
W: S+iso (primary). WGB+iso and S+stacker secondary if available. S raw and S+inversion descriptive only.
Frontier from N+iso (N raw as sensitivity): s = logit(p) + α ln w_j, α ∈ {0, 0.1, …, 1.0}; α ∈ {1.25, 1.5} labelled policy extension; also p/π_j (Jain A=0.55, B=1.5 from train counts) and p·w_j.
α* chosen on the calibration split: maximize PSP@7 subject to P@7 ≥ P@7(W) − 0.001.
Primary (F1): on evaluation rows, Santander, the pair (ΔP@7, ΔPSP@7) = N+iso rerank(α*) − W with the partition test on each metric.
Decisions: H_dom (ΔP@7 not below −δ_P=0.001 by TOST and ΔPSP@7 supported > 0) → "an unweighted model reranked at inference time matches the weighted model on P@7 and exceeds it on PSP@7; the weight buys no tail utility that reranking does not." H_trade (W better on PSP@7 at equal P@7) → abstract conditional: "the weight trades precision for propensity-scored tail utility not reached by reranking." W ahead on both → "weighted training plus calibration yields utility not attainable by reranking the unweighted model; the mechanism is not identified." Otherwise indeterminate.
Secondary: Instacart (F2). Descriptive: PSP_w@7 (π ∝ 1/w, labels with N_j ≥ 10), tail recall@7, coverage@7, exposure Gini (Santander tail = 8 labels, descriptive), full frontier with CIs.
Threats stated: Jain propensity model critique (Schultheis et al. 2022); Instacart top-4000 is the tail of the head; ties in S.

## 5. P4 odds-share stability (descriptive, if CPU is idle)

Seeds 3–5 of the Santander LightGBM pair; report the odds-shift share with the seed range. The abstract uses a range or "about one fifth", not a point value. Labelled stability replication (bounds informed by seen seeds 0–2).

## 6. Paper wording (fixed)

> Before computing the corresponding results, we committed written analysis plans (hypotheses, primary contrast, margin, decision rule) to our development repository; each plan's commit precedes the result files it governs, and the anonymized repository preserves these commits. The plans were self-registered rather than filed with a third-party registry. Results seen before registration are labelled exploratory (Supp. Table S-P), and deviations are listed there.

Check that the anonymous mirror preserves commit history; otherwise list plan-file SHA-256 and commit hashes in the supplement.
