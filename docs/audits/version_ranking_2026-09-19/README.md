# Version ranking, 2026-09-19 evening: Table 1 in the body (A) against a mechanism figure (B)

Method: `docs/audits/review_points.md` (blind codes; two full reads with the IR and the methods persona on the seven ECIR criteria, 1-5; two area-chair comparative reads; final = (full-read mean + comparative mean) / 2). Both PDFs were filled layout mocks of source 3f83ad0 (placeholders filled with the R1/G2/section-11 sentences and a dummy Fig. 3), so the scores rank the layouts, not the final text. Drive: `ecir27_pdf/ranking_2026-09-19/paper_Q4.pdf` (= A) and `paper_H9.pdf` (= B).

| Build | Full reads (mean) | AC 1 | AC 2 | Final |
|---|---|---|---|---|
| A: repair ladder as Table 1, no mechanism figure | 2.5 | 3 | 3 | 2.75 |
| B: mechanism figure (dot strip + hand-drawn W/W0 mini-table), ladder in Supp. S-L | 2.0 | 3 | 3 | 2.50 |

Both area chairs preferred B on condition that the hand-drawn mini-table becomes a real table with the same numbers as the text (the mock quoted +0.0158 in Section 6 and +0.0156 in the figure for the same contrast) and that the figure's fonts are legible. Every reader named the same strongest reject reason for both builds: the registered gap can be read as an artefact of the released budget (T = 60, eta = 0.05), since Section 6 shows longer training closing most of it.

## Refutation of the review items (recomputed against the artifacts)

| # | Item | Verdict | Applied as |
|---|---|---|---|
| 1 | The T = 60 budget makes the registered gap a configuration artefact | confirmed as a reading, not as an error: T and eta were fixed as released before any plan (deviation C33/C40) and no arm is early-stopped | Limitations: budget framing sentence; Conclusion: "like a longer budget on Santander" |
| 2 | XGBoost's automatic intercept is W0, so a user of XGBoost as shipped already runs the recommended start | confirmed (capsel_extra.json, xgb blocks: N - W0 = +0.0034 at c = 2, -0.0033 uncapped) | Section 3 clause |
| 3 | Abstract "started right, a weight buys at most about the margin at the selected cap" contradicts Instacart c = 5 (twin leads W0 by +0.0163, three margins) | confirmed | abstract: "still did not beat the twin at the selected cap" |
| 4 | Section 6 quotes the retrained pair (+0.0158) while the figure quotes the released pair (+0.0156) for N - W | confirmed | Section 6 and Table 1 quote the released pair; N0 - W0 stays the retrained pair and says so |
| 5 | The MLP pairs were never run from the weighted prior, so "the start" is a boosting claim | confirmed | Limitations: "nor were the MLP pairs, which saturate without a boosting start" |
| 6 | The own-cap secondary should be named after 09-24 | deferred to the 09-24 fill | runbook item |
| 7 | "Slippage is not used by the decision" | rejected: Definition 1 separates the start from the weight (Table 1 rows 3-4) and Table 1 is what the decision reads | none |
| 8 | Fig. 3 is blank / a placeholder | rejected: mock artefact (dummy figure until 09-24) | none |

## Decision (user, 2026-09-19 evening)

B': the figure keeps its left panel (Fig. 2) and the W/W0 mini-table becomes Table 1 of the body (both datasets, six rows, macros only); the repair ladder is Supp. Table S-L; the common fixes 1-5 are applied. Source commit 0731735, checksums 06fc85a. A short recheck (one AC comparative read of 0731735 against 3f83ad0, one copy-edit) followed the commit; its outcome is recorded below when it arrives.

## Recheck on 0731735 (one AC comparative read against 3f83ad0, one copy-edit), applied in the following commit

AC scores (seven criteria, 1-5): 3f83ad0 mean 2.86, 0731735 mean 3.00; the AC preferred 0731735 conditional on three fixes. Copy-edit: one blocking item.

