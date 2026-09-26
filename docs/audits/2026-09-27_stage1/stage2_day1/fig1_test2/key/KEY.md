# Scoring key of the SECOND test (design C' versus draft 13), written before any reader ran (2026-09-26)

Copied from the first test's key (`../../fig1_test/key/KEY.md`); the X column, the acceptance rules, the misreading
definitions and the decision rule are unchanged. The only differences: Y is now design C' (`packets/figure_Y.png`, 300 dpi,
sha256 2b62740d6a0d30212d6bb683259545e55aea347c76fb44be7ca1b839d1bfe21d, copy in this directory), with the C' caption of
PREDECLARATION.md section 4; and for Q2 the count is now printed in the figure ("W: 9 of 24 labels realize less than half
of the promise"), so the accept band 8-10 of 24 (key 9) is kept as written -- a reader who copies the printed 9 is
correct, a reader who counts by eye and lands in 8-10 is correct, anything else is not.

X = draft 13's Figure 1 (`packets/figure_X.png`, the first test's file, sha256
74a43b5da27bcd5bdceabd878d6eec66a56cd79569be6140421a46d4f193d59f), caption verbatim from the first test.

Readers: 6 paired (opus, sonnet, fable; each model once in order XY and once in order YX) + 3 independent per version
(one opus, one sonnet, one fable each) = 12 fresh agents. Readers never see this file, the key directory, the first test's
directory, or each other.

## Keyed answers and acceptance rules (from the protocol table; verbatim intent, made mechanical)

Scoring per answer: CORRECT (1) or NOT (0). No partial credit in the rule. Tie-break fixed in advance to favour the incumbent X: an ambiguous Y answer is scored 0; an ambiguous X answer is scored 1 if any keyed element is present and nothing contradicts the key.

| Q | Y (design C) correct if ... | X (d13) correct if ... |
|---|---|---|
| 1 | says a logit/score shift of ln w_j, unit nat (or "log-odds") | says the promised shift is 0.162 MAP@7 in aggregate and/or that the per-label unit is not shown; also correct if it says "ln w_j" from the glossary AND does not claim the figure shows a per-label unit. Wrong if it invents a per-label value. |
| 2 | says no, and gives a count in 8-10 of 24 | says not answerable / not shown (aggregate, uncapped only). Wrong if it gives a label count. |
| 3 | locates it as the vertical drop from a W point to the 1:1 line (or "distance below the line") AND says positive when under-delivering | locates it as the light orange bar (0.529 / row 3) AND says positive when under-delivering (the caption says "signed", the glossary the sign). Note "score-level reading absent" is not required. |
| 4 | says nearly / close but not exactly (W0 just under the line; median share 0.93 or rarest 15.2 of 15.9) | says W0 is not shown. Wrong if it reads a W0 value off X. |
| 5 | names W0 as closer and gives a number near 0.009 (c=2) and/or 0.006 (uncapped, W0 ahead); giving W's 0.056 or 0.681 as contrast is fine | says the inversion closes about 5% of the 0.690 gap (0.151) and/or that the calibrated twin is still ahead by 0.036; W0 not shown is not required. Wrong if it claims W0 is shown or reverses direction. |
| 6 | says scores pile up at exactly 1.0 (16.6% overall / up to ~89% for one label) and/or that some labels (6) have no readable shift | says not shown beyond the caption's statement (loses far more / saturation not depicted); also correct if it says "loses far more than predicted (0.117 vs 0.808)" citing the caption. Wrong if it invents a saturation share. |
| 7 | one full-data run per arm; the spread is over labels, not uncertainty | single full-data runs; six 90% draws give the slippage range (the range is over training draws, not a CI); either element suffices for X. |
| 8 | no: dated, not registered (the registered draws are elsewhere / Table 1) | the six-draw range is registered per key OR "not stated" -- accept either "not stated / not registered" or "the draws are registered"; wrong only if it claims the whole figure is registered. |
| 9 | no; the start is a condition ("from the default start ... from its weighted prior") | no; no start shown. Wrong = "yes, it says the start causes it" (counted as the causal-start reading). |
| 10 | Santander, LightGBM, c = 2 (plus no cap in (b),(c)), 24 labels -- all four | Santander, LightGBM, no cap (uncapped), 24 labels -- all four; "cap not stated" is also accepted since the caption says "without a leaf-step cap" only in the lead. |

## Misreading counts (scored from answers + self-reported read_twice)

- direction/sign: a Q3 answer with the wrong sign; a Q5 answer with the wrong arm or reversed lead; any answer naming the wrong arm as better; plus read_twice events self-classed direction or sign. Counted per figure over all 9 readings (6 paired + 3 independent).
- denominator: a share/fraction attributed to the wrong base (rows vs labels vs gap vs scores; "77% of the gap" read as 77% of MAP; (a)'s y read as covering every row uncapped; (c)'s raw MAP@7 read as the decision scale) plus read_twice events self-classed denominator.
- causal-start: a Q9 "yes" (or a takeaway sentence saying the start causes / explains the difference) for either figure.
- 2Tηc line read as data: any Y answer or takeaway that treats the dashed line as an observed value or a fitted quantity (not the built-in reach).

## Decision rule (verbatim from the plan)

Adopt C if (i) at least 4 of 6 paired readers prefer it, (ii) its accuracy on Q2-Q5 is at least X's, and (iii) it produces no more direction/sign misreadings than X. If (i) fails but (ii) and (iii) hold, test D against X. If both fail, keep X with the relabel only: "slippage" -> "ranking consequence of slippage" on the bar, and the caption's bold lead cut to one claim.

Operationalization fixed now: (ii) accuracy = total CORRECT over Q2-Q5 across the 9 readings of each version (max 36); Y passes if Y_total >= X_total. (iii) direction/sign count as defined above (answer-scored + self-reported, deduplicated when the same event is both); Y passes if Y_count <= X_count. Pre-registered guard: Q2, Q4, Q6 are not answerable from X, so "not shown" is CORRECT for X; a numeric answer from X is a misreading of X, not a point for X.
