# Blind review round 1 — ECIR 2027 full paper (interim build, 2026-09-27)

Object: `X/submission.pdf` (16 pp., body ends p. 12) and `X/supplement.pdf` (36 pp.). Method: `paper-blind-review-panel` §2–§5 with the calibrated instruction in `INSTRUCTION.md` (0–10, 5.0 = venue borderline, 7.0 = clear accept; Overall = acceptance judgement; official ECIR viewpoints and the ECIR 2020 form items inside the file review). Four independent full-text blind reads plus one consistency read. Every reader saw only the two PDFs and the pending-cells note verbatim. The panel measures; nothing in the paper was edited.

Pending cells (told to every reader verbatim): Santander XGBoost factorial and the Santander milder weight are pending by design and print as "too few draws" / "incomplete" / "undecided"; not to be scored as a flaw. All four readers state explicitly that they did not score them (A §5c, B §5c, C preamble, D §5c).

## 1. Scores

| Axis | A opus, IR area chair | B sonnet, statistics | C opus, methods / novelty skeptic | D Codex gpt-5.6, general ECIR reviewer | Mean (4) | Mean Claude only (3) |
|---|---|---|---|---|---|---|
| R1 novelty | 3.8 | 5.2 | 3.0 | 6.4 | 4.6 | 4.0 |
| R2 technical soundness | 5.4 | 6.0 | 5.0 | 6.2 | 5.7 | 5.5 |
| R3 experiments and statistics | 4.6 | 5.3 | 4.6 | 6.0 | 5.1 | 4.8 |
| R4 fit to ECIR | 4.8 | 6.0 | 4.8 | 6.1 | 5.4 | 5.2 |
| R5 clarity | 2.6 | 3.8 | 2.6 | 4.3 | 3.3 | 3.0 |
| R6 impact | 3.7 | 4.4 | 3.3 | 5.4 | 4.2 | 3.8 |
| R7 reproducibility | 7.4 | 8.3 | 7.2 | 7.6 | 7.6 | 7.6 |
| **Overall** | **4.0** | **4.8** | **3.4** | **5.5** | **4.4** | **4.1** |
| Recommendation | weak reject | weak reject | weak reject | borderline | — | — |
| Official overall (−3..+3) | −1 | −1 | −1 | 0 | — | — |
| Confidence (1–5) | 4 | 4 | 4 | 4 | — | — |
| Findings? | yes | yes | yes | yes | — | — |
| Best paper | no | no | no | no | — | — |
| Place vs accepted | below the bar | below the median of accepted | below the bar | below the bar | — | — |

Official viewpoints (1–5), A / B / C / D: Originality 2/3/2/4; Research quality 3/4/3/3; Significance 2/3/2/3; Relevance 3/4/3/4; Clarity 2/2/2/2; Interest 2/3/2/4; Paper significance 2/3/2/3.

Reading. Spread of Overall across readers is 2.1 points (3.4–5.5), so reader noise is larger than any within-version signal one might look for; the panel's centre is 4.4, under the 5.0 borderline anchor, with Codex the only borderline. Clarity is the lowest axis for every reader (2.6–4.3) and every reader gave the official clarity item its lowest value (2). Reproducibility is the highest axis for every reader (7.2–8.3). All four would support Findings.

Biggest weakness, per reader (one sentence each, verbatim from the readers):
- A: the paper's own start controls show that matching the start removes both the weight's cost and its only large gain on MAP@7 (Santander W0 within 0.005 of the twin, p. 8; Instacart N0 .287 vs W0 .284, Table 2 p. 9), start and weight are confounded on six of seven settings (p. 8), so the title question is answered only for start-plus-weight configurations, and the slippage theory of Sections 2–5 does not predict the verdicts (p. 6).
- B: the registered per-cell verdicts rest on five training-row draws that pairwise share ~81% of their rows (Supp. S8), so they mostly quantify resampling noise within one fixed corpus rather than independent replication, yet the body's "in every draw" language (pp. 8, 9, 12) carries no such caveat.
- C: the contributions are a named residual of Elkan's identity, a one-line step-size inequality implied by max_delta_step (Theorem 1, p. 5) and a tuned on/off ablation with equivalence margins renamed "matched-twin audit" (Sec. 6); the paper itself says the bound does not predict the audit's verdicts (p. 6, p. 10).
- D: most weighted-prior comparisons confound the class weight with initialization because a same-start twin exists only for one Instacart cell (Sections 6 and 9, pp. 8–11).