| # | Item | Verdict | Applied as |
|---|---|---|---|
| 1 | Supp. Table S-L clipped at the right margin (single-column float in the two-column supplement; overfull 265 pt) | confirmed (supplement.log) | `table*` float; the page renders across both columns |
| 2 | Contribution 3 "keeps the promise" unscoped while Table 1 shows the Instacart capped shortfall; "still trails at both selected caps" contradicts the margin rule (+0.0035 is inside the margin) | confirmed | "saturates no cell on either dataset and keeps the promise on Santander; calibrated, it did not beat the twin at either selected cap and led it uncapped" |
| 3 | Body (+0.0156, +0.0121: released pair) against Supp. S8 (+0.0158, +0.0124: retrained pair) for the Santander c = 2 start control | confirmed; both blocks exist in capsel_extra.json (`lgbm_c2` = retrained on B; `lgbm_c2_released_pair` = released W and N against the same W0) | S8 sentence names which pair the main text quotes and why they differ |
| 4 | Intro "+0.015" (released pair, test split) beside Table 1 "+0.0156" (deployment) | confirmed | intro quotes the deployment value of the released pair with a pointer to Table 1 |
| 5 | Sec. 4 cites Table 1 for "no saturated cell" at c = 2, which the table does not hold | confirmed | pointer moved to the realized share |
| 6 | Table 1 not self-contained (cap over uncapped rows, sign of slippage and of the gap) | confirmed | caption names the cap of the capped rows and both sign conventions; column heads are the datasets |
| 7 | Fallback text "the crosses in Supp. Table S-D" when Fig. 3 is absent | confirmed | conditional wording |
| 8 | Limitations lost the "bootstrap holds both models fixed" sentence | confirmed | restored in short form |
| 9 | Fig. 2 caption omits the median arrow; fonts near the 6 pt floor | confirmed | arrow named; 7.5 pt lettering |
| 10 | Abstract comma splice; "at the selected cap" vs Recipe "either selected cap" | confirmed | semicolon; "either selected cap" (237 words) |
| 11 | Conclusion tense ("covered"); Limitations MLP clause reads as causal | confirmed | "covers"; "saturate without any boosting start (Supp. Table S-L)" |
| 12 | Fig. 2 is a plot of constants; add the realized shifts per label | not applied (a data change to the figure; candidate for the camera-ready) | none |
| 13 | Abstract reports only the selected-cap direction | not applied: the selected cap is the registered decision point; Contribution 3, the Recipe and Table 1 carry "led it uncapped" | none |
| 14 | Sec. 3 sentence split across the float page | not applied (top floats) | none |

Page budget after the round: the filled mock ends on page 12 with about 3 spare lines (cuts: the Kaggle-definition clause of Section 2, the popularity clause of the Theorem 1 sketch, three parentheticals).

## Causal wording audit (night of 2026-09-19; external assessment of 1766882 and a nine-point follow-up)

The external assessment held that the construction-A wording (introduced in 86f3020, present in 3f83ad0 and 1766882) turned an observed control result into an exclusive cause and a general recommendation. Verified against `capsel_extra.json`, `instacart_start_control*.json`, `PREREG_v2_capsel.md` and the body: correct in substance. The nine follow-up points, checked one by one:

| # | Point | Verdict | Applied as |
|---|---|---|---|
| 1 | Population condition missing from the abstract's identity | accept in part (Prop. 1 states it; the abstract did not) | "at the population optimum" |
| 2 | "trained identically otherwise" vague | accept in part ("same configuration" would overstate: released pairs mix machines, disclosed) | "(same data, start rule, cap, budget)" |
| 3 | "widely spread labels" imprecise; Theorem 1(c) conditions absent | accept | "for w_j = n-/n+ subtracting ln w_j orders labels more than the budget apart in ln w_j by prevalence in every row"; the shared start is named in the same sentence's subject |
| 4 | "saturates no cell" broader than the definition | rebut but clarify (0.0000% in all eight W0 blocks, float32 stored probabilities, full-data runs) | "stores no probability at exactly 1.0" |
| 5 | "realizes the nominal shift" ambiguous | accept in part (median share 0.93, slippage -0.019/-0.009, inverse 0.814 vs twin raw 0.808) | "closely realizes the nominal shift" |
| 6 | "pre-registered replication" overstated | reject (plan governs only runs generated after its commit; no W0 value existed at registration; the body discloses the known full-data gaps) | kept |
| 7 | "the matched comparison decides" lacks its object | accept in part | "decides whether the weight is kept" |
| 8 | Control summary: protocol, cap, registration status | accept: the draft sentence called the Instacart run a registered control (it is C41(a), dated and unregistered) and omitted "at the selected caps" | Contribution 3: "At the selected caps that start trails its calibrated twin by less than the registered margin on Santander and by more on Instacart (single full-data runs)" |
| 9 | Do not weaken initialization to "part of the configuration" | accept (both datasets: saturation 16.6/19.4% to 0, calibrated lead +0.0156/+0.0389 to +0.0035/+0.0163) | "a major boundary condition" |

Rejected proposals: title change (the current title is not causal and matches the reframing); "same configuration"; "determines which configuration to retain"; a figure with realized shifts per label (a data change; camera-ready candidate).

## Second audit of 869ad51 (registration scope, wording; night of 2026-09-19)

