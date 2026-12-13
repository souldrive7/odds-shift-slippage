# Round 10: audit of the cuts made to fit the stacked Figure 2 (1333ebc -> d114bed, publications/ecir/main.tex)

Sources used: the word diff of the two commits, numbers.json, supplement_extra.tex S8, and renders of the current main.pdf (pages 4-12) and the round-9 renders (r9p-05, r9p-08).

## Defects (these matter for acceptance)

### D1. Raw-margin arm: the caveat "ranks worse alone" was dropped (Data and models, page 6)
- Old: "when the pair is retrained with margins stored, the margin orders 100% of the tied cells **yet ranks worse alone**, while the per-label map fitted on it reaches 0.802 against 0.785 ..."
- New: "a pair retrained with margins stored orders \nSmarginTiedResolvedMarginD\% of the tied cells by margin, and its per-label map on the margin reaches ..."
- Where it still lives: only in S8 ("Ranking by the margin does not help by itself ($\nSmarginRawMarginD$ against $\nSmarginRawProbF$)", i.e. 0.101 against 0.111). Nothing in the body says it.
- Meaning change: "orders 100% of the tied cells ... and its map reaches 0.802" now reads as if keeping the margin fixes the ranking by itself. Recipe (2) on page 11 says "cap the leaf step **or keep the raw margin**", which strengthens that reading. A reviewer will conclude that storing margins is enough. It is not: the margin alone ranks worse (0.101 < 0.111), and the gain comes only through the per-label map. That is a lost caveat on a recommendation.
- Minimal restoration (+30 chars): `... of the tied cells by margin yet ranks worse by margin alone, and its per-label map on the margin reaches ...`

### D2. Qualifier dropped: "no separable map [of the stored probabilities] reaches" (Mechanism, page 8)
- Old: "whose ties no separable map **of the stored probabilities** can reach." New: "whose ties no separable map reaches."
- Where it still lives: the abstract (l.55), the intro (l.66), the text after Lemma 1 (l.100) and page 5 (l.110) all keep the qualifier.
- Meaning change: the scope widens to *any* separable map. That is false inside the paper itself: a per-label map fitted on the kept margin does reach the ties (page 6, 0.802 against 0.785; Recipe (2); S8). It is also the only place that states the claim without the qualifier, so a careful reviewer sees an internal contradiction.
- Minimal restoration (+27 chars): `whose ties no separable map of the stored probabilities reaches.`

### D3. "the baseline" in Limitations now points at the wrong baseline (page 12)
- The cut sentence "On Instacart every learner rung sits below the repeat-purchase baseline ($\nIptfBestMap$ ...)" came right before "the capped Instacart twins are better fitted ($\nISmdsFiveNraw$ raw at $c=5$, $\nIptfTwinGap$ below the baseline)".
- Removing it is right in itself: the fact survives on page 7 ("scores $\nIptfBestMap$, above every rung of both Instacart pairs"), in the Table 1 caption ("which no Instacart learner reaches") and as a tick in Fig. 1.
- New ambiguity: the nearest earlier "baseline" in the same sentence is now "popularity $\npopMAP$" (Santander). "0.016 below the baseline" can no longer be resolved on page 12 without going back to page 7, and it is the number behind the under-fitting argument.
- Minimal restoration (+16 chars): `$\nIptfTwinGap$ below the repeat-purchase baseline)`

### D4. Scope widened: "treating Santander's customer-months as independent" became "treating customer-months as independent" (page 12)
- The sentence now covers every bootstrap in the paper, including Instacart, whose rows are users × reference order, not customer-months. The old wording scoped the dependence caveat correctly. The new one is wrong for Instacart and leaves open which dependence the Instacart intervals ignore.
- Minimal restoration (+12 chars): `treating Santander's customer-months as independent`

Total restoration: about 85 characters, about 1.2 lines.

## Space: the page is not actually full
The renders show that the round cut more than the figures needed. The slack turned into whitespace:
- Page 5: Fig. 1 plus a 5-line paragraph and Remark 2, with about 5 to 6 lines of stretched vertical gap (Table 1 floated to page 6).
- Page 8: Fig. 2 (stacked) plus about 20 lines of text, then **about 9 empty lines** at the bottom; "Three learners" starts page 9.
- Page 12: the body ends with about 6 lines of stretched inter-paragraph space and a blank band below the Conclusion.

