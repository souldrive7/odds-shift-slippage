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

## 5. Round 2: the combined draft C4 against versions 1, 3 and 4 (2026-09-17)

Draft C4 (branch `ecir27-c4-merge`, commit 26884da) combines f1e97e3 (version 1), b53eb3d (version 3) and the 09-15
build (version 4). Four blinded PDFs; one full read per persona per version; two area-chair agents read all twelve
body pages of the four versions in two orders (round 1's area chairs read pages 1-3 and 12 only, so the rounds are
not directly comparable).

| Version | Full read (IR / methods; criteria mean) | Comparative (AC-A / AC-B) | Final |
|---|---|---|---|
| C4 (26884da) | 2.5 / 2.5; 2.86 | 3.50 / 3.25 | 2.94 |
| 1: f1e97e3 | 2.5 / 2.5; 2.79 | 3.25 / 3.00 | 2.81 |
| 4: 09-15 build | 2.5 / 3.0; 2.93 | 3.00 / 2.75 | 2.81 |
| 3: b53eb3d | 2.5 / 3.0; 3.00 | 2.75 / 2.50 | 2.69 |

Valued in C4 (both area chairs ranked it first): the only central claim a reviewer can state in one sentence (the
textbook inverse's premise breaks in both directions; under a tight cap the inverse provably imposes prevalence
order); Table 3 turning measurement into a diagnosis; "saturation needs no unequal weights"; fewer numbers.

Attacked in C4: the diagnosis is post hoc (readings and the 0.89 rank correlation chosen on the same 14 settings, no
held-out test); common weaknesses unchanged (stress-case weights, density and coined terms, weak Instacart learners,
single runs, expected lesson); the abstract sentence "Read against the twin ..." is hard to parse; two different
"9 of 11" counts; the practitioner value of the diagnosis is not stated; the jump from the uncapped twin's
within-label AUC (0.824) to the capped twins' (0.91-0.93) is unexplained (same AUC function; the cap improves the
unweighted twin too).

Borrow suggestions from the area chairs: realized shift against the step budget as a figure panel (version 4's
Figure 2A; `fig1b_budget_ecir.pdf` exists but is not typeset); the MULAN saturation association (version 3,
exploratory) as outside support for the saturation reading; the stand-alone "the comparison has to match the
protocol" paragraph (version 1); result merging in the first paragraph (version 1); "an association rather than a
proven condition" (version 4).

Out-of-sample check of the within-label AUC reading (re-aggregation of `mulan_dose_response.json`, chosen after the
results, not in the paper): over the 55 MULAN learner cells at w=r against w=1, the rank correlation between the AUC
deficit and the gap after per-label isotonic calibration with the prior fallback is 0.26 (p = 0.05), against 0.89 on
the 14 main settings; the association does not transfer strongly to the public benchmarks.

## 6. Round 3: draft C5 against C4 and version 1 (2026-09-17)

C5 (commit 4190249) adds the area chairs' borrowings (result merging in the first paragraph, a stand-alone calibration
contract paragraph, the MULAN saturation association), the MULAN check of the within-label reading (0.26) and the
fact-check round's scoping ("argues against", "failed on our settings"). Same method as round 2 (full reads of the
twelve body pages by both area chairs).

| Version | Full read (IR / methods; criteria mean) | Comparative (AC-A / AC-B) | Final |
|---|---|---|---|
| C5 (4190249) | 2.5 / 3.0; 2.86 | 3.25 / 3.25 | 3.00 |
| 1: f1e97e3 | 2.5 / 3.0; 2.93 | 2.75 / 3.00 | 2.81 |
| C4 (26884da) | 2.5 / 2.5; 2.86 | 3.00 / 2.75 | 2.69 |

Both area chairs ranked C5 first: C4's story with claims scoped to the evidence, and the MULAN check that goes against
its own within-label reading, which "reviewers reward as soundness". C4 fell below version 1 once C5 existed because
its "rules out", "never reaches" and "the gap vanishes" outran post-hoc evidence and contradicted its own interval
rule.

