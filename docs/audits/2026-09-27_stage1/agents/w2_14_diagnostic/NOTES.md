# NOTES: design rationale for the diagnostic-method-first outline (Stage 1, agent W2-14)

Written 2026-09-26. Companion to `P.md` in this folder (the outline in the common template; kept free of agent and architecture names so that Wave 3 readers see only the template).
**Header: no sealed content was exposed while this work was done. No incident file was written.** No other architect's folder and no integrator outline of the current draft were read (see "Sources NOT read").

## 1. Design rationale

**1.1 Why a method-first paper fits this evidence.** Everything the procedure needs to be demonstrated is opened: the score-level quantities of the released pairs (T3), the feasibility bound (proved, THEORY.md §4), the registered checks T4, T5 and R-POP, and PREREG_v2's registered draws (T1/T2). The sealed factorial fills only step 5. The paper's contribution therefore survives every outcome S-A to S-E (P.md §10); what changes with the outcome is how necessary the per-configuration verdict looks, not whether the paper has a contribution. This is the architecture's main advantage over a start-led or verdict-led paper, whose headline the sealed results can overturn (AUDIT.md §0 points 2-3; CLAIMS.md §5 gap 1).

**1.2 The registration serves the method, not the other way round.** No accepted ECIR paper in the deep survey cites a preregistration (ECIR_CORPUS.md §C.2, 0/28). So the outline:
- casts the registered keep-weight rule as step 5's "rule fixed in advance" (P.md P2.5, P6.1);
- explains the registration once in the body's method language (§6.1) and once in the fixed wording PREREG_v1 section 6 requires (§9.3, anchor V1-01, which draft 13 never printed);
- moves the plan ledger table to Supp. Table S-P (FIGURES.md §1 verdict MOVE_TO_SUPPLEMENT; AUDIT.md RR7);
- keeps plan codes out of headings.
Registered text in the body stays at about 60 lines, but it is now either method (the rule, the categories) or results, not bookkeeping.

**1.3 The start is a coordinate of step 4, never a thesis.** THEORY.md §3.4 gives the honest non-causal content: the start fixes slippage's initial value (ln w_j − a_j, known from the configuration) and the step budget bounds its change (Prop. 2). The outline prints exactly that and nothing causal. The registered start sentence (IN-02, with AB-02 inside the abstract and the Conclusion) is **accompanied, not moved**:
- in the Introduction a free scope sentence precedes it ("a weight always comes with its start ... only on Instacart was a same-start twin trained ... describe configurations");
- in the Conclusion a free scope clause precedes it, and the keep-weight sentence plus a free recommendation follow it, so it is no longer the paper's last word (AUDIT.md §2 U47, "the paper's last word is the registered start sentence");
- in the abstract the free sentence F2 supplies the boundary reading ("bounds it by the booster's start and step budget"), as CLAIMS.md §2 a4 asks.
Moving the sentence out of the Introduction would need a deviation filed after the four benchmark results were opened; for the most sensitive registered sentence that reads as outcome-motivated, whatever the motive. Accompanying it needs no deviation (C54 (3) fixes the paragraph, not its other sentences).

**1.4 Two twins, named once.** THEORY.md F2: slippage and Prop. 2 need the same-configuration twin; the keep-weight decision uses the twin tuned on its own. The procedure names both uses of "the matched twin" in P2.1 and P2.5 (steps 1-4 against step 5), which also removes the "tuned the same way" / "tuned on its own" inconsistency AUDIT.md RR12 lists.

**1.5 Score-level slippage with the metric identity kept as the ranking consequence.** THEORY.md F1 and CLAIMS.md §5 gap 2: the metric-level Definition 1 changes sign against the score level on every capped Santander run. The outline defines slippage at score level (Def. 1), keeps M_N − M_W = predicted cost + ranking consequence as an identity (P2.3), prints one sign convention in every display (Table 1: twin − arm; Fig. 1: drop to the 1:1 line) and reports the float32 censored share beside every score summary (THEORY.md §4.5 L6).

**1.6 Section numbers chosen to keep registered names.** Registered texts name "Section 3" (C35), "Section 6" (C49 (2), C51 (3), C54 (4), PREREG_v6 6 (a), (b), (d)) and "Recipe (1)/(2)" (T5, T6, PREREG_v2 section 11) (ANCHORS.md G-03). The outline keeps all three referents: §3 holds T-02, §6 holds the factorial, and the Recipe keeps its name in §7. The only remap is C41 (q)'s "Section 6" for the T4 clause (now §5), recorded in C59. Related Work therefore goes late (§8), which has precedent in the 2026 Best Paper (ECIR_CORPUS.md D19), at about 0.55 page, above the corpus minimum of 0.40.

