# P1 review

1. **ORIGINALITY: 3/5**

2. **RESEARCH QUALITY / SOUNDNESS: 3/5**

3. **SIGNIFICANCE / CONTRIBUTION: 3/5**

4. **RELEVANCE TO IR: 4/5**

5. **CLARITY AND ORGANIZATION: 3/5**

6. **REPRODUCIBILITY: 4/5**

7. **CLAIM–EVIDENCE CONSISTENCY: 4/5**

8. **STRENGTHS**

- Scientific: The score-level definition and exact ranking identities give “class-weight slippage” a precise meaning rather than treating every metric gap as slippage (§2, P2.4-P2.5).
- Scientific: The step-budget bound supplies an inexpensive pre-training feasibility check and states clearly where it is only necessary, not sufficient (§4, P4.2-P4.4).
- Scientific: The list-level implications connect the boosting observation to result merging, prevalence ordering, MAP@7, and rare-label recall (§5, P5.1-P5.4).
- Scientific: The registered keep-weight decision is separated from the same-configuration twin used to diagnose slippage (§2, P2.2; §6, P6.1).
- Presentation: Evidence tiers, result contingencies, limitations, and claim-to-evidence mappings are unusually explicit (§7; §9; §10).

9. **WEAKNESSES**

- Scientific: The protagonist—score-level slippage—is supported mainly by dated single full-data runs, whereas the registered factorial tests keep/drop categories without measuring the protagonist (§3, P3.1-P3.4; §9, P9.2; CL-1-CL-3 versus CL-12).
- Scientific: Start and weight remain confounded in six of seven factorial settings, so a W0 advantage cannot generally be attributed to the weight, the start, or their interaction (§6, P6.4-P6.5; §9, P9.1).
- Scientific: The theoretical novelty is modest: the central feasibility result follows directly from bounded leaf updates, while the population shift and start rules are known (§2, P2.3; §4, P4.1-P4.2; §8, P8.1-P8.3).
- Presentation: The paper risks reading as three adjacent papers—phenomenon, bound, and registered decision—because the only primary registered result arrives after extensive unregistered diagnostics (§1, P1.2-P1.5; §§3-6).
- Presentation: The quantity of tier labels, twin variants, registration anchors, conditional sentences, and remedies is likely to overwhelm the main IR message (§2, P2.2; §6; §9.3).

10. **OVERALL EVALUATION: -1 — weak reject under the mixed outcome.**

Under **twin leads everywhere**, this remains **-1**: it becomes a clean negative result, but the central diagnostic still lacks registered multi-setting evidence. Under **weighted arm leads everywhere**, it rises to **0** because the audit produces an actionable result, although the start/weight confound prevents a stronger conclusion.

11. **CONFIDENCE: 4/5**

12. **FINDINGS: yes.** The bounded, carefully scoped empirical phenomenon and negative/practical audit would suit Findings better than a full paper.

13. **THE ONE CHANGE**

Evidence: execute the proposed pre-opening registered slippage diagnostic on every factorial arm and report its main cross-setting result in the body, directly connecting the registered factorial to the paper’s central quantity (§9, P9.2; §13, proposed C55(6)).

14. **SUPPLEMENT DEPENDENCE: MEDIUM**

The main verdict remains in Table 2, but complete proofs, per-draw intervals, cross-configuration slippage strips, same-configuration comparisons, and numerous registered sentences needed to audit the interpretation are relegated to the supplement (§4, P4.2; §6, P6.1-P6.5; §13).

15. **COMPARISON WITH ACCEPTED PAPERS: below the bar**

A top-quartile accepted paper on this topic would additionally have:

- Registered, repeated score-level slippage measurements across the factorial settings, rather than mainly two-dataset single runs (§3; §9, P9.2).
- Same-start controls on several representative datasets, rather than only the Instacart cell (§6, P6.4; §9, P9.1).
- Evidence that the diagnostic or bound improves model selection beyond simply comparing the tuned weighted and unweighted arms (§6, P6.1-P6.5).

# P2 review

