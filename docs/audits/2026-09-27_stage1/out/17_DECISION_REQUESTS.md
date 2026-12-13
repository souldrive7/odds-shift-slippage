# 17 Decision requests (one question each; every item carries a recommendation)

Stage 1 deliverable (Fable 5.1, integrator), 2026-09-26. Wave 3 integrated (2026-09-26 13:00); AUTHOR RULINGS appended in Part 6 (Grill 13:20-13:40). Internal. Nothing here was derived from a sealed result. These are the questions for the Grill, in the order they should be asked. The author decides; the recommendation is the integrator's.

## Part 1. Conflicts between the kickoff (GPT plan) and the addendum / project rules (asked first, as the addendum requires)

**D-1. "Body plus supplement within 12 pages" versus the separate-PDF supplement.** The official rule: 12 pages plus references, appendices inside the PDF count. The supplement is a separate PDF behind the anonymous mirror; reviewers need not open it; there is no supplement field. Does the C55 policy (registered enumerations move verbatim to Supp. S8; the body keeps the category table, the verdicts and the interpretive sentences) satisfy "nothing hidden"?
Recommendation: yes. Keep in the body everything a reviewer needs to check a claim the paper makes (the Wave 3 supplement-dependence items will be listed here once in), and everything registered as body-only (ANCHORS §5). Reason: the corpus shows no accepted paper prints a registration ledger in the body; disclosure is preserved by the mirror and by Supp. S8.

**D-2. Reopen "Fig. 1 replacement", previously a closed issue.** The kickoff asks for Fig. 1 to become an existence proof of slippage; two earlier replacements lost blind readers (4 of 6).
Recommendation: reopen, under a rule: adopt the per-label promise-vs-delivery design (FIGURES design C, buildable now from opened data) only if it wins the pre-specified blind paired reader test (FIGURES §2.6: 10 keyed questions, decision rule fixed in advance); otherwise the fallback design D (the current bars relabelled as "ranking consequence" with a W0 group). Reason: all three architects chose design C independently; the risk is reader reception, which the test measures.

**D-3. The preprint, the phrase "odds-shift", and the fixed terms.** The arXiv preprint covers the same phenomenon. "odds-shift" is banned in the paper (and is currently the title of Proposition 1, main.tex:98, and appears in PREREG_v1.md:58,123 which the mirror ships). "Promised shift" and "shifted twin" occur on the web only in the preprint (NOVELTY §3), so they also identify the author. The ECIR 2027 call's arXiv wording is weaker than 2025's (ECIR_CORPUS Part A).
Recommendation: (a) rename Proposition 1 ("Population shift, after Elkan"); (b) fix PREREG_v1 wording only through the correction deviation, or exclude the two lines from the mirror export with a recorded redaction; (c) keep "class-weight slippage", "promised shift", "shifted twin" as the fixed terms — renaming would cost clarity and the preprint is permitted by the call; state in 16_RISK_REGISTER that the terms are a fingerprint. Reason: double-blind at ECIR tolerates preprints; the anonymity rules ban self-identifying links, not vocabulary.

**D-4. Santander uncapped N0 (trained, never scored).** Recommendation: do not score it in Stage 1 or 2 (STATS Part 3: only one of three outcomes would be informative, single run, cannot change a registered verdict). If the author wants it, register a reading first. Reason: it is a T3 single run and its result is unpredictable.

**D-5. Independent reviewers.** Codex returned "usage limit" at 11:00 and 11:48 (retry allowed from 13:04). Outcome: Claude opus + sonnet served as the independent pair in Wave 3, and Codex completed as Reviewer C at 13:08 (agents/w3_16C_reviewer_codex). Recommendation: keep this three-model panel for the Stage 2 blind review of the built PDF. Reason: the two-model pair reproduces the calibrated panel method used since 09-20.

**D-6. The running queues.** Recommendation: unchanged — Stage 1 touched nothing; the operational session watches them. One new item: `fx_queue_aw.sh:51-52` will print "XGB draws for: <selected configurations>" into queue_aw.out when the XGBoost full-data fits end (about 09-27/28), and `watch_queues.sh:18` repeats it. That line is a selection result (which cap/budget the validation chose), not a comparison result. Does the operational session (and this one) may see it?
Recommendation: yes, treat the selection as METADATA (it fixes which cells are compared, not who wins), and record the time it was seen in the deviation log. Reason: PREREG_v4's selection rule is registered; seeing its output does not inform the W-vs-twin comparison.

