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

# Audit round 2 (2026-09-13, from commit `8a31756`)

Remits changed: R3 stale statements, contradictions and cross-document consistency (29 findings); R4
independent recomputation of every new macro from the result files, `make_tables.py` not imported (530
macros, 4 table bodies, `topk_metrics.py` against a hand computation: 0 value mismatches, 12 findings);
R5 references, disclosure, metadata and mirror anonymity (12 findings). Every finding verified against the
sources before any edit.

## Strongest reject reason named by each reviewer

| Reviewer | Reject reason | Answer |
|---|---|---|
| R3, R5 | The anonymous mirror as planned would de-anonymise the submission: `publications/README.md:70` spells the surname, affiliation, handle and ORCID prefix; `README.md` carries the byline, the "Canonical (arXiv)" rows and the Zenodo DOIs; the checklist scrubbed by blocklist | **Accepted.** The 10-01 checklist in `docs/ecir_plan.md` is now an allowlist (code, src, tests, the shipped documents with named line scrubs, `publications/shared/{make_tables.py,verify_numbers.py,tex2txt.py,figures/*}`, the two PDFs, the 52 `run_meta.json`, the ledger, the result files; never `publications/README.md`, `docs/`, `scripts/`, `.github/`, the other paper versions, `.git`), followed by an identity grep over the whole mirror tree |
| R4 | Two "within X" statements quote round-to-nearest values below the true gap: the MULAN refit drift is 0.00237 ("to within 0.002") and the XGBoost ceiling gap 0.002305 ("within 0.002 of the ceiling") | **Accepted.** `\nmulanMetricsMaxMapDrift` is now emitted as a ceiling at the third decimal (0.003); a new macro `\nXSplIsoPriorCeilGapUp` (0.003) replaces `\nXSplIsoPriorCeilGap` after "within". The three v0.4.1 gaps quoted after "within" (S 0.002581→0.003, IS 0.004916→0.005, IMS 0.003668→0.004) round upward, so those bounds hold as printed and their emitter is untouched |

## Accepted and fixed

| Source | Finding | Fix |
|---|---|---|
| R3 1 | "pays only for the two" (Contribution 2, Mechanism) contradicted by the XGBoost $c=5$ arm of S8, where the inversion also pays | Contribution 2: "pays only where the model realized most of the shift and saturated nothing"; Mechanism: "the two models of Fig. 2"; Fig. 2 caption: "LightGBM and MLP …; XGBoost in S8" |
| R3 2, R5 1 | mirror scrub list (see above) | allowlist recorded; `publications/README.md` excluded |
| R3 3, R5 11 | `run_meta.json` counts "47 (32 at the arXiv release)"; "13 of the 32 … 17 Santander" | 52 files (37 at v0.4.1: Santander 20 + 2 MLP, Instacart 13 + 2 MLP; +10 XGBoost, +2 margin, +3 twins); `label_set` in 16 of 52 (the Instacart matched-pair files incl. the twins); the 34 Santander and 2 Instacart MLP files without |
| R3 4 | Conclusion: "two recommendation benchmarks and two boosting libraries" | "two boosting libraries (the second on Santander) and an MLP" |
| R3 5 | "reported for every rung (S8)" while Table S19 prints the headline rungs | "for the headline rungs (S8; every rung in the result files)" |
| R3 6 | signed differences pasted after "within" (−0.000, −0.001) | new magnitude macros `\nSmdsFiveTwinGapAbs`, `\nXSmdsFiveTwinGapAbs` (0.000, 0.001) at the three places and in the S7 caption |
| R3 7 | S7 cap-sweep caption still says "canonical" (×3) and "level with" | ECIR derivation: "the uncapped pair of Table 1 of the main text", "that pair's", "within `\nSmdsFiveTwinGapAbs` of" |
| R3 8 | two literal "supplementary material" left in the main text; supplement titled "Supplementary Material for:" | `\Supp{Fig.~S1}`, "online supplement (S6)"; title "Online Supplement for:" |
| R3 9 | `tex2txt.py` and `derive_from_arxiv.py` still expand `\Supp` as "supplementary material" | both say "online supplement" |
| R3 10 | "the best rung 0.250" invites the 0.289 objection (capped twin at $c=5$) | "and the best capped twin `\nISmdsFiveNplIsoPrior`" |
| R3 12 | Table S21 rows "S, …" / "N, …" undefined in the caption | "S: the weighted arm ($w{=}r$), N: the unweighted one ($w{=}1$)" |
| R3 13–26 | repository documents: "v3 does not typeset" contradiction; supplement numbering (S1–S6/S16); "no supplement table carries an interval" (Table S23 does); "Table 2" references (the ECIR main text has one table); "factor of 1.2" and "$500{,}000$" listed as hand-typed but present in neither paper; build instructions naming only the arXiv bundle; layout lists missing the new files and dataset keys; README summary (three learners, Recipe 2); "supplement 9 pages"; `derive_supplement.py` docstring (S8 → S8+S9); `data/santander_run_meta.json` (no such file); "Nothing here retrains" beside the trainers; `results/…` paths; "these two" (four files); a Limitations pointer neither paper supports | all corrected in `README.md`, `REPRODUCE.md`, `DATA.md`, `code/README.md`, `publications/README.md`, `derive_supplement.py` |
| R4 3 | "of the pair's 0.023 residue": `\nSmarginResidueToN` is N raw − S repaired, the main text's residue is N raw − ceiling | "of the 0.023 by which the repaired stored probability trails this pair's unweighted raw score" |
| R4 4 | Table S19 caption attaches the oracle per-label P@7 of the unweighted model (0.177) to a positives-count bound | "on Santander the oracle per-label fit of the unweighted model reaches only `\nNceilPrec`" |
| R5 2, R5 3 | `Li2023NBRRealityCheck` annotation did not record the passages S8 uses; `Hu2020TIFUKNN` cited for a finding that is Li's | annotation extended with the verbatim definitions (Sect. 3.2.1) and the results sentence; S8 cites Li alone |
| R5 8, R5 9 | `docs/ecir_plan.md` still said "version stays 0.4.1 until 09-26"; the EasyChair GenAI answer unrecorded | freeze/bump dated 2026-09-13; the radio-button answer and its match with the camera-ready sentence recorded |
| R5 12 | PDF creation date in local time | `make_ecir.sh` exports `SOURCE_DATE_EPOCH` and `FORCE_SOURCE_DATE=1` |
| R5 (last) | a tool name in a comment of the shipped `make_tables.py` | comment reworded |

Offsetting cuts (no evidence removed): Fig. 2 caption pointer shortened, "of every pair" dropped from
Limitations, the slippage definition dropped from the Conclusion (defined in Section 1).

## Refuted or not adopted (with the reason)

| Source | Claim | Why not |
|---|---|---|
| R3 11 | arm / twin / dead / cell / rung are used in the Contributions before Section 2 defines them | conventional preview; every term is defined at its first use in the body (Section 2) |
| R3 25 | "ECIR revision" / "arXiv release" in the repository documents state that an earlier version exists | true and accurate for the repository; the mirror export rewrites them ("this submission", "first release") — recorded in the allowlist row, not changed in the repository |
| R4 5 | the 14 / 5 better-or-worse split counts changes as small as ±0.0001 | counts are correct as defined; the mean change (0.000) is printed in the same sentence |
| R4 6 | `\nXelkanShare` divides an all-rows numerator by a test-split loss | the v0.4.1 convention for the LightGBM macros; te/te gives the same 6% |
| R5 (others) | metadata items already correct (Author field empty, fonts embedded, 7 keywords, abstract length) | verified, no change |

## Deferred

- The anonymous-mirror export script itself (`scripts/export_anonymous_mirror.py`, allowlist form) and `check_release_safety.py --anonymous`: written at the 10-01 milestone; the allowlist and scrub lines are fixed in `docs/ecir_plan.md`.
- Paired intervals for the twin comparisons and a tuned Instacart operating point: as in round 1.

## Verification after the round

`make_ecir.sh` (ALLOW_PLACEHOLDER=1): numbers gate OK (2,182 macros); v0.4.1 macros 0 moved, 1,040 added;
main 16 pages, body on page 12; supplement 13 pages, 0 occurrences of "canonical", "Supplementary Material"
or "level with" in its text; no unresolved reference; anonymity grep empty; Author field empty; 56 URI
annotations, none de-anonymising; abstract 1,974 characters. `pytest` 8 passed; `check_result_provenance.py`
OK; `export_public_release.py` 226 entries; `check_release_safety.py` 0 matches. R3 29 / R4 12 / R5 12
findings: 33 accepted (merged duplicates counted once), 5 refuted or not adopted, 2 deferred.

# Audit round 3 (2026-09-13): the ChatGPT zero-based audit and the legibility of the figures

Input: `ecir_full_zero_based_audit_2026-09-13.md` (ChatGPT; PDF sha256 `2bd7afe4…`, the round-2 build), score
77/100, "MAJOR", strongest reject reason: every Instacart learner rung sits below the repeat-purchase baseline,
so the collapse cannot be separated from an interaction with under-fitting. Plus the author's own finding that
every main-text figure was unreadable. Every item was verified against the sources before any edit.

## The two reject reasons

