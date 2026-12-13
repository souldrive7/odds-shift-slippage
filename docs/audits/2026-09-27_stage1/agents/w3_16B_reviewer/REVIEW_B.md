# Blind Review B — Plan-Level Outlines P1-P4 (ECIR 2027 Full Paper)

Reviewer role: programme-committee member, full-paper track, 12-page LNCS, double-blind, roughly one paper in four accepted. Four outlines (P1-P4) of the same registered study are judged purely as architectures — what each claims, what leads, what each display does, how evidence tiers and scope are handled, how each survives each outcome, and page feasibility. No attempt was made to identify which outline is the current draft.

---

## P1 — "Phenomenon first"

1. **Originality:** 3. Score-level slippage against a matched twin, tied to exact raw/inverted identities (Definition 1, §2), is a genuine if narrow instrument. Novelty relative to prior-shift correction and logit adjustment (P8.1-P8.2) is incremental and honestly scoped.

2. **Quality/soundness:** 3. Theorem 1(b)/(c) is proved and tiers (T1-T4) are attached almost everywhere (P3.1-P3.4). But the outline's own §11 admits the headline phenomenon is shown "only in dated single full-data runs on two datasets and one weight," while the sole registered primary evidence (Table 2, §6) tests keep/drop, not slippage magnitude — a real gap between the headline claim and what is actually registered.

3. **Significance/contribution:** 3. A pre-training feasibility check and a documented saturation effect are useful diagnostics (Recipe, P7.3), but the paper's own remedies are "candidates, not fixes" (§7) — no remedy is shown to reliably work.

4. **Relevance to IR:** 4. Engages result merging, popularity re-injection, and evaluation practice (P7.4, P8.4) on two real recommendation datasets.

5. **Clarity/organization (predicted):** 3. The phenomenon → bound → consequence → audit arc (§1-§6) is intuitive, but the outline commits to heavy scenario-conditional sentence machinery (P1.5, P6.5, many bracketed slots per section); §12 itself worries a skimming reviewer will see "two papers stapled together."

6. **Reproducibility:** 5. Exemplary discipline: every claim tagged T1-T4, a plan ledger with hashes (Supp. S-P), deviation records (C45-C59) with filing order, code checks for the start rule.

7. **Claim-evidence consistency:** 3. Mostly rigorous, but the Abstract/Introduction lead with the phenomenon (T3, single runs) before any registered (T1) evidence appears — an ordering that risks the reader forming an impression before the weakest-tier evidence is disclosed.

8. **Strengths (≤5):**
 - Exact score-level identities (raw = shifted twin − s; inverted = twin − s) give a falsifiable, auditable definition (P2.4-P2.5).
 - Concrete worked example on Santander's rarest label anchors the theory on page 2 (P1.2, Fig. 1).
 - Every outcome (S-A..S-E) has a pre-written, non-causal reading fixed before unsealing (§10).
 - Instacart's repeat-purchase baseline shortfall is disclosed plainly, not buried (P3.4, Table 1 last row).
 - Related Work correctly scopes the contrast with Caplin et al. by population-exact vs. finite-booster realization (P1.3).

9. **Weaknesses (≤5, most damaging first):**
 - Central claim rests on T3 evidence while the only T1 evidence answers a different question (§11, self-admitted).
 - Start rule is confounded with weight on 6 of 7 factorial settings; the one control (Instacart N0) itself carries a residual start handicap (P9.1).
 - Dense per-scenario bracket apparatus (P1.5, P6.5, P10.2) risks a mechanically generated feel.
 - Fig. 1's redesign is unvalidated pending a blind reader test; two earlier redesigns already lost such tests.
 - Theorem 1(b) is a short leaf-clipping inequality the outline itself elsewhere calls "textbook, not a finding" — technical novelty is thin.

10. **Overall:** **-1** (weak reject) under the mixed outcome. Under "twin leads everywhere": largely unchanged, reads as a clean negative result but the phenomenon-first lead then over-promised relative to the audit's delivery. Under "weighted arm leads everywhere": does not rise much, because the confound (only Instacart isolates start) is stated up front and a careful reviewer will still ask whether the win belongs to the weight or the start.

11. **Confidence:** 3.