**1.7 Results and Discussion separated.** §3-§6 are results; §7 is interpretation with no first appearance of a number; §9 (Limitations and Registration) is a separate section. T-03's registered sentence carries a number, so that number is printed first in the protocol paragraph (P2.6) and repeated verbatim in §9 by registration.

**1.8 Fig. 1: existence proof and worked example at once.** The kickoff wants Fig. 1 to be an existence proof of slippage, not a method box (STAGE1_KICKOFF_GPT.md §10). The corpus wants a page-2 mechanism or worked example (ECIR_CORPUS.md structural recommendation 2; both Best Papers). Design C (FIGURES.md §2.4) tagged with the audit's step numbers does both: it is the audit run once on opened data. A pure schematic tested earlier raised clarity but not significance (FIGURES.md §4), so it goes to the supplement. Adoption stays conditional on FIGURES.md §2.6's blind paired test, because two earlier Fig. 1 replacements lost readers.

**1.9 Answer-bearing RQ headings.** One RQ per audit stage, with the answer in the heading wherever it is opened (RQ1-RQ3), per ECIR_CORPUS.md recommendation 1 (D21). RQ4's heading stays outcome-neutral because its answer is sealed.

**1.10 Unused evidence brought into the body.** From ASSETS.md B-001 to B-006, STATS.md Part 3 (M1, M2) and CLAIMS.md §5 gap 3:
- the registered PREREG_v2 secondaries: the calibration interaction and W_cal − N_raw < 0 in 30 of 30 cells (P5.4);
- per-draw capped slippage, with the Instacart c = 5 sign flip (P3.3);
- the cap asymmetry and W0's cap invariance (P5.1);
- the rare-label gap left after T = 300/600 (P5.2);
- G1a (P5.4);
- rare-recall gaps counted in positives (P6.2).
Each helps the method story: the audit reports what the draft left out.

**1.11 Instacart repeat-purchase baseline.** Option (A) of FIGURES.md §5: a reference row in Table 1 plus one Limitations clause, first stated in Results (P3.4) and scoped to the full-data models, because the sealed factorial arms cannot be claimed before opening.

**1.12 Page budget.** Four floats of 74 lines, against the current 96-106. The Table 1 and Table 2 costs come from FIGURES.md's measured mocks. The spacing allowance is calibrated from AUDIT.md §1.1: 493 counted lines plus about 61 of spacing, with 10 lines free, fill 12 pages. The body ends at p. 12, l. 25 and keeps 22 lines of reserve for registered-text swing (AUDIT.md §7.2: about 20 lines across the mocks).

## 2. What I rejected, and why
1. **A procedure schematic as Fig. 1.** The kickoff forbids a method box as Fig. 1, and the schematic's earlier test raised clarity but not significance. It goes to the supplement; the five steps print as a numbered block in §2.
2. **Moving the registered start sentence out of the Introduction** (to Section 6 or S8) by a deviation. It would be filed after four benchmark results were opened and would look outcome-motivated; accompaniment achieves the scope-first reading without a deviation.
3. **Dropping or rewording AB-02 / IN-02.** Registered; not allowed (CLAIMS.md CA-17).
4. **Keeping the Conclusion to keep-weight + start only** (the C55 draft (3)). Printing budget and utilities there as C51 (3) already requires costs about 3-4 lines. It needs no supersession, and it sets the start sentence between two other readings instead of making it the Conclusion's thesis.
5. **Related Work as Section 2.** It would renumber the sections that registered texts name and force a G-03 map for C35, C49, C51, C54 and PREREG_v6.
6. **One merged diagnostic-plus-category table.** It does not fit the LNCS width or height (FIGURES.md §3), and a diagnostic table cannot replace the registered body category table (ANCHORS.md §4.2 and §5.1 item 5).
7. **Keeping the plan ledger table in the body.** It is read as forking paths and has no counterpart in the corpus (AUDIT.md RR7; ECIR_CORPUS.md C.5). Supp. S-P holds the full register, and V1-01's fixed wording carries the in-body statement.
8. **Keeping the per-draw forest plot in the body.** It duplicates the category table (FIGURES.md §1). Sign-specific R5 marks carry the signs in Table 2.
9. **Metric-level Definition 1 as "slippage".** It changes sign against the score level and conflicts with the fixed terminology (THEORY.md F1).
10. **Recommending the weighted-prior start as the fix.** Its uncapped leads are over the twin's weakest configuration (CLAIMS.md CA-36, CA-38; STATS.md finding 5), and the policy forbids a universal remedy. It stays one remediation candidate among four.
11. **A separate calibration section.** Policy: calibration is a secondary "repair after the fact" check. It is P5.4, audited like the other candidates.
12. **Any new training or scoring** (uncapped N0, N0 draws, a second window, seeds). STATS.md Part 3 marks them DO_NOT_RUN, and the start/weight confound is limited in wording instead.
13. **Renaming "class-weight slippage".** The term is fixed. A one-clause disambiguation from the statistical "slippage" is added instead (NOVELTY.md §3).
14. **The "1 ± 0.1" band claim in Fig. 2.** It rests on an unregistered display constant, and ± 0.05 would reverse it (STATS.md finding 9). The caption prints the values and Prop. 2's bound instead.
15. **A "findings" bullet list beside the contributions** (a corpus device, D13). It costs about 6 lines; the answer-bearing RQ headings carry the findings instead.

