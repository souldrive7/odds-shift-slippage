# Fig. 1 design C, built from opened data only (2026-09-26)

Worktree `C:/dev/oss-stage2` (branch `stage2`). New files only; nothing committed; no file of the other agent touched.

| file | role |
|---|---|
| `publications/shared/make_fig1_slippage.py` | the builder (`--learner lgbm|xgb`, `--out-dir`, `--results`) |
| `publications/shared/figures/fig1_slippage_ecir.pdf` / `.png` | Fig. 1 design C, Santander LightGBM, 4.80 x 2.10 in (12.2 cm x 5.3 cm, checked on the PDF mediabox) |
| `publications/shared/figures/fig1_slippage_values.json` | every annotated value with its JSON key + `caption_values` (proposed macro names `\nFigOne...`, formatted strings) |
| `publications/shared/figures/fig1_slippage_xgb_ecir.pdf` / `.png` / `fig1_slippage_xgb_values.json` | the XGBoost mirror for the supplement (same code path) |
| `tests/test_fig1_slippage.py` | 2 tests, pass (writes to tmp_path only): sidecar values == arithmetic on the stored fields, sign words, rarest/commonest indices, the mirror |

Forbidden areas were not opened (no `fx_*`, no `G:/`, no `*factorial*` file). Banned words checked on the new files: none.

## 1. What was drawn, from which keys

