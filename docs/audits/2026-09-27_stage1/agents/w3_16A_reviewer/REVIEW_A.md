# REVIEW_A: ECIR Reviewer A (agent W3-16A), plan-level outlines P1-P4

Reviewer stance: typical careful ECIR 2027 full-paper PC member (about one paper in four accepted), form = `packs/RUBRIC_OUTLINE.md`. I judged each outline as the paper it would become if executed competently. I did not try to map any outline to an existing draft. Outline length and detail were not scored.

Citation key: `P1/¶P5.4` = outline P1, paragraph P5.4. `P1/§9` = outline P1, template item 9. `(P4.md:48)` = file line in `packs/w3_blind/`. Weaknesses are tagged **[C]** for scientific content and **[P]** for presentation.

## Score summary

| | Orig | Quality | Signif | Relev | Clarity | Repro | Claim–evid | Overall (mixed) | Conf | Findings | Placement |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 phenomenon first | 3 | 3 | 3 | 3 | 3 | 4 | 4 | **-1** | 3 | yes | below the bar (close to bottom quartile) |
| P2 method (audit) first | 2 | 2 | 3 | 3 | 4 | 4 | 3 | **-1** | 3 | yes | below the bar |
| P3 mechanism first | 3 | 3 | 3 | 3 | 4 | 4 | 4 | **0** | 3 | yes | bottom quartile |
| P4 verdict first, start as headline | 2 | 2 | 2 | 3 | 2 | 3 | 2 | **-2** | 3 | no | below the bar |

All four share the same evidence, so the content-driven sub-scores (relevance, reproducibility, and most of significance) barely move. The architectures differ in claim–evidence discipline, clarity and page safety.

---

## P1: phenomenon first (class-weight slippage, then its bound, then list consequences, then the registered audit)

1. **Originality: 3.** It names a score-level quantity, class-weight slippage against a matched twin in merged one-vs-rest lists, and bounds it before training. Every ingredient is known: prior correction, leaf-step clipping and the library start rules (P1/¶P8.1-P8.3).
2. **Quality / soundness: 3.** Tiers are labelled throughout. The lead evidence, however, is single-seed full-data runs on two datasets with one weight (P1/¶P3.1-P3.3, CL-1..CL-3). Parts of "existence" are guaranteed by arithmetic (P1/¶P4.2(b): all 24 Santander labels at c <= 0.7) or by construction (P1/¶P3.3: "W0 begins with zero slippage").
3. **Significance: 3.** Practitioners get two usable results: a metadata-only feasibility check (Tηc against ln w_j) and a documented failure of the textbook inverse. Its reach is limited by scale, and every Instacart model trails a repeat-purchase heuristic (P1/¶P5.4, CL-15).
4. **Relevance to IR: 3.** The paper connects to result merging and popularity (P1/¶P5.3, ¶P7.4), but its core is a boosting and calibration property.
5. **Clarity: 3.** The page-2 worked example and the answer-bearing headings are strong. Against that, nothing links the slippage sections (§§3-5) to the keep decision (§6), which the outline itself notes (P1/§12, P1.md:246). ¶P5.4 and ¶P5.5 also pack about 25 numbers into about 24 lines (P1.md:116-117).
6. **Reproducibility: 4.** The code, registrations and pinned library facts are in place (P1/¶P2.7, ¶P10.3).
7. **Claim–evidence consistency: 4.** Every claim carries its tier and scope, and a free scope sentence comes before every registered start sentence (P1/¶P1.5, ¶P6.5, ¶P10.2). Points were deducted because the headline rests on T3 evidence, and because the central claim and abstract Opening L say that "from the weighted prior it realized most of it" without noting that the start inserts most of it (P1.md:15, :56 against :97).
8. **Strengths**
   - The lead holds under every outcome: §§2-5, both figures and Table 1 rest on opened data, so the centre of the paper survives every registered outcome (P1/§10).
   - The page-2 worked example (15.9 nat promised, at most 12 nat reachable at c = 2, so a shortfall is certain) makes both the phenomenon and the bound concrete in one display (P1/¶P1.2, §8 Fig. 1).
   - Registered checks (RC-T4, RC-T5, R-POP) sit next to the single-run evidence they support, not in a separate section (P1/¶P3.2, ¶P5.2, ¶P5.3).
   - The Results sections carry no interpretation and the Discussion carries no new number. Its variants are written in advance and selected mechanically (P1/¶P7.1, §10).
   - It keeps four floats; the ledger and per-draw forests go to the supplement (P1/§9).