**D-7. The central claim's working wording.** Theory (THEORY §5) supports it WITH qualifiers: slippage is defined at score level (draft 13's metric-level "slippage" becomes the ranking consequence; the sign convention changes); "boundary condition" means initial condition (start) plus reach limit (budget); Theorem 1 is a step-budget feasibility bound in part (b) only, (a) a lemma, (c) a corollary. Recommendation: adopt the three-sentence limited claim in THEORY §5 and the score-level Definition 1; record the rename of draft 13's quantity as a correction item (C58 K25). Reason: two audits (theory, claims) and all three architects converge on it; the metric-level definition contradicts the paper's own name for the phenomenon.

## Part 2. Registration and opening order (must be settled before any sealed result is opened)

**D-8. Order of the pre-opening filings.** Recommendation (ANCHORS §4): C57 (dated withdrawal note for the C57 draft and PREREG_v7/E3) → C58 (correction deviation, K1-K24 plus K25 rename, K26 XGBoost intercept wording, plus the C54 (3) timestamp) → the Grill decides the architecture → C55 worded for the chosen category-table form → C59 (restore-or-move for the PREREG_v2 §12 sentences and the Recipe items) → code fixes (Instacart W merge; [FX]/placeholder build gate; empty-S8 gate; Conclusion slot for 6 (d); abstract length gate; C46 (6) AUC diagnostic) → Supp. Table S-P rows → SHA256SUMS alone. Every prereg/ write asks the author first. Reason: C55's wording depends on the architecture; the corrections do not, so they go first.

