# H-prime skeleton: build and page measurement on the two full-layout HYPOTHETICAL mocks (2026-09-26)

Worktree `C:/dev/oss-stage2` (branch `stage2`, HEAD 1988db1); edits left uncommitted: `publications/ecir/main.tex` (the skeleton), `tex/bibliography/references.bib` (11 entries appended). `fx_text.tex` and `supplement_extra.tex` unchanged. Nothing under `publications/shared/figures` is modified or left behind (`git status`: only the two source files; `ls … | grep -ci factorial` = 0). No sealed path was opened; every factorial value in the builds comes from the synthetic mocks below.

## 1. Section map, draft 13 (1988db1) -> H-prime skeleton (line ranges in main.tex)

| draft 13 | lines | H-prime | lines | notes |
|---|---|---|---|---|
| Abstract | 70-73 | Abstract (opening M printed; opening S kept in a comment) + registered tail slots unchanged | 94-107 | see section 5 on the length rule |
| 1 Introduction | 75-91 | 1 Introduction: P1.1, Fig. 1 (switch), P1.2 worked labels, P1.3/P1.4, P1.5 scope + IN-01/IN-02, Contributions, out-of-scope sentence | 108-141 | Fig. 1 float at 114-127 (`\ifFigOneDesignC`) |
| 2 The Population Identity and Its Measurement | 93-116 | 2 Class-Weight Slippage and How We Measure It: notation + three twins, Prop. 1, Def. 1 (score level), ranking consequence identity, protocol, data | 143-161 | Def. 1 is score-level; the metric identity is inline text |
| 3 From the Default Start, Trained Rankers Miss the Prediction (Fig. 1, Table 1) | 118-155 | 3 RQ1 existence: capped / uncapped / weighted prior / limits, labels guaranteed / built in / observed | 163-172 | C59 (1) Section 3 sentence and C59 (5) clause at 170 |
| 4 What the Textbook Inverse Does (Thm 1, Fig. 2) | 157-183 | 4 RQ2: start rule, Theorem 1 (step-budget feasibility bound), sketch, Fig. 2, B1-B5 / X1-X3 | 174-203 | Fig. 2 at 188-200 |
| 5 What Post-Hoc Maps Recover | 185-197 | 5 RQ3: sign vs consequence + T-04 + R-POP quantification, Table 1, along start/budget, calibration check, bridge sentence | 205-240 | Table 1 (diagnostic) at 210-234 |
| 6 The Registered Decision (Table 2 ledger, Table 3, Fig. 3, Recipe) | 199-255 | 6 the registered matched-twin audit: N3 sentence, how a comparison decides (+ rule), confound paragraph, PREREG_v2 verbatim, design, Table 2 (stand-in), result | 242-262 | ledger and per-draw forest to the supplement; Recipe moved to 7 |
| 7 Related Work | 257-262 | 7 Discussion: variant block, remedies, Recipe (1)-(3) | 264-271 | `\PrintVariant` at 267 |
| 8 Limitations | 264-271 | 8 Related Work | 273-279 | ~26 text lines (0.55 page) |
| 9 Conclusion | 273-276 | 9 Limitations: Scope (L-01 + C58 (4)), Strength (U1 sentence), Registration (V1-01 verbatim + exceptions + timing) | 281-290 | |
| - | - | 10 Conclusion | 292-295 | `\label{end:body}` at 295 |

