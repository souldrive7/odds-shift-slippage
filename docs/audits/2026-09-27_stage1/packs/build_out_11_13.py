import io, os
os.chdir(r"C:/dev/capsel_run_2026-09-24/fable_stage1")
def L(p): return io.open(p, encoding='utf-8').read().splitlines()
phen = L('agents/w2_13_phenomenon/P.md'); figs = L('agents/w1_11_figures/FIGURES.md')
hdr = "Stage 1 deliverable (Fable 5.1, integrator), 2026-09-26. Internal. Nothing here was derived from a sealed result; result-dependent sentences are conditionals over S-A..S-E.\n\n"
amend = """## Amendments applied to the base outline (from 10_RECOMMENDED_ARCHITECTURE section 3; the base text below is candidate A's outline verbatim, so read it WITH these amendments)
| where | change |
|---|---|
| P1.2 | annotate one label inside the feasible region too; "before any weighted training, from the label counts" (not "before any data are seen"); attach the guaranteed / BUILT-IN / observed label at the first mention of each result |
| Abstract | opening S by default, M fallback, L dropped; "began on it and stayed close" instead of "realized most of it" |
| P1.3 / central claim | defence sentence 1 (Caplin et al. passed; a default-start booster can miss in either direction) |
| P3.1-P3.3 | labels: shortfall beyond 2*T*eta*c = guaranteed; no stored 1.0 under a cap at T = 60 = BUILT-IN; W0 near-realization = largely its start (BUILT-IN); sizes inside the feasible region = observed (T3) |
| P3.4 / P9.2 | replace "two to five times narrower" with the measured ratios (5.2 Santander LightGBM, 2.0 XGBoost, 1.2 W0 control, 0.4 Instacart); "every fit to 600 trees" -> XGBoost 300 |
| P4.1 | "later releases" -> "a change merged in 2026 (XGBoost PR #12549) computes it exactly; all runs use the pinned 3.2.0"; every intercept sentence scoped to w = n_-/n_+ |
| P4.3-P4.4 | replaced by Mechanism's prediction list (relabelled B1-B5 / X1-X3); frontier markers labelled BUILT-IN |
| end of section 5 | bridge sentence (defence 3): calibration removes the row-order-preserving part of slippage |
| P5.4-P5.5 | numbers moved into Table 1; calibration interaction printed as a direction only until the bound is reconciled; scope clause "in the full-data runs at c = 5" |
| section 6 opening | N3 sentence (any keep verdict is empirical); the confound paragraph before any registered fill (defence 5); co-primary disclosure (rare-tercile recall made co-primary after the PREREG_v2 values were seen) |
| P6.3 | V2-02 and V2-03 restored verbatim in the body (not moved to S8); gloss beside "replication": "five 90% subsamples of one training set" |
| P7.2 | drop "each remediation candidate is audited as one more configuration"; use "the start, the step budget and the milder weight are audited as configurations; the inverse and calibration were checked in single released runs" |
| P7.3 | Recipe (2) prints V2-04/V2-05 in the 09-24 printed form verbatim; T-06's conditional explicit; Recipe (3) adds "name the start; use a same-start twin where one exists" |
| P7.1 / section 10 variants | banned words removed ("never", unqualified "fails"); no counterfactual start reading ("from the weighted prior, where slippage starts at zero, the weight still did not lead its twin"); "the start is a boundary condition of the configuration, not a cause of the verdict"; the none-H budget reading rewritten after the form fix |
| P9.1 | V1-01's exception list includes PREREG_v4 0(iv) |
| P9.2 | the honest U1 sentence (meta section 1) with the bracketed clause only if C55 (6) is filed |
| section 10 | V2-06 in the Conclusion; the last sentence is the practice sentence |
| Supplement | per-label slippage strips scoped to Santander (+ XGBoost mirror); Instacart per-label values are not stored (author approval needed for any re-aggregation) |
| Section numbers | Sections 3 and 6 keep their registered numbers; the Recipe moves to section 7 under C55 (7); Theorem 1 keeps its label |

"""
s11 = "# 11 Section and paragraph outline (H-prime)\n\n" + hdr + amend + "---\n\n## Base outline (candidate A, verbatim: sections 5-7 of its template)\n\n" + "\n".join(phen[27:187]) + "\n"
io.open('out/11_SECTION_PARAGRAPH_OUTLINE.md', 'w', encoding='utf-8').write(s11)

