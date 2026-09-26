# Blind review, reader C (methods reviewer, skeptical of novelty)

Submission: "Does a Class Weight Pay? A Matched-Twin Audit of Class-Weight Slippage in Boosted One-vs-Rest Top-K Ranking" (ECIR 2027 full paper, 12 pages plus references).

Note on pending cells, as instructed: one factorial setting (Santander XGBoost) and one milder-weight setting (Santander LightGBM, the sqrt(n-/n+) arm) are pending by design and print as "too few draws were analysed" / "incomplete" / "undecided". I have not scored them as a flaw anywhere below. Every other number is treated as the opened result.

---

## 1. Summary

The paper studies per-label positive-class weights w_j = n_-/n_+ in one-vs-rest top-K rankers built from gradient-boosted binary models (LightGBM, XGBoost). By Elkan's identity (Proposition 1, p.3), the population minimiser of the weighted loss shifts label j's logit by ln w_j (the "promise"), which a server could subtract again. The paper defines "class-weight slippage" (Definition 1, pp.3-4) as the per-cell gap between that promised shift and the shift the finite weighted booster actually realizes relative to a same-configuration unweighted "twin", and splits the metric loss into a promised part and a "ranking consequence". Theorem 1 (p.5) bounds the realized shift by the start offset plus 2Tηc (T trees, learning rate η, leaf-step cap c), so from the library default start any label with ln w_j > 2Tηc must fall short; part (c) says that after subtracting ln w_j, labels far apart in ln w_j are ordered by prevalence. Empirically (Sections 3-5, mostly dated single runs on Santander and Instacart), default-start boosters realize 0.19-0.75 of ln w_j under a cap and saturate at float32 1.0 without one (Santander raw MAP@7 0.808 -> 0.117), while boosters started at the weighted prior realize about 0.93, largely by construction; per-label isotonic calibration recovers most but not all of the loss. Section 6 reports a pre-registered weight x start x budget factorial on seven settings plus one Instacart cell, deciding "keep the weight or keep the twin" per configuration from paired bootstrap categories with fixed margins; from the default start the twin is kept everywhere decided, from the weighted prior the weight is kept only on bibtex and on the Instacart cell. The paper claims three contributions: slippage as an audit residual, the step-budget feasibility bound, and the registered matched-twin audit, while stating that it proposes no new method and that the bound does not decide a verdict.

## 2. Official viewpoints (1-5)

- ORIGINALITY: 2
- RESEARCH QUALITY: 3
- SIGNIFICANCE / CONTRIBUTION: 2
- RELEVANCE TO IR: 3
- PAPER CLARITY: 2
- INTEREST TO AUDIENCE: 2
- PAPER SIGNIFICANCE: 2

## 3. Strengths

1. The analysis plans were written before the results and published with hashes, and the deviations and post-hoc choices are listed openly (p.12, Supp. Table S-P). That level of disclosure is rare at ECIR.
2. The formal statements are correct as printed (Prop. 1 p.3, Def. 1 pp.3-4, Thm. 1 p.5; I rechecked 2Tηc = 12 nat at c = 2 and 4.2 < 4.4 at c = 0.7, and the inequality in part (c)).
3. The fairness controls are sound in principle: identical per-label calibration for both arms, separate tuning per arm, and a paired bootstrap on the same test rows (Sections 2 and 6).
4. The practical point about the start rule is useful to practitioners: LightGBM's initial score ignores `scale_pos_weight`, and XGBoost's automatic intercept matches the weighted prior only for w = n-/n+ (p.4, p.5, p.10 Recipe (3)).
5. The paper is honest about its scope. It says the start rule is "textbook, not a finding" (p.5), that it proposes "no new method" (p.3), and that the twin is "a reference, not a counterfactual" (p.4).

## 4. Weaknesses (most damaging first)

