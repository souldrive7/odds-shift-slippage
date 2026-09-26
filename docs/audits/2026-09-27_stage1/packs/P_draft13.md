## P-x. <label assigned at shuffle>

### 1. Research question (one sentence)
Does a per-label class weight pay in a boosted one-vs-rest top-K ranker, once the booster's start rule and step budget are taken into account, when the weighted configuration is compared with an unweighted twin tuned and calibrated the same way?

### 2. Central claim (one sentence)
The textbook inverse of a class weight (subtract ln w_j at serving) is a promise that a finite booster keeps only as far as its start and step budget allow, so whether a weight pays cannot be read off the weight and must be decided per configuration against a matched twin under a registered rule.

### 3. Contributions (at most three)
1. An audit instrument, the shifted twin and class-weight slippage, defined as the top-K metric gap between the twin's logit-shifted prediction and the trained weighted ranker (Definition 1, Fig. 1, Table 1).
2. A finite-training bound (Theorem 1): with a shared start the step budget Tηc bounds what the inverse can recover, and for w_j = n_-/n_+ subtracting ln w_j puts labels more than Tηc apart into prevalence order (Theorem 1, Fig. 2).
3. A registered decision: each weighted arm against its own-tuned, identically calibrated twin in a registered weight × start × budget factorial over seven settings, two weights and both starts, with a keep-weight rule (Table 3, Fig. 3).

### 4. Title candidate and phenomenon/method name
Title: "Does a Class Weight Pay? A Matched-Twin Audit of Start Rule and Step Budget in Boosted One-vs-Rest Top-K Ranking". Name: matched-twin audit; class-weight slippage (metric-level).

### 5. Section outline
1. Introduction (≈60 lines; no float): comparability of separately fitted scores; the textbook inverse; the inverse as a promise bounded by start and budget, the API fixes the start; three questions mapped to sections; registered interpretation sentences (budget, start) printed here; Contributions.
2. The Population Identity and Its Measurement (≈61 lines; no float): notation, K = 7, cap c, budget T, η, step budget Tηc, default start vs weighted prior, arms W / W0 / N / N0, sign convention; Proposition 1 (odds shift); Definition 1 (metric-level decomposition: total effect = promised shift + slippage) with a Santander worked example; calibration protocols (deployment, test-split), paired fixed-model bootstrap, margins; data and models (Santander, Instacart, LightGBM, XGBoost, MLP).
3. From the Default Start, Trained Rankers Miss the Prediction (≈68 lines; Fig. 1 decomposition ≈10, Table 1 start × cap ≈7): uncapped saturation and over-loss; capped partial realization with slippage intervals; the start as part of the configuration (W0 single runs; T = 300/600).
4. What the Textbook Inverse Does (≈42 lines; Fig. 2 configuration map ≈9): Theorem 1 (a)(b)(c) with sketch; what a tight cap leaves the inverse (83% pairs; inverse helped in 2 of 11 runs).
5. What Post-Hoc Maps Recover (≈37 lines; Table 2 registration ledger ≈10): separable maps, Proposition 2 (ties at 1.0); within-label order under tight caps; the fallback decides takeover vs repair; the Instacart repeat-purchase baseline (0.303) named here.
6. The Registered Decision (≈123 lines; Table 3 verdict matrix ≈12, Fig. 3 per-draw forest ≈8): why both arms must be calibrated alike; how a registered comparison decides (R1-R5, margins); PREREG_v2 draws at the selected caps (R1; W0 R3); the factorial design; the factorial result (registered templates); rare labels and popularity (PREREG_v2 descriptive, G3a, R-POP); Recipe (1)-(3).
7. Related Work (≈16 lines): cost-sensitive / prior shift / logit adjustment; PSP and inference-time rescaling; result merging and per-label calibration; one normalization number.
8. Limitations (≈26 lines): scope (seven settings, one Instacart cell, only Instacart has N0); strength of evidence (single runs outside registered analyses; row-subsample draws; fixed-model bootstraps; R3 rarely reachable on small benchmarks); registration timing exceptions and deviations.
9. Conclusion (≈15 lines): mechanism restated; registered keep verdict and start sentence; reproducibility URL.