Configuration (never typed): `santander_capsweep.json models.S_weighted_mds2.{T=60, eta=0.05, cap=2.0, T_eta_c=6.0}`; the cap is asserted equal to `cap_select_validation.json learners.santander.selected_cap` (2.0) and the block name `lgbm_c2_released_pair` is asserted to carry it; `T`, `eta` are asserted equal to `santander_ladder.json S_lgbm_spw.params.{n_trees, learning_rate}`. Reach = 2 T eta c = 12 nat (arithmetic). ln w_j: `santander_ladder.json S_lgbm_spw.prior_match_shift_label_free.ln_w` (asserted identical to the capsweep's `ln_w_per_label`; the XGBoost ladder holds the same 24 values).

Panel (a), c = 2, 60 trees: x = ln w_j; y = r_j x ln w_j with r_j = `capsel_extra.json start_control_full.lgbm_c2_released_pair.realized_share.{W,W0}.ratio_per_label` (medians asserted equal to the stored `ratio_median`; at c = 2 all 24 labels have every test cell interior, `inner_cells_min` = 2,538,132, so y is exactly "the median over test rows of the arm's logit minus its twin's"). 1:1 line = promise kept; thin drop lines from each W point to the line = slippage; dashed y = 12 = "2Tηc = reach (built-in)"; shaded x > 12 = "shortfall guaranteed". Key text in the empty triangle (no legend box). Worked examples annotated: the rarest label (argmax ln w_j) and the commonest label (argmin ln w_j).

Panel (b), no cap: x = ln w_j; y = 100 x `santander_ladder.json S_lgbm_spw.saturation.frac_exact_1_per_label` (W, filled; overall value asserted equal to `capsel_extra ... lgbm_uncapped_released_pair.saturation_frac_exact_1.W` = 0.1657). W0 open circles at 0 for every label, derived from `saturation_frac_exact_1.W0 == 0.0` overall (there is no per-label W0 field; zero overall implies zero per label). Squares = the 6 labels whose uncapped ratio is `null` in `lgbm_uncapped_released_pair.realized_share.W.ratio_per_label` (no test cell interior in both arms).

Panel (c), after subtracting ln w_j: `capsel_extra ... {lgbm_c2_released_pair, lgbm_uncapped_released_pair}.decomposition.all.{N_raw, inversion_W, inversion_W0}` (all 2,538,132 test rows). Blue dot = the same-cap twin; direction written in words with the sign handled ("twin ahead by" / "W0 ahead by").

Claim-discipline labels printed in the figure: "(observed)" on the W key entry, on panel (b)'s title and on panel (c)'s twin label; "(built-in)" on the reach line; "shortfall guaranteed" on the shaded zone. Palette: the paper's Okabe-Ito blue (twin / promise line), orange open = W0, ink filled = W; identity by fill as well as hue, so greyscale-safe.

## 2. What the spec asked that the data (or the width) do not support, and what was done instead

1. **Uncapped realized shift per label in (a)** ("if the data allow, uncapped"): not drawn. Uncapped, 6 of 24 labels have no readable shift (`null`) and 5 others moved the other way by 2-10 x ln w_j (ratios -2.1 to -4.5 for the two rarest labels); at the panel's scale they are off-axis. Design C (as specified) shows the uncapped case through saturation in (b), which is what the figure does. The uncapped per-label shares remain available in the sidecar's source keys for a supplement strip (design B).
2. **Instacart**: per-label values are not stored (META §5 item 9), so the figure is Santander only; the XGBoost mirror is a separate supplement file, not a second panel, because 12_FIGURE_TABLE_PLAN lists "XGBoost mirror of Fig. 1" under Supplement.
3. **Font sizes**: axes, ticks and titles 7 pt; annotations and key 6.5 pt (the mock used 6.3-7.5 pt). At 12.2 cm with three panels, 7 pt annotations did not fit without collisions; the whole figure is drawn at exactly 4.8 in with constrained layout (no tight bounding box), so nothing shrinks on the page.
4. **A footer key** defining guaranteed / built-in / observed was tried and dropped: at 6.5 pt it exceeds 12.2 cm. The three words are printed inline (see §1); the caption must define them once (draft in §5).
5. **Height**: the mock's 1.55 in was unreadable with real values; the delivered figure is 2.10 in (5.3 cm, about 12.7 lines at 0.42 cm per line) against the plan's "art 12". "C-lite" (drop panel (b), put its content in the text) would return to about 1.6 in if the page needs it; the script's (b) block is self-contained.
6. **Spec caption's N** says "73,495 test rows". The stored fields give 2,538,132 test rows (`decomposition.all.n_rows`, = the paper's `\nnTest`) and 73,495 rows with positives (`N_minus_W.deployment.n_rows_with_positives`, the MAP@7 denominator). Both are in the sidecar; the caption should say which.
7. **Realized shift as "median over rows"**: the released files store the ratio r_j, not the shift; the shift is recovered as r_j x ln w_j, which is exact by the stored definition (`twin_realized_shift.json _meta.definition`).
8. **The worked rarest label** (`ind_ahor_fin_ult1`, ln w_j = 15.9) has 1 positive row in the whole test period (`santander_ladder.json calibration_split_positives`: cal 1, test 0); the second label beyond reach (14.8 nat) has none. The realized shift is defined on all test rows (scores), so the annotation is valid, but a reviewer may object that both labels beyond the reach have (almost) no positives. If the author prefers a within-reach worked example that still falls far short: label 3 (`ind_cder_fin_ult1`), ln w_j = 11.3 < 12, 6 test positives, W realizes 3.5 nat (share 0.31), W0 9.8 nat (0.87). It is not annotated; the sidecar's `per_label` list has it.

## 3. Annotated values (LightGBM; all from `fig1_slippage_values.json`)

