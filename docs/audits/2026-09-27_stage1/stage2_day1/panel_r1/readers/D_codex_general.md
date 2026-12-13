## 1. Summary

The paper studies “class-weight slippage”: the difference between the log-odds shift promised by positive-class weighting and the shift actually produced by a finite boosted one-vs-rest ranker relative to an unweighted matched twin. It derives a deterministic step-budget bound showing that capped boosting may be unable to realize the promised shift from the default start, while initialization at the weighted prior removes that initial discrepancy. It further argues that subtracting the nominal log-weight need not restore top-\(K\) rankings and can systematically favor prevalent labels. Empirically, it compares weighted and unweighted LightGBM/XGBoost configurations on Santander, five multilabel benchmarks, and one Instacart cell, with separate calibration and validation-selected budgets. The registered decision rule usually retains the unweighted twin from the default start, whereas weighted-prior configurations win on bibtex and Instacart. A same-start Instacart control finds the weighted and unweighted configurations within the predefined margin, highlighting that initialization and weighting are not generally separated. The paper claims a diagnostic and auditing procedure rather than a new ranking method.

## 2. Official viewpoint scores

- ORIGINALITY: **4/5**
- RESEARCH QUALITY: **3/5**
- SIGNIFICANCE / CONTRIBUTION: **3/5**
- RELEVANCE TO IR: **4/5**
- PAPER CLARITY: **2/5**
- INTEREST TO AUDIENCE: **4/5**
- PAPER SIGNIFICANCE: **3/5**

## 3. STRENGTHS

1. The paper defines a concrete, measurable residual between the nominal class-weight shift and a same-configuration unweighted twin rather than treating the population identity as a finite-model guarantee (Sections 2–3).
2. The step-budget result gives an exact and easily checked infeasibility condition for capped boosting, although its practical explanatory reach is limited (Section 4).
3. Weighted arms are generally compared with separately calibrated, independently tuned unweighted twins rather than with deliberately weak or untuned baselines (Sections 5–6).
4. Table 2 places every available primary factorial comparison in the body and distinguishes default-start, weighted-prior, fixed-budget, and tuned-budget results (p. 9).
5. The paper discloses exploratory analyses, previously observed outcomes, registration deviations, and limitations more candidly than is usual (pp. 8, 11–12).

## 4. WEAKNESSES

1. The central empirical question is not causally isolated in six of seven factorial settings because the weight and start change together; only one Instacart cell has a same-start twin, so most positive or negative W0 verdicts are about compound configurations rather than whether the class weight pays (Sections 6 and 9, pp. 8–11).
2. The registered keep rule converts failure to establish both a benefit and non-inferiority into “keep the twin,” even where intervals are too wide to attain R3, so some reported operational verdicts are stronger than the underlying comparative evidence (Section 6, p. 8).
3. The empirical scope is narrow relative to the framing: five of the auxiliary datasets use one boosting library, the only 4,000-label setting is one preselected Instacart cell, and all learned Instacart configurations trail a simple repeat-purchase baseline (Table 1 and Sections 6 and 9, pp. 7–11).
4. The main score-level evidence for slippage comes from dated single full-data runs, while the registered factorial primarily tests keep/drop outcomes and not slippage itself; these are related but distinct evidentiary layers (Section 9, p. 11).
5. The abstract, notation, category system, and Table 2 compress too many distinctions—W/W0/N/N0, two twins, two budgets, two utilities, five categories, and two margins—for a 12-page paper to communicate reliably (Abstract and Sections 2 and 6, pp. 1–3 and 8–9).

## 5. Detailed comments

### (a) Scientific content

The definition of slippage is reasonable as an audit residual, but it is not an identified causal effect of weighting because the weight changes the fitted trees as well as their scores; the authors acknowledge that “the twin is a reference, not a counterfactual” (Section 2, p. 4). Consequently, claims should consistently say that a configuration exhibits slippage relative to a specified twin, not imply that the residual is a separable mechanism caused only by the class weight.

The most important limitation is the start/weight confounding. The paper states that “start and weight move together on six of the seven settings” and that only one Instacart cell includes a twin started at the weighted prior (Section 6, p. 8). Thus, the findings that W0 wins on bibtex and Instacart do not generally establish an advantage from weighting; they establish an advantage for a weighted-prior-start configuration against a default-start twin. The same-start Instacart comparison is valuable, but one cell—uncapped, at 60 trees, and registered after its full-data result was known—does not resolve this across the factorial.

