# W2-13 "Phenomenon-first Architect": design notes for P.md

Agent W2-13, Stage 1, Wave 2, 2026-09-26. **Header: no sealed content was exposed while this work was done; no incident file was written.** Isolation held: I did not open `packs/P_draft13.md` or any `agents/w2_*` folder other than my own (at my first listing of `agents/` no other w2 folder existed). Nothing was run except listing, word counting of my own draft sentences, an anchor-ID coverage check of my own P.md, and a small Python string replacement on my own P.md.

Abbreviations: **D13** = `C:/dev/oss-d13/publications/ecir/main.tex` (the current draft's source; line numbers `D13:n`); **FXT** = `C:/dev/oss-d13/publications/ecir/fx_text.tex`; **ST1** = `C:/dev/capsel_run_2026-09-24/fable_stage1`; **REPO** = the main development checkout (its directory name contains the forbidden package term, so it is not spelled out here). P.md contains no local path, no author name, no country or time-zone name and no draft-13 line reference, so blind readers cannot place it by form.

## 1. Design rationale

The kickoff policy (EVIDENCE_PACK A2) makes class-weight slippage the protagonist and the registered factorial "evidence for the usefulness and scope of the diagnostic framework, not the protagonist". A phenomenon-first paper takes that literally: everything that is already opened and outcome-independent (existence, bound, consequences) comes first and is written once, and everything sealed is confined to a few registered slots whose forms are fixed. The design moves, each with its source:

1. **Section numbers kept where registered texts name them.** Section 3 holds the existence evidence, so T-02's "Section 3" (C35) needs no mapping; Section 6 is the registered audit, so every "Section 6" in C49 (2), C51 (3), C54 (4), PREREG_v6 6 (a), (b), (d) stays true (ANCHORS G-03). Only two mappings remain: the Recipe (a named object, not a numbered one) moves to Section 7, and C41 (q)'s "Section 6" for T-04 becomes Section 5 (C59 (c)). This is the cheapest renumbering an architecture with a separate Discussion allows.
2. **Fig. 1 on page 2 is the existence proof and the worked example at once** (FIGURES design C plus an annotated label). The worked example is pure arithmetic on metadata (rarest Santander label ln w_j = 15.93 nat, reach 2Tηc = 12 nat at c = 2, so a shortfall of at least 3.9 nat is certain; THEORY §4.4), so it needs no result and no registration code. Corpus: both Best Papers in the deep set show a mechanism or worked example early (ECIR_CORPUS C.2, recommendation 2). The page-2 display that lost in panel 4 was the code-heavy verdict matrix whose terms were undefined (AUDIT §6; FIGURES §6); design C's caption defines every term it uses.
3. **Answer-bearing RQ headings** for RQ1-RQ3 (ECIR_CORPUS recommendation 1, D21). The practical question's heading stays neutral because its answer is sealed.
4. **Scope first, every time a registered start sentence prints.** The abstract's last free sentence, P1.5's scope sentence, P6.5's configuration sentence and P10.2's scope clause all state the one-cell scope of the same-start evidence before AB-01/AB-02, IN-02, AB-04 or CO-01 print. This answers AUDIT RR1 ("the caveat prints only after the result") without any deviation, because accompanying a registered sentence is free (CLAIMS a2-a4; EVIDENCE_PACK A3 "movable or accompanied only").
5. **Score-level Definition 1 with sign and censoring** (THEORY §3.1, biggest concern), and the old metric identity kept as the ranking consequence (EVIDENCE_PACK A3). Three twins named once each (THEORY F2): same-configuration (slippage, Theorem 1(b)), own-tuned (decision), same-start (N0).
6. **Registered and multi-draw support sits next to the T3 phenomenon**, not in a later section: RC-T4, RC-T5, RC-T2, P4's six draws, PREREG_v2's per-draw ranking-consequence signs (STATS M2), the PREREG_v2 section 7 secondaries (STATS M1), R-POP. This answers CLAIMS gap 3 ("mechanism claims rest on single runs while multi-draw evidence sits unused") at zero compute.
7. **Results carry no interpretation; the Discussion carries no new number.** The Discussion's reading of the audit is pre-written as five variants selected mechanically by the registered forms that print (P.md §10), and fixed in a dated note before opening, so no free sentence about the factorial is chosen after the results.
8. **The abstract has three pre-written openings** (133 / 105 / 82 words) and a fixed selection rule, so AB-07's "shorten unregistered text first" is mechanical (ANCHORS D4: edge tails reach about 180 words).
9. **Four floats** (FIGURES §6): the plan ledger and the per-draw forest move to the supplement; Table 1 is FIGURES' diagnostic table with the repeat-purchase baseline row (FIGURES §5 option A); Table 2 is the numeric category table with sign-specific R5 marks.
10. **Theorem 1 keeps its label** (registered texts cite 1(b), 1(c): PREREG_v3, its addendum, C41 (q)), is retitled "step-budget feasibility bound", is stated in slippage form, gets a three-line proof of (b) in the body (AUDIT RR9: "proofs off the page"), and (c) is generalized to w = r^e so it covers the milder weight (THEORY F7).
11. **Related Work at about 0.65 page, late**, with the Caplin contrast already in the Introduction (ECIR_CORPUS recommendation 9; NOVELTY biggest concern: Caplin's network passes the test and the inversion succeeds, which is the cleanest novelty argument when stated correctly).
12. **Limitations stay a separate section**, because T-03 prints a number there and "no new numbers in Discussion" would otherwise be broken, and because L-01 is placed "in the Limitations".

Mapping of draft-13 units to P.md (for the integrator; unit IDs from the briefing guide): U02 -> P0; U04-U05 -> P1.1; U06 -> P1.3 (rewritten non-causally, CLAIMS a1); U07 -> P1.2, P1.4, P1.5; U08-U10 -> P1.C (rewritten); U10b -> P2.1-P2.2; U11 -> P2.3; U12-U13 -> P2.4-P2.5 (redefined); U14 -> P2.6; U15 -> P2.7; U16 -> P3.2; U17 -> Fig. 1 (redesigned); U18 -> P3.1, P3.4, P5.1; U19 -> P3.3, P5.4; U20 -> Table 1 (redesigned); U21-U22 -> P4.2; U23 -> P5.2-P5.3; U24 -> Fig. 2 (fixed); U25-U28 -> P5.5 and P5.4 (the baseline); U30 -> P5.5 (bounded by the registered secondaries); U31-U32 -> Supp. S-P; U33 -> P6.2; U34-U35 -> Table 2; U36 -> P6.3; U37 -> P6.4; U38 -> Supp.; U39 -> P6.5; U40 -> P5.3, P5.4 and S8 (G3a); U41 -> P7.3; U42-U43 -> Section 8 (the normalization sentence to Supp.); U44-U46 -> Section 9; U47 -> Section 10.

## 2. What I rejected, and why

| # | Rejected option | Why |
|---|---|---|
| X1 | The category table or verdict matrix as the page-2 display | Its fills are sealed, it needs codes defined later, and on p. 2 it lost its paired comparison in panel 4 (AUDIT §6; FIGURES §6). |
| X2 | The start rule as the headline ("the start decides whether a weight pays") | It is the paper's most damaging reject reason (one Instacart cell; confound on 6 of 7 settings; AUDIT RR1-RR2), it invites causal reading, and the start is textbook (NOVELTY L5). |
| X3 | Theorem-first | Reviewers call the bound elementary (AUDIT RR9); it supports the diagnosis, it is not the headline (EVIDENCE_PACK A2). |
| X4 | Keeping the metric decomposition bars as Fig. 1 | Metric-level "slippage" contradicts the score-level definition, and its labels drew 43 of 150 read-twice reports (FIGURES §1). Kept only as the text of P3.2 and as fallback design D. |
| X5 | One combined diagnostic-plus-category table | It does not fit LNCS width (31 rows or more than 12.2 cm; FIGURES §3). |
| X6 | Keeping the per-draw forest (Fig. 3) and the plan ledger (Table 2) in the body | Together 29 lines; the forest duplicates the category table, the ledger has no corpus precedent and feeds the forking-paths reading (AUDIT RR7; ECIR_CORPUS C.5). |
| X7 | Moving IN-01/IN-02 out of the Introduction, or the Conclusion's start sentence to S8, by deviation | A post-benchmark deviation that removes the start sentence from view looks self-serving; accompaniment achieves the scope-first effect without one. Offered only as an author alternative for the Conclusion copy (P.md §14). |
| X8 | Renaming Theorem 1 to "Proposition" | Registered texts cite Theorem 1(b) and 1(c); a rename would need a mapping clause for no reader gain. |
| X9 | Renaming slippage to "realization gap" | Fixed terminology; the preprint fingerprint persists through "promised shift" anyway (NOVELTY §3). |
| X10 | Merging Results and Discussion | The task requires them separate; the corpus merges them in 4 of 28 papers only (ECIR_CORPUS C.2). |
| X11 | Related Work as Section 2 | It would push the phenomenon to p. 4; phenomenon-first needs the existence proof by p. 2 and the numbers by p. 4. |
| X12 | Folding Limitations into the Discussion | T-03's registered number would enter the Discussion. |
| X13 | Restoring V2-08's Conclusion clause verbatim | "though on the full data the Instacart twin still leads (single runs)" is true only at c = 5; uncapped, W0 leads by 0.0253 (CLAIMS CA-38). Record its removal instead (C59 (h)). |
| X14 | Fig. 2's "1 +/- 0.1" claim | A display constant chosen with the values known; with +/- 0.05 the claim reverses (STATS finding 9). Replaced by the y <= 2x frontier (THEORY F15). |
| X15 | Any new training or scoring of the N0 assets | DO_NOT_RUN in STATS Part 3; E3 is withdrawn; only reporting of stored results (M1, M2) is used. |
| X16 | Claiming "every Santander label falls short at c = 2" | Theorem 1(b) guarantees it only for labels with ln w_j > 12 at c = 2; the count must come from the stored per-label values ({k} in P3.1). |
| X17 | "Overshot without a cap" as an unqualified abstract claim | On readable cells the uncapped realized share is 0.71 (Santander) and -1.12 (Instacart; CLAIMS CA-42); only the saturated cells certainly overshoot. The abstract says "stored ... at exactly 1.0". |

## 3. Top 3 risks of this architecture

1. **Tier inversion: the protagonist is T3, the registered part is about something else.** Score-level slippage is measured only in dated single full-data runs; the factorial computes no slippage (FIGURES biggest concern; `code/factorial_analysis.py` has none). A phenomenon-first paper makes that gap its first impression. The mitigation that removes most of it, C55 (6) (a registered descriptive diagnostic over the stored factorial predictions against the same-configuration twin, decided before opening), competes for the same pre-opening window as C55, C58, C59 and the code fixes, with results arriving 09-26 to 09-28. If it is not filed, the captions of Fig. 1 and Table 1 must carry the tier gap plainly.
2. **Fig. 1 is new and sits on page 2.** Two earlier Fig. 1 replacements lost blind paired tests 4 of 6 (FIGURES §2.6); the current bars are the best-liked display. If design C fails its reader test, the fallback per-label realized-share figure is weaker and the page-2 slot loses its worked example. The test must run before the author commits to this architecture.
3. **Filing and code load before opening.** This architecture needs C55 with clauses (1a)-(1g), (2), (3), (4), (5), (7) and a timing clause (plus the optional (6)); C58 with two new items (K25 terminology, K26 XGBoost intercept); C59 with items (a)-(e), (h); and code (Instacart W merge, placeholder and empty-S8 gates, the three-tier abstract gate, the Conclusion 6 (d) slot, the C46 (6) diagnostic, the S-J writer, the numeric category-table writer, the Discussion-variant selector, a hand-text banned-word gate). Any slip either delays opening or prints under unfiled rules, which ANCHORS R6/R7 already flag as the draft's live registration risk.

Smaller risks: the abstract tells the phenomenon in its free opening and the audit in its registered tail (two stories); the score-level redefinition flips slippage's sign relative to the earlier registered texts and the public preprint (needs C58 K25); ten sections cost about 25 heading lines; the title change (if taken) needs an EasyChair update and a blind title check.

## 4. Facts found or re-derived while designing (for the integrator)

- **Theorem 1(c) for w = r^e.** From the default start (logit of the prevalence = -ln r_j), the inverted score is F^W - ln w_j = (1+e) logit(prevalence) + m^W, so labels whose (1+e)-scaled prior logits differ by more than 2Tηc are ordered by prevalence in every row; relative to the twin the inverse adds e times the prior logit, up to 2Tηc. THEORY §4.2 states both forms; a first draft of my P4.2 conflated them and was corrected.
- **Calibration interaction range differs between reports:** +0.0145 to +0.0339 (STATS finding 8; ANCHORS K22) against +0.0145 to +0.0366 (CLAIMS CA-51, CB-07d). P.md prints "+0.0145 to +0.034" and flags it; reconcile from the stored PREREG_v2 draw files before printing.
- **Proposition 1's current title** (D13:98) is the two words of the forbidden package name followed by "after Elkan"; P.md renames it "Population shift, after Elkan".
- **Name clash:** the T-series registered checks (T1-T7) and the evidence tiers (T1-T4) share labels; P.md uses RC-Tk for the checks. Stage 2 and the paper should rename one of them.
- **C55 wording trap:** v7_check's proposed C55 row says "Section 6 prints ... and its Recipe C46 (5)'s rule" (ANCHORS S6-12); any architecture that moves the Recipe must not file that clause.
- **C35 and numbers in the abstract:** C35 says the review-site abstract "carries no numbers". Opening L uses "a sixth to a fifth" and "1.0"; if the author reads C35 as binding the PDF abstract too, use opening S or M.
- **Worked example numbers** are metadata arithmetic only: max Santander weight 8,248,932 (ln = 15.93), T = 60, eta = 0.05, c = 2 (THEORY §2 A2, §4.4).

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/EVIDENCE_PACK.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/OUTLINE_TEMPLATE.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/RUBRIC_OUTLINE.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/FABLE_NOTES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_02_boundary/BOUNDARY.md (lines 1-60: the rulings and the CONTENT_ALLOWED table)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_04_prereg/ANCHORS.md (full, 528 lines)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_07_theory/THEORY.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_06_claim_evidence/CLAIMS.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_05_draft_audit/AUDIT.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_11_figures/FIGURES.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_09_literature/NOVELTY.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_10_ecir_corpus/ECIR_CORPUS.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_08_experiment_stats/STATS.md (section 0, Parts 2 and 3, tail sections)
- C:/dev/oss-d13/publications/ecir/main.tex (full, 282 lines)
- C:/dev/oss-d13/publications/ecir/fx_text.tex (full)
- C:/dev/capsel_run_2026-09-24/C55_draft.md (full)

## Sources NOT read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/P_draft13.md: NOT ACCESSED (isolation instruction).
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_* other than my own folder: NOT ACCESSED (isolation instruction).
- agents/w0_01_preservation/BASELINE.md, agents/w0_03_assets/ASSETS.md, agents/w1_12_reproducibility/REPRO.md, the JSON companions (anchors.json, claims.json, constants.json, ecir_corpus.json): NOT ACCESSED (the EVIDENCE_PACK digest and the full reports above were sufficient).
- STATS.md Part 1 (constants audit): NOT ACCESSED.
- The mock images and PDFs of agents/w1_11_figures (mock_fig1_C.png, mock_floats.pdf) and the draft-13 PDFs and mocks: NOT VIEWED (the figure specifications in FIGURES.md were used).
- supplement.tex, supplement_extra.tex, numbers.tex, the prereg files and deviations.md: NOT ACCESSED directly; their content was taken from the anchor map, the claim matrix and the other audits, which cite them by line.
- Briefing units, panels, Table 3 prototypes, inventory records: NOT ACCESSED.

## Forbidden areas
None was opened, listed, grepped, previewed or hashed: fx_results/, fx_logs/, fx_display_real_partial/, the Drive eb_results/factorial/ tree, any msc-thesis folder containing "factorial", workstation A. Near-misses: (1) listing `agents/` showed folder names only; (2) listing the shared session scratchpad showed other agents' file names, none opened. Write discipline: I wrote short word-count files for the abstract openings and an anchor-ID list to the session scratchpad and one list to the shell's /tmp; all were deleted after use. No file outside my folder remains changed.

## Confidence
Medium. High for the registration mapping (every one of the 73 anchor IDs is placed in P.md §13, checked by script) and for the scenario forms (quoted from the anchor map and the claim matrix); medium for the evidence placement; low-medium for the line budget (estimates from measured draft-13 blocks and mocked floats, not a build) and for reader reception of the new Fig. 1.

## Biggest concern
A phenomenon-first paper is only as strong as the tier of its phenomenon. Today class-weight slippage at score level exists only in dated single full-data runs (T3), backed indirectly by registered checks and descriptive draws, while the registration apparatus the reviewers will see governs keep/drop categories. Leading with the phenomenon makes that inversion the first thing a careful reviewer notices. The one move that fixes it, registering before any sealed file is opened a descriptive score-level diagnostic computed from the stored factorial predictions against the same-configuration twin (C55 (6)), must be decided, coded and tested on synthetic mocks inside the same short window as C55, C58, C59 and the other pre-opening code. If that window cannot hold it, this architecture should still be chosen only with the tier gap printed in the Fig. 1 and Table 1 captions, and the author should weigh it against a verdict-first architecture whose headline is the registered result.