Remaining attack on C5 (both area chairs, independently): the title and Contribution 3 promise a diagnosis whose
readings are post hoc and partly weak off the main settings, so a reviewer can ask what it adds beyond training the
twin. Both proposed the same edit within the page budget: split the diagnosis into a first tier that is proven,
registered or confirmed outside the main settings (dead labels and the identity fallback, Prop. 3; tied cells and
separable maps, Prop. 2(ii) with the MULAN saturation association; a realized share below one half and the inverse,
registered, Theorem 1(c)) and an exploratory second tier (the within-label AUC association, 0.89 against 0.26); name
only the first tier in the abstract and Contribution 3; cut the abstract to one or two numbers. Full-read scores stay
at 2.5-3.0 for every version; the common attacks (stress-case weights, density, weak Instacart learners, single runs,
modest practical lesson) are unchanged.

## 7. Round 4: draft C6 (two-tier diagnosis) against C5 and version 1 (2026-09-17)

| Version | Full read (IR / methods; criteria mean) | Comparative (AC-A / AC-B) | Final |
|---|---|---|---|
| C6 (dd8081a) | 2.5 / 2.5; 2.86 | 3.25 / 3.25 | 2.88 |
| C5 (4190249) | 2.5 / 3.0; 3.00 | 2.75 / 3.00 | 2.81 |
| 1: f1e97e3 | 2.5 / 2.5; 2.71 | 3.00 / 2.75 | 2.69 |

Both area chairs ranked C6 first: the tiers keep proven limits (Prop. 2(ii), Prop. 3) and the registered check apart
from the post-hoc within-label association, so the diagnosis "claims no more than the evidence supports". Full-read
scores did not move (2.5-3.0 in every round); single-reviewer differences between C5 and C6 are within noise.

Remaining attacks on C6: (a) significance rests on stress cases (uncapped w up to 8.2M, 60 trees, single capped runs);
(b) the abstract is jargon-heavy ("readings", "calibration positives", "identity fallback", "registered check",
"twin's lead"); (c) the registered tier-1 check is informative only where the inverse helped (2 of 11 settings).
Area-chair edits: bring the moderate-weight regime (sqrt r, now only in Supp. S8) into the body, using the space of
Table 1; state "2 of 11" in the Table 3 row; rewrite the abstract as plain sentences with at most three numbers. One
area chair's suggested abstract wording ("labels with no positives in the calibration data cannot be fixed by any
per-label map (proved)") is wrong: Prop. 3 concerns the identity fallback only, and the prior fallback repairs them.

## 8. Round 5: draft C7 (square-root weight in the body, plain abstract) against C6 and version 1 (2026-09-17)

C7 (commit 2577f07) drops the questions table, brings the Santander w=sqrt(r) arm into Section 3 (0.3% of cells at
1.0, slippage +0.091) and the MULAN sqrt(r) counts into Section 7, reports that the tier-2 AUC reading is contradicted
at sqrt(r), states "2 of 11" in the diagnosis table and rewrites the abstract with three result numbers. Its fact-check
round found no wrong number but scoped the wording: the sqrt(r) arm is above the paper's own 0.01% saturation line
("few saturated cells", not "without saturating"), and the MULAN uncapped boosters lose more than promised in only 13
of 33 w=r cells, now reported. Same method as rounds 2-4.

| Version | Full read (IR / methods; criteria mean) | Comparative (AC-A / AC-B) | Final |
|---|---|---|---|
| 1: f1e97e3 | 2.5 / 3.0; 3.00 | 3.25 / 2.75 | 2.88 |
| C7 (2577f07) | 2.5 / 2.5; 2.86 | 3.00 / 3.00 | 2.75 |
| C6 (dd8081a) | 2.5 / 2.5; 2.86 | 2.75 / 3.25 | 2.75 |

