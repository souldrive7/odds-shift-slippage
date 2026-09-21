# Hand wording for the analysis day (PREREG_v2_capsel), fixed before any capped-draw metric exists

STATUS: APPROVED by the author on 2026-09-21, committed and pushed before T_a = 2026-09-24T03:00Z, before any
capped-draw metric existed. The author's rulings: (1) the hand sentences of sections 1 and 2 are used wherever the
script's sentence does not follow plan section 10; (2) for the start control, option A of section 3; (3) section 4 as
proposed. On the analysis day this file is applied as written; a sentence is changed only if it turns out to be false for
the categories obtained, and then with a record in `prereg/deviations.md`.

Why this file exists. `code/fill_case_sentences.py` writes the registered sentences into the paper and must not be
modified. A desk run of its pure functions on hypothetical categories (no result file was read; the output is archived
with the audit of 2026-09-21) showed that three of its sentences do not follow plan section 10 for every combination
of categories. Plan section 10: a statement "across the three settings" only if all three share the category;
otherwise settings are named one by one; no "at least one setting" statement; with n < 5 the label carries "(n = k)";
with n < 3 no category is assigned ("incomplete"). Plan section 11 maps each setting's category to a recommendation.
Nothing below chooses a number, a rule, a margin or a category: every sentence is assembled from the plan's own
wording, per setting, and the choice among them is made by the categories the analysis prints.

Names: S-L = Santander LightGBM, S-X = Santander XGBoost, I = Instacart. `{A}` = the settings in R1 or R4, `{B}` = R3,
`{C}` = R5, `{D}` = R2, `{E}` = incomplete; a list is written "on Santander LightGBM and Instacart".

## 1. `[REPL-RESULT]` (one clause per setting): use the script's sentence, with three corrections

| Case | The script prints | Write instead |
|---|---|---|
| a setting is "incomplete" (n < 3) | the R5 clause ("the direction depended on the draw ...") | "on {name} fewer than three draws could be analysed, so no category is assigned (n = k)" |
| a setting has n = 3 or 4 | its clause without the label | the same clause followed by "(n = k)" |
| the secondary protocol reverses the direction (R1/R4 against R2) | "... the direction was reversed on at least one setting, ..." | "Under the test-split protocol the direction was reversed on {names} (median m'), so the verdict depends on where the calibrator is fitted." (the registered caveat, with the settings named and the registered median) |

## 2. The three cross-setting sentences

Rule: if all three settings share one category, the script's sentence for that category is used unchanged. If the
settings are all in R1 or R4 (a mixture of the two), the script's sentence is also used unchanged: it says that the twin
led in every draw of every setting, which is what R1 and R4 have in common, and section 11 gives both the same
recommendation. In every other combination the script's sentence is replaced by the one below, with empty lists
dropped together with their clause.

| Placeholder | Hand sentence for a combination that is not uniform |
|---|---|
| `[RECIPE-VERDICT]` | "In our replication we would keep the twin {A}, either arm {B} (the weight neither helped nor hurt by more than $0.005$ $\mapseven$), and make no recommendation {C}, where the direction depended on the training draw; {D} the weight helped at this cap, against its full-data run; {E} too few draws were analysed to say." |
| `[CONCLUSION-VERDICT]` | "and in the pre-registered replication the twin led in every draw {A}, the two arms stayed within $0.005$ $\mapseven$ {B}, the direction depended on the training draw {C}, the weighted arm led {D}, and too few draws were analysed {E}." |
| `[FIG3-TITLE]` | "At the validation-selected caps the twin led in every draw {A}, the arms stayed within the registered margin {B}, the direction depended on the draw {C}, and the weighted arm led {D}." |