| Source | Reject reason | Answer |
|---|---|---|
| ChatGPT | Instacart learners below P-TopFreq: the collapse may be an interaction of an under-fitted fixed model with an extreme weight; either scope the claims to fixed, capacity-limited learners or add a tuned Instacart control above P-TopFreq | **Accepted (wording now; experiment pending the author's decision).** Limitations: "the pairs test the mechanism, not the weight's cost in a tuned recommender, so the recipe is evidence about fixed, capacity-limited learners"; Conclusion: "On our benchmarks a weight that was not needed for optimization bought nothing for the ranking; where it was (the Instacart MLP), per-label calibration … recovered it" (no general prescription). A tuned Instacart pair (more rounds until the unweighted arm passes `\nIptfBestMap`, then weighted twin, caps, repair) is costed in `docs/ecir_plan.md` and waits for the author |
| Author | Figures, tables and fonts too small to read | **Accepted.** Measured: the arXiv two-column figures (7.4 in wide, 6–8 pt fonts) were placed at .33–.55 of the LNCS text width, so their text rendered at 2.0–3.6 pt. New ECIR variants (`make_fig*.py --ecir`, new files; the arXiv figures untouched): Fig. 1 = the decomposition alone at the text width, Fig. 2 = the step budget (A) beside the inversion regime (B), Fig. 3 at the text width with two-line panel titles; 6.9–7.8 pt at print size. Table 1 is typeset at 7.7 pt (unchanged) |

## Accepted and fixed

| # | Finding | Verification | Fix |
|---|---|---|---|
| P0-2 | "the analytic inversion overshoots by at least $\ln w_j-T\eta c$" reads as a pointwise ranking bound; the proof only compares $b_j$ with $\ln w_j$ | proof S9: "the last claim compares the realized shift with the shift of Proposition 1" | Prop. 2: "the analytic correction $\ln w_j$ exceeds the prevalence-matching shift $b_j$ by at least $\ln w_j-T\eta c$ (a statement about $b_j$, not a pointwise bound on the ranking)"; a two-line proof sketch after the proposition; the S9 sentence made explicit (ECIR derivation) |
| P0-3 | "what a finite learner does … has not been measured" is too broad beside Caplin et al. | bib annotation: Caplin measures the failure of the inversion on a binary classifier | Abstract: "has not been measured for the cross-label top-$K$ ranking such weights are used in" |
| P1-1 | "the fallback decides the sign" (three places) contradicts Sec. 4, where the prior fallback itself hurts with scarce positives | `\nnHurtDefault` datasets hurt under the prior fallback | "decides between dead-label takeover and repair" (Contribution 3, paragraph title, Conclusion) |
| P1-2 | "the repair that travels" beside 6 of 110 failures | as stated | Contribution 3 heading: "Per-label calibration with an explicit prior fallback, its selection rule and its failure cases" |
| P1-3 | scope of the Instacart evidence | see above | Limitations and Conclusion scoped; the recipe lead-in shortened |
| P1-4 | intervals are row-bootstrap conditional on the trained models; Santander rows are customer-months | as stated | Setup: "which resample rows with the trained models fixed"; Limitations: "treat Santander's customer-months as independent" |
| P1-5 (part) | a proof sketch for Prop. 2 in the body | — | added (Sec. 2) |
| P2-1 | figures | see above | ECIR variants |
| P2-2 | the 50% threshold as the abstract's headline | the caption already gives the counts at 0.3/0.7/0.9 | Abstract: "benign or mildly harmful on most datasets and collapses the ranking where the labels are many (below half … in 8 of 55 cells)" |
| boundary | "has no policy for a label without calibration positives" said of Tae and Lee | as advised | clause removed |

## Refuted or not adopted (with the reason)

| # | Claim | Why not |
|---|---|---|
| P0-1 | placeholder URL is a blocker | true and scheduled: the mirror is issued on 10-01 (the exporter exists and is tested); `make_ecir.sh` refuses the placeholder without `ALLOW_PLACEHOLDER` |
| P1-5 (rest) | P/R/NDCG, P-TopFreq, raw margin, XGBoost, wide grid and the twins are "hidden" in S8 | each is stated with its number in the body: Contribution 3 (P@7, R@7), Sec. 3 Data (margin arm), Instacart paragraph (P-TopFreq `\nIptfBestMap`), Mechanism (Instacart twins), Three learners (XGBoost), Sec. 4 (wide grid), Limitations (metrics, P-TopFreq, best capped twin) |
| P2-3 | H7 FAIL outside the core ids reads as post-hoc selection | H7 was added together with the core ids in the same commit (c95965d, v3 release) as a diagnostic; its failure (the unweighted Instacart model moves by 0.119 under the calibrator) is what Sec. 3 reports as a finding; recorded in `REPRODUCE.md`, nothing removed |
| P1-4 (part) | customer-cluster bootstrap | the prediction arrays carry no customer id; would need a re-export of the arrays; the assumption is stated instead |
| C8/C9/C11 | claim matrix | C8 removed, C9 and C11 scoped (above); C1–C7, C10 as stated |

## Offsetting cuts (no evidence removed)

The figure change costs about 0.55 page. Cut: the Intro sentence duplicated in Related Work (Patel, Ullah); the
abstract's recipe list, the deployment-protocol parenthetical and the MLP share; the second "two regimes"
paragraph after Cor. 2; caption text the figures carry (row labels, axis labels); the Sec. 2 paragraph after the
lemma, Cor. 2's restatement of the lemma, the Remark's framing sentence; "as \cref{tab:ladder}'s shape",
"(\cref{lem:leaf} gives its single-tree limit)", the enron clause, the Santander-MLP shift count; the boundary
restatements in Related Work (cost-sensitive list, "Elkan already notes", Sato); Recipe and Limitations lead-ins;
the Conclusion's opening sentence (the abstract's first sentence).

## Verification after the round

`make_ecir.sh` (ALLOW_PLACEHOLDER=1): numbers gate OK; v0.4.1 macros 0 moved; main 15 pages, body on page 12,
References from page 13; supplement 13 pages; no unresolved reference; anonymity grep empty; fonts embedded;
figure text 6.9–7.8 pt at print size (pymupdf span sizes on pages 5, 8 and 10; before: 2.0–3.6 pt).

# Audit round 4 (2026-09-13, from commit `13477bc`): whole paper after the cuts, IR reviewer, compliance

Reviewers: Codex (`codex exec -s read-only`, remit: consistency after the cuts, figures vs text, theory vs S9,
abstract/contributions/conclusion support; 10 findings), R1 (the same remit as a Claude agent; 18), R2 (a
senior recsys/calibration reviewer: what separates the paper from a clear accept; 14), AC (compliance,
anonymity, the mirror as a first-time visitor sees it, the GitHub face; 15). Every finding verified before
any edit.

## Strongest reject reason named by each reviewer

| Reviewer | Reject reason | Answer |
|---|---|---|
| Codex, R1 | The Conclusion says the odds shift is the minor part of the loss "on … an MLP", while Sec. 3 gives the MLP pairs' odds share as `\nModdsShare`% and `\nIModdsShare`% (the round-3 rewrite dropped the "for the boosted pairs" qualifier) | **Accepted.** Conclusion: "On two recommendation benchmarks and two boosting libraries … the textbook odds shift is the minor part …; the MLP pairs realize the shift (98% and 113% of their loss) and the inversion pays where nothing saturated" |
| R2 | The Instacart evidence is scoped away ("fixed, capacity-limited learners") instead of defended, so an ECIR reviewer keeps the paper at weak accept | **Accepted.** Limitations now argues from the paper's own controls: the strong Santander learner (`\nNraw` against popularity `\npopMAP`) still collapses to `\nSraw` with `\nSsatOne`% of cells at 1.0; the capped Instacart twins are better fitted (`\nISmdsFiveNraw` raw at c=5, `\nIptfTwinGap` below the repeat-purchase baseline) and still lead the calibrated capped weighted arms; Lemma 1 predicts that a better-fitted uncapped weighted arm saturates more. The baseline is now visible up front: a repeat-purchase row in Table 1 (new body `tab_ladder_ecir_body.tex`) and grey reference ticks in Fig. 1. The tuned Instacart pair (R2 #3) is costed and waits for the author |
| AC | The body text was set in 600-dpi bitmap (Type 3 PK) fonts: `[T1]{fontenc}` without `cm-super`; and the theory rests on proofs behind a placeholder URL | **Accepted.** `cm-super` installed (MiKTeX); `pdffonts` now lists Type 1 and TrueType only (0 Type 3); `make_ecir.sh` fails on any non-figure Type 3 font. Sec. 2: "Proof sketches are given in place; the derivations are in the online supplement …, and every headline number is in the body"; Lemma 1 carries its one-line argument, Prop. 2 its two-line sketch; NDCG@7 for the headline rung is in Sec. 3; the abstract says "We prove (sketches in the text, derivations in the online supplement)" |

## Accepted and fixed

| Source | Finding | Fix |
|---|---|---|
| Codex 2 | Lemma 1 "tie near one and lose their order across those leaves" is stronger than its proof (leaf values are ordered by n₊/n₋; the order is lost only after rounding) | "sit within ε of one, and their order across those leaves is carried by differences smaller than ε" |
| Codex 3 | Cor. 2 asserted float32 rounding and "order only by label index", which S9 does not prove | Cor. 2 ends at the cap condition; the representation statement moved to the prose after it ("cells within ε of one round to the same stored single-precision value, and a separable map … can then distinguish them only through its label-specific outputs g_j(1)") |
| Codex 4, R1 3 | "Filled markers: no cell at exactly 1.0" while the script uses a 10⁻⁴ tolerance (Instacart MLP: 9·10⁻⁷) | "fewer than 10⁻⁴ of cells at exactly 1.0 (none for the boosters)" |
| Codex 5 | Contribution 1's two-way split of slippage omitted the fitted-map-to-ceiling gap | "the part below the in-sample per-label ceiling, which a monotone map fitted on calibration data recovers to within `\nSplIsoPriorCeilGap` on Santander, and a residue above that ceiling" |
| Codex 6, R2 11 | twin comparisons carried point values only ("matches or beats", "bought nothing") | **new numbers (new files only):** `code/twins_bootstrap.py` → `{santander,instacart,santander_xgb}_capsweep_twins_bootstrap.json`: paired row bootstrap (B=2000, seed 42, the protocol of `part_bootstrap`) of twin − weighted at every cap, raw and after the per-label calibrator; arrays pinned and identical to the cap-sweep hashes; point values reproduce the cap-sweep entries. Santander: the twin leads with intervals above zero at c=0.3/0.7/1/2 and ties at c=5 (`\nSmdsFiveciTwinPlIso`); Instacart: 3 of 3 above zero; XGBoost: 2 of 3, tie at c=5. Macros `{S,IS,XS}mds{Cap}ciTwin{PlIso,Raw}`, `n{tag}capTwinCi`, `n{tag}capTwinCiExclZero`; Table S27 (`tab_capsweep_twins_ci_body.tex`); Contribution 2, Mechanism, Conclusion and S8 quote them |
| R1 2 | Fig. 2 caption gave the wrong reason for omitting the Santander MLP | "whose shift is identified on `\nMSnIdentShift` of `\nnLabels` labels" |
| R1 4 | saturation shares printed at two precisions inside Fig. 2 | one decimal in panel B (ECIR mode) |
| R1 5, R1 6 | "tie residue" undefined after the cuts; "the selection rule" without a pointer | defined at the Santander ladder ("the tie residue"); "of \cref{sec:dose}" |
| R1 7, R1 8 | "released as a small library" only in the abstract; "therefore" before an association | Conclusion: "code (the recipe as a small library)"; abstract: "In the evaluated models the analytic inversion pays only where …" |
| R1 9 | Remark 1: "some row's strict order is inverted" (a constructed row); "repairs nothing beyond tie resolution" | "a row with those scores has its strict order inverted"; "can change the ranking only through ties" (Remark 1 and Contribution 3) |
| R1 10 | 49,688 and 131,209 typed by hand | `\nIMAnLabels`, `\nInTest` |
| R2 4 | no research questions | one RQ sentence before the Contributions (RQ1–RQ3 answered in order) |
| R2 5 | NDCG@7 nowhere in the body | Sec. 3: "(under NDCG@7 the repair takes LGBM-w from `\nSrawNdcg` to `\nSplIsoPriorNdcg` against `\nNrawNdcg`, gap `\nciNminusSNdcg`)" |
| R2 6 | "calibration" means genre matching to a recsys reader; no recsys-venue calibration citation | Related Work: Steck (RecSys 2018) for the disambiguation, Sato (RecSys 2024) restored; both verified through Crossref |
| R2 7 | the weight never connected to recommender concepts | Intro bridge: inverse-popularity reweighting, kin to implicit-feedback confidence weights (Hu, Koren, Volinsky, ICDM 2008) and popularity-bias corrections (Abdollahpouri, Burke, Mobasher, RecSys 2017); both verified through Crossref |
| R2 8, R2 9, R2 10 | Fig. 3's raw-to-repaired segment reads as an interval; Fig. 2A's triangles read as ≈17 nat; Fig. 2B's >100% unexplained | captions: "(the segment joins the weighted raw score to its repaired score, not an interval)"; "(triangle, drawn at the top of the axis)"; "(above 100% where the inverted model overtakes the twin)" |
| R2 12, R2 13, R2 14 | abstract opens with Elkan before the task; recipe step (1) has no test for "needs a weight"; K=7 unexplained | "Top-K recommenders and taggers built as one-vs-rest rankers …", "top-K recommendation" first keyword; "(the sign: an unweighted within-label AUC at the popularity level, as for the Instacart MLP, `\nIMNauc`)"; "(K=7 is the benchmarks' cut-off; the ordering statements hold for any K)" |
| AC 3–8, 12 | mirror: "arXiv figures", a line-wrapped "ECIR revision", "the author's thesis pipeline", figure scripts promised but not shipped, "# 4 tests", launcher `.bat` mentions in the trainers, no mirror row in the README table | exporter: the four `make_fig*.py` shipped, whitespace-tolerant rewrites, thesis/first-release wording rewritten, dangling scan over `.py`; scanner tokens `\bthesis\b`, `first release`, `arxiv figures`; README/REPRODUCE test commands; trainer docstrings; README version table row |
| AC 9, AC 10 | empty PDF title; Type 3 (DejaVu) figure fonts | `\hypersetup{pdftitle=…}`; `pdf.fonttype = 42` in `--ecir` mode |