12. **Findings:** yes.

13. **The one change:** File the optional registered descriptive slippage diagnostic on the factorial arms (the outline's own C55(6) proposal, §14) so the headline phenomenon has registered, at-scale support instead of resting entirely on single full-data runs.

14. **Supplement dependence:** MEDIUM — per-draw forests, the XGBoost mirror of Fig. 1, the R-POP probe, and the full plan ledger sit in the supplement, but the primary registered table and rule stay in the body.

15. **Comparison with accepted papers:** below median. A top-quartile paper here would additionally have (a) registered, at-scale evidence for the mechanism it leads with, not only for the keep/drop decision; (b) a remedy shown to reliably work rather than four partial remedies; (c) a page-2 display already validated with readers.

---

## P2 — "Method/audit first"

1. **Originality:** 3. Same instrument, repackaged as a general five-step procedure (P2.5) rather than a one-off observation — a slightly more original framing of the same content.

2. **Quality/soundness:** 4. Leading with the audit forces an explicit statement of what each step costs ("steps 1, 2 and 4 cost one unweighted fit and the configuration," P2.5), a more disciplined presentation of the same evidence-tier gap that P1 also has (P7.2 states the gap as a property of the method rather than as an unmet promise).

3. **Significance/contribution:** 3. Framing the contribution as a reusable audit rather than a fact about two datasets is marginally higher-significance packaging of identical evidence.

4. **Relevance to IR:** 4. Same IR grounding (P8.4) plus an explicit closing sentence tying the audit to result merging's "known, deliberate per-source distortion" (P7.4).

5. **Clarity/organization (predicted):** 4. RQ1-RQ4 map directly onto the audit's own steps (P1.3); section titles ("The Matched-Twin Audit," "RQ4 · What Does the Registered Audit Keep?") are more informative than P1's.

6. **Reproducibility:** 5. Same discipline as P1 (T1-T4 tags, plan ledger, C45-C59 deviations, code checks).

7. **Claim-evidence consistency:** 4. The loudest claim ("here is a checkable procedure") is the one best supported by the outline (the procedure is well-specified and cheap); the weaker-tier slippage-magnitude finding is subordinated rather than headlined, reducing overclaim risk relative to P1.

8. **Strengths (≤5):**
 - Explicit step-by-step cost accounting (P2.5) makes adoption concrete.
 - Draft abstract (§4) has a word-counted free/registered split with an explicit shortening order (F4→F3→F2→F1).
 - The four-way conditional Discussion (P7.2) reads each scenario without introducing a new number.
 - Crisp Related Work differentiation sentences against Caplin et al. and logit adjustment (P8.1-P8.2).
 - Unusually candid self-critique (§11-12): "the factorial was designed to test verdicts, not the audit... its necessity is hard to show" under S-B/S-D.

9. **Weaknesses (≤5):**
 - Method-first framing risks a slow start: 70 lines of procedure (§2) before any RQ is answered.
 - Same confound (6 of 7 settings) and same T3-only support for the mechanism (§11: "the method's own central quantity lives only in dated single full-data runs").
 - The outline's own summary — "elementary and not itself validated" (§11) — is a blunt admission the procedure's *usefulness*, not only the phenomenon, is under-evidenced.
 - Section 2's length (~1.5 pages before any result) is a pacing risk under the page budget.

10. **Overall:** **-1** (weak reject), comparable to P1 but with slightly better claim-evidence match. Under "twin leads everywhere": essentially unchanged — "the audit is a cheap negative test" (§10) is a coherent takeaway for a method-first paper. Under "weighted arm leads everywhere": may rise marginally more than P1, since the confound is already framed as "a documented requirement of step 5" rather than a discovered flaw.

11. **Confidence:** 3.

12. **Findings:** yes.

13. **The one change:** Add a direct demonstration that the audit's diagnosis (not just its keep/drop verdict) catches a failure a naive deployment would miss, answering the outline's own objection that the factorial tests verdicts, not the audit.

14. **Supplement dependence:** MEDIUM — similar split to P1.

15. **Comparison with accepted papers:** below median, marginally closer than P1. A top-quartile paper would add (a) evidence the audit's diagnosis itself, not only its output, improves decisions; (b) more than one confounded control cell; (c) a shorter Section 2.

---

## P3 — "Hybrid, most self-corrected"

1. **Originality:** 3. Same instrument, plus a genuine (small) broadening: the Discussion generalizes the instrument to "any intervention that promises a known logit shift (sampling corrections, prior or propensity rescaling)" (P7.3) without new data.

2. **Quality/soundness:** 4. The only outline to split "Theorem 1(a)-(c)" into a named Lemma/Proposition/Corollary structure with an explicit naming map to the registered texts (§13), separating a trivial restatement (Lemma 1) from the substantive inequality (Proposition 2) and its corollary — easier to audit than a single monolithic "Theorem 1."

3. **Significance/contribution:** 4. Section 2 explicitly enumerates "what the bound predicts, and what it does not" (P2.7: P1-P5 predicted, N1-N3 explicitly not predicted) — the clearest statement across all four outlines of the boundary of the paper's own claims.

4. **Relevance to IR:** 4. Same grounding as P1/P2, with the generalization sentence (P7.3) nudging relevance slightly wider.

5. **Clarity/organization (predicted):** 4. The "what survives each outcome" table (§10) and registration-compliance table (§13) are the most systematic of the four, and the outline catches and schedules a fix for a real template-logic bug: the "none H" budget sentence "can print a false clause when W also leads at B60" (§14), fixed before any result is opened.

6. **Reproducibility:** 5. The most detailed registration-compliance table of the four, an explicit code-gate list, and the same T1-T4 discipline.

7. **Claim-evidence consistency:** 4. The explicit N1-N3 "not predicted" list (P2.7) is the strongest, most direct claim-evidence hygiene among the four outlines.

8. **Strengths (≤5):**
 - Lemma/Proposition/Corollary separation and naming map sharpen what is proved versus observed (§2, §13).
 - Explicit bookkeeping of predicted / built-in / not-predicted consequences (P2.7).
 - The confound is stated three times, always accompanied by a non-causal scope sentence, with an explicit "accompanied, not moved" tracking principle (§13).
 - A template-logic bug is caught and scheduled for a pre-opening fix (§14) rather than discovered post hoc.
 - An honest, data-free generalization sentence broadens claimed scope without overclaiming (P7.3).

9. **Weaknesses (≤5):**
 - Same fundamental evidence-tier gap as P1/P2 (§11): headline mechanism is T3; only the keep/drop decision is T1.
 - The longest, most apparatus-heavy outline of the four (13-14 top-level sections, extensive anchor bookkeeping) — a planning strength but a real risk the *printed* paper, not just the plan, becomes dense.
 - Self-flagged "small duplication" between the five audit steps (§2) and the Recipe (§7) (§12).
 - Renaming Theorem 1 requires a new supplement naming map and risks confusing readers cross-referencing earlier registered texts or the public preprint under the old name (§13-14).

10. **Overall:** **0** (borderline) — marginally the strongest of the four given its correctness safeguards and clearest scope bookkeeping. Under "twin leads everywhere": likely drops to -1, since the elaborate apparatus then reads as overbuilt for what becomes a clean negative result. Under "weighted arm leads everywhere": may rise slightly more than P1/P2, since the explicit N1-N3 boundary list pre-empts the obvious "but the audit doesn't explain why" objection.

11. **Confidence:** 3.

12. **Findings:** yes.

13. **The one change:** Execute the pre-committed fix for the "none H" false-clause risk, and — more importantly — close the same registered-evidence gap named in §11 by filing a registered score-level diagnostic on the factorial arms.

14. **Supplement dependence:** HIGH — more material is explicitly routed to the supplement (S8 verbatim sentences, S9 proofs, S-F/S-G/S-H/S-I/S-J, the naming map itself) than in P1/P2; a reader wanting exact registered wording or the Lemma/Proposition/Corollary correspondence must consult the supplement more often.

15. **Comparison with accepted papers:** below median — the best-positioned of the four, but still short of top quartile. A top-quartile paper would add (a) registered evidence for the mechanism itself, not only the decision; (b) resolution (not just documentation) of the start/weight confound; (c) reader-validated figures rather than a plan to validate them.

---

## P4 — "Compressed, metric-level"

1. **Originality:** 2. Same underlying idea but the least differentiated from prior work: Related Work is compressed to ~16 lines (§7) versus 26-40 in P1-P3, leaving little room to state what is new against Caplin et al., logit adjustment, and popularity-bias literature.

2. **Quality/soundness:** 2. The outline defines "class-weight slippage (metric-level)" (§4, P2.3) rather than the score-level quantity Theorem 1 actually bounds; its own §12 admits "the metric-level slippage definition names a ranking consequence rather than the score-level phenomenon" — a substantive internal-consistency problem beyond the shared evidence-tier gap.

3. **Significance/contribution:** 2. Same three contributions as the others, but the registration ledger and templated sentences are placed in the body (§13: "the registered category table in Section 6"), which the outline's own §12 flags as unprecedented for the venue ("where no accepted ECIR paper has them").

4. **Relevance to IR:** 3. Still grounded in result merging, popularity, and calibration (§7), but with the thinnest positioning of the four.

5. **Clarity/organization (predicted):** 2. The outline's own §11-12 are the most self-critical of the four: "density (53 codes and symbols; registration apparatus ≈1.3 pages; five senses of 'twin'; three kinds of 'draw') compounds it" and "six floats cost about 2.25 pages" — self-admissions, not reviewer inference.

6. **Reproducibility:** 3. Registration is present (§13), but the ledger's in-body placement and unresolved open decisions at plan stage (§14: wording of a needed deviation "before any sealed result is opened" still pending) suggest the apparatus is less finished than P1-P3.

7. **Claim-evidence consistency:** 2. §11 states plainly: "the paper frames 'the start decides' while its own controls contradict it" — the starkest, most direct claim-evidence mismatch admission of the four.

8. **Strengths (≤5):**
 - Most compact section outline (9 sections vs. 10), potentially a faster read if executed well.
 - States concrete worked Santander numbers early (P2.3: 0.808/0.646/0.117).
 - Short, action-oriented "open decisions" list (§14).
 - Retains a practical Recipe (P6.9).
 - Discloses the Instacart repeat-purchase baseline alongside the fallback comparison (P5.4).

9. **Weaknesses (≤5, most damaging first):**
 - Metric-level (not score-level) definition of slippage mismatches the score-level theorem it is built on (§4, §12).
 - Registration ledger and templated sentences placed in the body, self-flagged as atypical for the venue and space-costly (§12-13).
 - Heaviest float budget of the four (six floats, ~2.25 pages) (§12).
 - Its own biggest-reject-reason paragraph (§11) is the most damaging of the four: the registered start sentence prints three times "before the scope caveat," so "a reviewer meets the overclaim before the evidence."
 - Thinnest Related Work (16 lines) leaves positioning against Caplin et al. underdeveloped.

10. **Overall:** **-2** (reject-leaning) — weakest of the four given the self-identified metric/score mismatch, in-body ledger, and heaviest float budget. Under "twin leads everywhere": rises somewhat, since the outline's own table (§10) says the framing risk disappears once no lead is claimed ("mechanism sections unchanged"). Under "weighted arm leads everywhere": likely drops further, since this is exactly where §11 says the "start decides" overclaim is most exposed and least defensible.

11. **Confidence:** 3.

12. **Findings:** n.a. — the underlying content could support Findings, but the metric/score definitional mismatch would need correcting first before I would commit either way.

13. **The one change:** Redefine class-weight slippage at score level (consistent with the theorem, as in P1-P3) rather than metric level, and move the registration ledger and templated sentences to the supplement.

14. **Supplement dependence:** LOW — but this is not a strength here: keeping the ledger, templated sentences, and six floats in the body (rather than routing them to the supplement as P1-P3 do) is itself the outline's self-identified structural problem, trading supplement dependence for body bloat and page-budget risk.

15. **Comparison with accepted papers:** below the bar as outlined (likely fixable). A top-quartile paper would have (a) one consistent, score-level definition of its central quantity matched to its theorem; (b) a registration apparatus routed to the supplement per venue norms; (c) the start/weight confound caveat stated before, not after, the headline claim wherever it appears.

---

## Ranking

1. **P3** — most rigorous self-correction, clearest claim-evidence bookkeeping (P2.7's predicted/built-in/not-predicted enumeration), a pre-committed fix for a real template bug, and an honest scope-generalizing sentence, for evidence identical to the others.
2. **P2** — method-first framing best matches the loudest claim to the strength of the evidence (a cheap, well-specified procedure), and names its own biggest weakness most usefully (validate the audit's diagnostic value, not only its verdicts).
3. **P1** — phenomenon-first framing is intuitive and produces the most vivid worked example, but leads with T3-tier evidence before any T1 evidence appears, and its scenario-branching apparatus (P1.5, P6.5) is a real readability risk.
4. **P4** — weakest: a genuine internal-consistency problem (metric-level vs. score-level slippage), a registration ledger placed in the body against venue norms, the heaviest float budget, and the starkest self-admission that its own controls contradict its headline framing.

## Single strongest shared reject reason (across all four)

All four outlines rest their headline, most quotable claim — that a class weight fails to deliver its promised score shift ("class-weight slippage") — on dated, unregistered, single full-data runs (T3) on two datasets and effectively one weight family, while the paper's only registered primary evidence (the matched-twin keep/drop audit) tests a different question (whether to keep a configuration) and, by every outline's own design, confounds the booster's start with the class weight itself in six of seven factorial settings — only one Instacart cell isolates them, and even there the same-start twin carries its own residual start handicap. Each outline's own §11 states a version of this independently (P1: "the registered factorial measures keep/drop categories, not slippage... the start confounded with the weight on six of seven settings"; P2: "the method's own central quantity lives only in dated single full-data runs"; P3: substantively the same; P4, most bluntly: "the paper frames 'the start decides' while its own controls contradict it"). A typical careful reviewer would read this as: the paper's most citable finding is the one least protected by its own pre-registration, and the one thing it did register is usually, by the outlines' own account, a negative or unresolved result. No architecture removes this; each only manages how visibly it is stated.

---

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/RUBRIC_OUTLINE.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/w3_blind/P1.md (full, lines 1-311)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/w3_blind/P2.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/w3_blind/P3.md (full, lines 1-310)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/w3_blind/P4.md (full, 128 lines)

Note: COMMON_RULES.md was read in full (its Read tool returns the whole file); only sections 1-2 were required reading per the task, but sections 3-6 contain only meta-instructions (reading discipline, terminology, evidence-tier definitions, report format) and no sealed content, so no boundary was crossed.

## Sources NOT read
- Any other file in the project (manuscript source, prereg/, drafts, results, other agents' folders, git history) — NOT ACCESSED, per the blind-review instruction to read only the four outlines and the rubric.
- No attempt was made to identify which outline corresponds to any existing draft.

## Forbidden areas
Confirmed: no FORBIDDEN path (fx_results/, fx_logs/*.json, fx_display_real_partial/, the Drive factorial transfer folder, msc-thesis factorial experiment folders, or any file printing sealed Santander/bookmarks/Instacart PREREG_v4-v6 results) was opened, listed, grepped, or previewed. No near-miss occurred; only the six files listed above were opened.

## Confidence
Medium. All four outlines were read in full and cross-checked paragraph-by-paragraph against the rubric's 15 items, with anchors cited for every criticism. Confidence is capped at medium (not high) because this is a review of plan-level outlines rather than an executed paper — clarity and impact judgments are necessarily predictions of how each architecture would read once written, and the "mixed" outcome was used as the default scoring scenario per the rubric's instruction.

## Biggest concern
Because all four outlines describe identical underlying evidence (the same tiers, the same confound, the same theorem, the same registered factorial), my differentiation between them rests almost entirely on secondary, presentational signals — naming discipline, placement of the registration ledger, definitional consistency between the theorem and its headline instrument, and self-identified bugs or risks — rather than on any actual difference in what has been measured. If the eventual registered result departs sharply from the "mixed" default I scored against (e.g., a clean "twin leads everywhere" outcome), the relative ranking could shift: P1's phenomenon-first framing, which reads as an overclaim risk under the mixed/weighted-arm-leads scenarios, becomes a more natural fit for a confirmatory negative-result narrative, while P3's heavier apparatus could then read as overbuilt for a simpler story.