1. Novelty is thin. Each contribution is either a known identity or a known diagnostic under a new name. Slippage is the residual of Elkan's shift (Prop. 1, p.3). Theorem 1(b) (p.5) is the triangle inequality over T leaf outputs, each clipped to ηc, which is what `max_delta_step` means by definition. The "matched-twin audit" (Section 6) is a tuned on/off ablation with a practical-equivalence margin.
2. The theory and the main contribution are disconnected. By the paper's own account the bound does not predict the own-tuned comparison or the calibrated verdict ("Not predicted (X1–X3)", p.6; "not a cause of the verdict", p.10). Contributions (1)-(2) and (3) therefore do not support one another.
3. Tuning is misaligned with the decision metric. The weighted arm's cap is chosen by *raw* validation MAP@7 (p.10, Recipe (2)), but the verdict is made on *calibrated* MAP@7. Raw MAP@7 penalises exactly the cross-label offset that calibration removes, which biases selection toward tight caps. On p.7 the paper says tight caps cost within-label AUC (0.65-0.77 against 0.91-0.93). The "twin led W in every draw" result at c = 2 (Table 1, p.7; p.8) may therefore partly be an artefact of selection.
4. The rule places the burden of proof on the weight ("otherwise keep the twin", p.8). The paper also concedes that the small benchmarks "rarely" resolve the margin (p.8). So "the rule keeps the twin on … the five benchmarks" (abstract p.1; p.9) mixes real losses with inconclusive evidence (for example enron: R5 on both utilities from both starts, Table 2, p.9).
5. The Instacart "keep the weight" verdict (Table 2, p.9) does not come from an own-tuned twin. It is a fixed cell (uncapped, 60 trees), registered after its full-data result was known (p.8). There the unweighted arm is 0.041 MAP@7 below its capped self (p.11), and every model trails a repeat-purchase baseline of 0.303 (Table 1, p.7). This contradicts Contribution (3)'s "each weighted arm against its own-tuned twin" (p.3), and it supplies one of only two "keep" verdicts.

## 5. Detailed comments

### (a) Scientific content

**A1. Novelty of Contribution (1), slippage (Sections 2-3).**
- The question "does the finite weighted learner realize the log-odds shift ln w?" is not new. The paper itself cites Caplin et al. [6,7], who test whether a class-weighted network is calibrated to its weighted optimum, and Byrd & Lipton [4] and Kini et al. [22], who show that importance weights fade in finite or over-parameterised training (p.10).
- Menon et al. [31] rest on the observation that loss re-weighting is not equivalent to post-hoc logit adjustment in practice. The paper cites [31] only as an application of the shift, not for this finding, which is the closest prior result to the paper's premise.
- For logistic models, the per-label intercept discrepancy is ordinary calibration-in-the-large (van den Goorbergh et al. [14]; King & Zeng [21]). Supp. Table S1 even carries a "per-label logit shift (intercept only)" rung.
- For boosters, the start effect is Friedman's F0 = argmin over constants of the loss [13]. The paper concedes this ("API-fixed and textbook, not a finding", p.5), and concedes that the weighted-prior result is "largely built in" (p.5).
- What remains new is a per-cell definition with float32 censoring handled (Def. 1) and the "guaranteed / built-in / observed" labelling. That is a clean bookkeeping device, not a new diagnostic.

**A2. Theorem 1 (p.5): correct, but a lemma rather than a contribution.**
- (a) is an identity.
- (b) follows because each round moves a row's logit by at most ηc. For LightGBM and XGBoost this is how `max_delta_step` is documented to act. So |D_j − a_j| ≤ 2Tηc is immediate.
- (c) is two lines of algebra: from the default start, F^w − ln w_j lies within Tηc of −2 ln w_j. I checked that the inequality ln w_k − ln w_j > Tηc is the right condition.
- Conditions are met only for same-configuration pairs with a finite cap (Sections 3-5). The theorem is vacuous in the uncapped regime that produces the headline collapse (Fig. 1, p.2). It does not apply to the B* own-tuned pairs, where the arms have different c and T. It does not reach the calibrated verdict.
- Calling it a "Theorem" and a contribution (p.3) oversells it. Moreover, (b) is not tight in general: the factor 2 assumes the twin and the weighted arm move in opposite directions every round.
- Fig. 2 (p.6) draws only the vertical frontier at x = 0.5. The implied ceiling on the median share is 2x. Drawing that line would show whether the bound ever binds.
- The frontier also concerns the median label, while the guarantee is per label. The figure mixes the two.

**A3. Theorem 1(c) and "popularity bias" (p.6, p.12).**
- Subtracting ln w_j = −logit π̂_j from a model that never added it amounts to adding a prevalence prior. That this pushes lists toward popular labels is a deterministic consequence.
- Relabelling it as popularity bias [1] and running a registered check on it (R-POP) adds apparatus without insight. The measured effect is small anyway ("1.7% above the twin's", p.6).

