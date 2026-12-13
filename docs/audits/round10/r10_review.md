# ECIR 2027 full paper — AC + two senior reviewers (audit round 10)

Submission: "When Weighted Odds Fail: Diagnosing and Repairing Class-Weight Slippage in One-vs-Rest Top-K Ranking"
(branch ecir27, HEAD d114bed; main.pdf 15 pp, body ends p. 12). Read-only. I read the whole PDF text, main.tex §3–6,
the bib annotations of every cited work that a positioning sentence characterises, and audit rounds 1–9. Every factual finding
below was recomputed from `artifacts/results/canonical/*.json` or checked in the code. Anything already settled in rounds 1–9 is not repeated.

---

## 1. Scores (ECIR 5-point style)

| Criterion | Score | One sentence |
|---|---|---|
| Originality | 3 / 5 | Measuring how much of a weighted one-vs-rest ranker's top-K loss the Elkan shift explains is a new angle, but the theory is short (Prop. 2 is a two-line clipping bound, Lemma 1 a one-line leaf optimum) and per-label isotonic with a prior fallback is standard. |
| Soundness | 3 / 5 | Matched pairs, bootstraps and ceilings are careful, but the headline collapse depth varies more across train-row draws than the body says, and the "weight was needed" case rests on an unweighted MLP whose within-label AUC is below chance. |
| Significance to IR | 2.5 / 5 | The takeaway for practitioners is "don't use per-label n−/n+ weights for cross-label top-K, or calibrate per label", and the paper's own capped twins already show an unweighted model does as well; no standard recommender learner or baseline is in scope. |
| Clarity | 2.5 / 5 | Precise but very dense (about 5 numbers per sentence in §3, many coined terms: arm, twin, rung, cell, tie residue, takeover). An IR reader needs two passes to find the message. |
| Overall | Weak reject / borderline (2.5 / 5) | A solid diagnostic study that could be accepted if the robustness gap and the MLP interpretation are fixed and the claims are scoped to the evidence. As it stands, a recsys reviewer can reasonably call it a well-measured edge case. |

---

## 2. The three strongest reject reasons

### R1. The abstract's headline collapse (0.808 → 0.117) is one draw of a quantity that the paper's own replications show is unstable, and the body reports only the smaller spread

**Passage.** Abstract: "On Santander the weight takes MAP@7 from 0.808 to 0.117". Limitations: "Each pair is one run with a run-dependent collapse depth (0.111 raw on a second machine against 0.117; the other rungs are stable, Supp. S7)". §3: "accounts for 23% of the observed loss (20.3 ± 2.3% over three train-row draws)".

**Verified** in `santander_seeds.json` (three independent 90% train-row draws, same configuration):

| draw | weighted raw MAP@7 | cells at 1.0 | analytic inversion | odds share | repaired (pl-iso prior) |
|---|---|---|---|---|---|
| 0 | **0.032** | 26.0% | 0.089 | 17.6% | 0.789 |
| 1 | 0.120 | 16.3% | 0.149 | 21.7% | 0.785 |
| 2 | 0.125 | 15.2% | 0.172 | 21.5% | 0.791 |
| macro | `seedSraw` = 0.092 ± 0.052 | 19.2 ± 6.0 | 0.137 ± 0.043 | 20.3 ± 2.3 | 0.788 ± 0.003 |

Supplement S7 says the raw score has "a spread of the same order as the score itself". The body takes the odds share from this same file but not the raw spread. For the collapse depth it quotes only the second-machine difference (0.006), which is about 15× smaller than the draw-to-draw range (0.032–0.125).

The headline 23% also lies **above all three draws** (17.6–21.7%). The inversion rung (0.151 in Table 1, "returns 5%") moves from 0.089 to 0.172 across draws.

**Why it bites.** A reviewer who opens S7 will call this selective reporting. The file holds both the stable number (share) and the unstable one (raw depth), and the body quotes only the stable one. The conclusion survives, since the share stays a minority and the repair is stable to ±0.003. The presentation does not.

