# Handoff 2026-09-20: presentation revision of the ECIR body (deviation C41 (m))

Read this after `docs/handoff_2026-09-19_start_control.md`; the findings of all review rounds of the day, and what each registered outcome will require, are in `docs/audits/2026-09-20_review_rounds.md`. Title and abstract are the frozen text of cd985c2.

## What changed
A presentation revision of `publications/ecir/main.tex`; no number, macro, theorem, definition, placeholder or
registered sentence changed. The full list is deviation C41 (m) in `prereg/deviations.md`; Supplement Table S-P row P34
points to it. In short: the Introduction states three questions (measurement, diagnosis, decision) before the findings
and names the configuration studied as it ships; "promise" is kept only as the name of the first component of
equation 1; the sketch of Theorem 1(c) starts from the shared start; the Recipe lists its audit sub-steps inside
step (1), with step (2) and `[RECIPE-VERDICT]` untouched; Section 3 carries the float64/float32 saturation shares of
the retrained margin pair again; Figure 1's first-row label separates the raw score from the calibrated twin.

## Why
Four blind full-paper reviews (two per version, scale 5 = borderline, 7 = clear accept) put the frozen version at
4.6 and 5.6 and a restructured draft at 4.4 and 5.1; the difference is inside reviewer noise. The reviewers agreed on
four reject reasons: (1) the headline collapse reads as "weights fail" although the paper's own controls show a start
and budget boundary condition; (2) decisive four-digit differences are single runs and the registered replication
was still a placeholder; (3) density and terms used before they are defined; (4) Figure 1's twin label was read as
the bar value by two reviewers. This revision answers (1), (3) in part and (4); (2) can only improve with the
registered fills after the analysis freeze.

## Rules learned in this round (keep)
- Page cost is lumpy: floats move, so one added line on pages 1-2 can push six lines past page 12. Every wording
  change needs the filled layout mock; line estimates were wrong every time. Cuts near the start only help together
  with cuts on pages 11-12.
- Do not renumber the Recipe: plan section 11 and the case-sentence guide anchor the verdict to "Recipe step 2".
- Never write the coined compound of the first public title in a heading or a prominent sentence. The anonymity
  check of `make_ecir.sh` screens only its two-word form. The supplement's paragraph P4 still names the registered
  share with that compound (pre-existing; decide before the mirror refresh).
- Saturation is "not by the cast", never "not by rounding"; the float32 and float64 macros of the margin pair stay
  in one sentence (claim `saturation-same-pair`).
- Theorem 1(a) is a sufficient condition: never "only if the residual is the same".
- The Instacart start control is "not registered (dated)", the supplement's vocabulary; "unregistered" was removed
  from the body once already (C40 (f)).
- Wording about the start stays non-causal: "what we measure is the weight's cost under its start and its budget".

## Tried and left out (the filled twelve pages overflow in every wording tried)
An answer sentence to the third question in the Introduction; a role sentence for Section 5; a public-benchmark
clause in Section 6; full rewrites of Contributions 2 and 3; a three-paragraph Conclusion; a Section 3 summary
sentence; a lead-in to Theorem 1; five run-in heads in the Limitations.