9. **Weaknesses**
   - [C] The protagonist exists only at T3. The registered factorial measures keep/drop categories, not slippage, so the headline quantity is never measured under registration (P1/§11, ¶P9.2).
   - [C/P] Some results are presented as findings although they hold by construction: the capped shortfall wherever ln w_j > 2Tηc, no score at 1.0 under a cap at T = 60, and W0's near-realization. Nothing in the central claim or abstract tells readers which is which (P1/§2, ¶P0 Opening L, ¶P4.2).
   - [P] The paper reads as two papers joined together. The only T1 result arrives on pp. 7-8 and connects to §§3-5 only through the Discussion (P1/¶P6.5, ¶P7.1, §12).
   - [P] The ranking-consequence section is overloaded: ¶P5.4 and ¶P5.5 stack numbers across protocols, caps and budgets, and nothing marks which of them is primary (P1.md:116-117).
   - [P] The registered factorial readings other than the keep verdict (headline, rare-label, Instacart, N0, milder weight) exist only in Supp. S8 (P1/¶P6.5). A reviewer who reads only the PDF sees categories without their registered readings.
10. **Overall: -1** (weak reject, close to borderline). Twin leads everywhere: unchanged (-1). The phenomenon stands and the negative verdict is clean. Weighted arm leads everywhere: unchanged (-1). Outside Instacart the lead belongs to a weight together with its start (P1/¶P6.5 scope sentence).
11. **Confidence: 3.**
12. **Findings: yes.**
13. **The one change** (evidence): before opening, register a descriptive score-level diagnostic for every factorial arm, reporting its realized share and share at 1.0 at B60 and B*. The outline calls this C55 (6) (P1/§11, §14). The headline quantity would then be measured under registration on seven settings. Failing that, print the tier gap in the Fig. 1 and Table 1 captions.
14. **Supplement dependence: MEDIUM.** The supplement holds four things the argument needs: the registered factorial readings in S8 (P1/¶P6.5), the standard errors in S-I (¶P6.2), the proofs of Theorem 1(a) and (c) (¶P4.2), and the Santander same-start full-data runs (¶P2.2). The last are the only same-start evidence outside Instacart and bear directly on the confound.
15. **Comparison with accepted papers: below the bar (close to bottom quartile).** A top-quartile paper on this topic would have: (a) the phenomenon measured over several seeds on larger IR datasets whose models beat simple heuristics; (b) a remedy compared with established alternatives such as logit adjustment, propensity-weighted losses or resampling; (c) a result on how much is realized inside the feasible region, not only a feasibility bound (P1/¶P4.4 admits the bound is necessary but not sufficient).

---

## P2: method first (the five-step matched-twin audit)

1. **Originality: 2.** The leading contribution is a procedure: fit an unweighted baseline, add ln w_j, compare the two tuned and calibrated alike. That is formalized standard practice. The genuinely new parts, score-level slippage and the feasibility bound, are demoted to audit steps (P2/¶P2.3-P2.5; P2/§12, P2.md:194).
2. **Quality / soundness: 2.** The audit is claimed to "detect" and "flag" (P2/§2, CL-05, CL-22), but no analysis shows that steps 3-4 predict or explain the verdict of step 5. Proposition 2 explicitly does not cover the own-tuned twin used in step 5 (P2/¶P2.1, ¶P2.4), and the factorial computes no slippage (P2/§11, P2.md:191).
3. **Significance: 3.** It gives practitioners a cheap checklist they can run directly: one unweighted fit plus the configuration's metadata (P2/¶P2.5, ¶P7.3).
4. **Relevance to IR: 3.** It has the best IR hook, opening with result merging (P2/¶P1.1) and closing with an IR reading (¶P7.4). The substance is the same as in the other outlines.
5. **Clarity: 4.** Each RQ corresponds to one audit stage (P2/¶P1.3), and Table 1's column groups are named after the audit steps (P2/§8). Deductions: §2 runs to 70 lines before the first result, the five steps are repeated in the Recipe (P2/§12), and the central claim is a single sentence of about 150 words (P2/§2).
6. **Reproducibility: 4.** Library versions, API routes and hash-pinned arrays are all stated (P2/¶P2.7, ¶P10.3).
7. **Claim–evidence consistency: 3.** The descriptive claims are well tiered (CL-01..CL-14). The method-level claims outrun the evidence. Contribution 3 says "each remediation candidate [is] audited as one more configuration" (P2.md:14). The S-D reading says "every remediation candidate fails at scale" (P2/§10, P2.md:187; ¶P7.2). Yet the inverse and per-label normalization (P2/¶P5.3) are not factorial arms.
8. **Strengths**
   - It has a single organizing spine: every section answers one audit step, so the paper reads as a procedure that can be run (P2/¶P1.3, ¶P2.5).
   - Table 1 shows the whole chain from diagnosis to decision in one float, with column groups for promise and budget, slippage, ranking consequence and registered decision (P2/§8).
   - All remedies are treated the same way, as further configurations audited with the same measurements. The one-arm calibration pitfall is made explicit (P2/¶P5.1-P5.4).
   - The start/weight confound becomes an explicit requirement of step 5 ("name the start; use a same-start twin where one exists"; P2/¶P7.3(3), ¶P6.4).
   - The registered start sentence is preceded by a scope-first sentence and is not the paper's last word (P2/¶P1.5, ¶P10.2).
