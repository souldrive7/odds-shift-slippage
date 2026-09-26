# Brief for the 2026-09-26 planning session: what it would take for this paper to be accepted at ECIR 2027

This brief is written for a planning model (Fable 5.1) and for the author, and is meant to be read cold.

**Goal:** a final plan that maximises the chance of acceptance as an ECIR 2027 full paper. Existing experiments are the base, but the author is willing to change structure, framing and displays, and to add experiments that fit the schedule.

## 1. Hard constraints
- **Deadline.** Paper deadline 5 Oct 23:59 AoE, i.e. 2026-10-06 20:59 JST. Target upload 2026-10-06 12:00 JST.
- **Format.** LNCS, 12 pages of body plus references. The body must end on page 12. The online supplement is a separate PDF behind an anonymous repository, and reviewers need not open it.
- **Abstract.** The author wants about 230 words, never more than 250. The title and abstract in EasyChair must be updated by the author before the deadline. EasyChair still holds the old title "When Weighted Odds Fail: ..." and a 269-word abstract from 2026-09-21.
- **Registrations.**
  - Plans PREREG_v1 to v6 are registered, with deviations C45-C54. C55 and PREREG_v7 are drafts, to be registered before any Santander, bookmarks or Instacart result is opened.
  - Rules:
    - No registered sentence may change without a dated deviation record.
    - Nothing may be hidden. Everything registered stays in the paper or the supplement.
    - No fabrication and no overclaim.
    - Never phrase the start causally ("causes", "explains", "decides").
- **Process rules from the author.**
  - Confirm before every git push, every deletion and every write under prereg/.
  - The dev branch ecir27 is private and is never pushed to the public repository before 12/7.
  - Replies go to the author in Japanese; repository files are in English.
- **Anonymity.** No author names, no country or time-zone names in shipped text (for example, "JST" appears in prereg files, and the mirror must handle this), and no "odds-shift" phrase that would link to the arXiv preprint.

## 2. The paper today (draft 13, branch d13, commit 627d2d7, local)
- **Title (tentative):** "Does a Class Weight Pay? A Matched-Twin Audit of Start Rule and Step Budget in Boosted One-vs-Rest Top-K Ranking". It won 6 of 6 blind title readers against the old title and three hybrids.
- **Thesis.**
  - The textbook inverse of a class weight (subtract ln w_j at serving) assumes that training moved each label by exactly ln w_j.
  - A finite booster moves a score from its start by at most T·η·c.
  - The start is fixed by the API: LightGBM starts scale_pos_weight at the training prevalence, and sample weights at the weighted prior.
  - Whether a weight pays is therefore decided per configuration, against an unweighted twin tuned and calibrated alike, in a registered weight × start × budget factorial.
- **Contributions:**
  - (1) an audit instrument: the shifted twin, and class-weight slippage;
  - (2) a finite-training bound, Theorem 1, whose part (c) gives prevalence ordering under the inverse;
  - (3) a registered decision.
- **Evidence.**
  - Single full-data runs: saturation at 1.0 uncapped, partial realization when capped, and the weighted-prior start nearly realizing the shift on Santander.
  - PREREG_v2: repeated 90% draws at the selected caps. The twin led in every draw on Santander LightGBM, Santander XGBoost and Instacart (R1); the W0 control was within the margin (R3).
  - The factorial, still TRAINING: 7 settings (Santander LightGBM and XGBoost, corel5k, bibtex, corel16k, enron, bookmarks) plus one Instacart cell. Budgets B60 and B*, five 50% draws, MAP@7 and rare-tercile recall@7 co-primary, margins 0.005 and 0.02, categories R1-R5 and a keep-weight rule.
  - Extensions: a milder weight √r (PREREG_v6) and N0 on Instacart (PREREG_v6). E3 (N0 on five more settings) is planned as PREREG_v7.
- **Displays.** Fig. 1 decomposition; Table 1 start and cap; Fig. 2 configuration map; Table 2 registration; Table 3 word-coded verdict matrix (§6); Fig. 3 per-draw forest plot.
- **Where to read the paper paragraph by paragraph.** The artifact https://claude.ai/artifact/AN2weYF4AArx1TxGz96JDy gives, in English and Japanese, all 47 units and 211 sentences with ECIR-criterion scores, plus the structure, displays, registrations, runs and panel history.