### 6. Paragraph-level outline
- P1.1 comparability of OvR scores; population consistency does not settle a finite booster [CITE; free].
- P1.2 the practice under audit: per-label weights + textbook inverse; library docs [CITE; free].
- P1.3 thesis: the inverse is a promise bounded by start and budget; the API fixes the start; per-configuration decision against a twin; positioning vs Caplin et al. and Byrd–Lipton [argument; T3 code test; free].
- P1.4 three questions → sections; instrument preview; mechanism preview (default start misses; weighted prior nearly realizes, single runs); registered budget/start/utility sentences [REGISTERED: \FxInterpBudget, \FxInterpStart, \FxInterpUtility — C46 (4), C54 (3)].
- P1.5 Contributions 1-3 [free].
- P2.1 notation, arms, sign convention [free].
- P2.2 Proposition 1 [THM/CITE].
- P2.3 Definition 1 + worked example (Santander uncapped: 0.808 / 0.646 / 0.117) [T3].
- P2.4 calibration protocols, bootstrap, decision language, margins [protocol; margin value registered].
- P2.5 data and models; XGBoost automatic intercept "runs W0" [data facts; T3].
- P3.1 uncapped: saturation at 1.0 (16.6% / 19.4%), promised shift ≈ 1/5 of the loss, Newton-step explanation [T3 + PREREG_v1 P4 share 18-23% (REGX)].
- P3.2 Fig. 1 caption [T3; six 90% draws range].
- P3.3 capped: realized share 0.19-0.75; loses less than predicted on Santander (all 11 runs); Instacart differs; MLP near zero [T3, fixed-model intervals; counts post hoc].
- P3.4 Table 1 W vs W0 [T3].
- P3.5 the start is part of the configuration: sample weights = W0; W0 leads uncapped (Santander 0.0058 over margin; XGBoost inside margin; Instacart 5× margin); at c = 5 the twin still leads W0; T = 300/600 within margin [T3 single runs].
- P4.1 Theorem 1 + sketch [THM].
- P4.2 Fig. 2 caption [T3 descriptive; band ±0.1 display constant].
- P4.3 what a tight cap leaves the inverse: (a) parallels class-wise offsets; (b) spread beyond 4Tηc in 4 of 11 runs; (c) prevalence order in 83% of pairs at c = 0.3 (computed); inverse returned 5% uncapped; helped in 2 of 11 capped runs [T3; computed counts].
- P5.1 separable calibrators; Proposition 2 [THM/CITE].
- P5.2 within-label AUC under tight caps; per-label isotonic lifts W to 0.788 vs twin 0.808 uncapped [T3].
- P5.3 Table 2 registration ledger [registry].
- P5.4 fallback: takeover vs repair; popularity 0.535; repeat-purchase baseline 0.303 above every model on Instacart [T3].
- P6.1 calibrating only the weighted arm reversed two verdicts [T3].
- P6.2 how a registered comparison decides: R1-R5, margins 0.005 / 0.02, R3 rarely reachable on small benchmarks [REGISTERED rules; C46 (2)(3), C51 (5), C54 (4)].
- P6.3 Table 3 verdict matrix (registered categories; kept columns; N0 row; milder weight) [T1 sealed; REGISTERED display C46 (2), C49 (1), C51 (4), C53].
- P6.4 PREREG_v2 draws: twin led W in every draw (R1) in three settings; W0 within margin (R3) on Santander LightGBM [T1; paraphrase of PREREG_v2 §12 sentences].
- P6.5 factorial design [registered design].
- P6.6 factorial result: registered templates (headline, Instacart, rare, N0, keep verdict, milder weight) [T1 sealed; REGISTERED \FxThesis, \FxInstacart, \FxRare, \FxRareIc, \FxNzero, \FxNzeroRare, \FxKeepVerdict, \FxMild].
- P6.7 Fig. 3 per-draw forest [T1 sealed].
- P6.8 rare labels and popularity: PREREG_v2 descriptive rare recall; G3a indeterminate (PREREG_v1); R-POP small popularity effect (PREREG_v3) [T2/T1].
- P6.9 Recipe (1)-(3) [synthesis; \FxRecipeRule registered C46 (5)].
- P7.1-7.2 related work [CITE; one T3 number].
- P8.1-8.3 scope; strength; registration [meta; PREREG_v6 6 (e) sentence verbatim; C46 (3), C50, C51 (1)].
- P9.1 conclusion: mechanism; registered keep verdict and start sentence; URL [REGISTERED \FxKeepVerdict, \FxInterpStart; C49 (2), C51 (3)].