## Refuted or not adopted (with the reason)

| Source | Claim | Why not |
|---|---|---|
| Codex 7, AC 14 | the placeholder URL | scheduled for 2026-10-01; the exporter is tested; `make_ecir.sh` refuses the placeholder without `ALLOW_PLACEHOLDER` |
| R2 3 | a tuned Instacart pair (unweighted arm above P-TopFreq) | a new training campaign (about 2–3 h per arm at 8 threads and 300 rounds, plus the ladder parts; one to two days of machine time); the author decides |
| AC 11 | `verify_numbers.py` prints "checking:" empty inside the mirror | expected: no `.tex` source ships; the regenerate-and-compare check is the one that matters there and it passes |
| AC 13 | version 0.5.0 without a tag or archive | by design until notification (recorded in `docs/ecir_plan.md`); `date-released` stays the v0.4.1 date |
| R2 (Q4 optional) | Ferrari Dacrema 2019, Kweon 2022 | not needed for any claim in the text |

## Offsetting cuts (no evidence removed)

The intro sentence restated by the RQs and the one restated by the Contributions; the Setup's consistency
sentence (now in the intro with its citation); Cor. 1(c) and its Related Work pointer; the novelty aside after
Cor. 2; caption text the figures carry (Fig. 1 row list); the Related Work enumerations (cost-sensitive
boosting, intra-order-preserving maps, Lipton/Alexandari, Thies); "(the largest of the four gaps)"; the
wide-grid count of changed picks (S8 keeps it); slightly shorter Fig. 1 and Fig. 3.

## Verification after the round

`make_ecir.sh` (ALLOW_PLACEHOLDER=1): numbers gate OK (2,211 macros); v0.4.1 macros 0 moved, 1,069 added;
main 15 pages, body on page 12; supplement 13 pages; no unresolved reference; anonymity grep empty; fonts:
Type 1 and TrueType only (0 Type 3); `pytest` 8 passed; provenance OK; safety scan 0 matches. Codex 10 /
R1 18 / R2 14 / AC 15 findings: 34 accepted (duplicates counted once), 5 refuted or deferred.

# Audit round 5 (2026-09-13): local models on the university pod (gpt-oss:120b, Qwen3-32B)

Both models read the 12 body pages and the supplement through ollama (SSH tunnel; native API with a 48k
context; Qwen3 needed the supplement reduced to S8/S9 and the remit repeated after the text, its 40k context
otherwise dropped the instructions and returned summaries). Two remits each: an ECIR recommender/calibration
reviewer and a statistics/theory reviewer. Every finding checked against the sources.

| Source | Finding | Verdict |
|---|---|---|
| gpt-oss IR 1 | theory for precision@K, experiments in MAP@K | known and stated (Sec. 2: every optimality claim is about precision@K; ordering statements hold for any top-K metric); P@7 is in S8 and the body |
| gpt-oss IR 2 | MLP pairs are single stochastic runs | **accepted, in progress**: seed replications 43/44 of both MLP pairs on the pod (`--device cuda`), `code/mlp_seeds.py` → `{dataset}_seeds.json` (new files) |
| gpt-oss IR 3 | the repeat-purchase baseline is not in the primary results | done in round 4 (Table 1 row, Fig. 1 ticks, Limitations) |
| gpt-oss IR 4 | the selection rule fails in 6 of 110 cells | stated as such; the rule is chosen on the calibration split alone and the failures are where that split does not predict the test file |
| gpt-oss IR 5 | float32 saturation is an implementation artefact | the raw-margin arm (S8, Recipe 2) measures exactly this; the body says so |
| gpt-oss IR 6 | only w = n−/n+ evaluated | S7 carries sqrt(r) and 10r on Santander, MULAN has four magnitudes (Sec. 4) |
| gpt-oss theory 1 | bootstrap intervals "not in the supplement" | the intervals are macros in the body and S8 quotes them; S8 names B and the paired-row protocol. **Accepted (wording)**: S8's first interval sentence now says the rows are resampled with the trained models and calibrators fixed |
| gpt-oss theory 2 | Lemma 1 needs w > n−/n+ | refuted: the bound ρ(w) ≥ 1 − n−/(w n+) is a lower bound and is vacuous, not false, for small w |
| gpt-oss theory 3 | Remark 2's q̄ may be exceeded by isotonic outputs | refuted: q̄ is defined in the remark as the largest calibration block mean, which bounds every isotonic output |
| gpt-oss theory 4 | the factor 2 needs the triangle inequality | trivial ("hence" in the statement); left as is |
| Qwen IR 1–4, theory 1–8 | inversion "fails without saturation" (misreads the margin arm), "MLP 0.766 vs 0.786" (mixes the unweighted MLP with the Santander ceiling), "23% vs 5%" (conflates the ideal shift with the inversion), "proven condition" (the text says association), F^w_j undefined (defined in Prop. 2 itself) | refuted on reading; no change |

Verdict of the round: no defect in the paper; one wording addition (bootstrap protocol in S8) and the seed
replications, which were already planned. Local models at this size are useful as a smoke test of clarity,
not as a substitute for the Codex/Claude rounds.

# Audit round 6 (2026-09-14, from commit `4cce580`): the changed passages only

Scope: the material changed since round 5: the new title and running head ("When Weighted Odds Fail: Diagnosing and
Repairing Class-Weight Slippage in One-vs-Rest Top-K Ranking"), one abstract clause, the MLP seed replications (Supp.
Tables S28–S29), the Corel16k verification run (S30), the tuned Instacart pair (S31–S32), the rewritten Limitations
(seed ranges, Corel16k clause, third under-fitting control) and the shortened Conclusion and Recipe. Inputs: a
sentence-level diff of the 09-13 and current PDFs (`r6_changed.diff`), the current PDFs as text, the result files.
Reviewers: Claude R1 (experiments), R2 (consistency, stale text), AC (compliance, anonymity); Codex (ChatGPT quota
exhausted until 09-17 → run in OSS mode on the pod's gpt-oss:120b through Codex's own harness); gpt-oss:120b and
Qwen3-32B directly (S8 + Limitations/Conclusion + the diff as context).

## Local models (gpt-oss direct, Codex-OSS on gpt-oss, Qwen): every numeric dispute recomputed

| reviewer | claim | verdict | evidence |
|---|---|---|---|
| Codex-OSS 3 | seed ranges are 0.038 (Instacart) / 0.005 (Santander), the text's 0.032 / 0.002 "underestimate" | **refuted** | recomputed from the two seed files: repaired-arm range over the numeric seeds 0.0016 (Instacart) and 0.0319 (Santander); the text pairs them the other way round (Santander first) and rounds up |
| Codex-OSS 4 | Corel16k keeps 48%, only 3 of 5 within 0.01, the shared map improves 2 cells | **refuted** | worst kept share 0.535 (regularized LightGBM 0.122/0.228); per-label repair ≥ unweighted raw − 0.01 in 5 of 5; pooled map in 0 of 5 |
| Codex-OSS 5 | tuned pair raw 0.080, saturation 21.7%, repair 0.247 | **refuted** | instacart_t200_ladder.json: N raw 0.0778, N per-label prior 0.2493, S cells at 1.0 22.2% |
| Codex-OSS 6 | the Conclusion's "the same cap did not buy without it" / "recovered it" are unanchored | **refuted** | the first is the twins result with its paired intervals (S8, Table S27); the second is the Instacart MLP ladder (Table 1) |
| gpt-oss 2, 3, 5, 10a | LightGBM's initialization, the weight range 6–2,301, the 6-of-110 cells and 0.111-vs-0.117 are "not in S8" | **refuted** | these sentences did not change; their evidence is in the main text and S7 (Table S1, the tau table, the second-machine pair), which the local model did not receive |
| gpt-oss 10b | the seed numbers 0.032 / 0.002 are "inflated"; the true ranges are ≤ 0.003 and ≤ 0.101 | **refuted** | the model read the raw range (Instacart 0.001) and the inversion range (Santander 0.101) instead of the repaired arm's; the quoted numbers are the repaired arm's, as the sentence says |
| gpt-oss 7 | a malformed reference line "…(ICLR) (2021) When Weighted Odds Fail 15 30." | **refuted** | pdftotext merged the page-15 running head into the reference list; the PDF is fine |
| Qwen 2, 5, 13 | "two boosting libraries on Santander" is unsupported | **refuted** | the XGBoost pair is Tables S25–S26 of the same S8 section the model received |
| Qwen 2 (defect list) | "When Weighted Odds Fail" appears in the body as a stray reference | **refuted** | it is the running head captured by pdftotext |
| Codex-OSS 1, Qwen 3 | the title's "When" promises a characterization; the Limitations say Fig. 2's two conditions are an association | **noted, decision for the author** | the paper does characterize the boosted case (Prop. 2: the cap bounds the realized shift; Lemma 1: saturation grows with the fit; Cor. 2: the inversion is exact only where the shift is realized and nothing saturates); the caveat concerns the empirical regime plot, not the propositions. Alternatives recorded below |
| Codex-OSS 2 | "class-weight slippage" (title) is never defined; the body says "odds-shift slippage" | **accepted (wording)** | the abstract's definition ties the term to the class weight; a bridge is added where the term is introduced in the Introduction (see "Accepted and fixed") |
| gpt-oss title, Qwen 1 | the title is consistent with the content; the abstract's definition is fine | knowledge only | — |

