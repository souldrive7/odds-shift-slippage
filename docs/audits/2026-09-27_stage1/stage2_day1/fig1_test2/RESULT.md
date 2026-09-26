# SECOND blind paired reader test of Figure 1: design C' (Y) versus draft 13's figure (X) -- 2026-09-26

This is the second test after a first loss (`../fig1_test/RESULT.md`); it was pre-declared in `PREDECLARATION.md` before any
reader ran, with the statement "if C' does not pass all three, design D is final; no third test".

Protocol: identical to the first test (`../fig1_design_c_report.md` section 6 = 12_FIGURE_TABLE_PLAN section 2.6); key and
acceptance rules fixed in advance in `key/KEY.md` (the first test's key, X column unchanged). Where the protocol left a
choice, the option favouring the incumbent X was taken (ambiguous Y answers scored 0, ambiguous X answers scored 1;
self-classed read-twice events counted as classed, no reclassification).

Materials: `packets/packet_common.md` (byte-identical to the first test's packet except the Y caption line), `packets/
figure_X.png` (the first test's file, sha256 74a43b5d...), `packets/figure_Y.png` (= `oss-stage2/.../fig1_slippage_ecir.png`
regenerated as C', 300 dpi, sha256 2b62740d...). Filenames neutral; readers were told nothing about which figure is current,
nor that a first test exists.

Readers: 12 fresh Claude subagents (general-purpose, no shared context, none had seen the first test): 6 paired (opus,
sonnet, fable; each model once XY, once YX) + 3 independent per version (opus, sonnet, fable). Launch order seeded
(`launch_order.txt`, seed 20260926). All 12 JSONs are in `readers/`; all validated on the first pass (`validate_count.py`),
no repair needed. The key was opened only after that. Per-answer verdicts: `scoring.json`; the readers' full text:
`answers_dump.md`.

## 1. Decision under the pre-specified rule

| criterion (verbatim rule) | X (d13) | Y (design C') | result |
|---|---|---|---|
| (i) at least 4 of 6 paired readers prefer C' | 0 | **6 of 6** (all "clear"; both orders) | PASS |
| (ii) accuracy on Q2-Q5 (9 readings x 4 questions) at least X's | 36 / 36 | **36 / 36** | PASS (equal) |
| (iii) no more direction/sign misreadings than X (answer-scored: 0 on either side; self-classed read-twice events) | **8** (direction 3, sign 5) | 14 (direction 11, sign 3) | FAIL (by 6) |

**Design C' does not pass all three criteria: it is not adopted. By the pre-declaration, design D is final; there is no
third test.**

Sensitivity (reported, not used): the six-event margin on (iii) is made entirely of one element. 9 of Y's 14 events are
the same self-classed event in every one of the 9 readings: panel (c)'s last row "W0, no cap: W0 ahead by 0.006" -- the
reader first expected the fourth row to read "twin ahead by" like the other three, then saw that the lead flips (classed
direction by 8 readers, sign by 1). Every reader settled it correctly and every Q5 answer names W0 and gives 0.009 / 0.006
with the right direction; no answer-scored direction or sign error occurred on either figure. The other five Y events are
the panel (a) "drop to the line" reading (which way the drop runs, or whether "below the line" is positive: 5 readings).
Removing the row-flip element alone would give Y 5 against X 8; the rule counts self-classed events as classed, so the
mechanical count stands and the fallback applies.

## 2. Per-question accuracy (correct readings out of 9 per version)

| Q | X (d13) | Y (design C') | notes |
|---|---|---|---|
| 1 promise, unit | 9 | 9 | X: all "per-label unit not shown; aggregate 0.162"; Y: all "ln w_j, nat" |
| 2 realized at cap? how many of 24 short by > half | 9 (all "not answerable" / no count given) | 9 | Y: all nine copied the printed "9 of 24" (no by-eye range this time) |
| 3 where is slippage, sign | 9 | 9 | Y: all "vertical drop from a W point to the 1:1 line, positive below" |
| 4 W0 keeps promise? exactly? | 9 (all "W0 not shown") | 9 | Y: all "close but not exact" with 4.1/4.4 and/or 15.2/15.9 |
| 5 which arm closer after the inverse, by how much | 9 | 9 | Y: all W0, 0.009 (c=2) and 0.006 ahead (uncapped); X: all 0.151 / 5% / about 0.66 behind |
| 6 uncapped scores | 9 | 9 | |
| 7 runs behind a point; spread = uncertainty? | 9 | 9 | |
| 8 registered? | 9 (all "not stated") | 9 (all "dated, not registered") | |
| 9 start causal? | 9 | 9 | no reader answered "yes" for either figure (paired_opus_YX: "does not state ... although the framing invites that reading") |
| 10 dataset, learner, cap, labels | 9 | 9 | |
| **total** | **90 / 90** | **90 / 90** | |

Per-reader Q2-Q5: 4 for all nine readings of Y and all nine of X.

## 3. Misreading counts (9 readings per version)

Self-classed read-twice events: X direction 3, sign 5, denominator 13, other 17 (38 total; 4.2 per reader); Y direction
11, sign 3, denominator 10, other 15 (39 total; 4.3 per reader).

Readings of slippage specifically:

| reading | X | Y |
|---|---|---|
| slippage sign read wrong at first ("- class-weight slippage (signed)" read as negative / unsure of sign) | 5 readers (opus_XY, opus_YX, fable_XY, indep_opus, indep_fable) | 1 (fable_XY: "below the line = positive?") |
| slippage direction (which way the bars / the drop runs) | 3 (opus_XY hatched bar start, fable_YX last-row comparison, indep_opus waterfall bars) | 4 (opus_XY, sonnet_XY, indep_opus: the drop lines' direction; fable_YX: "no stems on W0") |
| panel (c) lead flips on the last row ("W0 ahead by 0.006" after three "twin ahead by") | -- | 9 of 9 (direction 8, sign 1) |
| slippage denominator ("77% of the 0.690 gap" read as % of the twin's score; 0.162 / 0.151 read as levels or increments) | 13 events in 9 readings | 0 (Y's 10 denominator events are all panel (b): the axis is per label, the caption's 16.6% is pooled -- 8 of 9 readers; plus 2 on (a)'s y definition) |
| final answer on slippage sign wrong (Q3) | 0 | 0 |

Other pre-specified counts:

- **Causal-start reading**: 0 of 9 for Y, 0 of 9 for X (Q9).
- **2Tetac line read as data**: 0 of 9 in any answer or takeaway. First-reading confusions about its scope remain: 8 of 9
  Y readers first took the reach or the shaded zone as binding W0 too and settled it from "start W only" / "W: shortfall
  guaranteed" / the caption (indep_fable, indep_opus, indep_sonnet, fable_XY, fable_YX, opus_XY, opus_YX, sonnet_YX; all
  classed other). One (indep_opus) first read the dashed line as "a fitted or observed ceiling" before settling on
  "configuration-fixed". Nobody failed to reproduce 12 from T and c this time.
- **Predicted Y misreadings** from the protocol: (a)'s y read as covering every row uncapped: 0; (c)'s raw MAP@7 read as the
  decision scale: 0.
- New Y confusions logged in this round: (a)/(b) confound "the four W points at 0 in (a) are the six squares in (b)"
  (opus_XY, indep_opus; settled: different settings); "W points at 0 for promises of 10-11 nat outside the shaded zone"
  (indep_fable, opus_YX; settled: observed, not guaranteed); the overlapping markers on the "W0, no cap" row (fable_XY).

Form items (1-5): clarity X 3.56 (3,4,3,4,4,4,3,4,3) vs Y 3.22 (3,3,3,4,4,3,3,3,3); significance X 3.33 vs Y 4.00.
Paired within-reader: clarity Y > X for 1 of 6, equal 2, Y < X 3; significance Y > X for 6 of 6.

## 4. Paired preference and the concrete reasons

6 of 6 for Y, all "clear" (opus XY, opus YX, sonnet XY, sonnet YX, fable XY, fable YX). No order effect.

Reasons given for Y (counts over the 6 paired readers):
- per-label promise vs realized shift in nat with the 1:1 "promise kept" line makes slippage visible label by label (6);
- W0 present, so the start comparison is readable (0.056 vs 0.009 at c = 2; 0.681 vs W0 ahead by 0.006 uncapped) (6);
- evidence status printed and separated (guaranteed / built-in / observed; "one run, dated, not registered"; Table 1 for the
  registered draws) (6);
- panel (b) shows the uncapped mechanism (scores stored at 1.0) instead of asserting it (4);
- the reach line ties the observation to Theorem 1(b) (3);
- panel (c) puts both arms and both caps on one strip "with the lead written on each row" (2).

What X does better (all 6): the one-glance waterfall with the 23% / 77% split of the 0.690 gap and the calibration repair
(0.784 vs 0.819); three readers add that it is "easier to summarize in one sentence" / "less visual density and fewer
places to misread" than Y's three panels.

Reasons given against X (from read-twice logs, 9 readings): "pop. 0.535" undefined (8 of 9); numbers mixing segment lengths
(0.162, 0.529) with levels (0.117, 0.151, 0.784) (5); "0.151 closes 5% of that gap" needed a second read for the
denominator or to see 0.151 is a level (7); "still ahead by 0.036" first compared with the raw twin (4); the minus-sign
row label read as negative slippage (5); the hatched isotonic bar's start point unclear (2); the cap stated only in the
caption (1).

## 5. What the readers' logs say about C' (for the record; no further test)

Ordered by how many of the 9 Y readings hit each:

1. **Panel (c) last row** (9 of 9): the words are now on their own rows and no reader attached a value to the wrong row
   (the first test's top item, 6 of 9, is gone) -- but the flip from "twin ahead by" to "W0 ahead by" on the fourth row is
   now noticed by everyone and self-classed as a direction/sign event. It is the correct reading of a real sign change;
   under the rule it counts against C'. A signed column ("twin - arm: +0.056 / +0.009 / +0.681 / -0.006") or a fixed
   direction word would remove the event without changing the data.
2. **Panel (b) denominator** (8 of 9): the per-label axis is now read correctly, but the caption's "16.6% of all test
   scores" is a different denominator and readers stop to reconcile the two. The pooled figure belongs in the text, not
   the caption, or the caption must say "pooled over all labels" next to it.
3. **Reach scope** (8 of 9 first readings, all settled): "start W only" and "W: shortfall guaranteed" settle it, but the
   first reading is still "a ceiling for both arms". The shaded zone itself invites that reading; a W-only visual cue on
   the zone (or shading only the W drop lines) would be needed.
4. **Q2 count**: printing the count removed the only accuracy loss of the first test (Y 36/36 on Q2-Q5).
5. **Drop direction** (5 of 9): "drop to the line = slippage" is read both ways ("from the line down to the point" versus
   "from the point up to the line"); one explicit sign phrase ("below the line = under-delivered, slippage > 0") would
   settle it.
6. **Clarity** went down (3.89 -> 3.22 on Y) while significance went up (3.89 -> 4.00): the readers find C' denser than C
   (more text in panel (a)).

## 6. Comparison with the first test

First test (design C): (i) 6 of 6 for Y; (ii) Y 34 vs X 36 (two by-eye Q2 ranges); (iii) Y 12 (direction 7, sign 5) vs X
11 (direction 3, sign 8); clarity X 3.33 vs Y 3.89; significance X 3.11 vs Y 3.89; read-twice totals X 44, Y 39. Second
test (design C'): (i) 6 of 6 for Y; (ii) Y 36 vs X 36 (the printed count fixed Q2); (iii) Y 14 (direction 11, sign 3) vs X
8 (direction 3, sign 5); clarity X 3.56 vs Y 3.22; significance X 3.33 vs Y 4.00; read-twice totals X 38, Y 39. The
fixes did what they were meant to do on accuracy and on the specific complaints (row attachment, per-label axis, Q2
count, box collisions: none recurs), but criterion (iii) moved the wrong way: putting each row's words on its own line
made the fourth row's sign flip conspicuous, and all nine Y readings logged it, while this round's X readers logged fewer
sign events on the "(signed)" bar than last time (5 against 8). With no answer-scored error on either side in either
test, (iii) is decided both times by self-classed hesitations, and both times Y has more of them than X (12 vs 11, then 14
vs 8). Under the pre-declared statement, design D is final.

## 7. Boundary and files

No forbidden path was opened (no `fx_*`, no `G:/`, no `*factorial*`); no repository file was edited in this step; no
external service. Written here only: `PREDECLARATION.md`, `packets/` (2 PNG, packet_common.md), `key/` (KEY.md, the 300-dpi
Y render), `readers/` (12 JSON), `launch_order.txt`, `validate_count.py`, `answers_dump.md`, `scoring.json`, `build/`
(scratch used to build C'), this file.