D1 and D2 add about 1 line on pages 6-8, which absorbs part of the page-8 gap. D3 and D4 add under 1 line on page 12, which has room. The restorations should not push the body to page 13; rebuild and check `end:body`. If they do, these cuts lose no evidence:
- page 7, Instacart paragraph: drop "(and no better at 200, \Supp{S8})" (about 33 chars). The same fact is stated with numbers in Limitations ("trained to \ntunedTmax{} rounds ... lowers its unweighted raw score ($\nTNraw$ at ... $T^*{=}\ntunedTstar$ against $\nINraw$)").
- page 12, Limitations: drop "the raw-margin arm is such a retrained pair, " (about 45 chars). Page 6 already says "a pair retrained with margins stored", and S8 says it is a second run.

## Other changes: checked, no defect
- **"Under the test-split protocol \nSnDead{} labels have no calibration positives." removed.** Still on page 9 ("the \nSnDead{} dead labels keep their raw scores"), in Table 1 (row "labels without calibration positives": 3) and in S3. Fine.
- **"The trained \Sm has \nSsatOne\% of its cells at exactly 1.0" removed from the ladder.** Still in Table 1 ("cells at 1.0 (%)": 16.6), in Fig. 2A (the 16.6% label) and in Limitations. The tie-residue claim keeps its support. Fine.
- **"as \cref{prop:odds} says" removed.** The median $b_j/\ln w_j=0.98$ still speaks for itself. No claim lost.
- **Instacart: "top-$K$ ... decided by how the sort breaks ties: the collapse is" became "collapse ... mostly a tie-breaking artefact of saturation (\Supp{S7})".** Same meaning, one restatement fewer. Better.
- **Repeat-purchase baseline: "with a recency tie-break and a popularity fallback" removed.** The full definition is in S8. The body no longer fully specifies the baseline, which is a mild reproducibility point but not an acceptance issue.
- **Fig. 2 caption: the legend text "Dashed: the shift fully realized; shaded: the inversion makes the ranking worse" removed, and "(triangle, drawn at the top of the axis)" became "(triangles)".** The stacked figure now carries these as in-plot labels ("shift fully realized", "inversion makes it worse", "at the bound" in the legend, "no cap: saturation"). Nothing is lost.
- **Mechanism: "survives every cell of the sweep: ... at all \ncapN{} caps ... and no cell sits at exactly 1.0 under any cap" became "holds at every cap on both datasets (\cref{fig:regime}A)".** "No saturation under any cap" survives in the caption of Fig. 2A ("no cell saturates under any cap") and in contribution 2 (l.73). Fine.
- **"(the case the selection rule of \cref{sec:dose} catches)" removed.** This is an improvement. The selection rule is evaluated only on MULAN (S6, S8), and nothing shows it catching the Santander $c=0.3$ case, so the removed parenthesis was an unsupported claim.
- **"above the uncapped unweighted model under the same calibrator ($\nNplIsoPrior$)" removed.** No claim depends on this comparison. The cap-versus-weight conclusion rests on the capped twin (same sentence), and 0.819 is still on page 9 and in Fig. 1. Acceptable.
- **Corel5k: "carries the dead-label half ... against the prior's" became "has 39 of 374 labels without calibration positives: the identity fallback gives 0.060, the prior 0.244".** Grammatical, numbers kept. Fine.
- **Selection rule: "keeps the per-label gains on genbase and enron" removed.** Contribution 3 says only "removes that harm ... and fails in 6 of 110 cells", which the remaining text supports. "It is not infallible: ... in 6" became "It fails in 6 of 110 cells, ending more than 0.01 below raw". Same content, now matching the contribution wording.
- **Wide grid: the numbers (τ>10 in 19 of 47, top value never, mean change 0.000) replaced by "changes little (\Supp{S8})".** This is a robustness pointer and no body claim depends on it. Acceptable.
- **Limitations: "the draws of \Supp{S7} reproduce the other rungs" became "the other rungs are stable, \Supp{S7}", and "further" became "more".** Same meaning.
- **Figures.** Fig. 2 stacked (page 8): every cap tick is labelled, panel B's x ticks no longer crowd, and the in-plot labels are legible at print size. This is a real readability gain over the side-by-side version (r9p-08). Fig. 1 taller (page 5): bar labels are legible. The cost is the whitespace noted above, not lost evidence.

## Verdict
**Net better, provided D1-D4 are restored.** The stacked Fig. 2 and the taller Fig. 1 are clearly more readable, and most cuts removed real restatements (plus one unsupported parenthesis). Two edits, however, now suggest that storing margins alone fixes the ties (D1, D2), and two added an ambiguity or widened a caveat (D3, D4). All four cost about 85 characters in total, and pages 8 and 12 have more than that in blank space.