s12 = "# 12 Figure and table plan (H-prime)\n\n" + hdr + """## Float set (four floats, 73-74 lines against 105.8 in draft 13)
| float | question | source design | lines | status |
|---|---|---|---|---|
| Fig. 1 (top of p. 2) | Does a trained booster deliver the shift its class weight promises? | display study design C (promise vs delivery per label; uncapped share at 1.0; raw MAP@7 after the inverse), worked rarest label annotated + one feasible label | 20 | buildable now from opened data; adopt only if it wins the pre-specified blind paired reader test; fallback design D |
| Fig. 2 (section 4) | Along the step budget and the start, where is the promise within reach? | configuration map with the y <= 2x frontier; markers labelled BUILT-IN; no +-0.1 band claim | 17 | KEEP with fixes |
| Table 1 (section 5) | What does slippage cost the list from each start, and what did the registered draws find? | diagnostic table (setting, arm, cap/T*eta*c, median ln w_j, slippage share, % at 1.0, twin - arm on calibrated MAP@7 and rare recall, PREREG_v2 draw ranges and category); repeat-purchase baseline reference row | 17 | fillable now from opened data; C55 does not govern it |
| Table 2 (section 6) | Per setting, start, budget and utility, which registered category, and which arm does the rule keep? | numeric category table V1 + adversarial fixes (per-cell (k), no sd, no bold, "W0 vs N0" row, sign-specific R5 marks, median ln w_j column); monochrome marks (LNCS: no colour in tables) | 19 | fills sealed; C55 (1) worded for it |
| Supplement | per-draw forest plots (MAP@7, rare recall); Table S-P ledger; S-F medians; S-G; S-H; S-I; S-J same-configuration-twin categories; Santander per-label slippage strips + XGBoost mirror; Instacart R-POP probe; G3a; normalization; proofs S9 | | 0 | |

Instacart repeat-purchase baseline: option A (reference row in Table 1) + one Limitations clause; the Section 5 sentence is cut; the Introduction's out-of-scope sentence names the row on p. 2.

Reader-comparison test for Fig. 1 (before adoption; rule fixed in advance): blind paired readers see the current decomposition figure and design C with captions only; 10 keyed questions (promised shift, realized shift, slippage, sign, saturation, inverse result, dataset, N, run/draw, tier); decision rule: adopt C if it wins on correct answers and is not worse on "read twice" reports; two earlier replacements lost 4 of 6 readers.

---

## Candidate A's display sequence (verbatim, template section 8)

""" + "\n".join(phen[187:201]) + "\n\n---\n\n## Display study (W1-11): the sections H-prime relies on (verbatim)\n\n" + "\n".join(figs[137:465]) + "\n"
io.open('out/12_FIGURE_TABLE_PLAN.md', 'w', encoding='utf-8').write(s12)

s13 = "# 13 Page budget (H-prime)\n\n" + hdr + """## Rule
LNCS at about 47 lines per page; 12 pages of body including any appendix (references excluded); the body must end on page 12 under the LONGEST outcome-dependent registered text. Budget with draft 13's measured layout overhead (about 60-74 lines, not 38). Measure every build on the two full-layout mocks (w0_leads_full, incomplete_full). Tag about 15 cut-first lines. Flip condition 3 of 10_RECOMMENDED_ARCHITECTURE applies if the worst case does not close.

## Estimate for H-prime (arithmetic, not a build)
| item | lines |
|---|---|
| candidate A content, normalized by the comparator to draft 13's measured overhead | 457 |
| comparator's hybrid H additions | +8 to +11 |
| meta-review amendments | +3 |
| four floats (Fig. 1 20, Fig. 2 17, Table 1 17, Table 2 19) | 73 (inside the above) |
| typical free lines at the foot of p. 12 | about 19-22 |
| worst case (longest registered forms: C53 undecided clauses, N0 clause, (n = k) marks, the 6 (d) fallback, an extra Table 2 caption line) | about 0-2 |
| cut-first lines to tag | about 15 (candidate C listed 29 optional fills; H-prime keeps fewer) |

Known page facts: draft 13 has 8-22 free lines on the standard mocks and 2.2 free lines or a spill on the full-layout mocks; moving Fig. 3 to the supplement alone fits with 5-12 lines; the four-float set frees about 32-39 lines against draft 13's six floats; the abstract is 34 front-matter lines with opening S (105 free words) and a 100-120-word registered tail (about 224 words in the typical S-B case; the longest tails need opening M and possibly the 6 (d) fallback).

---

## Candidate A's budget table (verbatim, template section 9; the base H-prime is built on)

""" + "\n".join(phen[201:225]) + "\n"
io.open('out/13_PAGE_BUDGET.md', 'w', encoding='utf-8').write(s13)
for f in ['11_SECTION_PARAGRAPH_OUTLINE.md', '12_FIGURE_TABLE_PLAN.md', '13_PAGE_BUDGET.md']:
    print(f, len(io.open('out/' + f, encoding='utf-8').read().splitlines()), 'lines')