**D-9. C59: restore in the body or move verbatim to S8?** The PREREG_v2 §12 sentences (R1 and the start control's R3) were paraphrased after the results were opened; the Recipe step 2 verdict and W0 qualifier were deleted. Recommendation: restore the Recipe items and the T4 clause in the body (3-4 lines) and move the §12 sentences verbatim to S8, with C59 recording the earlier paraphrase and its date. Reason: cheapest honest fix; all three architects adopt it.

**D-10. C55 (6): register a descriptive score-level slippage diagnostic of the factorial arms (supplement only, enters no rule, reports the float32-censored share) before opening?** Recommendation: yes, if the code can be written and tested by the time the first sealed output is opened (target 09-28/29); otherwise print the tier gap plainly in the Fig. 1 and Table 1 captions. Reason: it is the only bridge between the T3 diagnosis and the T1 decision; all three architects and the figure architect name it as the biggest structural risk.

**D-11. The registered start sentence "Whether a class weight pays therefore depends on where the booster starts."** It can be moved or accompanied, never reworded. Recommendation: accompany, not move: a free scope sentence (confound on 6 of 7 settings; N0 only on Instacart) immediately before it in the abstract, the Introduction and the Conclusion, and a boundary-condition sentence after it in the Conclusion; the paper's last sentence is a practice sentence. Reason: moving it needs a deviation filed after the four benchmarks were opened, which reads as outcome-motivated; all three architects chose accompaniment.

**D-12. Margin-sensitivity table (STATS S1) filed before opening?** Recommendation: yes, supplement-only, categories at half and double margins with rare-positive counts. Reason: answers the "0.005 is arbitrary" and "R3 unreachable" attacks at no compute cost.

## Part 3. Architecture and displays (the Grill's main subject; final wording after Wave 3)

**D-13. Which architecture?** Recommendation: **H-prime** (10_RECOMMENDED_ARCHITECTURE): the Phenomenon-first spine (section order, page-2 existence proof, outcome-robust lead) with Mechanism-first's claim discipline (guaranteed / built-in / observed labels at first mention; the confound before any registered fill; the opened PREREG_v2 sentences restored verbatim) and three Diagnostic parts, with the meta-review's ten amendments. Reason: the three blind reviewers split their first places (opus and sonnet: Mechanism; Codex: Diagnostic; rank sums 5 / 6 / 7, within noise) for reasons that transplant (bookkeeping and the bridge to the registered decision, not the lead itself), the phenomenon spine is the only one whose conditional score does not fall when the twin leads everywhere, the adversarial reviewer finds its fatal reason the only one removable before the deadline, and the regression guard passes all three with fixes. Alternative: Mechanism-with-fixes (the blind winner as written); it becomes the first choice if C55 (6) cannot be filed AND Fig. 1 design C loses its reader test, if H-prime's worst-case layout does not close, or if the author reverses the kickoff policy. The pre-registered hypothesis (Phenomenon-first) is refuted in its pure form and survives as this spine. No flip after opening.

**D-14. Title.** T2 ("Does a Class Weight Pay? A Matched-Twin Audit ...", in EasyChair since 09-21 with the 269-word abstract) versus a phenomenon title ("Class-Weight Slippage: The Shift a Class Weight Promises and the Shift a Boosted Top-K Ranker Delivers"). Recommendation: keep T2 unless the author runs a blind title check (6 of 6 readers chose T2 over the old title and three hybrids on 09-2x; the phenomenon title has not been tested). Cost: the bidding title still names "Start Rule". The abstract changes in either case, so the author updates EasyChair before the deadline.

**D-15. Theorem 1's label.** Keep "Theorem 1" (registered texts do not name it; check ANCHORS) versus Lemma / Proposition / Corollary. Recommendation: keep "Theorem 1" as the label and call it "the step-budget feasibility bound" in prose; present (a) as a lemma and (c) as a corollary inside it. Reason: least churn in the supplement proofs (S9) and no risk to any registered reference.

**D-16. Table 3's form.** Word-coded matrix (current) versus numeric category table (V1 with the adversarial fixes; no bold; sign-specific R5 marks). Recommendation: numeric category table. Reason: 13 of 19 accepted papers lead with a numeric table; the adversarial check said adopt V1 after fixes; C55 (1) must be worded accordingly.

**D-17. Instacart repeat-purchase baseline placement.** Recommendation: option A, a reference row in the diagnostic table plus one Limitations clause; cut the Section 5 sentence. Reason: the only placement whose claim holds under every outcome (FIGURES §5).

**D-18. Float set.** Recommendation: four floats (Fig. 1 existence proof; Fig. 2 configuration map with the 2Tηc frontier and without the ±0.1 band claim; Table 1 diagnostic; Table 2 category), ledger and forest to the supplement. Reason: frees ~32-39 lines, which the full-layout mocks need.

**D-19. Related Work length.** Recommendation: 0.55-0.75 page (corpus minimum 0.40; draft 13 has 0.28) with the missing citations from NOVELTY §5. Reason: the shortest related work in the corpus is 0.40 page.

## Part 4. Items the author should know but that need no decision now
- The C54 (3) timestamp and utilities-sentence statement are inexact (correction deviation).
- The mirror export will fail closed on "odds-shift" in PREREG_v1; "JST" appears 10 times in six prereg files and no gate catches it; make_factorial_display.py is not in the mirror allowlist (REPRO).
- XGBoost 3.2.0's automatic intercept equals the weighted prior only for w = n_-/n_+ (FABLE_NOTES N-01; THEORY §3): main.tex:116 and recipe step 3 need narrower wording.
- The calibration-interaction upper bound differs between reports (+0.0339 vs +0.0366): reconcile from the stored draw files before printing.
- The sentence guide uses U10 twice and skips U29 (cosmetic).

## Part 5. Added after Wave 3
**D-20. C55 (6) go/no-go and the gate date.** The registered descriptive score-level diagnostic of the factorial arms (realized share and share at 1.0, per arm and draw, at B60 and B*, against the same-configuration twin; supplement only; enters no rule) reduces the shared fatal reason U1 from fatal to major. It needs code plus synthetic tests before the first sealed file is opened. Recommendation: go, with a hard gate fixed by the author at the planned opening time (the runs end about 10-01 12:00 and 10-02 12:00; the window ends when the author opens the first file, not on a calendar date). If the gate is missed, the bracketed clauses drop and the captions carry the tier. Reason: every Wave 3 role names it as the one lever; it costs no training.

**D-21. Restore-or-move for the opened PREREG_v2 sentences (C59).** Recommendation: V2-02 and V2-03 restored verbatim in the body (section 6), V2-04/V2-05 in the 09-24 printed form in the Recipe, V2-06 in the Conclusion; C59 records the earlier paraphrase, its date, and that the case-sentence document and the fill script disagree on V2-04's form. Reason: restoration needs no new print-location deviation and is the cleanest record (regression guard; meta 5.1 #1).

**D-22. Theorem 1's label.** Recommendation: keep "Theorem 1" (PREREG_v3's Instacart addendum names "Theorem 1(c)" wherever an Instacart number appears; renaming needs a C59 map and a reader-visible supplement map). Call it "the step-budget feasibility bound" in prose.