**A4. Contribution (3) is an existing instrument under a new name (Section 6).**
- Its parts are standard:
  - separately tuned arms, which is the "tune baselines alike" principle the paper cites [11,23,25];
  - identical post-hoc calibration;
  - paired bootstrap on shared test rows;
  - a TOST-like practical-equivalence margin.
- The distinctive part is the pre-registration process. That is valuable for credibility but is not a contribution to IR knowledge.
- The differentiation sentence in Related Work, "None measures a per-label realized shift against a twin in a merged list, bounds it by a start and a step budget, or audits a keep decision" (p.11), differentiates by conjoining features rather than by a capability the literature lacks.

**A5. Selection-metric misalignment (p.10; Table 1, p.7).**
- Recipe (2) selects the weighted arm's cap by "the best validation-period raw MAP@7 of the weighted arm", but the keep decision compares calibrated arms.
- For the factorial the body says only "cap and trees chosen together on validation" (p.8). It does not say whether selection is on raw or calibrated MAP@7. This must be stated.
- Why it matters: in the supplement's cap sweep (Supp. Table S17), the calibrated weighted arm at c = 5 is 0.829 against its same-cap twin's 0.829. At the raw-selected c = 2 it is 0.813 against 0.827. A fair "own-tuned" comparison should tune each arm on the metric it is judged by.

**A6. Asymmetric decision rule and resolution (p.8).**
- The margins are "the resolution a decision needs, not a noise estimate" (p.8). On the small benchmarks the per-draw bootstrap standard error is comparable to the MAP@7 margin (Supp. Table S-I: corel5k .0064, enron .0046-.0053 against 0.005). R3 is therefore effectively out of reach, and the default "keep the twin" fires.
- The abstract and Section 6's result paragraph present these as verdicts without separating "the weight lost" (R1/R4) from "could not be resolved" (R5).
- Categories are also asymmetric: twin-ahead is split into R1 and R4, weight-ahead only into R2.

**A7. Instacart cell (p.8, p.9, p.11).**
- It is the only 4,000-label setting and the most IR-like task, but it enters as a fixed cell (uncapped, 60 trees), not own-tuned.
- It was registered after its full-data result was known.
- The unweighted arm there is handicapped (0.041 below its capped self, p.11).
- All models trail a trivial repeat-purchase baseline (Table 1).
- Against the same-start twin N0 the lead disappears (Table 2, "W0 vs N0": ≈ on both utilities).
- So the Instacart "keep" says that a weighted-prior start rescues a mis-configured uncapped booster. It says nothing general about class weights in a large-label recommender.

**A8. Statistics and registration scope.**
- The score-level results in Sections 3-5 are "dated single full-data runs on two datasets with one weight" (p.11), and "counts chosen after the results" (p.4).
- The factorial uses one seed (p.4) and five overlapping 50% row draws of one training set, with hyperparameters tuned on the full data.
- There is "no test across draws and no error rate controlled across settings" (p.8), across roughly 56 categories.
- Rare-tercile recall@7 became co-primary "after PREREG_v2's values had been seen" (p.8).
- Fig. 1's caption calls 18-23% the "registered range" (p.2), but p.12 says that range "was written after three [of six draws] had been seen".
- The registration apparatus is large, but the parts of the paper that carry the mechanism story are unregistered.

**A9. Terminology collision with the registration (p.4).**
- The paper's slippage is score-level (Def. 1). Yet "the registered plans' word for this metric-level term is slippage" (p.4).
- In other words, the registered estimand's name now denotes a different quantity. Anyone auditing the plans against the paper will trip over this, and it weakens the value of the registration as a check.

**A10. Scope and missing baselines.**
- Only OvR GBDTs are tested (p.3). The five MULAN benchmarks are multi-label classification sets (images, text, email), not IR or recommendation tasks. The label counts are modest apart from the one Instacart cell.
- The practical question "keep the weight?" is judged only against no weight. It is never compared with the alternatives a practitioner would weigh: post-hoc logit adjustment with a tuned temperature [31], class-balanced or focal losses [28], per-label thresholds, or subsampling with correction [16].
- Without those comparisons the recipe (p.10) cannot tell the reader what to do instead.

