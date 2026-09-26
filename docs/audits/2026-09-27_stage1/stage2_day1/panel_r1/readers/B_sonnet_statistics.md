# Blind Review — Reader B (Statistics-minded), ECIR 2027 Full Paper

## 1. Summary

The paper studies per-label positive-class weights in one-vs-rest top-K boosted rankers (LightGBM/XGBoost). It defines "class-weight slippage" as the gap between the log-odds shift a class weight *promises* (ln w_j) and the shift a boosted model actually *realizes* against an unweighted "twin" trained the same way. It shows, on Santander (24 labels) and Instacart (4,000 labels), that under a leaf-step cap the realized shift falls well short of the promise (a median 0.19–0.75 of ln w_j on Santander), while uncapped models saturate scores at 1.0 for a sizeable share of cells. A step-budget bound (Theorem 1) gives a deterministic ceiling on how far T boosting rounds can move a score from its start, which the authors use to separate "guaranteed" shortfall from merely "observed" shortfall. The paper's main deliverable is a registered, matched-twin audit (a factorial over 7 settings × 2 starts × 2 budgets, plus one Instacart cell) that issues per-configuration "keep the weight" / "keep the twin" / "undecided" verdicts using a pre-specified margin-based decision rule, evaluated by a customer/user-clustered paired bootstrap. Two cells (Santander XGBoost factorial, Santander milder-weight LightGBM) are still pending and print as incomplete by design. The authors conclude that class weights mostly fail to deliver their promised shift under a cap, largely deliver it from a weighted-prior start, and that whether the weight is worth "keeping" is an empirical, per-configuration question that their bound alone cannot answer.

## 2. Official viewpoint scores (1–5)

- ORIGINALITY: 3
- RESEARCH QUALITY: 4
- SIGNIFICANCE / CONTRIBUTION: 3
- RELEVANCE TO IR: 4
- PAPER CLARITY: 2
- INTEREST TO AUDIENCE: 3
- PAPER SIGNIFICANCE: 3

## 3. STRENGTHS

1. A registered, hashed, dated analysis-plan trail (Supp. Table S-P, ~60 plan/deviation entries with SHA-256s) that separates "registered," "not registered (dated)," and "chosen after the results" claims — unusually strong provenance for a venue submission (Sec. 6, Supp. S8/Table S-P).
2. Correct use of a paired **cluster** bootstrap that resamples customers/users rather than rows, respecting the fact that Santander/Instacart test rows are not i.i.d. across customers (Sec. 6, p.7; Supp. Table S-34/S22).
3. Theorem 1's step-budget bound is a simple, correctly derived deterministic (Lipschitz-style) inequality, and the paper is careful to keep "guaranteed" language distinct from "observed" language throughout (Fig. 2 caption, p.6).
4. A margin-sensitivity robustness check across three MAP@7 and three rare-tercile-recall margins, showing exactly which categorical verdicts are margin-dependent (Supp. Table S-M) — a check most empirical ML/IR papers omit entirely.
5. An explicit, unhedged admission that "there is no test across draws and no error rate controlled across settings" (p.8), rather than presenting the factorial as if it were a controlled multiple-testing experiment.

## 4. WEAKNESSES (most damaging first)

1. **Pseudo-replication in the registered draws (p.8–9, p.12; Supp. S8 "Train-row draws").** The five "90% training-row draws" that back nearly every "in every draw" verdict in Table 2 and Figs. S4–S6 pairwise share about 81% of their training rows (Supp. S8). These are not 5 independent replicates of "would the weight help on new data" — they are 5 heavily overlapping resamples of essentially the same fit, so they mostly reveal within-corpus estimation noise, not generalization. This caveat appears **only in the supplement**; the 12-page body repeats "in every draw" (pp. 8, 9, 12) as if it denoted independent evidence.
2. **No uncertainty on the paper's most-quoted numbers (p.2 Fig. 1; p.5).** The headline slippage decomposition (raw 0.808 → 0.117; "0.529 = 77% of the 0.690 gap"; "18% to 23% of the drop") comes from a **single, unseeded, dated full-data run per arm**. The only variance estimate for this exact quantity — six re-seeded draws giving a range of 18–23%, mean 21%, sd 2.0 — is buried in Supp. S8 prose and never appears as an interval on Fig. 1, the figure the abstract and Sections 2–3 lean on most.
3. **Margins set without a power rationale, and multiplicity left uncorrected, over a large comparison space (p.8; Supp. Tables S-F, S-G, S-M).** The decision margins (0.005 MAP@7, 0.02 rare-tercile recall@7) are stated to be "the resolution a decision needs, not a noise estimate" (p.8), not derived from any power calculation, and are applied across 7 settings × 2 starts × 2 budgets × ≥2 primary metrics (plus 6 further secondary metrics per cell in Supp. Table S-G) with explicitly no correction. Table S-M shows several cells flip categories (e.g., R5↔R3, R1↔R3) under alternate but reasonable margins (daggered rows), so a nontrivial share of "keep/drop" verdicts are margin-choice artifacts rather than robust findings.
4. **Several "undecided" (R3) verdicts look underpowered rather than genuinely null (Supp. Table S-I).** The within-draw bootstrap standard error is itself a large fraction of the decision margin in multiple cells — e.g., corel16k W/B* rare-tercile recall@7: SE 0.0067 against a 0.02 margin; enron W0/B* MAP@7: SE 0.0113 against a 0.005 margin. This means the 90% interval cannot fit inside the margin by construction in these cells, which the paper acknowledges only in a supplement caption, not in the main narrative around Table 2.
5. **The contribution is a measurement/audit, not a method, on a narrow mechanism (p.3).** The authors state plainly, "We propose no new method and test no multiclass, neural or learning-to-rank model." That is an honest framing, but it caps the significance and impact of the paper for a full-paper track that typically rewards a new technique, model, or dataset alongside rigorous evaluation.

