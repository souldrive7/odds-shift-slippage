# FIGURES: display plan for the redesigned paper (Stage 1, agent W1-11 "Figure/Table Architect")

Written 2026-09-26 for `12_FIGURE_TABLE_PLAN.md`. **No sealed content was exposed while this report was prepared; no
incident file was written.** Every mock in this folder carries the stamp "MOCK, synthetic" and was drawn from seeded
random numbers (`make_mocks.py`, `mock_floats.tex`); no result file was read to draw them. Values quoted in the text
below come only from OPENED files (draft 13 text, canonical JSON of PREREG_v1/v2 and dated runs, the PREREG_v2
`run1_*.json`) and are quoted only to say where a cell's fill comes from.

Files in this folder:
- `make_mocks.py` -> `mock_fig1_C.png/.pdf` (recommended Fig. 1), `mock_fig1_A.png`, `mock_fig1_B.png`, `mock_fig1_D.png`
- `mock_floats.tex` -> `mock_floats.pdf` (llncs, draft 13's float settings): the recommended Fig. 1, the diagnostic
  table and the fixed category table, each on its own page with filler text so the float cost can be measured;
  crops `mock_float_p3.png` (Fig. 1), `mock_float_p5.png` (diagnostic table), `mock_float_p7.png` (category table)

Line counts: one body line = 12 pt (median line pitch of the d13 mock PDF, measured). "Float cost" = distance from
the top of the text block (116 pt) to the first body line after the float, in lines; it includes the caption and the
float separation.

---

## 0. Recommendations on one screen

1. **Fig. 1 -> design C, "promise vs delivery, per label"** (§2): (a) per-label promised shift ln w_j vs realized
   shift at the selected cap c = 2, default start (W) and weighted prior (W0), with the 1:1 line (promise kept), the
   drop to the line (= class-weight slippage, score level) and the 2Tηc ceiling of Theorem 1(b); (b) uncapped,
   per-label share of test scores stored at 1.0; (c) raw MAP@7 after subtracting ln w_j against the twin. Every
   value exists in opened canonical JSON (no training, no new metric; §2.1). Fallback: design D (current bars
   converted to a one-convention dot ladder with a W0 group, relabelled as ranking consequence).
   **Adopt only after a blind paired reader test against the current Fig. 1** (§2.6); two earlier replacements of
   Fig. 1 lost readers (2026-09-22_external_review_audit.md:66).
2. **d13 Table 1 -> a horizontally readable "diagnosis -> consequence -> registered draws" table** (§3.1): fillable
   now from opened data; carries PREREG_v2's categories (not governed by C55) and the Instacart repeat-purchase
   baseline as a reference row (§5). Mock cost 17.1 lines (d13 Table 1: 14.0).
3. **d13 Table 3 -> the V1 numeric category table with every adversarial fix** (per-cell (k), no sd, no bold,
   N0 row as "W0 vs N0", header "rare-tercile recall@7") **plus sign-specific R5 marks** (needed once Fig. 3 leaves the
   body) and a data-only "median ln w_j" column (§3.2). Mock cost 17.1 lines at \scriptsize (d13 Table 3: 27.2).
   C55 (1) (unfiled draft) must be reworded before filing; wording in §3.3.
4. **Fig. 2 (configuration map) KEEP with fixes; d13 Table 2 (ledger) and Fig. 3 (forest) MOVE_TO_SUPPLEMENT.**
5. **Float set: 4 floats, ~67-74 lines, against d13's 6 floats and 105.8 lines** (measured on `main_v6same.pdf`);
   frees roughly 32-39 lines, which is what the full-layout mocks need (d13 has 2.2 free lines on w0_leads_full and
   spills on incomplete_full: FABLE_BRIEF.md:249-252). Every estimate must be re-measured on the full-layout mocks.
6. **The structural gap the displays cannot hide:** the central phenomenon (score-level slippage) is measured only in
   dated single full-data runs (T3). No registered analysis computes it: `code/factorial_analysis.py` has no
   slippage, realized-share or saturation quantity (grep over its 1,107 lines finds none). The factorial stores
   predictions at every checkpoint (PREREG_v4_factorial.md:45-46; code/mulan_factorial.py:49, 538), so a descriptive
   diagnostic could be computed after opening without training. It would be registered only if filed before any
   opening. That is an author decision (§3.4), not a display decision.

---

## 1. Audit of the six current displays (draft 13, `C:/dev/oss-d13/publications/ecir/main.tex`)

Caption self-containment: **C** conclusion, **Cd** condition (data, learner, protocol), **N** size (labels, rows,
runs/draws), **U** uncertainty. Lines: float cost measured on `d13_2026-09-25/main_v6same.pdf` (pages 5-10).

| display | question it answers | what readers misread (source) | C / Cd / N / U | lines | verdict |
|---|---|---|---|---|---|
| **Fig. 1** decomposition bars, Santander uncapped (main.tex:121-126, caption :124) | How much of the default-start uncapped weighted ranker's MAP@7 loss does the promised shift predict, and what do the inverse and calibration return? | Liked: "excellent" (panel_2026-09-25/X_R1.md:36), "effective" (X_R4.md:37), "good" (panel2/A_R1.md:39). Misread: its labels drew 43 of 150 "read twice" reports, the most of any display (2026-09-21_assessment_and_prepared_revision.md:160); "raw ... (o calibrated twin)" read as the bar value (2026-09-20_review_rounds.md:89); two bar conventions on one axis, unexplained popularity tick, markers on bar ends, a three-claim bold lead (2026-09-21_...:240-242); single-run headline (panel2/D_R1.md:33); 16.6% at 1.0 read as a float32 storage artifact (panel2/A_R1.md:17). New problem: its "slippage" bar is metric-level, which the redesign's score-level definition forbids (EVIDENCE_PACK.md A3). | C yes / Cd yes / N partial (24 labels in the art; six draws for one quantity) / U partial (six-draw range for slippage only) | 18.1 | **REDESIGN** (§2) |
| **Table 1** start x cap (main.tex:132-153, caption :133) | Does the start (W vs W0) change saturation, slippage and the calibrated gap, uncapped and at the selected cap? | Sign and protocol re-derivation: capped slippage -0.153 beside gap +0.0156 (X_R1.md:35, :75); "first read the weighted arm as ahead" (panel2/A_R1.md:85); mapping numbers to columns (panel2/A_R2.md:45); rows drew 30 of 150 "read twice" reports (2026-09-21_...:160); row labels carrying the sign preferred (XY_compare.md:59; panel2/PQ2_compare.md:171-174). Mixes a logit-level reading and a metric-level slippage under two protocols (caption :133 "so the two can disagree"). | C no / Cd yes / N no / U no | 14.0 | **REDESIGN** into the diagnostic table (§3.1) |
| **Fig. 2** configuration map (main.tex:170-175, caption :173) | At what step budget, and from which start, does a booster realize its promised shift? | "the most informative display" (panel2/A_R3.md:24); moved the significance item 3 of 3 in its 09-22 test (memory ecir27-new-displays). Misread: the no-cap panel's -6.9/-4.5 taken for a plotting error (panel2/D_R1.md:55); "the four Santander ones" referent (panel2/A_R2.md:46); crowded, legend in the data area (X_R1.md:36; X_R4.md:37; panel2/A_R1.md:39); a restore request for the "promise kept 1 +/- 0.1" band (panel4/SUMMARY.md, restore list). | C yes / Cd yes / N partial (no label counts) / U yes as a statement ("a spread, not uncertainty") | 17.3 | **KEEP, fix** (§6) |
| **Table 2** registration ledger (main.tex:204-222, caption :205) | When was each plan filed, what did it fix, what had been seen? | Credited for transparency (X_R4.md:15; X_R1.md:18) but read as "an internal log" (X_R1.md:34); five plans in ten days invite adaptive-planning doubts (XY_compare.md:52; X_R4.md:22; panel2/PQ2_compare.md:120). | C no / Cd yes / N n.a. / U n.a. | 14.3 | **MOVE_TO_SUPPLEMENT** (merge into Supp. Table S-P); keep one ledger sentence in §6 and the Limitations "Registration" paragraph (main.tex:271) |
| **Table 3** word-coded verdict matrix (main.tex:228-233, caption :229) | Per setting x start x budget x utility, which registered category, and which arm does the keep-weight rule keep? | "almost all R1/R1, little information without effect sizes" (XY_compare.md:58); kept/mild columns unclear (panel2/A_R3.md:48; panel2/D_R1.md:54); "kept" vs the Instacart row (XY_compare.md:116); black "drop" on a ≈ row looks like a loss, no magnitudes, the N0 row read as a contradiction, legend entries that never occur, corel5k note vs cells (2026-09-26_table3/blind_r1_answer.txt:43, :46-49, :65, :82); "mixed" vs "≈" alike (blind_r2_answer.txt:97); placed on p. 2 before its terms were defined it lost (panel4/SUMMARY.md). | C no / Cd yes / N yes (five draws; k by key) / U indirect (categories encode intervals; SEs in S-I) | 27.2 | **REDESIGN** as V1 with fixes (§3.2) |
| **Fig. 3** per-draw forest (main.tex:237-249, caption :241) | Per draw, how large is the MAP@7 difference and its interval against the margin? | Labels "close to unreadable" at print size, and it duplicates Table 3 (X_R1.md:36; X_R4.md:37); overlaid "twin" boxes read as outlier flags (blind_r2_answer.txt:103); 95% intervals drawn while R3 uses 90% (blind_r1_answer.txt:50); needs several passes (panel2/A_R2.md:11, :26). The only body display of R5's per-draw signs (adversarial_v1.md:192). | C partial (a reading rule, not a finding) / Cd yes / N yes / U yes (95% paired cluster bootstrap) | 14.9 | **MOVE_TO_SUPPLEMENT** (with the rare-label draws, `fig_factorial_rare_ecir`), and carry R5's sign in the category table (§3.2) |

Total, d13: 105.8 lines, about 2.25 pages of 47 lines.

---

## 2. Fig. 1 as an existence proof of class-weight slippage

### 2.1 What data exist (all opened; nothing below needs training)

| quantity | source (opened) | per label? | tier |
|---|---|---|---|
| promised shift ln w_j, Santander 24 labels | `artifacts/results/canonical/santander_ladder.json` S_lgbm_spw.prior_match_shift_label_free.ln_w; capsweep `ln_w_per_label` | yes | data, not a result |
| median ln w_j per setting | `publications/shared/figures/fig_configmap_ecir.json` markers[].median_ln_w (Santander, Instacart) | - | data |
| realized share r_j of W and W0, LightGBM and XGBoost, c = 2 and uncapped | `canonical/capsel_extra.json` start_control_full.{lgbm_c2_released_pair, lgbm_uncapped_released_pair, xgb_c2, xgb_uncapped}.realized_share.{W,W0}.ratio_per_label | yes (24) | T3 |
| realized share of W at c = 0.3, 0.7, 1, 2, 5 (LightGBM), 0.3, 1, 5 (XGBoost), 0.3, 1, 5 (Instacart) | `canonical/twin_realized_shift.json` points[] | Santander yes; **Instacart median and quartiles only** | T3 |
| uncapped W realized share | `canonical/twin_realized_shift_uncapped.json` | Santander yes (18 of 24 labels readable); Instacart no | T3 |
| per-label share of test scores at exactly 1.0, uncapped W | `canonical/{santander,instacart}_ladder.json` S_lgbm_spw.saturation.frac_exact_1_per_label | yes (24; 4,000) | T3 |
| saturation per arm (W, W0, N) | capsel_extra ... saturation_frac_exact_1 | overall | T3 |
| MAP@7 of twin, shifted twin, W, W0, W - ln w_j, W0 - ln w_j (all rows; te70) | capsel_extra ... decomposition.{all,te70} | - | T3 |
| calibrated MAP@7 and rare-tercile recall@7 of each arm and its twin (deployment, test-split) | capsel_extra ... N_minus_W{,0}.{deployment,test_split}.arms | - | T3 |
| six 90% draws of the uncapped metric decomposition | `canonical/santander_odds_share_draws.json` | - | T1 (PREREG_v1 P4, with the exception disclosed at main.tex:271) |
| per-draw metric-level decomposition at c = 0.3-5 (W; W0 at c = 2 only) | `C:/dev/capsel_run_2026-09-24/run1_santander_{lgbm,xgb}_draw_slippage.json` (`_meta.status`: "descriptive; not registered; the script was committed before T_a with no draw read") | - | T3 descriptive |
| per-label or score-level quantities on the PREREG_v2 draws | **not computed**; the arrays are hashed in the run1 files' `inputs` | - | would need re-aggregation of stored predictions (no training), author approval and a dated note first |
| any score-level quantity of the factorial arms | **not computed** by code/factorial_analysis.py; predictions stored per checkpoint | - | sealed; re-aggregation only after opening |

Consequence for Fig. 1: every design below can be drawn from opened JSON by arithmetic on stored values (for example,
realized shift_j = r_j x ln w_j, which is by definition the median arm-minus-twin logit shift over interior cells,
make_fig_configmap.py:8-9). Nothing needs sealed results, so Fig. 1 can be final before any opening. Per-label
Instacart values are the one exception: they need re-aggregation of stored predictions.

### 2.2 Design A: per-label promise vs realized, two budget facets (`mock_fig1_A.png`)

- **Sketch.** Two panels sharing y. (a) c = 2, 60 trees; (b) no cap. x = promised shift ln w_j (nat); y = realized
  shift (nat, median over interior test rows); blue 1:1 line = promise kept; W filled ink dots with a thin drop to the
  line (the drop's length is the label's slippage); W0 open orange; (a) dashed horizontal at 2Tηc = 12 nat
  (Theorem 1(b), main.tex:164: with a shared start |D_j| <= 2Tηc). (b) labels with no readable cell as ▲ at the top
  edge; labels moved the wrong way beyond the axis as ▼ at the bottom edge, with counts written in the panel.
- **Shows:** promised (x), realized (y), slippage (drop), residual after the inverse (the same drop with its sign
  flipped, δ_j = D_j - ln w_j, main.tex:162), budget bound (dashed), saturation (▲ count). **Not shown:** the
  top-K consequence. Dataset, N and tier go in the caption.
- **Data:** opened (capsel_extra per-label W/W0 at c = 2 and uncapped; ladder ln_w). Santander only.
- **Caption draft (6 lines):** "**Per label, a trained booster's shift is not the one its class weight promises: from
  the default start it falls short of ln w_j, and without a cap its scores saturate; from its weighted prior the shift
  is nearly kept.** x: ln w_j; y: realized shift, the median over test rows of the arm's logit minus its twin's (the
  same learner without the weight); the drop to the line is the label's class-weight slippage. (a) Cap c = 2, 60 trees;
  dashed: 2Tηc, the most a default-start arm can move (Theorem 1(b)). (b) No cap; ▲ every test score stored at 1.0,
  ▼ moved the wrong way beyond the axis. Santander LightGBM, 24 labels, one full-data run per arm (dated, not
  registered)."
- **Height:** about 17 lines (art 1.6 in ≈ 10 lines, caption 6, separation 1).
- **Biggest misreading risk:** the off-scale markers of (b). Readers took the config map's off-scale -6.9/-4.5 for a
  plotting error (panel2/D_R1.md:55). Also, the uncapped realized shift is read over interior cells only, a biased
  subset once 16.6% of scores sit at 1.0.

### 2.3 Design B: per-label slippage distribution per configuration (`mock_fig1_B.png`)

- **Sketch.** One row per released configuration (LightGBM W at c = 0.3, 0.7, 1, 2, 5, none; W0 at c = 2, none;
  optionally the XGBoost rows). x = slippage as a share of the promise, 1 - r_j (0 = promise kept, 1 = no shift, above
  1 = the wrong way). Dots = labels (jittered strip); tick = median. Right margin: "+k at 1.0" for labels with no
  readable cell. Instacart: a box from the stored quartiles only.
- **Shows:** slippage per label and its dependence on budget and start (the budget series), saturation (counts).
  **Not shown:** the nat scale of the promise, the ranking consequence, the residual's label dependence.
- **Data:** opened for Santander (twin_realized_shift*.json, capsel_extra); Instacart per-label needs re-aggregation.
- **Caption draft (5 lines):** "**From the default start slippage is the rule and shrinks as the step budget grows;
  from the weighted prior it nearly vanishes.** One row per released LightGBM configuration (Santander, 24 labels;
  one full-data run each, dated, not registered); a dot is one label's class-weight slippage as a share of its
  promise, 1 - realized/ln w_j (0: promise kept; 1: no shift); tick: median. Right: labels whose every test score is
  stored at 1.0. XGBoost and Instacart: Supp."
- **Height:** about 20 lines (8-10 rows). It merges Fig. 1 and Fig. 2, so it saves one float (≈17 lines) **if** Fig. 2
  goes. That would drop the config map's x-axis (budget over median ln w_j with the Theorem 1(b) threshold), the only
  display that moved the significance item (memory ecir27-new-displays; 2026-09-22_external_review_audit.md:81).
- **Biggest misreading risk:** direction. "Share of the promise" runs from negative to above 1, so a reader must
  learn that left = good. Direction, sign and denominator account for 87 of 150 "read twice" reports
  (2026-09-21_...:160).

### 2.4 Design C (RECOMMENDED): promise vs delivery + consequence (`mock_fig1_C.png`, `mock_float_p3.png`)

```
 (a) cap c=2, 60 trees            (b) no cap                 (c) after subtracting ln w_j
 realized    /  line: promise     % of a label's test        W,  c=2:  twin ahead by ..   ●──○
 shift (nat)/   kept              scores at exactly 1.0      W0, c=2:  twin ahead by ..      ○●
   ---- 2Tηc --/------            ●   ●                      W,  no cap: twin ahead by ..●────────●
     ○ W0 hugs the line           ● ● ●  ●                   W0, no cap: ...                 ○●
     ● W drops below; drop        ○○○○○○○○ W0: no score      x: raw MAP@7   ● twin
       to the line = slippage        at 1.0
   x: promised shift ln w_j        x: ln w_j
```

- **Encodings.** W = filled ink dots; W0 = open orange circles (identity by fill as well as hue, greyscale-safe); twin
  = blue (panel c). The 1:1 line in blue = promise kept. Direct labels in the empty triangle above the line, no legend
  box (the 09-22 rule: "never put a figure's marker key in the caption", memory ecir27-scope-layer). Panel (c) writes
  the direction in words ("twin ahead by ..."), the device that raised clarity in the narrative layer
  (2026-09-21_...:162-166).
- **How each required element appears:**
  - promised shift: x of (a) and (b);
  - realized shift: y of (a);
  - slippage: the drop from a W point to the line, score level, in nat, per label;
  - residual after the inverse: the same drop with its sign flipped. Optional caption clause, which ties (a) to (c):
    "subtracting ln w_j restores the twin's order only if the drop is equal across labels (Theorem 1(a))";
  - top-K consequence: (c);
  - saturation: (b);
  - dataset, N (24 labels), run (one full-data run per arm) and tier ("dated, not registered"): caption;
  - the registered counterpart at the same cap: a caption pointer to the diagnostic table's registered-draws columns
    (PREREG_v2: R1 for W, R3 for W0 as the start control, main.tex:226).
- **Why c = 2 for the existence proof.** It is the validation-selected cap that PREREG_v2 registered; no score is
  stored at 1.0 there (capsel_extra saturation 0.0 for W, W0, N at c = 2). The shortfall in (a) therefore cannot be
  dismissed as saturation or a float32 artifact (the objection at panel2/A_R1.md:17). The uncapped saturation stays
  visible, but as the extreme case in (b). It is also where W0 exists for the same weight, cap and budget.
- **Data:** all opened. (a) capsel_extra lgbm_c2_released_pair realized_share W/W0 x santander_ladder ln_w (the pair
  make_fig_mechanism.py:33 already uses); (b) santander_ladder frac_exact_1_per_label (W), capsel_extra uncapped
  saturation (W0: 0.0 overall, so 0 for every label); (c) capsel_extra decomposition.all N_raw, inversion_W,
  inversion_W0 at c = 2 and uncapped.
- **Caption draft (6 lines at 9 pt, measured):** "**From the default start the weighted ranker realizes less than its
  promised shift on most labels; from its weighted prior it comes close.** (a) Per label, ln w_j against the realized
  shift, the median over test rows of the arm's logit minus its twin's (the same learner without the weight); the drop
  to the line is the label's class-weight slippage; dashed: 2Tηc, the most a default-start arm can move (Theorem
  1(b)). (b) Uncapped: each label's share of test scores stored at 1.0, where no shift can be read. (c) Raw MAP@7
  after subtracting ln w_j. Santander LightGBM, 24 labels, one full-data run per arm (dated, not registered)."