## Claude reviewers (R1 experiments, R2 consistency, AC compliance)

Every number quoted in the changed sentences reproduces from the result files (R1: 24 rows, all values; R2: every
cross-reference S6/S7/S8 and Tables S28–S32 resolves; AC: anonymity grep over the mirror tree clean, no old title in
any PDF text, metadata, outline or the mirror, fonts embedded, body ends on page 12).

| reviewer | claim | verdict | what changed |
|---|---|---|---|
| R1-1 | Corel16k reported only at w ∈ {1, r} although the file holds the four S6 doses; at 10r XGBoost keeps 48% (a collapse cell by Fig. 3's threshold) and the repair is within 0.01 for 3 of 5 | **accepted** | Table S30 now has the √r and 10r columns; the S8 paragraph reports 10r (worst share 48%, one cell below half, repair within 0.01 in 3 of 5, "as on the other datasets at that dose"); the Limitations clause says "no collapse cell at w=r"; new macros `corelXVI…W{sqrt,ten}…`, `nCorelXVICollapseW{r,ten}`, `corelXVIWorstKeptShareTen`, `nCorelXVIRepairWithinTen` |
| R1-2 | "within 0.000 (raw within 0.001)" are floors of 0.00014 / 0.00111 | **accepted** | the two machine-effect macros are ceilings at three decimals (0.001 / 0.002), the sentence says so |
| R1-3 | "neither a seed nor a device exception": the retrain was CPU→CPU on another machine | **accepted** | "machine exception" |
| R1-4 | "as Lemma 1 predicts" credits the lemma with the commentary's argument | **accepted** | "consistent with Lemma 1" (main text and S8) |
| R1-5 | the T* rule should say it ranges over the three stored checkpoints (60 would win otherwise) | **accepted** | S8 says "the smallest of the three stored checkpoints … the best of the three (the released 60-round pair is outside the rule and scores above all three)" |
| R1-6 | "move neither the repaired rungs nor the plateau" is supported only at T* | **accepted** | scoped to T*, with the note that the repaired rungs were not computed at 400 and 600 |
| R1-7 | "trails by −0.226" double negative; datasets of the seed ranges unnamed | **accepted** | unsigned macro `tunedPtfMinusN`; "0.032 on Santander and 0.002 on Instacart" |
| R1-8 | "class-weight slippage" (title) absent from the body | **accepted** | abstract: "odds-shift slippage (class-weight slippage)" |
| R2-1 | REPRODUCE.md says the supplement has Tables S1–S26 | **accepted** | S1–S32 |
| R2-2 | the four-metric pointer sat inside the Corel16k parenthesis and read as a Corel16k result | **accepted** | "(…; S8, which also has precision, recall and NDCG at 7 for the headline rungs)" |
| R2-3 | Sec. 3 "after 60 rounds the scores … are not yet comparable" now contradicts S8 | **accepted** | "at 60 rounds (and no better at 200, S8) the scores … are not comparable" |
| R2-4 | "the size cut hides no other regime" over-claims (tmc2007 was also cut) | **accepted** | "the larger of the two datasets cut for size (tmc2007 is the other)" |
| R2-5 | Conclusion "repairs it" lost its antecedent | **accepted** | "repairs the loss" |
| R2-6, R2-7 | REPRODUCE.md interval-table pointer (S23 → S6, S22, S24) and the twins-interval table cited as S27 (now S22) | **accepted** | fixed in REPRODUCE.md; the dated entries of the plan and of round 4 keep their historical numbers |
| R2-8 | DATA.md's Instacart config list omits the six checkpoint directories | **accepted** | 22 configurations listed with their consumers |
| R2-9 | the 600-round pair's arms had no shipped run_meta | **accepted** | `data/instacart/outputs_matched_pair/{unweighted,weighted}_t600/run_meta.json` shipped (no local paths inside); counts 52 → 54, 16 → 18 in DATA.md/REPRODUCE.md |
| R2 notes | T* undefined in the main text; "every headline rung" in S8; help string of run_experiment.py; the 09-12/09-13 supplement copies carried the arXiv title | **partly accepted** | the main text names T* with its value and points to S8 for the rule; the old submission copies deleted (AC MUST-FIX 2); the rest left |
| AC-1 | the live mirror still served the 07:39 build (the source repository had the 14:13 build): the author's Update had not been clicked after the E7 push | **accepted (procedure)** | re-export after this round; the author clicks Update (or turns on automatic update); the check of the live sha256 against SHA256SUMS.txt is the author's step before upload |
| AC-2 | old-title PDFs in submission/ | **accepted** | the 09-12 and 09-13 copies deleted; only the 09-14 pair remains, listed in SHA256SUMS.txt |
| AC-3 | EasyChair: GPUs must become "yes" (seeds 43/44 trained with --device cuda) | **accepted (upload step)** | recorded in docs/ecir_plan.md; title, abstract (1,984 chars) and GPUs change at the 10-03 upload |
| AC note | `_meta_run.host` of the Corel16k file said "university pod" | **accepted** | "second machine (32-core CPU, no GPU used)" |

## Offsetting cuts (no evidence removed)

Related Work: "rather than by the deployed metric" → "not the deployed one"; "that a training weight distorts" → "a training
weight distorts"; "and is not traced" → "not traced"; "shared or class-wise" → "shared or per class"; "accuracy that
independent" → "accuracy independent". Recipe: "per-label versus shared" → "per-label or shared"; "for an unweighted
model; the shared map" → "for the unweighted model, the shared map". Limitations: "reproduce every other rung" → "reproduce
the other rungs"; "not all post-hoc procedures, and" → "not every post-hoc procedure;"; "a single run" → "one run"; "which
also reports" → "which also has". Body ends on page 12; main 15 pages; supplement 14 pages.

## Verification after the round

`make_ecir.sh` all checks passed (numbers gate, freeze: 1142 v0.4.1 keys, 0 moved; body on page 12; anonymity grep with
the arXiv title as a token; Type 1/42 fonts; links); `pytest` 8 passed; `check_release_safety.py` 0 matches; mirror
re-exported and force-pushed. Decision left to the author: the title's "When" (kept; the propositions characterize the
boosted case, the caveat concerns the empirical regime plot).

# Audit round 7 (2026-09-14, from commit `973834b`): the whole paper, the supplement and the repository documents

Scope: everything, not only what changed. Reviewers: gpt-oss:120b (IR remit and theory remit) and Qwen3-32B (IR
remit) on the whole main text and supplement through the pod tunnel; one Claude agent on the repository documents
(README, REPRODUCE, DATA, code/README, RELEASE_CHECKLIST, CITATION, the plan, the ledger, the mirror export). The
three Claude whole-paper reviewers (consistency, adversarial IR, copy-editing) were cut off by a model rate limit
before writing their reports and are re-run in round 8.

## Accepted and fixed