| # | Point | Verdict | Applied as |
|---|---|---|---|
| 4.1 | "for serving to subtract" | accept in part (style) | "which serving subtracts" |
| 4.2 | "We test it" ambiguous | accept | "We test whether trained rankers realize it" |
| 4.3 | "same data, start rule, cap, budget" | rebut but clarify (draws share machine and thread count; released pairs mix machines, disclosed) | "(same data, start, cap, budget)" kept |
| 4.4 | "the audit residual" | narrow | "a metric-level audit residual", one term in the body |
| 4.5 | "stored probabilities saturate" | clarify | "stores probabilities at exactly 1.0" |
| 4.6 | "they lose far more than predicted" | accept in part | "the weighted arm ... loses far more than the shifted twin predicts" |
| 4.7 | theorem clause without the shared start | accept | "for w_j = n-/n+ from that start" |
| 4.8 | "major boundary condition" | reject (both datasets: saturation to 0, calibrated lead reduced, inverse restored on Santander) | kept |
| 4.9 | "no probability at exactly 1.0 on either dataset" | reject (0.0000% in all eight W0 blocks; "(full-data runs)" marks the evidence level) | kept |
| 4.10 | "closely realizes the nominal shift" | reject (median share 0.93, slippage -0.019/-0.009, inverse 0.814 vs 0.808) | kept |
| 4.11 | "the capped shortfall remains" | reject (+0.0163 deployment, +0.0122 test split, single run) | kept |
| 4.12 | "pre-registered replication" | reject (plan governs runs generated after its commit; no W0 value at registration; the body discloses the known full-data gaps) | kept |
| 4.13 | "the weighted-prior start as a registered control" | accept: registered for the Santander LightGBM draws only | "(a weighted-prior control is registered for Santander LightGBM)"; Contribution 3 likewise |
| 4.14 | "decides whether the weight is kept" | accept in part | "whether the weighted configuration is kept" |
| 5.1 | intro price sentence without the setting | accept | "on Santander LightGBM" |
| 5.7 | draws not independent replications | accept | Limitations sentence |
| 6.2 | "ceiling" | column names kept (note in the supplement abstract); four prose uses -> "in-sample reference" | derive rules |
| 6.3 | causal expressions | "not specific to the weight"; "within the pair"; "in this pair"; "accounts for" | applied |
| 6.5 / 7.1 | Table S-D placeholder, XXXX slug | intentional until 2026-09-24 (analysis freeze); no result written in the past tense | none |
| 7.2 | metadata | Author empty, XMP dc:creator "Anonymous Author(s)", "goto" hits are /GoTo link actions | none |
| 7.4 | numbering gaps S19/S34 | accept | \addtocounter after the lettered tables |

## Ten-agent audit of 705af21 (night of 2026-09-19)

Nine read-only agents (scientific validity, narrative, language, structure, layout, figures, placeholders, four simulated reviewers, cross-document consistency) reported independently; the change controller verified each item against the result files and the plan before adopting it. Verdict of the scientific-validity agent: no P0, no P1; every body number recomputes from the JSON; Theorem 1(b)'s bound is saturated at c = 0.3 and 0.7 and never violated.