### 7. Claim–evidence map
| ID | claim | evidence | tier | scope | result-dependent | registered |
|---|---|---|---|---|---|---|
| C1 | population identity: weight shifts log-odds by ln w | Prop. 1 | THM | population minimizer | no | no |
| C2 | from the default start, uncapped, the weighted booster saturates and loses more than the shifted twin predicts | Fig. 1, P3.1 (Santander, XGBoost, Instacart full-data pairs; six 90% draws share) | T3 (+REGX P4) | three pairs, one seed | no | partly (P4) |
| C3 | capped, the shift is realized only in part; slippage intervals below zero on Santander | P3.3, Table 1 | T3 fixed-model intervals | 11 capped runs | no | no |
| C4 | Theorem 1: budget bounds recovery; prevalence order beyond Tηc | Thm 1, Supp. S9 | THM | shared start, capped | no | no |
| C5 | prevalence order in 83% of pairs at c = 0.3; inverse rarely helps | P4.3 | T3 computed | Santander | no | no |
| C6 | separable maps cannot break ties at 1.0 or restore within-label order | Prop. 2, P5.2 | THM + T3 | | no | no |
| C7 | W0 nearly realizes the shift and leads its twin uncapped (single runs) | Table 1, P3.5 | T3 | Santander, Instacart full data | no | no (start control reading REGX) |
| C8 | twin led W in every PREREG_v2 draw at the selected caps; W0 within margin | P6.4 | T1 / T2 | three settings; W0 Santander LightGBM | no (opened) | yes |
| C9 | factorial verdicts per start and budget; keep-weight rule outcome | Table 3, Fig. 3, P6.6 | T1 | seven settings + Instacart cell | YES (sealed) | yes |
| C10 | "whether a class weight pays depends on where the booster starts" | \FxInterpStart (if condition met) | T1 conditional | Instacart cell | YES | yes (C46 (4), C51 (2)) |
| C11 | inverse lists shift toward popular labels (R-POP) | P6.8 | T1 | Santander c = 2 | no (opened) | yes |
| C12 | Recipe: twin first, audit slippage, compare tuned arms, name the start | P6.9 | synthesis | | partly | \FxRecipeRule |

### 8. Figure/table sequence
| # | question | caption-only reading | where | lines |
|---|---|---|---|---|
| Fig. 1 | how much of the uncapped loss is promised vs slippage, and what the inverse and calibration return | Santander, single runs, all test rows; six-draw slippage range; conclusion in bold sentence | body p.5 | ≈10 |
| Table 1 | W vs W0 on saturation, slippage, realized share, calibrated gap, uncapped and at the selected cap | Santander/Instacart full data, one run each | body | ≈7 |
| Fig. 2 | which configurations realize 1±0.1 of ln w_j vs the budget | one marker per released configuration; bars = label spread, not uncertainty | body | ≈9 |
| Table 2 | which analyses were registered when and what had been seen | registry | body | ≈10 |
| Table 3 | registered category per primary comparison, kept arm per start | word-coded matrix with key | body §6 | ≈12 |
| Fig. 3 | each factorial draw's calibrated MAP@7 gap vs the margin | per-draw forest with intervals | body §6 | ≈8 |

