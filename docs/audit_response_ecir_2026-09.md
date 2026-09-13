# ECIR 2027 revision — audit round 1 (2026-09-13)

Branch `ecir27`, start of the round at commit `332d750` (all six new experiments folded in, body on page 12).
Reviewers: Codex (`codex exec -s read-only`, ChatGPT mode), three Claude agents with split remits
(R1 experiments, R2 adjacent field / IR fit / anonymity, AC submission compliance). Every finding was
verified against `publications/shared/figures/numbers.json` and the result files before any edit; the
discipline is unchanged (every number a macro; v0.4.1 macros untouched: 1,142 keys, 0 moved; body ends on
page 12; `make_ecir.sh` green with the placeholder URL).

## Strongest reject reason named by each reviewer

| Reviewer | Reject reason | Answer |
|---|---|---|
| Codex | S8 says recall@7's interval "covers zero" while it is [−0.004, −0.001]; equivalence claims contradicted by their own intervals | **Accepted.** Precision@7 is indistinguishable (−0.000 [−0.000, +0.000]); recall@7 favours the repaired model; XGBoost trails by +0.001 / +0.004 with intervals excluding zero. Every "matches / level with" now quotes its interval or gap |
| R1, R2 | Abstract, Intro, §2, §3 and Recipe (2) still say saturation ties are beyond any separable map / nothing post hoc, while S8 shows a per-label map on the raw margin recovers 0.017 of the 0.023 residue | **Accepted.** "of the stored probabilities" added at all six places; Recipe (2) reworded ("cap the leaf step or keep the raw margin"); S7's tie-attribution sentence qualified in the ECIR derivation |
| AC | "We prove" with the proofs in an external PDF, under a CFP that counts appendices inside 12 pages and knows no supplement category | **Accepted (wording).** `\Supp{}` renders "online supplement"; §2 states it is a separate PDF in the anonymous repository; the Reproducibility sentence promises code, every result file and the online supplement. Proofs not inlined (no space) |

## Accepted and fixed

| Source | Finding | Fix |
|---|---|---|
| Codex 1, R1 3, R2 3 | recall@7 interval misreported as covering zero | S8 sentence rewritten with both intervals; Contribution 3: "and past its recall@7" |
| Codex 2, R1 2, R2 2, AC 2 | `\nSmarginRecoverMarginD` (−0.011, the raw-ranking delta) pasted after the per-label comparison (0.802 vs 0.785) | new macro `\nSmarginPlIsoGainMarginD` (+0.017) from the per-label rungs; `\nSmarginResidueToN` (0.023) for "most of the residue" |
| Codex 3, R1 9 | XGBoost "matches on precision@7" while +0.001 [+0.001, +0.001] | "trails by … on precision@7 and … on recall@7 (paired intervals)" |
| Codex 4, R1 1, R2 1 | irrecoverability stated without the "stored probabilities" qualifier (6 places) | qualifier added; Recipe (2) reworded |
| Codex 5, R2 6 | the repeat-purchase baseline beats every Instacart learner: the Instacart pairs are an under-fitted operating point | Limitations: "at 60 rounds over 4,000 labels the pairs test the mechanism, not the weight's cost in a tuned recommender" |
| Codex 6, R1 (twins) | "level with at c=5" inferred from rounding; no paired interval for the twin comparisons | "within `\nSmdsFiveNminusSplIsoPrior` / `\nXSmdsFiveNminusSplIsoPrior` of"; S8 states no interval is computed; "on these caps the gain is the cap's" |
| Codex 7 | "the grid is no longer a boundary" reads as validation | S8: "no pick lands on the new upper end. The wider grid does not improve the rule: …" |
| Codex 8, R1 8 | hand-typed integers ("all but two", "two Santander labels", "τ=50 and τ=20") | macros `\nnTauWideNarrowNeCanonical`, `\nnXnLabelsBelowClamp`, `\nflagsTauSelWide`, `\ndelTauSelWide` |
| R1 4, R2 10 | "on both datasets and both boosting libraries" — XGBoost twins exist on Santander only | Contribution 2: "(LightGBM) … (Santander)"; S8 closing sentence likewise |
| R1 5, R2 3 | "13 of 15" enumerated three differences; the count is five differences × three metrics | the five differences named |
| R1 6, R2 12 | Instacart MLP's two "exceptions" are ±0.000 | stated |
| R1 7 | S8 attributed the 23-of-45 remark to the main text (sentence removed this revision) | attributed to Table S6 |
| R1 10 | the twins' odds share above 100% never stated | one sentence in S8: over-prediction on Santander (the budget at work), under-prediction on Instacart at c=1, "a loss the budget bounds but does not explain" |
| R1 11 | "reproduces the ladder almost number for number" | "on every rung … and the cap sweep except at c=0.3 (S8)" |
| R1 12, R2 13 | "ranks no better alone" while worse by 0.011 | "ranks worse alone" |
| R1 13 | Santander MLP repaired model below popularity on P@7 / R@7 with intervals excluding zero, unstated | stated in S8 |
| R1 14 | "on Santander most rows have one positive" unverified | replaced by the in-sample P@7 ceiling macro |
| R2 4, R2 11 | saturated metrics presented without the ceiling caveat; "saturating metrics" undefined | Contribution 3: "both near their ceiling on Santander"; S8 names precision@7 and recall@7 |
| R2 5, R2 16 | "the next-basket literature's strongest simple reference" unsupported; GP-TopFreq unnamed; S8 uncited | "frequency baselines of the next-basket canon [Li 2023, Hu 2020]"; GP-TopFreq named; the reality-check finding cited |
| R2 7 | "trained for the ECIR revision"; seven uses of "canonical" point to an earlier version | "for this submission"; "canonical" replaced by references to Table 1 / the dose-response file / Table S6 |
| R2 8 | Instacart cap-sweep caption points to "Figure 3 of the main text" (arXiv numbering) | ECIR derivation replaces it with Figure 2 |
| R2 9 | XGBoost configuration parity and the clamp stated too generally | "matched on … (LightGBM's minimum leaf count of 20 has no XGBoost counterpart)"; "the XGBoost version used (3.2; LightGBM 4.6 …) clips base_score to [1e-6, 1−1e-6] (checked directly)" |
| R2 15 | abstract still says "LightGBM and MLP models" | "LightGBM, XGBoost and MLP models" (EasyChair abstract to be updated at upload) |
| AC 1 | supplement wording (see above) | done |
| AC 3 | signed zero "−0.000" in a new macro | formatted as 0.000 |
| AC 4 | overfull URL line | `\usepackage[hyphens]{url}` before hyperref |
| AC 5, AC 6 | Table 1 caption: "returns … to its in-sample ceiling"; ceiling undefined in the caption | "to within `\nISplIsoPriorCeilGap` (the largest of the four gaps) of its in-sample ceiling, the best per-label isotonic fit on all test rows" |
| AC 7 | supplement abstract lists S1–S7 only | S8 and S9 added (ECIR derivation) |
| AC 10 | mirror content checklist | recorded in `docs/ecir_plan.md` (10-01 milestone) |