| # | Verified item | Source | Applied as |
|---|---|---|---|
| 1 | S8 Instacart paragraph compares a deployment value with the test-split default-start gap (0.036) | consistency | `\nStartTwinGapFiveIcPoint` (0.0389, deployment) |
| 2 | S8 Instacart paragraph lacks its evidence label and sits away from the other start-control paragraphs | consistency | labelled, moved, retitled |
| 3 | The cap was selected by the default-start weighted arm and held for W0; unstated (three of four simulated reviewers) | reviewers, result files | S8 sentence with the calibrated scores (new macros); Limitations clause |
| 4 | Abstract "the capped shortfall remains" (W at c = 5 has slippage -0.002) | consistency | "the capped twin still leads" |
| 5 | Conclusion lists the no-saturation contrast under "at a validation-selected cap" | validity | "uncapped" |
| 6 | Contribution 1 "uncapped default-start pairs ... positive" fails for the Instacart MLP | consistency | "boosted pairs" |
| 7 | Limitations "the MLP pairs, which saturate" fails for Instacart (0.0%) | validity | "the Santander one" |
| 8 | Figure 1 prints slippage as -0.529 against Definition 1's +0.529 | figures | unsigned decrements; row labels keep the sign |
| 9 | Figure 1 caption lacks the evidence level | figures | "Single full-data runs" |
| 10 | Figure 3 script: full-data reference drawn like a draw; one-sided diamond at primary rank; panels not sharing x; no legend; W0 cross for any setting with a W0 block | figures | redesigned (grey reference row, no diamond, sharex, legend, W0 whitelist); dry-tested on synthetic scratch input only |
| 11 | Three sentences promise per-draw Delta0 or the category in Table S-D, which the merge does not produce | placeholders | pointed at Figure 3 |
| 12 | Abstract "which" can attach to the control | language | parenthetical moved after "kept" |
| 13 | "leaves the twin's lead at" reads as no change; "returns" without object; "They" without antecedent; m undefined; "held" | language | "brings ... to"; "returns it"; "The pairs"; "m such labels"; "was met" |
| 14 | Intro and Contribution 3 call only the twin calibrated | language | "calibrated, ... trails its twin" |
| 15 | Why the shifted twin is needed is not said in the introduction | narrative | one clause in the introduction's fourth paragraph |
| 16 | Conclusion does not name the instrument of Contribution 1 | narrative | "which the shifted twin measures as slippage" |
| 17 | REPRODUCE.md maps ECIR Fig. 2 to the wrong script and Table 1 to the ladder | consistency | corrected |
| 18 | Supplement: flush-bottom columns leave blank blocks; Table S-L enlarged by resizebox; Figures S2/S3 at 1.4-1.5x | layout | raggedbottom; natural width; .7/.75 textwidth |
| 19 | Type 3 fonts in Figures 2 and S3 | figures | pdf.fonttype 42 |
| 20 | Table 1 row pairs in different regime order | structure | uncapped before capped in both pairs |
| 21 | Contribution 2 does not name Section 4 | structure | added |

Rejected or deferred (with reasons): swapping the introduction's third and fourth paragraphs (no verified comprehension failure; reflow of pages 2-5); a Newton-overshoot theorem, W0 own-cap selection and W0 draws on Instacart, tail metrics as a decision utility (new experiments or new theory; not before the freeze; the tail-recall values at the selected caps do not support the objection that calibration builds in the twin's advantage: Instacart c = 5 twin 0.168 vs W0 0.143, Santander c = 2 0.647 vs 0.627); "the audit residual" as the standard residual (already "a metric-level audit residual"); realized shifts drawn into Figure 2 (data change; camera-ready candidate); paragraph titles on all 18 S8 pointers (page cost); a title change.

Page budget after the round: the filled mock ends on page 12 with about one spare line; re-measure after the 09-24 fill (Figure 3 is a top float on page 9 or 10). Abstract: 236 words.

## Freeze audit of the title and abstract (2026-09-20, four agents)

Scientific consistency: no Must correct / Must narrow; every abstract sentence recomputed against Proposition 1, Definition 1, Theorem 1(c), Table 1 and the start-control blocks. Language: 20 phrases Keep, two word-neutral options (control sentence split; theorem-clause order). Skeptical reviewer: keep the current pair; the eight first-read misreadings are resolved by page 3 of the body. Freeze regression: 6d7d2c1 had silently dropped 'exactly' and shortened '(full-data runs)'; both restored. The author's own rewrite (title with 'Start Rule'; abstract of 265 words, 262 as shipped by `make_abstract.py`'s count after the alignment) was then checked and adopted with three terms aligned with the body ('at exactly 1.0', 'budget', 'kept'). Title candidates A-C were not re-opened.

## 2026-09-20: blind full-paper reviews and the presentation revision (C41 (m))

Four blind full-paper reviews on layout proofs with identical provisional fills (scale: 5 = borderline ECIR full
paper, 7 = clear accept; overall is the reviewer's holistic judgement):

| version | reviewer | R1 | R2 | R3 | R4 | R5 | R6 | R7 | overall | recommendation |
|---|---|---|---|---|---|---|---|---|---|---|
| frozen cd985c2 | 1 | 5.4 | 5.6 | 4.7 | 6.3 | 3.9 | 5.2 | 6.6 | 4.6 | weak reject |
| frozen cd985c2 | 2 | 6.0 | 6.0 | 5.3 | 7.5 | 4.3 | 5.5 | 6.5 | 5.6 | weak accept |
| restructured draft | 1 | 4.5 | 5.2 | 4.8 | 7.0 | 3.4 | 4.8 | 6.6 | 4.4 | weak reject |
| restructured draft | 2 | 5.5 | 6.0 | 5.3 | 8.0 | 4.2 | 5.5 | 6.5 | 5.1 | borderline |

An external review that scored the two versions 8.39 and 8.63 was not reproduced. The shared reject reasons and the
response are in `docs/handoff_2026-09-20_presentation_revision.md`. A five-agent difference audit (scientific
preservation and registration with vetoes, clarity, impact, cross-document consistency) returned no veto; its edits
are in the applied text.