## 3. Top three risks of this architecture
1. **"Elementary and unvalidated method."** The audit is a matched baseline plus ln w_j plus a clip bound, close to Caplin et al.'s loss-calibration test at the probability level (NOVELTY.md §2). The registered factorial tests verdicts, not the diagnosis: code/factorial_analysis.py computes no slippage, realized share or saturation (FIGURES.md §0 item 6). A method-first paper makes this gap more visible than a phenomenon-first paper would. Partial remedies:
   - register a descriptive score-level diagnostic for the factorial arms before opening (P.md §14, second bullet);
   - deliver the registered C46 (6) AUC diagnostic;
   - make Prop. 2's pre-training check and Cor. 1 the non-obvious outputs.
2. **Registration logistics before opening.** The outline depends on:
   - C55 reworded (enumerations to S8, utilities to Section 6, numeric category table);
   - C59 (post-result restorations and moves, the T4 section map, the C44 amendment);
   - C57 and C58;
   - several code gates (Instacart W merge, placeholder gate, Conclusion slot, abstract gate).
   All must be done before any Santander, bookmarks or Instacart result is opened (ANCHORS.md §4.1, §5.1 item 15). If C55 is not filed, Section 6 grows by 18-26 lines and the body spills; the fallback is to move Fig. 2 to the supplement. C59 is post-result by nature. It must say so, and a checking reviewer will see restorations dated after the PREREG_v2 opening, although every restored outcome is uniform and unfavourable to the weight (ANCHORS.md §4.5).
3. **Outcome-dependent significance, and the start sentence under S-A/S-C.**
   - Under S-B and S-D, step 5 returns "keep the twin" everywhere, so the case for auditing per configuration rests on §3-§5 (T3) alone. The paper reads as a careful negative result, which the corpus places in Findings more often than in the main track (ECIR_CORPUS.md Summary 4).
   - Under S-A or S-C, AB-02 ("therefore depends on where the booster starts") prints in the abstract, the Introduction and the Conclusion. Despite the scope-first accompaniment, a reviewer can still read it causally. The confound on 6 of 7 settings cannot be removed before the deadline.

Secondary risks: Fig. 1's new design may lose the blind test (fallback D); the §2 procedure block and the §7 Recipe partly repeat each other (about 10 lines); the reserve of 22 lines is only just above the measured swing of about 20.