9. **Weaknesses**
   - [C] The contribution is a method that is never validated. Nothing shows that its diagnostic steps change or predict the decision, and the registered factorial tests verdicts only (P2/§11, ¶P6.4).
   - [C/P] The least original element leads the paper. A reviewer who knows routine baseline comparison, or Caplin et al.'s loss-calibration test, will score originality low (P2/§12, ¶P1.2).
   - [C] Under S-B and S-D the audit returns the same verdict everywhere, so the need for a per-configuration audit is not shown. The outline itself says "significance is lowest here" (P2/§10, P2.md:185-187).
   - [C] The outcome readings overreach: "each remediation candidate at scale" includes the inverse and normalization, which the factorial does not run (P2/¶P7.2, §10 S-D).
   - [P] The page plan is fragile. The worst case ends exactly at p. 12, l. 47. Without the C55-type record, §6 grows by 18-26 lines and Fig. 2 has to leave the body (P2/§9, P2.md:171-176).
10. **Overall: -1.** Twin leads everywhere: drops to -2, because a uniform verdict undermines the premise that a per-configuration audit is needed. Weighted arm leads everywhere: unchanged (-1). The verdict differs by start, which fits the premise, but start and weight are confounded outside Instacart.
11. **Confidence: 3.**
12. **Findings: yes.**
13. **The one change** (evidence, or else wording): validate the audit. Register before opening a descriptive diagnostic of each factorial arm (realized share, share at 1.0), print it beside the Table 2 categories, and state in advance what agreement between the two would mean. If that cannot be done, reframe contribution 1 as a measurement rather than a method.
14. **Supplement dependence: MEDIUM.** The supplement holds the PREREG_v2 section-12 sentences, the per-draw figures, S-J, the naming map (Theorem 1 becomes Proposition 2 / Corollary 1) and the factorial's registered readings in S8 (P2/§13, ¶P6.4). The proofs are in S9.
15. **Comparison with accepted papers: below the bar.** A top-quartile paper would have: (a) evidence that the method beats simple policies on held-out decisions, for example audit-guided choice against "always weight" and "always twin"; (b) larger IR benchmarks with competitive baselines; (c) several training seeds behind every audited quantity.

---

## P3: mechanism first (start and step budget as the bound's two terms, predictions checked, then the audit)

