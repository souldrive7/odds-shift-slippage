# Blind paired reader test of Figure 1: design C (Y) versus draft 13's figure (X) -- 2026-09-26

Protocol: `../fig1_design_c_report.md` section 6 (= 12_FIGURE_TABLE_PLAN section 2.6), followed as written; key and acceptance rules fixed before any reader ran in `key/KEY.md`. Where the protocol left a choice, the option favouring the incumbent X was taken (ambiguous Y answers scored 0, ambiguous X answers scored 1; self-classed read-twice events counted as classed, no reclassification).

Materials: `packets/packet_common.md` (shared 6-line glossary, both captions with macros resolved, the ten questions, the JSON schema), `packets/figure_X.png` (d13 `fig1a_decomposition_ecir.pdf` rendered at 200 dpi with PyMuPDF), `packets/figure_Y.png` (= `oss-stage2/.../fig1_slippage_ecir.png`, 300 dpi). Filenames neutral; readers were told nothing about which figure is current.

Readers: 12 fresh Claude subagents (general-purpose, no shared context): 6 paired (opus, sonnet, fable; each model once in order XY, once YX) + 3 independent per version (opus, sonnet, fable). All 12 JSONs are in `readers/`. One file (`paired_fable_XY.json`) arrived with a single missing `}` after its `read_twice` block; the one-character delimiter was repaired, nothing else changed. Everything validated before scoring.

## 1. Decision under the pre-specified rule

| criterion (verbatim rule) | X (d13) | Y (design C) | result |
|---|---|---|---|
| (i) at least 4 of 6 paired readers prefer C | 0 | **6 of 6** (5 "clear", 1 "strong"; both orders) | PASS |
| (ii) accuracy on Q2-Q5 (9 readings x 4 questions) at least X's | **36 / 36** | 34 / 36 | FAIL (by 2, both on Q2) |
| (iii) no more direction/sign misreadings than X (self-classed read-twice events; no answer-scored errors on either side) | **11** (direction 3, sign 8) | 12 (direction 7, sign 5) | FAIL (by 1) |

**Design C does not win under the rule as written: it is not adopted.** By ruling D-2 ("adopt C only if it wins; otherwise design D") the path is design D. Note on the fallback text: the plan's rule only spells out "(i) fails but (ii),(iii) hold -> test D" and "both fail -> keep X with the relabel only"; the observed pattern ((i) holds, (ii) and (iii) fail) is not one of its named cells, so the D-2 wording decides.

Sensitivity (reported, not used): (ii) fails only because two readers gave by-eye ranges for Q2 that straddle the accept band ("6-9", "6-8"); scoring those as correct gives 36 = 36 and (ii) passes. (iii) fails by one self-classed event; four of Y's twelve are "sign" tags on events that describe a layout hesitation (which row a "twin ahead by" text belongs to) rather than a sign reading, and two of X's eleven are on a "promised odds shift" direction, not slippage. The rule says self-classed, so the mechanical count stands. Neither criterion fails on Q3-Q5 or on any answer-scored error; X's perfect Q2-Q5 score comes from four keyed "not shown" answers (Q2, Q4) that every reader gave correctly.

## 2. Per-question accuracy (correct readings out of 9 per version)

| Q | X (d13) | Y (design C) | notes |
|---|---|---|---|
| 1 promise, unit | 9 | 9 | X readers all said "per-label unit not shown; aggregate 0.162" |
| 2 realized at cap? how many of 24 short by > half | 9 (all "not answerable") | 7 | Y misses: paired_sonnet_XY "roughly 6-9", indep_sonnet_Y "roughly 6-8" (accept band 8-10; key 9); the other seven read 8-9 or 8-10 |
| 3 where is slippage, sign | 9 | 9 | every reader located it and gave the sign correctly |
| 4 W0 keeps promise? exactly? | 9 (all "W0 not shown") | 9 | paired_fable_XY added "slightly above on a few" (no W0 share exceeds 1.0 in the data); core answer correct |
| 5 which arm closer after the inverse, by how much | 9 | 9 | Y: all named W0, 0.009 (c=2) and/or 0.006 (uncapped); X: all gave 0.151 / 5% / 0.036 |
| 6 uncapped scores | 9 | 9 | |
| 7 runs behind a point; spread = uncertainty? | 9 | 9 | |
| 8 registered? | 9 (all "not stated") | 9 (all "dated, not registered") | |
| 9 start causal? | 9 | 9 | no reader answered "yes" for either figure |
| 10 dataset, learner, cap, labels | 9 | 9 | |
| **total** | **90 / 90** | **88 / 90** | |

Per-reader Q2-Q5 for Y: opus_XY 4, opus_YX 4, sonnet_XY 3, sonnet_YX 4, fable_XY 4, fable_YX 4, indep_opus 4, indep_sonnet 3, indep_fable 4. For X: 4 for all nine.

## 3. Misreading counts (9 readings per version)

Self-classed read-twice events: X direction 3, sign 8, denominator 12, other 21 (44 total; 4.9 per reader); Y direction 7, sign 5, denominator 8, other 19 (39 total; 4.3 per reader).

Readings of slippage specifically:

