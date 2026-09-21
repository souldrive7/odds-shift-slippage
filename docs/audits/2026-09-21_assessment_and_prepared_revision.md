# 2026-09-21: assessment under the official ECIR form, refutation of the recurring objections, and the revision prepared for 2026-09-24

Nothing described here is applied to `publications/ecir/main.tex`. By the author's decision the body changes only
together with the fills of the replication, on or after 2026-09-24. No capped replication draw was read for any of
this: the five "outcome packages" are layout proofs with hypothetical categories and dummy numbers.

## 1. What was assessed

Five finished variants of the paper, one per hypothetical outcome of the registered replication (S1 the twin leads
everywhere and the start control is within the margin; S2 all within the margin; S3 mixed; S4 the weight leads on
Instacart; S5 the control still trails). Review form: the four viewpoints of the ECIR 2027 call (originality,
research quality, significance/contribution, relevance) plus the items of the ECIR 2020 form (clarity, interest,
significance, strengths, weaknesses, overall -3..+3, confidence, best paper, Findings), a legacy 0-10 score and an
acceptance probability. The scales are an assumption. Reviewers were told to be as severe as a real ECIR reviewer,
so these scores are not comparable with the earlier internal panels (about one legacy point lower).

## 2. Scores (25 independent reviews: opus x2, sonnet x2, Codex x1 per package)

| item | mean (SD) |
|---|---|
| originality | 3.12 (0.32) |
| research quality | 3.00 (0.28) |
| significance / contribution | 2.44 (0.50) |
| relevance to IR | 3.52 (0.57) |
| clarity | 2.20 (0.40) |
| interest to audience | 3.00 (0.57) |
| paper significance | 2.56 (0.50) |
| overall (-3..+3) | -1.00 (0.28): 23 of 25 at -1, one -2, one 0 |
| legacy 0-10 | 4.62 (0.44) |
| acceptance probability | 0.23 (0.07): opus 0.18, sonnet 0.21, Codex 0.33 |
| Findings supported | 25 of 25 |

Between packages the legacy mean runs from 4.30 (S2) to 4.80 (S3); the test-retest difference of one model on one
package is 0.22 (opus) to 0.44 (sonnet). The outcome of the replication does not decide the verdict.
The change that would most raise the score is "evidence" in 19 of 20 Claude reviews.

Weakness themes (105 weaknesses, readers out of 21 Claude reviews): single runs / training variance 20; density 19;
external validity and a title that generalises 17; registered result null or mixed 14; thin theory 13; budget
confound 13; Instacart below the repeat-purchase baseline 10; customer non-independence 7; diagnosis only 6;
library default 5; cap selection 2; registration compromised 2.

## 3. The ten recurring objections, checked against the paper and the repository

Each objection was checked twice, once by a side told to refute it and once by a side told to defend it. None stands
whole and none falls whole (one side called "the only registered comparison is a null" refuted). Facts established:

- Training variation: the replication retrains both arms in five draws in each of three settings on two datasets
  (30 models), the start control is retrained in the same five Santander LightGBM draws, and there are six uncapped
  Santander draws, three uncapped draws per dataset for the calibrated twin gap, and MLP seeds 42-44. The registered
  intervals resample clusters (customers, users), not rows. The plan (section 8) registers the contrast between the
  SD over draws and the within-draw bootstrap SE. No trainer subsamples rows or columns, so a seed moves only
  histogram bins. What is true: every capped setting outside the replication is one run, every bootstrap holds both
  trained models fixed, the draws overlap by about 81%, and no booster is seed-replicated.
- Library default: XGBoost's default start IS the weighted prior and its capped arm still trails its twin (+0.0034);
  a weight shared by every label saturates 11% of cells; the leaf optimum saturates a single tree.
- Budget: T = 60 and eta = 0.05 were inherited from the released artefact; the longer-training leads are not
  monotone (+0.0008 at T = 300, +0.0021 at T = 600) and both intervals exclude zero; on Instacart longer training
  raises the saturated share from 19.4% to 25.1%. The magnitude of the registered capped gap is budget-dependent.