## 4. Provenance of the numbers used in P.md (all opened; none recomputed here)
- Realized shares, saturation shares, uncapped decomposition, capped metric-level values: THEORY.md §3.1, §4.4; CLAIMS.md CA-02, CA-14, CA-15, CA-28 to CA-32, CB-01; numbers.tex macros cited there.
- W0 contrasts, cap asymmetry, T = 300/600, c = 5 equality, Instacart W0 values: CLAIMS.md CA-36 to CA-39; STATS.md finding 5; ASSETS.md B-002, B-003.
- Inverse (5%; 9 of 11), T4 held, normalization 0.521, calibration and AUC values: CLAIMS.md CA-45, CA-47 to CA-49, CA-65, CB-07c.
- PREREG_v2 R1/R3 ranges, test-split direction, SD/SE 5.2, rare recall in positives: STATS.md findings 1, 4, 6 and F4, F6; CLAIMS.md CA-54, CA-55, CA-59.
- PREREG_v2 secondaries: the interaction range +0.0145 to +0.0339 follows ANCHORS.md K22, STATS.md M1 and ASSETS.md B-001 (deployment, per setting). CLAIMS.md reports +0.0145 to +0.0366 across both protocols, so Stage 2 must check which range prints.
- R-POP (1.7%; 0.06%), 83% of pairs, the arithmetic of the feasibility thresholds: THEORY.md §4.4, §4.7; STATS.md Part 2.3 (g); CLAIMS.md CA-44, CA-62.
- Repeat-purchase 0.303: FIGURES.md §5; CLAIMS.md CA-50. Customer overlap 47% and +0.0004: main.tex:269 as quoted in STATS.md constant 14.
- {k} in P3.1 (labels below the 1:1 line at c = 2) is not stated in any Wave 1 report. It must be read from capsel_extra.json `ratio_per_label` in Stage 2 (opened data).

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/EVIDENCE_PACK.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/OUTLINE_TEMPLATE.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/RUBRIC_OUTLINE.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/FABLE_NOTES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/STAGE1_KICKOFF_GPT.md (lines 20-345)
- C:/dev/capsel_run_2026-09-24/fable_stage1/ADDENDUM_CLAUDE_2026-09-26.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_02_boundary/BOUNDARY.md (instruction block and section 1, lines 1-80)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_04_prereg/ANCHORS.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_07_theory/THEORY.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_06_claim_evidence/CLAIMS.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_05_draft_audit/AUDIT.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_11_figures/FIGURES.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_09_literature/NOVELTY.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_10_ecir_corpus/ECIR_CORPUS.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_08_experiment_stats/STATS.md (full, Parts 0-3)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_12_reproducibility/REPRO.md (lines 194-215, the in-paper reproducibility wording)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_03_assets/ASSETS.md (section "Evidence draft 13 does not use", lines 152-170)
- C:/dev/oss-d13/publications/ecir/main.tex (full, 282 lines)
- C:/dev/oss-d13/publications/ecir/fx_text.tex (full)
- C:/dev/capsel_run_2026-09-24/C55_draft.md (full)
- C:/dev/odds-shift-slippage/prereg/deviations.md (rows C44, C46, C47, C49, C50, C51, C54)
- C:/dev/odds-shift-slippage/prereg/PREREG_v5_factorial.md (line 57, by grep); PREREG_v6_factorial.md (lines 86-96)
- C:/dev/odds-shift-slippage/docs/ecir_capsel_case_sentences.md (lines 1-95)

## Sources NOT read
- NOT ACCESSED by instruction (isolation): every other `fable_stage1/agents/w2_*` folder; `fable_stage1/packs/P_draft13.md`.
- NOT ACCESSED (not needed; covered by the Wave 1 reports): the full ASSETS.md and BASELINE.md; REPRO.md beyond its wording section; RECONCILED.md and refutation_claude.md (used through ANCHORS, CLAIMS and STATS); the briefing units JSON; the panel and rubric folders; the Table 3 prototypes; the mock PDFs and the draft-13 PDF; FIGURES.md's mock images; supplement.tex and supplement_extra.tex; numbers.tex and every result JSON (their values are taken from the Wave 1 reports, which cite them); the PREREG files beyond the lines listed.
- NOT ACCESSED: `packs/codex_ping/` (an operational folder, not an input).

## Forbidden areas
- None opened, listed, grepped, previewed or hashed:
  - `fx_results/`;
  - `fx_logs/` (any file);
  - `fx_display_real_partial/`;
  - the Drive `eb_results/factorial/` tree;
  - any `msc-thesis/experiments/*factorial*` folder;
  - any sealed PREREG_v4, v5 or v6 output.
- No U1-U10 asset was touched, and nothing was trained, scored or computed.
- Near-miss: none. The only directory listings were of `fable_stage1/`, `fable_stage1/packs/` and `fable_stage1/agents/`. The agents listing showed only w0/w1 folder names, and none of their contents beyond the files named above. I did not list the capsel_run root.

## Confidence
Medium. The registration mapping and the evidence placement rest on the Wave 1 reports, which I read in full and cross-checked against main.tex, fx_text.tex, C55_draft.md and the deviations rows. Two parts are lower:
- the page budget (spacing calibrated from one mock; Table 2's real height unmeasured);
- how blind readers will judge a method-led framing of an elementary procedure.

## Biggest concern
This architecture makes the matched-twin audit the protagonist, but the one registered experiment tests only the audit's last step. The factorial computes keep-or-drop categories on calibrated MAP@7 and rare-tercile recall. It computes no slippage, no realized share and no saturation, and calibration itself removes each label's monotone part of slippage (THEORY.md §3.3 (iv)). The method's defining quantity therefore rests on dated single full-data runs, plus registered checks (T4, T5, R-POP) and PREREG_v2's draws, while the registered "test at scale" measures something one step removed.

A reviewer who notices this will call the method unvalidated, and under S-B or S-D the uniform verdict will also make it look unnecessary. The only remedy that keeps the architecture's promise is to register a descriptive score-level diagnostic for the factorial arms, together with the overdue C46 (6) AUC diagnostic, before any Santander, bookmarks or Instacart result is opened. Both are computed from the stored predictions, supplement only, enter no rule, and report the censored share. If the author declines, the outline still works, but its §7 must say plainly that the registered factorial tests the audit's decision step, not its diagnosis.