# 16 and 17 updates
r16 = io.open('out/16_RISK_REGISTER.md', encoding='utf-8').read()
r16 = r16.replace("DRAFT until the Wave 3 results are integrated. ", "Wave 3 integrated (2026-09-26 13:00). ")
r16 += """| R-29 | U1 (shared, unresolved): the protagonist is T3 while the registered evidence answers keep/drop; raised by all four Wave 3 roles | META section 1 | F -> M with C55 (6) | file C55 (6) before opening; else print the tier in captions and Limitations; defence sentences 2 and 4 | A/I | open |
| R-30 | U2 (shared, unresolved): start and weight confounded on 6 of 7; one Instacart cell registered after its result was known; repeat-purchase baseline | META section 1 | F (wording only) | defence sentence 5 before every copy of the registered start sentence; the confound paragraph before any fill | I | open |
| R-31 | The registered Recipe verdict (V2-04/05) exists in two disagreeing records (case-sentence doc vs the 09-24 printed form); two candidates paraphrase it | REGRESSION top-5 #1 | M | print the 09-24 form verbatim; C59 records which form is restored | I | open |
| R-32 | Banned outcome words ("never", unqualified "fails") and counterfactual start readings in the pre-written scenario variants | REGRESSION top-5 #2, META 5.1 #2 | M | run the banned-word gate over every variant before the dated note is filed | I | open |
| R-33 | Drafted C58 item K5 is false (XGBoost intercept = weighted prior only for w = n_-/n_+) | REGRESSION #3, THEORY | M | drop K5; add K26 | I | open |
| R-34 | Calibration-interaction upper bound unresolved (+0.0339 vs +0.0366; both from the Instacart PREREG_v2 draws) | REGRESSION, META 5.1 #8 | m | print the direction only until the Instacart draw file (an opened PREREG_v2 output; confirm its class) is read | I | open |
| R-35 | Instacart per-label slippage values are not stored; "strips for every released configuration" is overstated by all three candidates | REGRESSION, META 5.1 #9 | m | scope the strips to Santander (+ XGBoost mirror) or ask the author for a re-aggregation (T3/T4) | A/I | open |
| R-36 | H-prime was never reviewed blind; its expected score is inferred from transplanted reasons; n = 2 LLM reviewers of LLM-written outlines | META section 7 | M (epistemic) | optional independent blind check only if it delays no pre-opening record | I | open |
| R-37 | Pre-opening window: every record (C57, C58, C55, C59), the code gates and, if wanted, C55 (6) must land before the author opens the first sealed file; runs finish about 10-01/10-02 | META 5.2 #25, ADVERSARIAL | F if missed | gate tied to the planned opening date (Grill decides); prioritize records over prose | A/I | open |
| R-38 | Codex reviewer unavailable on 2026-09-26 (usage limit at 11:00, 11:48, 13:02) | integrator | m | recorded NOT ACCESSED unless the last attempt succeeds; Claude opus + sonnet served as the independent pair | I | open |
"""
io.open('out/16_RISK_REGISTER.md', 'w', encoding='utf-8').write(r16)