1. **ORIGINALITY: 3/5**

2. **RESEARCH QUALITY / SOUNDNESS: 3/5**

3. **SIGNIFICANCE / CONTRIBUTION: 3/5**

4. **RELEVANCE TO IR: 4/5**

5. **CLARITY AND ORGANIZATION: 4/5**

6. **REPRODUCIBILITY: 5/5**

7. **CLAIM–EVIDENCE CONSISTENCY: 4/5**

8. **STRENGTHS**

- Scientific: The five-step audit gives the disparate mathematical, diagnostic, and decision components one operational structure (§2, P2.5).
- Scientific: The outline carefully distinguishes the same-configuration twin used for diagnosis from the own-tuned twin used for deployment decisions (§2, P2.1 and P2.5).
- Scientific: Proposition 2 and Corollary 1 yield concrete pre-training checks for infeasible shifts and prevalence locking (§2, P2.4; §4).
- Scientific: Both arms are calibrated symmetrically, and the outline directly demonstrates why one-sided calibration can reverse apparent verdicts (§5, P5.4).
- Presentation: The RQ1-RQ4 sequence, audit-step column groups, evidence tiers, and outcome-neutral Table 2 should make the argument comparatively easy to follow (§§3-6; §8).

9. **WEAKNESSES**

- Scientific: The factorial validates only step 5’s keep/drop output; it does not establish that steps 3-4 diagnose slippage accurately, robustly, or usefully across settings (§2, P2.5; §6, P6.3-P6.4; CL-15-CL-20).
- Scientific: The advertised method largely combines a matched unweighted baseline, a known log-odds correction, and a direct leaf-clipping inequality, making the methodological novelty incremental (§2, P2.2-P2.5).
- Scientific: The clean same-start comparison is confined to one Instacart cell, while the other W0 comparisons change both weighting and start (§1, P1.5; §6, P6.3; §9, P9.1).
- Scientific: The practical cost claim is easy to under-read: steps 1, 2, and 4 may need one fit, but the actual decision requires arm-wise tuning, calibration, draws, and uncertainty estimation (§2, P2.5-P2.6; §6, P6.1-P6.3).
- Presentation: The audit is described once as a five-step method and again as a three-step Recipe, creating avoidable repetition and terminology load (§2, P2.5; §7, P7.3).

10. **OVERALL EVALUATION: 0 — borderline under the mixed outcome.**

Under **twin leads everywhere**, this falls to **-1**, because a uniform verdict makes the elaborate audit’s incremental value harder to demonstrate. Under **weighted arm leads everywhere**, it remains **0** or at most **+1**: the audit becomes more actionable, but attribution outside Instacart remains confounded.

11. **CONFIDENCE: 4/5**

12. **FINDINGS: yes.** The audit and carefully bounded negative evidence are suitable for Findings even if the methodological novelty is insufficient for a full paper.

13. **THE ONE CHANGE**

Evidence: preregister and execute the score-level factorial diagnostic already proposed in §14, then demonstrate whether audit steps 3-4 provide information that is not recoverable from the final tuned-arm comparison alone (§6, P6.4; §14).

14. **SUPPLEMENT DEPENDENCE: MEDIUM**

The primary verdict table is in the paper, but the registered sentences, per-draw intervals, same-configuration secondary comparison, full slippage strips, and much of the verification needed to evaluate the audit are supplementary (§6, P6.4; §8; §13).

15. **COMPARISON WITH ACCEPTED PAPERS: bottom quartile**

A top-quartile accepted paper would additionally have:

- Direct validation of the audit’s diagnostic stages across the registered factorial (§2, P2.5; §6, P6.4).
- Multiple clean same-start controls that distinguish weight effects from initialization effects (§6, P6.3; §9, P9.1).
- A demonstrated decision advantage, such as avoiding failures that ordinary validation against an unweighted baseline would miss (§6, P6.1-P6.4).

# P3 review

1. **ORIGINALITY: 3/5**

2. **RESEARCH QUALITY / SOUNDNESS: 3/5**