- **Height:** mock 19.1 lines with a 7-line caption (`mock_floats.pdf` p. 3). Target 17 lines with art 1.4 in and a
  6-line caption. "C-lite" drops (b) and widens (a): about 16 lines.
- **Biggest misreading risk:** readers may treat (a)'s realized shift as covering every row. It is a median over
  interior cells, which at c = 2 means all cells (nothing saturates), but uncapped only 18 of 24 labels are readable.
  Second risk: in (c) the raw scores may be read as the decision scale; the decision uses calibrated scores (Table 1).
  Mitigation: "raw" is printed on (c)'s axis; calibrated values appear only in the table.
- **Start wording:** the lead says "from the default start ... from its weighted prior". It describes the start and
  never says the start causes the result (COMMON_RULES.md:40).

### 2.5 Design D (FALLBACK): the decomposition kept, relabelled as a one-convention dot ladder (`mock_fig1_D.png`)

- **Sketch.** Rows = levels, one convention (a dot at a MAP@7 level; no floating bars): "twin (no weight)", "twin +
  ln w_j: what the promise predicts", "weighted arm as trained", "weighted arm - ln w_j (textbook inverse)", "both
  arms calibrated per label". Two dots per row: W (filled ink), W0 (open orange). Two arrows name the two drops:
  "ranking cost the promise predicts" and "further cost: ranking consequence of slippage". Calibrated twin as a blue
  tick.