## 3. What blind review says so far (hypothetical fills; calibrated ECIR form)
- **Independent reviews.** Every version scores overall -1 (weak reject) with clarity 2/5, and every reviewer would support a Findings paper. The paper sits at "below the acceptance bar" or "below the median of accepted".
- **Paired comparisons.** The paragraph rewrites win 3 of 3 (clarity 2 → 3, legacy +0.3-0.4). The combined version wins 2 of 2. The displays alone lost when the matrix sat on page 2, before its terms were defined; it now sits in §6.
- **Consistent content weaknesses:**
  - (a) Start and weight are confounded on 6 of 7 settings; N0 exists only in Instacart's cell. E3 addresses this.
  - (b) The claim that the start decides whether a weight pays rests on one Instacart cell in the hypothetical outcome, where every model trails a repeat-purchase baseline.
  - (c) Scale: at most a few hundred labels outside Instacart; draws are row subsamples of one period.
  - (d) Modest theory.
  - (e) Density: 53 codes and symbols; registered enumerations.
- **Paragraph-level ECIR scores (draft 13, 47 units).** Clarity 2.91 (13 units at 2 or below), quality 3.21, significance 2.92, originality 2.93, relevance 3.20.

## 4. Schedule of results (nothing opened yet except the four MULAN v4 results)
- **AW:** Santander LightGBM v4 around 09-26 noon; bookmarks v5 on the night of 09-26; XGBoost v4 on 09-27; √r on Santander (v6) on 09-28; E3 Santander on 09-29.
- **EB:** Instacart v4 late on 09-25 (behind schedule); Instacart W (v5) on the morning of 09-26; N0 and MULAN √r (v6) on the evening of 09-26; E3 MULAN on 09-27.
- **Training cut-off:** 2026-10-02 12:00 JST.

## 5. Decisions already taken (do not reopen without cause)
- The T2 title.
- No new competing-method baselines.
- Adopt the paragraph rewrites.
- The verdict matrix goes in §6.
- C55: the registered enumerations move verbatim to Supp. S8; the body keeps the matrix, the verdict and the interpretive sentences.
- E3 is to run.
- Closed issues: the replacement of Figure 1, the demotion of §5, and the doubt about W0's "contradiction".

## 6. Open questions for the planning session
1. Which changes to claims, contributions and theory would move a typical ECIR reviewer from -1 to 0 or +1, given the evidence that will exist on 10-02? Cover framing (audit versus method), what the IR community gains, and whether to lead with the API rule, with the instrument, or with the registered decision.
2. How should the paper read under each plausible real outcome?
   - Does the weight lead from the weighted prior on several settings or on one?
   - Does N0 beat or tie W0?
   - Does the √r weight change verdicts?
   Prepare the text and abstract variants now, and choose between them by rule once the results are in.
