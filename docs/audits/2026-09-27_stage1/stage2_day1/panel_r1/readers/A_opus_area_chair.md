# Review A: senior IR area chair (blind, ECIR 2027 full-paper track)

Object: X/submission.pdf (16 pages, body pp. 1-12) and, only where the body points to it, X/supplement.pdf.
Pending by design, and not scored as a flaw: the Santander XGBoost factorial cell ("incomplete", "undecided", Table 2 p. 9) and the Santander milder-weight cell ("undecided", p. 9 and p. 12).

---

## 1. Summary

The paper studies per-label positive-class weights w_j = n-/n+ in one-vs-rest gradient-boosted rankers used for top-K label and product recommendation. Elkan's identity says such a weight shifts label j's logit by ln w_j, so serving can subtract that shift again. The paper defines *class-weight slippage* as the gap between this promised shift and the shift actually realized, measured against an unweighted "matched twin" (Definition 1, p. 3). An elementary step-budget bound (Theorem 1, p. 5) states that T trees with leaf cap c and rate eta move a score by at most T·eta·c. So from the library's default start (the training prevalence), every label with ln w_j > 2T·eta·c must fall short, whereas an arm started at its weighted prior begins on the promise. Single full-data runs on Santander (24 labels) and Instacart (top-4,000 products) show two things. Capped default-start arms realize 0.19 to 0.75 of ln w_j. Uncapped arms store 16.6% and 19.4% of their scores at exactly 1.0, and Santander MAP@7 collapses from 0.808 to 0.117, which per-label isotonic calibration mostly repairs (0.784 against 0.819 for the twin; Fig. 1, Table 1). The central claim is a pre-registered weight × start × budget factorial: seven settings (Santander LightGBM/XGBoost, corel5k, bibtex, corel16k, enron, bookmarks) plus one registered Instacart cell. Each weighted arm is compared with an own-tuned, identically calibrated unweighted twin under fixed margins and a five-category decision rule (Section 6, Table 2). From the default start, the registered keep-weight rule keeps the twin wherever it decides. From the weighted prior it keeps the weight only on bibtex and Instacart, and on Instacart a twin also started at the weighted prior (N0) matches the weight. The paper proposes no new method. Its practical output is a recipe: fit the unweighted twin, measure slippage, name the start, and audit every weighted configuration against an own-tuned, identically calibrated twin (Section 7).

## 2. Official viewpoints (1-5)

- ORIGINALITY: 2
- RESEARCH QUALITY: 3
- SIGNIFICANCE / CONTRIBUTION: 2
- RELEVANCE TO IR: 3
- PAPER CLARITY: 2
- INTEREST TO AUDIENCE: 2
- PAPER SIGNIFICANCE: 2

## 3. Strengths

1. The paper asks a practitioner-relevant question (does a per-label class weight in an OvR booster actually help a top-K list?) and answers it against the right comparator: an own-tuned unweighted twin, calibrated identically (Section 6).
2. The uncapped failure mode is a concrete, useful warning for anyone who ranks with weighted GBDT probabilities: float32 saturation at 1.0, within-label ties and a MAP@7 collapse from 0.808 to 0.117 (Fig. 1, Table 1, p. 5).
3. Rigorous evidence hygiene. The analyses are pre-registered with fixed margins and categories, every exception is disclosed (p. 12), the conclusions are explicitly non-causal, and the paper keeps registered, dated and post-hoc results apart.
4. Identical per-label isotonic calibration of both arms before any verdict removes an obvious confound in class-weight comparisons (Section 2 "Calibration protocol", Section 5).
5. An IR-relevant side result: the analytic inverse moves lists toward prevalent labels (Theorem 1(c), p. 5; registered popularity check, p. 6), and from the default start the weight also costs rare-tercile recall on bibtex and Instacart (Table 2).

## 4. Weaknesses (most damaging first)