r17 = io.open('out/17_DECISION_REQUESTS.md', encoding='utf-8').read()
r17 = r17.replace("DRAFT until the Wave 3 results are integrated (marked where an item may change). ", "Wave 3 integrated (2026-09-26 13:00). ")
r17 = r17.replace("**D-13. Which architecture?** [To be completed from 10_RECOMMENDED_ARCHITECTURE after the blind reviews, the comparator, the adversarial review and the meta-review are in.] Pre-registered hypothesis: Phenomenon-first; treated as falsifiable.",
"""**D-13. Which architecture?** Recommendation: **H-prime** (10_RECOMMENDED_ARCHITECTURE): the Phenomenon-first spine (section order, page-2 existence proof, outcome-robust lead) with Mechanism-first's claim discipline (guaranteed / built-in / observed labels at first mention; the confound before any registered fill; the opened PREREG_v2 sentences restored verbatim) and three Diagnostic parts, with the meta-review's ten amendments. Reason: the blind reviewers (opus, sonnet) put Mechanism first by one point for reasons that transplant (bookkeeping, not the mechanism lead), the phenomenon spine is the only one whose conditional score does not fall when the twin leads everywhere, the adversarial reviewer finds its fatal reason the only one removable before the deadline, and the regression guard passes all three with fixes. Alternative: Mechanism-with-fixes (the blind winner as written); it becomes the first choice if C55 (6) cannot be filed AND Fig. 1 design C loses its reader test, if H-prime's worst-case layout does not close, or if the author reverses the kickoff policy. The pre-registered hypothesis (Phenomenon-first) is refuted in its pure form and survives as this spine. No flip after opening.""")
r17 = r17.replace("**D-14. Title.** T2 (\"Does a Class Weight Pay? A Matched-Twin Audit ...\", frozen in EasyChair on 09-21 with the 269-word abstract) versus a phenomenon title. Recommendation: [after Wave 3]. Note the author must update EasyChair before the deadline in either case (the abstract changes).",
"""**D-14. Title.** T2 ("Does a Class Weight Pay? A Matched-Twin Audit ...", in EasyChair since 09-21 with the 269-word abstract) versus a phenomenon title ("Class-Weight Slippage: The Shift a Class Weight Promises and the Shift a Boosted Top-K Ranker Delivers"). Recommendation: keep T2 unless the author runs a blind title check (6 of 6 readers chose T2 over the old title and three hybrids on 09-2x; the phenomenon title has not been tested). Cost: the bidding title still names "Start Rule". The abstract changes in either case, so the author updates EasyChair before the deadline.""")
r17 += """
## Part 5. Added after Wave 3
**D-20. C55 (6) go/no-go and the gate date.** The registered descriptive score-level diagnostic of the factorial arms (realized share and share at 1.0, per arm and draw, at B60 and B*, against the same-configuration twin; supplement only; enters no rule) reduces the shared fatal reason U1 from fatal to major. It needs code plus synthetic tests before the first sealed file is opened. Recommendation: go, with a hard gate fixed by the author at the planned opening time (the runs end about 10-01 12:00 and 10-02 12:00; the window ends when the author opens the first file, not on a calendar date). If the gate is missed, the bracketed clauses drop and the captions carry the tier. Reason: every Wave 3 role names it as the one lever; it costs no training.

**D-21. Restore-or-move for the opened PREREG_v2 sentences (C59).** Recommendation: V2-02 and V2-03 restored verbatim in the body (section 6), V2-04/V2-05 in the 09-24 printed form in the Recipe, V2-06 in the Conclusion; C59 records the earlier paraphrase, its date, and that the case-sentence document and the fill script disagree on V2-04's form. Reason: restoration needs no new print-location deviation and is the cleanest record (regression guard; meta 5.1 #1).

**D-22. Theorem 1's label.** Recommendation: keep "Theorem 1" (PREREG_v3's Instacart addendum names "Theorem 1(c)" wherever an Instacart number appears; renaming needs a C59 map and a reader-visible supplement map). Call it "the step-budget feasibility bound" in prose.

**D-23. Fig. 1 reader test.** Recommendation: run the pre-specified blind paired test (12_FIGURE_TABLE_PLAN) in Stage 2 before adopting design C; it must not delay any pre-opening record.

**D-24. Optional independent blind check of H-prime vs Mechanism-with-fixes.** Recommendation: only if Stage 2 writes H-prime as an outline anyway and it delays nothing; decision rule fixed in advance (flip only if both new reviewers put Mechanism above H-prime for converging reasons about the spine).

**D-25. The mirror's registered files.** "odds-shift" at PREREG_v1.md:58,123 makes the export fail closed; "JST" appears 10 times in six prereg files with no gate. Recommendation: never edit a committed registration; export a redacted copy whose original hash is listed in Table S-P (or exclude with a note), add a time-zone pattern to the safety gate, add make_factorial_display.py to the allowlist. The author decides the redaction form.
"""
io.open('out/17_DECISION_REQUESTS.md', 'w', encoding='utf-8').write(r17)
print('16/17 updated')