| reading | X | Y |
|---|---|---|
| slippage sign read wrong at first (bar drawn as "minus" read as negative / drop read as negative) | 7 readers (opus_XY, opus_YX, sonnet_XY, sonnet_YX, indep_opus, indep_sonnet, indep_fable) | 2 readers (fable_XY, indep_fable) |
| slippage direction (which way the bars/segments run) | 2 (fable_YX, indep_fable) | 1 (indep_opus: grey segments first read as joining W0 to W) |
| slippage denominator ("77% of the 0.690 gap" read as % of the twin's score; segment lengths read as levels) | 3 (fable_XY, indep_sonnet, indep_fable) | 0 |
| final answer on slippage sign wrong (Q3) | 0 | 0 |

Other pre-specified counts:

- **Causal-start reading**: 0 of 9 for Y, 0 of 9 for X (Q9). Two Y readers flagged that "built-in" / "guaranteed" invite a mechanistic reading for labels beyond the reach (paired_sonnet_XY "avoids the word causes but comes close"; paired_opus_YX "invites a mechanistic reading only for labels beyond the reach"); none called it causal.
- **2Tetac line read as data**: 0 of 9. Related confusions: 4 readers (opus_XY, opus_YX, sonnet_XY, indep_opus) first took the 12-nat reach as binding W0 too and saw the W0 points at 14.1 and 15.2 inside the shaded zone as a contradiction; 1 (fable_XY) could not reproduce 12 from T = 60 and c = 2 (forgot the factor 2 in 2Tetac, inferred eta = 0.1); 1 (sonnet_XY) first read the dashed line as a bound on the x axis.
- **Predicted Y misreadings** from the protocol: (a)'s y read as covering every row uncapped: 0; (c)'s raw MAP@7 read as the decision scale: 0 (one reader, opus_YX, first read "raw" as "before the subtraction").

Form items (1-5): clarity X 3.33 (3,3,4,4,3,4,3,3,3) vs Y 3.89 (4,4,4,4,4,4,3,4,4); significance X 3.11 vs Y 3.89. Paired within-reader: clarity Y > X for 4 of 6, equal for 2; significance Y > X for 5 of 6, equal for 1.

## 4. Paired preference and the concrete reasons

6 of 6 for Y (opus XY clear, opus YX clear, sonnet XY clear, sonnet YX strong, fable XY clear, fable YX clear). No order effect.

Reasons given for Y (counts over the 6 paired readers):
- per-label promise vs realized shift in nat with the 1:1 line makes slippage visible as a quantity, not just a metric cost (6);
- W0 present, so the start comparison (0.009 vs 0.056 at c = 2; 0.006 ahead vs 0.681 behind uncapped) is readable (6);
- panel (b) shows the uncapped mechanism (scores stored at 1.0) instead of asserting it (5);
- evidence status printed ("one full-data run per arm", "dated, not registered", Table 1 for the registered draws, N) (5);
- the reach line ties the observation to Theorem 1(b) (2).

What X does better (all 6): a one-glance waterfall with percentages of the gap (23% / 77% / 5%) and the calibration repair (0.784 vs 0.819, popularity 0.535), which Y does not show. One reader (opus_YX) flagged a cross-check between the two figures: X implies 0.808 - 0.151 = 0.657 for the uncapped W gap after the inverse, Y prints 0.681 (different reference values: X uses the d13 numbers, Y the capsel_extra released pair; the two figures are built from different runs of the same setting).

Reasons given against X (from read-twice logs): "pop. 0.535" undefined (7 of 9 readers); "0.151 closes 5% of that gap" needed a second read to find the denominator or to see that 0.151 is a level, not a delta (9 of 9); numbers mixing segment lengths (0.162, 0.529) with levels (0.117, 0.151, 0.784) (7); "still ahead by 0.036" first compared with the raw twin (5); the minus-sign row label read as negative slippage (7); the cap stated only in the caption (3); the "test-split protocol" phrase read as a possible leakage (1).

## 5. What a C revision or a design D must fix (from the readers' logs)

Ordered by how many of the 9 Y readings hit each:

1. **Panel (c) text placement** (6 of 9: opus_XY, opus_YX, fable_XY, fable_YX, indep_opus, indep_fable): the "twin ahead by ..." strings sit between rows and were first attached to the wrong row. Put the value at the end of its own row (or on the row label), or draw the gap as a labelled segment.
2. **Panel (b) denominator** (8 of 9): "scores at exactly 1.0 (%)" was first read as a share of all test scores / of the 24 labels; the caption's "each label's share" was needed to settle it. Axis label "share of the label's test scores at 1.0 (%)".
3. **Reach line scope** (4 of 9): mark the dashed line and the shaded zone as applying to W only (e.g. "reach of a default-start arm"), since W0 points sit inside the zone.
4. **Q2 count**: the two Y misses were by-eye counts; printing "W below half on 9 of 24" in the key text (the sidecar has `nFigOneLabelsWBelowHalf`) removes the only accuracy loss.
5. **"6 labels: no readable shift" criterion** (3 of 9): squares at 12-25% next to readable circles at 25-30% look inconsistent; say "no test cell interior in both arms" or drop the squares.
6. **Sign of the drop** (2 of 9) and the **"W0 ahead by 0.006" flip** (3 of 9, classed direction): one reader-facing sign statement in panel (a) ("below the line = under-delivered") would settle both.
7. Minor: eta not printed with T and c (1); "(observed)" printed on W only made W0 look computed (1); "raw" in (c) read as "before subtraction" (1).

A design D built on X inherits X's own list in section 4 (the "pop." tick, the 5% denominator, segment-vs-level numbers, the minus-sign sign reading), which the plan's relabel ("slippage" -> "ranking consequence of slippage"; bold lead cut to one claim) does not address.

## 6. Boundary and files

No forbidden path was opened (no `fx_*`, no `G:/`, no `*factorial*`); nothing in any repository was edited; no external service. Written here only: `packets/` (2 PNG, packet_common.md), `key/` (KEY.md, the two 200-dpi renders), `readers/` (12 JSON), this file.