- Eleven benchmarks: the twin leads 20 cells, the weighted arm 8, 27 are inside the margin; the largest leads are
  +0.059 against -0.026. "Minority" is right for 8 of 55 collapse cells and 13 of 33 positive-slippage cells.
- Table 1 against the draws: the full-data Instacart reference (+0.0389) is 1.1 to 1.9 times the draws of the S1
  package and in the same registered category; on a mixed outcome it will sit outside the draw range and needs a clause.
- Cap selection: the rule reads the weighted arm's validation rows only; the plan registers Experiment B, which
  re-selects the cap within each draw, and an own-cap secondary. The body does not say so.
- Two real defects found on the way: the main text never says how features are built, and `F^0_j` (the twin's
  trained logit) against `F_{0j}` (an initial score) differ only by where the 0 sits and were misread twice.

## 4. What was prepared, and what each piece was measured to do

Prepared patches (kept outside the repository, with the project records; SHA-256 prefixes): `patch_body_b.py`
c5f09f29, `patch_body_b2.py` a81ba683, `patch_body_b3.py` c9002248, `patch_body_b4.py` d9aef600,
`patch_body_b5.py` d0684ca9, `apply_fig2_per_label.py` 80402a78, `make_outcome_packages.py` f65dce28. The order
of application and the skip list per outcome are in `APPLY.md` beside the final packages.

Applied in the prepared version:
- Figure 1 prints the denominator of every percentage ("= 23% of the 0.690 gap", "0.117 (gap to the twin 0.690)",
  "in-sample ref. 0.786"). A nine-reader skim test: with the denominator printed readers name it (3 of 3), without
  it they cannot (0 of 3).
- Table 1 is grouped by regime and carries the direction in each row label ("(+: worse than promised)",
  "(+: twin ahead)"). The grouping halved the sign complaint (7 of 10 readers to 7 of 20); a one-sentence summary of
  the convention in the caption was itself quoted as a misreading by six readers and was removed.
- Eight answers from section 3 in the body (the families of retrained replicates; the registered secondary that
  re-selects the cap; the longer-training intervals and the opposite direction on Instacart; the eleven benchmarks
  with the regime before the counts; the repeat-purchase baseline built from a feature every learner gets;
  "descriptive" beside the six-draw share; "(b) and (c) are vacuous, Proposition 2(ii) binds instead"; a pointer
  to the features), the four start contrasts of Section 6 numbered, one name for the promised shift, one clause on
  the classical score normalizations, the evidence tier beside the headline numbers, and the theorem saying in
  words that the initial score is not the trained twin logit (no symbol renamed: the supplement's proofs are
  derived from the arXiv version).
- All five packages end the body on page 12; check_claims, verify_numbers and check_release_safety pass on the
  patched tree.

Measured and not applied:
- Contributions reordered to lead with the matched contract: 7 of 10 paired readers prefer the original order,
  which follows the three questions of the paragraph above it.
- A forward pointer from the contributions to the recipe: about 8 lines (it reflows two pages).
- "The departure is not one library's default" as a sentence or as a caption clause: about 5 lines.
- The denominator sentence in Figure 1's caption instead of inside the figure: about 3 lines.
- Cutting the MLP slippage sentence, the float64 check, the XGBoost default numbers and the MLP saturation note:
  saved no line, and the paired readers noticed every loss.
- Thirty restructuring proposals were judged by three readers. Unanimously rejected: moving the registered verdict
  into a new Section 3, moving the eleven benchmarks out of the Limitations, splitting Section 6, moving Related
  Work, ending on the decision.

Layout facts worth keeping: line costs are page-break cascades, not word counts (a four-word pointer on page 4 cost
five lines); only cuts on the last two pages buy a line at the end of the body; a macro followed directly by a
word swallows the space (`\nRoundsTThreeZeroZeroGap at` printed "+0.0014]at"; write `{}` after it).

## 5. Verification

- Previous version against the first revision, paired and blind: 8 of 10 prefer the revision (clarity 8, contribution
  6, significance 4 with 5 "neither").
- Version at the start of the day against the final revision: 10 of 10 prefer the revision, 9 call the margin
  moderate, decision impact moderate in 6 and marginal in 4.