**Smallest fix (text only; macros exist in `numbers.json`).** Limitations: replace "(0.111 raw on a second machine against 0.117; …)" with "(over three train-row draws the weighted raw score is $\nseedSraw$ and its saturation $\nseedSsatOne$%, while the odds share ($\nseedOddsShare$%), the repaired model ($\nseedSplIsoPrior$) and its ceiling ($\nseedSceil$) are stable; Supp. S7)". Optionally add "(about 20% over train-row draws)" after the abstract's 23%. Source: `santander_seeds.json`.

### R2. The "where the weight was needed" case rests on an unweighted MLP that ranks *below chance*, which the paper calls "the popularity level"

**Passage.** §3 "Three learners": "the unweighted MLP never learns a within-row signal (AUC 0.424, the popularity level)". Recipe (1): "the sign: an unweighted within-label AUC at the popularity level, as for the Instacart MLP, 0.424". Conclusion: "where it was needed (the Instacart MLP), per-label calibration before the top-K decision recovered it."

**Verified.** The within-label AUC is `roc_auc_score` per label (`code/run_experiment.py:244`). A popularity scorer is constant within a label and therefore scores exactly 0.5, not 0.424.

The unweighted Instacart MLP is at 0.4235 / 0.4240 / 0.4243 on seeds 42/43/44 (`instacart_mlp_seeds.json`, `instacart_mlp_ladder.json`). It is systematically *anti*-ranked, not uninformative. Its raw MAP@7 (0.056) equals popularity only because the cross-label order is carried by the label bias.

**Why it bites.** An AUC reproducibly below 0.5 is the signature of a degenerate fit (collapse to the label bias, with a row-level feature pushing the wrong way), not of an optimisation that "needs a weight". This is the only case behind Recipe (1)'s diagnostic and the Conclusion's second half. The factual error ("popularity level") is one a careful reviewer spots in seconds, and it invites "baseline not tuned" for the whole MLP arm.

**Smallest fix (text).**
- §3 and Recipe (1): "(AUC $\nIMNauc$, below the 0.5 of a per-label constant such as popularity)".
- Recipe (1) diagnostic: "an unweighted within-label AUC at or below 0.5".
- Conclusion: "where the unweighted learner failed to learn at our configuration (the Instacart MLP)" instead of "where it was needed".

No new run is needed: the three seeds already show the failure is stable, and the S7 all-product MLP (`IMANauc`) carries the same wording, which should be checked too.

### R3. Weak IR significance and inflated novelty framing: contributions 2 and 3 present a deterministic bound and a wrapper-induced failure as findings

**Passages.**
- Contribution 2: "A step budget that makes the account falsifiable … A sweep of 5 caps … keeps every realized maximum inside its budget".
- Remark 2: "Of 17 calibration implementations we examined … every one-vs-rest calibrator returns a constant or raises on a single-class split, so only a wrapper that returns the input produces the takeover".
- Contribution 3: "what is new is … the fallback that decides between dead-label takeover and repair".

**Why it bites.**
1. Prop. 2 holds by construction for any booster with clipped, shrunk leaves. Observing that 10 capped models obey it tests the implementation, not the account. "Falsifiable" will be read as overselling.
2. By the paper's own survey, no shipped library produces the dead-label takeover. The identity fallback is the authors' own wrapper, so a novelty claim built on "the fallback decides" rescues users from a failure that no library produces.
3. The operational recommendation is already delivered by the capped unweighted twins ("the gain is the cap's, not the weight's"). The only case where weighting helps is the degenerate MLP of R2.
4. The weights reach 8,248,932 (a label with one positive in 8.2 M rows). The only evidence that such weights are used in recommenders is the XGBoost parameter page [40].

An IR reviewer summarises this as "don't do an unusual thing; if you do, calibrate per label".

