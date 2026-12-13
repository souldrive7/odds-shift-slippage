ECIR 2027 submission claim-finalization session

Repository state:
- Repository: C:\dev\odds-shift-slippage
- Branch: ecir27
- Expected HEAD: b53eb3d
- CI: green at session handoff
- Do not push ecir27 to the public origin before 2026-12-07
- Reply to the author in Japanese
- Repository content and proposed paper text must be in English

Read these files first, in this order:
1. docs/handoff_2026-09-16_session_close.md
2. docs/ecir_claim_matrix_2026-09-16.md
3. publications/ecir/main.pdf
4. publications/ecir/supplement.pdf

Also inspect, as needed and read-only:
- publications/ecir/main.tex
- publications/ecir/supplement_extra.tex
- publications/shared/figures/numbers.json
- artifacts/results/canonical/*.json
- REPRODUCE.md
- scripts/check_result_provenance.py
- scripts/verify_numbers.py
- the current Figure 1, Figure 2 and Figure 3 generation paths
- paper-facing README and library-facing documentation that use
  “odds-shift slippage”

Do not edit any file yet.

Purpose
=======

Finalize what this ECIR full paper claims and prepare a P0-P3 edit plan
that maximizes acceptance probability and scientific value while
preserving the 12-page body limit.

Treat the paper as:

    an empirical diagnostic study with theory

not as a new ranking-method paper, a universally successful repair
paper, or a recommendation-accuracy paper.

Central scope
=============

The paper studies:

    per-label positive-class weighting in one-vs-rest top-K ranking

Its central IR relevance is:

    cross-label score comparability

A one-vs-rest system deploys separately trained binary scores by
comparing them across labels to construct one top-K list. The paper
therefore studies how per-label training weights affect the cross-label
scale used for retrieval.

Do not generalize the claims directly to:
- joint softmax models
- learning-to-rank objectives
- exposure-correction weights
- propensity weighting
- example weighting in general
- class-imbalance corrections in general

Preferred title
===============

First choice:

    When Weighted Odds Fail: Diagnosing Class-Weight Slippage in
    One-vs-Rest Top-K Ranking

Second choice:

    When Weighted Odds Fail: Measuring Class-Weight Slippage in
    One-vs-Rest Top-K Ranking

“Weighed odds fail” must not imply that the population identity is
mathematically false. It means that a finite weighted learner need not
realize the promised shift on which analytic inversion relies.

The title should no longer promise a generally effective repair method.
In particular, weaken or remove “Repairing” from the title.

Core novelty and formal definition
==================================

The main novelty is the loss decomposition called:

    class-weight slippage

Define it as a signed residual, not as a non-negative quantity.

For a deployed metric M where larger is better, let:
- M_0 be the matched unweighted twin
- M_shift be the what-if ranking formed by applying the promised
  population odds shift to that twin
- M_w be the trained weighted model

Then:

    total class-weight effect = M_0 - M_w

    promised-shift component = M_0 - M_shift

    class-weight slippage = M_shift - M_w

and:

    M_0 - M_w
      = (M_0 - M_shift) + (M_shift - M_w)

Positive slippage means that the trained weighted model loses more than
the promised shift predicts.

Negative slippage means that the promised shift over-predicts the
trained model’s loss. Preserve this signed interpretation because the
Instacart MLP reaches 113% under the current share calculation.

The unweighted twin has two roles:
1. a trained stand-in for the marginal scorer within the same model
   class;
2. a matched reference that holds the learner configuration fixed.

The decomposition is relative to this twin, not to the unknown Bayes
scorer. The promised-shift what-if is not a causal estimate of weighted
retraining.

Class-weight slippage is a measured loss residual, not a causal
attribution. The paper may separately diagnose unrealized shifts, score
saturation, bounded score movement, stored-score ties, row-dependent
information and dead-label handling as mechanisms or pipeline
limitations that can accompany slippage. It must not claim that one of
them, especially saturation, explains slippage generally.

Final research questions
========================

Use these RQs as the working target:

RQ1:
How much of the trained class-weight effect is predicted by the
population odds shift, and what signed residual remains?

RQ2:
When is recovery of the twin’s ordering theoretically possible, and
what residual metric gap remains empirically?

RQ3:
Which parts of the loss can post-hoc maps recover, and when do their
fallback or information constraints prevent recovery?

RQ4:
When should class weighting be retained over a matched unweighted twin?

Keep Table 1, but shorten each answer to one claim. Use this as the
starting point:

RQ1:
The predicted share varies by learner; the remaining signed residual is
class-weight slippage.

RQ2:
A row-constant residual suffices for ordering recovery; empirically,
report the recovered fraction and remaining same-cap twin gap.

RQ3:
Per-label maps can recover label-separable loss, but stored ties, sparse
calibration support and fallback policy constrain recovery.

RQ4:
Retain weighting only when it beats the same-cap twin on the deployed
validation objective.

Final claim hierarchy
=====================

Priority 1:
Class-weight slippage definition and decomposition.

Priority 2:
Same-cap twin operational verdict and model-selection protocol.

Priority 3:
Per-label calibration and explicit dead-label policy.

Priority 4:
Theorem 1 as theoretical scaffolding.

Priority 5:
MULAN external replication.

Priority 6:
The stacker and separable-map limitation.

Primary claims:
1. A finite weighted learner need not realize the promised population
   odds shift.
2. The resulting signed top-K loss residual can be measured as
   class-weight slippage.
3. Analytic inversion is not an operational guarantee. Do not impose a
   universal success threshold. Report both the returned fraction and
   the remaining deployed-metric gap to the same-cap twin.
4. Include an unweighted model as a default model-selection candidate,
   without assuming it must win.
5. Retain class weighting only when a matched validation comparison
   against an otherwise identical same-cap twin shows a benefit on the
   deployed objective.

The evidence supports a comparison protocol, not a universal
prohibition of class weights.

Do not claim:
- that the Elkan population identity is false;
- that class weights always harm top-K ranking;
- that saturation is the single cause of slippage;
- that per-label calibration is universally safe;
- that the stacker is a general repair method;
- that the 11 cap comparisons are 11 independent trials;
- that the evaluated Instacart learners are competitive next-basket
  recommenders;
- that recovering at least 50% is a practical-success threshold.

Metric roles
============

- MAP@7 remains the deployed primary metric and the basis of the main
  verdict.
- Precision@7 is used to distinguish recovery of top-K membership from
  recovery of the order within the top K.
- NDCG@7 is a secondary robustness metric for order-sensitive effects.
- Recall@7 is supplementary.

Preserve the interpretation that, on Santander, post-hoc repair
recovers top-K membership more completely than it recovers the ordering
within the top K.

Abstract target
===============

Keep the following evidence, grouped into five semantic blocks:

1. Santander uncapped stress case:
   0.808 -> 0.117

2. Decomposition:
   the promised shift explains about one fifth

3. Repair ladder:
   analytic inversion returns 5%;
   per-label isotonic with the prior fallback returns 97%;
   it returns 96% when fitted on the validation period

4. Recommended-regime effect sizes:
   at the validation-selected caps, the same-cap unweighted twin remains
   ahead by +0.015 on Santander and +0.036 on Instacart

5. Observed same-cap verdict:
   the unweighted twin is ahead in 9, level in 2 and behind in none

When stating 9/2/0, make explicit that the 11 cap-specific comparisons
are nested within three model-dataset pairs. Do not present them as 11
independent trials.

Place “uncapped” next to the 0.808 -> 0.117 result.

Place the +0.015/+0.036 concession in the later same-cap verdict
sentence.

Remove the MULAN 84%/25% statistic from the abstract.

Retain a compressed external-validity sentence:

    Across 11 public multi-label benchmarks and five learners, failures
    recur but remain learner- and dataset-dependent.

If the abstract exceeds its allowed length, compress wording before
dropping evidence. If a numerical item must move to the body, propose
the choice explicitly as an approval item rather than silently deleting
it.

MULAN treatment
===============

Keep the 84%/25% result in the main paper only as an explicitly
exploratory association. It must not read as a pre-specified law.

Add the single-draw disclosure to the Figure 3 caption:

    Each cell uses one calibration split drawn with seed 42.

Add the same disclosure to Supplement S6.

Do not run additional MULAN calibration draws.

Use MULAN primarily to support:

    failures recur but remain learner- and dataset-dependent

Instacart treatment
===================

Treat Instacart as a secondary benchmark that provides mechanisms and
boundary conditions, not as evidence that the evaluated learners are
competitive recommenders.

Its roles are:
- a large-label regime;
- a tie-dominated stored-score regime;
- a boundary where row-dependent information can order ties without
  improving MAP@7;
- a case showing why a universal prohibition of weighting would be too
  strong.

Continue to disclose that every evaluated learner rung trails the
repeat-purchase baseline.

Stacker treatment
=================

Compress the stacker discussion into one short body paragraph.

The paragraph must:
- connect the stacker to Proposition 2;
- report the Santander positive result;
- report the Instacart equivalence result in the same paragraph;
- state that improved ordering of tied cells on Instacart does not
  reach MAP@7;
- state that the stacker is a diagnostic probe of the separable
  information limit, not a proposed general repair.

Keep detailed features, PCA, fit statistics, tie AUC, cross-fitting and
bootstrap details in the supplement.

Figure and table planning
=========================

Table 1:
- retain the four RQs;
- shorten each answer;
- do not duplicate detailed numerical results.

Figure 1:
- make the signed decomposition and repair ladder the primary visual
  purpose;
- distinguish total class-weight effect, promised-shift component and
  signed class-weight slippage;
- do not label slippage merely as “the rest of the loss” because it may
  be negative;
- make clear that the decomposition is relative to the trained twin;
- treat the uncapped Santander result as a stress case, not a typical
  selected-cap effect.

Figure 2:
Do not replace the current figure immediately.

Produce two read-only alternatives at the current figure dimensions.

Alternative B:
Improve the current realized/intended-shift versus recovery plot.
- Keep the 50% line only as a descriptive visual reference.
- Explicitly state that it is not a success threshold.
- Improve visibility of negative recovery, saturation, datasets,
  learners and out-of-range values.
- Preserve the information that correction can make the score worse
  even without saturation.

Alternative C:
Create a same-cap residual comparison whose primary quantity is:

    same-cap twin MAP@7 minus weighted-arm MAP@7

Show, where supported by existing artifacts:
- weighted raw;
- weighted after analytic inversion;
- weighted after the same calibrator;
- the corresponding same-cap twin;
- the validation-selected caps.

Make the nesting of 11 cap-specific comparisons within three
model-dataset pairs visually explicit.

Highlight the selected-cap twin leads of +0.015 and +0.036.

Compare B and C at the same paper dimensions using:
1. five-second readability;
2. visibility of selected-cap effects;
3. clarity of the sign and comparison direction;
4. risk of making 11 comparisons look independent;
5. consistency with the new claim hierarchy;
6. connection to Theorem 1;
7. body-text and caption burden;
8. the 12-page constraint.

Recommend one as a P1 approval unit. Do not edit the paper until the
author approves it.

Extra computation
=================

Do not run new model training.

The only additional computation permitted without a new approval is
re-aggregation of existing canonical JSON results for the Figure 2
comparison.

Before accepting any new aggregate:
- identify every source artifact;
- verify provenance;
- cross-check against publications/shared/figures/numbers.json;
- determine whether a generated macro is required;
- do not type a result number manually;
- report any disagreement before proceeding.

Terminology migration
=====================

Migrate the user-facing term from “odds-shift slippage” to:

    class-weight slippage

Update:
- title;
- abstract;
- main prose;
- figure captions and labels;
- supplement prose;
- paper-facing README documentation;
- library user-facing documentation;
- public docstrings;
- user-facing API or CLI descriptions where appropriate.

Preserve unless a separate migration is approved:
- canonical result keys;
- artifact filenames;
- result schemas;
- frozen macro names;
- released identifiers;
- provenance references;
- reproduction command names.

Where needed, document an internal or legacy identifier rather than
renaming it destructively.

Hard constraints
================

- Body must remain exactly 12 pages.
- Result values may never be typed by hand.
- All result numbers must come from generated macros.
- v0.4.1 macros are frozen.
- Experiments stop on 2026-09-24.
- Numbers freeze on 2026-09-26.
- supplement.tex is generated; edit supplement_extra.tex.
- Never regenerate SHA256SUMS.txt in the same turn as a file edit.
- The second machine owns the Instacart arrays and does not commit or
  push.
- This machine owns commits.
- Do not push ecir27 to public origin before 2026-12-07.
- Large audits are read-only first.
- Verify each finding against artifacts/results/canonical/*.json and
  numbers.json.
- Propose edits in P0-P3 approval units.
- Do not edit before approval.

Stopping rules
==============

Stop and report the issue as an approval item if:
1. new model training is required;
2. a frozen v0.4.1 macro must change;
3. a result number would need to be typed by hand;
4. a primary claim must be removed to return to 12 body pages;
5. Figure 2C does not improve five-second readability over Figure 2B;
6. the signed decomposition cannot be generated unambiguously from
   existing canonical artifacts;
7. a new claim cannot be verified against both the canonical artifact
   and numbers.json;
8. anonymity, mirror export, CI, manifest, provenance or page count
   would be compromised;
9. the experiment cutoff or numbers freeze would be crossed;
10. terminology migration would require destructive changes to
    released identifiers, frozen macros or canonical schemas.

Required first output
=====================

(Planning report requirements: repository-state verification; claim audit; terminology audit; numerical feasibility audit; one-page provisional thesis; Figure 2 comparison plan; P0-P3 approval units with files, purpose, evidence, page impact, macro implications, risks, validation commands, rollback boundary.)

Do not edit files until the author supplies the promised GPT and
supervisor comments and explicitly approves a P0-P3 unit.

[Note added by the lead session: the author stated on 2026-09-16 that this grill.md already contains the author's, GPT's and the supervisor's comments on the previous PDF.]
