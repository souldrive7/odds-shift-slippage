# 12 Figure and table plan (H-prime)

Stage 1 deliverable (Fable 5.1, integrator), 2026-09-26. Internal. Nothing here was derived from a sealed result; result-dependent sentences are conditionals over S-A..S-E.

## Float set (four floats, 73-74 lines against 105.8 in draft 13)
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

### 8. Figure/table sequence (Fig./Table number; the one question it answers; caption-only reading: conclusion, condition, N, uncertainty; body or supplement; lines)

| Display | The one question it answers | Caption-only reading: conclusion / condition / N / uncertainty | Body or supplement | Lines |
|---|---|---|---|---|
| **Fig. 1** (top of p. 2): promise vs delivery, per label, with a worked label | Does a trained booster deliver the shift its class weight promises? | **Conclusion:** "From the default start the weighted ranker realizes only part of its promised shift under a cap and stores scores at exactly 1.0 without one; from its weighted prior it realizes most of it." **Condition:** Santander, LightGBM, w = n-/n+, released pairs of 60 trees; (a) cap c = 2 (validation-selected, no score at 1.0): x = ln w_j, y = realized shift (median over test rows of the arm's logit minus its same-configuration twin's), 1:1 line = promise kept, the drop to it = the label's class-weight slippage, dashed = 2Tηc; the rarest label is annotated as the worked example (promised 15.9 nat, reachable at most 12, realized {y}); W filled, W0 open; (b) uncapped: each label's share of test scores stored at 1.0 (W; W0 has none); (c) raw MAP@7 after subtracting ln w_j, with the twin's lead written in words for W and W0 at c = 2 and uncapped. **N:** 24 labels, 73,495 test rows, one full-data run per arm. **Uncertainty:** none drawn; points are labels (a spread, not uncertainty); "dated, not registered"; a pointer to Table 1's registered draws. All values opened (stored per-label values of the released pairs). Adopted only if it wins the pre-specified blind paired reader test against the current decomposition figure; fallback: the existing per-label realized-share-against-ln w_j figure at c = 2 with the step-budget line, with panel (b)'s content in the text. | body | 20 (art 12, caption 7, separation 1) |
| **Fig. 2** (Section 4): configuration map | Along the step budget and the start, where is the promise within reach? | **Conclusion:** "Every default-start configuration realizes less than Theorem 1(b) allows and more as the budget grows; every weighted-prior configuration realizes most of the promise." **Condition:** every released boosted configuration (LightGBM, XGBoost; Santander, Instacart; caps 0.3-5 and none); x = Tηc over the median ln w_j, y = median realized share (Fig. 1a's points divided by ln w_j); the frontier y <= 2x drawn instead of one threshold point; off-scale uncapped markers labelled in words; label counts printed; no claim resting on a 1 +/- 0.1 display band. **N:** one run per configuration; labels per setting. **Uncertainty:** bars = interquartile range over labels, a spread, not uncertainty; uncapped censored (18 of 24 Santander labels readable). | body | 17 |
| **Table 1** (Section 5): diagnosis -> consequence -> registered draws | What does slippage cost the list from each start, and what did the registered draws find? | **Conclusion:** "From its weighted prior the Santander weight stores no score at 1.0 and stays within the margin of its twin at the registered cap; from the default start it does not, and at that cap the twin led W in every registered draw; every Instacart model trails a repeat-purchase baseline." **Condition:** LightGBM, 60 trees, w = n-/n+; rows Santander W and W0 at c = 2 (Tηc = 6) and uncapped, Instacart W and W0 at c = 5 (Tηc = 15) and uncapped; columns: median ln w_j, slippage share (median 1 - r_j; readable labels marked), % at 1.0, twin minus arm on calibrated MAP@7 and rare-tercile recall@7 (deployment; + = twin ahead), registered draws (min-max and category: R1 for W, R3 for the W0 start control); reference row: repeat-purchase baseline (test-split rows, twin minus baseline). **N:** one full-data run per arm; five 90% draws. **Uncertainty:** registered draws as ranges; fixed-model intervals in Supp. One sign rule throughout; no metric-level slippage printed. | body | 17 |
| **Table 2** (Section 6): registered category table | Per setting, start, budget and utility, which registered category, and which arm does the keep-weight rule keep? | **Descriptive lead (outcome-neutral; fills sealed):** "The registered factorial: each weighted arm's category against its own-tuned twin, and the arm the keep-weight rule keeps." **Condition:** calibrated means over five 50% draws at B* (Instacart: its one cell, uncapped, 60 trees), descriptive; marks per cell: filled down-triangle R1 and open down-triangle R4 (twin ahead), up-triangle R2 (arm ahead), approx R3 (within the margin), diamond R5 with its sign pattern (mixed; the twin ahead in every draw within the margin at the median; the arm ahead likewise), (k) = draws analysed; B60 marks; kept columns W/W0/N for n-/n+ and for the milder weight; a row "W0 vs N0" with en dashes in both kept columns; a median ln w_j column (data, not a result); no bold, no SD. **N:** five draws per cell. **Uncertainty:** categories encode per-draw intervals; standard errors in Supp. S-I; per-draw intervals in the supplement's forest plots. | body | 19 |
| Supp. per-draw forest plots (MAP@7, rare-tercile recall@7) | Per draw, how large is each difference against the margin? | as in the current per-draw figure; referenced from Section 6 | supplement | 0 |
| Supp. Table S-P (plan ledger) | When was each plan filed, and what had been seen? | replaces the in-body registration table; Section 9's fixed wording points to it | supplement | 0 |
| Supp. per-label slippage strips, XGBoost mirror of Fig. 1, Instacart R-POP probe, G3a, normalization comparison | the details behind Sections 3-5 | - | supplement | 0 |

Page-2 worked example: included, as Fig. 1 itself. The annotated rarest label in panel (a) is the worked example; the caption defines every term, uses no registration code and carries no sealed value, so the figure can sit on p. 2 without the forward-definition problem of a code-heavy page-2 display.


---

## Display study (W1-11): the sections H-prime relies on (verbatim)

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