**A11. Positioning gaps.**
- The main text cites Liu [27] (imbalance correction degrades calibration in tree ensembles) and Luo et al. [28] (class-balanced losses for GBDT) only inside lists (p.11), although both are close to the paper's setting.
- The supplement cites Wang et al. 2026, "Beyond Logit Adjustment: A Residual Decomposition Framework for Long-Tailed Reranking" (Supp. reference [7], used in the Table S10 caption), which on its title is directly about residuals of logit adjustment in reranking. It does not appear in the main paper's references or Related Work.
- The class-balanced / LDAM / balanced-softmax / decoupling line, which studies re-weighting against post-hoc adjustment in the finite regime, is absent.

### (b) Writing and presentation

- **Abstract (p.1).** It enumerates settings and verdicts for most of its length, and it uses "promise", "twin", "slippage", "default start" and "weighted prior" before any definition. A reader cannot extract the takeaway.
- **Registry bookkeeping in the body.** The body carries PREREG_v2, v3, v4-v6; "deviation C41 (b)", "C55 (6)", "C58", "C45–C60", "C59"; category codes R1-R5; arm codes W/W0/N/N0/Wh/W0h; budgets B60/B*; and inline labels B1-B5 and X1-X3 (p.6), which are never defined or reused. Most of this belongs in the supplement.
- **Table 2 (p.9).** Seven marker types plus "inc.", "(k)", a two-part "kept" column and a √· column make it very hard to read. A single "verdict" column with a one-word reason (lost / inconclusive / won / pending) would carry the message.
- **Narrative split.** Sections 2-5 tell a mechanism story at the score level. Section 6 tells a decision story that "does not measure slippage" (p.7). The Discussion (p.10) mostly restates. The paper needs one thesis.
- **Sections 8 and 9.** Related Work (pp.10-11) is one dense citation list with a single differentiating sentence. Limitations (pp.11-12) is candid but reads as a registry log.
- **What works.** Fig. 1 (p.2) is an effective mechanism display. Its "registered range" wording should be corrected (see A8).

### (c) State of the submission

- The two pending cells (the Santander XGBoost factorial and the Santander milder weight) are pending by design. They are not scored.
- The supplement's title ("Audit of Start Rule and Step Budget") differs from the paper's title ("Audit of Class-Weight Slippage").
- A related 2026 reference appears only in the supplement's bibliography (see A11).
- The body fills exactly 12 pages. Anonymity looks intact (anonymous mirror, redacted plan copies).

## 6. Overall evaluation

- OVERALL EVALUATION: -1 (weak reject)
- REVIEWER'S CONFIDENCE: 4
- NOMINATE FOR BEST PAPER: no
- FINDINGS: yes. The work is careful and correct, and its negative practical message ("from the default start, a class weight did not pay after calibration against a tuned twin") is worth recording. It does not reach the full-paper bar on novelty or significance.

## 7. The one change

Connect the diagnostic to the decision, or drop the claim that the diagnostic is a contribution.

The paper would move most if it showed that cheap, label-free, same-configuration slippage (Contributions 1-2) predicts or explains the registered keep verdict across the factorial (Contribution 3). That would turn the "audit" into a new instrument rather than a renamed ablation. The paper currently says the opposite (p.6 "Not predicted"; p.10).

If that link does not exist, the paper should:
- demote Theorem 1 to a lemma;
- recast itself as a pre-registered negative-results study positioned against weighting versus post-hoc logit adjustment;
- tune both arms on calibrated validation MAP@7.

Primarily a change of evidence, secondarily of framing.

## 8. Misreadings

1. p.1 (abstract): "From the training prevalence, boosted rankers fell short under a leaf-step cap and saturated uncapped (single runs)." It took a second pass to see that "from the training prevalence" means "started at the default initial score".
2. p.10 (Section 7): "from the weighted prior the weight was kept on the settings the registered sentence names, a verdict on a configuration, a weight with its start, everywhere but the Instacart cell." At first read I parsed "everywhere but the Instacart cell" as the scope of "kept".
3. p.9 (Table 2 caption): "◇ R5 (◇↓ / ◇↑: the twin / the arm ahead in every draw, within the margin at the median); inc.: fewer than three draws; (k) after a MAP@7 mark or a B60 pair: that comparison's draws, both utilities." I had to decode this three times, and I am still not sure how "N/W0" in the kept column maps to the per-start verdicts until reading p.9's result paragraph.