Theorem 1 is sound at the level claimed, but modest. It follows directly from bounding each arm’s accumulated leaf updates, and the paper correctly says that it does not predict slippage inside the feasible region, the own-tuned-twin comparison, or the calibrated verdict (Section 4, p. 6). The novelty therefore lies more in connecting the bound to an audit than in the mathematics itself.

The decision analysis is deliberately conservative, but its semantics need tightening. R3 requires every draw and its 90% interval to fall within the margin, while the paper says that this is rarely attainable on four smaller benchmarks because their intervals may be wider than the MAP@7 margin (Section 6, p. 8). Under the keep rule, unresolved R5 outcomes can still lead to retaining N. That may be a defensible deployment policy, but “the rule keeps the twin” must not be read as statistical evidence that the twin is superior. Table 2’s corel5k rare-recall entries of 0.00 for both arms particularly illustrate that a category can be procedurally valid while scientifically uninformative (p. 9).

The fixed margins also need a stronger cross-dataset rationale. The paper explains 0.02 rare-tercile recall as approximately three Santander test positives (Section 6, p. 8), but then applies it across datasets with very different label counts, event counts, and standard errors. A practical-decision margin can legitimately be chosen rather than estimated, but a single absolute value needs utility-based justification for each task or a sensitivity analysis in the body.

The registered draws improve evidence about training-sample stability, but five overlapping 50% or 90% subsamples of one training set evaluated on the same test set do not establish dataset-level replication (Sections 6 and 9, pp. 8 and 11). The paper largely avoids claiming otherwise, although “replication” remains easy to overread.

The benchmark coverage is uneven. Santander is large and pertinent, but only 24 labels; Instacart has 4,000 labels but only one registered cell and every learned model is below the repeat-purchase baseline; the remaining benchmarks are multilabel classification datasets rather than operational recommendation systems (Sections 2, 6, and 9, pp. 4, 8–11). This supports the existence and configuration dependence of the phenomenon, but not a broad recommendation for modern recommender, neural, multiclass, or learning-to-rank systems.

The calibration comparison is fair in applying the same protocol separately to each arm, and the limitation of separable calibration is correctly described (Section 5, pp. 6–7). Still, calibrated MAP@7 mixes two phenomena: within-label ranking damage and cross-label score comparability. Reporting both is useful, but the paper’s narrative alternates between them rapidly enough that the object of each conclusion is sometimes unclear.

The paper’s registration record is unusually explicit, but several central ingredients were informed by earlier observations: full-data gaps preceded the registered replication, the uncapped share range was registered after three draws, and rare-tercile recall became co-primary after its values had been seen (Sections 6 and 9, pp. 8 and 12). These disclosures prevent me from treating the work as confirmatory in a strict sense; I view it as a mixture of registered stability checks and exploratory discovery.

### (b) Writing and presentation

The abstract is too dense to function as a reliable summary. Its main results sentence enumerates datasets, starts, margins, utilities, pending cells, and verdicts in a single grammatical unit (p. 1). A reader must already know the W/W0/N distinctions and decision categories to interpret it.

Section 2 introduces three different twins—same-configuration, own-tuned, and same-start—followed immediately by W, W0, N, and N0 (p. 3). These distinctions are scientifically necessary, but a small design diagram or explicit comparison matrix would communicate them more effectively than prose.

Table 2 is information-rich but too coded for a primary result table (p. 9). Its symbols combine direction, category, margin status, draw count, budget, start, two utilities, and keep decisions. The reader must repeatedly consult the long caption and Section 6, which materially weakens the visibility of the central evidence.

The manuscript sometimes uses the same everyday word at different analytical levels. “Slippage” is formally score-level in Definition 1, while the paper notes that registered plans used it for a metric-level ranking consequence (Section 2, p. 4). The correction is transparent, but the terminology should be made uniform in the submitted paper.

The Discussion and Conclusion repeat long dataset-by-dataset verdict sentences rather than synthesizing which conditions transfer and which do not (pp. 9–12). Space could be recovered by moving the complete verdict enumeration to Table 2 and retaining only the main pattern and exceptions in prose.

The figures were unavailable in the supplied extraction, so I cannot assess graphical legibility, color use, or whether overlapping points are distinguishable. This does not affect my scientific score; the captions and printed numerical tables were sufficient for the claims on which I relied.

### (c) State of the submission

The Santander XGBoost factorial cell and Santander milder-weight cell are pending by design. I do not treat either as missing evidence, a reproducibility defect, or a reason to lower any score.