For the first time the area chairs disagree on the top version (AC-A: version 1; AC-B: C6), and both put C7 second.
All differences are within noise. What each area chair valued:

- Version 1 (AC-A): one story that ends in a decision (RQ4 "when should a weight be kept?" answered by the interval
  count), candour that slippage is descriptive ("does not predict whether subtracting ln w_j helps"), and detail the
  drafts cut (Instacart construction, per-setting inversion shares, "calibration can hurt", the PSP@7 tail test).
- C6 (AC-B): the sharper opening premise, the separation of propositions from the registered check, "no reading
  says that a correction will work", "the first two need no twin".
- C7 (both): reads better than C6 and the sqrt(r) run is "the best answer to the stress-case objection", but it now
  contradicts itself in plain view: Contribution 3 lists a tier "which the square-root weight contradicts", and the
  Section 7 count (13 of 33) sits against the Section 3 heading "Without a cap the weight costs more than promised".

Attacks raised in this round:
(a) stress case and practical relevance (all reviewers; the C7 IR reviewer asks to lead with the validation-selected
cap result, +0.015 and +0.036, instead of the 0.117 collapse);
(b) single capped runs without training variability (both methods reviewers; answering it needs new training, which
is out of scope; the uncapped three-draw replication is the only existing evidence);
(c) the registered tier-1 check nearly holds by base rate because the inverse helped in only 2 of 11 settings, and
"empirical necessary condition" in Contribution 2 overstates it (C6 methods reviewer, AC-B);
(d) new: the promised shift is priced on the twin's raw logits, which are poorly calibrated on Instacart (raw 0.131,
calibrated 0.250), so the Instacart split mixes the twin's own miscalibration into slippage (C7 methods reviewer);
(e) the capped regime and its negative sign follow largely from T = 60 and the chosen caps (C6 and version-1 methods
reviewers).

Edits proposed by the area chairs (checked against the drafts; not applied):
1. Drop the exploratory tier from the contributions (keep it in Section 5 and the diagnosis table) and scope
   Contribution 1, the Section 3 heading and the conclusion to "our uncapped boosted pairs".
2. Put the validation-selected cap result (+0.015, +0.036, single runs; the test-split gaps were known before the
   rule was registered) into the abstract.