## 2. Reject reasons raised independently by at least two readers

Ordered by the number of readers and by weight in their overall judgement. "Moves by" says whether the reason can be answered without touching a registered sentence or a number (presentation) or only with new evidence or a change of claims (content).

| # | Reason | Raised by | Where in the paper | Moves by |
|---|---|---|---|---|
| S1 | **Start and weight are confounded on six of seven settings; the two start controls (Santander W0 R3 in every draw, p. 8; Instacart W0 vs N0 ≈, Table 2) point to the start, so the title question "does a class weight pay" is answered only for start-plus-weight configurations.** A and D make it their biggest weakness; C (A7) and B (W4 context) raise it. | A, C, D (B in part) | p. 1 abstract "led its twin on bibtex and Instacart"; p. 3 and p. 10 "boundary condition, not a cause"; p. 8; Table 2 | **Content** (a same-start twin N0 in every setting). A partial presentation lever exists: state in one plain sentence in Section 7 or 9 what the two controls showed on MAP@7; the title and abstract are frozen, so retitling (A, request 1) is not available. Under the project rule the start is never phrased causally, which is also what A and E say the reader will otherwise do. |
| S2 | **The rule's default "otherwise keep the twin" is printed as a verdict; on the small benchmarks R3 is out of reach (SE ≈ margin, Supp. S-I), so "keeps the twin on the five benchmarks" mixes "the weight lost" (R1/R4) with "nothing resolved" (R5, e.g. enron all ⋄).** Margins are not power-based; no cross-setting error control. | A, B, C, D (all four) | p. 8 rule and "rarely R3"; p. 9 verdict paragraph; Table 2 enron row; abstract | **Presentation, partly.** The registered sentences cannot change, but one added or replaced non-registered sentence next to them, and a plain-word reason in Table 2, separate "lost" from "unresolved" (candidates P4, P2). The margin rationale and multiplicity (B) are content. |
| S3 | **The theory (slippage, Theorem 1) and the registered decision are disconnected: the audit "does not measure slippage" (p. 7), the bound does not predict the own-tuned comparison or the calibrated verdict (p. 6 "Not predicted"), and Theorem 1 is elementary ("built in").** | A, C, D (D: "modest", "distinct evidentiary layers") | p. 3 contributions; p. 6; p. 7; p. 10 | **Content or framing.** Content: show that same-configuration slippage predicts the verdict (C's one change) or demote the theorem. Framing: the Contributions paragraph (p. 3) is not registered text, so "instrument, bound, audit" could be re-labelled as "mechanism (Sections 2–5) and registered decision (Section 6)"; this reduces the target but does not remove it. |
| S4 | **Clarity far below the bar: abstract is a list of templated verdicts; the same verdict paragraph is printed three times (pp. 1, 9, 12); registration codes (PREREG_v2–v6, C41(b), C55(6), C58, C45–C60, C59) in the body; six arm names, three twins, two budgets, five categories, seven table marks; B1–B5 and X1–X3 undefined (p. 6).** | A, B, C, D, E (all) | pp. 1, 3, 6, 8, 9, 11, 12; Table 2 | **Presentation** for the codes, notation, Table 2 key and p. 6 labels (P1, P2, P3, P6). The abstract is frozen and the verdict sentences are verbatim registered templates, so the triple repetition and the abstract density are not fixable in this round. |
| S5 | **The Instacart cell is a weak basis for the "weight led" headline: fixed uncapped at 60 trees, twin 0.041 below its capped self (p. 11), every model under the 0.303 repeat-purchase baseline (Table 1), registered after its full-data result was known (p. 8), and its lead vanishes against N0.** C adds that it contradicts Contribution (3)'s "own-tuned twin". | A, C, D | pp. 1, 3, 7, 8, 9, 11 | **Content** (an own-tuned twin on Instacart) or a claim change; the abstract wording is frozen. The body already prints every caveat; the readers' complaint is that the headline does not carry them. |
| S6 | **The draws are not independent replication: five overlapping row subsamples of one training set (PREREG_v2: 90% draws, pairwise ~81% overlap, Supp. S8; factorial: 50% draws), one seed, no test across draws; "in every draw" reads stronger than it is.** | B (biggest), A, C, D | p. 8, p. 9, p. 12; Supp. S8 | **Presentation, partly:** the overlap is a supplement number that could be named once in Section 6 (P10, flagged because it adds a number to the body). Independent splits or seeds are content. |
| S7 | **Scope and regime: 24-label Kaggle set plus MULAN classification sets, 60 trees at rate 0.05 with one seed for the mechanism results, no alternative remedy (post-hoc logit adjustment, propensity-scored reranking), no standard tail metric (PSP@K) in the body.** | A, B, C, D | p. 3 "no new method…"; p. 4; p. 11 | **Content.** |
| S8 | **Rare-tercile recall@7 made co-primary after PREREG_v2's values had been seen; non-standard tail metric.** | A, C, D | p. 8, p. 12 | **Content** (disclosed already; readers still discount it). |
| S9 | **Fig. 1 caption calls 18–23% a "registered range" while p. 12 says it was written after three of six draws had been seen; single-run headline numbers carry no interval.** | B (W2, misreading 1), C (A8) | p. 2 caption, p. 5, p. 12 | **Presentation** (P8, flagged: evidence-tier wording is governed by the registration vocabulary). |
| S10 | **Table 2 is unreadable at one pass: kept column, ⋄↓/⋄↑, (k), "inc.", √·; three readers misread or re-read it (A misreading 2, C misreading 3, E finding E5).** | A, C, E (B, D on the marks) | p. 9 | **Presentation** (P2). |

Single-reader items worth the integrator's attention (not shared, so not counted above):
- C (A5, request 1): the weighted arm's cap is chosen by *raw* validation MAP@7 (p. 10 Recipe (2)) while the verdict is on *calibrated* MAP@7; the factorial's selection metric is not stated in the body (p. 8 "cap and trees chosen together on validation"); Supp. Table S17 shows a calibrated tie at c = 5 (0.829 vs 0.829). Presentation part: say which metric the factorial selected on (P11, needs the plan checked first).
- C (A2): Theorem 1(b)'s factor 2 assumes opposite-direction moves every round (not tight); Fig. 2 draws only the x = 0.5 frontier, not the implied 2x ceiling on the share. Technical opinion; to be checked against Supp. S9 and the figure.
- C (A9, A11): the registered plans' word "slippage" names the metric-level term (p. 4), a terminology collision with Definition 1; Wang et al. 2026 "Beyond Logit Adjustment…" is cited only in the supplement (verified: supplement references, not in the body's list).
- A (10): the supplement says the LightGBM arrays did not reproduce bit for bit across machines; the body does not mention it (verified in the supplement text, two places).
- B (W3): Supp. Table S-M shows category flips under alternative margins (e.g. corel16k W0 B* R5 → R3† at 0.01). Not verified by the integrator.