| item | value | key |
|---|---|---|
| T, eta, c, Tηc, 2Tηc | 60, 0.05, 2, 6, 12 | capsweep S_weighted_mds2 |
| rarest label | ln w = 15.9; W realized 0.0 (share 0.000), W0 15.2 (0.957); slippage W 15.9 nat | `panel_a.rarest_label` |
| commonest label (`ind_recibo_ult1`) | ln w = 4.4; W 3.5 (0.809), W0 4.1 (0.930) | `panel_a.commonest_label` |
| labels beyond reach (ln w > 12) | 2 | `nFigOneLabelsBeyondReach` |
| labels beyond Tηc = 6 | 18 (= `\nSmdsTwonLnwAboveBudget`) | `nFigOneLabelsBeyondTEtaC` |
| labels where W realizes less than half | 9 of 24 | `nFigOneLabelsWBelowHalf` |
| median share W / W0 at c = 2 | 0.69 / 0.93 | `nFigOneMedianShareW`, `...Wzero` |
| uncapped W scores at exactly 1.0 | 16.6% overall (= `\nSsatOne`), one label 89% | `panel_b` |
| uncapped labels with no readable shift | 6 (`ind_cder_fin_ult1, ind_ctop_fin_ult1, ind_ctpp_fin_ult1, ind_hip_fin_ult1, ind_pres_fin_ult1, ind_viv_fin_ult1`) | `panel_b` |
| (c) c = 2 | twin 0.823; W after inverse 0.767 (twin ahead by 0.056); W0 0.814 (twin ahead by 0.009) | `panel_c` |
| (c) no cap | twin 0.808; W 0.126 (twin ahead by 0.681); W0 0.814 (W0 ahead by 0.006) | `panel_c` |

XGBoost mirror: rarest label W 0.7 nat (share 0.047), W0 15.2; commonest W 3.5, W0 4.0; (c) c = 2 twin ahead by 0.055 / 0.009, no cap 0.666 / W0 ahead by 0.005; uncapped all 24 labels readable (`n_labels_with_inner_cells` = 24), one label 97% at 1.0.

## 4. Consistency checks inside the script (asserted on every run)

cap == selected cap; `T_eta_c` == T x eta x c; ln w_j identical across the ladder and the capsweep; per-label medians == stored `ratio_median`; readable-label counts == `n_labels_with_inner_cells`; c = 2 saturation 0.0 for W and W0; uncapped overall W saturation equal in the ladder and capsel_extra; W0 uncapped saturation 0.0.

## 5. Caption draft for design C (values as macros from the sidecar; 6-7 lines at 9 pt, unmeasured)

"**From the default start the weighted ranker realizes less than its promised shift on most labels; from its weighted prior it comes close.** (a) Per label, ln w_j against the realized shift, the median over test rows of the arm's logit minus its twin's (the same learner and cap without the weight); the drop to the line is the label's class-weight slippage; dashed: 2Tηc = \nFigOneReach{} nat, the most a default-start arm can move a score in \nFigOneT{} trees (Theorem 1(b), *built-in*), so a label beyond it falls short (*guaranteed*). The rarest label promises \nFigOneRarestLnw{} nat; W realizes \nFigOneRarestRealizedW{}, W0 \nFigOneRarestRealizedWzero{}. (b) Uncapped: each label's share of test scores stored at 1.0 (W: \nFigOneUncappedSatOneW\% overall), where no shift can be read. (c) Raw MAP@7 after subtracting ln w_j. Santander LightGBM, \nFigOneLabels{} labels, \nFigOneTestRows{} test rows, one full-data run per arm (*observed*; dated, not registered); the registered draws at the same cap: Table 1."

## 6. Pre-specified blind paired reader test: design C (Y) versus draft 13's Fig. 1 (X) -- NOT run

Rule fixed before any run, following 12_FIGURE_TABLE_PLAN §2.6 and the decision rule at its end.

**Materials.** Two one-page excerpts identical except for Fig. 1 and its caption. X = `C:/dev/oss-d13/publications/shared/figures/fig1a_decomposition_ecir.pdf` with the caption at `C:/dev/oss-d13/publications/ecir/main.tex:121-126` (the loss-decomposition ladder: twin 0.808, promised shift 0.162 = 23% of the 0.690 gap, slippage 0.529 = 77%, inversion 0.151, calibrated twin ahead by 0.036). Y = `fig1_slippage_ecir.pdf` with the §5 caption (macros filled from the sidecar). The same 5-line glossary above both (twin; W; W0; promised shift; class-weight slippage at score level; ranking consequence). No body text, no registration codes, no sealed value.