1. **Originality: 3.** The ingredients are the same as elsewhere. Sorting the bound's consequences into guaranteed, built-in, observed and not predicted is a genuine contribution to how the study is framed (P3/¶P2.7, P3.md:78-84).
2. **Quality / soundness: 3.** This is the best-scoped outline. Results that hold by construction are printed as checks, not findings (P3/¶P2.7 P2 and P3, K6, K8), and what the bound does not predict is stated (N1-N3). The observed parts still rest on single-seed runs on two datasets (P3/¶P3.2-P3.4).
3. **Significance: 3.** The feasibility check works from metadata alone. The reading that the textbook inverse re-injects popularity at a strength set by the step budget has a direct IR link (P3/¶P4.3, ¶P7.3).
4. **Relevance to IR: 3.** IR relevance comes second to the boosting mechanism. Lists and popularity enter only in §4 and ¶P7.3.
5. **Clarity: 4.** Each prediction is checked in §§3-4 under its own label (P3/¶P2.7), which makes the argument easy to trace. The confound is stated before any result (¶P5.3), and §6 reports results only. The cost is that pp. 2-4 are theory (§2, 67 lines).
6. **Reproducibility: 4.** It states the API start rules, the code test, the synthetic intercept check and the pinned versions (P3/¶P2.4, ¶P3.1).
7. **Claim–evidence consistency: 4.** The confound is stated in the abstract (the last free sentence), the Introduction (¶P1.3), the design section (¶P5.3) and the Limitations (¶P9.1). Two deductions. The body prints "pre-registered replication" for five overlapping 90% subsamples of one period (P3/¶P6.1, ¶P10.1, ¶P7.2; P3.md:115, :142). The RQ's "when and why" (P3/§1) invites a causal reading that the rest of the outline avoids.
8. **Strengths**
   - It separates what is guaranteed, what is built in and what is observed (P3/¶P2.7; K4-K8), which answers in advance the objection that the confirmations are trivial.
   - It states what the bound does not predict (N1-N3), which makes the audit necessary rather than redundant (P3/¶P2.7, ¶P5.1).
   - Everywhere the registered start sentence prints, a statement of the confound comes first, and the Conclusion adds a non-causal accompaniment (P3/¶P1.3, ¶P5.3, ¶P10.2-¶P10.3; §13).
   - It has the safest page plan: 29 optional lines with a stated cut order, and a typical end at p. 12, l. 6-15 (P3/§9, P3.md:202).
   - Related work gets more than 0.75 page, with one differentiation sentence per lineage (P3/§8 ¶).
9. **Weaknesses**
   - [C/P] The paper's spine is a bound that reviewers will call a one-line consequence of leaf clipping, and it fills pp. 2-4 before any IR-visible result (P3/§12, ¶P2.5).
   - [C] The mechanism does not predict the registered decision (N2, N3). Under S-B or S-D it becomes a mechanism paper with an unconnected audit attached (P3/§12, ¶P7.1 S-D branch).
   - [C] The observed half of the mechanism rests on single full-data runs on two datasets. The registered factorial tests none of the predictions P1-P4 at its own budgets (P3/¶P9.2, §11).
   - [P] Calling overlapping 90% subsamples of one period a "pre-registered replication" in the body is an overclaim that reviewers will notice (P3/¶P6.1, ¶P10.1). The outline's own proposed S8 note does not reach the body text (P3/§14).
   - [P] IR relevance comes second: the headline is a property of boosting, and result merging and popularity appear only in ¶P4.3 and ¶P7.3.
10. **Overall: 0** (borderline). Twin leads everywhere: may drop to -1, because the mechanism and the verdict come apart (P3/¶P7.1 S-D). Weighted arm leads everywhere: unchanged (0), because the confound stated beforehand keeps the lead at configuration level (P3/¶P5.3).
11. **Confidence: 3.**
12. **Findings: yes.**
13. **The one change** (evidence): extend the prediction checks to the factorial. Before opening, register a descriptive diagnostic of every factorial arm: the guaranteed shortfall at B60 wherever ln w_j > 2Tηc, and the realized share and share at 1.0 at B* (P3/§14, C55 (6)). The mechanism would then be tested under registration on seven settings and linked to Table 2.
14. **Supplement dependence: MEDIUM.** The supplement holds the factorial's registered readings in S8 (P3/¶P6.2) and the proofs (¶P2.5). It also holds the Santander same-start full-data values (P3/§8 supplement row; §3 optional fill), the only same-start evidence outside Instacart.
15. **Comparison with accepted papers: bottom quartile** (borderline accept). A top-quartile paper would have: (a) a theory of magnitude inside the feasible region, not only feasibility (N1); (b) evaluation at extreme-classification or recommender scale against strong baselines; (c) several seeds behind the observed predictions.

---

## P4: verdict first, with the start as the headline