- **Shows:** the metric-level identity (main.tex:106-109) with the new names. Slippage appears only through its ranking
  consequence. Adds W0 from capsel_extra lgbm_uncapped_released_pair.decomposition (W0_raw, inversion_W0).
- **Data:** opened (capsel_extra; santander_odds_share_draws for the six-draw range).
- **Caption draft (6 lines):** "**Uncapped, a default-start weighted ranker loses far more MAP@7 than its promised
  shift predicts; from its weighted prior it loses about what the promise predicts, and subtracting ln w_j returns it
  to its twin.** A dot is a MAP@7 level; the promise predicts the drop from the twin to the twin + ln w_j; the further
  drop is the ranking consequence of class-weight slippage. Santander LightGBM, 24 labels, all test rows, one
  full-data run per arm (dated, not registered; calibrated row: test-split protocol, each arm calibrated separately);
  over six 90% draws the promise predicts X-Y% of W's drop (registered)."
- **Height:** about 18 lines, the same as today.
- **Biggest misreading risk:** it keeps the display readers like but still does not show the central phenomenon at
  score level. A reviewer can say the paper defines slippage on scores and shows it only on a metric. The uncapped
  collapse also invites "a known pathology" (panel2/A_R1.md:20).

### 2.6 Reader-comparison test (run before adopting C; rule fixed before the run)