## 9. Supplement dependence

I paged through the supplement in the two permitted chunks to locate the sections the body points to. Only the places below entered my judgement.

| Where the body points | What I checked | Dependence |
|---|---|---|
| p.5, Thm. 1, "proofs … Supp. S9" | The proof of (b)/(c) is as short as the sketch; confirms correctness | LOW |
| p.7, "Supp. S9, Proposition 2" | Separable maps keep within-label order and ties; textbook | LOW |
| p.9, Table 2, "Per-draw values: Supp. Table S-F, its per-draw figures and Supp. Table S-I" | Per-draw categories (S-F, Fig. S4) and standard errors against margins (S-I). S-I supports my point that R3 is out of reach on the small benchmarks, but the body already concedes this (p.8) | LOW |
| p.10, Recipe (2), cap chosen by raw validation MAP@7 | Supp. Table S37 (selection) and Table S17 (calibrated W 0.829 against twin 0.829 at c = 5). Request 1 draws on S17; the misalignment itself is visible from the body | MEDIUM |
| p.4 and p.8, "Supp. S8" (registered naming, sentences) | The metric-level estimand is named slippage in the plans | LOW |
| p.11, "Supp. Table S-K" (score-level shares in the factorial) | Range as quoted | LOW |
| p.12, "Supp. Table S-P" (plan hashes and order) | Plan chronology | LOW |
| Supplement bibliography, ref. [7] (seen while in S9) | A 2026 related work cited only in the supplement | LOW (affects the positioning comment A11, not the score) |

Does the paper stand on its own? Largely yes. The verdicts, rule and theorem can be judged from the 12 pages, and the supplement mainly holds proofs, per-draw evidence and bookkeeping.

## 10. Comparison with accepted papers

Below the acceptance bar.

Three things a top-quartile accepted ECIR paper on this topic would have and this one lacks:
1. A genuinely new instrument, method or insight beyond Elkan's identity and a step-size inequality. Examples: a slippage-aware start or correction that improves calibrated top-K over logit-adjustment and balanced-loss baselines, or a diagnostic shown to predict when weighting pays.
2. Broader and stronger evidence:
   - several model families (neural recommenders, XMC tree models, learning to rank);
   - standard recommendation or XMC benchmarks at scale, with learned models that beat trivial heuristics (here every Instacart model loses to repeat-purchase);
   - multiple seeds or independent splits;
   - comparison against alternative imbalance treatments.
3. A single readable thesis: an abstract that states the takeaway, one headline figure or table, registry bookkeeping out of the body, and explicit positioning against the weighting-versus-post-hoc-adjustment literature.

## 11. Checkable claims (quoted, with page)

