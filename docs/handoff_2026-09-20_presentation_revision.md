# Handoff 2026-09-20: presentation revision of the ECIR body (deviation C41 (m))

Read this after `docs/handoff_2026-09-19_start_control.md`. Title and abstract are the frozen text of cd985c2.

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

## Open items for the fill on 2026-09-24 (pre-existing, not caused by this revision)
1. `code/fill_case_sentences.py`: the R2 branches of `recipe_verdict` and `fig3_title` say "in at least one setting",
   which plan section 10 excludes, and the R1/R4 branch says "in every draw of every setting", a cross-setting
   statement allowed only when all three settings share a category. Resolve by the plan's wording at the dry run
   and record it (extends C41 (d)); the script itself is not to be edited before the freeze.
2. The filled Conclusion clause carries no utility scope, while the case-sentence guide asks for one.
3. `supplement_extra.tex`: `\ref{tab:capsweep_santander}` and `\ref{tab:capsweep_instacart}` have no `\label`.
4. The filled page has no spare line; the length of the registered sentences decides whether further cuts are needed.
5. Author decisions still open: whether the title and abstract change (a length-controlled abstract with the terms
   defined in apposition won a blind abstract-only comparison 4-0 but adds a line to page 1), and the anonymous
   mirror refresh (about 10-01, new repository and slug).