- Independent scores of the revision did not move: clarity 2.00 against 2.20, legacy 4.57 against 4.62, acceptance
  probability 0.21 against 0.23, overall -1 from all ten. A paired comparison detects these gains; absolute scoring
  does not, because the defects every version shares dominate it.

## 6. What this says about the decision

Presentation is no longer the binding constraint. Significance and contribution, the two lowest items after
clarity, did not respond to any change of wording or structure; every panel and both meta-reviews name evidence.
Without new training, the evidence that can still be added is the per-draw, per-cap range of the promised shift and
of the slippage from the arms of the registered draws (`code/capsel_draw_slippage.py`, fixed before T_a, deviation
C42 (j)). Whether to register an extension after T_a is the author's decision, to be taken on the results.

## 7. Addendum (same night): what is fixed before T_a, what exists unused, and what new evidence would be worth

- Fixed before T_a (deviation C42 (k), commit 9cb521a, pushed and time-stamped): the reading of precision@7, recall@7,
  NDCG@7 and rare-tercile recall@7, which the registered analysis already writes per draw for both calibrated arms
  (`code/capsel_secondary_metrics.py`, runbook section 2d). The decision stays on MAP@7.
- The call for full papers of ECIR 2027 says "Appendices count toward the page limit" and names no channel for
  supplementary material; the submission form has a single file field. The supplement, which holds the proofs,
  therefore reaches a reviewer only through the anonymous repository. The main text says "a separate PDF" and never
  says where; the closing line should. Topics on the submission: Recommender systems, Machine Learning and Large
  Language Models for IR; "Evaluation research" is available and fits the matched protocol and the registered replication.
- Evidence that exists in the repository and is absent from the 12 pages (read-only inventory): the selected-cap pair
  retrained on a second workstation (+0.0158 [+0.0148, +0.0169] against +0.0156); the square-root arm retrained twice
  with identical files, which the text calls "one run"; three-draw standard deviations on both datasets; three MLP
  seeds with the same rung order; the other top-K measures agreeing in sign in 13 of 15 and 15 of 15 headline
  differences; the bound of Theorem 1(b) holding for every label at every cap of all three boosted pairs; the
  registered stacker's interval. Prepared as `patch_body_b6.py`; measured line costs are in `APPLY.md`.
- `oddslip.audit()` and `python -m oddslip.audit <twin dir> <weighted dir>` were written in an isolated worktree
  (`audit_function.patch`, 19 tests pass). On the released selected-cap pair the command returns the paper's numbers:
  twin minus weighted +0.0156, 18 labels beyond the step budget, slippage -0.152 on all test rows.
- Rehearsal with HYPOTHETICAL result sentences and dummy numbers (three paired readers per variant, against the same
  base): a registered capped five-draw comparison on ten public benchmarks is preferred 3 of 3 with a moderate margin,
  +0.6 on the 0-10 scale and the overall grade from 0 to +1 in the paired reading; a registered T = 300 repeat over the
  five Santander draws is marginal (+0.17, one reader saw no difference); five non-overlapping folds marginal (+0.30);
  all three together no better than the first alone. Independent absolute scores did not move (n = 4 per arm).
- A "lean" variant that bought a worked example of Definition 1 by cutting the survey of calibration implementations,
  the Wasserstein corroboration and the detail of the square-root paragraph lost 2 to 1: readers want the worked
  example and punish the loss of evidence more. Not to be applied; the worked example needs another way to be paid for.

## 8. Addendum of 2026-09-22: the narrative layer, and the assessment form