1. The paper's own start controls undercut its headline. Once the start is matched, the weight neither pays nor costs on MAP@7 (Santander W0 within 0.005 of the twin, p. 8; Instacart N0 .287 against W0 .284, Table 2 p. 9). Since start and weight move together on six of the seven settings (p. 8), the title question "Does a Class Weight Pay?" is answered only for start-plus-weight configurations, and the paper declines to say what its controls point to (p. 3, p. 10).
2. Contributions (1) and (2), slippage and the step-budget bound, do not connect to the claimed contribution (3). The audit "does not measure slippage" (p. 7), the bound does not predict "the comparison with an own-tuned twin, and the calibrated verdict" (p. 6), and calibration removes the part of slippage that preserves row order (p. 7). The named phenomenon therefore has little bearing on the keep decision the paper says it settles (Sections 2-6).
3. The scope and regime are narrow for an IR full paper. The benchmarks are one 24-label Kaggle set and MULAN classification sets of at most a few hundred labels (p. 11). The only large-label cell (Instacart) is uncapped at 60 trees, where the unweighted arm is 0.041 below its capped self (p. 11) and every model trails a no-learner repeat-purchase baseline of 0.303 (Table 1, p. 7). The score-level results use 60 trees at rate 0.05 with one seed (p. 4).
4. The statistics support decisions, not general conclusions. The draws are five overlapping 50% row subsamples of one training set, with no test across draws and no error control across settings (p. 8). On the small benchmarks the standard errors are close to the margin, so R3 is "rarely" reachable (p. 8). Many "keep the twin" verdicts are therefore the asymmetric default of the rule, not a demonstrated loss for the weight (e.g. enron, Table 2), and the co-primary rare-label metric was chosen after PREREG_v2's values had been seen (p. 8, p. 12).
5. Clarity is far below the ECIR bar. The abstract (p. 1) is a list of per-dataset verdicts in registered template language, and the same paragraph recurs on p. 9 and p. 12. The body carries registration-ledger codes (PREREG_v2-v6, deviations C41(b), C55(6), C58, C45-C60; pp. 8, 11, 12), six arm names, three twin types, R1-R5, seven table marks (Table 2), and codes B1-B5 and X1-X3 that the body never defines (p. 6).

## 5. Detailed comments

### (a) Scientific content

1. **Framing against the paper's own controls (Sections 1, 6, 7, 10).** The title and abstract ask whether *a class weight* pays. The factorial, however, compares configurations in which the start and the weight move together on six of seven settings (p. 8), and the paper says so. The two places where the start is controlled point the same way:
   - on Santander LightGBM the weight started at its weighted prior stays within 0.005 MAP@7 of the twin in every draw (+0.0032 to +0.0042, R3; p. 8);
   - on Instacart the only positive verdict for the weight from the weighted prior (W0 .284 against N .254, Table 2) disappears against a twin started at the same prior (N0 .287, "≈").

   The natural reading is that the default start, not the weight, carries the cost from the default start, and the start also carries the gain on Instacart. The paper instead insists that "the start rule and the step budget are boundary conditions of the audit, not the reason for a verdict" (p. 3) and that "The start is a boundary condition of that configuration, not a cause of the verdict" (p. 10). This caution is defensible, since N0 exchanges one start handicap for another (p. 11). Its consequence, though, is that the IR reader gets verdicts on seven configurations and no transferable statement about weights. In a PC discussion, this mismatch between title and evidence is the point that sinks the paper. Either add the same-start control everywhere, or retitle and re-abstract as an audit of start-plus-weight configurations and state in plain words what the two controls showed.

2. **The two halves are disconnected (Sections 2-5 against Section 6).** Slippage is well defined (Definition 1) and bounded (Theorem 1), but the paper itself shows three things (p. 6, p. 7):
   - its sign does not fix the list outcome: capped Santander arms fall short yet lose *less* than the shifted twin predicts in all 8 runs;
   - calibration removes whatever part of it keeps row order;
   - the bound does not predict the audit's verdict (X1-X3).

   Contributions (1) and (2) are therefore descriptive score-level facts from dated single runs ("measured in dated single full-data runs on two datasets with one weight", p. 11). The registered contribution (3) does not use them. A reader leaves with two partial papers.

3. **Theorem 1 is elementary.** Part (b) follows from bounded leaf values times rate times rounds (the one-line sketch on p. 5). Part (a) is an identity. Part (c) is a monotonicity argument. The paper itself labels most of its confirmations "built in" (p. 6). As a lemma that delimits where a shortfall is guaranteed it is useful. As one of three contributions of a full paper it is thin.