1. **Originality: 2.** The headline rests on the start rule, which is public library behaviour (P4/¶P1.3, §12). Slippage is defined as a decomposition of a metric gap (P4/¶P2.3, contribution 1).
2. **Quality / soundness: 2.** Four problems.
   - The start is framed as the decisive choice although it is confounded with the weight on six of seven settings (P4/§11, §10 S-A).
   - ¶P5.2 compares calibrated W (0.788) with the twin's 0.808, which ¶P2.3 gives as the raw, uncalibrated twin value. Meanwhile ¶P6.1 reports that calibrating only the weighted arm reversed two verdicts (P4.md:36, :48, :51).
   - The PREREG_v2 section-12 sentences are paraphrased in ¶P6.4 (P4.md:54), although §13 says verbatim restoration is required (P4.md:121).
   - ¶P2.5 says XGBoost's automatic intercept "runs W0" without restricting this to w = n-/n+, while the study also runs a square-root weight (P4.md:38).
3. **Significance: 2.** If the start sentence prints, the take-away reads as an API note. The mechanism sections add little beyond it.
4. **Relevance to IR: 3.**
5. **Clarity: 2.** The weight of the paper sits in one place: §6 runs to about 123 lines and mixes rules, opened and sealed results, design, all registered templates, a forest plot, rare labels, popularity and the Recipe (P4/§5 item 6, §9). Further:
   - There are six floats, including an in-body registration ledger (P4/§8).
   - The first display appears on p. 5.
   - Fig. 2 asks which configurations realize "1±0.1" of ln w_j, a display constant with no substantive meaning (P4/¶P4.2, §8).
   - Related work gets 16 lines (P4/§5 item 7).
6. **Reproducibility: 3.** The in-body ledger helps. The XGBoost intercept statement is incomplete for the milder weight (P4/¶P2.5).
7. **Claim–evidence consistency: 2.** The registered budget, start and utilities sentences print in the Introduction with no scope sentence before them (P4/¶P1.4; §11, P4.md:115). Claim C7, "W0 … leads its twin uncapped", appears in the claim map without the caveat that this twin is at its weakest cap (P4/§7 C7). Contribution 3 claims a factorial over "both starts" without saying that the twin starts at the prior only on Instacart (P4/§3). ¶P3.3 credits Santander with "all 11 runs", but 11 is the capped total across both datasets and the same paragraph says Instacart differs (P4.md:41, :46).
8. **Strengths**
   - It depends least on the supplement: registered templates, the category matrix, the per-draw forest and the ledger all sit in the body (P4/¶P6.3-P6.7).
   - The title's question maps directly onto the registered decision, and the Recipe collects the practical output in one place (P4/¶P6.9).
   - The one-arm calibration pitfall is stated at the start of the decision section (P4/¶P6.1).
   - The opened PREREG_v2 results (R1 for W; R3 for W0 on Santander LightGBM) are reported with their scope (P4/¶P6.4, C8).
   - The central claim is short and memorable (P4/§2).
9. **Weaknesses**
   - [C/P] The start is overclaimed as the headline. The start sentence prints in the abstract, Introduction and Conclusion before any scope caveat, while start and weight are confounded on six of seven settings and the one same-start cell trails a repeat-purchase heuristic (P4/§11, ¶P1.4, ¶P9.1).
   - [C] The instrument is not the phenomenon. The metric-level definition (P4/¶P2.3) names a ranking consequence, while the phenomenon the paper shows is a score-level shortfall and saturation (¶P3.1-¶P3.3).
   - [P] Section 6 is overloaded at about 2.6 pages, and the body carries six floats plus the registration apparatus (P4/§5, §8, §9).
   - [P] The page count may not close. Title and abstract are budgeted at 21 lines for a 250-word abstract, and the plan leaves 0-2 free lines, or a spill, under the longest registered text, with the Fig. 3 move undecided (P4/§9, §14; P4.md:93, :103, :125).
   - [C] The claims are internally inconsistent in three places: the one-sided calibration comparison in ¶P5.2 against ¶P6.1, the paraphrased registered sentences in ¶P6.4 against §13, and the run count in ¶P3.3.