## 5. Detailed comments

### (a) Scientific content
Proposition 1 and Theorem 1 (proved in Supp. S9) are simple and, on inspection, correct: Theorem 1(b) is a triangle-inequality argument over a sum of at-most-η·c per-round moves, and 1(c) is an ordering consequence of the same bound. The keep-weight decision rule (p.7–8) is a sensible sequential rule (first matching category among R1–R5) that defaults to "keep the twin" absent evidence favoring the weight — an appropriately conservative burden of proof for an audit whose purpose is to challenge a default practice. The customer/user-cluster bootstrap is the right instrument given the repeated-customer structure of the evaluation rows, and the paper even checks that a customer-disjoint split only moves the calibrated score by +0.0004 (p.11) — a good sensitivity check I rarely see reported.

Set against this: the "five draws" that carry almost the entire registered evidence base are not independent samples of the underlying data-generating process; they are correlated subsamples of one fixed corpus (≈81% pairwise row overlap, Supp. S8). The registered decision rule (R1: "twin ahead by more than the margin in every draw with every 95% interval above zero") is phrased and read as though 5 independent trials support each verdict; with this much overlap, the effective degrees of freedom are far fewer than 5, and the rule is closer to "is the sampling distribution of one fixed fit's score narrow enough to clear a margin" than to "does this effect replicate." This does not make the reported directions wrong (the effect sizes in Table S-D are generally an order of magnitude above their intervals), but it does mean the categorical apparatus (R1/R3/R4/R5) is presented with more evidentiary weight than 81%-overlapping draws can support, and this should be surfaced where the verdicts are stated (Sec. 6, Table 2), not only in the supplement's small print.

### (b) Writing and presentation
The prose is extremely compressed and introduces a stack of overloaded terms ("twin," "slippage," "start," "budget," "W0/N0," "B60/B*," "R1–R5") across Sections 2–6 before their combined meaning stabilizes; several sentences require two reads (examples under MISREADINGS below). Figure 1's caption compresses the entire loss-decomposition narrative into eight dense clauses. Table 2's symbol key (▼▽▲≈◇↓/◇↑) is unreadable without holding the caption and Section 6's rule text in mind simultaneously — this is a genuine barrier for a reviewer reading once under time pressure.

### (c) State of the submission
The two pending cells (Santander XGBoost factorial; Santander milder-weight LightGBM) print as "incomplete"/"undecided" in Table 2 and Fig. S4, exactly as the panel's pending-cells notice describes; I have not scored these as a flaw. Separately, the deviation log (Supp. Table S-P) records roughly 60 post-hoc entries, mostly wording/scope/composition decisions made after seeing partial results. The transparency is commendable and far beyond field norms, but the volume of after-the-fact adjustment suggests the initial registration under-specified many decisions that were then patched iteratively — worth noting as a property of the submission's process, kept here separate from my scores on the scientific content itself.

## 6. OVERALL EVALUATION

OVERALL EVALUATION: -1 (weak reject)
REVIEWER'S CONFIDENCE: 4
NOMINATE FOR BEST PAPER: no
FINDINGS: yes

## 7. THE ONE CHANGE

Publish, in the main body next to Table 2, the standard-error-to-margin ratio for each cell (currently Supp. Table S-I) and the pairwise row-overlap of the five draws (currently Supp. S8), so a reader can tell which "R1" and "R3" verdicts are well-powered independent-looking evidence and which are narrow intervals around one resampled fit. This is a change of **evidence presentation** (surfacing numbers the authors already computed), not new evidence, and it is the single change most likely to raise my R3 and Overall scores, because right now the categorical letters read as more conclusive than the underlying draws support.

## 8. MISREADINGS

1. p.2, Fig. 1 caption: "the promise predicts 18% to 23% of the drop" — I initially conflated this six-draw range with the "0.162 = 23% of the 0.690 gap" figure printed two lines above in the same panel, which is the single-run point estimate; the two are different evidence tiers for related quantities and are not visually distinguished.
2. p.9, Table 2 note: "the √·: column: Wh, W0h. W0 vs N0 row" — I first read "√" as a checkmark meaning "confirmed" rather than as shorthand for the square-root milder-weight arm.
3. p.8: "'trailed (led) its twin in every draw' means R1 or R4 (R2)" — this parenthetical shorthand for which categories are being unioned took three reads to parse correctly.