3. **SIGNIFICANCE / CONTRIBUTION: 3/5**

4. **RELEVANCE TO IR: 4/5**

5. **CLARITY AND ORGANIZATION: 3/5**

6. **REPRODUCIBILITY: 4/5**

7. **CLAIM–EVIDENCE CONSISTENCY: 4/5**

8. **STRENGTHS**

- Scientific: The outline commendably separates guaranteed consequences, built-in checks, empirical observations, and things the bound cannot predict (§2, P2.7).
- Scientific: The score-level definition, identities, and distinct roles of the three twins are technically precise (§2, P2.3 and P2.6).
- Scientific: The bound’s applicability conditions and its failure to determine calibrated keep/drop outcomes are explicit (§2, P2.5-P2.7; §5, P5.1).
- Scientific: The popularity consequence receives a registered list-level directional check rather than being inferred directly from the theorem (§4, P4.3).
- Presentation: The limitations disclose the central tier gap and the start/weight confound unusually plainly (§9, P9.1-P9.3).

9. **WEAKNESSES**

- Scientific: The paper spends its conceptual emphasis on an elementary bound whose most visible predictions are either guaranteed by construction or demonstrated only in single runs (§2, P2.5-P2.7; §3, P3.2-P3.4).
- Scientific: The registered audit does not measure the score-level mechanism that motivates the paper, leaving the mechanism and the primary experiment only indirectly connected (§3; §5-6; §9, P9.2).
- Scientific: Six of seven settings still cannot distinguish a weight benefit from a start benefit (§5, P5.2-P5.3; §9, P9.1).
- Presentation: The title asks whether a class weight pays, but the registered answer does not appear until §6, after substantial theory and descriptive diagnosis (§1, P1.3; §§2-6).
- Presentation: The many prediction labels, evidence tags, slots, registration codes, and scenario branches make the mechanism-first story feel more complex than the underlying argument (§2, P2.7; §§5-6; §13).

10. **OVERALL EVALUATION: -1 — weak reject under the mixed outcome.**

Under **twin leads everywhere**, it remains **-1** because the negative result is clean but does not validate the mechanism across the factorial. Under **weighted arm leads everywhere**, it rises to **0**, as the configuration-level result becomes practically useful while still not separating weight from start.

11. **CONFIDENCE: 4/5**

12. **FINDINGS: yes.** The explicit separation of theorem, built-in checks, and descriptive evidence would support a well-scoped Findings paper.

13. **THE ONE CHANGE**

Evidence: add the registered per-arm slippage and saturation diagnostic to the factorial and use it to test whether the mechanism predicts any part of the observed configuration categories (§9, P9.2; §13, optional C55(6)).

14. **SUPPLEMENT DEPENDENCE: MEDIUM**

The primary category table is retained, but complete proofs, per-draw forests, same-start values, full configuration strips, and most verbatim registered statements are supplementary (§2, P2.5; §6, P6.2-P6.3; §8; §13).

15. **COMPARISON WITH ACCEPTED PAPERS: below the bar**

A top-quartile accepted paper would additionally have:

- A registered test of the mechanism itself across datasets and budgets (§3; §9, P9.2).
- A deeper or empirically discriminating mechanism beyond the immediate leaf-step inequality (§2, P2.5-P2.7).
- A tighter demonstration that the mechanism informs the registered keep/drop decision (§5-7).

# P4 review

1. **ORIGINALITY: 2/5**

2. **RESEARCH QUALITY / SOUNDNESS: 2/5**

3. **SIGNIFICANCE / CONTRIBUTION: 2/5**

4. **RELEVANCE TO IR: 4/5**

5. **CLARITY AND ORGANIZATION: 2/5**

6. **REPRODUCIBILITY: 3/5**

7. **CLAIM–EVIDENCE CONSISTENCY: 2/5**

8. **STRENGTHS**

