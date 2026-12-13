# Table 3 prototypes: a numeric main table in place of the verdict matrix (draft 13, 627d2d7)

Date: 2026-09-25/26. Scratch worktree `wt/` (branch `t3num-scratch` at 627d2d7). Nothing was committed or pushed, and C:/dev/oss-d13 and C:/dev/odds-shift-slippage were not edited. (Saved by the orchestrator from the prototype agent's final report; the agent could not write .md files.)

> **Every number in every table, figure and PNG here is a HYPOTHETICAL mock value.** None comes from a factorial result.

## 1. Recommendation
**V1, the numeric main table**:
- settings as rows;
- N, W and W0 at B*, the best mean in bold;
- ▼▽▲≈◇ marks against the twin;
- B60 marks;
- the kept columns.

V1 is the display accepted ECIR papers use: numbers, the best value in bold, and per-cell marks against a named reference with the key in the caption. It keeps every registered category in the body, needs no sign convention, costs 2–5 lines and fits all seven mocks with at least 4.3 lines to spare.

Two conditions apply first:
1. **C55 (1)** (a draft, not filed) must be reworded. It currently says the body's category table "is a word-coded matrix … The numeric table stays in Supp. Table S-F".
2. The caption must call the means *descriptive*. They are new, unregistered numbers; only the marks and the kept column are registered.

Runner-up: **V3**, the matrix plus the median d, if no C55 change is wanted. It costs 3–8 lines and keeps the display the author finds uninteresting.

## 2. Data and isolation
- **Inputs.** The only inputs are the d13 page-fit mocks, `C:/dev/capsel_run_2026-09-24/d13_2026-09-25/mocks/<case>/`: clean, mixed, w0_leads, incomplete, hybrid, v6_same and v6_diff. They are read through the worktree's `load_results` / `load_v6` / `collect` / `read_cell`, and every category is re-derived with `capsel_draws.categorize`.
- **Arm levels are constructed.** The mocks plant only per-draw differences; their arm-level scores come from a synthetic 12-label template. So the levels are built as:
  - twin(draw) = invented per-setting level + invented jitter;
  - arm(draw) = twin(draw) − planted d(draw);
  - N0 = W0 + the planted d of W0 against N0.

  Every printed mark is exactly the registered category of the mock. The levels mean nothing.
- **Sealed paths.** No sealed path was opened, listed or computed from, including `fx_display_real_partial`.
- **Analysis-day generator.** It must read `arms.N_cal` / `arms.W_cal` from the real JSONs and assert two things: that N_cal is identical across the W and W0 comparisons, and that N_cal − W_cal = `delta.point`.

## 3. Prototypes
All four sit at the Table 3 position, `\label{tab:factorial}`.

### V1, the numeric main table
Files: `patch_v1.py`, `tab_t3_v1_body.tex`. Set in \footnotesize with tabcolsep 2.0 pt.
- **Rows.** A "Santander" group (LightGBM, XGBoost), a rule, the five benchmarks, a rule, then "Instacart, one cell: no cap, 60 trees" with two rows: twin N (N, W, W0) and twin N0 (N0, W0).
- **Column blocks.**
  - MAP@7 at B*: N, W, W0.
  - Rare recall@7 at B*: N, W, W0.
  - B60: the W and W0 categories as mark pairs.
  - Kept: n−/n+ and √(n−/n+).
- **Cells.** Mean over draws with the sd as a subscript. Bold marks the highest mean of its block.
- **Marks.**
  - ▼ R1, ▽ R4, ▲ R2, ≈ R3, ◇ R5.
  - "inc." means fewer than three draws; "(k)" means k draws.
- **Figure 3.** Its boxes are relabelled with the same symbols (`fig_t3_map_sym.pdf`), its keep/drop column is dropped, and its caption reads "Marks as in Table 3".
- **B60.** Its categories are in the body. Its medians are in S-F. Arm-level B60 means are printed nowhere.

### V2, the hybrid
Files: `patch_v2.py`, `tab_t3_v2_body.tex`.
- V1's numbers, with R1…R5 as the superscript of each cell.
- This is the most literal reading of C46 (2), but visibly cluttered.

### V3, the minimal change
Files: `patch_v3.py`, `fig_t3_v3_verdicts.pdf`.
- The draft-13 matrix with the median d (twin − arm) under every word.
- Cells grow from 8.4 to 15.6 pt, and the figure from 5.43 to 7.72 cm.
- The caption gains one clause defining d and its sign.

### V4, numbered arm rows
Files: `patch_v4.py`, `tab_t3_v4_body.tex`.
- **Rows.** Twelve numbered rows that the text cites:
  - (1)–(4): N, W, W0 and N0 for MAP@7;
  - (5)–(8): the same four arms for rare recall;
  - (9)–(10): the W and W0 categories at B60;
  - (11)–(12): the kept arm.
- **Columns.** The eight settings.
- **Marks.** Against row 1 (rare recall: row 5).
- **Limits.**
  - Means only: with the sd the table was 56–64 pt too wide.
  - The row numbers assume the PREREG_v6 layout.

### V1f, a reserve measurement
V1 with Figure 3 moved to Supp. S8.

## 4. PNGs (hypothetical values), in `png/`
- **Table 3 crops, 200 dpi:** `crops/<v>_v6_same_table3.png` and `crops/<v>_v6_diff_table3.png` for v = d13, v1, v2, v3, v4, v1f. Also `crops/v1_incomplete_table3.png` and `crops/v4_incomplete_table3.png`.
- **Figure 3 crops:** `crops/<v>_v6_*_fig3.png`.
- **Full pages, 150 dpi:** `<v>/v6_same-p09.png`, `-p10.png` and `-p12.png`.
- **Draft 13 baseline:** `baseline/d13_v6_diff-09..12.png`.
- **PDFs:** `pdf/<variant>_<case>.pdf`, 42 builds.

## 5. Page fit
Each variant was built with `trackw_build.sh`, the same build as `fit_mocks_displays.py`. "Free" is the number of 12 pt lines left on page 12 below the body's last line. Raw data: `fit_results.jsonl`. For the prototypes, each cell gives the free lines and, in brackets, the change from draft 13.

| variant | clean | mixed | w0_leads | incomplete | hybrid | v6_same | v6_diff |
|---|---|---|---|---|---|---|---|
| d13 | 22.1 | 21.1 | 9.2 | 8.2 | 19.2 | 10.2 | 19.2 |
| V1 | 18.3 (−3.8) | 17.3 (−3.8) | 7.2 (−2.0) | 4.3 (−3.9) | 15.2 (−4.0) | 7.2 (−3.0) | 14.2 (−5.0) |
| V2 | as V1 | | | | | | |
| V3 | 18.3 | 17.3 | 6.2 | 3.3 | 14.2 | 4.2 | 11.2 |
| V4 | 17.2 | 16.2 | 5.3 | 2.3 | 14.2 | 4.2 | 11.2 |
| V1f | 31.8 | 30.8 | 22.2 | 18.2 | 30.8 | 23.2 | 27.1 |

- **Every build:**
  - has 16 pages;
  - ends the body on page 12;
  - has 0 overfull boxes and no undefined reference;
  - puts Table 3 on p. 9 and Figure 3 on p. 10.
- **Float heights on the v6 mocks:**
  - d13: 8.7 cm;
  - V1: 10.4 cm;
  - V2: 10.45 cm;
  - V3: 11.4 cm;
  - V4: 11.4 cm.

## 6. What had to move
Nothing.

The reserve is to move Figure 3 to Supp. S8. That buys +12.9 to +16.0 lines, measured on V1f. It is the only honest cut: moving B60 to S-F would take registered categories out of the body.

## 7. Cross-references and registered text
- **`\cref{tab:factorial}`.** Still true for V1, V2 and V4.
- **Figure 3 caption.**
  - V1/V4: "Marks as in Table 3".
  - V2: "Boxes: the categories of Table 3".
  - V3: unchanged.
- **S-F and S-H.** The references are unchanged. The captions now say "medians: Supp. Table S-F".
- **Registered documents:**
  1. **C55 (1)** must be reworded before filing. Proposed: "a numeric table of each arm's calibrated means at B* in which every registered category is printed as a mark keyed in the caption (R1 filled, R4 open …); the medians stay in Supp. Table S-F". V1's single ◇ drops R5's sign pattern (C45). Either the clause goes, or ◇ gets sign-specific variants. Figure 3 still shows the per-draw signs.
  2. **C46 (2)**, "the category table prints the code": V2 prints the codes. V1 and V4 print them through the caption key.
  3. **C49**, the kept column: V1–V3 comply. V4 has it as rows 11–12.
  4. **PREREG_v5/v6**, "the body's category table": all four variants comply.
  5. **No registered sentence in the caption:** kept. The bold leads are descriptive.

## 8. Survey conventions followed

| convention | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| numeric main table | yes | yes | partly | yes |
| bold best | yes | yes | no | yes |
| per-cell marks vs a named reference, key in caption | ▲▼ vs twin | codes | words | row numbers |
| ties marked | ≈ | R3 | ≈ fill | ≈ |
| mean with sd | yes | yes | no | means only |
| controls inside the table | N0 row | N0 row | N0 row | rows 4 and 8 |
| numbered rows | no | no | no | yes |
| caption length (words) | ~110 | ~110 | ~95 | ~125 |

## 9. Risks
1. **Bold looks like a win.** For R3 a W0 mean one unit higher is bolded alone while its mark says ≈. For R5 bold can go either way. The caption says "not a test".
2. **The sd over five overlapping draws understates replication variance.** It is the spread of each level, not of the paired difference, so reading overlaps can contradict R1. Mitigations: say in the caption that the categories come from the paired per-draw bootstrap; or print means only; or print the median d with its min–max.
3. **New unregistered numbers in the body.** Label them descriptive, and have the generator read them from the JSONs with the two asserts in section 2.
4. **R4 ▽ against R1 ▼ is subtle in greyscale print.**
5. **Instacart's cell sits under "B*" columns.** It is labelled "one cell: no cap, 60 trees".
6. **Widths are tight** (tabcolsep 2.0 / 1.5 / 1.4 pt). Real values with an extra digit could overflow.
7. **The FX placeholder** still reserves 5.4 cm. Match it to about 6.5 cm for V1.
8. **Direction.** V1, V2 and V4 print levels, so no sign convention is needed. V3 adds 36 signed numbers, and direction/sign is the most frequent misreading class so far (87 of 150).
9. **Tests.** `tests/test_factorial_display.py` pins the matrix form. V1 needs a table writer and relabelled GLYPH in `scripts/make_factorial_display.py`, with tests.

## 10. Files
- `make_t3_prototypes.py`: generator.
- `patch_v1..v4.py`, `patch_v1f.py`, `t3patch_common.py`: the variants, applied from `git show 627d2d7:publications/ecir/main.tex`; every replacement asserts count == 1.
- `diffs/`: each variant against draft 13.
- `fit_t3.py`: fit harness, results in `fit_results.jsonl`.
- `crop_t3.py`: makes the crops.
- `superseded/`: the first two rounds of measurements.

To re-run, in this folder with `wt/` present: `python make_t3_prototypes.py && python fit_t3.py d13 v1 v2 v3 v4 v1f && python crop_t3.py`.