**Smallest fix (text).**
- Contribution 2 heading: "A step budget that bounds the realized shift"; say the sweep shows how close the realized shift comes to the budget, not that it tests it.
- Contribution 3: say that the takeover arises only when a wrapper passes dead labels through, which the surveyed libraries do not; claim as new "the fallback as an explicit argument" and the selection by the deployed metric.
- Intro, one sentence: tie the problem to a deployed practice. CTR models trained with negative down-sampling are recalibrated by exactly the analytic inversion q = p/(p + (1−p)/w) (He et al., ADKDD 2014, "Practical Lessons from Predicting Clicks on Ads at Facebook"; **verify and annotate before citing**). Your result that the inversion pays only where the shift is realized and nothing saturates is then directly relevant to recsys practice. Round 8 held this line for space; it is the cheapest significance gain available.

---

## 3. Claims–evidence check

Supported without qualification (not detailed): C1's recovery to within 0.003 of the ceiling (Table 1); the 97% repair on Santander; Remark 1; Prop. 1 / Cor. 1 / Lemma 1 algebra (re-derived); the twins "match or beat" with paired intervals (`*_capsweep_twins_bootstrap.json`); Instacart numbers (stable across draws, `instacart_seeds.json`: raw 0.001 ± 0.000, share 31.3 ± 0.1%); the dead-label effect on Corel5k (0.060 vs 0.244); the Instacart tie attribution (`instacart_tie.json`: breaking ties by the unweighted order lifts raw from 0.001 to 0.071); and "the inversion pays only where …", which is stated as an association.

Overstated or unsupported:

| # | Claim (location) | Evidence | Verdict |
|---|---|---|---|
| A1 | "takes MAP@7 from 0.808 to 0.117" (abstract, Limitations, Fig. 1) | `santander_seeds.json` 0.032–0.125 | **Overstated precision** (R1) |
| A2 | "ideal odds shift accounts for 23%" (abstract, C1, Fig. 1) | draws 17.6 / 21.7 / 21.5% | **Overstated precision**: the point value is above every replication; the conclusion ("minority") holds |
| A3 | "the weight is benign or mildly harmful on most datasets" (abstract, Fig. 3 title) | `mulan_dose_response.json`, w=r vs w=1 raw: 16 of 55 cells lose more than 0.05 MAP@K, spread over **6 of 11** datasets; 8 of those 16 are *not* collapse cells (yeast logreg −0.146, medical reg. LightGBM −0.084, corel5k MLP −0.091, enron XGBoost −0.073, corel5k XGBoost −0.067, genbase default/reg. LightGBM −0.064/−0.062, enron reg. LightGBM −0.061); only emotions, scene, flags, birds and bibtex have no cell losing more than 0.05 | **Overstated**: "mildly" and "most datasets" do not survive the counts. Fix: "benign on 5 of 11 datasets, a loss above 0.05 in 16 of 55 cells, a collapse in 8" |
| A4 | "collapses the ranking where the labels are many" (abstract, Fig. 3 title) | collapse cells: delicious (L=983) ×5, corel5k (374) ×2, **genbase (L=27) XGBoost** 0.568 → 0.030 with 0% saturated cells; bibtex (159) and Corel16k (153) have none | **Overstated**: label count does not order the cells. Say "on delicious and Corel5k, and for XGBoost on genbase" |
| A5 | "The collapse and its repair reproduce on 11 MULAN benchmarks and 5 learners" (C3) | in the genbase XGBoost collapse cell the repair reaches 0.412 against 0.568 unweighted raw (0.439 unweighted calibrated); corel5k regularized LightGBM 0.220 vs 0.230 | **Overstated**: the repair is shown for the two default-LightGBM cells the abstract names, not across 11 × 5. Scope as the abstract does |
| A6 | "per-label calibration hurts where positives are scarce" (abstract) vs "no threshold on calibration positives separates the cases" (§4) | §4's own sentence | **Internally inconsistent**: the abstract asserts a cause that the body says does not separate the cases. Fix: "hurts some unweighted models on small calibration splits" |
| A7 | "a cross-validated rule removes that harm for the default learner … fails in 6 of 110 cells" (C3, §4) | `mulan_tau_select.json`: the six failures are birds reg. LightGBM w=1 −0.096, birds reg. LightGBM w=r −0.131, **genbase XGBoost w=1 −0.134**, medical reg. LightGBM w=1 −0.059, medical XGBoost w=r −0.025, enron XGBoost w=1 −0.020 | Supported as counted, **magnitude unstated**: "more than 0.01 below raw" hides losses of 0.13. Give the worst case |
| A8 | "A step budget that makes the account falsifiable" (C2) | Prop. 2 holds by construction | **Overstated** (R3) |
| A9 | "Where it was needed (the Instacart MLP), per-label calibration … recovered it" (Conclusion); "the sign: … AUC at the popularity level" (Recipe 1) | AUC 0.424 on 3 seeds; popularity = 0.5 | **Unsupported / factually wrong wording** (R2) |
| A10 | "The recipe is released as a small library" (abstract) | not checked in the mirror (outside this remit) | Unverified here: make sure the anonymous mirror exposes an importable package, or the reviewer will call it a promise |