| # | finding | fix |
|---|---|---|
| 1 | **Three rows of the ECIR result table in REPRODUCE.md were broken**: a patch script wrote the macro names with a real newline instead of the two characters `\n`, and the tuned-pair row had been inserted inside the Corel16k row. Markdown rendered none of them, and the file ships in the anonymous mirror. | the three rows rejoined and reordered (seed replications, Corel16k, longer training); every macro name spelled `\n…` again |
| 2 | REPRODUCE.md sent the reader to "Supplement S7" for the two cap-sweep bodies; the cap sweeps are Tables S17 (Santander) and S18 (Instacart), S7 is the implementation survey | both places corrected |
| 3 | DATA.md still said 52 shipped `run_meta.json` after the 600-round pair added two | 54, with the two configurations named |
| 4 | **`scripts/build_primary_arrays.py --check` failed**: `instacart_t200_ladder.json` is an eighth `*_ladder*.json` and pins two more arrays, so the shipped ledger was two lines short of what the builder computes. A reviewer running step 7a of the checklist would have seen a FAIL. | ledger regenerated (46 lines); DATA.md, REPRODUCE.md and RELEASE_CHECKLIST.md updated (46 lines, eight ladder files, "four of the 46") |
| 5 | **Anonymity**: the three figure scripts ship in the mirror and said "the arXiv figure is not rewritten", which tells a reviewer that a preprint of these figures exists. `check_release_safety.py --anonymous` missed it: its alternation had `figures` but not `figure`. | the three comments reworded without naming the other version; the pattern now matches `figures?`, `bundle` and `source` |
| 6 | Two shipped documents said "the author" in the singular (DATA.md's deposit sentence, the first line of `docs/dead_label_survey.md`), which discloses a single-author submission | "the authors" in both |
| 7 | the mirror exporter's DATA.md rewrite anchor no longer matched after the ledger-count edit (the export aborted) | anchor updated; a second anchor that had drifted with the supplement's table count (`Tables S1–S26`) fixed as well |
| 8 | `make_ecir.sh` did **not** regenerate `supplement.tex`, so an edit to `supplement_extra.tex` reached the PDF only if the author remembered to run `derive_supplement.py` (this bit once in this round: the Corollary 1 proof was written but not built) | the build script now runs `derive_supplement.py` as its first step and fails if it fails |
| 9 | gpt-oss (theory 2): Section S9 proves Remark 1, Propositions 1 and 2, Lemma 1, Remark 2 and Corollary 2, but **not Corollary 1** | a proof paragraph for Corollary 1 added to S9 (both parts follow from Proposition 1: a common weight adds one constant to every logit of a row; the flip condition depends only on the unweighted logit gaps and the intended weights) |
| 10 | REPRODUCE.md: "Run all three" above a block of four figure scripts; the dataset-key list omitted `instacart_t{200,400,600}`; README's rebuild sentence said "both main-text figures" where there are three plus their narrow-column variants; RELEASE_CHECKLIST said the version is `0.4.1` (it is `0.5.0`) and carried a sentence with text missing | all five corrected; the checklist's version line now also records that no tag is pushed before the notification |

## Refuted (recomputed or checked against the sources)

| reviewer | claim | why it is wrong |
|---|---|---|
| gpt-oss IR 1, 5, 7 | the evidence is two datasets, the claim needs MovieLens/Amazon/Criteo, the MULAN statement over-generalizes | scope is stated in the Limitations; the MULAN sentence already says 8 of 55 cells and names the two datasets that collapse; a demand for three more benchmarks is not a defect in the text |
| gpt-oss IR 2, 3, 4, 6 | the inversion is "presented as a viable repair"; the selection rule is "unstable"; the margin arm is negligible; the proofs are sketches | the paper says the inversion pays only under two conditions (Cor. 2, Fig. 2), reports the rule's 6 of 110 failures itself, reports the margin arm's 0.101 against 0.111 itself, and S9 carries the derivations |
| gpt-oss theory 1, 3, 7, 8, 9 | Lemma 1's proof is "garbled"; the factor 2 of Proposition 2 is never derived; Remark 2 is presented as a theorem; Corollary 2's inequality is reversed; Table S22 is cited as "S8" | the S9 proofs read correctly in the PDF (the model was given pdftotext output, which drops the math); the factor 2 was adjudicated in round 1; Remark 2 is labelled a remark and cites the survey table; the main text and S9 both write $\ln w_j\le 2T\eta c$; "S8" is the section that contains Table S22 |
| gpt-oss theory 4, 6 | the interval $+0.024\,[+0.022,+0.026]$ "appears in no table"; the median $\ln w_j-b_j$ is 0.7 nat, not 7.0 | the interval is a macro from `santander_bootstrap.json` quoted in the body, as the sentence says; `tab_capsweep_santander_body.tex` row $c{=}0.3$ prints 7.0 |
| gpt-oss theory 5 | $\hat\pi_j$ is used undefined | the symbol does not occur in the source |
| Qwen IR 1-4 | four wording items | each is already in the text (the unweighted raw scores are the neighbouring column; the dead-label condition is stated; Table S6 is cited in the Recipe; the MLP's cross-label cost is the ladder row) |
| repo audit 18 | "10 code bases" in the documents contradicts "11 code bases" in a comment | the supplement caption says "17 implementation rows in 10 code bases; an eleventh, ml-insights, could not be run": 10 run + 1 not run, consistent |

## Verification after the round

`make_ecir.sh` all checks passed (supplement regenerated, numbers gate, freeze 1142 v0.4.1 keys with 0 moved, body on
page 12, anonymity grep, fonts, links, submission copies); `pytest` 8 passed; `check_result_provenance.py` OK (48
result files, 46 ledger lines); `build_primary_arrays.py --check` OK; `check_release_safety.py` 0 matches over 240
files; the mirror re-exported and force-pushed. Still open: the three Claude whole-paper reviewers (round 8).

# Audit round 8 (2026-09-14, from commit `ba007d9`): the whole paper, re-run after the rate limit

Reviewers: two Claude agents on the whole paper and supplement (F1 numbers and consistency, F2 adversarial
IR reviewer). Round 7's local-model pass and repository-document pass are recorded above. F1 re-derived about
seventy quoted values from the result files and found **no wrong number**; every finding below is scope,
attribution, rounding direction, or a build defect.

## Accepted and fixed

| # | finding | fix |
|---|---|---|
| 1 | **Figure S1 was in no build of the supplement.** `\begin{figure*}[H]` is a starred (two-column) float carrying the float package's `[H]`; acmart drops such a float silently. `supplement.aux` had no `\newlabel{fig:two}`, the PDF had no form XObject and no DejaVu font, and the caption text was absent — while the main text cites `(\Supp{Fig.~S1})`, the supplement's abstract promises "the Santander tables and figure", and Section S1 is titled "Santander: figure and additional tables". **The same defect is in the published arXiv supplement**, which is frozen until v2. | `derive_supplement.py` rewrites the specifier to `[t]` for this version; the figure, its label and its caption are now in the PDF (5 form XObjects, supplement 15 pages). The arXiv parent is fixed at v2 (recorded in the plan) |
| 2 | the dead-label sentence quoted \Wm's share (`\nWdeadAllRowsPct`) in a sentence whose other subject is the weighted booster, whose value is far smaller; the arXiv parent scopes it with "on \Wm" and the condensation dropped the scope | "so on \Wm all three sit in the top 7 of …" |
| 3 | Table 1's caption bounded the deployment-protocol difference with the Santander-only macro over a table that spans both datasets (Instacart is larger) and two MLP pairs that were never run under that protocol | the bound is now the larger value and is scoped to "the two boosted pairs" |
| 4 | the Limitations' third control opens with "trained to \ntunedTmax{} rounds" and then quotes the saturation at $T^*$, which S8 reports as a smaller number than at 600 rounds | both values are quoted, each with its checkpoint |
| 5 | **selective reporting**: the Santander MLP's odds share was quoted in Contribution 1 and the Instacart MLP's (above 100\%, the case where the ideal shift over-predicts the loss) was quoted nowhere, after round 6 cut it from the Conclusion | both are quoted, with what a share above 100\% means |
| 6 | the abstract defined slippage as the gap between the promised and the realized shift, while the body measures the part of the top-$K$ loss the ideal shift does not explain; where the shift is identifiable it is nearly fully realized, so the two definitions do not name the same quantity | the abstract now uses the body's definition |
| 7 | Recipe (1) advised a common weight as "rank-neutral" on Corollary 1(a), which is a statement about the ideal weighted model; in the finite case Lemma 1's saturation does not depend on whether the weight is per-label, and no common-weight arm was trained | "rank-neutral in the ideal, Corollary 1(a); we trained no such arm" |
| 8 | the selection rule's failure count was quoted inside a clause scoped to the unweighted model, but the cells it counts span both weights | "of the \nnTauCells{} cells of both weights" |
| 9 | "within $\nSmdsFiveTwinGapAbs$" printed 0.000, a rounding of a positive gap that reads as an exact tie and is a floor, not the ceiling round 2 adopted | the emitter now prints the tightest bound the printed precision carries (0.001) |
| 10 | "This is the one pair that meets both conditions" contradicts S7, which says the all-product pair meets them too | "This pair meets both conditions" |
| 11 | the Conclusion credited the MLP pairs with realizing the shift; the Santander MLP's shift is identifiable on one of its labels, and its 98\% is the ideal shift's share of the loss, not a realization | the clause now states only what Figure 2 supports: the inversion pays where nothing saturated |
| 12 | **the Santander weight-strength arms were computed for the release and quoted nowhere in this version**, leaving "one headline weight regime" as a bare caveat in a paper whose Section 4 is a dose-response | the Limitations now carry the dose on the headline dataset: raw and saturation at $\sqrt r$ and at $10r$, and the per-label repair of both |

## Refuted

| reviewer | claim | why |
|---|---|---|
| F1 | "$\ln w_j$ up to 15.9" is a floor | the macro is not used in this version's main text or supplement |
| F1 | Table 1's caption claims "within 0.005 of its ceiling" where the Santander MLP repair exceeds its ceiling | the bound is over the four pairs and holds in absolute value (the four gaps are 0.003, 0.005, -0.000 and 0.004) |
| F2 | the 12-page body relies on compressed float spacing | true but not a defect: the class, margins, font size and leading are untouched; only `\textfloatsep`, `\floatsep` and the caption skips are reduced. Measured: at the llncs defaults, and at half-way values, the body runs to page 13. Left to the author (reported) |
| F2 | Figure 2B should become a table and the related-work section needs the CTR negative-downsampling line | held for the next revision: both cost body space that the page limit does not have |

## Offsetting cuts (no evidence removed)

Related Work: "applies to top-$N$ predictions within rank groups" → "applies within rank groups"; "while per-label
calibration is deferred to future work" → "per-label calibration being left to future work"; "the residual
reliability of fixed decisions" → "the reliability of fixed decisions"; "but that residual is defined on" → "but
defined on"; "Per-class residual offsets" → "Per-class offsets"; two sentences about long-tailed recognition and the
tree-ensemble control tightened. Section 4: the wide-grid sentence. Limitations: "The large-scale evidence is two
recommendation benchmarks" → "The evidence is two benchmarks"; three clauses tightened. Conclusion: "On two
recommendation benchmarks" → "On two benchmarks"; "On our benchmarks a weight that was not needed" → "A weight not
needed". Body ends on page 12; main 15 pages; supplement 15 pages (the figure that was missing now occupies one).

## Verification after the round

`make_ecir.sh` all checks passed; `pytest` 8 passed; `verify_numbers.py` OK; `check_release_safety.py` 0 matches;
`check_result_provenance.py` OK; Figure S1 present in the supplement (caption, label and form XObjects).
Open for the author: the float-spacing decision, and the arXiv v2 fix of the same figure defect.

## Round 8, second half: copy-editing, notation, bibliography and LNCS source compliance (reviewer F3)

Fifty items, each with the replacement; the ten marked MUST are applied, with the bibliography and the page
setup. The reviewer's two deliberate non-items were the abstract length (settled in round 5; 331 words) and
the compressed float spacing (settled by the author, see the format-compliance entry in `docs/ecir_plan.md`).

| # | finding | fix |
|---|---|---|
| 1 | **the submitted reference list printed "Xgboost", "Lightgbm" and "Mulan: A java library"**: `splncs04` sentence-cases titles, and seven entries were not brace-protected | `{XGBoost}`, `{LightGBM}`, `{MULAN}: A {J}ava`, `{SmartCal}`, `Top-{N}`, `? {A}n`, `{Santander Product Recommendation}`; the rendered list now reads correctly |
| 2 | **the PDF was US Letter**; LNCS is an A4 series and the build script printed the page size without checking it | `\documentclass[runningheads,a4paper]{llncs}`; measured: the type area is fixed by the class, so the pagination is unchanged (body still ends on page 12) |
| 3 | two comma splices (the NDCG interval sentence; the Instacart MLP sentence) and one dangling participle ("retrained with margins stored, the margin orders …") | semicolons; "when the pair is retrained with margins stored" |
| 4 | the abstract's compound subject took a singular verb ("how far a learner realizes …, and which repair then works, **has** not been measured") | "have not been measured" |
| 5 | Figure 2's caption used "fewer" for a share and an elliptical "filled:" | "models with cells at exactly 1.0 (share shown); filled: a saturated share below $10^{-4}$" |
| 6 | $\delta_j$ was used three times in the Corollary 2 proof without being defined | the proof now opens by defining the residual |
| 7 | **overfull boxes**: 21.4 pt in the main text (the unbreakable weight set $w_j\in\{1,\sqrt{r_j},r_j,10r_j\}$) and 48.8 pt in the supplement (Table S22, the only table set in `\small`) | break points inside the set; the table set in `\scriptsize` like its siblings. `main.log` now reports **no** overfull box; the supplement's worst is 4.3 pt |
| 8 | Table S32 inherited Table S28's column gloss, which names `pos_weight`, although S32 is a LightGBM pair | the caption names the per-label weight of a LightGBM pair |
| 9 | the 32 references to the supplement each expanded to "online supplement, S<n>" | the macro prints "Supp.~S<n>" and the first citation says once what "Supp." is and that it is not an appendix (appendices count against the ECIR page limit). This paid for the round's additions |
| 10 | five bibliography entries are never cited (carried over from the longer version): Alexandari2020MLLS, Dembczynski2012Univariate, Lipton2018LabelShift, Rahimi2020IntraOrder, Thies2026LabelRankingCalib | left in the `.bib` (they do not reach `main.bbl`, so the reference list is unaffected); recorded here |

Clean, with the check named: every `\cite` key resolves (no missing key); theorem numbering matches the
supplement's hard-coded references; the ladder-style tables S28, S29 and S32 have byte-identical headers; the
"--" convention and the decimal places are consistent; anonymity clean (no `\thanks`, acknowledgement, funding,
footnote, institution or self-citation; the PDF Author field is empty; the only URL is the anonymous mirror);
LNCS source compliance clean (`\keywords`, no author block, section numbering, `\paragraph` usage); spelling is
consistently Oxford English.

### Verification after the round

`make_ecir.sh` all checks passed (A4, body on page 12, 15 pages, supplement 15 pages with Figure S1 present);
`pytest` 8 passed; `verify_numbers.py` OK; `check_release_safety.py` 0 matches; `check_result_provenance.py` OK;
`build_primary_arrays.py --check` OK (46 lines); no overfull box in the main text.

# Audit round 9 (2026-09-14): readability at print size, and Figure 2 by author request

Scope: how a reviewer reads the printed PDF once. One Claude reviewer rendered every body page and the
supplement's figure pages and read them as images; three Claude agents then fixed Figures 1, 3 and S1 in
separate git worktrees (every change behind the `--ecir` flag, printed heights measured before and after), and
their commits were reviewed and merged. The text edits were made in one atomic patch. A forced reboot interrupted
the round once (seven generated table bodies were NUL-filled and were restored from HEAD; recorded in the plan).

## Accepted and fixed: text

| # | finding (verified) | fix |
|---|---|---|
| B1 | Contribution 1 defined slippage, its ceiling part and its residue in one nested sentence, then packed six shares into the next | the definition is its own sentence; the train-row draws move to Section 3's decomposition paragraph and the Instacart MLP share (above 100%) to the "Three learners" paragraph, so no share is dropped |
| B1 | Contribution 3 used the test-split and deployment protocols before Section 3 defines them, with precision@7 and recall@7 in the same clause | the contribution keeps the ceiling claim and points to Table 1; the rest stays in Section 3 and S8 |
| B1 | the bootstrap sentence carried twelve numbers and a comma splice | three sentences |
| B1 | the first Limitations sentence carried about ten numbers and introduced Corel16k | three sentences: scope, the Santander dose, the Corel16k check |
| M1 | Table 1's repair row said "per-label iso, dead->prior" where the figures and the text say "per-label isotonic, prior fallback"; LGBM-w and LGBM-0 were not tied to the table's w=r / w=1 | the row is renamed (the frozen v3 body is transformed, not rewritten); the caption ties the names |
| M3 | Table 1's caption opened with the protocol and ended with its claim, which needed the ceiling row five rows lower | the caption opens with the claim, and the ceiling row now sits directly under the bold row |
| M4 | "0.802 against 0.785" beside Table 1's 0.784 read as a typo | "for that retrained pair's stored probabilities" |
| M5 | the intercept-only rung appears in neither Table 1 nor Figure 1 | pointer to Supp. Table S1 |
| M6 | Figure 2's caption did not say which markers are the two models where the inversion pays | named (Santander LightGBM at c=5 and the Instacart MLP) |
| M7 | "gives 0.784, 0.828 and 0.819" left the three models unnamed | each number carries its model |
| M8, m7 | the Conclusion had a garden-path sentence, used "tie residue" and "takeover" undefined, and gave one of Figure 2's two conditions | rewritten with both conditions and defined terms |
| m1 | the abstract's MULAN sentence ran about seventy words | split |
| m2 | "Supp." was defined twice | the definition stays at its first use; Section 2 keeps only the pointer |
| m3 | "ladder" was used before it was introduced | "the repair ladder of Table 1" |
| m4 | $\hat\pi_j$ was printed in Proposition 2 and Remark 2 and never defined. **Round 7 had refuted this wrongly**: that check searched for `\hat{\pi}` with braces, while the source writes `\hat\pi` | defined in the Setup as the training estimate of the prevalence |
| m8 | "a fall of between -0.001 and -0.041" (double negative) | "is between" |
| m9 | "the grid is no boundary"; Recipe step 5's elliptical "the shared map is not (...)" | "Extending the grid ... changes little"; the step states the failure count as a clause |

## Accepted and fixed: figures (agents in worktrees, merged)

| figure | findings (all reproduced at print size) | fix |
|---|---|---|
| Figure 2 (author request, before the review) | both panels printed at 0.89 and 0.93 of natural size, so 7.5 pt type printed at 6.7-7.0 pt; panel A's cap labels collided; panel B's axis label was clipped | both panels at 0.90 scale with 8.3 pt design type (7.5 pt printed) and equal printed height; four of six cap labels; panel B legend inside and a two-line axis label; notes moved to the caption; Figure 1 kept byte-identical |
| Figure 1 | the Instacart open marker sat between the bar and "0.131"; "0.225 above w=1 raw" invited "the repair beats the unweighted model"; reference labels cut by their ticks; slippage and inversion bars shared a colour; the ceiling tick was invisible; "P-TopFreq" vs "repeat-purchase" | marker value printed next to the marker; like-for-like label "(w=1 calibrated 0.250)"; padded labels; a distinct Okabe-Ito colour for the inversion; a dark ceiling tick; "repeat-purchase" |
| Figure 3 | the blue and vermilion filled markers had the same grey level; the weighted marker hid the unweighted one; the grey segment plus the popularity tick mimicked the legend glyph; adjacent panels read "1 0" | blue square above and orange dot below the row; orange segment; tick-only legend glyph; the "0" label on the first panel only. **The ECIR caption said the segment joins the weighted raw score to its repaired score, while the code drew it from the unweighted to the weighted raw score**; the figure now draws what the caption says. The arXiv caption does not describe the segment, so v1 has no such contradiction |
| Figure S1 (supplement) | in-plot text printed at 5.6-6.9 pt; blue marked saturated labels, which means the unweighted model in the main figures | an ECIR-only file at the supplement's text width with 7.5 pt text and grey open triangles; the frozen v0.4.1 figure is untouched |

## Not adopted

| finding | why |
|---|---|
| M6 "(share shown)" in Figure 2's caption | already fixed: the reviewer read a build from before the caption edit |
| m8b capitalisation of "corel5k, delicious, genbase" in one sentence | minor; left |
| m11 supplement tables at `\footnotesize` | supplement only, and wider tables risk overfull boxes |

## Verification after the round

`make_ecir.sh` all checks passed (body on page 12, main 15 pages, supplement 15 pages); the arXiv outputs of the
three figure scripts are unchanged (every change behind `--ecir`; the Figure 1 agent compared the regenerated arXiv
figure pixel for pixel); the release manifest regenerated in the same commit; CI run on the pushed head.

## Round 10 (2026-09-14): did the page-12 cuts cost anything; adversarial ECIR review; cross-artifact sync

Three Claude agents, read-only, on HEAD d114bed (stacked Figure 2 and its offsetting cuts). Reports kept in
`docs/audits/round10/` (cuts, review, sync). Every finding below was checked against the diff, the result JSON or
the code before it was adopted.

### Cuts impact (verdict: net better, four qualifiers had to go back)

| # | lost in d114bed | fix |
|---|---|---|
| D1 | the raw-margin arm "ranks worse alone" (only S8 kept it), so Recipe (2) read as if storing margins fixes the ties | restored |
| D2 | "no separable map reaches" dropped "of the stored probabilities", which the margin arm contradicts | restored |
| D3 | "below the baseline" no longer said which baseline (nearest antecedent: Santander popularity) | "repeat-purchase baseline" |
| D4 | "customer-months" also covered Instacart, whose rows are users | "Santander's customer-months" |

### Adversarial review (scores 3 / 3 / 2.5 / 2.5, overall borderline 2.5 of 5): adopted

| # | finding (verified) | fix |
|---|---|---|
| R1 | the body gave only the second-machine gap (0.111 vs 0.117) for the collapse depth, while `santander_seeds.json` has raw 0.032 / 0.120 / 0.125 over three train-row draws | Limitations now quotes `\nseedSraw` beside the stable odds share `\nseedOddsShare` and repair `\nseedSplIsoPrior` |
| R2 | "AUC 0.424, the popularity level": `within_label_auc` is a per-label ROC AUC, so a constant score gives 0.5; the unweighted Instacart MLP is at 0.4235 / 0.4240 / 0.4243 on three seeds | "fails to learn (within-label AUC 0.424 on three seeds, below the 0.5 of a constant score)"; Recipe (1) sign "at or below 0.5"; Conclusion "where the unweighted fit failed"; the supplement's all-product MLP sentence likewise (derive rule) |
| A3/A4 | "benign or mildly harmful on most datasets and collapses where the labels are many": 16 of 55 cells lose more than 0.05 on 6 of 11 datasets; one collapse cell is genbase XGBoost (27 labels) | abstract gives counts (new macros `\nnLossCells`, `\nnLossDatasets`); Figure 3 title gives the collapse count |
| A5 | "the collapse and its repair reproduce on 11 benchmarks and 5 learners": the genbase XGBoost repair reaches 0.412 against 0.568 | Contribution 3: collapse in 8 cells, repair on delicious and Corel5k, not for XGBoost on genbase |
| A6 | abstract "hurts where positives are scarce" vs Section 4 "no threshold on calibration positives separates the cases" | "hurts some unweighted models on small calibration splits" |
| A7 | selection-rule failures counted, size not given (worst 0.134, genbase XGBoost w=1) | "(at worst `\ntauSelWorstLoss`)" |
| A8 | "a step budget that makes the account falsifiable": Prop. 2 holds by construction | "A step budget that bounds the realized shift" |
| 10 | Prop. 2 assumes a common start; argued for LightGBM only | Three learners: XGBoost arms start from the prior (`train_matched_pair_xgb.py` sets the intercept as a base margin in both arms) |

Not adopted: He et al. 2014 (CTR down-sampling recalibration) - unverified citation, no space; a standard
next-basket learner - new experiments after the 09-26 freeze; the Santander evaluation population - already stated
in the Data paragraph; "the takeover needs a pass-through wrapper" - Remark 2 already says so.

### Sync audit: adopted

- Figure 2 caption said the Instacart MLP sits "near 100%"; recomputed 129.1% (Santander c=5 98.1%) -> "above it".
- Supplement Table S18 caption said no capped unweighted arm was trained on Instacart -> points to the twins table (derive rule).
- `make_fig1.py` comment named the other version; both ECIR figure docstrings still described side-by-side panels.
- README withdrew wording ("decides the sign", "repairs nothing beyond tie resolution"); REPRODUCE.md used
  another version's figure and table numbers -> figures named by content.
- Offsets for the added text (body back to page 12): the round-200 aside in Section 3, the raw-margin restatement,
  the association sentence and the saturation share in Limitations, and "(paired intervals)" in the Conclusion, all
  stated elsewhere in the body.

Deferred to notification (arXiv v2 errata list and public main) are listed in `docs/audits/round10/r10_sync.md` §5.

## Round 11 (2026-09-14): the submission package (EasyChair fields, abstract, attachments) and continuity with arXiv v1

A workflow of 13 Claude agents on HEAD e3d7fc4. Six read-only auditors, one lens each: A the abstract's claims against
the evidence, B continuity with arXiv v1 (v0.4.1), C EasyChair fields and CFP compliance, D the supplement and the live
anonymous mirror, E an adversarial PC member at bidding time, F copy-editing. One skeptic per lens tried to refute every
finding, and an editor merged the survivors. The EasyChair page needs a login, so the registered state was rebuilt
from git a4ef140 and `ecir_plan.md` (title = the arXiv v1 title, the 09-12 abstract, GPUs = no). Every adopted item was
re-checked against the files before it was applied. ECIR 2027 CFP checked on 2026-09-14: preprints allowed, but they
must not be cited; appendices count toward the 12 pages; nothing is said about supplementary files. The skeptic for
lens E was flagged by the harness for a destructive git command. Its transcript shows only `git show`, and the
working tree, HEAD and `dev` were unchanged.

### Accepted and fixed

| # | finding (verified) | fix |
|---|---|---|
| A1 | abstract "but only if labels without calibration positives are mapped to their prior": exclusion repairs as well (`\nSplIsoExcl` 0.785 vs `\nSplIsoPrior` 0.784; identity `\nSplIsoId` 0.465) | "... to `\nSplIsoPrior` if labels without calibration positives are mapped to their prior, but not if they are passed through" |
| A2 | "on delicious and Corel5k the same repair returns it to the unweighted level": 5 of the 7 collapsed cells there stay 0.003-0.014 below the unweighted model under the same calibrator; only the default LightGBM reaches it (as `main.tex` (i) says) | abstract, Contribution 3 and the Figure 3 title scoped to the default LightGBM; "public" cut from "public MULAN benchmarks" |
| A3 | `\nnLossCells`/`\nnLossDatasets` appeared only in the abstract | Section 4 (i) states them; offsets in the same paragraph: ", both below their popularity baselines" and the second "(Supp. S6)" (still cited in the lead sentence and in the Figure 3 caption) |
| A4 | "for the boosted pairs ... 23%" also covers the XGBoost pair (22%) | "for the LightGBM pairs" (abstract, Contribution 1) |
| A7 | "the default learner" undefined in the abstract | "for that learner" (the default LightGBM just named); Contribution 3 "for the default LightGBM" |
| F | copy-edit: sentence 2 split at the gap statement; sentence 5 split ("Without a cap, ..."); sentence 6 split (no dash); "nat of shift" -> "a log-odds shift of at most"; the line-initial "8. On delicious" -> "in 8 cells."; term bridge "\emph{odds-shift} or \emph{class-weight slippage}" (leads with the arXiv and body term, names the title term); Contribution 1 "Slippage has two parts", "for the MLP pairs the share is far larger, so it is a property of the pair"; Contribution 3 "where" no longer attaches the calibration harm to genbase XGBoost; "akin to" | applied |
| D1 | README (shipped in the mirror): "the paper states them as conditions" vs the body's "an association rather than a proven condition" | "reports the two properties as an association across the evaluated models, not as a proven condition" |
| D2/E5 | README TL;DR: "repairs the rest, and the same collapse and repair reproduce on 11 public MULAN benchmarks and 5 learners. Don't reweight, calibrate" | collapse in 8 of 55 learner cells; repair for the default LightGBM on delicious and Corel5k, not XGBoost on genbase; "Prefer an unweighted fit; if label-specific weights are kept, calibrate per label" (Recipe (1)-(2)) |
| D3 | mirror README promised a prose check and a `git status` check that cannot run in a mirror without `.tex` sources or git; the exporter's text said the gate "fails on any byte difference" of the table bodies (it diffs only `numbers.tex`) | mirror-only rewrites in `export_anonymous_mirror.py`: `sha256sum -c SHA256SUMS.txt` after the gate; "steps 2 and 3 have nothing to check here"; "fails if the macro file differs" |
| D4 | supplement "Every number is a macro": the Table S7 caption types "10 code bases" | derive rule: "Every result number except the code-base count in the Table~S7 caption is a macro" |
| D5 | supplement S6 "The tables of this appendix": the main text says the supplement is not an appendix | derive rule: "this section" |
| B1/C1/C3 | EasyChair Submission 75 still carries the arXiv v1 title word for word, the 09-12 abstract (arXiv-only clauses) and GPUs = no | author action recommended now (before 09-21), abstract re-pasted at 10-03; not a file change |
| B2-B5 | arXiv v1 overclaims that ECIR corrected are missing from the v2 errata list | added to `docs/audits/round10/r10_sync.md` §5 |

### Refuted or not adopted

| # | claim | why |
|---|---|---|
| A5 | "cell" used in two senses in the abstract | the dataset-by-learner sense is always "learner cells"; "saturated cells" is the body's definition and is used in the lemma and figures |
| A6 | "beyond the reach of any separable map of the stored probabilities" overstates | settled in rounds 1, 3 and 10: within a label every stored 1.0 maps to one value; across labels only a fixed label order is possible |
| B6 | arXiv "the one dataset with such twins" outdated | true of v1's evidence; a v2 decision (§5 item 13), not an erratum |
| B7 | "odds-shift slippage" absent from the ECIR title and keywords | deliberate during review; the abstract bridges both terms |
| C2 | abstract above the LNCS 150-250-word guidance | settled in rounds 5 and 8; the CFP desk-rejects only over-length papers; cutting would remove the gap statement, the term bridge, the proof pointer or the counts. Round 11 shortens it (1,960 -> 1,947 characters) |
| C4 | GenAI statement needed in the review PDF | radio answer recorded; disclosure sentence at camera-ready; no CFP rule requires it at review |
| C5 | seven keywords | llncs sets no limit; verified in round 5 |
| C6 | plain-text "Tηc" | deliberate (make_abstract.py); juxtaposition is standard |
| C7 | reduced float and caption skips | author decision A |
| D6 | supplement XMP names ACM (acmart) | cosmetic, no identity; the proposed pdfcreator change would not remove dc:publisher |
| E1 | the abstract should list the recipe | a deliberate page cut in round 9; page 1 and page 12 are full |
| E2 | the abstract and title read as ML theory to RecSys bidders | ordering fixed in round 2; the proposed "empty the top-K list" widens a claim; title is the author's decision |
| E3 | the Instacart baseline should be in the abstract or Introduction | disclosed in the Figure 1 caption, Table 1, Section 3 and Limitations; the offset would delete a round-10 qualifier |
| E4 | Caplin et al. should move to the Contributions | handled in round 3 (P0-3); Contribution 3 states what is new; no page room |
| E6 | name the Santander task in the abstract | +23 characters with no cut left that is not an accepted fix; the Introduction says "product-recommendation benchmarks" |
| E7 | 23% is the highest draw | a higher odds share is the conservative value for the slippage thesis; the spread is in Limitations |
| E8 | "When Weighted Odds Fail" implies Elkan's identity is false | the model ranks by weighted odds, and that ranking fails; title is the author's decision |

### Continuity with arXiv v1 (v0.4.1): every change is a narrowing, a correction or new evidence

| claim | arXiv v1 | ECIR | type |
|---|---|---|---|
| slippage | "the gap between the promised shift and the realized one" | "the top-K loss that the promised shift does not explain", named odds-shift or class-weight slippage | corrected (round 8) |
| gap | "has not been measured" | "... for the cross-label top-K ranking such weights are used in" | narrowed (round 3) |
| pairs | LightGBM and MLP | LightGBM, XGBoost and MLP; the odds shares scoped to the LightGBM pairs | new evidence |
| step budget | "at most Tηc nat of shift ..., which a cap sweep confirms"; "makes the account falsifiable" | "a log-odds shift of at most Tηc"; "bounds the realized shift" | narrowed (round 4) |
| ties | "beyond the reach of any separable map" | "... of the stored probabilities" | narrowed (round 1) |
| inversion | "therefore pays only where ..." | "In the evaluated models ... pays only where ..." | narrowed (round 4) |
| dead labels | "but only if ... mapped to their prior rather than passed through" | "if ... mapped to their prior, but not if they are passed through" | corrected (round 11) |
| MULAN collapse | "loses more than half of its MAP@K in 8 of 55 cells" | "collapses the ranking (below half the unweighted score) in 8 cells"; loss above 0.05 in 16 cells on 6 datasets | wording, same count; new count |
| MULAN repair | "returns it to the unweighted level"; "the collapse and its repair reproduce on 11 benchmarks and 5 learners" | the default LightGBM on delicious and Corel5k; not XGBoost on genbase | narrowed (rounds 4, 11) |
| calibration harm | "hurts where positives are scarce" | "hurts some unweighted models on small calibration splits" | corrected (round 4) |
| title | "Odds-Shift Slippage in One-vs-Rest Rankers: ..." | "When Weighted Odds Fail: ... Class-Weight Slippage ..." | author decision 09-14; body term unchanged |

Every macro shared with v0.4.1 has the same value (the freeze check in `make_ecir.sh` passes).

### Verification after the round

`make_ecir.sh`: all checks passed, body on page 12, References from page 13; EasyChair abstract 1,947 characters,
324 words (was 1,960 / 326); 7 keywords unchanged; title unchanged.

### Round 11b (2026-09-14): the main PDF alone, as a reviewer who never opens the supplement

Trigger: the author uploaded the PDF to EasyChair (Sep 14, 13:50) and asked whether title, abstract and main PDF carry
the paper without the supplement. EasyChair rewrites the uploaded file (metadata stripped, 686,157 bytes, SHA-256
ae85d2cb…), but its 15 pages have identical text, fonts and images to the submission copy (a0c4af5f…). One read-only
Claude agent reviewed only the main PDF, and a script checked every cross-reference and supplement pointer.

| # | finding (verified) | fix |
|---|---|---|
| P1 | p.3 "the derivations are in the online supplement (Section 6)": `\cref{sec:discussion}` printed Section 6 (Discussion); the proofs are Supp. S9 (missed by round 11) | `(\Supp{S9})` |
| P2 | the recipe is first reachable on p.11 | Introduction: "... answer them in order, and Section 6 turns the answers into a recipe" (no added line) |
| P3 | abstract "removes for that learner": antecedent ambiguous after "some unweighted models" | "for the default LightGBM" (1,955 characters) |
| P4 | Table 1 shows the saturated Santander MLP's inversion 0.112 -> 0.247 (`\nMelkanShare` = 21% of the loss), while Figure 2B omits it and p.8 says the inversion "barely moves the uncapped models" | p.8 "pays (returns most of the loss)" and "the uncapped boosters"; Figure 2 caption: the omitted Santander MLP's "inversion returns 21% of the loss" |
| P5 | "6 of 110 cells" never says what a cell is there (a cell is defined as a (row, label) score; "learner cells" are dataset x learner) | Section 4: "of the 110 dataset--learner--weight cells" |
| P6 | Limitations "the pre-registered T*=200" undefined; "the larger Corel16k (153 labels)" reads as more labels than Corel5k (374) | "T*=200, the checkpoint a rule fixed in advance picks on the validation period"; "larger" cut; offset: "Without a cap the budget bounds nothing, and the realized shift is measurable only where no cell saturates." (Corollary 2 and Section 3 state it) |

Refuted or not adopted: the reviewer's wording for the tuned pair ("repair of its weighted arm") was wrong: 0.249 is
`\nTNplIsoPrior`, the unweighted arm; the XGBoost "ahead at the other 2 caps" is correct (twins at c in {0.3, 1, 5});
"no per-label map ... can reorder (Lemma 1)" was settled in rounds 1, 3, 10 and 11; "Proposition 2 holds at every cap"
is not vacuous (the check caught XGBoost's base_score clamp, E5); the twin intervals at the other caps, the tau choices
and the WGB ceiling stay in the supplement (page limit; every headline number is in the body); replacing the RQ
sentence or putting the recipe into the abstract reverses the page-1 decisions of rounds 3 and 9 (author decision,
not adopted); Figure 2B's legend labels are minor.

`make_ecir.sh`: all checks passed, body on page 12. The EasyChair abstract and the uploaded PDF must be replaced.

## Round 12 (2026-09-15): integrated audit against two external assessments; all P0-P2 units approved by the author

Inputs: the author's integrated audit specification (with the GPT Think Deeper assessment in its sections 2-3) and a
Gemini Pro assessment. Roles run as Claude sub-agents (3 read-only sweeps: mirror consistency, anonymity, number
traceability; 4 reviewers: theory+statistics, IR+novelty+red team with both assessments scored item by item,
desk-reject+artifact+meta-review, PDF-only). No external model was called. Reports (EXECUTIVE_AUDIT,
ASSESSMENT_COMPARISON, CLAIM_LEDGER, REBUTTAL_MATRIX, CONSISTENCY_REPORT, ANONYMITY_REPORT, REPRODUCIBILITY_REPORT,
RELATED_WORK_NOVELTY_REPORT, EDIT_PLAN, PATCHES_FOR_APPROVAL, MOCK_REVIEWS, SUBMISSION_GATE) were delivered to the
author from the session scratchpad. Mirror gates on a fresh copy: sha256sum -c rc=0, verify_numbers.py OK (prose scan
vacuous: no .tex shipped), sha256sum -c rc=0 again, pytest 8 passed. CI failure e-mails of 2026-09-13/14: 13 runs
failed on "SHA256SUMS.txt is stale" (manifest not regenerated in the same commit); green since e075faa.

### Accepted and applied

| # | finding (verified) | fix |
|---|---|---|
| P0-2 | mirror REPRODUCE.md "Not shipped, build them yourself: main.pdf, supplement.pdf, main.bbl" while the PDFs are shipped | exporter EXACT rewrite: shipped compiled, sources and main.bbl not in the mirror |
| P0-3 | reference [14] Kaggle competition URL returns 404 (/c/ and /competitions/) | new ECIR-only bib entry `Instacart2017Data` (dataset mirror, 200) cited by the ECIR main text; `Instacart2017` unchanged for the frozen arXiv text |
| P1-1 | "Two regimes produce it" reads as a complete causal account; ties explain 3-8% of the Santander loss (`\ntieShare`, `\ntieShareUnw`, `\ntieShareOracle`) | "a measured residual rather than a cause. Two mechanisms we can bound feed it" |
| P1-2 | the headline interval +0.024 [+0.022, +0.026] holds the trained pair fixed; the three train-row draws give 0.0175-0.0198 | new macro `\nseedNminusSplIsoPrior` (0.019 ± 0.001, from santander_seeds.json) beside the interval, "which hold the trained pair fixed" |
| P1-3 | the 600-round pair missed its pre-registered success criterion (tuned unweighted raw >= 0.303; observed 0.078, docs/ecir_plan.md PRE-REGISTERED) but was listed among three controls against under-fitting | "Two controls argue against under-fitting"; the pair "missed the target fixed before training" |
| P1-4 | Proposition 2 "the intended shift is unrealizable" at T·η·c < ln w_j, although only b_j is bounded there (pointwise up to 2T·η·c; Santander c=5: 15.0 < 15.9) | "no prevalence-matching shift reaches ln w_j" |
| P1-5 | Lemma 1's boosted-case "fixed point" sentence is unproven; for a fixed partition the leaf optimum moves by exactly ln w in logit space | "for boosting it is a heuristic … the analytic inversion fails through the partitions and leaf steps the weight changes and through margins above `\nsatMarginF` nat stored as 1.0" |
| P1-6 | the body attributes ties to float32 only; float64 probabilities still leave 17.57% of cells at 1.0 (Supp. Table S21); an external assessment claimed float64 fixes saturation | `\nSmarginSatProbD` quoted in the Data paragraph |
| P1-7 (b) | abstract repair value 0.784 is the test-split protocol; deployment 0.780 | abstract: "to 0.784 (0.780 with the calibrator fitted on the validation period)", the arXiv v1 wording (2,015 characters) |
| P1-8 | REPRODUCE "arrays archived with the release" vs DATA "no prediction array is shipped"; "Everything on Santander and Instacart" reproducible although three scorers are not; DATA suggests the legacy arrays can be regenerated; code/README "every result file carries _meta with input hashes" | wording corrected in REPRODUCE.md, DATA.md, code/README.md |
| P2-A | mirror README title `Top-$K$`; no clickable links; "every number is a macro"; verify comment "table bodies, byte for byte"; fetch_provenance list incomplete | plain "Top-K"; reviewer quick links; "every result number … or a cell of a generated table body"; "table bodies checked by the second sha256sum -c"; list completed |
| P2-B | dead_label_survey.md: "17 implementation rows in 11 code bases" (the table has 19 rows in 11 code bases; Table S7 merges two netcal rows and omits ml-insights: 17 rows in 10); working-note wording ("session scratchpad", "WebFetch"); mirror REPRODUCE S8 list stale | counts and wording corrected; S8 list completed |
| P2-C | ± undefined; Figure 2B reference is the uncapped unweighted model, not the capped twin (0.808 vs 0.823); Corollary 2 conditions are sufficient only; Remark 1's population-limit claim needs a monotone score; precision@7 gap −0.000 not in the body; the Santander capped twins were trained on a second machine | "mean ± SD"; "overtakes its uncapped unweighted model"; "(sufficient conditions)"; Remark 1 reworded; precision@7 gap beside NDCG; "(on a second machine)" |
| P2-D | Japanese comments in code/santander_train (27 lines; weak identity signal) | translated |
| CI-1 | recurrence of manifest-stale failures; Node 20 deprecation | `.githooks/pre-commit` runs `export_public_release.py --check` (core.hooksPath set locally); actions/checkout@v5, actions/setup-python@v6 (node24) |

Offsetting cuts (each statement stays elsewhere in the body): the Related-Work sentence on propensity-scored metrics
(Jain2016 cited in the Introduction); the LGBM-0 calibrated score and AUC sentence (Table 1); the odds-share draw
spread on p.7 (Limitations); "as Proposition 2 assumes"; the Conclusion's inversion clause (abstract, Contribution 2,
Section 3); "the ordering statements hold for any K" (same paragraph); the "Supp." gloss shortened; the Lemma
paragraph's repeated inversion clause; "Proposition 2 holds at every cap" (Contribution 2, Figure 2 caption); "(the
float32 rounding threshold below one)"; "which a cap prevents at training time" (Recipe (2)).

### Refuted or not adopted

| # | claim | why |
|---|---|---|
| A1 prop. | limit saturation claims to float32 | float64 probabilities still saturate (17.57%); the scope is "stored probabilities" |
| A2-A | no Transformer sequential recommenders | object is per-label positive-class weights in one-vs-rest rankers; MLP and logistic regression covered; future work |
| A2-C | float64 fixes saturation | refuted by Supp. Table S21 (now also in the body) |
| A2-D | justify isotonic regression as avoiding retraining (latency vs compute) | the paper claims no compute saving; its capped-twin result argues for retraining unweighted where possible |
| REPRODUCE chunked.py `--out-dir results` "writes to the wrong folder" | `--out-dir` is also the directory the arrays are read from (code/chunked.py:79, 88); not changed |
| XGBoost cap count "3 vs 4" | twins exist at c in {0.3, 1, 5}; the text is correct |
| "no per-label map … can reorder (Lemma 1)" overclaim | settled in rounds 1, 3, 10, 11 |
| P3 items | XGBoost PR #12549 clause, clustering bound, selection rule on Corel16k, figure creation dates, shipping scrubbed .tex: proposals only, not applied |

`make_ecir.sh`: all checks passed, body on page 12, References from page 13; v0.4.1 macros: 0 deletions.
