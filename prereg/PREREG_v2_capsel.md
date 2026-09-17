# PREREG_v2_capsel

Plain-text registration. Decisions recorded with it: W0 arm run as a secondary (Q1), deployment protocol primary (Q2).

```text
PREREG_v2_capsel — Training-level replication of the validation-selected-cap comparison
Status: written 2026-09-17, approved by the author 2026-09-18; governs only runs whose outputs are generated after this file's commit.
Prior information disclosed: the full-data test-split gaps at the selected caps (Santander LightGBM c=2:
+0.0146; Instacart c=5: +0.0363; row bootstrap) and the full-data validation raw MAP@7 by cap were known
before this plan (deviation C22). No deployment-protocol twin value, no capped draw, no Santander XGBoost
c=2 twin value and no W0 (start-at-weighted-prior) value had been computed.

1. Question
Under a pre-specified deployment utility (MAP@7), does a per-label class weight w_j = n_-,j/n_+,j improve a
one-vs-rest gradient-boosted ranker over its same-cap unweighted twin, when both arms share training rows,
features, labels, validation rows, calibration rows, evaluation rows, leaf-step cap, learner configuration,
library version, machine, thread count, initial-score rule, score representation (float32 probabilities),
calibrator family, fallback policy and tie rule, and the cap is selected by the registered rule T6?

2. Settings (fixed caps for Experiment A = the full-data T6 selections)
S1 Santander LightGBM, c = 2.  S2 Santander XGBoost, c = 2.  S3 Instacart LightGBM, c = 5.
Configuration as released: T = 60 trees, eta = 0.05, 31 leaves (XGBoost: lossguide, max_leaves 31,
max_bin 255, reg_lambda 0, min_child_weight 1e-3), no row/column subsampling inside the booster,
seed 42. Initial score: logit of the training prevalence of the drawn rows for both arms (LightGBM
boost_from_average; XGBoost per-row base margin), as released.

3. Arms
W  = weighted, w_j = n_-,j / n_+,j computed on the drawn training rows, default initial score.
N  = unweighted twin, same cap, same initial-score rule.
W0 = weighted as W, initial score at the weighted prior logit(pi_j) + ln w_j (= 0 for this weight):
     LightGBM boost_from_average = False; XGBoost automatic intercept (no base margin).

4. Training draws
Draw s in {0,1,2,3,4}: mask = numpy.random.default_rng(s).random(n_train) < 0.9 over the released training
rows (row level; Santander rows are customer-months, Instacart one row per user). The masks equal those of
the released uncapped draws. Validation rows, test rows, the calibration/evaluation split
(default_rng(42) shuffle of test rows, first 30% calibration) and the fallback prevalence (full training
set) are identical in every draw. The full-data runs are not draws; they are reported as a reference column.
No draw is added, replaced or dropped after this commit except by rule 9.

5. Experiments
A (primary): S1, S2, S3 at the fixed cap; arms W and N in every draw.
B (secondary, S1 only): in each draw, train W at c in {0.3, 0.7, 1, 2, 5}; select c*_s maximizing W's raw
   MAP@7 on all validation-period rows (ties -> smaller cap); compare W and N at c*_s (N is trained at every
   cap selected by some draw).
Own-cap (secondary, S1 only): N also trained at all five caps; each arm selects its own cap by its own
   validation raw MAP@7 (ties -> smaller cap); Delta_own,s = cal MAP@7(N at c*_N,s) - cal MAP@7(W at c*_W,s).
W0 contrasts (secondary, S1 draws at c=2; full-data S1/S2 uncapped and c=2): Delta0_s = N - W0,
   DeltaStart_s = W0 - W (calibrated), plus raw MAP@7 and share of cells stored at 1.0.

6. Calibration protocols
Primary = deployment protocol: per label, isotonic regression (sklearn, increasing, out_of_bounds clip)
fitted on all validation-period rows of that arm; labels whose validation rows hold one class receive the
fallback constant = training prevalence; evaluated on all test rows with at least one positive.
Secondary = test-split protocol: the same calibrator fitted on the 30% calibration rows of the test period,
evaluated on the other 70% (as T6 and all released twin comparisons).
Both arms are calibrated separately with identical procedure. No tuned parameter.

7. Estimand and metric
Primary estimand per setting and draw: Delta_s = MAP@7(N, calibrated) - MAP@7(W, calibrated), deployment
protocol, K = 7, stable sort by label column index for ties, rows with >= 1 positive (Kaggle definition).
Secondary metrics (direction only): raw MAP@7 of both arms, P@7, R@7, NDCG@7, recall@7 on the rarest-
prevalence third of labels, share of cells stored at exactly 1.0, the 2x2 calibration interaction
(W_cal - W_raw) - (N_cal - N_raw), the one-sided comparison W_cal - N_raw, and tie-rule sensitivity over
5 label-column permutations (seeds 0-4).

8. Uncertainty
Primary summary: all Delta_s values, median, min, max, number > 0, number > eps, number < -eps.
No p-value, standard error or interval is computed across draws.
Within-draw (used only inside rules R1 and R3): paired cluster bootstrap, B = 2000, numpy default_rng(42)
reset per draw; clusters = customer (Santander test-row customer ids) or user (Instacart, one row per user);
percentile 95% interval [L_s, U_s] and 90% interval [L90_s, U90_s]. The bootstrap holds both trained models
fixed and does not represent training variability. Reported as descriptive: SD of Delta over draws and the
mean within-draw bootstrap SE.

9. Analysis set and failures
Analysis freeze T_a = 2026-09-24T03:00:00Z. The analysis set of a setting is every draw in {0..4} whose
required arms exist, passed the array checks (loadable, expected shape, finite, in [0,1], no NUL bytes,
labels equal to the canonical labels) and, for runs on workstation B, whose two computations are
byte-identical (if not: a third computation; 2 of 3 identical -> that hash; otherwise the draw's pair may be
retrained on workstation A before T_a, recorded). A crashed run is retried once with the same seed and
configuration; a second failure removes the draw. No metric of any capped draw is computed before T_a;
every invocation of the analysis script is logged. Results generated after 2026-09-24T14:59:59Z are not reported.

10. Decision rule (primary protocol; per setting; first matching rule applies)
eps = 0.005 MAP@7 (both datasets; a practical-resolution margin for the keep-weight decision, not a
noise-derived equivalence margin). n = number of analysed draws; b = 0 if n = 5, b = max(D) - min(D) if n in
{3, 4}; if n < 3 no category is assigned ("incomplete").
R1 stable twin advantage:      min(D) - b > eps  and  L_s > 0 for every draw s.
R2 weighted advantage:         every Delta_s < 0  and  median(D) < -eps
                               ("stable" if max(D) + b < -eps and U_s < 0 for every s).
R3 practically equivalent:     max|Delta_s| + b < eps  and  (L90_s, U90_s) inside (-eps, eps) for every s.
R4 directional twin advantage: every Delta_s > 0  and  median(D) > eps.
R5 unresolved:                 otherwise (qualifier "twin not worse by more than eps" if min(D) > -eps;
                               the count of draws with Delta_s > 0 is always printed).
With n < 5 the category label carries "(n = k)".
Cross-setting statements: "across the three settings" only if all three share the category; otherwise
settings are named one by one. No "at least one setting" statement. No multiplicity adjustment is applied
because no hypothesis test is performed; the words "significant" and "confirmed" are not used.
Secondary protocol, Experiment B, own-cap, W0 contrasts and eps = 0.0015 (Instacart) are computed with the
same rules and are descriptive. If the secondary protocol's category points the opposite way (R1/R4 vs R2),
the pre-written caveat in section 12 is printed next to the primary sentence.

11. Mapping to the recommendation (Recipe step 2)
R1 or R4 -> "for MAP@7 at the validation-selected cap, keep the unweighted twin" for that setting.
R3 -> "either arm; the weight neither helped nor hurt by more than 0.005 MAP@7".
R5 -> no recommendation for that setting; the matched comparison is required before choosing.
R2 -> "the weight helped at this cap" (contradicts the full-data T6 reading and is printed as such).
W0 secondary: if Delta0 is R2 or R3 while Delta is R1 or R4, the recommendation is qualified:
"...for the weight as LightGBM applies it by default; started at its weighted prior the weight [was not
worse / helped]".

12. Pre-written sentences
R1: "In each of five 90% training-row draws, the unweighted twin at the validation-selected cap exceeded the
     identically calibrated weighted ranker by more than 0.005 MAP@7 (difference a to b)."
R4: "The twin led in every draw (median m, range a to b), not always by more than 0.005 MAP@7."
R3: "The two arms differed by less than 0.005 MAP@7 in every draw."
R5: "The direction depended on the training draw (k of n draws favoured the twin; range a to b)."
R2: "The weighted ranker led (median m, range a to b), reversing the single full-data run."
Caveat (protocol disagreement): "Under the test-split protocol the direction was reversed (median m'), so
     the verdict depends on where the calibrator is fitted."

13. Provenance
This file's commit and a push to the private development remote precede the first generated_at of any
governed run. Every run_meta and result records sub_seed, cap, arm, initial-score rule, machine code (A/B),
python/numpy/scikit-learn/lightgbm/xgboost versions, thread count, git commit, uncommitted-changes flag,
this plan's commit, the training-mask SHA-256 and input hashes. Outputs use new directories and array keys
(*_capsel*); released result files are not rewritten. Any change to a rule after this commit makes the
affected item exploratory and is logged in prereg/deviations.md.
```