- p.3, Contributions: "(2) The step-budget feasibility bound, its list-level consequences, and what calibration repairs (Sections 4 and 5). (3) A registered matched-twin audit of the keep-weight decision (Section 6): each weighted arm against its own-tuned twin, calibrated alike"
- p.3: "We propose no new method and test no multiclass, neural or learning-to-rank model; the start rule and the step budget are boundary conditions of the audit, not the reason for a verdict."
- p.3, Prop. 1: "logit q_ij = logit p_ij + ln w_j wherever p_ij ∈ (0, 1) [10,42]"
- p.4: "(the registered plans' word for this metric-level term is slippage, Supp. S8)"
- p.4: "(31 leaves, rate 0.05, one seed)"
- p.4: "(one run per arm; counts chosen after the results)"
- p.5: "The start rule is API-fixed and textbook, not a finding [13,3]"
- p.5, Thm. 1(b): "Then |D_j − a_j| ≤ 2Tηc"; Sketch: "Each round moves an arm by at most ηc, so after T rounds it lies within Tηc of its start, which gives (b); (a) is an identity."
- p.5: "From the weighted prior the arms begin on the promise and stay close (largely built in)."
- p.6: "Not predicted (X1–X3): the size of slippage inside the feasible region, the comparison with an own-tuned twin, and the calibrated verdict."
- p.6: "measured the mean training prevalence of the inverse's listed labels 1.7% above the twin's on Santander at c = 2 … a small effect"
- p.7: "at c ≤ 1 the Santander arms' mean within-label AUC is 0.65 to 0.77 (twins: 0.91 to 0.93)"
- p.7, Table 1 footer: "repeat-purchase baseline (no learner; test-split rows): MAP@7 0.303, above every model here"
- p.8: "There is no test across draws and no error rate controlled across settings. The margins (0.005 MAP@7; 0.02 rare-tercile recall@7, about three Santander test positives) are the resolution a decision needs, not a noise estimate."
- p.8: "On the four smaller benchmarks a draw's 90% interval can be wider than the MAP@7 margin, so they can show a lead but rarely R3"
- p.8: "Keep the weight only if it beats its twin on one utility fixed in advance and is within the margin or ahead on the other; otherwise keep the twin."
- p.8: "only on one Instacart cell, uncapped at 60 trees and registered after its full-data result was known, does a twin also start at the weighted prior, and on Instacart every model, weighted or not, trails a repeat-purchase baseline (Table 1)."
- p.8: "Rare-tercile recall@7 was made co-primary after PREREG_v2's values had been seen"
- p.8: "cap and trees chosen together on validation" (factorial design; metric not stated)
- p.9, Table 2: enron row, W .609◇, W0 .612◇, rare-tercile ◇ / ◇, kept "N/N"; Instacart row kept "N/W0"; "W0 vs N0" row ≈ on MAP@7 and rare-tercile recall@7.
- p.10, Recipe (2): "for one weighted arm the cap is the one with the best validation-period raw MAP@7 of the weighted arm"
- p.10: "The start is a boundary condition of that configuration, not a cause of the verdict"
- p.11: "None measures a per-label realized shift against a twin in a merged list, bounds it by a start and a step budget, or audits a keep decision."
- p.11: "On Instacart the registered cell is uncapped, where the unweighted arm scores 0.041 MAP@7 below its capped self while W0 does not move (Supp. S8)"
- p.11: "Score-level slippage is measured in dated single full-data runs on two datasets with one weight"
- p.2, Fig. 1 caption: "over six 90% training-row draws the promise predicts 18% to 23% of the drop (registered range, Section 3)" against p.12: "the registered share over the six uncapped draws was written after three had been seen"
- Supp. Table S17 (c = 5 row): weighted pl-iso 0.829, unweighted same-cap pl-iso 0.829; c = 2 row: 0.813 against 0.827.
- Supp. Table S-I: corel5k W B60 MAP@7 SE .0064; enron .0046 / .0053.
- Supplement references, [7]: Wang et al., "Beyond Logit Adjustment: A Residual Decomposition Framework for Long-Tailed Reranking" (COLM 2026); not in the main-paper reference list (pp.13-16).

## 12. Scores and requests

| Axis | Score (0-10) |
|---|---|
| R1 novelty | 3.0 |
| R2 technical soundness | 5.0 |
| R3 experiments and statistics | 4.6 |
| R4 fit to ECIR | 4.8 |
| R5 clarity | 2.6 |
| R6 impact | 3.3 |
| R7 reproducibility | 7.2 |
| **Overall** | **3.4** |

- Recommendation: weak reject
- Confidence: 4

**Single biggest weakness.** The three contributions are a named residual of Elkan's identity, a one-line step-size inequality implied by `max_delta_step` (Theorem 1, p.5), and a tuned on/off ablation with equivalence margins renamed "matched-twin audit" (Section 6). By the paper's own statement the diagnostic does not predict the audit's verdicts (p.6, p.10). No new instrument or insight ties them together.

**Requests to the authors**
1. Select each arm's cap and trees by calibrated validation MAP@7, the metric the verdict uses, and state in the body which metric the factorial used (p.8). Otherwise show that the verdicts survive this change. At c = 5 on Santander LightGBM the calibrated weighted arm ties its twin (Supp. Table S17).
2. Position the work explicitly against the literature on re-weighting versus post-hoc logit adjustment: Menon et al. [31], Byrd & Lipton [4], Kini et al. [22], and the class-balanced / LDAM / balanced-softmax line. Do the same against Liu [27], Luo et al. [28] and the supplement-only Wang et al. 2026. State what is known after this paper that Elkan's identity plus the definition of `max_delta_step` did not already imply.
3. In the abstract and in Table 2, separate "the weight lost" from "the margin could not be resolved, so the twin is kept by default" (for example enron). Either give the Instacart cell an own-tuned twin (it is fixed uncapped where N is 0.041 below its capped self), or remove it from the "keep the weight" headline.