## Sentence-level round (deviation C41 (n), same day)
A second pass went through all 198 sentences (167 kept, 5 deferred to the registered outcome, 26 edited) and was
checked by two blind full-paper reviews, a paired comparison, an adversarial audit, a reproducibility audit and a
regression guard. It corrects three pointers (Supp. S8, not S7, for the single-precision and margin-pair statements;
Supp. S7, not Table 1, for the inversion at the selected cap), reports the customer-grouped split in the Limitations as
check T3 requires, defines training budget, start rule and N0 in Section 2, and removes ambiguous pronouns and bare
numbers. Blind scores: 4.7 before, 4.9 after, both weak reject for content reasons (single runs, overlapping draws,
the margin's justification, dependence on the released budget and the default start): wording will not move the
decision; the registered fills may.
Keep: the registered word of the tail-utility outcome is "indeterminate" (C25), never "inconclusive"; the Section 3
start paragraph must end with the Instacart sentence before `[START-CONTROL]`; "deployable" in the repeat-purchase
sentence is load-bearing; the achieved power 1.00 belongs to the PSP@7 contrast only; Supp. S9 calls the step cap,
not the overshoot, a heuristic; S7 = cap sweeps and the other material the body refers to, S8 = additional results,
S9 = proofs. The abstract still says "budget" where the body now says "training budget" or "step budget".
Left out for the page or for want of a macro: the quartiles of W0's realized share, the tie-rule sensitivity, the
twin's own gain from a cap, a definition of Delta next to its first use, a two-decimal float32 saturation share.

## Slippage intervals and the panel on the official V3 (deviation C41 (o), same day)
A six-reader panel on V3 gave 5.4 and 5.6 overall (borderline to weak accept), clarity the weakest axis (4.2, 4.3). What
followed, with the title, abstract and keywords untouched:
- `code/slippage_bootstrap.py` and three `*_slippage_bootstrap.json` files: intervals for class-weight slippage in the
  11 capped settings with a twin (released full-data arrays, evaluation rows resampled by customer on Santander and by
  row on Instacart, both models fixed, B = 2000; computed twice, identical). The author decided to report them before
  they existed. All 11 exclude zero; Instacart at c = 5 only just ([-0.0030, -0.0002]). Section 3, the Limitations and
  Supp. S8 (new table) say what the interval does and does not carry. The W0 arms have no interval: their arrays sit in
  the replication's directories, which stay closed until the analysis freeze.
- Table 1 carries its sign conventions in the row labels; Figure 2 says "step budget"; "six uncapped draws" against
  "five capped draws" (the five reuse the row subsets of five of the six; never call them new); "prior fallback" named
  at its definition; "identity (pass-through) fallback"; "the two summing to it"; "across caps".
- Measured, not applied: the five category names in Section 6 (about one line over even with a paying cut); an index
  sentence for the supplement in Section 2 (six lines over in every wording: page 3 has no slack at all).
- Abstract: a 256-word rewrite that dropped the Instacart clause lost blind to the frozen text with both readers
  (dropping the unfavourable run reads as selective; "rare-label test" is readable without the body, "tail-utility
  test" is not). The frozen text plus four small edits ("training budget" twice, "in single full-data runs" moved to
  the head of the start clause, "whose outcome the paper reports") won a blind pair against the frozen text by a slight
  margin with both readers. It waits for the author's approval; nothing is applied. Keep the theorem sentence of the
  frozen text: both rewrites of it read worse.
- An adversarial audit of the change stopped "five new draws", an interval claimed for "every capped setting", an
  overfull supplement table, and a silent fall-back from the customer to the row bootstrap in `make_tables.py`.

## Thirty blind reviews of V1 to V5 and the round that followed (deviation C41 (q), 2026-09-21)
The author suspected that an older version was better ordered. Each of the five versions was read by six independent
blind readers who saw that version only (two opus, two sonnet, two runs of another vendor's model; one rubric with an
added axis for coherence and polish). Overall means 5.45, 5.65, 5.38, 5.58, 5.55 for V1 to V5, reader standard deviation
0.5 to 0.7: no version is better than another within reader noise; only the experiments axis rises monotonically
(5.32 to 5.88). Nearly every reader found the SAME defects in all five versions, so the defects, not the choice of
version, are the target. Done in this round: the Section 6 sentence on the registered third reading now states the
registered implication ("the inverse does not pay below a realized share of one half ... held under caps"; the
after-the-fact count, 8 of 11, is in the T4 paragraph of the supplement); Figure 1's caption says its components are
shown rounded; the supplement no longer calls overlapping 90% draws independent; the sketch of Theorem 1(b) says the cap
acts before the learning rate; Section 3 gives the range of the uncapped slippage over the six registered draws (+0.49 to
+0.64, from the existing file); a customer bootstrap of the capped Santander twin comparisons (new script, two result
files, 24 of 24 verdicts unchanged) is reported in the Limitations and Supp. S8; S8 opens with an index of its contents.
Rules learned: never attach a count made after the results to the word "registered"; the registered T4 rule is an
implication and held for the 2 qualifying pairs; two 90% draws share 81% of the TRAINING rows (90% of each other), not
"81% of their rows"; the numbers gate rejects hand-typed figures in the supplement too, so every new figure needs a
macro; Section 2 on page 3 and the paragraph ends of Sections 3, 6 and 8 have no spare line, so edits there must be
word-neutral. Still open for the revision after the analysis freeze (they need page space): one name for the
shifted-twin quantities across Figure 1 and the text, a small table for the four start contrasts of Section 6, fewer
repetitions of the single-run caveat, more specific supplement pointers than "(Supp. S8)", and the F^0_j / F_{0j}
notation of Theorem 1 (the theorem statement is frozen until then).

## Open items for the fill on 2026-09-24 (pre-existing, not caused by this revision)
1. `code/fill_case_sentences.py`: four branches say "at least one setting", which plan section 10 excludes:
   `recipe_verdict`'s R2 branch and its fallback R5 branch, `fig3_title`'s R2 branch, and `repl_result`'s
   protocol-disagreement caveat (which also adds the phrase to the sentence plan section 12 pre-writes); and the
   R1/R4 branch says "in every draw of every setting", a cross-setting statement allowed only when all three
   settings share a category. Resolve by the plan's wording at the dry run
   and record it (extends C41 (d)); the script itself is not to be edited before the freeze.
2. The filled Conclusion clause carries no utility scope, while the case-sentence guide asks for one.
3. `supplement_extra.tex` uses `\ref{tab:capsweep_santander}` and `\ref{tab:capsweep_instacart}` without defining
   them; the labels live in the generated `supplement.tex` ahead of the inlined S8, so the references resolve in the
   built PDF (no "??" in it) and only a standalone compile of `supplement_extra.tex` would fail. No action needed.
4. The filled page has no spare line. Outcome-specific layout proofs with hypothetical categories (no draw read)
   fit twelve pages when all settings share a category; the mixed case (R1, R4, R5) runs one line over. Safe cuts
   for that case: the Related Work clause "the order our comparison keeps: calibrate each arm, then compare", then
   the Conclusion's restatement of the weighted-prior sentence.
5. Outcome-dependent wording (reassessed per hypothetical outcome, reports in the Drive folder
   `ecir27_pdf/outcome_scenarios_2026-09-20/`): the abstract's start sentence and its last-but-one sentence, the last
   sentence of Contribution 3, the Section 6 sentence on the twin's full-data lead over W0, and the Conclusion's
   "on Instacart the twin still leads (single full-data runs)" each need one of the pre-drafted replacements once the
   category is known; none may be chosen before the analysis freeze. Every number keeps its regime (capped or
   uncapped) and its evidence tier (one full-data run or registered draws) in the same clause.
6. Independent of the outcome, to be decided by the author: in Section 3 the `[START-CONTROL]` sentence follows the
   Instacart sentence, so "the same weight" can be read as covering Instacart, whose capped W0 gap (+0.0163) is
   outside the margin; moving the Instacart sentence before the Santander LightGBM W0 sentence costs no line.
7. Author decisions still open: whether the title and abstract change (a length-controlled abstract with the terms
   defined in apposition won a blind abstract-only comparison 4-0 but adds a line to page 1), and the anonymous
   mirror refresh (about 10-01, new repository and slug).