3. Does the registration apparatus earn its space in the body (Table 2, §8's deviation range, the templated sentences), or should more of it move to the supplement while keeping full disclosure?
4. Displays: are six floats the right set? Should there be a page-2 overview figure that uses no jargon? What should Fig. 1 and Fig. 2 do?
5. Theory: should Theorem 1(c) be framed as a popularity-bias result with R-POP as its empirical side, and should the short proof sketch be kept?
6. Risk: is Findings the realistic landing, and what maximises that outcome as well?
7. The plan for 09-26 to 10-06, day by day, including the author's approvals (C55, PREREG_v7, EasyChair, mirror, upload).

## 7. Files
- Paper source (draft 13): C:/dev/oss-d13/publications/ecir/main.tex, fx_text.tex, supplement_extra.tex.
- Registrations: C:/dev/odds-shift-slippage/prereg/ (PREREG_v1-v6, deviations.md with C1-C54). Drafts: C:/dev/capsel_run_2026-09-24/C55_draft.md and PREREG_v7_factorial_DRAFT.md.
- Panels: C:/dev/capsel_run_2026-09-24/panel_2026-09-25 (morning), panel2_2026-09-25, panel3_2026-09-25 (reverse outline), panel4_2026-09-25, abstract_2026-09-25 (abstract and title rounds), displays_2026-09-25 (ECIR display survey).
- Mock PDFs: C:/dev/capsel_run_2026-09-24/d13_2026-09-25/main_v6same.pdf, main_v6diff.pdf, supp_*.pdf. The Drive copy of draft 12b is in ecir27_pdf/draft12b_2026-09-25.

## 8. Update, 2026-09-25 late: the adversarial check of the C55 and PREREG_v7 drafts
The full text is in C:/dev/capsel_run_2026-09-24/v7_check/report.md, with verbatim replacement texts.

**P0 (blocks registration):**
- PREREG_v7 section 0 misstated what is known. Santander N0 exists on the full data at c = 1, c = 5 and uncapped, not only at c = 2; the supplement prints the c = 1 and c = 5 values. Under the test-split protocol W0 led N0 beyond the margin at c = 2 and c = 5. E3's full-data c = 2 and c = 5 arms repeat those runs. The five 90% N0 draws were never scored.
- PREREG_v6 6 (e)'s registered Limitations sentence ("only Instacart has a twin at the weighted prior") becomes false once E3 runs.

**P1:**
- Disclose when the caps {2, 5, inf} were fixed: after the known values.
- W0 is re-selected under E3.
- Fix the N0 clause template (V3).
- Close the 6 (c) loophole.
- Close the abstract's word budget with an ordered procedure, and file a short opening.
- Implement and mock the v7 print rules before filing.
- File C56 on the c = 1 value.
- C55 must name the rules it supersedes and state its timing (after the four benchmark results). It needs a Conclusion slot for the 6 (d) fallback, and must say that the thesis sentence leaves the main text. The secondary comparison prints nowhere.

**Strategic question for the session.** On Santander, E3 re-tests a comparison whose full-data values are already known. What is new is the 50% draws with selection and the four benchmarks. Is E3 still the best use of the remaining week and of the registration budget? Or should the paper instead say plainly what the known same-start runs show, and keep E3 small?

**Recommended order:** the planning session decides, then the drafts are fixed, re-checked and registered, and only then are the Santander, bookmarks and Instacart results opened. Santander LightGBM v4 finishes around noon on 09-26; its results stay closed until the registration.

## 9. The author's instructions, 2026-09-25 late
- **Do not propose experiments that duplicate past ones, and cancel registered runs that add no new knowledge.**
  - Two independent inventories of every past experiment are being built, with a reconciler: C:/dev/capsel_run_2026-09-24/inventory_2026-09-25/.
  - Every queued or planned run gets a novelty check against them: v4 XGBoost, v5 bookmarks and Instacart W, v6 sqrt(r) and Instacart N0, v7 E3.
  - E3 is frozen until then.
  - A registered plan that is cancelled must be disclosed in a deviation record.
- **Find useful past results that the paper does not use yet.**
- **Rethink "図表 5".** Understood as Table 3, the word-coded verdict matrix. The author finds it uninteresting as a paper display and wants the main result shown on a par with accepted ECIR papers; 13 of 19 surveyed papers use a numeric main table with bold best values and significance marks. Investigate this and prototype it.

## 10. Status at 2026-09-26 07:30 JST

### Queues
These facts come from the queue progress lines only; no result was opened.

| Machine | Run | Status |
|---|---|---|
| AW | PREREG_v4 Santander LightGBM | Five 50% draws training since 09-24 19:21 UTC, log live. Then v4 XGBoost starts automatically. |
| AW | PREREG_v5 bookmarks | Six processes running since 09-24 22:18 UTC. |
| AW | PREREG_v6 | Waits for the v4 queue. |
| EB | PREREG_v4 Instacart | Training since 09-24 16:28 UTC, no end line yet. Then v5 Instacart W starts automatically, then v6 (Instacart N0, MULAN sqrt(r)). |

The four PREREG_v4 MULAN results are the only factorial results opened.

### Inventory of past experiments (C:/dev/capsel_run_2026-09-24/inventory_2026-09-25/)
Four independent passes are done:

| Pass | File | Source |
|---|---|---|
| Claude A | inventory_A.md | |
| Claude B | inventory_B.md | |
| Codex audit | codex_audit.md | an embedded evidence bundle |
| Codex explore | codex_ws/inventory_C.md | the disk; it opened no sealed path, checked from its 42 executed commands |

Two mechanical listings are done too: inventory_aw_mech/inventory_aw.md (AW, 278 run_meta) and inventory_eb/inventory_eb.md (EB, 81 run_meta). A reconciler (RECONCILED.md) and a Codex refutation (codex_ws/refute_prompt.txt) follow. Recommendations are final only after both.

### Queued-run recommendations so far
These are not yet reconciled. The Claude passes A and B inventoried the runs but gave no keep/shrink/cancel verdicts.

| Run | Codex audit | Codex explore | Note |
|---|---|---|---|
| v4 Santander XGBoost | KEEP | KEEP (draws at selected cells only) | Only independent booster; not started. |
| v5 bookmarks | KEEP | SHRINK | Already running. |
| v5 Instacart W | KEEP | CANCEL | It re-checks a known default-start deficit; not started, and next in the EB queue. |
| v6 (a) sqrt(r) Wh/W0h | SHRINK (draws only at selected cells) | SHRINK (drop the four small benchmarks) | The weighted-prior start for sqrt(r) is new. |
| v6 (b) Instacart N0 | KEEP | KEEP | The first same-start test on the 4,000-label set. |
| v7 E3 | SHRINK: no new Santander training; benchmark N0 only | SHRINK: benchmark N0 only at W0-selected cells | The Santander part repeats known runs. |

### Unused evidence found so far
These are to be verified by the reconciler.

- **Trained, never scored.** Santander N0 uncapped (LightGBM and XGBoost), the five 90% N0 draws at c = 2, the XGBoost clamped family, and the EB draw-0 pair.
- **Registered PREREG_v2 secondaries never printed.** The calibration interaction (+0.015 to +0.034), and the raw twin beating calibrated W in all 30 draw cells.
- **Full-data rare-tercile recall@7 by start.**
  - Santander uncapped: W 0.587, W0 0.627, twin 0.147.
  - Instacart: W0 0.144, twin 0.056.
- **Possible misstatements.**
  - The MULAN XGBoost cells may start at the weighted prior (XGBoost's automatic intercept). If so, PREREG_v6 section 0's "no run started at the sqrt(r) weighted prior" would be inexact.
  - The thesis `balanced` arm may be W0-type.

### Decisions needed today
- **Before v4 Instacart ends on EB: whether v5 Instacart W runs, or v6 (b) N0 runs first.**
  - Cancelling or reordering a registered run needs a disclosed deviation.
  - Leaving the queue as is costs EB time but loses nothing, since the run can still be stopped.
- The scope of E3, or its replacement.
- The correction deviation for the section 0 omissions in PREREG_v4-v6 and C37/C41.
- All of this must be settled before C55/PREREG_v7 are registered and any Santander, bookmarks or Instacart result is opened.
- The Table 3 prototype (numeric main table, hypothetical values) is in C:/dev/capsel_run_2026-09-24/table3_2026-09-25/REPORT.md once finished.

## 11. Results at 2026-09-26 09:00 JST (inventory, refutation, Table 3)

### Inventory of all past experiments
The inventory is in C:/dev/capsel_run_2026-09-24/inventory_2026-09-25/:
- RECONCILED.md: sections A-E, and coverage A2/A2b;
- refutation_claude.md: an independent refutation. Codex was unavailable: its server returned 401.

Coverage has 0 unexplained items. It spans:
- AW: 396 folders;
- EB: 192 folders;
- C:/dev, local folders, G: and Git: 1,108 distinct run_meta.

The refuter found four items the reconciliation missed:
- a W/N pair in instacart_product/results/eda.json;
- a thesis CatBoost auto_class_weights=Balanced pair, on msc-thesis branch origin/cikm-v4-extended-baselines only;
- full-size duplicate fits in an old scratchpad (tier0);
- N0 arms moved out of PREREG_v2's output folder without record.

### Run decisions after the refutation (no decision flipped)
| Run | Decision | Condition |
|---|---|---|
| v4 Santander XGBoost | KEEP | Registered cut-off 2026-10-01 12:00 JST (PREREG_v4:118), a day before v5/v6. |
| v5 bookmarks | KEEP | Restarted. |
| v6 (b) Instacart N0 | KEEP, first on EB | Its reading must name the cap asymmetry: on Instacart the uncapped twin loses 0.041 against c = 5 while W0 does not move. |
| v6 (a) sqrt(r) | Recommend as registered | Shrinking Santander needs a self-test, twin-cell filtering and a deviation before v4 Santander output is opened, to save only 5-7 AW hours. |
| v5 Instacart W | KEEP, last on EB | Little new knowledge, but cancelling changes registered print rules (C46 (4), C49, C51, C53). |
| v7 E3 | CANCEL | Do not register PREREG_v7. File a dated note that it was drafted and withdrawn before any result was opened. |

The recommended EB order is v6 (b), then v6 (a) on the benchmarks, then v5 W. It goes into deviation C56 (drafted; awaits the author). C56 also records the interruptions on both machines. C55 is kept for the print-location deviation.

### Corrections for a correction deviation (registered files unchanged)
- C37 says the N0 draws and the uncapped N0 were "reported"; they were never scored.
- The XGBoost "N0" is the twin: its automatic intercept is logit(pi).
- The MULAN XGBoost cells at w = r start at the weighted prior. MAIN:116 is ambiguous, S8:216 misleads, and C31's 13/33 mixes the two starts.
- PREREG_v2's "no W0 value had been computed" is inexact: there are three earlier weighted-prior starts.
- PREREG_v6 0(iv) omits N0 at c = 1, c = 5 and uncapped, and the test-split W0 leads.
- **Paper error:** S8:372 labels as "not registered" metrics that PREREG_v2:62-63 registers (P@7, R@7, NDCG@7, rare recall).

### Scored but unused (no training needed)
- Two registered PREREG_v2 secondaries never printed:
  - the raw twin beats the calibrated W in all 30 draw x protocol cells;
  - the calibration interaction is +0.015 to +0.034.
- Calibrated W0 is cap-invariant (0.8236-0.8244), while W ranges 0.654-0.824.
- T = 300/600 closes the MAP@7 gap but not the rare-recall gap (0.040/0.027, against a margin of 0.02).
- MULAN XGBoost at w = r (weighted-prior start) has no saturated cell.

### Trained but unscored
Score nothing, except possibly the Santander uncapped N0.
- It is not predictable: the twin is flat from c = 2 to c = 5 but drops 0.0097 uncapped.
- If used, register it first.
- The EB machine-sensitivity pair (S19) is to be settled by an array-hash check against AW. It computes no metric.

### Table 3 ("図表 5") prototype
Everything is in C:/dev/capsel_run_2026-09-24/table3_2026-09-25/:
- REPORT.md;
- adversarial_v1.md;
- blind/r1, blind/r2;
- png/crops.

Findings:
- **V1 numeric main table.** Settings are rows; N, W and W0 means at B*; bold best; ▼▽▲≈◇ marks for the registered categories; kept columns.
- **Blind paired readers.** They split 1-1: opus preferred V1 (presentation 4 vs 3), sonnet preferred the d13 matrix (3 vs 2). Both gave overall -1 either way, and both read the main result correctly from both displays.
- **Adversarial verdict: ADOPT V1 AFTER FIXES, else KEEP d13.**
  - The marks are exact (449 checks, 0 mismatches).
  - The fixes are:
    - trim at least 3 lines;
    - add a per-cell (k);
    - handle R5's signs;
    - bold must not contradict the marks (drop bold, or bold the arm the registered category favours);
    - drop the sd;
    - fix the N0 row;
    - reword C55 (1) and C54 (4)'s "S-I has the category table's layout";
    - make the generator read delta_map/delta_rare.
- **Page-fit gap found.** The seven d13 mocks never combine a long outcome with the full v5/v6 layout. On such a mock:
  - d13 has only 2.2 free lines (w0_leads_full) and spills to p. 13 (incomplete_full);
  - V1 spills;
  - moving Fig. 3 to the supplement (V1f) fits with 5.2-12.3 lines.

  **Draft 14 must be measured on full-layout mocks.**