- From here on mock reviews use a calibrated form ("score as a typical careful programme-committee member would, use
  the whole scale, about one full paper in four is accepted") and not the instruction to be severe, which had put every
  score of 2026-09-21 about one legacy point below the earlier panels.
- Of 150 "read twice" reports collected over all rounds, 87 concern a direction, a sign or a denominator (Figure 1
  labels 43, Table 1 rows 30, the sign-rule sentence 9, Definition 1's sign 5) and 14 the clash of `F^0_j` with `F_{0j}`.
  Readers do not lose the argument; they lose track of three signed quantities with three conventions.
- A narrative layer was prepared on top of the prepared revision (`patch_narrative.py`, outside the repository). It
  changes no claim, number or piece of evidence: directions are said in words in running text and the magnitude is
  printed without its sign by a helper that strips the sign from the macro (tables and figures keep their signs; every
  stated direction is asserted against the sign of its macro); the three questions of the Introduction point at their
  sections; Definition 1 is followed by a three-number example, paid for by two clauses that Related Work repeats; the
  most-quoted long sentences are split into one claim each; "We propose an audit, not a recommender or a repair."
- Blind test against the prepared base under the calibrated form: 8 of 8 paired readers prefer the narrative version,
  clarity +1 on the 1-5 scale in every pair, +0.46 on the 0-10 scale, no factual contradiction found. Independent
  scores, six readers per version: overall -0.17 -> +0.50 (from [-1,-1,0,0,0,1] to [0,0,0,1,1,1]), legacy 5.32 -> 5.70,
  acceptance probability 0.29 -> 0.37, research quality 3.50 -> 3.83, clarity 2.17 -> 2.33. It is the first change of
  this project that moved independent absolute scores, at about 1.6 standard errors: suggestive, not conclusive.
- Four blemishes the readers found in the first narrative draft were fixed afterwards and are not re-tested: the
  novelty contrast of the Introduction had been cut too far; an unsigned magnitude stood beside a negative interval;
  the sign rule had lost "unless both arms are named"; "intervals clear of zero" had replaced a direction.
- Layout: pages 2 to 4 sit on a cliff. One extra line there moves a float and costs about eleven lines at the end of
  the body; the narrative layer as saved costs about one line in total.

## 9. Addendum of 2026-09-22 (later): confirmation of the narrative layer, the two review forms, and the significance layer

- The corrected narrative layer was page-measured for all five hypothetical outcomes; with the skip lists recorded in
  `APPLY.md` every one ends the body on page 12. Confirmation on 12-page builds against the prepared revision: 6 of 6
  paired readers prefer it, clarity +1 on the 1-5 scale in every pair, +0.42 on the 0-10 scale.
- Two forms, one paper (final narrative S1, three readers each): calibrated form overall -0.33, legacy 5.17,
  acceptance probability 0.31; severe form overall -1, legacy 4.97, probability 0.23. Neither form is validated
  against real decisions of the venue (base rate 23%). Rule: the calibrated form for comparisons between versions,
  and both forms quoted side by side whenever prospects are discussed.
- Asked what would raise significance and contribution without new experiments, six reviewers agreed: sell the
  instrument and not the verdict; make the audit a named deliverable a practitioner can run; name the assumption of
  practice that is overturned. (A fourth suggestion, to present the start as the finding, is excluded: no causal wording.)
- `patch_significance.py` (outside the repository, applied after the narrative layer): contribution 1 names the
  instrument and what it needs; contribution 3 becomes "the matched-twin audit, in three tiers by cost" and absorbs
  the supporting findings; the Introduction names the two assumptions that are audited (free to apply, free to invert);
  Section 6 and the Recipe carry the name; the eleven-benchmark paragraph keeps its closing argument. No result,
  number, registered sentence or Recipe step changes.
- Test against the narrative version under the calibrated form: 9 of 9 paired readers prefer it (contribution 7 of 9,
  significance 7 of 9, clarity 8 of 9), +0.32 on the 0-10 scale; the form's significance / contribution item did not
  move in any pair (3 against 3), and six independent readers per version show no movement either (2.50 against 2.17,
  inside the noise). Framing makes the deliverable legible; it does not change how much the deliverable is judged to weigh.
- Six of nine readers read the draft's sentence "logit adjustment and prior-shift corrections promise a shift in the
  same way" as a claim of demonstrated scope. It was replaced by "nothing in its construction is specific to class
  weights, which are what we test". The plain statement of scope that the draft had dropped was restored.
- What is left for significance and contribution is evidence and artefact: the registered capped comparison on ten
  public benchmarks (the only lever that moved a paired overall grade in rehearsal), the per-draw ranges and the
  other top-K measures of the registered draws (fixed before T_a), and `oddslip.audit` in the repository behind the
  paper's address.

## 10. Addendum of 2026-09-22 (later still): the scope layer, and the list-level check

- Prepared outside the repository as `patch_scope.py` and `make_fig_scope.py`, applied after the narrative and
  significance layers. A strip of the 55 learner cells of the eleven public benchmarks (uncapped single runs) is
  stacked inside Figure 1's float, showing the weighted arm shipped three ways against its twin: as trained, after
  the analytic inverse, and with both arms calibrated per label. The ECIR build of Figure 1 then shows the Santander
  panel only, which is what pays for the strip. The External-validity paragraph is rewritten around it, and one
  clause says what the twin costs. Every number is a re-aggregation of `mulan_dose_response.json`: no model is
  trained, no metric is computed on any draw of the frozen replication, and the third row is asserted against
  `mulan_twin_decision.json`, the counts the body already prints.
- The reading it adds: the textbook recipe, the documented weight and then its inverse, trails the twin by more than
  the margin in 28 of 55 cells and leads in 11 (mean gap +0.025); with both arms calibrated, in 20 and 8, with 27
  inside the margin. The direction varies by dataset and learner.
- Paired test under the calibrated form: 9 of 9 readers prefer the scope version, margin moderate in every case;
  significance and contribution better in 9 of 9; the form's significance / contribution item moves +1 in every
  pair, the first change in this rehearsal that moves that item at all; overall recommendation +1 (one +2).
  Independent absolute scores move inside noise as always (overall -0.50 to -0.17, legacy 5.22 to 5.27).
- Costs the readers named, and what was done: the strip's legend overprinted its own annotation (fixed: the marker
  key is a key row inside the strip); the square-root axis was unexplained (fixed on the figure's own axis line);
  Figure 1 loses the Instacart decomposition (not restored: two panels plus the strip cost about six lines, and a
  caption pointer costs 5.2 because one caption line moves the float; the numbers stay in Section 3, Table 1 and
  Supplement S8); the paragraph lost two counts (the slippage-sign count, 13 of 33 cells, is restored); "hence a
  twin and not a default" and the quoted maximum +0.416 read as more than exploratory single runs support (both
  reworded or dropped); a cross-reference said "below" for a figure seven pages above (fixed).
- A second round on the fixed build: 3 of 3 paired readers confirm both defects gone and prefer the fixed build,
  and all three ask for larger type in the strip, which was restored at no page cost. Three further readers, each
  reading only the fixed build and asked for presentation defects alone, agree on four more, all now repaired: the
  count column wrote "weight" where the paper's "weight" means the class weight (now "weighted"); nothing on the
  figure said which side of zero favours which arm (the axis line now says "right = twin ahead"); the paragraph
  reported two counts of the three-way split in one clause and three in the next (now three in both); and the
  denominator dropped from 55 to 33 without saying that those are the boosted cells (now said). Their remaining
  findings are about Figure 1's upper panel and predate this layer: two bar conventions on one axis, the
  unexplained popularity tick, markers that land on bar ends, and a caption whose bold lead carries three claims.
- Page cost with the narrative and significance layers and E1 dropped, measured on the outcome packages with dummy
  fills: 0.1 lines over page 12 for "control still trails", 0.6 for "all within margin", 1.2 for "twin everywhere,
  control within", 1.5 for "weight leads on Instacart", 2.6 for "mixed". The synthetic-study sentences and
  Theorem 1(c) as a pre-training check cost about four lines each and are not recommended.
- Applied end to end at this commit in a throwaway worktree: one call of the prepared `apply_layers.sh` gives a body
  that ends on page 12 with placeholders unfilled, `make_ecir.sh` all checks passed, `check_claims` 8 claims,
  `verify_numbers` OK, `check_release_safety` 0 matches.
- List-level check (`list_level.py`, released Santander pairs, full-data arms only, deployment protocol): uncapped
  and raw, the weighted arm gives 48.7% of its top-7 slots to the rarer half of the labels against the twin's 6.0%
  and reaches recall@7 0.769 against 0.585, paying for it in MAP@7; at the selected cap it does not (0.185 against
  0.725 raw, 0.077 after the inverse, 0.540 against 0.752 once each arm is calibrated). This is the territory the
  body declines to enter, so nothing is added there now: the pre-specified per-draw rare-tercile recall of deviation
  C42 (k) runs on the analysis day, and only a result that agrees in direction would justify one registered sentence.