### 9. 12-page budget
| section | text lines | float lines | running total |
|---|---|---|---|
| title + abstract | 21 | 0 | 21 |
| 1 Introduction | 60 | 0 | 81 |
| 2 Identity and measurement | 61 | 0 | 142 |
| 3 Default start | 51 | 17 (Fig. 1, Table 1) | 210 |
| 4 Inverse | 33 | 9 (Fig. 2) | 252 |
| 5 Post-hoc maps | 27 | 10 (Table 2) | 289 |
| 6 Registered decision | 103 | 20 (Table 3, Fig. 3) | 412 |
| 7 Related work | 16 | 0 | 428 |
| 8 Limitations | 26 | 0 | 454 |
| 9 Conclusion | 15 | 0 | 469 |
Headings, float padding and page breaks bring this to 12 pages with 8-22 free lines under a typical outcome and 0-2 free lines (or a spill) under the longest outcome-dependent registered text. Registration-bound text occupies about 61-68 lines.

### 10. What survives each outcome
| outcome | remaining central value | sentences that change |
|---|---|---|
| weighted arm leads from the weighted prior on several settings | start as the decisive configuration choice; recipe step 3 | headline, keep verdict, \FxInterpStart prints, abstract interp |
| within margin from the weighted prior, twin leads from the default start | the default start's cost; the twin as default; start sentence prints only if the Instacart condition holds | headline, keep verdict (twin kept from the default start in every setting) |
| mixed / draw-dependent | per-configuration decision; the audit instrument | headline "varied by setting"; start sentence may not print |
| twin leads everywhere, both starts | the twin is the safe default; the weight never pays here; mechanism sections unchanged | headline, keep verdict; start sentence does not print; \FxOverride empty |
| N0 ties or beats W0 on Instacart | the start story loses its only same-start support; slippage mechanism unchanged | \FxNzero; Limitations |

### 11. Biggest reject reason
The paper frames "the start decides" while its own controls contradict it: the start is confounded with the weight on six of seven settings; the only same-start twin is one Instacart cell where every model trails a repeat-purchase baseline; calibrated W0 is cap-invariant and equals W at c = 5; the W0 uncapped lead is over the twin at its worst cap. The architecture places the registered start sentence three times (abstract, introduction, conclusion) before the scope caveat, so a reviewer meets the overclaim before the evidence. Density (53 codes and symbols; registration apparatus ≈1.3 pages; five senses of "twin"; three kinds of "draw") compounds it.

### 12. Why one might not choose this architecture
The registration ledger and templated sentences sit in the body where no accepted ECIR paper has them; the metric-level slippage definition names a ranking consequence rather than the score-level phenomenon; the start rule is treated as the headline although it is public library behaviour and the only clean same-start test is sealed; six floats cost about 2.25 pages; and the paper's density (about 53 codes and symbols, several senses of "twin" and "draw") is high.

### 13. Registration compliance
Prints: the registered budget, start and utilities sentences in the Introduction; the keep-weight verdict in the abstract, Section 6 and the Conclusion; the registered category table in Section 6 with the kept arm per start; the PREREG_v2 Section 12 sentences in Section 6 (verbatim restoration required); the Recipe rule; the PREREG_v6 Limitations sentence verbatim; the enumerated registered sentences verbatim in Supp. S8 under a C55-type deviation. Needs before filing: the C55-type deviation worded for the word-coded matrix; the Conclusion's budget and utilities sentences; the W/W0/N marks in the category table.

### 14. Open decisions for the author
- The wording of the C55-type deviation for the word-coded matrix, and the correction and withdrawal records, all before any sealed result is opened.
- Whether Fig. 3 moves to the supplement to fit the longest outcome.
- Whether Table 3 becomes a numeric category table or stays the word-coded matrix.
- Whether the Instacart repeat-purchase baseline moves from Section 5 to the main table or the Limitations.