4. **Training regime.** The score-level evidence (Sections 3-5, Fig. 1, Table 1) uses 60 trees at rate 0.05, so T·eta = 3, with one seed (p. 4). This is a short budget by practitioner standards (early stopping over hundreds or thousands of rounds), and the step-budget story depends on it. The factorial's B* extends to 600 trees (XGBoost 300), which is good. The body should state which conclusions of Sections 3-5 hold at B*.

5. **The Instacart cell is a weak basis for any "weight pays" statement.** The cell is uncapped at 60 trees, and the unweighted arm scores 0.041 below its capped self there (p. 11). Every model trails a no-learner repeat-purchase baseline, 0.303 against at most 0.287 (Table 1 footer; Table 2). The cell was "registered after its full-data result was known" (p. 8). And N0 matches W0 (Table 2). The paper states all of this, but the abstract still leads with "From its weighted prior the weight led its twin on bibtex and Instacart" (p. 1).

6. **Statistics and decision rule (Section 6).**
   - The five draws are overlapping 50% subsamples of one training set, and the paired cluster bootstrap inside a draw captures evaluation-set variance only.
   - There is "no test across draws and no error rate controlled across settings" (p. 8).
   - The margins are "the resolution a decision needs, not a noise estimate" (p. 8).
   - The rule is asymmetric: "otherwise keep the twin" (p. 8).

   As a conservative deployment rule this is fine. The abstract's "the rule keeps the twin on ... the five benchmarks" (p. 1) will nonetheless be read as "the twin wins" by most readers, although on enron nothing is resolved (all ◇, Table 2). A sentence that separates "the twin was ahead" from "the weight did not show a gain" is needed wherever verdicts are printed.

7. **The co-primary metric is post hoc and non-standard.** Rare-tercile recall@7 was "made co-primary after PREREG_v2's values had been seen" (p. 8, repeated p. 12), and it is a homemade tail metric. The IR and extreme-classification communities would expect PSP@K or macro-recall@K (both cited, [18], [44]), which the paper reports only descriptively (supplement).

