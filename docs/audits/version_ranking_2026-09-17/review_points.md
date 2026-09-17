# Blind version ranking and the review points it produced (2026-09-17)

Purpose: keep what reviewers valued and what they attacked across the ECIR drafts, so a combined version keeps the
first and answers the second. Scores are simulated reviews (LLM agents acting as ECIR PC members), not acceptance
estimates; differences of 0.25-0.5 are within noise.

## 1. Method

- Ten distinct ECIR main PDFs produced since 2026-09-13 (a0b02fd and b53eb3d have identical text and count once;
  arXiv PDFs excluded). The 09-13 PDF lives outside the synced Drive folder and was rebuilt from commit c193aaa
  (679,953 bytes against the original 679,999).
- Blind full reads: two reviewers per version (IR/recommender persona, methodology persona), random codes, body pages
  1-12, seven criteria 1-5 and an overall score 1.0-5.0.
- Comparative reads: two area-chair agents read pages 1-3 and 12 of all ten versions in two different orders and
  ranked them.
- Final score = (mean full-read overall + mean comparative score) / 2.
- PDFs in rank order: Drive `ecir27_pdf/ranking_2026-09-17/`.

## 2. Ranking

| Rank | Version | Final | Full read (overall / criteria mean) | Comparative (AC1 / AC2) |
|---|---|---|---|---|
| 1 | 09-17 f1e97e3 (draft C''') | 3.06 | 2.50 / 2.79 | 3.50 / 3.75 |
| 2 | 09-17 4ee1b21 (draft C''') | 3.06 | 2.50 / 2.79 | 3.50 / 3.75 |
| 3 | 09-16 b53eb3d (= a0b02fd) | 2.88 | 2.75 / 3.00 | 2.75 / 3.25 |
| 4 | 09-15 submission build (source 834685b) | 2.88 | 2.75 / 2.93 | 3.25 / 2.75 |
| 5 | 09-13 c193aaa (rebuilt) | 2.81 | 2.75 / 3.07 | 3.00 / 2.75 |
| 6 | 09-16 92cbfe8 | 2.81 | 2.50 / 2.93 | 3.00 / 3.25 |
| 7 | 09-17 327ae42 (U1) | 2.75 | 2.50 / 2.93 | 2.75 / 3.25 |
| 8 | 09-16 df05681 | 2.69 | 2.50 / 2.86 | 2.75 / 3.00 |
| 9 | 09-14 ecir27_full | 2.69 | 2.50 / 2.86 | 3.00 / 2.75 |
| 10 | 09-14 EasyChair paper_75 | 2.69 | 2.50 / 2.86 | 3.25 / 2.50 |

Word and number counts (numbers = decimals, percentages and integers of three or more digits):

| Version | Abstract words | Abstract numbers | Body numbers (pp. 1-12) |
|---|---|---|---|
| f1e97e3 | 263 | 7 | 351 |
| b53eb3d | 354 | 15 | 390 |
| 09-15 build | 340 | 8 | 342 |

## 3. Points reviewers valued

### Across all versions (full reads)
- Matched weighted/unweighted pairs that differ only in the weight; the decomposition adds up across figure, table
  and text.
- Dead-label takeover under the identity fallback (Prop. 3 / Remark 2), the prior fallback, and the survey of
  calibration implementations: the most often named concrete, practical finding.
- Theory that is simple, checkable and tied to an observed failure (step budget under a cap, saturation ties,
  separable-map limits).
- Honest reporting: negative results (calibration hurts unweighted models, the selection rule fails in some cells),
  bootstrap intervals, pre-registered plans, stated limitations, code and library.

### Specific to versions
- **f1e97e3 / 4ee1b21 (comparative reads, both ACs ranked them first):** one formal signed quantity defined early
  (Definition 1, Eq. 1); the link to IR result merging and score normalization; a decision rule in the conclusion
  (keep a weight only if it beats the same-cap twin under the same calibration protocol); explicit statement that
  the paper proposes neither a recommender nor a repair method; tight scoping ("with a twin", "uncapped boosters");
  per-label affine normalizations named as untested.
- **b53eb3d:** the closest-work paragraph (Caplin et al.; Byrd and Lipton: "neither measures what a per-label
  weight does to a ranking across labels, which is what a top-K system ships"); the table of four questions and
  answers; the Limitations defence that the twin still leads at the validation-selected cap; "the arms differ only
  in w_j, so the contrast measures the weight".
- **09-15 build:** "a measured residual rather than a cause"; "two mechanisms we can bound feed it" (cap ->
  unrealized shift; no cap -> saturation ties); "an association rather than a proven condition"; "Per-label
  monotone maps are known; what is new is the source of the distortion, the fallback that decides between dead-label
  takeover and repair, and the selection by the deployed metric"; Limitations stating that the bootstrap treats
  Santander customer-months as independent; the validation-fitted repair value.
- **09-13 build (highest full-read criteria mean):** "the pairs test the mechanism, not the weight's cost in a tuned
  recommender"; a crisp definition of slippage.

## 4. Points reviewers attacked

### Common to every version (not fixed by any rewrite so far)
- Density: numbers in nearly every sentence, coined terms (rung, twin, arm, cell, dead label, tie residue), heavy
  reliance on the supplement.
- Stress case: weights up to 8.2M, 60 trees, float32 saturation; "mostly a numerical/configuration artifact".
- Weak learners: every Instacart model below a repeat-purchase baseline; unweighted Instacart MLP fails to learn.
- Expected lesson: "don't weight, or calibrate per label"; theory "elementary".
- Single runs; bootstrap holds models fixed.

### Specific to versions
- **f1e97e3 / 4ee1b21:** slippage "has no predictive or diagnostic value" because the text says it does not predict
  whether the inversion helps and the decision rule does not use it (IR persona gave novelty 2); capped comparisons
  post hoc and single-run; "9 of those 11" in the abstract refers to nothing.
- **b53eb3d:** 354-word abstract with 15 numbers, including the stacker and a post-hoc split; title "Diagnosing and
  Repairing" against a conclusion that the weight is not worth keeping; "at least half in 2 of 11" used like a
  threshold; unscoped "never ahead". Printed errors verified in the 2026-09-17 re-audit (the "60 rounds" clause,
  the Table S-P description, "(odds-shift)", the Hu/Abdollahpouri characterization).
- **09-15 build:** repair framing whose novelty looks like a fallback on known calibrators; unsigned "slippage is
  the major part", later contradicted by negative slippage under caps; Recipe (1) recommending a common weight,
  later contradicted by the registered T5 result; "odds-shift" in the abstract; predates the registered T-series,
  G1a, G3a and P4 results.
