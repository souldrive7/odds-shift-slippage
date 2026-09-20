# Case sentences for the selected-cap replication (fill on 2026-09-24, after T_a)

Written 2026-09-18, before any capped-draw metric was computed. The category comes from
`prereg/PREREG_v2_capsel.md` section 10 and is printed by `code/capsel_draws.py` as
`summary_A.deployment.decision.category`; the sentences below are the ones section 12 of the plan fixes,
with the numbers to be filled from the same JSON. Do not reword a sentence to fit the outcome; if a
sentence has to change, record the change in `prereg/deviations.md`.

Placeholders in the draft:
- `[REPL-RESULT]` — main.tex, the replication paragraph of Section 6.
- `[START-CONTROL-DECISION]` — main.tex, the same paragraph, last sentence (the W0 arm).
- `[RECIPE-VERDICT]` — main.tex, Recipe step (2).
- The abstract's last result sentence, and the Conclusion's last clause.

`x`, `y`, `z` are per-setting values of Δ (twin − weighted, calibrated MAP@7, deployment protocol);
`a`–`b` a range over draws; `m` a median; `k` a count of draws.

**How these are applied.** `code/fill_case_sentences.py` chooses among the sentences below by the category the
analysis reports and writes them into `main.tex`, so no wording is picked after the numbers are seen. The numbers
inside them are macros generated from the same result files. The abstract's last result sentence is the one piece
still written by hand.

## Per-setting categories

| Category | `[REPL-RESULT]` sentence |
|---|---|
| R1 | In each of five 90% training-row draws the unweighted twin at the validation-selected cap exceeded the identically calibrated weighted ranker by more than 0.005 MAP@7 (Santander LightGBM +a to +b, Santander XGBoost +a to +b, Instacart +a to +b). |
| R4 | The twin led in every draw (medians m, m and m; ranges a to b), though not always by more than 0.005 MAP@7. |
| R3 | The two arms differed by less than 0.005 MAP@7 in every draw (ranges a to b), so neither is preferable under this utility. |
| R5 | The direction depended on the training draw (the twin led in k of five draws; range a to b), which a single run would have hidden. |
| R2 | The weighted ranker led (median m, range a to b), reversing the single full-data run the registered rule reported. |
| mixed | Name the settings one by one; make no statement across settings unless all three share a category. |

Always append, in the same paragraph: "The full-data runs, whose test-split gaps were known when the rule
was registered, are shown as a reference and are not draws." If the test-split (secondary) category points
the other way (R1/R4 against R2), add: "Under the test-split protocol the direction was reversed (median
m'), so the verdict depends on where the calibrator is fitted."

## `[START-CONTROL-DECISION]` (the W0 arm: the weighted booster started at its own weighted prior)

| Outcome | Sentence |
|---|---|
| G1: W0 behaves like W (Δ0 in the same category as Δ; ΔStart within ±0.005) | Starting the weighted arm at its own weighted prior changed neither the saturation nor the verdict (ΔStart a to b), so the failure is not an artefact of the initial score. |
| G2: W0 removes most of the gap (Δ0 is R3, or R2, while Δ is R1/R4) | Started at its own weighted prior the same weight [was within 0.005 MAP@7 of the twin / led the twin] (Δ0 a to b), so what the twin measures here is the pair of choices — the weight and the initial score — and both have to be reported together. |
| G3: W0 is worse than W | Starting the weighted arm at its weighted prior did not help (Δ0 a to b), so the shortfall is not explained by the start. |

Full-data control (uncapped, Santander LightGBM and XGBoost, plus Instacart if EB reaches it): report the
raw MAP@7 and the share of cells at exactly 1.0 of W0 beside W in Supp. S8, and give the body one clause:
"an arm started at its weighted prior [saturated as well / did not saturate]".

## `[RECIPE-VERDICT]` (Recipe step 2)

| Category | Sentence |
|---|---|
| R1 or R4 | In our replication the twin met that bar in every draw at both selected caps with a twin, so we would not keep the weight for this utility. |
| R3 | In our replication neither arm cleared 0.005 MAP@7 in any draw, so the weight is neither needed nor harmful here. |
| R5 | In our replication the direction depended on the draw, so a single comparison is not enough to decide. |
| R2 | In our replication the weighted arm met that bar, so a weight can pay at a validation-selected cap. |

## Abstract, last result sentence

- R1: "In a pre-registered replication over five training-row draws at validation-selected caps, the unweighted twin led on every draw and dataset (MAP@7)."
- R4: "…the twin led in every draw, not always beyond a 0.005 MAP@7 margin."
- R3: "…the two arms stayed within 0.005 MAP@7 of each other in every draw."
- R5: "…the direction depended on the training draw, which a single run would have hidden."
- R2: "…the weighted ranker led, reversing the single run the rule first reported."

## Conclusion, last clause

Mirror the abstract sentence, scoped: "for MAP@7 at validation-selected caps, <outcome>; a registered tail-utility
test is indeterminate." (Changed 2026-09-19 from "utilities that reward rare labels are untested", which contradicted
Section 6's report of the registered G3a test; deviation C41 (e). `code/fill_case_sentences.py` writes the
`[CONCLUSION-VERDICT]` clause "and in the pre-registered replication ..." itself; the sentence before the placeholder
ends with a comma so that the lowercase clause reads on.)

## Section 11 qualification of the Recipe (2) verdict (added 2026-09-19, C41 (d))

PREREG_v2_capsel section 11: if Delta0 (N − W0, Santander LightGBM draws) is R2 or R3 while Delta is R1 or R4, the
recommendation is qualified. `code/fill_case_sentences.py` has no branch for it; `code/apply_section11_qualifier.py`
appends the registered wording to the Recipe (2) verdict sentence after the fill (run it with `--dry-run` first):

- Delta0 R3: "..., for the weight as LightGBM applies it by default; started at its weighted prior the weight was not worse."
- Delta0 R2: "..., for the weight as LightGBM applies it by default; started at its weighted prior the weight helped."

## What does not change, whatever the outcome

- The measurement (Definition 1) and the two-sided miss without and with a cap.
- Theorem 1 and the tie limit of separable maps.
- The reversal produced by calibrating only the weighted arm.
- The scope sentences: MAP@7 only, boosters started at the unweighted prior, two datasets.
