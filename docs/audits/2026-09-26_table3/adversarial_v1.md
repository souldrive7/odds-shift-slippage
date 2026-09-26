# Adversarial check of V1, the numeric Table 3 prototype (draft 13, 627d2d7)

Date: 2026-09-26. Read-only for the draft. Nothing was committed, pushed or edited in C:/dev/oss-d13, C:/dev/odds-shift-slippage or `wt/`.

> **Every number below is a HYPOTHETICAL mock value.** It comes from the d13 page-fit mocks, the registered `r5_signs` mock, or four new mocks built with the registered mock machinery. None comes from a factorial result.

No sealed path was opened:
- nothing under msc-thesis/experiments/*factorial*;
- not fx_results or fx_logs;
- nothing on G:/;
- no fx_display_real_partial folder.

Scripts and evidence are in `adversarial_v1_check/`:
- `check_v1_marks.py`, `scan_bold_sd.py`, `v1_on_r5signs.py`, `v1_edge_mocks.py`, `fit_worst.py`;
- the jsonl results;
- three PDFs.

## Verdict: ADOPT V1 AFTER FIXES

V1's marks are exact. It meets the kept-column rules (C49, C51 (4), PREREG_v6 6 (a) and (b)) better than d13 does: d13 prints keep/drop words, not C51 (4)'s W/W0/N.

But V1 as built fails four things:
- it **spills the body onto p. 13** in the realistic analysis-day layout, where d13 still fits;
- it drops the registered "(n = k)" on some cells;
- it prints one mark for three R5 forms;
- its bold and sd can contradict the marks.

The fixes are in section 6. If F1 cannot recover the space without moving Figure 3 out of the body, **KEEP D13**.

## 1. Claims in REPORT.md sections 5–7

| claim | status | evidence |
|---|---|---|
| §5 table (free lines, deltas) | **true** | Recomputed from all 42 rows of fit_results.jsonl: every value matches. My own harness (a copy of wt/publications plus the .bib, same trackw_build.sh) reproduces d13 w0_leads 9.2, d13 v6_same 10.2, V1 w0_leads 7.2 and V1 v6_same 7.2 exactly. |
| every build: 16 pages, body ends p. 12, 0 overfull, no undefined reference, T3 on p. 9, F3 on p. 10 | true, except one slip | For V1f, Figure 3's label is "none" because it moved. |
| float heights 8.7 / 10.4 / … cm | not reproduced, not load-bearing | A rough PyMuPDF measurement gives V1 10.15 cm, V2 10.23 cm and V4 11.13 cm on the v6 mocks. |
| "fits all seven mocks with at least 4.3 lines to spare"; §6 "nothing had to move" | **true for the seven mocks, false for the layout the analysis day will have** | See the note below the table. |
| V1f buys +12.9 to +16.0 lines | true | |
| `\cref{tab:factorial}` still true | true | Section 6's "every registered category: Table 3" holds: all W/W0 × B60/B* × both utilities, plus Instacart and N0, are printed (section 2). |
| Figure 3 caption "Marks as in Table 3"; S-F and S-H pointers | true | |
| §7.1 attributes the R5 sign pattern to C45 | imprecise | C45 governs sentences and predicates. The table requirement is C55 (1)'s draft "R5 by its sign pattern", which is unregistered and costs nothing to change. |
| §7.2 quotes C46 (2) as "the category table prints the code" | truncated | The registered text is "… prints the code **beside the sentence**". V1 prints neither in a cell, and nor does d13; C55 must cover it. |
| §7 misses two effects | — | (a) The supplement's rare-label draw figure (`fig_factorial_rare_ecir`) keeps d13's words (twin/weight/≈/mixed/few), so there would be two vocabularies for one set of categories. (b) C54 (4)'s "Supp. Table S-I, which has the category table's layout" becomes false. |
| §2 generator plan | **half right** | See section 5. |

**The page-fit gap.** The seven mocks never combine a long-text outcome with the PREREG_v5/v6 layout (bookmarks, Instacart W, the milder weight, N0). The analysis day will have that layout. I built two such mocks:
- **w0_leads_full:** w0_leads plus bookmarks, Instacart W, the milder weight all R1 so its verdicts differ, and N0 R2.
- **incomplete_full:** incomplete plus the same layout, with reduced draws.

| variant | w0_leads_full | incomplete_full |
|---|---|---|
| d13 | body ends p. 12, **2.2 free lines** | spills to p. 13 |
| V1 | **spills to p. 13** (the end of the Conclusion sentence and the Reproducibility line) | spills to p. 13 |
| V1f | 12.3 free lines | 5.2 free lines |

d13's own spill on incomplete_full is a gap in the d13 mock set, not V1's fault.

## 2. Do V1's marks equal the registered categories?

**Method.** An independent script:
1. reads the mock JSONs directly, not through make_factorial_display;
2. recomputes every category with `capsel_draws.categorize`;
3. applies C49's rule on its own;
4. parses `gen/<case>/tab_t3_v1_body.tex`.

**Result: 449 checks over all seven mocks, 0 mismatches.** The checks cover:
- B* marks;
- B60 pairs;
- the kept and √ kept columns;
- the Instacart "twin N" row;
- the N0 row and its en dashes;
- the merged "fewer than three draws" rows.

Spot cells, with category and V1's mark:

| mock | cell | category | V1 prints |
|---|---|---|---|
| v6_diff | Santander LightGBM W, B*, MAP | R1 | ▼ |
| v6_diff | Santander LightGBM W0, B*, MAP | R3 | ≈ |
| v6_diff | corel5k W0, B*, MAP | R5, mixed signs | ◇ |
| v6_diff | corel5k √ kept | W0h R2/R3 | N/W0 |
| v6_diff | bookmarks W0, B60 | R3/R3 | ≈/≈ |
| v6_diff | Instacart W | R1 | ▼ |
| v6_diff | Instacart W0 | R2 | ▲ |
| v6_diff | Instacart kept | | N/W0 |
| v6_diff | N0 row, W0 vs N0 | R1/R1 | ▼/▼, kept and B60 "–" |
| incomplete | bibtex(4) W, B* | R4, both utilities | ▽ |
| incomplete | bibtex W0, B* | R1 | ▼ |
| incomplete | corel5k W0 | R3 | ≈ |
| incomplete | corel16k (2 draws) and enron (no file) | incomplete | merged row, kept "?/?" |
| incomplete | Instacart(3) W0 | R1 | ▼, kept "–/N" |

**"Fewer than three draws": correct.**

**R5's sign pattern (C45 forms): not exercised by the seven mocks.** All 59 of their R5 cells have mixed signs. On the registered `r5_signs` mock, V1 prints ◇ for:
- R5+: Santander LightGBM W0 MAP; bibtex;
- R5−: XGBoost W0 MAP; Instacart W0 MAP;
- mixed signs.

The cause is that `sym()` keys on `Cell.code`, not `wording()`.

**"(k)": wrong in two ways.** These are demonstrated on edge mocks built from v6_diff.
- *Reduced cell.* V1 prints one row-level "(k)", the minimum n over all the setting's non-incomplete cells, including B60 and the unprinted same_config cells. With W0 at B* short of draw h4 while W keeps five draws, the whole row reads "LightGBM(4)". The registered rule is "(n = k)" per comparison (PREREG_v4 §5, categorize).
- *N0 row.* It never gets a "(k)". With W0 vs N0 analysed in 4 draws, the registered clause reads "…trailed a twin also started at that prior in every draw (n = 4)", but V1 prints a bare "twin N0". It also prints W0's mean twice, .275 and .274, from different draw sets.

**Instacart N0 row (C54): marks correct, layout risky.** The same W0 value appears with ▲ in the "twin N" row and ▼ in the "twin N0" row (v6_diff). That is the "led … trailed" contradiction C54 (1) removed from the prose.

**Prototype robustness.** The prototype crashes (`KeyError: 3` in `rows_numeric`) when N0's draws are not a subset of Instacart W0's. It must not be reused on the analysis day.

## 3. Registered print rules

| rule (quoted) | V1 | minimal change | cost |
|---|---|---|---|
| PREREG_v4 §5: categorize, "'(n = k)' below five draws, incomplete below three"; PREREG_v6 6 (b): "{p} … with '(n = k)'" | incomplete: complies. (n = k): **violated** (row-level; missing on the N0 row) | Code fix: a per-cell "(k)" in the mark superscript, from the printed cell's `Cell.n`, including the N0 row. Caption: "(k) after a mark: k draws". | None (bug fix; width must be measured) |
| C45: "R1 and R4 … the category code separates them in the table and the figure" | ▼/▽ with the caption key | Keep the key. C55 (1) says "a mark the caption maps to its code". | None |
| C46 (2): "the category table prints the code beside the sentence" | Not met (d13 does not meet it either) | The reworded C55 (1) names C46 (2) as the clause it replaces. The sentences are in Supp. S8. | Free (C55 is not filed) |
| C49 (1): "printed as a 'kept' column of the category table"; C51 (4): "the kept column prints 'W' or 'W0' … and 'N' for the twin"; C53 | Complies (verified) | Add to the caption: "√ column: W, W0 = Wh, W0h" (as S-H says). | None |
| PREREG_v6 6 (a): "a kept column for (a) … an en dash elsewhere"; 6 (b): "a row for W0 against N0, with an en dash in both kept columns" | Complies (verified) | In the N0 row, print W0's mark only, with the label "W0 vs N0" (no second W0 mean). | None |
| C54 (4): "Supp. Table S-I, which has the category table's layout" | **Becomes false** | C55 adds: "Supp. Table S-I keeps the settings × start × budget layout that C54 (4) calls the category table's layout." | One clause in C55; no registered rule reopened |
| C54 (1) (two twins misread as a contradiction) | The table reintroduces it | As in the PREREG_v6 row above. | None |
| PREREG_v4 §5 "No test across draws"; main text "There is no test across draws." | The sd and bold invite one | Drop the sd, or add to the caption: "sd: spread of each level over the draws; the marks come from the paired per-draw comparisons (Section 6), not from the means or sds". | None |
| PREREG_v4 §6 banned words; C45 "never the name" of R3 | Caption clean | The header says "rare recall@7"; print "rare-tercile recall@7" or define it. | None |
| C55 draft (1): "a word-coded matrix … R5 by its sign pattern … The numeric table stays in Supp. Table S-F" | **Contradicted** | Replace with the text below. | Free |

Proposed C55 (1):

> The body's category table prints every registered category of the primary comparisons (both utilities, B60 and B*, each start, Instacart's cell) and the arm the keep-weight rule keeps per start (C49, C51 (4), C53), and, when they are analysed, the milder weight's kept arm and W0 against N0. Each category is a mark that the caption maps to its code: R1 and R4 by different marks, one mark for R5, whose draws' signs Figure 3 and Supp. S8 show, and incomplete and each cell's "(n = k)" marked. This replaces C46 (2)'s "beside the sentence"; the sentences print in Supp. S8. Beside the marks it prints each arm's calibrated mean over the analysed draws at B* (Instacart: its cell). The means are descriptive and enter no rule. The median differences stay in Supp. Table S-F.

If R5 must keep its sign in the body, use sign-specific marks instead and re-measure the width.

## 4. Can bold and sd mislead? Yes.

**(a) Bold contradicts ≈.** Edge mock `cell_reduced`: v6_diff with Santander LightGBM's W0 at B* missing draw h4.
- V1 prints N **.612** in bold alone, and W0 .611≈ (R3, n = 4).
- The twin is averaged over 5 draws and W0 over 4, and rounding does the rest.

**(b) Bold is the only cue between opposite R5 forms.** Registered `r5_signs` mock:
- XGBoost W0 MAP **.608**◇ is bold alone against N .604 (R5−).
- Instacart W0 **.257**◇ is bold (R5−).
- Santander LightGBM W0 .608◇ is not bold (R5+).

**(c) The sd reads stronger than the mark.** Six rows show it:
- w0_leads, W at B*: Santander LightGBM .604▽(.004) against N .612(.002), and the same for XGBoost, corel5k, bibtex and corel16k;
- incomplete: bibtex(4), on both utilities.

The sds do not overlap, but the mark is the weaker R4: R1 failed because the smallest draw difference, .004, is inside the .005 margin.

**Why the seven PNGs look clean:**
- The constructed R3 differences average exactly 0.
- The invented jitter (sd ≈ .0016 on MAP) is shared by the twin and the arm.

On real data, two things change:
- R3 cells will have non-zero means, so bold alone next to ≈ will be common.
- Level sds over 50% draws can exceed the paired differences, so R1 can come with overlapping sds.

**How the caption handles it.** It says only "bold: the highest mean of its block, not a test", and nothing about the sd.

## 5. What the analysis-day generator must do

**Schema.** Checked in `factorial_analysis.compare_pairs`, lines 306–316. Each block sits at `result["per_draw"][draw][budget][arm][cmp]`, with budget "B60", "Bstar" or "fixed". It holds:
- `blk["arms"]` = {W_cal, N_cal, W_raw, N_raw}, each {map_at_k, rare_tercile_recall_at_k}; the rare value is None when there is no rare positive;
- `blk["delta_map"]`;
- `blk["delta_rare"]`, which is None when den = 0.

So "arms.N_cal / arms.W_cal" is right. "**delta.point**" is capsel_draws's schema (`table_body` reads `delta` and `map7`), and it does not exist in the factorial outputs.

Requirements:
1. **Reading.** Read cmp "own" only, over read_cell's draws.
2. **Assert, twin identity.** N_cal is identical across W's and W0's "own" comparison at each budget, and at Instacart's fixed cell.
3. **Assert, levels against deltas.** |(N_cal − W_cal) − delta_map.point| < 1e-12, and likewise for delta_rare. Use a tolerance, not equality. A rare level is None exactly when delta_rare is None.
4. **Assert, W0 in both Instacart files** (missing from the plan). W0's W_cal in `instacart_n0` equals W0's W_cal in `instacart` in every draw. In the N0 file, N_cal is N0.
5. **Assert, paired means.** The twin's mean is taken over exactly the arm's draws; otherwise refuse, or print it per comparison.
6. **Marks and "(k)".** Take marks from read_cell's `Cell` (keyed on `wording()` if the R5 forms stay), and a per-cell "(k)".
7. **Mocks.** `mock_result` plants only the delta blocks and leaves the template's arms in place. In v6_diff, Santander LightGBM h0 W has N_cal − W_cal = .0562 against a planted .020. So assert 3 fails on every existing mock. The mocks must plant W_cal = N_cal − point, or the tests and fit_mocks_displays break.
8. **Wiring:**
   - add the table to `render()`;
   - write the means and input hashes to factorial_display.json;
   - add tests replacing `test_verdict_matrix_*`;
   - add the file to the fit copy list;
   - use the same file name in main.tex;
   - make a gate fail on the 5.4 cm placeholder box, which otherwise prints silently.
9. **Figures.** Relabel GLYPH once for Figure 3 and the supplement's rare-label figure together.
10. **Do not reuse `make_t3_prototypes.rows_numeric`.** Its levels are constructed, and it crashes (section 2).

## 6. Fixes before adoption

- **F1 (blocking).** Page fit on the full layout. Trim V1 by at least 3 lines, measured on w0_leads_full, incomplete_full, v6_same and v6_diff. Levers:
  - a shorter caption;
  - no "Santander" / "Instacart, one cell" group rows;
  - the V4-style block name in the first column.

  **Recommended:** trim first, because V1f removes Figure 3, the only body display of per-draw signs. If the trim does not give at least 1 free line in every one of those mocks, KEEP D13.
- **F2.** Per-cell "(k)", including the N0 row (a registered rule).
- **F3.** Reword C55 (1) as in section 3, and add the C54 (4) clause. **Recommended** over sign-specific R5 marks: it costs no width and no registered text.
- **F4.** **Recommended:** drop the bold. It is the only element that can contradict a registered mark. Alternative: bold only where the mark is ▲, or the twin where both arms are ▼/▽.
- **F5.** **Recommended:** drop the sd (means only). This removes the across-draw-test reading and frees width for F2. Otherwise add the caption clause from section 3.
- **F6.** N0 row: the label "W0 vs N0", W0's mark only, and "N0" in the N column.
- **F7.** Caption fixes:
  - "at B* (Instacart: its one cell, uncapped, 60 trees)";
  - "√ column: Wh, W0h";
  - the header "rare-tercile recall@7".
- **F8.** The generator per section 5, with its tests and mocks.
- **F9.** Add w0_leads_full and incomplete_full to the fit mocks. d13 itself spills on incomplete_full.

**Why not V3.** On every v6 mock V3 costs more lines than V1 (4.2 and 11.2 free lines against V1's 7.2 and 14.2), so it spills too. It also adds 36 signed numbers, and direction/sign is the most frequent misreading class.

**Why not KEEP D13 outright.** V1's categories are exact, and its kept columns follow C51 (4)'s marks. Its defects are code bugs and unregistered text, except the page fit, which F1 decides.