- **Materials.** Two one-page excerpts, identical except for Fig. 1 and its caption: X = the current Fig. 1
  (main.tex:121-126), Y = design C built from the opened values. The same 5-line glossary above both (twin, W, W0,
  promised shift, class-weight slippage at score level, ranking consequence) removes the definition confound.
- **Readers.** Six blind paired readers (two each of opus, sonnet, fable), order counterbalanced, on the calibrated
  form (memory assessment-calibration-not-severe), plus three independent readers per version for accuracy only.
- **Questions, answered from the figure and caption alone** (keyed answers written before the run):
  1. What does the weight promise for one label, and in what unit?
  2. At the selected cap, does the default-start arm realize its promise? On about how many of the 24 labels does it
     fall short by more than half?
  3. Where do you read class-weight slippage, and is it positive when the arm under-delivers?
  4. From the weighted prior, is the promise kept, and exactly?
  5. After subtracting ln w_j, which arm is closer to the twin in MAP@7, and by about how much?
  6. Without a cap, what happens to the default-start arm's scores?
  7. How many runs or draws stand behind a point? Is the spread uncertainty?
  8. Is this result registered?
  9. Does the figure say the start causes the difference? (Keyed answer: no, it describes a boundary condition.)
  10. Name the dataset, learner, cap and number of labels.
- **Measures.** Accuracy per question; "read twice" events classed as direction / sign / denominator / other; the
  preference and its strength; the form's clarity and significance items.
- **Decision rule.**
  - Adopt C if (i) at least 4 of 6 paired readers prefer it, (ii) its accuracy on Q2-Q5 is at least X's, and (iii) it
    produces no more direction/sign misreadings than X.
  - If (i) fails but (ii) and (iii) hold, test D against X.
  - If both fail, keep X with the relabel only: "slippage" -> "ranking consequence of slippage" on the bar, and the
    caption's bold lead cut to one claim.

---

## 3. The main diagnostic table and the registered category table

**Finding that shapes the design:** one table cannot carry both the diagnosis and every registered category at LNCS
width.
- The factorial's primary categories alone number 7 settings x 2 starts x 2 budgets x 2 utilities = 56, plus
  Instacart's cell (W, W0), the N0 row and the kept columns.
- One row per configuration would mean about 31 rows, 28 or more lines.
- Adding diagnostic columns to the V1 settings-as-rows layout exceeds 12.2 cm. The V1 prototype was already at
  tabcolsep 2.0 pt with the sd (2026-09-26_table3/REPORT.md:38).
- No registered analysis computes diagnostic columns for the factorial arms (§0 item 6).