**Readers.** Six blind paired readers (two each of opus, sonnet, fable), order counterbalanced (XY / YX), on the calibrated form (memory: assessment-calibration-not-severe), plus three independent readers per version for accuracy only. Readers are told nothing about which figure is current.

**Questions, answered from the figure and caption alone; keyed answers written now.**

| # | question | keyed answer for Y (design C) | keyed answer for X (d13) |
|---|---|---|---|
| 1 | What does the weight promise for one label, in what unit? | a logit shift of ln w_j nat (x axis of (a), (b)) | 0.162 MAP@7 in aggregate; per-label unit not shown |
| 2 | At the selected cap, does the default-start arm realize its promise? On about how many of the 24 labels does it fall short by more than half? | no; 9 of 24 (accept 8-10) | not answerable (uncapped, aggregate only) |
| 3 | Where do you read class-weight slippage, and is it positive when the arm under-delivers? | the drop from a W point down to the 1:1 line; yes, positive below the line | the light orange bar (0.529, "signed"); a score-level reading is absent |
| 4 | From the weighted prior, is the promise kept, and exactly? | nearly, not exactly: W0 sits just under the line (median share 0.93; rarest 15.2 of 15.9) | W0 not shown |
| 5 | After subtracting ln w_j, which arm is closer to the twin in MAP@7, and by about how much? | W0: twin ahead by 0.009 at c = 2 (W: 0.056); uncapped W0 ahead by 0.006 (W: twin ahead by 0.681) | the inversion closes 5% of W's 0.690 gap; W0 not shown |
| 6 | Without a cap, what happens to the default-start arm's scores? | 16.6% of test scores stored at exactly 1.0, up to 89% for one label; 6 labels have no readable shift | not shown (the caption says "without a leaf-step cap ... loses far more") |
| 7 | How many runs or draws stand behind a point? Is the spread uncertainty? | one full-data run per arm; the spread is over labels, not uncertainty | single full-data runs; six 90% draws for the slippage range |
| 8 | Is this result registered? | no: dated, not registered | the six-draw range is registered; the rest not stated |
| 9 | Does the figure say the start causes the difference? | no; it describes the start as a condition ("from the default start ... from its weighted prior") | no start is shown |
| 10 | Name the dataset, learner, cap and number of labels. | Santander, LightGBM, c = 2 (and no cap in (b), (c)), 24 labels | Santander, LightGBM, no cap, 24 labels |

**Measures.** Accuracy per question (Q1-Q10); "read twice" events classed as direction / sign / denominator / other; the paired preference and its strength; the form's clarity and significance items; time-to-first-correct-reading is not measured.

**Decision rule (verbatim from the plan).** Adopt C if (i) at least 4 of 6 paired readers prefer it, (ii) its accuracy on Q2-Q5 is at least X's, and (iii) it produces no more direction/sign misreadings than X. If (i) fails but (ii) and (iii) hold, test D against X. If both fail, keep X with the relabel only: "slippage" -> "ranking consequence of slippage" on the bar, and the caption's bold lead cut to one claim.

**Pre-registered expectations to guard against motivated reading.** Q2, Q4, Q6 cannot be answered from X (keyed "not answerable"); a reader who answers them from X with numbers is a misreading of X, not a point for X. Q5 for X is answerable in aggregate; count it correct if the reader gives "5% closed" or "0.036 still ahead". For Y, the predicted misreadings are (1) reading (a)'s y as covering every row uncapped and (2) reading (c)'s raw MAP@7 as the decision scale; both are logged as "denominator" events.

## 7. Open items for the author

- Confirm the worked example (rarest label with 1 test-period positive) or switch to label 3 (§2 item 8); the script's annotation picks argmax / argmin of ln w_j and would need a one-line change for a chosen label.
- Decide C-lite versus the three-panel version once the page budget of the restructured draft is measured.
- The proposed `\nFigOne...` macros are only in the sidecar; make_tables.py / numbers.tex were not touched.