## 3. Presentation-fix candidates

Rules applied: no registered sentence and no number is touched; each replacement is no longer than the original (character counts given); the frozen title, abstract and keywords are out of scope. "Flag" marks a candidate that needs a check against a non-PDF source (registration vocabulary, plan text) before it can be applied. Nothing here has been applied.

| ID | Page / place | Original | Proposed replacement | Chars (orig → new) | Answers | Flag |
|---|---|---|---|---|---|---|
| P1 | p. 6, "What the bound says…" paragraph | "(B5, heuristic)" / "(B3, built in)" / "(B1, Section 3)" / "(B4, part (c))" / "(B2, built in)" / "Not predicted (X1–X3):" | "(heuristic)" / "(built in)" / "(Section 3)" / "(part (c))" / "(built in)" / "Not predicted:" | each shorter | S4 (A, C misreadings) | Check that B1–B5/X1–X3 are not referenced from the supplement or a plan; if they are, keep the codes and add nothing. |
| P2 | p. 9, Table 2 headers | column header "kept" and "√·" | "kept W / W0" and "√· Wh / W0h" | header cells only | S2, S10 (A, C, E) | None. The caption already says "default / weighted-prior start"; putting it in the header removes the trap E fell into. |
| P3 | p. 8 | "Below, “trailed (led) its twin in every draw” means R1 or R4 (R2)." | "Below, “trailed in every draw” means R1 or R4; “led” means R2." | 68 → 62 | S4 (B, D misreadings) | None. |
| P4 | p. 10, first sentence of Section 7 | "The audit settles the keep decision per configuration and no more." | "Unresolved cells (enron, Table 2) keep the twin by default." | 66 → 58 | S2 (all four) | The next sentence of Section 7 already carries "per configuration", so the scope statement is not lost; the integrator should confirm enron is R5 on both utilities from both starts (Table 2: ⋄/⋄, ⋄/⋄ — verified in the PDF). |
| P5 | Supplement p. 1 title and running header | "A Matched-Twin Audit of Start Rule and Step Budget in Boosted One-vs-Rest Top-K Ranking" | "A Matched-Twin Audit of Class-Weight Slippage in Boosted One-vs-Rest Top-K Ranking" | shorter | E finding D1 (the one CONTRADICTION); also A §5c, C §5c | None; supplement build only. |
| P6 | p. 9, Table 2 | cell "incomplete"; key "inc.: fewer than three draws" | cell "pending"; key "pending: under three draws" | 10 → 7; 28 → 26 | E finding A1 (four labels for one pending cell) | The word "incomplete" may be the registered category label for the cell; check before changing. If registered, leave it. |
| P7 | p. 6, Section 5 first sentence | "fall short of ln wj (positive slippage) yet lose less" | "fall short of ln wj (sij > 0) yet lose less" | shorter | E finding B1 / E(1): two sign registers of "slippage" | None; it names the score-level quantity explicitly where the metric-level sign disagrees. |
| P8 | p. 2, Fig. 1 caption | "(registered range, Section 3)" | "(registered late, Section 3)" | 29 → 28 | S9 (B, C) | Flag: evidence-tier wording; p. 12 already discloses the exception. The integrator decides whether "registered late" is an allowed tier word. |
| P10 | p. 8, "Repeated draws…" paragraph | "The full-data runs are a reference, not draws." | "Any two draws share about 81% of their rows." | 46 → 44 | S6 (B's request 1) | Flag: adds a supplement number to the body and drops a sentence the readers found useful; alternative is a footnote-free addition if a line is free elsewhere. |
| P11 | p. 8, factorial design | "cap and trees chosen together on validation" | "cap and trees chosen on validation raw MAP@7" | 43 → 44 (one char longer; drop "together") → use "cap and trees chosen on validation MAP@7" (39) if the metric is calibrated | S2/C request 1 | Flag: the metric must be read from PREREG_v4 before either wording is used. |

Count: 10 candidates (P1–P8, P10, P11); 5 clean (P2, P3, P4, P5, P7), 5 flagged (P1, P6, P8, P10, P11). Expected effect, per the skill's own measurement: clarity movement only; none of these moves S1, S3, S5, S7 or S8.

## 4. Consistency findings (reader E, checked by the integrator against the PDF text)

Counts by E: 1 CONTRADICTION, 8 AMBIGUITY, 6 COSMETIC.

- **Verdict agreement (A):** the registered-rule paragraph is verbatim identical in the abstract (p. 1), Section 6 (p. 9) and the Conclusion (p. 12); the milder-weight sentence is identical on pp. 9 and 12; the set of five benchmarks is identical wherever enumerated; Table 2's kept column agrees with every sentence (integrator re-checked each row: Santander LGBM N/N, corel5k N/N, bibtex N/W0, corel16k N/N, enron N/N, bookmarks N/N, Instacart N/W0, √· Santander ?/?). No disagreement.
- **CONTRADICTION D1:** supplement title "…Audit of Start Rule and Step Budget…" vs submission "…Audit of Class-Weight Slippage…", repeated in the supplement's running header (integrator confirmed on the supplement's page 1 text and PDF metadata). Fix P5.
- **AMBIGUITY A1:** one pending cell carries four labels: "too few draws" (abstract, p. 3), "undecided" (abstract, pp. 9, 12), "incomplete" (Table 2), "–" (Table 2). Fix P6 if the label is not registered.
- **AMBIGUITY B1:** two quantities called "slippage" with signs that can disagree (Definition 1 score-level, p. 3; "ranking consequence", p. 4; the paper's own p. 6 example has s > 0 with a smaller-than-predicted loss). Self-disclosed on p. 4. Fix P7 at the one place where the two registers collide.
- **AMBIGUITY C1:** p. 6 "1.7% above the twin's" does not reproduce from Supp. Table S-R's rounded 0.470% / 0.463% (≈1.5%); consistent with unrounded data, a rounding presentation issue only. Integrator confirmed both table values exist in the supplement text. No fix proposed (touches a number).
- **AMBIGUITY D2:** Section 3's heading "From the Default Start the Promise Is Not Kept" while its third paragraph reports the promise kept from the weighted prior; the heading is scoped correctly ("from the default start"), so low priority.
- **Correction to E:** E's findings A3/E5 say the kept column is per-budget (B60/B*) for most rows and per-start only for Instacart. The caption reads "Kept at B∗ (Instacart: its cell), default / weighted-prior start: N the twin, W or W0 the weight" — the column is per-start for every row. E's mapping of verdicts came out right, but the reading of the delimiter is E's own misreading. It is kept in this report as evidence for P2: three of five readers (A, C, E) tripped on this column.
- **Numbers in prose absent from any table or figure of the submission (E task C):** 2Tηc = 12 nat (p. 2; derived); "18% to 23%" (p. 2 caption, p. 5; supplement prose only); "32% of the drop" on Instacart (p. 5; E could not locate it in the supplement); realized-share ranges 0.19–0.75 and 0.02–0.35 (p. 4; Supp. Table S36); within-label AUC 0.65–0.77 vs 0.91–0.93 (p. 7; not as a range in the supplement); "+0.0004" customer-split shift (p. 11; the supplement states a bound of at most 0.01 instead). These are E's claims; the integrator has not searched the supplement for each.
- **Misreadings the paper invites (E task E), with E's verdict:** (1) sign/denominator: yes, invited by Definition 1 "positive for a shortfall" until the p. 4 aside and the p. 6 example; (2) the start read causally: invited by the Section 4 heading "The Start Sets Slippage's Initial Value" and by "from the weighted prior it keeps the weight", blocked only on p. 10; (3) "replication" as re-training: defined once on p. 8, used elsewhere (p. 10 Recipe, p. 12 Conclusion, supplement) without the definition; (4) the twin as a counterfactual: the p. 3 definition invites it, the p. 4 sentence "a reference, not a counterfactual" blocks it one page later; (5) E's own misreading: the Table 2 kept column (see the correction above). Readers A, C and D independently reported misreadings (1) and (2)-adjacent sentences on p. 1 ("From the training prevalence…", A and C) and the Table 2 caption (A, C), and D reported the abstract's verdict sentence and p. 10 Recipe (2).

## 5. Readers' factual claims for the integrator to verify

Status key: V = verified by the integrator in the submission text; VS = verified in the supplement text; M = mis-attributed; RM = reader's misreading; NV = not verified (needs the PDF figure, a plan file, or a computation). Only the PDF text was used; no result directory, log or plan file was opened.

| # | Claim | Reader | Page ref given | Status |
|---|---|---|---|---|
| 1 | Start and weight move together on six of the seven settings | A, C, D | p. 8 | V |
| 2 | Only the Instacart cell has a twin started at the weighted prior; registered after its full-data result was known | A, C, D | p. 8 | V |
| 3 | W0 within 0.005 of the twin in every Santander LGBM draw (+0.0032 to +0.0042) | A | p. 8, Table 1 | V |
| 4 | Instacart Table 2: N .254, W .222 ▼, W0 .284 ▲; rare .07 / .00 ▼ / .14 ▲; W0 vs N0 .287, ≈ / ≈ | A, C, D | p. 9 | V |
| 5 | enron row all ⋄; kept N/N | A, C | p. 9 | V |
| 6 | corel5k rare-tercile recall .00 / .00 ≈ / .00 ≈ | D | p. 9 | V |
| 7 | Rule text "Keep the weight only if…; otherwise keep the twin"; "no test across draws and no error rate controlled"; "rarely R3"; margins "the resolution a decision needs, not a noise estimate" | all | p. 8 | V |
| 8 | Rare-tercile recall@7 made co-primary after PREREG_v2's values had been seen | A, C, D | p. 8, p. 12 | V |
| 9 | "The registered audit … does not measure slippage"; "Not predicted (X1–X3)…"; "boundary condition, not a cause" | A, C, D | pp. 6, 7, 10 | V |
| 10 | One seed, 31 leaves, rate 0.05, 60 trees | A, C | p. 4 | V |
| 11 | Uncapped 16.6% / 19.4% at 1.0; 0.808 → 0.117; 0.162 / 0.529 / 0.690 | A, B | pp. 2, 5, Table 1 | V |
| 12 | Repeat-purchase baseline 0.303 above every model | A, C, D | Table 1, p. 7 | V |
| 13 | Instacart unweighted arm 0.041 below its capped self in the registered cell | A, C | p. 11 | V |
| 14 | Fig. 1 caption "registered range" vs p. 12 "written after three had been seen" | B, C | pp. 2, 12 | V |
| 15 | B1–B5 and X1–X3 are not defined in the body | A, C | p. 6 | V (they occur only on p. 6 of the body; whether the supplement defines them: NV) |
| 16 | Any two 90% draws share about 81% of the training rows | B | Supp. S8 | VS (two places in the supplement) |
| 17 | Six re-seeded draws: 18–23%, mean 21%, sd 2.0, in supplement prose only | B | Supp. S8 | VS |
| 18 | Supp. Table S-I: corel16k W B* rare SE .0067 (margin .02); enron W0 B* MAP SE .0113 (margin .005); corel5k .0064; enron .0046/.0053 | B, C | Supp. S-I | VS (values present in the S-I text) |
| 19 | Supp. Table S17: calibrated W 0.829 vs twin 0.829 at c = 5; 0.813 vs 0.827 at c = 2 | C | Supp. S17 | VS for the c = 5 tie (supplement prose "within 0.001 of the weighted arm's 0.829"); the c = 2 pair NV |
| 20 | Supp. Table S-R: ARP(INV) 0.470%, ARP(N) 0.463%, APLT(N) 0.060% | E | Supp. S-R | VS (values present); the ≈1.5% arithmetic is E's |
| 21 | Wang et al. 2026 "Beyond Logit Adjustment…" cited only in the supplement | C | Supp. refs | VS (0 hits in the submission) |
| 22 | LightGBM arrays did not reproduce bit for bit across machines (supplement) | A | Supp. | VS (two places) |
| 23 | "The full-data test-split gaps at the selected caps were known when the plan was written" | D | p. 12 | M: the sentence is in the supplement (S8 area), not in the body; the body's p. 12 lists other exceptions |
| 24 | Table 2 kept column is per-budget (B60/B*) for non-Instacart rows | E | p. 9 | RM: caption says "default / weighted-prior start" for all rows |
| 25 | Supp. Table S-M: corel16k W0 B* moves R5 → R3† at the 0.01 rare margin; several cells flip | B | Supp. S-M | NV |
| 26 | Theorem 1(b) factor 2 not tight; Fig. 2 draws only the x = 0.5 frontier | C | p. 5, Fig. 2 | NV (figure and proof detail) |
| 27 | Recipe (2) selects the cap by raw validation MAP@7; the factorial's selection metric is not stated in the body | C, D (misreading 3) | p. 10, p. 8 | V for both sentences as printed; which metric PREREG_v4 uses: NV (plan file, not opened) |
| 28 | The deviation log holds roughly 60 post-hoc entries | B | Supp. S-P | NV (count not made) |
| 29 | "32% of the drop" on Instacart is not in any table of either document | E | p. 5 | NV |
| 30 | "+0.0004" customer-split shift vs supplement "at most 0.01" | E | p. 11 | NV |

## 6. Codex status and redactions

- Codex ran as reader D: `codex-cli 0.155.0-alpha.16.3`, model `gpt-5.6-sol`, `model_reasoning_effort=high`, `--sandbox read-only`, prompt on stdin (59,858 approximate tokens: INSTRUCTION.md with the file bullets rewritten for embedded text, the persona, and the full extracted text of both PDFs with page markers). Ping succeeded first ("PONG"). Output copied unchanged to `readers/D_codex_general.md`. Codex could not see the figures and says so (§5b); it judged them from captions and tables.
- Text extraction: PyMuPDF 1.28.2 via the project venv, `get_text("text")` per page; submission 50,050 chars, supplement 182,749 chars.
- Leak check on the exact payload sent, case-insensitive: "goto", "akifumi", "shiga", "sould", `C:\`, `C:/`, "odds-shift", "msc-thesis" — 0 hits each; word-boundary "AW" and "EB" — 0 hits. Broader sweep for university, city names, e-mail, GitHub user paths, Zenodo, arXiv abs links, `Users\`, `/home/`, machine model names — nothing but "Anonymous Author(s) / Anonymous Institution", the anonymous mirror `anonymous.4open.science/r/wtslip-anon-src-B771` (already in the paper) and the generic label "workstation A" in the supplement's plan register (not a machine name; left in place). PDF metadata: title only, no author field.
- **Redactions made: none.**

## 7. Files

- `INSTRUCTION.md` — the calibrated instruction given to every reader.
- `readers/A_opus_area_chair.md`, `readers/B_sonnet_statistics.md`, `readers/C_opus_methods_novelty.md`, `readers/D_codex_general.md`, `readers/E_sonnet_consistency.md`.
- `codex/prompt_D.txt` (the exact payload), `codex/codex_D_out.md`, `codex/codex_D_stdout.log`, `codex/submission.txt`, `codex/supplement.txt`, `codex/ping*.txt|md`.
- No acceptance probability is stated anywhere in this round, per the skill.