Two tables therefore:
- the **diagnostic table** (d13 Table 1's slot), fully opened;
- the **category table** (d13 Table 3's slot), sealed fills, governed by C55 (1).

### 3.1 The diagnostic table (new Table 1): "diagnosis -> consequence -> registered draws"

```
                          | diagnosis (one full-data run)     | consequence (T3)   | registered draws (5 x 90%)
setting      arm cap(Tηc) | ln w_j  slippage  % at 1.0        | ΔMAP@7   Δrare@7   | ΔMAP@7 min–max   cat.
Santander    W   2 (6)    | med.    1−r med.  sat             | twin−arm (dep.)    | nCapselSlgbmMin–Max  R1
24 labels    W0  2 (6)    |                                   |                    | nCapselSlgbmWzero..  R3 (start control)
             W   none     |         (18/24 readable)^a        |                    |   –                   –
             W0  none     |                                   |                    |   –                   –
Instacart    W   5 (15)   |                                   |                    | nCapselIcMin–Max     R1
4,000 labels W0  5 (15)   |                                   |                    |   –                   –
             W   none     |         (3,493/4,000 readable)^a  |                    |   –                   –
             W0  none     |                                   |                    |   –                   –
             repeat-purchase baseline (no learner; test-split rows)   twin − baseline
```

Requested columns and how each maps:

| requested column | printed as | fill now (opened) or later |
|---|---|---|
| dataset / ranker | "setting" (Santander 24 labels; Instacart 4,000 labels); LightGBM in the caption; the XGBoost rows go to the supplement with one sentence (they mirror LightGBM: capsel_extra xgb_c2 / xgb_uncapped) | now |
| class weight | n-/n+ for every row (caption). The dated sqrt(r) full-data runs (C34, T3) go to the supplement | now |
| start rule | arm W (default start) / W0 (weighted prior) | now |
| step budget | "cap (Tηc)", e.g. "2 (6)", so the budget sits beside ln w_j in the same unit (nat), as Theorem 1 does | now |
| promised shift | median ln w_j over labels (fig_configmap_ecir.json median_ln_w) | now |
| realized share / score-level slippage | "slippage": the median over labels of 1 - r_j (= 1 - the stored ratio_median, exactly, because the map is monotone); footnote a for uncapped W (readable labels only; above 1 = moved the wrong way) | now: capsel_extra; instacart_start_control{,_c5}.json; twin_realized_shift_uncapped.json |
| saturation / ties | % of test scores stored at 1.0 (saturation_frac_exact_1); Instacart ties (at least K in every row) stay in the text (main.tex:128) | now |
| MAP@7 consequence | Δ = twin - arm, both calibrated under the deployment protocol, + = twin ahead (the d13 "gap" rows, main.tex:147, :150) | now: capsel_extra N_minus_W{,0}.deployment.delta |
| rare-label consequence | Δ rare-tercile recall@7, same protocol | now: capsel_extra ... arms.{N_cal,W_cal}.rare_tercile_recall7; Instacart start-control files |
| evidence status | column-group headers in words ("one full-data run, dated, not registered" / "registered draws"). Tier codes T1-T4 are not printed: they would add codes, and density is already a named weakness (FABLE_BRIEF.md:51, "53 codes and symbols") | now |
| registered category | PREREG_v2's R-codes: R1 for W on Santander LightGBM and Instacart; R3 for the Santander LightGBM W0 start control (main.tex:226) | now (T1; W0: T2) |
| matched-twin decision (kept arm) | **not in this table.** PREREG_v2 has categories but no keep-weight rule; the rule belongs to the factorial (C46 (5), C49), so the kept arm prints only in the category table | - |

- **Nothing in this table is sealed.** It is outcome-independent and can be final before any opening.
- **Width:** measured at \scriptsize with tabcolsep 2.4 pt, `mock_floats.pdf` p. 5, no overfull box after shortening
  the headers ("slip.", "% at 1").
- **Height:** mock 17.1 lines with a 6-line caption, against d13 Table 1's 14.0. The +3 lines buy the registered-draws
  columns and the baseline row. They also let the text drop the PREREG_v2 min-max enumeration
  (main.tex:226, about 3-4 lines).
- **Caption draft (6 lines):** "**From its weighted prior the weight keeps most of its promised shift and stores no
  score at 1.0; from the default start it does not, and at the registered cap the twin led W in every draw.**
  LightGBM, 60 trees, weight n-/n+; W: default start, W0: weighted prior. Diagnosis and consequence: one full-data run
  per arm (dated, not registered). Slippage: median over labels of 1 - (arm's logit shift over its twin)/ln w_j;
  0: promise kept. Δ: twin minus arm, both calibrated alike (deployment); +: twin ahead. Registered draws: five 90%
  training-row draws at the validation-selected cap, min-max and category (Section 6)."
- **Misreading risks and fixes:**
  - One sign convention throughout: every Δ is twin minus arm, and the table prints no metric-level slippage. The
    capped metric-level residual is negative although the score-level slippage is positive, and that clash was the
    main Table 1 misreading (X_R1.md:75; panel2/A_R1.md:85).
  - The rare-tercile margin is 0.02, about three Santander test positives (main.tex:235). The caption or Section 6
    must say so, or readers will over-read Δrare.
  - The rare-recall gaps of PREREG_v2 are registered secondaries (PREREG_v2:62-63; FABLE_BRIEF.md:212 records the
    paper's "not registered" label as an error), so they may join the registered-draws group once the correction
    deviation settles the label.

### 3.2 The category table (new Table 2; d13 Table 3's slot): V1 with every adversarial fix

Layout (mock `mock_floats.pdf` p. 7, `mock_float_p7.png`):

```
setting        ln w_j |  MAP@7, B*: N    W       W0        | rare-tercile recall@7, B*: N  W     W0      | B60: W    W0    | kept: n-/n+  √
Santander LGBM  (med) |       .xxx  .xxx▼   .xxx≈           |       .xx  .xx▼   .xx≈                     |  ▼/▼   ≈/≈      |  N/N   N/N
Santander XGB         |       .xxx  .xxx▼   .xxx≈(4)        |  ...                                       |                 |  N/N   –
corel5k ... bookmarks |       .xxx  .xxx▼   .xxx◇↓          |  ...                                       |  ▼/▼   ◇/◇      |  N/N   N/W0
Instacart cell        |       .xxx  .xxx▼   .xxx▲           |  ...                                       |   –     –       |  N/W0  –
  W0 vs N0            |  N0:  .xxx          ▼(4)            |  N0: .xx         ▼(4)                      |   –     –       |   –    –
```

Adversarial fixes folded in (adversarial_v1.md:185-203):

| fix | done in this spec |
|---|---|
| F1, page fit | Mock cost 17.1 lines against d13's 27.2 (no sd, no group rows, 9 rows, 7-line caption). To be re-measured with the real generator on w0_leads_full and incomplete_full (F9). Real setting names and group rules may add 2-4 lines. |
| F2, per-cell "(k)" | The subscript (k) sits on the printed cell, from that cell's Cell.n, including the N0 row (".604≈(4)") |
| F3, R5 signs | **Sign-specific marks**: ◇ mixed; ◇↓ the twin ahead in every draw, within the margin at the median (R5+); ◇↑ the arm ahead likewise (R5-). They match the generator's R5+/R5- wordings (scripts/make_factorial_display.py:204-205, 225-226) and C55's draft clause "R5 by its sign pattern" (C55_draft.md). Needed because Fig. 3, the only body display of the signs, leaves the body. Width cost about 4 pt per R5 cell; the mock fits. |
| F4, bold | None. Bold "without a test" is a listed pitfall (ecir_display_survey.md:333), and it contradicted the marks on the edge mocks (adversarial_v1.md:131-146) |
| F5, sd | None; the caption points to Supp. Table S-I (standard errors) and the supplement's per-draw figures |
| F6, N0 row | Label "W0 vs N0"; N0's mean in the N column; W0's mark only; en dashes in both kept columns (PREREG_v6_factorial.md:76-77) |
| F7, caption | "at B* (Instacart: its one cell, uncapped, 60 trees)"; "√: Wh, W0h"; header "rare-tercile recall@7" |
| F8, generator | Out of scope here. Note: the table writer must read `blk["arms"]` and `delta_map`/`delta_rare`, not `delta.point` (adversarial_v1.md:160-165) |
| corel5k note | Real fills will print ".00" for the corel5k rare cells, a fact of the opened benchmarks (main.tex:229). The caption note then duplicates the table and can go (saves about 1 caption line); keep it only if the levels are hidden |

- **Added column, "ln w_j" (median over labels per setting).** It is computed from label counts, not from a result, so
  it can be filled before opening. It gives each row the scale of the promise, which ties the table to Fig. 1 and the
  diagnostic table. The benchmarks' values need a computation from their label counts (data, not results): an
  operational-session task, not Stage 1's.
- **Caption draft (7 lines, measured):** "**The registered factorial: each weighted arm's category against its twin,
  and the arm the keep-weight rule keeps.** Calibrated means over five 50% training-row draws at B* (Instacart: its one
  cell, uncapped, 60 trees), descriptive. Marks (Section 6; margins 0.005 and 0.02): ▼ R1 and ▽ R4, the twin ahead;
  ▲ R2, the arm ahead; ≈ R3, within the margin; ◇ R5 (↓/↑: the twin/the arm ahead in every draw, within the margin at
  the median); (k): k draws. B60: the categories at 60 trees, MAP@7/rare. Kept, default/weighted-prior start: N the
  twin, W or W0 the weight (√: Wh, W0h). Per-draw differences and intervals: Supp. Fig. S-x; standard errors: Supp.
  Table S-I."
- **The bold lead is outcome-neutral on purpose.** The fills are sealed, and no registered sentence goes in a caption
  (2026-09-26_table3/REPORT.md:127). The finding goes in the text through the keep-weight sentence.

### 3.3 Registration obligations: C55 (1) and related clauses

- **C55 (1)** (C55_draft.md, unfiled) says the body's category table "is a word-coded matrix ... The numeric table
  stays in Supp. Table S-F". A numeric table contradicts it, so it must be reworded **before filing**. BOUNDARY.md §7
  requires C55 and the correction deviation to be registered before anyone opens a sealed result.
- **Proposed wording.** Take adversarial_v1.md:127 with two changes:
  1. Replace "one mark for R5, whose draws' signs Figure 3 and Supp. S8 show" by "R5 by its sign pattern (mixed, the
     twin ahead in every draw, the arm ahead in every draw)". This keeps the draft's own requirement.
  2. Add "and each setting's median ln w_j, which is not a result".
  Keep adversarial_v1.md's added clause for **C54 (4)** ("Supp. Table S-I keeps the settings x start x budget layout
  that C54 (4) calls the category table's layout"). Name **C46 (2)** ("beside the sentence") as replaced: the
  sentences print in Supp. S8.
- **If Fig. 3 moves to the supplement,** every reference to "Figure 3" in C55 and in main.tex:251 ("every MAP@7 draw:
  Figure 3") becomes "Supp. Fig. S-x". No registered rule requires the forest plot in the body; C45's "the category
  code separates them in the table and the figure" (deviations.md:81) is met by ▼/▽ in the table.
- **Clauses the category table already meets:** PREREG_v5's "PREREG_v4's six-setting categories are all printed,
  unchanged, in the category table" (PREREG_v5_factorial.md:54); PREREG_v6 6 (a) and (b) (PREREG_v6_factorial.md:72-77);
  C49 (1) and C51 (4)'s kept marks (deviations.md:85, :87).
- **The diagnostic table carries no factorial category,** so C55 does not govern it. It prints PREREG_v2's
  categories, which the text already prints (main.tex:226).

### 3.4 Optional, author decision: registered descriptive diagnostics for the factorial arms

- **Why.** Without it, the body links diagnosis (T3 full-data runs) to decision (T1 factorial) only across tiers and
  across configurations (60-tree released pairs against arms tuned on their own).
- **What.** Before any opening, file a dated clause, for example inside C55 or a new deviation: "for every factorial
  arm at its selected B60/B* checkpoint and each draw, the median over labels of the arm-minus-same-configuration-twin
  logit shift over ln w_j and the share of test scores at 1.0, computed by `code/twin_shift.py` from the stored
  predictions; descriptive; enters no rule; printed in Supp. Table S-F".
- **What exists for it.** The same-configuration twin is PREREG_v4's registered secondary comparison
  (PREREG_v4_factorial.md:73); the predictions are stored per checkpoint (PREREG_v4_factorial.md:45-46).
- **Costs and risks.** Code and tests on the mocks, author approval, and one more deviation in an already crowded log.
  Recommendation: decide it together with C55. If filed, print the values in the supplement, not in the body table:
  the width is not there.

---

## 4. Representative examples for the body, chosen by explanatory role

| role | example (why this one) | display | supplement |
|---|---|---|---|
| **Existence proof** | Santander LightGBM at c = 2, the registered cap with no saturated score (so the shortfall is not a storage artifact), with W0 for the same weight, cap and budget | Fig. 1 (a) and (c); diagnostic table rows 1-2 | per-label strips for every configuration (design B as Supp. Fig.); XGBoost mirror |
| **Budget series** | every released boosted configuration against Tηc / median ln w_j, with the Theorem 1(b) threshold | Fig. 2 (config map) | T = 300/600 at c = 2 (closes the MAP@7 gap, not the rare-recall gap; FABLE_BRIEF.md:219); calibrated W0 cap-invariant (FABLE_BRIEF.md:218); cap sweeps |
| **Same-start contrast** | Instacart W0 vs N0, the only registered one (PREREG_v6 (b)) | category table row "W0 vs N0" (sealed fill) | Santander full-data N0 vs W0 at c = 1, 2, 5 (T3; reading depends on the protocol, so check_claims blocks a body sentence: panel2/SUMMARY.md; printed at supplement_extra.tex:282 per v7_check/report.md:29) |
| **Ranking consequence** | MAP@7 after the textbook inverse (Fig. 1 c); calibrated MAP@7 and rare-tercile recall@7 gaps (diagnostic table); popularity of the inverse's lists (PREREG_v3, 1.7%, "a small effect", main.tex:253) | Fig. 1 (c); diagnostic table; one sentence | list-level rare-label exposure (kept out of the body until a registered per-draw test: memory ecir27-list-level-rare-labels) |
| **Counterexample / limit** | (i) The MLP pairs' near-zero slippage (main.tex:130): slippage is a booster start-and-budget phenomenon, not universal. (ii) Capped Santander: large score-level slippage, small calibrated gap. (iii) Instacart: every model trails a repeat-purchase baseline. | text; diagnostic table rows; baseline row (§5) | MLP tables |
| **External validity** | four MULAN benchmarks and bookmarks inside the registered factorial | category table rows | the 55 learner cells on 11 public benchmarks (exploratory; memory ecir27-scope-layer, 9 of 9 paired preference) as a Supp. figure plus one body sentence |

**To the supplement in full:**
- every cell: S-F medians, S-I standard errors, the √ weight's categories (PREREG_v6_factorial.md:72);
- every draw: the per-draw MAP@7 and rare-label forest plots (d13 Fig. 3 and `fig_factorial_rare_ecir`);
- every templated sentence: S8 (C55 (2));
- the registration ledger merged into S-P;
- the audit schematic, as the supplement's opening figure (memory ecir27-audit-schematic: clarity +1, significance
  flat, better outside the body).

---

## 5. Where to disclose the Instacart repeat-purchase baseline

Fact: the baseline scores 0.303 MAP@7 (numbers.tex:1659, `\nIptfBestMap`) on the test-split evaluation rows
(supplement_extra.tex:47-52). Draft 13 says it once in Section 5 (main.tex:197). Reviewers found it there and used it
against the paper (panel2/A_R1.md:59).

| option | lines | reviewer trust | registration constraints |
|---|---|---|---|
| **(A) a reference row in the diagnostic table** | about 1 table row (0.75 line) plus one Limitations clause (about 1 line) | highest: the number sits where the reader compares the arms | none. The diagnostic table holds only opened rows, so "above every arm in this table" holds in every outcome. The protocol must be named in the row ("test-split rows"), because the table's Δ uses the deployment protocol; print twin minus baseline on the test-split rows (both values stored) |
| (B) Results sentence + Limitations | about 3 lines | lowest salience; it reads as a concession | none, but a claim about the factorial's Instacart arms ("every model trails") cannot be asserted before opening; it must name the full-data models only |
| (C) caption of the category table + Limitations | 1-2 caption lines, and one extra caption line can cost up to 5.2 lines by moving the float (memory ecir27-scope-layer) | medium | **risky.** It sits beside sealed Instacart means, so "above every arm" depends on sealed values. It also places an unregistered comparator inside the C55 (1) table |

**Recommend (A) plus one Limitations clause** (main.tex:267, Scope): "On Instacart every model here trails a
repeat-purchase baseline (Table 1); the pairs test the keep-weight decision, not the best recommender." Then cut the
Section 5 sentence (main.tex:197) to save about 2 lines. This does not add a competing baseline: the number already
exists (EVIDENCE_PACK.md:30).

---

## 6. Float set and page budget

| # | float | content | d13 lines (measured) | proposal lines |
|---|---|---|---|---|
| Fig. 1 | existence proof (design C) | per-label promise vs delivery, c = 2; uncapped saturation; MAP@7 after the inverse | 18.1 | 17-19 (mock 19.1 with a 7-line caption) |
| Table 1 | diagnosis -> consequence -> registered draws | §3.1 | 14.0 | about 17 (mock 17.1) |
| Fig. 2 | configuration map (budget series), placed next to Theorem 1 (accepted in principle: 2026-09-22_external_review_audit.md:67) | fixes: off-scale no-cap markers labelled in words; legend out of the data area; label counts; "the four Santander ones" -> "both Santander learners at c = 2 and uncapped"; y label "realized share of the promise (1 = kept)", so it reads as Fig. 1 (a)'s points divided by ln w_j | 17.3 | 16-17 |
| Table 2 | registered category table (§3.2) | | 27.2 (d13 Table 3) | 17-21 (mock 17.1 at \scriptsize) |
| - | registration ledger | -> Supp. S-P | 14.3 | 0 (or 8-9 if kept as a three-row table) |
| - | per-draw forest | -> Supp. | 14.9 | 0 |
| | **total** | | **105.8 (6 floats)** | **67-74 (4 floats)**; 76-83 with a compressed ledger (5 floats) |

- **Saving and why it is needed.** The saving is 32-39 lines (4 floats) or 23-30 (5).
  - d13 has 2.2 free lines on the realistic w0_leads_full mock and spills to p. 13 on incomplete_full; V1 spills on
    both; moving Fig. 3 out gives 5.2-12.3 free lines (FABLE_BRIEF.md:249-252; adversarial_v1.md:50-54).
  - The redesign also needs text: the score-level definition, the examples of §4 and the baseline clause.
- **Caveats.**
  - My costs come from synthetic mocks at \scriptsize. The real category table (setting names, group rules) may cost
    2-4 more lines.
  - Page breaks move by up to eleven lines when a float changes page (2026-09-22_external_review_audit.md:67), and one
    caption line can move a float (memory ecir27-scope-layer).
  - **Measure draft 14 on w0_leads_full and incomplete_full** (adversarial_v1.md F9) before trusting any line figure
    here.
- **Is 4 floats too few?** The ECIR survey's median is 6 (range 3-8) and it recommends 5-6
  (ecir_display_survey.md:42, :323). Four is inside the range.
- **What the freed lines should buy.** Text first: definitions and the narrative layer, which was the one change that
  moved clarity (memory ecir27-narrative-layer).
- **A fifth float, if the fit test leaves at least 12 free lines:** test either the compressed ledger or a page-2
  teaser.
  - The best teaser candidate is Fig. 1 itself, moved to p. 2-3. Award papers answer early (4 of 6 have a page-2
    teaser: ecir_display_survey.md:55, :302), and its caption defines its own terms.
  - Do not put the category table early. On p. 2 it lost because its terms were not yet defined
    (panel4/SUMMARY.md).

---

## 7. Display style facts from the ECIR 2024-25 survey (19 papers) to follow

Correcting the brief's shorthand:
- **13 of 19 lead with a table** (ecir_display_survey.md:57).
- **Bold for the best value appears in 17 of the 18 papers that have tables** (:60).
- **Per-cell significance markers appear in 11 of 19** (:61).
- **Only 3 mark a tie explicitly** (:63-66).
- **No paper uses a verdict-coloured win/tie/loss table or a per-setting forest plot** (:75-78). That is one more
  reason to replace the word matrix and move the forest out.

Rules to follow:
1. **Main result as a numeric table with per-cell marks against a named reference** (the twin), key in the caption.
   The model is #6 DREQ's "▲/▼ ... compared to ⋆" (:151, :154, :303). Unlike the 17 of 18, **no bold**: here bold
   would be "bold without a test", a listed pitfall (:333), and it contradicted the registered marks
   (adversarial_v1.md:131-146). If the author wants bold, bold only the side the registered category favours.
2. **Mark ties** (≈ R3). Only 3 of 19 papers do, and it is what the strongest ones do (:304).
3. **Long, self-contained captions** (median 43 words, range 21-86; 13 of 19 at 30 or more: :72).
   - State the finding when it is outcome-independent: Fig. 1, Table 1, Fig. 2.
   - The sealed category table gets a descriptive lead instead.
4. **Reference line plus a reading rule** (:305): Fig. 1's "line: promise kept", "drop to the line = slippage";
   Fig. 2's band.
5. **Figure keys inside the figure as direct labels, never in the caption** (memory ecir27-scope-layer); table keys
   in the caption.
6. **Text of 7 pt or larger, greyscale-safe encodings** (:327). Identity is carried by fill (filled W, open W0) as
   well as hue. The palette check found the grey/blue pair below the normal-vision floor (dataviz validator), so grey
   is used only for reference lines, never as a series.
7. **One axis grammar across figures** (2026-09-22_external_review_audit.md:117):
   - Fig. 1 in nat per label;
   - Fig. 2 in share of the promise per configuration;
   - Fig. 2's caption names the relation ("Fig. 1 (a)'s points divided by ln w_j, median over labels").
8. **Do not repeat a layout across floats** (:326). That is the reason the forest, which duplicated Table 3, leaves.

---

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_02_boundary/BOUNDARY.md (in full, incl. the instruction block)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/EVIDENCE_PACK.md (Part A; Part B is "pending")
- C:/dev/oss-d13/publications/ecir/main.tex (1-282); supplement.tex and supplement_extra.tex (float labels by grep; supplement_extra.tex:44-56, 480-490)
- C:/dev/oss-d13/publications/shared/make_fig1.py (full); make_fig_mechanism.py (full); make_fig_configmap.py:1-80; make_fig_regime.py:1-40; figures/fig_configmap_ecir.json (markers); figures/numbers.tex (grep: nCapsel*Rare*, nIptfBestMap)
- C:/dev/oss-d13/scripts/make_factorial_display.py (grep: function list, GLYPH, R5+/R5- wordings, render outputs)
- Figures viewed: d13 figures/fig1a_decomposition_ecir.png, fig_configmap_ecir.png, fig2_mechanism_ecir.png, fig2_shift_vs_lnw_ecir.png
- C:/dev/capsel_run_2026-09-24/d13_2026-09-25/main_v6same.pdf (pages 5, 6, 7, 9, 10 rendered; float positions of pages 5-10 measured); main_v6diff.pdf (float positions only)
- C:/dev/capsel_run_2026-09-24/panel_2026-09-25/X_R1.md, X_R4.md, XY_compare.md (grep plus lines 100-140)
- C:/dev/capsel_run_2026-09-24/panel2_2026-09-25/SUMMARY.md, KEY, A_R1.md, A_R2.md, A_R3.md, D_R1.md, PQ1_compare.md, PQ2_compare.md (grep)
- C:/dev/capsel_run_2026-09-24/panel4_2026-09-25/SUMMARY.md, KEY
- C:/dev/capsel_run_2026-09-24/briefing_2026-09-26/figures.json
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_briefing/FABLE_BRIEF.md (sections 2-6, 11)
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_table3/REPORT.md, adversarial_v1.md, blind_reader_prompt.md, blind_KEY.txt, blind_r1_answer.txt, blind_r2_answer.txt, fit_results.jsonl (head); PNGs d13_v6_diff_table3.png, v1_v6_diff_table3.png, v3_v6_diff_table3.png, v4_v6_diff_table3.png
- C:/dev/capsel_run_2026-09-24/displays_2026-09-25/ecir_display_survey.md (full); forest_map_v6_same.png, verdicts_w0_leads.png
- C:/dev/odds-shift-slippage/docs/audits/2026-09-20_review_rounds.md:80-100; 2026-09-21_assessment_and_prepared_revision.md:70-100, 150-170, 205-250; 2026-09-22_external_review_audit.md:55-135
- Memory notes: ecir27-audit-schematic-2026-09-22.md, ecir27-new-displays-2026-09-22.md, ecir27-scope-layer-2026-09-22.md, odds-shift-slippage-toolchain.md
- Alternative figures (view only; mtimes 2026-09-22 and 2026-09-24 12:10 UTC, before the 22:00 UTC opening): scratchpad wt_b/.../fig0_audit_ecir.png, fig4_scope_ecir.png; C:/dev/ecir27-held/publications/shared/figures/fig_regime_ecir.png
- Opened results (schema and values): C:/dev/capsel_run_2026-09-24/run1_santander_lgbm_draw_slippage.json, run1_santander_xgb_draw_slippage.json; C:/dev/odds-shift-slippage/artifacts/results/canonical/{capsel_extra, twin_realized_shift, twin_realized_shift_uncapped, santander_ladder, instacart_ladder (keys), santander_capsweep (keys), instacart_start_control, instacart_start_control_c5, santander_odds_share_draws}.json
- C:/dev/odds-shift-slippage/prereg/: PREREG_v4_factorial.md:40-100; PREREG_v5_factorial.md:45-60; PREREG_v6_factorial.md (grep 63-100); deviations.md C45, C46, C49, C51, C54 (display clauses)
- C:/dev/capsel_run_2026-09-24/C55_draft.md (full); v7_check/report.md (grep "N0")
- C:/dev/odds-shift-slippage/code/factorial_analysis.py (grep for slippage/realized/saturation: none); code/mulan_factorial.py (grep for prediction storage)
- dataviz skill (palette validator run on the paper's three colours)

## Sources NOT read
- RUN/fx_results/, RUN/fx_display_real_partial/: NOT ACCESSED (forbidden; not listed)
- RUN/fx_logs/ (any file): NOT ACCESSED
- G:/.../transfer/eb_results/factorial/: NOT ACCESSED
- C:/dev/msc-thesis/experiments/** (any): NOT ACCESSED
- EB (workstation A): BLOCKED by rule
- briefing_2026-09-26/units_1-4.json, overview.json: NOT READ (not needed for displays)
- panel3_2026-09-25/ (reverse outlines), panel2 A/, D/, P1/, P2/, Q1/, Q2/ subfolders, panel4 per-version folders: NOT READ
- 2026-09-26_table3/make_t3_prototypes.py, patch_*.py, adversarial_v1_check/ scripts, png/ crops other than the four named: NOT READ
- displays_2026-09-25 mocks*/ and fit*/ folders, variant_*.pdf, other verdicts_*.png (clean, hybrid, incomplete, mixed, r5_signs, v6_diff, v6_same): NOT VIEWED (two representatives viewed)
- Drive ecir27_pdf/ (incl. FIGURE_BRIEFS_2026-09-22.md, regime_map_test.json): NOT ACCESSED
- make_tables.py (3,408 lines): NOT READ beyond the file list; Table 1's fill macros were taken from main.tex
- supplement.pdf: NOT VIEWED
- RECONCILED.md and the inventory folder: NOT READ (BOUNDARY.md's summary used for U1-U10)

## Forbidden areas
- No forbidden area was opened, listed, grepped, globbed, hashed or previewed. No sealed value reached this report.
- The canonical folder was listed and read. It is CONTENT_ALLOWED (BOUNDARY.md A3) and holds no factorial file.
- Near miss: the session's shared scratchpad already held other agents' files, whose names appeared in one `ls`. None
  was opened.
- The alternative figures in another session's scratchpad (BOUNDARY.md M11) were viewed only because the task names
  them (COMMON_RULES.md:28). I checked first that their mtimes predate the 2026-09-24 22:00 UTC opening.
- Nothing was run except: listing, schema and value reads of opened JSON, rendering pages of the mock PDFs, the
  synthetic mocks, and pdflatex on my own mock. No training, analysis, fill, aggregation or comparison of results.

## Confidence
Medium.
- High for the audit (every claim is cited) and for which data exist.
- Medium for the line budgets: synthetic mocks at \scriptsize, not yet measured on the full-layout mocks.
- Low for whether design C beats the current Fig. 1 with readers: no reader has seen it, and two earlier replacements
  lost.

## Biggest concern
The redesign makes score-level class-weight slippage the protagonist. Yet no registered analysis measures it: every
per-label, score-level number that Fig. 1 and the diagnostic table can print comes from dated single full-data runs.
The registered factorial measures only ranking consequences and decisions (code/factorial_analysis.py has no slippage,
realized-share or saturation quantity). A careful reviewer will notice that the phenomenon lives in T3 while the
registration apparatus governs something else, however well the displays separate the tiers. Two things narrow the
gap:
- register, before any opening, a descriptive diagnostic computed from the stored factorial predictions (§3.4);
- say plainly in the Fig. 1 and Table 1 captions that the diagnosis is dated and unregistered.

Both are author decisions, and the first must be filed with C55. A second, smaller risk is Fig. 1 itself. The current
bars are the paper's best-liked display, so design C must win a blind paired test (§2.6) before it replaces them.