Offsetting cuts to keep the body on page 12 (no evidence removed): Reproducibility sentence folded into the
Conclusion paragraph, Table 1 caption column description shortened, the enron and margin parentheticals
pointed to S6 / S8, "(within-label AUC barely moves)" dropped from MULAN (i), Recipe lead-in and Limitations
shortened, Fig. 1 / Fig. 3 at .55 / .54 of the text width, Fig. 2 at .33, float and caption skips reduced.

## Refuted or not adopted (with the reason)

| Source | Claim | Why not |
|---|---|---|
| Codex 9 | the placeholder URL is a submission blocker | true and planned: the mirror is issued on 10-01 and `make_ecir.sh` fails on `XXXX` without `ALLOW_PLACEHOLDER` |
| Codex 8 (part) | "within 0.01" and "60 rounds" are hand-typed results | design constants (deployment gap bound and the number of rounds), listed in `verify_numbers.py`'s allowlists; not results |
| R1 15 | XGBoost's median 0.98 over 5 labels is a copy of LightGBM's | computed from `santander_xgb_capsweep.json` (min 0.93, max 1.00); coincidence of rounding |
| R2 14 | "not of the learner" over-claims | the remaining 0.006 is stated as the residue after the margin; the S8 sentence now quotes 0.017 of 0.023 |
| AC 1 (optional) | inline the Proposition 2 proof | no three lines available on page 12; the online-supplement wording carries the risk instead |
| AC 8 | supplement typeset in acmart | recorded as cosmetic in the 2026-09 audit; unchanged |

## Deferred (would need new numbers or a decision)

- Paired bootstrap intervals for the twin comparisons (Codex 6): `capsweep_twins.py` records point values only; an interval would need per-row AP for the twin and the weighted arm (≈40 min on Instacart). Stated as "no paired interval is computed".
- Instacart pairs at a tuned operating point (Codex 5): a new training campaign; the Limitations sentence scopes the claim instead.

## Verification after the round

`make_ecir.sh` (ALLOW_PLACEHOLDER=1): numbers gate OK; v0.4.1 macros 0 moved, 1,037 added; main 16 pages,
body on page 12, References from 13; supplement 13 pages; no unresolved reference; anonymity grep empty on
sources and PDF text; Author field empty; every font embedded; 58 URI annotations, none de-anonymising;
abstract 1,974 characters, 7 keywords. Codex 9 / R1 15 / R2 18 / AC 15 findings: 31 accepted, 6 refuted,
2 deferred (counting merged duplicates once).