## 9. SUPPLEMENT DEPENDENCE

- p.8, "standard errors: Supp. Table S-I" — **HIGH**: my R3 score depends materially on Table S-I, which shows several decision margins are only a few multiples of the bootstrap SE (i.e., some "undecided" cells are underpowered by construction). A reader who does not open the supplement cannot assess this at all.
- p.4–5, the "18% to 23%" single-run slippage share and its only variance estimate (six-seed check, mean 21%, sd 2.0) — **HIGH**: this is the paper's single most-quoted number (abstract, Fig. 1, Sec. 3) and its only uncertainty estimate lives in Supp. S8 prose, never in the main text or on the figure.
- p.9/p.12, Table 2 caption and "the factorial: result" paragraph, "Supp. S8; every draw: the supplement's per-draw figures" — **MEDIUM**: the R1–R5 letters in Table 2 are legible from the body alone, but judging how close a given "R1" cell sits to its margin requires Figs. S4/S6's per-draw dot-and-interval plots.
- p.11, "Score-level slippage of the factorial arms... Supp. Table S-K" — **LOW**: explicitly descriptive, enters no decision rule, and the Limitations section already quotes its range in the body.

One sentence: the paper's official keep/drop verdicts (Table 2) are legible on their own, but a statistically literate reader's confidence in several of them (especially the "undecided" cells and the margin-sensitive ones) depends on supplement tables that a typical single-file reviewer, per this venue's submission form, would not open.

## 10. COMPARISON WITH ACCEPTED PAPERS

Below the median of accepted. Three things a top-quartile accepted ECIR paper on this topic would have that this one lacks:
1. A genuinely independent replication axis (a second, non-overlapping data split, a held-out time period, or a second corpus family) rather than 81%-overlapping resamples of one training set standing in for "every draw."
2. A margin/decision rule justified by a pre-specified power or minimum-detectable-effect calculation, rather than a margin chosen for practical "resolution" and checked for robustness only after the fact.
3. Prose and figures parseable in a single read by a committee member under time pressure — the current density (a dozen invented abbreviations before Section 6) works against the paper's own rigor being appreciated.

## 11. CHECKABLE CLAIMS

- Abstract, p.1: "the default-start weight still trailed its twin by more than the margin at the median on Santander LightGBM and three of the five benchmarks (corel5k, corel16k and bookmarks), and not on two of the five benchmarks (bibtex and enron)."
- p.2, Fig. 1: "0.529 = 77% of the 0.690 gap" and "0.162 = 23% of the 0.690 gap."
- p.4: "The default-start arms store 16.6% of the Santander and 19.4% of the Instacart scores at exactly 1.0."
- p.7, Table 1: LightGBM row "W, 2 (6)": share 0.69, ΔMAP@7 = +0.0156; row "W0, 2 (6)": share 0.93, ΔMAP@7 = +0.0035.
- p.8: "the margins (0.005 MAP@7, 0.02 rare-tercile recall@7) are the resolution a decision needs, not a noise estimate."
- p.8: "There is no test across draws and no error rate controlled across settings."
- Supp. S7/S8 ("Train-row draws"): "any two have about 81% of the training rows in common."
- Supp. S8: over six re-seeded draws, the promise's share of the drop ranges "18% to 23% ... mean 21%, standard deviation 2.0."
- Supp. Table S-I: corel16k, W arm, B* budget, rare-tercile recall@7 mean bootstrap SE = 0.0067 (margin 0.02); enron, W0 arm, B* budget, MAP@7 SE = 0.0113 (margin 0.005).
- Supp. Table S-M: corel16k, W0 arm, B* budget moves from category R5 (registered 0.02 margin) to R3† at the 0.01 rare-tercile margin (dagger = differs from the registered code).
- p.3: "We propose no new method and test no multiclass, neural or learning-to-rank model."

## 12. Final scores

R1 novelty: 5.2
R2 technical soundness: 6.0
R3 experiments and statistics: 5.3
R4 fit to ECIR: 6.0
R5 clarity: 3.8
R6 impact: 4.4
R7 reproducibility: 8.3
Overall: 4.8
Recommendation: weak reject
Confidence: 4
Biggest weakness: the registered per-cell verdicts rest on five training-row "draws" that pairwise share ~81% of their rows (Supp. S8), so they mostly quantify resampling noise within one fixed corpus rather than independent replication, yet the body's "in every draw" language (pp. 8, 9, 12) carries no such caveat.
Request 1: State the ~81% pairwise row-overlap of the five draws in the main text wherever "every draw" evidence is invoked (Sec. 6), and discuss what, if any, independence the registered rule buys given it.
Request 2: Attach an interval or the already-computed six-seed replicate range to Fig. 1's headline slippage numbers instead of reporting a single dated run with no uncertainty.
Request 3: Report at least one multiplicity-aware summary for the primary MAP@7 contrast (e.g., a Holm/FDR-adjusted count of "R1" calls) alongside the current per-cell, uncorrected categorical table, given the admission that no error rate is controlled across settings.