10. **Overall: -2** (reject as outlined). Twin leads everywhere: rises to -1, because the start sentence does not print and the overclaim disappears (P4/§10). Weighted arm leads everywhere: stays -2, because the start sentence then most likely prints without scope.
11. **Confidence: 3.**
12. **Findings: no** as outlined. It would be yes if the start headline were scoped and the one-sided comparison fixed.
13. **The one change** (wording and architecture): stop leading with the start. Put the confound and scope sentence before every registered start sentence, and define slippage at score level.
14. **Supplement dependence: LOW.** Most material is in the body; the price is density and page risk.
15. **Comparison with accepted papers: below the bar.** A top-quartile paper would have: (a) a headline scoped to its evidence, with a same-start comparison on more than one cell; (b) larger datasets with competitive baselines; (c) a lean body that leaves the registration ledgers to an appendix.

---

## Ranking

1. **P3.** It has the most careful claim–evidence discipline: built-in and observed results are kept apart, the bound's non-predictions are stated, and the confound comes before any result. Its page plan is also the safest. The price is elementary theory on pp. 2-4.
2. **P1.** It has the strongest opening, with a page-2 worked example and a lead that holds under every outcome. However, its headline rests on T3 evidence, part of which holds by construction without being flagged, and no bridge connects the phenomenon to the audit.
3. **P2.** It has the clearest organizing spine and the best IR hook. However, it claims a method it never validates, and its value collapses if the twin leads everywhere.
4. **P4.** It overclaims the start as the headline, defines slippage at metric level, overloads Section 6, and risks a page spill.

## Single strongest shared reject reason

The paper's most interesting content, class-weight slippage and its step-budget bound, rests on dated single-seed full-data runs on two datasets plus an elementary clipping inequality. The only registered primary evidence answers a narrower, different question: keep or drop against an unweighted twin. That evidence comes mostly from small benchmarks whose margins are often unresolvable, with the start confounded with the weight on six of seven settings, and on the one large-label dataset every model trails a repeat-purchase heuristic. No architecture can give the paper a central claim that is at once novel, significant for IR, and carried by its strongest evidence. The registered descriptive slippage diagnostic on the factorial arms, which P1, P2 and P3 each propose, is the only lever named in any outline that addresses this.

Secondary shared issues:
- [P] Awkward registered templated sentences print in the abstract, Introduction and Conclusion of every outline.
- [P] Registered readings that matter are moved to an anonymous-repository S8, which reviewers are not obliged to read (P1/¶P6.5, P2/¶P6.4, P3/¶P6.2).
- [C] No competing imbalance method is compared (P2/¶P9.1).

---

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md (sections 1-6)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/RUBRIC_OUTLINE.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/w3_blind/P1.md (all 311 lines)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/w3_blind/P2.md (all 276 lines)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/w3_blind/P3.md (all 310 lines)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/w3_blind/P4.md (all 127 lines)

## Sources NOT read
- Every other project file: draft 13, the mocks, prereg/, deviations, audits, handoffs, the key and other agents' reports. NOT ACCESSED by instruction (blind reviewer).
- `fable_stage1/agents/`: I listed the directory's folder names once, to check whether my output folder existed. I opened no folder or file in it and used no name to match an outline to its author.
- BOUNDARY.md: NOT ACCESSED. My task named only the rubric and the four outlines, and I touched no result-bearing file.

## Forbidden areas
I opened, listed, grepped or previewed none of fx_results/, fx_logs/, fx_display_real_partial/, the Drive eb_results/factorial folder, or any factorial experiment folder. The only near-miss was the directory listing of `fable_stage1/agents/` described above; it contains no result files. No sealed content was exposed and no incident file was needed.

## Confidence
Medium. The outlines are detailed enough to score architecture and claim–evidence discipline, but actual readability, float heights and page fit can only be judged on built PDFs.

## Biggest concern
The four architectures differ mainly in presentation and claim discipline, while the dominant reject reason is shared content: a T3 protagonist, a registered test of a different question, a confounded start, small benchmarks and a weak large-label setting. My one-point overall spread between P3 and P1 (0 vs -1), and between P1/P2 and P4, is therefore within what reviewer-to-reviewer noise could produce. The integrator should treat the ranking as more reliable than the absolute scores. In addition, each outline's own self-critique (item 11-12) was written by its author, and outlines that criticize themselves more openly may have drawn more of my scrutiny. I checked every weakness I list against the outline's own paragraphs, not against its self-assessment, but that bias cannot be ruled out entirely.