8. **Missing comparators for an IR audience.** The recipe (p. 10) effectively says "do not keep the weight". The obvious follow-up questions go unanswered:
   - does post-hoc logit adjustment ([31], essentially the paper's analytic inverse), propensity-scored reranking or resampling pay where the weight does not?
   - do the conclusions hold for any model competitive on Instacart?

   The paper declares that it tests "no multiclass, neural or learning-to-rank model" (p. 3). That is honest, but it narrows significance.

9. **An underplayed IR finding.** From the default start the weight *loses* rare-tercile recall against its twin on bibtex (.22 against .33 ▼) and Instacart (.00 against .07 ▼), and the analytic inverse moves lists toward popular labels (p. 6). A class weight meant to help rare labels hurting them in a calibrated top-K list is the most IR-relevant result in the paper, and it is buried in Table 2 and one sentence of Section 5.

10. **Reproducibility.** Data are public, hyperparameters are stated (p. 4), and code, registrations and hashes sit on an anonymous mirror (p. 12). The body does not mention that the LightGBM arrays were not bit-reproducible across machines (the supplement discusses it). This matters because several full-data comparisons are single runs.

### (b) Writing and presentation

1. **Abstract (p. 1).** It is almost unreadable for a typical PC member: roughly 20 dataset names across two starts and two weights in templated registered sentences, and no one-sentence takeaway. The sentence "Under the registered rule ... from the default start the rule keeps the twin on Santander LightGBM, the five benchmarks and Instacart, and it is undecided on Santander XGBoost; from the weighted prior ..." appears verbatim in the abstract, in Section 6 (p. 9) and in the Conclusion (p. 12).
2. **Registration ledger in the body.** PREREG_v2, v3, v4-v6; "deviation C41 (b)" (p. 11); "Deviation C55 (6)" (p. 11); "C58", "C45-C60", "C59" (p. 12). These belong in the supplement. The body needs one sentence per evidence level.
3. **Too much notation.** The body uses:
   - six arm names: W, W0, N, N0, Wh, W0h;
   - three twins: same-configuration, own-tuned, same-start (p. 3);
   - two budgets: B60 and B*;
   - five categories: R1-R5;
   - seven marks in Table 2: ▼ ▽ ▲ ≈ ◇ ◇↓ ◇↑, plus (k) and "inc.".

   Table 2 is the heart of the paper and needs a plain-word key and a clear "net verdict" column.
4. **Undefined labels (p. 6).** "B5, heuristic", "B3, built in", "B1, Section 3", "B4, part (c)", "B2, built in" and "X1-X3" are never defined in the body.
5. **Inline evidence tags.** Parenthetical tags such as "(observed)", "(guaranteed)", "(built in)", "(dated, not registered)" and "(single runs)" in almost every sentence of Sections 1-5 make the prose hard to follow. A single evidence-level table would serve better.
6. **Figures.** Fig. 1 is clear and effective. Fig. 2 is dense but readable. The paper has no figure that shows the factorial's verdicts at a glance, although the supplement's Figure S4 does exactly that and would do more for the body than half of Section 6's prose.
7. **Related Work (Section 8).** It is compact and mostly adequate. It should position the work against long-tail evaluation in extreme multi-label ranking (PSP@K) and against GBDT practice (boost-from-average, the max_delta_step advice in [52]), which is the closest prior knowledge to Theorem 1(b).

### (c) State of the submission

1. **Pending cells.** The Santander XGBoost factorial cell ("incomplete", "?/?") and the Santander milder-weight cell ("undecided") are pending by design, and I have not scored them.
2. **Layout.** The body is filled to the last line and very dense, which amplifies the clarity problems in (b), but I score clarity on the text, not the layout.
3. **Supplement title mismatch.** The supplement's title is "... A Matched-Twin Audit of Start Rule and Step Budget in Boosted One-vs-Rest Top-K Ranking" (supplement p. 1), while the paper's is "... A Matched-Twin Audit of Class-Weight Slippage in Boosted One-vs-Rest Top-K Ranking" (p. 1).

## 6. Overall evaluation

- OVERALL EVALUATION: -1 (weak reject)
- REVIEWER'S CONFIDENCE: 4
- NOMINATE FOR BEST PAPER: no
- FINDINGS: yes. It is a careful, honest negative audit with a useful practitioner warning (saturation and collapse; start dependence). It would suit Findings if the abstract and body were rewritten around one plain-language finding.

## 7. The one change

Restructure the paper around the single finding that the evidence supports and that IR readers can act on:

- in OvR boosted top-K rankers, a per-label class weight from the library default start costs MAP@7, and rare-label recall on some sets, against an own-tuned twin calibrated alike;
- started at its weighted prior it neither paid nor cost wherever the start was controlled (Santander start control; Instacart N0);
- it paid only on bibtex, where no same-start twin exists.

Retitle and re-abstract accordingly. Present slippage and Theorem 1 as the explanatory mechanism in one section, show the factorial verdicts in one figure, and move the registration ledger and the verbatim registered sentences to the supplement.

**Kind of change: presentation (with wording).** No new numbers are needed. The strongest evidence change, a same-start twin N0 in every setting, would come second.

## 8. Misreadings (sentences I had to read twice)

1. p. 1 (abstract): "From the training prevalence, boosted rankers fell short under a leaf-step cap and saturated uncapped (single runs)." Until Section 2 it is unclear that "from the training prevalence" names the default start, and "saturated uncapped" is grammatically opaque.
2. p. 9, Table 2 caption: "◇ R5 (◇↓ / ◇↑: the twin / the arm ahead in every draw, within the margin at the median); inc.: fewer than three draws; (k) after a MAP@7 mark or a B60 pair: that comparison's draws, both utilities." Together with the "W0 vs N0" row, where N0's mean sits under the N column, the table took several passes.
3. p. 6: "the weighted-prior points sit near 1, mostly their start, so only their residual is informative (B3, built in). Guaranteed: ... (B1, Section 3) ... (B4, part (c)); ... (B2, built in). Not predicted (X1-X3)". The codes B1-B5 and X1-X3 are not defined in the body.

## 9. Supplement dependence

I paged through the whole supplement once but relied on it only at the places below.

| Body place | Claim | Supplement location | Dependence |
|---|---|---|---|
| p. 5, Theorem 1 sketch | proofs | S9 | LOW. Confirmed that the bound is the elementary rounds × rate × cap argument; no score depends on it. |
| p. 5 and p. 8, the start control; p. 3 and p. 9, N0 | what W0 against N and W0 against N0 compare | S8, "The initial score and the step budget at the selected cap" and "The start control on Instacart" | MEDIUM. Clarified the arms; my Weakness 1 rests on body numbers (p. 8; Table 2, p. 9). |
| p. 8-9, Table 2 categories | per-draw values and intervals | Table S-F, Figure S4 | MEDIUM. Confirmed that many cells are R5/mixed and that the "keep the twin" verdicts are often rule defaults; it did not change my scores. |
| p. 8, standard errors comparable to the margin | SE per cell | Table S-I | LOW-MEDIUM. The body already states it. |
| p. 11-12, registration order | plan commits against result openings | Table S-P | LOW. Checked that PREREG_v6 (N0, milder weight) was committed after the four benchmarks' results were opened, as the body discloses. |
| p. 7, Table 1 footer (repeat-purchase baseline 0.303) | baseline definition | S8, Table S20 | LOW. |
| p. 11, the slippage-share range -2.25 to 2.81 | diagnostic | Table S-K | LOW. |

Does the paper stand on its own? The verdicts and headline numbers are in the body (Table 2, Table 1, Fig. 1). The meaning of the arms, of the start controls and of the category marks is hard to reconstruct without Supp. S8, so the paper stands on its own only for a very patient reader.

## 10. Comparison with accepted papers

**Below the acceptance bar.**

Three things a top-quartile accepted ECIR paper on this topic would have and this one lacks:

1. **A clean control and one transferable claim.** A top paper would disentangle weight from start in every setting and turn that into one crisp, general claim with an actionable remedy, not verdicts on seven start-plus-weight configurations.
2. **Scope and competitiveness.** It would use mainstream recommendation or extreme-classification datasets with thousands of labels or more, models that are at least competitive with simple baselines (here Instacart trails a repeat-purchase baseline), multiple training seeds and standard training budgets. It would compare against alternative imbalance remedies (post-hoc logit adjustment, propensity-scored reranking, resampling) and report standard tail metrics (PSP@K, coverage).
3. **Readable presentation.** It would have a one-sentence abstract takeaway, a single verdict figure, minimal notation, and pre-registration bookkeeping confined to an appendix.

## 11. Checkable claims (quoted with page)

1. p. 1, abstract: "On MAP@7, with its cap and training budget chosen on validation, the default-start weight still trailed its twin by more than the margin at the median on Santander LightGBM and three of the five benchmarks (corel5k, corel16k and bookmarks), and not on two of the five benchmarks (bibtex and enron)"
2. p. 1, abstract: "From its weighted prior the weight led its twin on bibtex and Instacart; on Instacart it stayed within the margin of a twin also started at that prior in every draw."
3. p. 3: "the start rule and the step budget are boundary conditions of the audit, not the reason for a verdict."
4. p. 3: "We propose no new method and test no multiclass, neural or learning-to-rank model"
5. p. 4: "The boosters are LightGBM and XGBoost one-vs-rest models (31 leaves, rate 0.05, one seed), released as pairs of 60 trees"
6. p. 5, Theorem 1 sketch: "Each round moves an arm by at most ηc, so after T rounds it lies within Tηc of its start, which gives (b); (a) is an identity."
7. p. 5: "Calibrated at c = 2 the twin leads W0 by 0.0035, inside the margin"
8. p. 6: "Not predicted (X1–X3): the size of slippage inside the feasible region, the comparison with an own-tuned twin, and the calibrated verdict."
9. p. 6: "Capped Santander arms fall short of ln w_j (positive slippage) yet lose less than the shifted twin predicts in all 8 runs with a twin"
10. p. 7, Section 6: "The registered audit ... returns a keep-or-drop verdict per configuration, against the own-tuned twin calibrated alike, and does not measure slippage"
11. p. 7, Table 1 footer: "repeat-purchase baseline (no learner; test-split rows): MAP@7 0.303, above every model here"
12. p. 7, Table 1: Santander "W, none": % at 1.0 = 16.6; Instacart "W, none": % at 1.0 = 19.4.
13. p. 8: "There is no test across draws and no error rate controlled across settings."
14. p. 8: "The margins (0.005 MAP@7; 0.02 rare-tercile recall@7, about three Santander test positives) are the resolution a decision needs, not a noise estimate."
15. p. 8: "On the four smaller benchmarks a draw's 90% interval can be wider than the MAP@7 margin, so they can show a lead but rarely R3"
16. p. 8: "Keep the weight only if it beats its twin on one utility fixed in advance and is within the margin or ahead on the other; otherwise keep the twin."
17. p. 8: "In the factorial, start and weight move together on six of the seven settings"
18. p. 8: "only on one Instacart cell, uncapped at 60 trees and registered after its full-data result was known, does a twin also start at the weighted prior"
19. p. 8: "Rare-tercile recall@7 was made co-primary after PREREG_v2's values had been seen"
20. p. 8: "Started at its own weighted prior the weighted arm was within 0.005 MAP@7 of the twin (+0.0032 to +0.0042)"
21. p. 9, Table 2, Instacart row: MAP@7 N .254, W .222 ▼, W0 .284 ▲; rare-tercile recall N .07, W .00 ▼, W0 .14 ▲; kept N/W0. "W0 vs N0" row: .287 (N0), W0 "≈"; rare .15, W0 "≈".
22. p. 9, Table 2, bibtex row: MAP@7 N .479, W .470 ◇, W0 .491 ▲; rare N .33, W .22 ▼, W0 .35 ▲; kept N/W0.
23. p. 9, Table 2, enron row: MAP@7 N .617, W .609 ◇, W0 .612 ◇; rare .02 / .01 ◇ / .02 ◇; kept N/N.
24. p. 10: "The start is a boundary condition of that configuration, not a cause of the verdict"
25. p. 11: "The factorial covers seven settings of at most a few hundred labels and reaches Instacart only through one registered cell, with two weights."
26. p. 11: "On Instacart the registered cell is uncapped, where the unweighted arm scores 0.041 MAP@7 below its capped self while W0 does not move"
27. p. 11: "Score-level slippage is measured in dated single full-data runs on two datasets with one weight"
28. p. 12: "the Santander 60-tree cells of the factorial repeat runs whose scores were known"
29. Supplement p. 1, title: "Online Supplement for: Does a Class Weight Pay? A Matched-Twin Audit of Start Rule and Step Budget in Boosted One-vs-Rest Top-K Ranking"

## 12. Scores and requests

| Axis | Score (0-10) |
|---|---|
| R1 novelty | 3.8 |
| R2 technical soundness | 5.4 |
| R3 experiments and statistics | 4.6 |
| R4 fit to ECIR | 4.8 |
| R5 clarity | 2.6 |
| R6 impact | 3.7 |
| R7 reproducibility | 7.4 |
| **Overall** | **4.0** |

- Recommendation: weak reject
- Confidence: 4

**Single biggest weakness.** The paper's own start controls show that matching the start removes both the weight's cost and its only large gain on MAP@7 (Santander W0 within 0.005 of the twin, p. 8; Instacart N0 .287 against W0 .284, Table 2 p. 9). Yet start and weight are confounded on six of seven settings (p. 8), so the title question about the weight is answered only for start-plus-weight configurations, while the slippage theory of Sections 2-5 does not predict the audit's verdicts (p. 6).

**Requests to the authors.**

1. Add a same-start unweighted twin (N0) to every factorial setting. Failing that, retitle and re-abstract as an audit of start-plus-weight configurations and state in plain words, in the abstract, that wherever the start was matched (Santander start control, Instacart N0) the weight neither paid nor cost on MAP@7.
2. Rewrite the abstract and Sections 1, 6 and 10 around one plain-language finding, with a one-glance verdict figure such as Supp. Figure S4. Move PREREG and deviation codes and the verbatim registered sentences to the supplement, and define or remove B1-B5 and X1-X3 (p. 6).
3. Show that the conclusions survive a standard GBDT regime (early stopping over hundreds of rounds, several seeds) and hold against at least one alternative imbalance remedy (post-hoc logit adjustment or propensity-scored reranking), reporting PSP@K. Also make the Instacart learners at least competitive with the repeat-purchase baseline, or drop Instacart from the verdict claims.