Uniform cases, for reference (the script's sentences, unchanged): all in R1/R4: "the twin met that bar in every draw of
every setting, so we would not keep the weight for this utility"; all R3: "neither arm cleared $0.005$ $\mapseven$ in any
draw, so the weight was neither needed nor harmful here"; all R5: write "the direction depended on the training draw in
every setting, so a single comparison is not enough to decide" (the script says "in at least one setting"); all R2: write
"the weighted arm met that bar in every setting, so a weight can pay at a validation-selected cap" (the script says "in
at least one setting"); the Figure 3 title for all R2: "the weighted arm led its twin in every setting".
Short form of the Conclusion clause (added 2026-09-21, before T_a, after the layout of five hypothetical outcomes was
measured with dummy numbers and no draw read): for a combination that is not uniform, `[CONCLUSION-VERDICT]` may read
"and the pre-registered replication gave different verdicts across the settings (Section 6)." when the long sentence of
the table above does not fit page 12; Section 6 and the Recipe then carry the settings by name. It states no category and
no direction. Measured: with the long sentence the mixed combination R1, R4, R5 runs about half a line over.
Layout: the hand sentences are longer than the script's. The mixed case was already one line over page 12 with the
script's sentence; the reserve cuts of `docs/handoff_2026-09-20_presentation_revision.md` are applied first, and the
filled layout is measured before anything else is touched.

## 3. The start control (`[START-CONTROL]`, `[START-CONTROL-DECISION]`): option A, by the author's ruling

The script chooses by the category of Delta0 alone. Two of its branches carry a causal clause, and the author withdrew
causal wording about the start on 2026-09-19 (deviation C41 (i)), one day after these sentences were fixed.

| Delta0 | First clause (factual; keep) | Second clause the script prints | Problem |
|---|---|---|---|
| R1 or R4 | "Starting the weighted arm at its own weighted prior leaves the twin ahead as well" | "so what we report is not an artefact of the initial score" | "as well" is false unless Delta is also R1/R4; the clause is a causal reading; Section 6 of the body says the full-data control is "inside the margin" |
| R3 | "Started at its own weighted prior the same weight comes within the margin of its twin" | "so the initial score is part of what the comparison measures" | none (this is the allowed reading) |
| R2 | "Started at its own weighted prior the same weight leads its twin" | "so the failure we report belongs to the initial score as much as to the weight" / "so the initial score, not the weight alone, drives the comparison" | causal wording that C41 (i) withdrew |
| R5 / incomplete | "did not resolve the direction" | - | none |

Option A (ADOPTED): keep each first clause, which is the registered factual statement, and drop or replace the causal
second clause of two branches. R1/R4: "Started at its own weighted prior the weighted arm still trailed the twin in every
draw ({range}; \Supp{S8})." (the script's own decision sentence; "as well" is added only if Delta is also R1 or R4).
R2: "Started at its own weighted prior the same weight leads its twin ({range}; \Supp{S8}), so the weight and its initial
score have to be reported together." (the second clause of the R3 branch). Record the replacement under C41 (d) with the
date of this file.
Option B (not adopted): print the script's sentences as they are, because they were fixed on 2026-09-18, and rewrite the sentences of
the body that they contradict (Section 6 "inside the margin", the Conclusion's "covers most").
Under either option the outcome-dependent sentences of the body listed in the runbook (step 3d) are decided on the
day against the categories and recorded.

## 4. Secondary analyses that the plan names and the script does not label

Plan section 10 says that the secondary protocol, Experiment B, the own-cap twins, the W0 contrasts and eps = 0.0015 on
Instacart "are computed with the same rules and are descriptive". The analysis stores their per-draw differences; the
script assigns a category to the secondary protocol and to the W0 contrasts only. Approved: apply the registered
`categorize` function, unchanged, to the stored per-draw values of Experiment B and of the own-cap twins, print the
category in Supp. S8 (Table S-D paragraph) with the label "descriptive", and print no sentence about them in the body.
The outputs that plan sections 8 and 10 require and that have no place yet (the count of draws below -eps, the standard
deviation over draws, the mean standard error, the secondary metrics, the tie permutations, the eps = 0.0015
sensitivity) go into the same paragraph of the supplement, as macros from the new result files only.