RQs: RQ1 is answered for the boosted pairs, while the MLP shares (98%, 113%) make the answer learner-dependent, which C1 states. RQ2's "when the inversion is exact" is answered by a sufficient condition (Cor. 2); settled in round 6. RQ3 is answered subject to A3–A7.

---

## 4. IR relevance and positioning

**Would an IR reviewer see it as an IR paper?** Partly. The framing (top-K product recommendation, next-basket form of Instacart, MAP@7/NDCG@7, calibration for ranking, Steck/Sato disambiguation, popularity-bias bridge) is right. The substance, though, is one-vs-rest tabular classifiers on a 24-label Kaggle task, a 4,000-label Instacart set at an operating point below the repeat-purchase baseline (0.303 > every rung), and MULAN multi-label datasets. A recsys reviewer will place it closer to a KDD / ECML applied-ML paper and score IR significance low.

**What a recommender-systems reviewer expects and does not find:**
1. **A deployed practice that the finding changes.** The analytic inversion is standard for negative down-sampled CTR models, and inverse-propensity or popularity weighting is standard in recsys training. Neither practice is engaged (R3 fix).
2. **A single standard recommender learner.** The next-basket works cited [3, 12, 21, 41] set the frame, but no model from them (TIFU-KNN, ReCANet-style repeat modelling, or even a frequency-plus-GBDT reranker) is run. A tuned model is not needed to support the mechanism. A sentence explaining why the one-vs-rest GBDT family is the realistic target (tabular product-propensity models, as in Santander's own competition) would pre-empt "wrong model family".
3. **Evaluation population.** MAP@7 on Santander is averaged over the 51,403 evaluation rows with at least one added product (`santander_bootstrap.json`), about 2.9% of the ≈1.78 M evaluation rows. The absolute numbers (0.808) are therefore not comparable with the Kaggle leaderboard (≈0.03) or with user-level recsys evaluation. This is harmless for arm-vs-arm comparisons, but say it in one clause, or the reviewer will think 0.808 is implausible.
4. **Beyond-accuracy effects.** Class weights are an inverse-popularity device, yet there is no coverage or popularity-share number for weighted vs unweighted vs repaired top-7 lists. A reviewer will ask whether the weight at least diversified the lists. This is an analysis request only if the per-row top-K arrays are released; otherwise skip it (it would not change the conclusion).

**Fairness of related-work claims (checked against bib annotations).** Caplin et al. (the inversion fails; they model the learner) is fair. Liu 2026 ("weighting barely moves calibration") matches the annotation's class_weight control, although the title is about resampling *degrading* calibration; consider "a class-weight control in a resampling study". Ullah et al. (shared map keeps P@k; per-label is future work), Patel et al. (independent class-wise binning loses top-5 accuracy), Tae & Lee (reliability of fixed decisions), Wang et al. (per-class offsets on a shortlist, no training weights) and Byrd & Lipton are all fair. No unfair characterisation found.

---

## 5. Robustness

1. **Single run carrying the headline**: R1. Santander raw depth 0.032–0.125 across draws; the headline 23% lies above all three draws; the inversion rung ranges 0.089–0.172.
2. **Degenerate baseline used as a positive case**: R2 (AUC 0.424 < 0.5 on all seeds).
3. **Test-period calibration in the headline.** The 97% / 0.784 repair fits calibrators on 30% of the test period. The deployment protocol is within 0.007 (stated). Acceptable, but the abstract's 0.784 is the diagnostic number; say "(0.78 under deployment)" if space allows.
4. **Selection-rule failures unquantified in the body** (A7): losses up to 0.134.
5. **Figure 2B inference from about a dozen points**, with the Santander MLP and two Instacart caps omitted. Stated as an association, which is fine. The omission of the Santander MLP (shift identified on 1 of 24 labels) is disclosed.
6. **Unstated assumption in Prop. 2 for XGBoost.** "LightGBM starts both boosters from the unweighted label mean, as Proposition 2 assumes" is argued for LightGBM only, while "Three learners" says the XGBoost sweep keeps "every cap inside its budget". State the XGBoost initial score (base_score) or that the bound is checked empirically there.
7. **Bootstrap conditional on the fitted models**, with customer-months treated as independent (stated). The intervals therefore say nothing about training variance, which is exactly what R1 exposes. Say so next to the first interval.
8. **MULAN threshold**: the 50% collapse cut is arbitrary, but alternatives are given (0.3/0.7/0.9 → 4/10/16). Fine.

---

## 6. Ranked must-fix list for the final upload (text only, all numbers already in `numbers.json` or the named JSON)

1. **Limitations: report the train-row-draw spread of the raw collapse** (`\nseedSraw`, `\nseedSsatOne`) next to the stable rungs (`\nseedSplIsoPrior`, `\nseedOddsShare`), replacing or adding to the second-machine clause. Source: `santander_seeds.json`. (R1)
2. **Correct "AUC 0.424, the popularity level"** in §3 and Recipe (1) to "below the 0.5 of a per-label constant"; change the Recipe diagnostic to "at or below 0.5"; rescope the Conclusion's "where it was needed" to "where the unweighted learner failed to learn". Check S7's all-product MLP sentence too. Source: `instacart_mlp_seeds.json`. (R2)
3. **Abstract and Fig. 3 title: replace "benign or mildly harmful on most datasets and collapses where the labels are many"** with counts, e.g. "harmless on 5 of 11 datasets, a loss above 0.05 in 16 of 55 cells and a collapse in 8, on delicious and Corel5k and for XGBoost on genbase". New macros from `mulan_dose_response.json`. (A3, A4)
4. **Contribution 3: scope "the collapse and its repair reproduce on 11 MULAN benchmarks and 5 learners"** to "the collapse reproduces in 8 of 55 cells; the repair returns the delicious and Corel5k default-LightGBM cells to the unweighted level". Optionally name the genbase XGBoost cell where it does not (0.412 vs 0.568). (A5)
5. **Contribution 2 heading: "falsifiable" → "bounds the realized shift"**; the sweep "shows how much of the budget is used". (A8, R3)
6. **Abstract: "hurts where positives are scarce"** → "hurts some unweighted models on small calibration splits", to agree with §4's "no threshold separates the cases". (A6)
7. **§4: give the worst failure of the selection rule** ("…in 6 of 110 cells, by up to 0.134 (genbase, XGBoost)"). Source: `mulan_tau_select.json`. (A7)
8. **Contribution 3 / Remark 2: say that the takeover requires a pass-through wrapper that the surveyed libraries do not ship**, and claim the explicit policy argument as the contribution. (R3)
9. **One clause linking the analytic inversion to CTR negative-down-sampling recalibration** (He et al. 2014; verify and annotate the bib entry first). Pay for it by trimming a restatement in Related Work. (R3, §4.1)
10. **§3 Data: one clause on the evaluation population** ("51,403 evaluation rows with an added product, as in the Kaggle metric's non-zero terms"), and, in Three learners, one clause on how XGBoost's initial score meets Prop. 2's assumption. (§4.3, §5.6)

Items 1–4 are the ones that move the score. The rest remove easy objections at a cost of a few words each.