Switches in the preamble (lines 66-88): `\ifFigOneDesignC` (design C `fig1_slippage_ecir.pdf` on; `\FigOneDesignCfalse` prints draft 13's decomposition figure with the ranking-consequence label), `\HVariantNumber` (1-5 = V-A..V-E, chosen by hand from the printed registered forms; left at 1), the five variant macros `\VarA`..`\VarE`.

## 2. Registered anchors: where each prints now (anchor ids of 08_PREREG_ANCHOR_MAP section 2)

| anchor | location in the skeleton | verbatim? |
|---|---|---|
| AB-01 | abstract, `\FxAbstractInterp` (line 105) | yes (generated form) |
| AB-02 | inside `\FxAbstractInterp` / `\FxInterpStart` (abstract 105, Intro 133, Conclusion 295) | yes |
| AB-03 | abstract, `\FxAbstractOverride` | yes |
| AB-04 | abstract 105, Section 6 result paragraph 262, Conclusion 295 (`\FxKeepVerdict`) | yes |
| AB-05 / CO-03 | abstract `\FxAbstractMild`; Conclusion fallback slot `\FxConclMild` (295) | yes |
| AB-06 | abstract `\FxAbstractPointer` | yes |
| AB-07 | applied by hand: opening M printed, opening S in a comment; gate D3 reports the count | rule |
| AB-08 | not used (no PREREG_v1 outcome in the abstract) | n/a |
| AB-09 | title T2 unchanged (line 90); EasyChair update is the author's action | n/a |
| IN-01 | Intro, paragraph before the Contributions, `\FxInterpBudget` (133), after the free scope sentence | yes |
| IN-02 | Intro 133 and Conclusion 295, `\FxInterpStart` | yes |
| IN-03 | Section 6 result paragraph, `\FxInterpUtility` (262), per C55 (2)-(3) | yes |
| S6-01 | Section 6 "How a registered comparison decides" (247): categories, C51 (5)'s phrase, the "trailed (led) its twin in every draw" gloss | content yes |
| S6-02 | same paragraph: benchmarks can show a lead but rarely R3; bookmarks named as the benchmark whose test set can resolve the margins; "we stated this before the results" | content yes |
| S6-03 | same paragraph: pointer to Supp. Table S-I | yes |
| S6-04 | Table 2 (255-260), STAND-IN: draft 13's word-coded matrix; C55 (1)'s numeric table with marks / (k) / median ln w_j / W-W0-N / "W0 vs N0" awaits its writer | NOT yet in C55 (1)'s form (stand-in, marked) |
| S6-05, S6-06, S6-07, S6-08, S6-10, S6-11 | Supp. S8 items (supplement_extra.tex unchanged), pointed to from 262 | yes (unchanged) |
| S6-09 | Section 6 result paragraph, `\FxMild` (262), after AB-04 (C55 (2)) | yes |
| S6-12 | Section 6, end of the categories paragraph, `\FxRecipeRule` (247), once where the categories are defined (C55 (2)); Recipe (2) refers back to it | yes |
| S6-13 | not in the body (C46 (6) diagnostic; code/slot pending elsewhere) | n/a |
| S6-14 | pointer "the same-configuration twin is the registered secondary (Supp. Table S-J)" (243) | content |
| S6-15 | Supp. Table S-G (unchanged) | n/a |
| S6-16 | the PREREG_v1 tail-test sentence was cut from the body (cut for page fit); G3a and the rare-label utility no longer appear together in the body, so the "says so where both appear" rule is not triggered; S8 unchanged | n/a in body |
| S6-17 | Section 6 design (253): "the one registered cell on the \nInLabels-label data, ... whose full-data result was known at filing, so its draws check stability"; the name also in Intro 133 and Limitations 283 | yes |
| S6-18, G-02 | through the generator's macros | yes |
| S6-19 | D4 banned-word gate: 0 findings over main.tex including the five variants | yes |
| V2-01 | Table 1 registered-draws column (R1, R3 with ranges) and Section 6 (251) | codes yes |
| V2-02 | Section 6 (251): the three "In the pre-registered replication, ... in every draw (range)" sentences + "The full-data runs are a reference, not draws." | yes, verbatim from E27:209 |
| V2-03 | Section 6 (251): "A registered start control ran W0 ... have to be reported together."; Section 3 (170): "Started at its own weighted prior the same weight comes within the margin of its twin (Supp. S8), so the initial score is part of what the comparison measures." | yes, verbatim |
| V2-04 + V2-05 | Recipe (2) (271): "In our replication the twin met that bar ... the weight was not worse." with the free scope clause before it | yes, verbatim (allowlisted phrase) |
| V2-06 | Conclusion (295): "and in the pre-registered replication the twin led in every draw." | yes |
| V2-07 | supplement's per-draw figure (C59 (4)); not in the body | n/a |
| V2-08 | Section 3 (170): "and the two stayed inside the registered margin in every draw of the control"; Conclusion (295): "though on the full data the Instacart twin still leads (single runs)" | yes |
| V2-09 | Section 5 (238): calibration interaction direction only, "registered secondaries, direction only, Supp. S8" | direction only |
| V2-10 .. V2-14 | supplement (unchanged) | n/a |
| V1-01 | Limitations, Registration paragraph (290), the five sentences of PREREG_v1 section 6 | yes, verbatim |
| V1-02, V1-04 .. V1-08 | supplement (unchanged) | n/a |
| V1-03 | "indeterminate" now only in Supp. S8 (the G3a sentence left the body) | placement free |
| V1-06 | Section 3 (168): the six-draw share as a range with "written after three draws had been seen" | range yes |
| T-01 | Section 3 (172): MLP counter-case ("whose unweighted MLP does not learn") | content |
| T-02 | Section 3 (168): the Instacart share at 1.0 with its tie note ("at least K in every Instacart row") | content yes |
| T-03 | Limitations (288): customer overlap with `\nScustOverlapPct` and `\nScustDiff` | yes |
| T-04 | Section 5 (208): "A registered third reading (the inverse does not pay below a realized share of one half) held under caps but is consistent with, not evidence for, a threshold (the inverse helped in k of n)." | yes, verbatim (C59 (6)) |
| T-05 | Recipe (1) (271): "and in our runs a weight shared by every label saturated a booster too" | yes, verbatim (C59 (7)) |
| T-06 | Recipe (2) (271): the cap with the best validation-period raw MAP@7 of the weighted arm; when the selected arm trails its same-cap twin beyond the paired interval the unweighted twin is recommended | content as C59 (7) describes |
| V3-01 | Conclusion (295): "a popularity bias~\cite{Abdollahpouri2017PopBias} that a registered check confirms on Santander"; Section 5 (208): the two Santander quantities from the R-POP macros | yes (C59 (8)); check_claims' claim is live again |
| V3-02 | no Instacart R-POP number in the body; the out-of-domain clause at 208 | yes |
| L-01 | Limitations (283): PREREG_v6 6 (e) verbatim, followed by C58 (4)'s two sentences verbatim | yes (the "0.041" is typed as registered; TODO-H macro) |
| L-02 | Limitations (290): timing statement extended to C56, C57-C59 and C59's moved locations | content yes |
| CO-01 | Conclusion (295): `\FxKeepVerdict` then `\FxInterpStart`, after the free scope clause | yes |
| CO-02 | dropped per C55 (3) | as filed |
| G-03 map | sections as C55 (9) lists; Recipe in Section 7 with step numbers unchanged; Theorem 1 keeps its label; "Section 4" of PREREG_v3 -> Section 5 | yes |

C58 (5)-(8): "class-weight slippage" is score-level (Def. 1), the metric identity is "the ranking consequence" (Section 2); XGBoost 3.2's intercept scoped to w = n-/n+ in Sections 2 and 4 and Recipe (3); K16's N0 wording ("Instacart's factorial cell; single Santander runs in Supp. S8"); K11's "Our Santander XGBoost runs". META section 5 items applied: 1, 2, 4 (numbers replaced by words plus a supplement pointer), 5, 8, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19, 24.

## 3. Mocks (HYPOTHETICAL, synthetic) and page measurements

Mocks regenerated with this worktree's `scripts/make_factorial_display.py --mock` through `scratchpad/hprime_mocks/make_mocks.py`, which adds the two cases exactly as `adversarial_v1_check/fit_worst.py` defined them (w0_leads + bookmarks + Instacart W + milder weight all R1 + N0 R2; incomplete + bookmarks (4 draws) + Instacart W0 (3 draws) + milder weight with corel16k at 2 draws + N0 (3 draws)); outputs in `scratchpad/hprime_mocks/{w0_leads_full,incomplete_full}/`; the abstract's 6 (d) decision was taken against this main.tex (`--abstract-tex`). Builds: `build_case.sh` copies the mock files into `publications/shared/figures`, builds (pdflatex/bibtex loop, MiKTeX absolute path), measures, and removes every copied file; PDFs/aux/logs in `scratchpad/hprime_mocks/build_<case>/`.

| | w0_leads_full (variant V-A) | incomplete_full (variant V-C) |
|---|---|---|
| pages (with references) | 17 | 18 |
| body end (`\label{end:body}`) | page 13, 28th text line (the Conclusion heading and 24 text lines are on p. 13); 17.4 free lines below it on p. 13 | page 14, 2nd text line; p. 13 full (48 lines) |
| overflow beyond page 12 | about 28 lines | about 50 lines |
| overfull hboxes | 0 | 0 |
| Fig. 1 | top of p. 2 | top of p. 2 |
| Fig. 2 | p. 6 | p. 6 |
| Table 1 | p. 7 | p. 7 |
| Table 2 (stand-in) | p. 10 | p. 10 |
| section starts | 2 p.3, 3 p.5, 4 p.5, 5 p.7, 6 p.8, 7 p.10, 8 p.11, 9 p.12, 10 p.13 | same, 10 on p. 13 |
| 10 pt text lines (PyMuPDF, floats excluded) | 436 | 448 |
| abstract words (D3) | 248 (6 (d) moved to the Conclusion) | 315 (registered tail alone 232; 6 (d) moved; still over) |

Text lines per section (w0_leads_full): 1: 59, 2: 62, 3: 31, 4: 43, 5: 41, 6: 72 (about 12 of them the registered fills of this mock), 7: 35, 8: 26, 9: 42, 10: 24. Draft 13 measured about 346 body lines with six floats; the outline's targets total 350 plus the registered fills. Three condensation passes took the skeleton from 596 to 436 lines; the remaining excess against page 12 is 28 / 50 lines under the two mocks BEFORE the cut-first lines.

After the tagged cut-first lines (about 15 lines, section 4 below) the body would still spill by about 13 lines (w0_leads_full) and about 35 lines (incomplete_full). Per the instruction I stopped there and cut no registered text; flip condition 3 (Mechanism without optional fills) is the author's call. Cheapest further levers, if the author wants H-prime to close: (a) the Table 2 stand-in matrix is about 20 lines; C55 (1)'s numeric table was mocked at 17-21; (b) the incomplete_full fills alone cost about 6 lines more than w0_leads_full's (the "(n = k)" forms); (c) Section 2 (62 lines against a 48-line target) and Section 6 (60 free lines) are the two sections still over their targets; (d) the Instacart baseline sentence in the Introduction (1.5 lines) duplicates the Limitations clause.

## 4. Cut-first tags (`% CUT-FIRST` in main.tex; about 15 lines in total)

| line | what | lines |
|---|---|---|
| 131 | the Caplin parenthesis of defence sentence 1 | 1.5 |
| 161 | the XGBoost pull-request parenthesis | 0.7 |
| 168 | the common-weight parenthesis (T5's note stays in Recipe (1)) | 1 |
| 172 | the MLP counter-case sentence (T-01's content stays in the supplement) | 2 |
| 202 | the two pair percentages of B4 | 1 |
| 208 | the Instacart out-of-domain clause (no Instacart R-POP number in the body) | 0.7 |
| 236 | the T = 300/600 sentence (supplement keeps it) | 2.5 |
| 238 | "Calibrating only the weighted arm ... take over the list" | 1.5 |
| 269 | the last sentence of the remedies paragraph | 1 |
| 278 | the one-vs-rest sentence in Related Work | 1.5 |
| 287 | the draws-of-one-period sentence in Limitations | 1.5 |
| 271, 279 | already cut during the passes (the IR reading; draft 13's normalization sentence), recorded in the comments | 0 |

Cuts already applied during the passes (free text only): the Section 2 example and the displayed equation (now inline), Proposition 2 reduced to one sentence with a pointer to Supp. S9, the PREREG_v1 tail-test (G3a) sentence, the descriptive rare-recall ranges, the pass-through fallback numbers, the SD/SE numbers of the Limitations, the Newton-step clause, the stacker clause, the LightGBM route explanation in Section 4 (kept once in the Introduction).

## 5. Gate outputs

- `scripts/check_build_gates.py --ecir-dir publications/ecir --allow-placeholder` without a mock: D1 19 warnings (the fx_text.tex placeholders and Table 2's fbox, expected), D2 2 warnings (no factorial_numbers.tex), D3 abstract 169 words, D4 0 findings -> OK. (Draft 13 at 1988db1 failed D4 three times: "never" in Prop. 1, "equivalent" in the protocol, "fails" for the Instacart MLP; all three rewritten.)
- With w0_leads_full in place: D1 0, D2 0, D3 0 (248 words; 6 (d) in the Conclusion), D4 0 -> OK.
- With incomplete_full in place: D1 0, D2 0, D4 0; D3 FAILS: 315 words (the registered tail of this outcome is 232 words, over 250 by itself, so no registered rule can bring the abstract under the limit; an edge case the author should see before the opening).
- D4 over the variants: the five variants live in main.tex, so D4's main.tex scan covers them: 0 findings.
- `scripts/check_claims.py`: OK, 9 claims hold (the popularity-bias claim now reads the restored "registered check confirms on Santander" clause against artifacts/results/regpop).
- LaTeX: no undefined references, 0 overfull hboxes in both builds; Table 1 was overfull by 120 pt in the first layout and was re-laid (settings as group rows, six columns).

## 6. Abstract length rule as applied

Opening S (105 words) with either mock's registered tail exceeds 250 even after PREREG_v6 6 (d)'s sentence moves to the Conclusion (C54 (2)); so opening M (82 words) is printed and S is kept as a comment inside the abstract (the abstract counters read the source, so a TeX conditional would double-count; a first attempt did). With M: 248 words under w0_leads_full, 315 under incomplete_full (see gate D3). The abstract's registered slot order is unchanged.

## 7. TODO-H list (free text not finished; visible placeholders only in the fx slots)

1. Section 3 (172): per-draw sign counts of the ranking consequence (25 of 25 Santander LightGBM; 5 of 5 XGBoost; the Instacart draw range) need macros from the PREREG_v2 draw file before they print as numbers; the text states the fact in words.
2. Section 5 (236): the T = 300/600 rare-tercile recall gaps (0.040, 0.027) need macros; the text says "a gap above the factorial's margin remains".
3. Table 1 (235): W's calibrated rare@7 cells print "--" until make_tables.py exports them; the XGBoost rows stay in the supplement; the plan's "slippage share 1 - r" prints as the realized share r (no 1 - r macro), and the per-setting median ln w_j is replaced by the ln w_j range in the caption.
4. Limitations (283): the registered C58 (4) accompaniment carries "0.041" as filed; a macro (nStartTwinCalFiveIc minus nStartTwinCalUncIc) should back it before the freeze.
5. Limitations (285): if C55 (6) is filed before the opening, insert ", and descriptively in every arm of the registered factorial (Supp. Table S-F)" into the U1 sentence.
6. Table 2: replace the stand-in matrix by C55 (1)'s numeric category table once its writer exists (marks, per-cell (k), median ln w_j column, W/W0/N kept marks, the "W0 vs N0" row); the caption already says STAND-IN.
7. Fig. 1: keep design C only if it wins the reader test; otherwise flip `\FigOneDesignCfalse` (the fallback caption is written).
8. The Discussion variant mapping (which V-x prints for which printed start / keep-weight forms) must be written in the dated note before opening; `\HVariantNumber` is set by hand.

## 8. Outline items not realized, with reasons

- P1.4 (identities in the Introduction) reduced to one clause; the identities stay in Section 2 (page).
- Defence sentence 2's bracketed C55 (6) clause not printed (C55 (6) gated on the opening); defence sentences 1, 3, 4, 5 are in the text (1 in shortened form).
- P5.5: the stacker result and PREREG_v1 G1a left the body (page); the calibration interaction prints as a direction only (W item 8).
- P6.2's G3a / S6-16 sentence left the body (page); S8 keeps it.
- P7.4 (IR reading) cut (page); Related Work carries the IR citations.
- P9.2's measured spread ratios print as words plus a supplement pointer (no macro for the ratios; the SD/SE macros were printed in an earlier pass and cut for page).
- Related Work: Cao et al. 2019 (optional in the map) not added; the ten ranked citations plus Fithian and Hastie were added and cited.
- Section numbering: Sections 3 and 6 keep their registered numbers; Section 5 is the new home of PREREG_v3's "Section 4" quantification (C55 (9)).
- Page fit: not closed under either full-layout mock (section 3).

## 9. Files

- `C:/dev/oss-stage2/publications/ecir/main.tex` (skeleton), `C:/dev/oss-stage2/tex/bibliography/references.bib` (+11 entries: Caplin2025JET, Kini2021Overparameterized, Zhang2005EarlyStopping, Prentice1979CaseControl, Fithian2014LocalCaseControl, Rifkin2004OvA, Buhlmann2007Boosting, Drummond2000Splitting, Zadrozny2003CostWeighting, FerrariDacrema2019Progress, Manmatha2001ScoreDist).
- Scratch: `scratchpad/hprime_mocks/make_mocks.py`, `build_case.sh`, `measure.py`, `section_lines.py`, `words.py`; mocks `w0_leads_full/`, `incomplete_full/`; builds `build_w0_leads_full/`, `build_incomplete_full/` (main.pdf, main.aux, main.log).