The abstract and Table 2 explicitly mark the affected outcomes as “too few draws,” “incomplete,” or undecided (pp. 1 and 9), so the interim status is communicated adequately.

The body ends on page 12 as required. Its visual and conceptual density affects clarity, but that is a presentation issue rather than a penalty for the interim build.

## 6. Overall evaluation

**OVERALL EVALUATION: 0 (borderline)**  
**REVIEWER'S CONFIDENCE: 4/5**  
**NOMINATE FOR BEST PAPER: no**  
**FINDINGS: yes**

This is a technically serious and unusually transparent audit, but I am not convinced it clears the ECIR full-paper bar. The diagnostic is novel enough to be useful, and the basic theoretical and empirical claims are mostly sound. However, the most consequential empirical comparisons usually change both start and weight, while the decision rule sometimes turns limited resolution into an operational preference for the twin. Combined with the uneven benchmark relevance and extremely compressed presentation, this leaves the contribution just below my full-paper acceptance threshold. I would support Findings because the central negative result and audit protocol are useful even with the narrower interpretation.

## 7. THE ONE CHANGE

Run the complete factorial with a separately tuned and calibrated same-start unweighted twin for every W0 configuration, using the same selection budget and sufficient draws to resolve the registered margins.

This is a change of **evidence**. It would separate the contribution of the weight from the contribution of initialization and directly answer the paper’s title question across datasets rather than only for one Instacart cell.

## 8. MISREADINGS

1. Page 1: “On MAP@7, with its cap and training budget chosen on validation, the default-start weight still trailed its twin…” — the sentence continues through almost the entire factorial and required several readings to determine which clauses referred to which start and dataset.
2. Page 8: “Below, ‘trailed (led) its twin in every draw’ means R1 or R4 (R2).” — I had to reconstruct the category definitions to confirm that both R1 and R4 mean the twin is ahead but differ in interval behavior.
3. Page 10: “for one weighted arm the cap is the one with the best validation-period raw MAP@7…” — it is initially unclear whether “one weighted arm” is a general recipe, the PREREG_v2 arm, or a restriction of the recommendation.

## 9. SUPPLEMENT DEPENDENCE

- **MEDIUM — p. 5, Theorem 1:** I checked the complete proof in Supplement S9, especially part (c), because the body provides only a sketch and the prevalence-order conclusion is used in the discussion.
- **HIGH — pp. 8–9, registered factorial:** I checked Supplement S8/Table S-F and the per-draw material to verify what the category marks summarized in Table 2 represent and how the same-start Instacart comparison was conducted.
- **MEDIUM — pp. 11–12, registration provenance:** I checked Supplement S8/Table S-P to understand which analyses were genuinely prospective, which followed observed full-data results, and which deviations were recorded later.
- **LOW — p. 9, corel5k rare recall:** I checked the supplement’s explanation that the zero-valued rare-recall comparison contained no recalled rare positives; my criticism relies primarily on the 0.00/0.00 body entry, not that extra detail.

The paper mostly stands on its own for its definitions, theorem statement, main numerical comparisons, and operational conclusions, but a confident assessment of the registration history and per-draw evidence requires the supplement.

## 10. COMPARISON WITH ACCEPTED PAPERS

**Below the acceptance bar.**

A top-quartile accepted ECIR paper on this topic would additionally have:

1. A fully crossed weight-by-start design with same-start twins across all principal datasets, rather than the single same-start Instacart cell acknowledged in Sections 6 and 9 (pp. 8–11).
2. Evidence on competitive ranking or recommendation systems that reach a credible task baseline, rather than an Instacart study where every learned model trails repeat purchase (Table 1, p. 7).
3. A simpler central result with a decision rule whose margins and inconclusive cases have comparable interpretations across datasets (Section 6, pp. 8–9).

## 11. CHECKABLE CLAIMS

The following are the factual statements about the submission on which my criticisms rely:

1. **Compound start/weight comparison:** “In the factorial, start and weight move together on six of the seven settings” (p. 8).
2. **Only one same-start factorial cell:** “only on one Instacart cell … does a twin also start at the weighted prior” (p. 8).
3. **The special cell was informed by prior results:** the Instacart cell was “registered after its full-data result was known” (p. 8).
4. **Same-start limitation:** “In the factorial only Instacart has a twin started at the weighted arm’s prior; elsewhere a lead from the weighted prior does not separate the weight from the start” (p. 11).
5. **Asymmetric keep rule:** “Keep the weight only if it beats its twin on one utility fixed in advance and is within the margin or ahead on the other; otherwise keep the twin” (p. 8).
6. **No across-draw inferential test:** “There is no test across draws and no error rate controlled across settings” (p. 8).
7. **Resolution limitation:** “On the four smaller benchmarks a draw’s 90% interval can be wider than the MAP@7 margin, so they can show a lead but rarely R3” (p. 8).
8. **Fixed margins:** “The margins (0.005 MAP@7; 0.02 rare-tercile recall@7, about three Santander test positives)” (p. 8).
9. **Uninformative body cell:** Table 2 reports corel5k rare-tercile recall as “.00” for N, W, and W0, with ≈ marks (p. 9).
10. **Instacart baseline:** “repeat-purchase baseline … MAP@7 0.303, above every model here” (Table 1, p. 7).
11. **Scope of the factorial:** “Settings: Santander with LightGBM and XGBoost; four MULAN benchmarks and bookmarks with LightGBM” (pp. 8–9).
12. **Single-cell large-label evidence:** the audit includes “the one registered cell on the 4,000-label data” (p. 2).
13. **Single-run slippage evidence:** “Score-level slippage is measured in dated single full-data runs on two datasets with one weight” (p. 11).
14. **Factorial does not measure the central residual:** “the registered audit returns a keep-or-drop verdict per configuration, does not measure slippage” (p. 11).
15. **Limit of the theorem:** “Not predicted … the size of slippage inside the feasible region, the comparison with an own-tuned twin, and the calibrated verdict” (p. 6).
16. **Reference rather than causal counterfactual:** “The twin is a reference, not a counterfactual, since a weight also changes the trees” (p. 4).
17. **Prior observation before replication:** “The full-data test-split gaps at the selected caps were known when the plan was written” (p. 12, summarized in the registration discussion).
18. **Post-observation co-primary metric:** “rare-tercile recall@7 was made co-primary after PREREG_v2’s values had been seen” (p. 12).
19. **Partially observed registered range:** “the registered share over the six uncapped draws was written after three had been seen” (p. 12).
20. **Self-registration:** “The plans were self-registered rather than filed with a third-party registry” (p. 12).
21. **No new ranking method:** “We propose no new method and test no multiclass, neural or learning-to-rank model” (p. 3).
22. **Explicit pending outcomes:** the abstract says Santander XGBoost “was analysed in too few draws,” and Table 2 marks it “incomplete” (pp. 1 and 9).

## 12. Final scores and requests

- R1 novelty: **6.4**
- R2 technical soundness: **6.2**
- R3 experiments and statistics: **6.0**
- R4 fit to ECIR: **6.1**
- R5 clarity: **4.3**
- R6 impact: **5.4**
- R7 reproducibility: **7.6**
- Overall: **5.5**
- Recommendation: **borderline**
- Confidence: **4/5**

Single biggest weakness: Most weighted-prior comparisons confound the class weight with initialization because a same-start twin exists only for one Instacart cell (Sections 6 and 9, pp. 8–11).

Requests to the authors:

1. Add same-start, separately tuned N0 controls throughout the factorial so that the effect of weighting can be distinguished from the effect of initialization.
2. Justify the two margins per dataset and report “unresolved/non-inferior not established” separately from “evidence favors the twin,” especially where R3 is unattainable at the observed precision.
3. Rewrite the abstract and Table 2 around one comparison matrix that explicitly identifies reference twin, start, budget, utility, uncertainty, and verdict without the current symbol stack.

```text
R1 novelty: 6.4
R2 technical soundness: 6.2
R3 experiments and statistics: 6.0
R4 fit to ECIR: 6.1
R5 clarity: 4.3
R6 impact: 5.4
R7 reproducibility: 7.6
Overall: 5.5
Recommendation: borderline
Official overall (-3..+3): 0   Confidence (1-5): 4   Findings: yes
Biggest weakness: Most weighted-prior comparisons confound the class weight with initialization because a same-start twin exists only for one Instacart cell (Sections 6 and 9, pp. 8–11).
Request 1: Add same-start, separately tuned N0 controls throughout the factorial.
Request 2: Justify the decision margins per dataset and distinguish unresolved comparisons from evidence favoring the twin.
Request 3: Rewrite the abstract and Table 2 around a directly readable comparison matrix.
File: N/A (read-only review; full review is contained above)
```