3. Call the registered check a registered association over 11 single runs, not a limit that "rules corrections out",
   and name the evaluation contract (calibrating only the weighted arm credits the weight with the calibrator's gain)
   as a contribution. AC-A's wording "for arms started at the prior, forces label pairs more than T eta c apart into
   prevalence order" matches Theorem 1(c); AC-A's suggestion to fix "those 11 capped settings" applies to version 1
   only.

## 9. Round 6: draft C8 (evaluation contract, selected-cap result) against C7 and version 1 (2026-09-17)

C8 (commit 108809c) applies the round-5 area-chair edits: tier 2 leaves the contributions; Contribution 2 states the
T4 condition as registered and Theorem 1(c) with its conditions; Contribution 3 becomes "limits of post-hoc maps and
an evaluation contract"; the abstract ends on the calibration contract and the twin's lead at the validation-selected
caps in single runs (+0.015 Santander LightGBM, +0.036 Instacart); claims are scoped to boosted rankers. Its
fact-check round found one wrong clause ("uncapped weighted rankers" included the Santander MLP, which calibration
leaves far below its raw twin) and five overclaims, all fixed before this round. Comparative reads only (two area
chairs, full twelve pages, two orders); full reads were skipped because they had not moved in five rounds.

| Version | AC-A | AC-B |
|---|---|---|
| C8 (108809c) | 3.00 (1st) | 3.00 (1st) |
| C7 (2577f07) | 2.75 (3rd) | 2.75 (2nd) |
| 1: f1e97e3 | 2.75 (2nd) | 2.75 (3rd) |

Both area chairs ranked C8 first and judged its abstract the best of the three: it states the promise, the
twin-based measurement, the failure in each regime, a proved effect of the cap, the limit of calibration and the
evaluation contract, scoped to single runs. Both read C7 as overclaiming the registered condition ("rule some
corrections out", "an empirical necessary condition") and version 1's abstract as a list of counts with a dangling
"those 11".

Blocking issues named for C8: stress-case headline and single capped runs compared on the test split; limited
novelty ("the identity is trivial", same-protocol comparison is ordinary practice, no joint rankers); density.
Scope edits applied after this round (commit 188f728, all within the draft's own text): "the shift is only partly
realized" under a cap; "some of what broke can be read from the scores"; Recipe (2) keeps the weight only if it
beats the same-cap twin and recommends the twin at the selected caps (T6); the 21% bound is for the saturated w=r
pairs (the Instacart MLP returns 129%); ties bound per-label maps, not every post-hoc map (the registered stacker
orders tied pairs); the abstract states that the public benchmarks' slippage sign depends on learner and dataset.
Not applied: moving tier 2 of Table 2 to the supplement (AC-A).

## 10. Round 7: C8 added to the round-1 set of ten versions (2026-09-17)

Same format as round 1: two blind full reads of C8 only (the other ten keep their round-1 full-read scores); two
area chairs re-scored all eleven versions from pages 1-3 and 12 in opposite orders. Final = (mean full-read overall
+ mean comparative) / 2; ties broken by the full-read criteria mean, then by the round-1 order.

| Rank | Version | Final | Full read (overall / criteria mean) | Comparative (AC1 / AC2) | Round 1 |
|---|---|---|---|---|---|
| 1 | 09-17 188f728 (C8, EasyChair text) | 3.06 | 2.75 / 2.86 | 3.50 / 3.25 | -- |
| 2 | 09-17 f1e97e3 (draft C''') | 2.94 | 2.50 / 2.79 | 3.25 / 3.50 | 3.06 |
| 3 | 09-17 4ee1b21 (draft C''') | 2.94 | 2.50 / 2.79 | 3.25 / 3.50 | 3.06 |
| 4 | 09-16 b53eb3d (= a0b02fd) | 2.88 | 2.75 / 3.00 | 3.00 / 3.00 | 2.88 |
| 5 | 09-15 submission build | 2.75 | 2.75 / 2.93 | 2.75 / 2.75 | 2.88 |
| 6 | 09-16 92cbfe8 | 2.75 | 2.50 / 2.93 | 3.00 / 3.00 | 2.81 |
| 7 | 09-17 327ae42 (U1) | 2.75 | 2.50 / 2.93 | 3.00 / 3.00 | 2.75 |
| 8 | 09-16 df05681 | 2.63 | 2.50 / 2.86 | 2.75 / 2.75 | 2.69 |
| 9 | 09-13 c193aaa (rebuilt) | 2.56 | 2.75 / 3.07 | 2.25 / 2.50 | 2.81 |
| 10 | 09-14 EasyChair paper_75 | 2.56 | 2.50 / 2.86 | 2.50 / 2.75 | 2.69 |
| 11 | 09-14 ecir27_full | 2.50 | 2.50 / 2.86 | 2.50 / 2.50 | 2.69 |

C8 against the others in this run: +0.12 over f1e97e3 (equal comparative mean 3.38; the difference is the full read,
2.75 against 2.50 from round 1), +0.31 over the 09-15 build, +0.50 over the 09-14 EasyChair version. AC1 ranked C8
first (the two-sided failure, the proved popularity order under a cap, the evaluation contract); AC2 ranked it third
behind f1e97e3 and 4ee1b21 (3.50), citing a wordier abstract and no table of answers to the research questions.
C8 full reads: IR 2.5 (stress-case headline, thin capped evidence, density), methods 3.0 (disciplined scoping;
capped results single runs and post hoc). All differences are within noise; comparative scores of the old versions
moved by up to 0.5 between round 1 and this run.

Ranked PDFs and a Japanese summary: Drive `ecir27_pdf/ranking_2026-09-17_with_c8/`.