- Scientific: The paper addresses a genuine IR problem: comparability of separately trained label scores in a merged top-K list (§1, P1.1-P1.3).
- Scientific: It includes an unweighted matched baseline, symmetric calibration, registered margins, and per-draw comparisons (§2, P2.4; §6, P6.1-P6.7).
- Scientific: The registered factorial is substantially broader than the initial Santander and Instacart observations (§6, P6.3-P6.6).
- Presentation: The research question is direct and practically meaningful (§1).
- Presentation: The conclusion is intended to end with a deployable audit recommendation rather than an isolated API observation (§9, P9.1).

9. **WEAKNESSES**

- Scientific: “Slippage” is defined at metric level in Contribution 1 and P2.3, but Theorem 1 reasons about score movements; this conflates the mechanism with its potentially sign-changing ranking consequence (§3, Contribution 1; §2, P2.3; §4, P4.1).
- Scientific: The factorial is described as covering both starts, yet a same-start twin exists only for one Instacart cell, so the design cannot support a general claim that start rather than weight determines the verdict (§3, Contribution 3; §6, P6.3-P6.6; §8, P8.1).
- Scientific: The start interpretation is foregrounded before the scope caveat and repeatedly risks causal or weight-specific overinterpretation (§1, P1.3-P1.4; §6, P6.4-P6.6; §9, P9.1).
- Presentation: A registration ledger and six floats occupy scarce body space while the related-work treatment is only about 16 lines (§5, P5.3; §7; §8).
- Presentation: The dense decision section combines rules, previous draws, factorial design, factorial results, rare-label analyses, popularity, and the Recipe, obscuring which result answers the main question (§6, P6.1-P6.9).

10. **OVERALL EVALUATION: -2 — reject under the mixed outcome.**

Under **twin leads everywhere**, this remains **-2**. Under **weighted arm leads everywhere**, it rises only to **-1** because the score/metric conflation and start/weight confound remain architectural problems.

11. **CONFIDENCE: 5/5**

12. **FINDINGS: yes.** The underlying scoped observations could support Findings after substantial reframing, despite this outline not being ready.

13. **THE ONE CHANGE**

Wording and architecture: redefine slippage as a score-level promised-minus-realized shift, call metric differences its “ranking consequence,” and revise every central and start-related claim to respect that distinction (§2, P2.3; §3, Contribution 1; §4).

14. **SUPPLEMENT DEPENDENCE: HIGH**

The outline relies on an unresolved C55-type relocation of registered sentences while simultaneously budgeting little room for the longest outcomes; the reader may need the supplement to reconstruct what was registered, moved, or paraphrased (§6, P6.3-P6.7; §9; §13).

15. **COMPARISON WITH ACCEPTED PAPERS: below the bar**

A top-quartile accepted paper would additionally have:

- A coherent score-level construct whose mathematical bound and empirical measurements use the same unit (§2, P2.3; §4, P4.1).
- Multi-setting same-start controls or strictly configuration-level claims (§6, P6.3-P6.6; §8, P8.1).
- A substantially leaner presentation with the registration ledger moved out of the body and adequate positioning against related work (§5, P5.3; §7).

# Ranking

1. **P2** — Best overall because the audit-first structure most clearly aligns the registered factorial with the claimed practical output, while keeping the score-level definition and theoretical scope reasonably precise.
2. **P1** — The strongest phenomenon-led scientific narrative, but it foregrounds the quantity with the weakest evidence tier and delays the registered result.
3. **P3** — Exceptionally careful about what is guaranteed versus observed, but it gives too much prominence to an elementary mechanism and reaches the title’s registered answer too late.
4. **P4** — Clearly last because it conflates score-level slippage with metric-level consequences and overstates what the mostly non-same-start factorial can identify.

# Strongest shared reject reason

Across all four, the central explanatory claim is not evaluated by the primary registered experiment: score-level slippage and its start/budget structure are established mainly through single full-data runs on two datasets, while the factorial measures keep/drop outcomes and confounds start with weight outside one Instacart cell. Consequently, the paper can show that configurations differ and can provide a registered decision rule, but it cannot yet establish at full-paper strength that its proposed diagnostic mechanism generalizes or explains those decisions.