**D-23. Fig. 1 reader test.** Recommendation: run the pre-specified blind paired test (12_FIGURE_TABLE_PLAN) in Stage 2 before adopting design C; it must not delay any pre-opening record.

**D-24. Optional independent blind check of H-prime vs Mechanism-with-fixes.** Recommendation: only if Stage 2 writes H-prime as an outline anyway and it delays nothing; decision rule fixed in advance (flip only if both new reviewers put Mechanism above H-prime for converging reasons about the spine).

**D-25. The mirror's registered files.** "odds-shift" at PREREG_v1.md:58,123 makes the export fail closed; "JST" appears 10 times in six prereg files with no gate. Recommendation: never edit a committed registration; export a redacted copy whose original hash is listed in Table S-P (or exclude with a note), add a time-zone pattern to the safety gate, add make_factorial_display.py to the allowlist. The author decides the redaction form.

## Part 6. Author rulings (Grill, 2026-09-26 13:20-13:40)
| ID | ruling | note |
|---|---|---|
| D-1 | The C55 policy satisfies "nothing hidden" | body keeps what a reviewer needs and what is registered body-only; enumerations to S8 |
| D-2 | Reopen Fig. 1; decide by the pre-specified blind paired reader test | fallback design D if C loses |
| D-3 | Rename Proposition 1 ("Population shift, after Elkan"); keep the fixed terms; mirror gets a redacted copy | fingerprint risk recorded (R-09) |
| D-4 | Do not score the Santander uncapped N0 | stays DO NOT SCORE |
| D-5 | Three-model reviewer panel (opus, sonnet, Codex) | Codex completed as reviewer C |
| D-6 | The XGBoost selection line in queue_aw.out is METADATA; record the time it is seen | the operational session may see it |
| D-7 | Score-level Definition 1; draft 13's metric-level quantity becomes the ranking consequence; adopt the theory audit's limited claim | C58 K25 terminology note |
| D-8 | Filing order C57 -> C58 -> C55 (+6) -> C59 -> code -> S-P rows -> SHA256SUMS alone | every prereg write confirmed first |
| D-9 | RESTORE in the body: PREREG_v2 section 12 sentences, the Recipe verdict in the 09-24 printed form, the T4 clause; V2-06 in the Conclusion; C59 records the paraphrase and the two-record disagreement | no new print-location deviation needed |
| D-10/D-20 | Register C55 (6) (descriptive score-level diagnostic of the factorial arms, supplement only); gate = the author's opening time, not a calendar date | if missed: bracketed clauses drop, captions carry the tier |
| D-11 | Accompany, never move, the registered start sentence | scope sentence before each copy; boundary-condition sentence after the Conclusion copy; the last sentence is a practice sentence |
| D-12 | Register the margin-sensitivity supplement table with C55 | half and double margins; rare-positive counts; draw spread |
| D-13 | **H-prime** | flip conditions as in 10 section 6; no flip after opening |
| D-14 | **Re-test the title**: Stage 2 runs a fresh blind title test over all combinations (T2, the phenomenon title, hybrids) and adopts the winner | must not delay any pre-opening record; EasyChair updated by the author afterwards |
| D-15/D-22 | Keep the label "Theorem 1"; call it the step-budget feasibility bound; (a) lemma-level, (c) corollary | no C59 name map |
| D-16 | Numeric category table (V1 + adversarial fixes; monochrome marks) | C55 (1) worded for it |
| D-17 | Instacart repeat-purchase baseline as a reference row in the diagnostic table + one Limitations clause; the Section 5 sentence cut | option A |
| D-18 | Four floats; ledger to Supp. Table S-P; per-draw forest to the supplement with the rare-label draws | R5 signs carried by the table marks |
| D-19 | Related Work 0.55-0.75 page with the ten missing citations and the citation fixes | |
| D-21 | (covered by D-9) | |
| D-23 | (covered by D-2) | |
| D-24 | Run the optional independent blind check of H-prime vs Mechanism-with-fixes, only where it delays no pre-opening record; flip only on converging spine reasons from both reviewers | |
| D-25 | Mirror ships a redacted copy of the registered files (forbidden term and time-zone tokens replaced), original hashes and the redaction recorded in Supp. Table S-P and C58; add the time-zone pattern to the safety gate; add make_factorial_display.py to the allowlist | committed registrations never edited |
