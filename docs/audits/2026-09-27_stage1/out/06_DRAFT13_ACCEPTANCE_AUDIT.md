# 06 Draft 13 acceptance audit

Stage 1 deliverable (Fable 5.1, integrator), 2026-09-26. Internal, not for sharing: contains local paths. Nothing in this file was derived from a sealed result.

**Source:** W1-05 Current-Draft Auditor (`agents/w1_05_draft_audit/AUDIT.md`), on draft 13 (627d2d7) and the sentence guide (47 units; the guide uses U10 twice and skips U29; the audit names the Section 2 notation paragraph U10b).

**Integrator digest**
- Nine independent blind reviews of drafts 11-13: overall -1, clarity 2; rewrites move clarity to 3 in paired tests only. Presentation alone has not moved the verdict.
- Two evidence-level reject reasons, amplified by the layout: the start thesis rests on one Instacart cell (fixed uncapped 60-tree cell; result known at filing; twin leads W0 at the selected cap; repeat-purchase baseline beats every model), and start is confounded with weight on 6 of 7 settings. The registered start sentence prints three times before the scope caveat.
- Draft 13 conforms to its registrations only if C55 is filed (unfiled); restoring omitted registered text costs ~18 lines. Registration text 61-68 lines; ~24 movable to the supplement, ~40 locked.
- Page pressure: 2.2 free lines or a spill on full-layout mocks; cheapest space Fig. 3 (+13-16), Table 2 (~14), PREREG_v2 paragraph (~7), five sentence cuts; ~8 blank lines at the foot of p.2.
- Computed-not-observed 83% (:183); "reversed two verdicts" (:202) overstates; the float32 objection is answered only in the supplement. Ledger: 22 KEEP, 21 REFRAME, 2 MOVE_TO_SUPPLEMENT, 2 DEFER, 5 cut candidates.

---

## Full report (verbatim, w1_05_draft_audit/AUDIT.md)

# W1-05 Current-Draft Auditor: acceptance audit of draft 13

- **Agent.** W1-05 (Stage 1). The report feeds `06_DRAFT13_ACCEPTANCE_AUDIT.md`. It is a diagnosis only: it proposes no new architecture.
- **Object.** Draft 13 is `C:/dev/oss-d13/publications/ecir/main.tex` (282 lines) with `fx_text.tex` (the placeholder branch). It is read against the mock `C:/dev/capsel_run_2026-09-24/d13_2026-09-25/main_v6same.pdf`.
  - **Every factorial verdict quoted from the mock is a HYPOTHETICAL placeholder, not a result.**
- **Outcome blindness.** No sealed path was opened, listed or grepped. No incident file was needed.
- **Conventions.**
  - Unit IDs are the briefing guide's (`briefing_2026-09-26/units_1..4.json`). The guide uses **U10 twice**: for Contribution 3 and for the first paragraph of Section 2. It has **no U29**. This audit calls the Section 2 paragraph **U10b**.
  - "Lines" are printed 12-pt body lines, measured on `main_v6same.pdf` as PyMuPDF block height / 11.96 pt. Captions and the abstract are 9 pt; they are counted by height.
  - Evidence tiers follow COMMON_RULES §5: T1 registered primary; T2 registered secondary or control; T3 dated, unregistered, a single run or descriptive; T4 exploratory. Three more tags:
    - THM: proved, with the proof in Supp. S9;
    - LIT: literature;
    - MOCK: a registered slot holding a hypothetical fill.
  - "C" is the guide's clarity score: 1 to 5, where 3 is typical of accepted papers.

## 0. Diagnosis in eight points

1. **The overall score has never moved with presentation.**
   - Every independent blind review of drafts 11 to 13 scores overall −1 with clarity 2: 3 of 3 in panel 2 and 3 of 3 in panel 4 (`panel2_2026-09-25/SUMMARY.md`, `panel4_2026-09-25/SUMMARY.md`).
   - The paragraph rewrites raise clarity from 2 to 3, but only in paired comparisons (panel 4: A1, A2, C).
   - The Table 3 blind pair gives −1 under both displays (`docs/audits/2026-09-26_table3/blind_r1_answer.txt`, `blind_r2_answer.txt`).
2. **The two most damaging reject reasons concern evidence, and draft 13's structure amplifies both.** They are: the start thesis rests on one Instacart cell; and start is confounded with weight on 6 of 7 settings.
   - The registered start sentence prints three times: in the abstract (main.tex:71, via `\FxAbstractInterp`), the Introduction (:84) and the Conclusion (:276).
   - Its scope caveat ("only Instacart has a twin at the weighted prior") prints only after the result (:251) and in the Limitations (:267).
3. **The positive evidence for the thesis is one Instacart cell.** In the mock it is the only lead from the weighted prior, and the only setting with a same-start twin. That cell has four weaknesses:
   - it is uncapped and fixed at 60 trees (:235);
   - its full-data result was known at filing (:267);
   - at the cap selected on validation, the twin leads W0 again (:155; Table 1, capped gap +0.0163);
   - every model scores below a repeat-purchase baseline (:197).
4. **The verdict matrix is buried.**
   - Table 3 sits on p.9. Before it come Table 2 (p.8), the calibration-reversal note (:202) and the R1–R5 paragraph (:224).
   - It also precedes the design paragraph that defines its column terms (:235).
   - The first result display a reader meets is Fig. 1, on p.5.
5. **Registration takes about 1.3 to 1.5 of the 12 pages.**
   - Text driven by the registrations fills about 61 to 68 body-line equivalents.
   - Pure bookkeeping is about 33 lines: Table 2 about 14, the Section 8 Registration paragraph about 10, pointers and disclosures about 9.
   - The words "register"/"registered" appear on 10 of the 12 pages; only pp. 6 and 7 have none.
6. **Draft 13 conforms to the registrations only if C55 is filed.**
   - Section 6 omits sentences that C49 (2), C51 (3), PREREG_v5 §6 and PREREG_v6 6 (a) and (b) place in Section 6.
   - The Conclusion omits the budget sentence that C51 (3) requires.
   - Table 2 (:219, "C48–C55"), the Limitations (:271, "C45–C55") and the supplement (`supplement.tex:816`) already cite C55.
   - `deviations.md` has C1–C54 and C56, and C56 says C55 is "not yet filed".
7. **Page fit is tight.**
   - Free lines on p.12: 10.2 on the v6_same mock, 8.2 to 22.1 on the seven standard mocks.
   - On the two full-layout mocks, only 2.2 lines are free, or the body spills (`docs/audits/2026-09-26_table3/adversarial_v1.md` §1).
   - About 8 lines at the foot of p.2 are blank, because the Contributions block (main.tex:86) moves to p.3 in one piece.
8. **13 of the 47 units score clarity 2 or below**: U02, U06, U09, U10b, U18, U19, U21, U23, U30, U32, U37, U40 and U46.
   - Seven of them sit in the Introduction's argument and the mechanism sections (Sections 1 to 4).
   - Four are registration apparatus or sit next to it: U30, U32, U40 and U46.

## 1. Structure snapshot

### 1.1 Sections

Mock `main_v6same.pdf`: body pp. 1–12, references pp. 13–16. The text area runs from about y 119 to y 666 pt.

| Section | main.tex | Pages (y in pt) | Printed text lines | Floats inside | Prose words* | Units |
|---|---|---|---|---|---|---|
| Title, abstract, keywords | 63–73 | p.1 | Abstract: 20 lines at 9 pt (about 236 words printed, per `overview.json`) | – | 126 + 5 Fx | U01–U03 |
| 1 Introduction + Contributions | 75–91 | p.1 y525 to p.3 y260 | About 51 of text, plus about 8 blank at the foot of p.2 | – | 547 + 134 | U04–U10 |
| 2 Population identity and its measurement | 93–116 | p.3 y278 to p.4 y520 | About 59 | – | 791 | U10b–U15 |
| 3 From the default start… | 118–155 | p.4 y541 to p.6 y353 | About 40 | Fig. 1 (p.5, about 17.6); Table 1 (p.6, about 13.3) | 545 | U16–U20 |
| 4 What the textbook inverse does | 157–183 | p.6 y372 to p.7 y465 | About 34 | Fig. 2 (p.7, about 16.7) | 520 | U21–U24 |
| 5 What post-hoc maps recover | 185–197 | p.7 y485 to p.8 y477 | About 26 | Table 2 floats in here (p.8, about 13.8) | 343 | U25–U28 |
| 6 The registered decision | 199–255 | p.8 y498 to p.11 y284 | About 77 | Table 3 (p.9, about 20.0); Fig. 3 (p.10, about 14.3) | 900 | U30–U41 |
| 7 Related work | 257–262 | p.11 y305–519 | About 17 | – | 170 | U42–U43 |
| 8 Limitations | 264–271 | p.11 y540 to p.12 y332 | About 26 | – | 301 | U44–U46 |
| 9 Conclusion | 273–276 | p.12 y353–544 | About 15 | – | 84 + 2 Fx | U47 |
| Free at the foot of p.12 | | | About 10.2 | | | |

\* Prose words are counted in the source; each `\Fx` macro counts as one word.

**Section 6 is the largest section.** With its floats it runs to about 111 lines: about 2.4 pages, or 23% of the body. It holds both the registration apparatus and the only registered result.

**Section 2 front-loads definitions.** It spends about 59 lines on definitions and protocol before any result appears.

### 1.2 Floats

| Float | Page | main.tex | Height (lines) | Role | Evidence | Note |
|---|---|---|---|---|---|---|
| Fig. 1 | p.5 top | 121–126 | About 17.6 (caption 6.2) | The headline mechanism: the uncapped Santander decomposition, the inverse, and calibrated repair | T3, one full-data run. The six-draw range is PREREG_v1 P4 (T2; timing exception at :271). | The first display a reader meets |
| Table 1 | p.6 top | 132–153 | About 13.3 (caption 5.3) | Start × cap: W against W0, on Santander and Instacart | T3, single runs | Three evaluation conditions. Logit-level and metric-level rows share one sign rule. |
| Fig. 2 | p.7 top | 169–181 (configmap branch) | About 16.7 (caption 6.3) | Realized share against step budget; ties Thm 1(b) to the runs | T3, descriptive | The display reviewers credit most (A_R3 S5, I_R1 S4) |
| Table 2 | p.8 top (floats into Section 5) | 204–222 | About 13.8 (caption 2.6) | Registration register | Registered facts | No rule found that requires it in the body |
| Table 3 | p.9 top | 228–233 | About 20.0 (caption about 7) | The registered verdict matrix (primary result) | T1, MOCK | Placed before B60, B*, N0 and rare-tercile recall@7 are defined (:235) |
| Fig. 3 | p.10 top | 237–249 | About 14.3 (caption 3.5) | Per-draw forest plot, MAP@7 only | T1, MOCK | Repeats Table 3's boxes and verdicts |

The floats take about 96 lines in all, roughly 2.1 pages.

### 1.3 Order facts that matter

**The reading order.** A reader passes through, in turn:
1. the abstract, which carries the registered verdict (MOCK);
2. about four pages of definitions and single-run mechanism (Sections 2–4);
3. calibration (Section 5);
4. Table 2;
5. the note on reversed verdicts;
6. the R1–R5 definitions;
7. Table 3;
8. the PREREG_v2 draws;
9. the factorial design;
10. Fig. 3;
11. the result paragraph;
12. rare labels and popularity;
13. the Recipe.

**Terms used before they are defined** (panel 3 `outline_R1-R3.md` (d); `intended_outline.md` (c)):
- "arm" and "weight" at :78.
- Tηc and "shared start" in Contribution 2 (:89).
- "realized share" at :130; it is defined in the Table 1 caption at :133.
- Theorem 1(b) at :130; it is stated at :164.
- "start control" at :155. It is never defined, and :226 explains it only implicitly.
- Prop. 2(ii) at :183; it is stated at :192.
- B60, B*, N0 and rare-tercile recall@7 in Table 3 (:229); they are defined at :235.
- "margin", "draw" and "cell" in the abstract.
- n−/n+, which is never defined anywhere.

**A section title that does not fit.** Section 3's title reads "From the Default Start…" (:118), yet U19 (:155), under it, is about the weighted prior.

**Table 2 sits far from its use.** It floats into Section 5 (p.8). Its first citation is at :114, and it is used in Section 6.

## 2. Paragraph ledger

**Columns:**
- **Reg.** Registration-bound: yes/no, and which rule, taken from the text of the rule itself.
- **Ln.** Printed lines on the v6_same mock.
- **C.** The guide's clarity score.

Each verdict carries its reason. Where a reviewer would reject the unit, that reason is given in the same cell.

| ID | § / main.tex | Claim (one line) | Role | Evidence | Reg. | Ln. | C | Verdict and reason |
|---|---|---|---|---|---|---|---|---|
| U01 | Title :63 | Asks whether a class weight pays; names a matched-twin audit of start rule and step budget. | meta | – | No. The title is fixed by the author's decision (FABLE_BRIEF §5). | 2.7 | 3 | **KEEP.** It won 6 of 6 title readers (`abstract_2026-09-25/t2_summary.md`). Reviewers still hold the question's generality against the evidence (X_R1 W1, X_R4 W1; I_R2 W3: "it depends"). |
| U02 | Abstract :71 | The inverse holds only as far as start and step budget allow; the API sets the start; a registered factorial compares each arm with its twin; verdicts (MOCK). | summary + result | T3 + THM (opening); T1 MOCK (tail) | Yes, the last 4–5 sentences (`\FxAbstract*`): C50 (a) and (c), C54 (1) and (2), PREREG_v6 6 (c) and (d). The first four sentences are free (C47 (4)). | 20 at 9 pt | 2 | **REFRAME.** The free opening leaves undefined: promised shift, start, step budget, saturate, capped, draw, cell, margin and n−/n+. It gives no effect size and no named quantity (abstract R6 criticisms 3–4; outlines R1/R3 (a)). The registered N0 clause is still reread after C54 (I_R1 #2, I_R3 #1). |
| U03 | Keywords :72 | Six field keywords. | meta | – | No | 2 | 4 | **KEEP.** "score normalization" is treated in one body sentence only (U43). |
| U04 | 1 ¶1 :78 | A one-vs-rest top-K list is only as good as the cross-label comparability of its scores (result merging); population optimality leaves the finite booster open. | motivation | LIT | No | 7.8 | 3 | **KEEP.** It is the IR hook. Its last sentence uses "weight", "arm" and "booster" before any of them is introduced (outline R1 (d)). |
| U05 | 1 ¶2 :80 | Names the practice under audit: per-label weights plus subtracting ln w_j; library advice. | motivation | LIT (docs) | No | 6.6 | 3 | **KEEP.** It anchors the audited practice. "needs both" is ambiguous, and "common remedy" rests on two citations. |
| U06 | 1 ¶3 :82 | Thesis: a booster moves at most its step budget from its start; the API fixes the start; so the weight must be judged per configuration against a twin. Also positions the paper against Caplin et al. and Byrd–Lipton. | theory / motivation | Argument + an API fact (checked by a code test, :155) | No | 15.8 | 2 | **REFRAME.** It carries the paper's central claim ("cannot be read off the weight") but mixes five topics. Its 68-word start sentence was read 2/2/2 by panel 3. Reviewers shrink it to "an API note" (A_R3 W4, I_R3 W4). Logit adjustment is not positioned here (X_R1). |
| U07 | 1 ¶4 :84 | Three questions mapped to sections; defines the shifted-twin prediction and slippage; previews saturation, partial realization and W0; ends with the registered budget and start sentences (MOCK). | signpost + result preview | T3 + THM + T1 MOCK | Yes, the last three sentences (`\FxInterpBudget`, `\FxInterpStart`): C46 (4), C51 (2), C54 (3) (placed in this very paragraph), PREREG_v6 6 (c). | 16.8 | 3 | **REFRAME.** The free text sets no scope before the registered start sentence; "only Instacart has N0" appears only at :251 and :267. It repeats the abstract nearly verbatim, as all three panel-3 readers noted. "(single runs)" tags only one of its three preview claims. |
| U08 | Contribution 1 :88 | An audit instrument (shifted twin + slippage) from one unweighted fit, not specific to class weights. | contribution | definition | No. C54 (3): the list carries no registered sentence. | ≈3 | 4 | **KEEP.** The clearest contribution (4/4/4 in panel 3). Its generality claim has no example (X_R4), and the paper itself calls Def. 1 "trivial" (:112). |
| U09 | Contribution 2 :89 | The step budget Tηc bounds what the inverse recovers; with n−/n+, the inverse puts labels more than Tηc apart into prevalence order. | contribution (theory) | THM | No | ≈4 | 2 | **REFRAME.** T, η, c, Tηc, "shared start" and n_{−,j}/n_{+,j} all come before their definitions. The consequence (a popularity drift that takes slots from rare labels) goes unstated. Reviewers call the bound "one line from leaf clipping" (I_R1 W4, A_R1 W4, X_R4). |
| U10 | Contribution 3 :90 | Each weighted arm is tested against a separately tuned and calibrated twin, in a registered weight × start × budget factorial over seven settings, two weights and both starts. | contribution (design) | T1 | No | ≈4 | 3 | **REFRAME.** "both starts" suggests a start factor with a common twin, which holds only on Instacart (:251, :267). It states a design, not a finding. "seven settings" excludes the Instacart cell, which the abstract counts. |
| U10b | 2 ¶1 :96 | Notation, metric, cap, budgets, the two starts, the four arms and the sign convention. | definition | LIT (Friedman) | No | 15.8 | 2 | **REFRAME.** Over 20 symbols and terms in one paragraph. The arm sentence (W, W0, N with two conditions, N0) is the least parseable definition; all three panel-3 outlines rank it in the top three. The sign convention that every table depends on is the paragraph's last sentence. |
| U11 | Prop. 1 :98–101 | Elkan's identity: a weight shifts population logits by ln w_j, so a common weight never reorders, and the shifted-twin prediction is computable before training. | theory | THM (cited) | No | 6.8 | 3 | **KEEP.** It is the foundation. The "Hence" in (b) overreaches and its direction is implicit. Reviewers count it against originality (X_R4). |
| U12 | Def. 1 :103–111 | Total effect = promised shift + class-weight slippage. | definition | – | No | 7.7 | 4 | **KEEP.** This is the instrument. "promised shift" is metric-level here but logit-level at :71, :84 and in Fig. 2's "promise kept" (outline R1 (c)1). |
| U13 | 2 ¶2 :112 | The value lies in the reference point (the logit-adjusted twin); the Santander example 0.808 / 0.646 / 0.117. | definition / interpretation | T3 (one run) | No | 5.8 | 4 | **KEEP.** The clearest unit of Section 2; it pre-empts the "trivial identity" objection. It duplicates Fig. 1's numbers. |
| U14 | 2, calibration protocol :114 | One protocol, fitted per arm; deployment versus test-split; paired bootstrap with the models fixed; "favours/unresolved"; registered margins. | protocol | – | No (the margin is restated) | 11.8 | 3 | **REFRAME.** One sentence introduces two decision systems: 95% "favours", and margin + R1–R5. "training draw" is undefined. "single-precision" is stated without saying why it matters, and reviewers then raise a float32 artifact (A_R1 W2). The test-split fit uses test rows. |
| U15 | 2, data and models :116 | Santander and Instacart; booster settings; w = n−/n+; XGBoost's intercept equals W0; an MLP. | protocol | descriptive facts | No | 10.8 | 3 | **REFRAME.** The five benchmarks the abstract names are missing; they first appear at :235. One seed and fixed hyperparameters are a W3-class complaint in most panels. **CUT_CANDIDATE:** the MLP sentence, which carries no chain link (`intended_outline.md` (b)). |
| U16 | 3, uncapped :128 | From the default start, uncapped: saturation (16.6% / 19.4% of scores at 1.0); the prediction explains 18–23% of the drop; a Newton-step overshoot; a common weight still saturates 11%. | result + mechanism | T3. The six-draw share is PREREG_v1 P4 (T2 with a timing exception, :271). | Partly: the P4 values are registered; the wording is free. | 11.8 | 3 | **KEEP.** Core mechanism evidence, credited by X_R1 and A_R3 S2. The claim that the Newton step lands "far above ln w_j" looks contradicted by Fig. 2's uncapped markers below 1 or negative (guide U16). **CUT_CANDIDATE:** the common-weight sentence, which carries no chain link. |
| U17 | Fig. 1 caption :124 | Uncapped, the weighted arm loses far more than predicted; the inverse returns little; the calibrated twin still leads. | result display | T3 + the P4 range | No | 6.2 (float 17.6) | 3 | **REFRAME.** Raw rows (all test rows) and calibrated rows (the 70% split) share one axis. The caption does not explain "pop. 0.535" or "0.036" (0.819 − 0.784 prints as 0.035). See §6. |
| U18 | 3, capped :130 | Capping removes saturation; 0.19–0.75 of ln w_j is realized; Santander loses less than predicted in all 8 runs; the budget explains part of this; Instacart goes the other way; MLP slippage is about 0; the counts were chosen after the results. | result | T3 (fixed-model intervals); counts chosen after the results (disclosed at :130 and :271) | No | 12.8 | 2 | **REFRAME.** It gives no mechanism for why a partial shift costs less. The "8 runs with a twin", and the two missing from ten, go unnamed. Reviewers cite the post-hoc counts (X_R1 W3, I_R3 W2). **CUT_CANDIDATE:** the MLP clause, whose Instacart twin "fails to learn". |
| U19 | 3, "The start is part of the configuration" :155 | Sample weights equal W0. W0 does not saturate, and its slippage vanishes. Its inverse beats the twin's raw score, and calibrated it leads by 0.0058, "just over the registered margin". XGBoost's W0 is inside the margin. On Instacart W0 leads by +0.0253 uncapped, but the twin leads at c = 5. T = 300/600 comes within the margin. All single runs. | result | T3 full-data single runs (descriptive, C41); the "start control" is PREREG_v2 (T2) | No | 13.6 | 2 | **REFRAME.** A single unregistered run is judged against the registered margin (guide U19: quality 2). The confound between weight and start is not stated here. The Instacart reversal at the validation cap sits in a subordinate clause. "start control" is undefined, and the section title is wrong for this unit. The longer-training result is not reconciled with the registered budget sentence (`consistency_audit.md` (e)). |
| U20 | Table 1 caption :133 | W against W0: share at 1.0, slippage, realized share and calibrated gap, uncapped and at the selected cap. | result display | T3 | No | 5.3 (float 13.3) | 3 | **REFRAME.** Three evaluation conditions and two levels (logit and metric) sit under one sign rule. Table 1's rows caused 30 of the 150 recorded "read twice" reports (`docs/audits/2026-09-21_assessment_and_prepared_revision.md`:160). They are still misread: A_R1 #3, X_R1, X_R4, I_R3 #3. |
| U21 | Thm. 1 :160–166 | (a) A label-independent residual restores the order. (b) Step-budget bounds. (c) With a shared start and n−/n+, prevalence order holds beyond Tηc. | theory | THM (proofs in Supp. S9) | No | ≈14.5 | 2 | **KEEP the content, REFRAME the statement.** The last sentence of (b) packs two cases, two necessary conditions and a bound. The b_j in (c) is never used again; it could move to S9 (about 1.5–2 lines). The title fits only (a). Reviewers call it elementary with the proof off the page (I_R2 W2 HIGH, A_R2 HIGH, D_R1 HIGH). |
| U22 | Sketch :167 | The cap bounds each round by ηc, which gives (b); the default start is −ln w_j, which gives the ordering in (c). | theory | THM | No | ≈4.8 | 4 | **KEEP.** It was restored at the reviewers' request (panel 4 restore list) and is the cheapest answer to "the proof is only in the supplement". Part (a) is not covered. |
| U23 | 4, "What a tight cap leaves the inverse" :183 | Applies the theorem to the runs: 4 of 11 runs rule out a label-independent residual; 83% of Santander label pairs are forced into prevalence order at c = 0.3; uncapped, Prop. 2(ii) binds; the inverse returned 5% uncapped and raised MAP@7 in 2 of 11 capped runs. | interpretation | THM + T3; counts chosen after the results | No | 13.6 | 2 | **REFRAME.** The 83% is computed from ln w_j and Tηc alone (`shared/make_tables.py`:3073–3074, macro `\nSmdsPointThreePairsBeyondBudgetPct`), not observed, yet it reads as observed. The paragraph refers forward to Prop. 2, does not itemize its 11 runs, and does not point to Fig. 2. |
| U24 | Fig. 2 caption :173 | No default-start boosted configuration realizes 1 ± 0.1 of ln w_j; the four Santander W0 do. | result display (theory link) | T3, descriptive | No | 6.3 (float 16.7) | 3 | **KEEP.** Reviewers credit it most (A_R3 S5, I_R1 S4). The default-start uncapped markers below 1 or negative are unexplained, and D_R1 read the −6.9 / −4.5 labels as a plotting error. W0's share near 1 is partly built in, since W0 already starts at ln w_j. |
| U25 | 5 ¶1 :188 | Defines separable calibrators. | definition | LIT | No | 2.9 | 3 | **KEEP.** Short; the shared-map clause dangles. |
| U26 | Prop. 2 :190–193 | A shared map reorders only through ties; scores tied at 1.0 stay tied, in the same order in every row. | theory | THM | No | 4.9 | 4 | **KEEP.** It grounds Recipe (1)(c). Risk: "near-tautological" (X_R4). |
| U27 | 5, within-label order and ties :195 | Separable maps cannot restore the within-label order the weight lost: at c ≤ 1 the AUC is 0.65–0.77 against 0.91–0.93, a gap of 0.08–0.20 after calibration. Uncapped isotonic lifts W from 0.117 to 0.784, against the twin's 0.819. | result | T3, descriptive | No | 8.6 | 3 | **KEEP.** One of the few findings reviewers found informative beyond the headline (X_R1; X_R4 W2 builds on it). The heading "ties bound every separable map" reads against the large recovery, and :276's "ties no per-label map can order" repeats the tension. The Instacart clause has no number. |
| U28 | 5, "The fallback decides…" :197 | Labels without calibration positives take over the top-K under a pass-through fallback: 0.465 against popularity at 0.535. A repeat-purchase baseline scores 0.303 on Instacart, above every model. The pairs test the keep decision, not the best recommender. | result + limitation | T3 | No | 8.8 | 3 | **REFRAME.** The repeat-purchase fact is one of the most-cited reject reasons (I_R1 W1, A_R1 W1, A_R3 W3, X_R1 W2), yet it sits unheaded at the end of a paragraph about fallbacks. It never returns in the Limitations or the Conclusion (outline R1 (d)). |
| U30 | 6 ¶1 :202 | Calibrating only the weighted arm credits it with the calibrator's gain; in the runs this reversed two verdicts. | protocol / result | T3 with intervals | No | 2.8 | 2 | **REFRAME.** It uses "verdict" before defining it and does not say which way either verdict flipped. The Santander case is an unresolved comparison that became an apparent win, not a reversal (`XY_compare.md` (5)a). Registered PREREG_v2 secondaries that bear on the point were scored but never printed: W_cal − N_raw and the calibration interaction (PREREG_v2 §7; FABLE_BRIEF §11). |
| U31 | Table 2 caption :205 | Lists the plans the body relies on: commit date, what each fixed, what had been seen. | registration apparatus | registered facts | No | 2.6 | 3 | **MOVE_TO_SUPPLEMENT**, with U32 (reason in U32). |
| U32 | Table 2 :210–221 | PREREG_v1–v6 with dates, contents and prior knowledge; "C45–C47", "C48–C55". | registration apparatus | registered facts | No rule found requires it in the body. Its content must match C51 (1) and PREREG_v6 §0. The v6 row cites the unfiled C55. | ≈11 (float 13.8) | 2 | **MOVE_TO_SUPPLEMENT candidate.** G3a, P4, "start control", "capped decomposition" and "√· runs" are undefined in the body. Reviewers read "six plans in ten days, several after related results" as forking paths (X_R1 W6, X_R4 W5, A_R3 W5, I_R3 W4), even as others credit the transparency (I_R2 S1, X_R1 S5). The full register is already in Supp. Table S-P. |
| U33 | 6, "How a registered comparison decides" :224 | Per-draw paired cluster bootstrap on calibrated arms; a margin; R1–R5 checked in order; the "trailed (led)" gloss; no test across draws; the margin as decision resolution; R3 rarely reachable on the small benchmarks. | protocol (registered decision rule) | registered rules | Yes: C46 (2) (the led/trailed gloss); C46 (3) (reachability, "stated before the results"); C51 (5) (R2/R4 wording); C54 (4) (pointer to S-I) | 13.6 | 3 | **KEEP** (the wording is locked). Table 3 cannot be read without it. "R1 or R4 (R2)" is misread by I_R1 #3, I_R2 #2 and X_R4. R1 requires 95% intervals while R2 needs only point estimates and the median, which reads as asymmetric in the weight's favour (outline R1 (a)9). Reviewers say the margin is set "by fiat" (X_R1 W4, A_R1). |
| U34 | Table 3 caption :229 | The category of every primary comparison; kept columns for n−/n+ and √; the key; numbers in S-F; "on corel5k … recalled no rare positive". | result display | T1 MOCK + a fact hard-coded from the four opened benchmark results | Partly: C45 (the code separates R1 from R4 in the table); C49 (1) (the kept column). The caption says "arm" where the cells print keep/drop. | ≈7 | 3 | **REFRAME.** "drop" is not defined (blind r1 (c)3–4, I_R3 #2). The "twin N0" row is not explained, and B60/B* are not defined here. The corel5k sentence contradicts the mock's corel5k rare cells. It must be checked against the real categories on the analysis day: a "twin" or "mixed" rare cell cannot occur if every arm recalls zero in every draw. |
| U35 | Table 3 body :232 | A word-coded matrix. From the default start, "twin" everywhere; from the weighted prior, ≈ / mixed / weight; the weight is kept only for Instacart W0 (MOCK). | result (primary) | T1 MOCK | Yes, for the content: categories (PREREG_v4 §5); kept column (C49 (1), C51 (4), C53); √ column (PREREG_v6 6 (a)); N0 row (PREREG_v6 6 (b)). The form rests on the C55 (1) draft, which is unfiled. Draft 13 prints keep/drop, not C51 (4)'s W / W0 / N marks. | 20.0 | 4 | **DEFER.** The content stays. The form is undecided: the numeric V1 is "ADOPT AFTER FIXES, else KEEP d13" (`adversarial_v1.md`). Both blind readers read the main result correctly from this matrix, but "drop" beside ≈ reads as a loss and the matrix shows no magnitudes. |
| U36 | 6, "Repeated draws at the selected caps (PREREG_v2)" :226 | At W's validation cap the twin led W in all five 90% draws on three settings (R1); Santander LightGBM W0 stayed within the margin (R3); the cap was chosen for W; draws share 81% of rows. | result | T1 (primary) + T2 (the start control; scope: Santander LightGBM at W's cap) | The content is registered; the wording paraphrases PREREG_v2 §12. | 6.8 | 3 | **KEEP.** It is the only completed registered repeated-draw evidence. Placed between the rule and the design, it interrupts Section 6 (outline R1 (d)). It also gives "start control" its only (implicit) definition. |
| U37 | 6, "The factorial: design" :235 | Arms; caps; B60 and B*; each arm tuned on its own; five 50% draws; seven settings plus the Instacart cell; the √ weight; N0; the margins. | protocol | registered design (PREREG_v4–v6 §2) | No sentence here is mandated. | 17.4 | 2 | **REFRAME.** One 180-word paragraph. The setting count is never stated; one panel-2 reader dropped bookmarks and counted Instacart. "about three Santander test positives" could not be read (I_R1 #1). It defines terms Table 3 used a page earlier. |
| U38 | Fig. 3 caption :241 | Per-draw calibrated MAP@7 differences, with intervals, against the margin band. | result display | T1 MOCK | No rule found requires it in the body; the proposed C55 (1) text relies on it to show R5's signs. | 3.5 (float 14.3) | 4 | **DEFER.** It stands alone and was praised (panel 4 A1, A2). But it repeats Table 3's boxes and verdicts (X_R1, X_R4, blind r1 (c)9) and shows MAP@7 only; I_R3 marks the rare-label half as HIGH supplement dependence. It is the largest single page lever: V1f measured +12.9 to +16.0 lines. |
| U39 | 6, "The factorial: result" :251 | A pointer to Table 3, S8 and Fig. 3; the keep verdict (MOCK); the utilities sentence (empty in this mock); "verdicts are about configurations; only Instacart has N0". | result + apparatus | T1 MOCK | Yes: the keep verdict (C49, C51 (4), C53); the utilities sentence (C46 (4), placed here by the C55 (2) draft). The pointer and the caveat are unregistered. | 7.8 | 3 | **KEEP** (the core is locked). Its caveat is the most important scoping sentence in the paper, yet it comes after the result. "The sentences below" is plural, but one registered sentence follows in this mock. "the twin elsewhere" hides the difference between ≈ and a loss. |
| U40 | 6, "Rare labels and popularity" :253 | In PREREG_v2's draws the twin's rare recall beat both W0's and W's (descriptive); that utility became co-primary after it was seen; the G3a PSP@7 test was indeterminate; the inverse's lists are 1.7% more prevalent (PREREG_v3), a small effect. | result + limitation | T2 (PREREG_v2 secondary, direction only, PREREG_v2 §7; PREREG_v1 G3a; PREREG_v3 P1) | Partly: PREREG_v4 §7 (keep G3a apart "where both appear"); PREREG_v4 0(ii) (the disclosure); C44 (R-POP placement, check_claims) | 13.8 | 2 | **REFRAME.** Three analyses at three tiers share one paragraph. The co-primary disclosure comes after the verdict that uses the utility (outline R3 (d)). "α = 0 selected" makes the G3a comparison opaque. The body's only rare-label evidence is Santander's. |
| U41 | 6, Recipe :255 | (1) Fit the twin first, audit slippage, check ties, fallback and budget. (2) Tune each arm, calibrate alike, apply the keep rule. (3) Name the start and also run from the weighted prior. | interpretation / practice | a synthesis + the registered rule | Yes: `\FxRecipeRule` (C46 (5)) | 13.8 | 4 | **KEEP.** The highest significance score in the guide (S 4), and the paragraph reviewers call most usable (X_R1, I_R2 S4, A_R1 S5). Step (3) recommends a same-start twin that was tested on one cell. |
| U42 | 7 ¶1 :260 | The log-odds-shift lineage; realization is studied less; this paper bounds the move by the step budget. | positioning | LIT | No | 6.8 | 3 | **KEEP.** It is thin on cost-sensitive boosting and initial-score work (X_R1 W5). |
| U43 | 7 ¶2 :262 | PSP / macro-recall rescaling, popularity debiasing and result merging; the best per-label normalization scores 0.521. | positioning + result | LIT + T3 (dated, unregistered) | No | 8.8 | 3 | **KEEP** the positioning. **CUT_CANDIDATE:** the last sentence, a new single-run result inside Related Work, picked as the "best" of three (outline R1 (d); `intended_outline.md` (b)). |
| U44 | 8, Scope :267 | Seven settings of at most a few hundred labels; Instacart reached through one registered cell with known results; the two weights; only Instacart has N0; two utilities; not the best recommender. | limitation | meta | Yes: the PREREG_v6 6 (e) sentence verbatim; C46 (7) (the Instacart cell and its known result) | 7.8 | 3 | **KEEP** (locked). Reviewers quote this paragraph back as their top weaknesses (I_R1 W1–2, I_R3 W1, A_R1 W1). |
| U45 | 8, Strength of the evidence :269 | Single runs outside the registered analyses; row draws from one period; each configuration computed once; fixed-model bootstraps; R3 rarely reachable; customer overlap of 47%, whose split effect is +0.0004. | limitation | meta + T3 | Partly (restates C46 (3)) | 7.8 | 3 | **KEEP.** Honest and needed. "computed once" against five draws is ambiguous. |
| U46 | 8, Registration :271 | Plans preceded their results, with three exceptions; the sentences follow PREREG_v4–v6 and C45–C55; the timing of C45–C47 against C48–C55 and PREREG_v6. | registration apparatus | meta | Yes: the C51 (1) timing statement and the PREREG_v6 6 (e) extension. It cites the unfiled C55. | 9.8 | 2 | **REFRAME.** Deviation ranges without contents invite "the registration is hollow" (outline R2 (a)4; A_R1 17; D_R1 17). "registered share over the six uncapped draws" is Table 2's P4 but is not linked to it. It must not cite C55 unless C55 is filed. |
| U47 | 9, Conclusion :276 | From the default start the booster fails in two ways; from the weighted prior it nearly realizes the shift on Santander; the answer is decided per configuration; the keep verdict and the start sentence (MOCK); a reproducibility URL. | interpretation + result | T3 + THM + T2 (PREREG_v3) + T1 MOCK | Yes: the keep verdict and the start sentence (C49 (1), C51 (3), PREREG_v6 6 (c); the C55 (3) draft). The R-POP clause is tied to P1 by check_claims (C44). | 13.9 | 3 | **REFRAME.** "saturate into ties no per-label map can order" conflicts with Section 5's recovery to 0.784 (U27). The free sentence "decided per configuration" repeats U06. The paper's last word is the registered start sentence, with no scope clause beside it (compare U39 and U44). |

**Verdict tally.**

| Verdict | Count | Units |
|---|---|---|
| KEEP | 22 | U01, U03, U04, U05, U08, U11, U12, U13, U16, U22, U24, U25, U26, U27, U33, U36, U39, U41, U42, U43 (positioning), U44, U45 |
| REFRAME | 21 | U02, U06, U07, U09, U10, U10b, U14, U15, U17, U18, U19, U20, U21 (the statement), U23, U28, U30, U34, U37, U40, U46, U47 |
| MOVE_TO_SUPPLEMENT | 2 | U31, U32 |
| DEFER | 2 | U35, U38 |
| CUT_CANDIDATE (sentence-level only) | 5 sentences | U15 MLP sentence; U16 common-weight sentence; U18 MLP clause; U21 b_j clause (to S9); U43 normalization sentence |

## 3. What the paper found, and what a cold reader keeps

### 3.1 The findings, in draft 13's own words

- **F1. Uncapped, from the default start, the weight overshoots.**
  - Text: "From the default start our boosted pairs miss that prediction: uncapped, their scores saturate and the weighted arm loses more than predicted" (:84; :128; Fig. 1).
  - Numbers: MAP@7 goes 0.808 → 0.117, with a promised shift of 0.162 and slippage of 0.529. 16.6% (Santander) and 19.4% (Instacart) of scores sit at 1.0.
  - Tier: T3. The six-draw share of 18–23% is P4 (T2, with the timing exception at :271).
- **F2. Capped, the shift is realized only in part.**
  - Text: "capped, the shift is only partly realized, and subtracting the full ln w_j over-corrects toward prevalence" (:84, :130).
  - Support: Theorem 1(c) (:165); the 83% at :183, which is computed, not observed; R-POP's "a small effect" (:253).
  - Tier: THM + T3; R-POP is T2.
- **F3. The start is part of the configuration** (:155).
  - LightGBM starts `scale_pos_weight` at the training prevalence and sample weights at the weighted prior (:82).
  - From the weighted prior no score reaches 1.0, and on Santander slippage "all but vanishes" (single runs).
  - Tier: T3. The PREREG_v2 start control is R3 (T2).
- **F4. Per-label maps cannot repair the damage, and calibration must treat both arms alike.**
  - Separable per-label calibration cannot restore within-label order or break ties at 1.0.
  - Calibrating only the weighted arm reverses the verdict (:195, :202; Prop. 2).
  - Tier: THM + T3.
- **F5. The registered verdict (MOCK).**
  - Text: "from the default start the rule keeps the twin in every setting; from the weighted prior it keeps the weight on Instacart and the twin elsewhere", then "Whether a class weight pays therefore depends on where the booster starts." (:71, :84, :251, :276, via `\Fx`).
  - Tier: T1 MOCK. The second sentence prints only under C46 (4), C51 (2) and PREREG_v6 6 (c).
- **Practice.** The three-step Recipe (:255).

### 3.2 What cold readers keep

About 20 blind reads of drafts 11 to 13 went into this section:
- panel 2: A_R1, A_R2, A_R3 and D_R1;
- panel 3: outlines R1, R2 and R3;
- panel 4: I_R1, I_R2 and I_R3;
- the 09-26 Table 3 blind pair;
- the abstract readers of rounds R5 and R6.

**Kept.** All three reverse-outline readers write back F1, F3 and F5 as the message, with the corollary "test against a twin" (panel 3 outlines, part (b)).

What reviewers say the community learns, in their own words:
- "passing a weight as scale_pos_weight to LightGBM … never paid off in seven settings, even with the cap and budget tuned. And the ln w_j inverse does not restore the ranking" (I_R1, item 3);
- "do not trust the ln w_j inverse … compare … against an unweighted twin calibrated the same way … pass the weight as sample weights" (A_R1, item 3);
- "mostly an API note" (I_R3 W4; A_R3 makes the same point in its significance item 3);
- "it depends, re-check per configuration" (I_R2 W3; A_R2 W5).

Almost every reviewer keeps these strengths:
- the warning to calibrate both arms;
- the API start rule;
- the slippage decomposition, as an instrument (then discounted as a "trivial identity");
- the transparency.

**Lost.**
- **Theorem 1(c) as popularity drift.** Only the morning panel (X_R1, X_R4) names it as a strength; later reviewers call the theorem elementary.
- **The within-label AUC cost** (U27). Only X_R1 and X_R4 mention it.
- **The instrument's generality.** No reviewer credits it.
- **Every factorial effect size.** Blind r1: "I cannot tell whether the default-start weight costs 0.006 or 0.1".
- **The rare-label half of every verdict.** I_R3 rates its supplement dependence HIGH, I_R1 MEDIUM-HIGH.
- **Named mechanisms in the abstract.** In round R6, readers credited the older EasyChair abstract with interest because it named "class-weight slippage, saturation, and the step budget". The draft-10b-type abstract lost on the same count (R6 criticisms 3–4).

**Distorted.**
- **The causal reading.** Outline R2 (b) writes that the start "decided almost entirely by this start choice, not by the weight itself". This is the causal reading the paper forbids, and it cannot be supported on 6 of the 7 settings.
- **The N0 clause.** D_R1 read it as the milder weight. Two panel-2 readers read "led … trailed" as a contradiction; C54 (1) followed.
- **The keep verdict.** X_R1 and X_R4 read it as a double negative; C51 (4) followed.
- **Table 3 in the blind pair.** Blind r1 read "drop" beside ≈ as a loss, and read "keep" as "the weight pays" although the N0 row showed W0 behind N0 in that mock (blind r1 (c)3, (d)).
- **Table 1.** A_R1 read the capped W as ahead.

### 3.3 Misreadings: still live in draft 13?

| Misreading | Recorded by | Draft 13 location | Status |
|---|---|---|---|
| Two twins in one sentence ("…led its twin on Instacart; on Instacart it led a twin also started at that prior…") | 3 of 9 panel-2 readers, leading to C54 (1). Still reread 2–3 times after C54 (I_R1 #2, I_R3 #1). | :71 (abstract `\Fx`), :84, :276 | **Present and locked** (C54 (1), PREREG_v6 6 (c)) |
| The N0 clause read as the milder weight | D_R1 #1 | same | Reworded by C54 (1); residual risk |
| The keep verdict read as a double negative | X_R1, X_R4 | :71, :251, :276 | Fixed by C51 (4)'s two-clause form |
| "trailed (led) … means R1 or R4 (R2)" | I_R1 #3, I_R2 #2, X_R4 | :224 | **Present and locked** (C46 (2)) |
| Table 1: capped W read as ahead (slippage −0.153 beside gap +0.0156) | A_R1 #3, X_R1, X_R4, I_R3 #3; 30 of 150 read-twice reports | Table 1, :133–151 | **Present** |
| "capped its inverse" parsed wrongly | A_R1 #1, A_R3 #1 | :71 (free text) | **Present** |
| "about three Santander test positives" | I_R1 #1 | :235 | **Present** |
| Fig. 2: −6.9 / −4.5 read as a plotting error; "the four Santander ones" | D_R1 #3, A_R2 | Fig. 2 | **Present** |
| The antecedent of "4 of the 11" | X_R4 | :183 | **Present** |
| The slippage sign against the sign convention | I_R2 #1; 9 + 5 read-twice reports | :96, :110 | **Present** |
| The direction in Thm 1(c) | I_R3 #3 | :165 | **Present** |
| F^0_j clashing with F_{0j} | 14 read-twice reports; outline R1 (a)2 | – | Fixed (now s^init_j) |
| Section 6's templated enumerations | outlines R1–R3 (a)1; A_R1, A_R3 | – | Moved to S8 (depends on C55; see RR13) |
| The matrix placed before its terms (on p.2) | panel 4 B, I_R1, I_R2 #3 | Table 3, now on p.9 | Mitigated; it still precedes the definitions at :235 |
| "drop" beside ≈ read as a loss; "keep" read as "the weight pays" | blind r1 (c)3, (d); blind r2 | Table 3 | **Present** |
| 83% read as an observed rate | guide U23 (an earlier reading guide read it that way too) | :183 | **Present** |

## 4. Reject reasons, most damaging first

**RR1. The start thesis rests on one Instacart cell.**
- **Where.**
  - The registered start sentence: :71, :84, :276; the verdict: :251.
  - Facts that cut against it:
    - :155 and Table 1: at c = 5 the twin leads W0, with a capped gap of +0.0163;
    - :197: the repeat-purchase baseline scores 0.303, above every model;
    - :235: the cell is fixed, uncapped, at 60 trees;
    - :267: its full-data result was known at filing.
- **Raised by.**
  - Panel 2: A_R1 W1, A_R2 W3, A_R3 W1.
  - Panel 4: I_R1 W1, I_R3 W1.
  - Also: `XY_compare.md` (4)1 and FABLE_BRIEF §3 (b).
- **Type.** Evidence first, wording second.
- **What would remove it.**
  - *Fully:* a same-start comparison beyond one cell. None is available. E3 was withdrawn and PREREG_v7 was never registered (FABLE_BRIEF §11).
  - *Partly, three ways:*
    - (i) The registered sentence cannot change without a deviation (C46 (4), C51 (2), PREREG_v6 6 (c)). Only the free text around it can put the scope first.
    - (ii) The cell's conditions (uncapped, 60 trees, known at filing) and the reversal at c = 5 could sit next to the claim. Today they sit in a subordinate clause of Section 3 and in Section 8.
    - (iii) The paper could answer the repeat-purchase fact rather than leave it at the end of U28.
  - In the MOCK this is the only lead. The real outcome may differ (FABLE_BRIEF §6 q2), so the damage depends on the outcome.
- **Does draft 13's structure make it worse?** Yes.
  - The start sentence is the paper's last word, and it appears in three of the four summary places.
  - The caveat appears only at :251, after Table 3 and Fig. 3, and at :267.
  - The repeat-purchase sentence is buried.
  - The Instacart cell goes by six different names (`intended_outline.md` census).

**RR2. Start is confounded with weight on 6 of 7 settings.**
- **Where.**
  - The design: N starts from the default start (:96, :235).
  - The caveat: :251 and :267.
  - "both starts" in Contribution 3 (:90); "crossing start and budget" in the abstract (:71).
- **Raised by.** I_R1 W2, I_R3 W1, A_R1 W1 and item 15, `XY_compare.md` (4)1; named as the shared weakness in the panel 4 SUMMARY; FABLE_BRIEF §3 (a).
- **Type.** Evidence; the wording makes it worse.
- **What would remove it.**
  - *Fully:* N0 in every setting. Not possible before the deadline.
  - *Partly, three ways:*
    - (i) Instacart N0 (PREREG_v6 (b)) is the one registered same-start test.
    - (ii) Santander same-start values exist from the full data, but they are descriptive and depend on the protocol:
      - at c = 2, N0 − W0 = −0.0023 [−0.0032, −0.0015], inside the margin (`supplement_extra.tex`:278);
      - on the test split, W0 is ahead beyond the margin at c = 2 and c = 5 (:282).
      - check_claims keeps them out of the body because they depend on the protocol (panel 2 SUMMARY, "Not done").
    - (iii) The wording could stop implying a start factor with a common twin (:71, :90).
- **Does draft 13's structure make it worse?** Yes. Contribution 3, the abstract and the design paragraph all describe a "weight × start × budget factorial". The reader learns that the twin has only one start in the result paragraph.

**RR3. The framing is judged against the paper's own controls.**
- **Six ways the framing clashes with the paper's own controls:**
  - (a) The title and abstract ask a general question. The evidence covers n−/n+ (up to 8,248,932, :116), plus √ on five settings, for boosted one-vs-rest rankers with at most a few hundred labels. Reviewers call the default-start arm a "strawman" (I_R3 W3); X_R1 and X_R4 W1 were written before √ was added.
  - (b) Section 3 predicts the default-start half of the factorial (X_R4 research quality, weakness 5; A_R1 calls it "close to a known pathology").
  - (c) The Instacart verdict comes from a fixed uncapped 60-tree cell. Recipe (2) (:255) demands a validated cap and budget, and at the validated cap Table 1 has the twin ahead of W0 (`XY_compare.md` (5)b).
  - (d) At T = 300 and 600, default-start W comes within the margin (:155). The registered budget sentence (:84 and the MOCK abstract) says tuning did not remove the cost. The body never reconciles the two (`consistency_audit.md` §2).
  - (e) Once both arms get per-label calibration, the decision mostly compares within-label order. The paper does not say so (X_R4 W2).
  - (f) On Santander, W0 ≈ N (Table 1 gap −0.0058; PREREG_v2 R3), and the keep rule prints this as "drop" (blind r1 (c)3).
- **Type.** Mostly wording or presentation (a, c, d, e); partly evidence (a, b).
- **What would remove it.** Only partly, by wording:
  - scope the question to the configurations actually tested;
  - reconcile the longer-training runs with the budget sentence;
  - say what calibration does to the question.
  - The title is fixed by decision (FABLE_BRIEF §5), so (a) can be eased only in the abstract's free opening and the Introduction.
- **Does draft 13's structure make it worse?** Yes. :82 promises that whether the weight pays "cannot be read off the weight: it has to be decided per configuration". The one configuration that pays lies outside the Recipe's own procedure.

**RR4. The evidence base is thin for a paper whose output is a decision.**
- **Where.**
  - Single full-data runs in Sections 3–5 (:130, :155, :269), with counts chosen after the results (:130, :271).
  - One seed and fixed hyperparameters (:116).
  - Five 50% row subsamples of one period that share a quarter of their rows; bootstraps with the models fixed; no test across draws (:224, :269).
  - A margin not derived from noise, and R5 on four benchmarks (:224).
- **Raised by.** Every panel: I_R1 W3, I_R3 W2, A_R1 W3, A_R3 W2, X_R1 W3, X_R4 W3.
- **Type.** Evidence first. Presentation second: tiers are mixed inside paragraphs (U19, U40).
- **What would remove it.** Only partly:
  - supplement material already exists: capped-slippage intervals, customer-resampled comparisons, MLP seeds, the raw-margin arm (`supplement_extra.tex`:286, :303, :182, :63);
  - registered PREREG_v2 secondaries exist but are unprinted (FABLE_BRIEF §11).
- **Does draft 13's structure make it worse?** Yes, in two places. A single run is judged against the registered margin (:155, "just over the registered margin"). And U19 sits right beside the registered draws.

**RR5. The scale is small and the IR relevance is questioned.**
- **Where.** :116, :235, :267.
- **Raised by.** Relevance is scored 3 by I_R1, A_R1 and A_R3, and discussed by X_R4. Also X_R1 W4 and I_R3 item 18(2).
- **Type.** Evidence. Wording plays a part: the link to result merging is asserted but not used (X_R4, relevance).
- **What would remove it.** Nothing before the deadline on the evidence side; positioning would help only partly.
- **Does draft 13's structure make it worse?** It is neutral. But the benchmarks are missing from Section 2's data paragraph (:116).

**RR6. The paper is dense: codes, symbols, coined terms and a counter-intuitive sign convention.**
- **The census.** On draft 12b there were 53 entries: 8 used before they are defined, 4 never defined, 11 not needed in the body (`intended_outline.md` (c)). Draft 13 adds "C55".
- **Overloaded words.**
  - "twin" occurs 107 times, in five senses;
  - "draw" covers three kinds of draw;
  - "setting" has two meanings;
  - the Instacart cell has six names;
  - "promised shift" works at two levels.
- **The sign convention.** "Positive means the weighted arm did worse" (X_R4, A_R1). Of the 150 read-twice reports, 87 concern a direction, a sign or a denominator.
- **Raised by.** Nearly every reviewer, usually as weakness 5.
- **Type.** Presentation and wording. This is the most removable reason: the rewrites took paired clarity from 2 to 3. Yet independent clarity stayed at 2 (panel 4 SUMMARY).
- **Does draft 13's structure make it worse?** Yes, in two ways.
  - U10b front-loads arms, starts and budgets before any result.
  - Codes are defined late: N0 at :235; "start control" never; B60 and B* only after Table 3.

**RR7. The registration apparatus sits in the body.**
- **Where.** Table 2 (:204–222); Section 8's Registration paragraph (:271); the Section 6 pointer (:251); plan codes in run-in headings (:226, :235); the code ranges C45–C55.
- **Raised by.** X_R1 (b) and W6; X_R4 (b) and W5; A_R1 (b); A_R3 W5; I_R1 W5; I_R3 W4.
- **The same material cuts both ways.**
  - It earns credit as transparency (I_R2 S1, X_R1 S5, A_R3 S4).
  - It is read as forking paths ("six plans in ten days, several after related results"; "rare-label co-primary after its values were seen").
- **Type.** Presentation (placement), with a trust component. The timing disclosures are locked (C51 (1), PREREG_v6 6 (e)).
- **What would remove it.** Only partly. Table 2 and the code ranges can leave the body, since the full register is Supp. Table S-P. The locked timing sentence and the disclosures cannot.
- **Does draft 13's structure make it worse?** Yes. The apparatus stands between the reader and the main display: Table 2 on p.8, then the reversal note, then R1–R5, then Table 3 on p.9.

**RR8. The displays are misread.**
- **Type.** Presentation; mostly removable by presentation. Details are in section 6.
- **Does draft 13's structure make it worse?** Yes. Table 3 comes before its definitions, and Fig. 3 duplicates it.

**RR9. The theory is modest and the proofs are off the page.**
- **Where.**
  - Prop. 1 is Elkan's identity.
  - Def. 1 is "trivial" by the paper's own word (:112).
  - Thm 1(b) follows in one line from leaf clipping.
  - Prop. 2 is immediate.
  - The proofs are in Supp. S9 (:167).
- **Raised by.** I_R1 W4; I_R2 W2 (HIGH); A_R1 W4; A_R2 (HIGH); A_R3, originality item 1; D_R1 item 17 (HIGH); X_R1 W5; X_R4 on originality.
- **Type.** Evidence (content), plus presentation (where the proof sits).
- **What would remove it.** Only partly:
  - keep the sketch (U22);
  - add the one-line proof of (a);
  - lead Thm 1(c) with its consequence.
  - None of this makes the mathematics deep.
- **Does draft 13's structure make it worse?** Slightly. The unused b_j and the packed (b) sentence make the theorem look heavier than it is.

**RR10. No competing remedy, and weak baselines.**
- **Where.**
  - There is no logit-adjusted, focal or balanced loss.
  - Weight strength is not tuned; √ is the only alternative weight.
  - The only baselines are popularity and repeat-purchase (:197, :262).
- **Raised by.** I_R1 W4, I_R3 W3, X_R1 W5, X_R4 item 18(1), A_R3 item 18(2).
- **Type.** Evidence.
- **What would remove it.** Nothing, since "No new competing-method baselines" is a decision already taken (FABLE_BRIEF §5). A partial answer: say why a matched twin is the right comparator for a keep-weight decision. Today that is only the half-sentence at :197.
- **Does draft 13's structure make it worse?** Yes, on Instacart: the repeat-purchase fact, printed without comment, undercuts the only keep verdict.

**RR11. The float32 storage objection is not answered in the body.**
- **Where.** :114 ("Predictions are single-precision probabilities"), :128, and Prop. 2(ii) at :192.
- **Raised by.** A_R1 W2; guide U16.
- **The answer already exists.** The supplement paragraph "The raw-margin arm" (`supplement_extra.tex`:63) shows that margins separate most of the tied cells, and that "ranking by the margin does not help by itself".
- **Type.** Wording: a missing pointer.
- **What would remove it.** Largely, a clause and a pointer.
- **Does draft 13's structure make it worse?** No.

**RR12. A careful reviewer can find internal inconsistencies.**
- **The inconsistencies:**
  - "reversed two verdicts" (:202): one of the two was an unresolved comparison, not a reversal (`XY_compare.md` (5)a).
  - "ties no per-label map can order" (:276) against the recovery from 0.117 to 0.784 (:195).
  - The 83% "holds" (:183), but it is computed.
  - Longer training comes within the margin (:155), against the registered budget sentence (:84); this one depends on the outcome.
  - The corel5k caption sentence (:229) against the rare-label categories (in the mock).
  - Fig. 1 prints 0.036, while 0.819 − 0.784 = 0.035 (rounding).
  - "a twin tuned … the same way" (:82, :255) against "tuned on its own" (:90, :229; :276 says "tuned and calibrated on its own") (`consistency_audit.md` §2).
  - "The sentences below" (:251) is plural, but one sentence follows.
  - "promised shift" is used at two levels: Def. 1 against :71 and Fig. 2.
  - The Newton step "far above ln w_j" (:128), against Fig. 2's uncapped markers below 1 or negative.
- **Type.** Wording.
- **What would remove it.** Rewording, fully, except the items that depend on the outcome.
- **Does draft 13's structure make it worse?** Yes: the repetition across the abstract, the Introduction and the Conclusion multiplies each inconsistency.

**RR13. Draft 13 conforms to its registrations only through the unfiled C55.** This is a blocker before submission, not a reason a reviewer would see.
- **Where C55 is already cited:**
  - Table 2's v6 row: "C48–C55" (:219);
  - Section 8: "C45–C55" (:271);
  - the supplement: "deviation C55" (`supplement.tex:816`).
  - `deviations.md` holds C1–C54 and C56, and C56 says "C55 is reserved … not yet filed".
- **What the filed rules require without C55:**
  - Section 6 must print these statements (C49 (2), C51 (3), PREREG_v5 §6, PREREG_v6 6 (a) and (b)):
    - the headline;
    - the Instacart sentence;
    - the full rare-label statement;
    - the Instacart rare-label sentence;
    - the N0 sentences;
    - the milder weight's statements.
  - The Conclusion must print the budget sentence, and the utilities sentence if it is non-empty (C51 (3)).
  - C54 (3) puts the utilities sentence in the Introduction.
  - C51 (4) asks for W / W0 / N marks where draft 13 prints keep/drop.
  - C46 (2)'s "code beside the sentence" is not met (`adversarial_v1.md` §3).
- **Page cost.** Draft 12b's enumeration took about 26 lines (`intended_outline.md` U35). Draft 13's result paragraph (U39) takes about 7.8. The body cannot absorb the difference of about 18 lines on most mocks.
- **Type.** Registration and fact.
- **What would remove it.** Either file C55, with the fixes `adversarial_v1.md` §3 lists, before any Santander, bookmarks or Instacart result is opened; or restore the text.

## 5. Where the registration apparatus sits in the body

| Item | main.tex | Page | Lines (v6_same) | Kind | Locked by |
|---|---|---|---|---|---|
| Table 2 | 204–222 | 8 | ≈13.8 | Register (bookkeeping) | No rule found. Its content must match C51 (1) and PREREG_v6 §0. |
| Section 8, Registration paragraph (U46) | 271 | 12 | 9.8 | Timing exceptions + deviation ranges | C51 (1) timing sentence and the PREREG_v6 6 (e) extension (≈4 of the 9.8 lines) |
| Section 6 pointer: "The sentences below fill registered templates…" | 251 | 10 | ≈2.3 | Pointer to S8 | C55 (2) draft |
| R1–R5 paragraph (U33) | 224 | 8–9 | 13.6 | Registered decision rule | C46 (2), C46 (3), C51 (5), C54 (4) |
| Table 3 key and code clauses | 229–232 | 9 | ≈3 | Code key | C45 (R1 and R4 separated by the code), C49 (1); C55 (1) draft |
| Plan codes in run-in heads and text | 226, 235, 253, 276 | 9–12 | ≈1 | Labels | None |
| Tier and timing disclosures in running text | 114 (last clause), 130 (last sentence), 155 (last sentence), 253 (co-primary sentence) | 4–10 | ≈6 | Disclosures | PREREG_v4 0(ii) for :253; the rest are good practice |
| Registered sentences printed again beyond their first print | 84 (budget + start, ≈4.5), 276 (keep + start, ≈7) | 2, 12 | ≈11.5 | Repetition | C49 (1), C51 (3), C54 (3), PREREG_v6 6 (c); C55 (3) draft |
| The abstract's registered tail | 71 | 1 | ≈9 at 9 pt (≈7 body-line equivalents) | Registered result (its first print, for readers of the abstract) | C50, C54 (2), PREREG_v6 6 (d) |
| Locked sentences in the Limitations | 267 | 11 | ≈3 | Scope | PREREG_v6 6 (e), C46 (7) |

**Totals.**
- Bookkeeping (Table 2, the Registration paragraph, the pointer, the code labels, the disclosures): about 33 lines.
- Decision machinery (R1–R5 and the key): about 17 lines.
- Repeated registered sentences: about 11.5 lines, plus about 7 in the abstract.
- Altogether about 61 to 68 lines: 1.3 to 1.5 pages, or about 11–12% of the body.
- About 24 of those lines are free to move: Table 2 (about 14), most of the Registration paragraph (about 6), the pointer (about 2), the codes (about 1) and some of the disclosures.
- About 40 lines are locked.

**Spread.** The words "register"/"registered" appear on 10 of the 12 pages (none on pp. 6 and 7). The PREREG and C codes cluster on p.8 (PREREG 10 times, C codes 4 times) and p.12 (PREREG 4, C codes 6).

## 6. Fig. 1 and Table 3: what the reading tests recorded

**Fig. 1, the decomposition.**
- **The record.** Across all rounds, 150 "read twice" reports were collected. 87 of them concern a direction, a sign or a denominator: 43 about Fig. 1's labels, 30 about Table 1's rows, 9 about the sign-rule sentence and 5 about Def. 1's sign. Another 14 concern the F^0_j / F_{0j} clash (`docs/audits/2026-09-21_assessment_and_prepared_revision.md`:160–161).
- **What was fixed.**
  - The denominators are now printed; in a skim test, readers named them 3 of 3 times with them and 0 of 3 without (ibid.:76–78).
  - The symbol clash is gone (the initial score is now s^init_j).
- **What the 09-21/09-22 record says is left.** For the upper panel:
  - two bar conventions on one axis;
  - an unexplained popularity tick;
  - markers that land on bar ends;
  - a bold caption lead that carries three claims (ibid.:240).
- **What draft 13 still has.**
  - Rows 2–3 are signed subtraction segments drawn left from the twin's value, while rows 1 and 4–6 are levels measured from 0.
  - The caption does not explain "pop. 0.535". Popularity is defined only at :197.
  - Raw rows use all test rows and calibrated rows the 70% split (U17).
  - "still ahead by 0.036" beside 0.819 − 0.784 = 0.035.
  - The row label says "promised odds shift" while the text says "promised shift".
  - The bold lead carries two claims.
- **The latest panels praise the figure itself.** X_R1 calls it "excellent", X_R4 "effective", A_R1 "good", and I_R1 lists it as a strength (S3). So "Fig. 1 misread" is now a residual cost of the decomposition figure, not a top reject reason for it.
- **The one test where Fig. 1 was a reject reason.** In panel 4's DISP variant, the verdict matrix was Fig. 1, on p.2. There it cost the version its paired comparison, because its legend terms were defined only in Sections 2–6 (`panel4/B_compare.md`; I_R2 #3; I_R3 #2).

**Table 3, the verdict matrix.**
- **Panel 4.** On p.2 the matrix loses on its own (B) and wins only together with the rewrites (A1, A2). Draft 13 moved it to Section 6.
- **The 09-26 blind pair** (v6_diff mock, hypothetical).
  - Both readers extracted the main result correctly from draft 13's matrix.
  - Presentation scored 3 from both readers. The paired preference split one to one (r1 preferred V1, r2 the matrix), and overall stayed −1 either way.
  - **Reader r1's confusions** (blind_r1 (c)):
    1. The grid never says which weight it shows.
    2. The same word "twin" appears in three styles, and only the fill carries its strength (R1, R4, R5).
    3. A black "drop" beside ≈ reads as "the weighted arm lost".
    4. The caption promises an "arm", but the cells print keep/drop.
    5. The caption does not define B60 and B*, and Instacart sits under B* columns filled with dashes.
    6. The "twin N0" row puts "twin twin" under the W0 header.
    7. The legend has 11 items, several of them unused.
    8. The corel5k note contradicts the cells.
    9. There are no magnitudes, and Fig. 3 duplicates the table.
  - **The overclaim r1 names:** the display invites "significantly worse everywhere" and "the weight pays on Instacart", even though the N0 row showed W0 behind N0 in that mock.
  - **Reader r2's confusions:**
    - keep/drop reads as a general recommendation;
    - there are no magnitudes;
    - mixed and ≈ are both grey;
    - the narrow √ sub-grid invites misalignment;
    - Fig. 3's boxes are overlaid on its points.
- **Why readers misread it.**
  - One cell carries two vocabularies: category words (twin/weight/≈/mixed) and action words (keep/drop).
  - Fill encodes strength.
  - There are no numbers.
  - The table comes before the definitions at :235.
- **What the registrations constrain.**
  - C45 requires R1 and R4 to be told apart by the code in the table.
  - C49 (1), C51 (4) and C53 fix the kept columns.
  - A numeric table would bring back C54 (1)'s "led … trailed" contradiction in the N0 row (`adversarial_v1.md` §2).

## 7. Page pressure

**7.1 Measured baseline.**
- Free lines at the foot of p.12 on the seven standard mocks: clean 22.1, mixed 21.1, w0_leads 9.2, incomplete 8.2, hybrid 19.2, v6_same 10.2, v6_diff 19.2 (`docs/audits/2026-09-26_table3/REPORT.md` §5). This audit's own measure on `main_v6same.pdf` agrees: the body ends at y 543.9 of 666, which is 10.2 lines.
- On the full-layout mocks, with bookmarks, Instacart W, the √ weight and N0 all printing:
  - w0_leads_full leaves **2.2 free lines**;
  - incomplete_full **spills to p.13** (`adversarial_v1.md` §1).
- About 7.9 lines are blank at the foot of p.2. The Contributions block (:86) moves to p.3 in one piece, and C54 (3) fixes the interpretive sentences in the paragraph just before the list.

**7.2 Swing with the outcome.** The registered text changes length with the outcome:
- C53's undecided clauses;
- the second form of PREREG_v6 6 (d), which leaves the abstract for Section 6 and the Conclusion when the abstract would pass 250 words (C54 (2));
- C54 (1)'s clause for an incomplete N0;
- the "(n = k)" marks;
- extra rows in Table 3.

Across all mocks the free space spans about 20 lines, from 22.1 down to a spill.

**7.3 Dependence on C55.** Without C55, Section 6 needs about 18 more lines (see RR13). Draft 13 would then spill on most mocks.

**7.4 The cheapest units to move or cut (not locked).**

| Unit | Lines gained | Cost | Condition |
|---|---|---|---|
| Fig. 3 → Supp. S8 (U38) | +12.9 to +16.0 (measured as V1f on V1; expect a similar size on draft 13) | The body loses its only per-draw sign display; readers found it duplicated Table 3 | Consistent with C55 (1) only if that text is reworded (its draft says R5's sign pattern shows in Fig. 3 and S8) |
| Table 2 → supplement (U31, U32) | ≈14 (estimated from the float height; not built) | Loses in-body transparency, which reviewers credit, but also the "forking paths" ammunition | Update the citations at :114, :253 and :271 |
| Blank foot of p.2 | ≈8 | Layout only; depends on the intro's fill length | – |
| PREREG_v2 paragraph → supplement (U36) | ≈7 | The only completed registered W0 draws leave the body; allowed ("stays in the paper or the supplement") | – |
| G3a sentence → supplement (in U40) | ≈4 | PREREG_v4 §7's separating clause leaves with it | – |
| Normalization sentence (in U43) | ≈2 | Unregistered, dated, a single run | – |
| Thm 1(c) b_j clause → S9 (in U21) | ≈1.5–2 | None; b_j is never used in the body | – |
| Common-weight sentence (in U16) | ≈2 | Loses an illustration of Prop. 1(a) | – |
| MLP sentences (U15, U18) | ≈2.5 | The 09-21 record found that cutting them "saved no line, and the paired readers noticed every loss" | – |
| Free Conclusion sentence "decided per configuration" (U47) | ≈1.5 | Duplicates U06 | – |
| The reversal note (U30), merged | ≈1 | – | – |

**7.5 Locked (no change of wording or place without a filed deviation).**
- The abstract's `\Fx` tail (C50, C54 (2), PREREG_v6 6 (d)).
- The Introduction's budget and start sentences, in the paragraph before the list (C46 (4), C54 (3), PREREG_v6 6 (c)).
- Section 6: the keep verdict (C49, C51 (4), C53), plus the utilities sentence (C55 (2) draft).
- The Conclusion's keep verdict and start sentence (C49 (1), C51 (3); C55 (3) draft), and the R-POP clause (C44).
- The Recipe rule (C46 (5)).
- In U33:
  - the R1–R5 wording (C51 (5));
  - the led/trailed gloss (C46 (2));
  - the reachability sentence (C46 (3));
  - the S-I pointer (C54 (4)).
- Table 3's content:
  - the categories (PREREG_v4 §5);
  - the kept columns (C49 (1), C51 (4), C53);
  - the √ column and the N0 row (PREREG_v6 6 (a) and (b));
  - R1 and R4 told apart by the code (C45).
- The Limitations:
  - the 6 (e) sentence;
  - C46 (7)'s cell description;
  - the C51 (1) and 6 (e) timing statement.
- The G3a separation, wherever G3a and the rare-label utility both appear (PREREG_v4 §7).

**The key tension.** The registered sentences print three times (abstract, Introduction, Conclusion). That repetition is mandated, and it is also the reviewers' repetition complaint (X_R1, X_R4, A_R3 W4). Cutting it needs a filed deviation, not an edit.

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/oss-d13/publications/ecir/main.tex (full)
- C:/dev/oss-d13/publications/ecir/fx_text.tex (full)
- C:/dev/capsel_run_2026-09-24/d13_2026-09-25/main_v6same.pdf (pp. 1-13, text and block geometry via pdftotext/PyMuPDF)
- C:/dev/oss-d13/publications/ecir/supplement.tex (section and paragraph heads; lines 385, 816)
- C:/dev/oss-d13/publications/ecir/supplement_extra.tex (paragraph heads; lines 63 (via supplement.tex:385), 278-284)
- C:/dev/oss-d13/publications/shared/figures/numbers.tex (lines 2452-2623, count macros only)
- C:/dev/oss-d13/publications/shared/make_tables.py (lines 3062-3074)
- C:/dev/oss-d13/publications/shared/figures/fig1a_decomposition_ecir.png
- C:/dev/capsel_run_2026-09-24/d13_2026-09-25/mocks/v6_same/fig_factorial_verdicts_ecir.png
- C:/dev/capsel_run_2026-09-24/briefing_2026-09-26/units_1.json .. units_4.json (all 47 units, extracted), overview.json, figures.json
- C:/dev/capsel_run_2026-09-24/panel_2026-09-25/rubric.md, X_R1.md, X_R4.md, XY_compare.md, consistency_audit.md
- C:/dev/capsel_run_2026-09-24/panel2_2026-09-25/SUMMARY.md, A_R1.md, A_R3.md; A_R2.md and D_R1.md (weaknesses and misreadings sections)
- C:/dev/capsel_run_2026-09-24/panel3_2026-09-25/intended_outline.md (full); outline_R1.md, outline_R2.md, outline_R3.md (sections (a)-(d))
- C:/dev/capsel_run_2026-09-24/panel4_2026-09-25/SUMMARY.md, I_R1.md, I_R2.md, I_R3.md; B_compare.md (grep for Fig. 1/matrix)
- C:/dev/capsel_run_2026-09-24/abstract_2026-09-25/r5_summary.md, r6_summary.md, t2_summary.md
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_briefing/FABLE_BRIEF.md (full)
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_table3/REPORT.md, adversarial_v1.md, blind_KEY.txt, blind_reader_prompt.md, blind_r1_answer.txt and blind_r2_answer.txt (confusions and findings sections)
- C:/dev/odds-shift-slippage/docs/audits/2026-09-21_assessment_and_prepared_revision.md (lines 60-100, 155-170, 236-246)
- C:/dev/odds-shift-slippage/prereg/deviations.md (rows C41, C44, C45-C54, C56)
- C:/dev/odds-shift-slippage/prereg/PREREG_v6_factorial.md (sections 6-7), PREREG_v4_factorial.md (sections 6-7), PREREG_v2_capsel.md (sections 7, 10-12), PREREG_v3_rpop.md (sections 7-8)
- C:/dev/capsel_run_2026-09-24/C55_draft.md

## Sources NOT read
- C:/dev/capsel_run_2026-09-24/d13_2026-09-25/main_v6diff.pdf, supp_v6same.pdf, supp_v6diff.pdf: NOT ACCESSED (v6_same used as the single measured mock; v6_diff line counts taken from REPORT.md).
- C:/dev/oss-d13/publications/ecir/main.pdf (placeholder build): NOT ACCESSED.
- panel2_2026-09-25/PQ1_compare.md, PQ2_compare.md, consistency_audit_d11.md; panel4 A1/A2/C_compare.md (only SUMMARY lines): NOT ACCESSED.
- abstract_2026-09-25 individual reader files and packets, factcheck*.md: NOT ACCESSED (summaries only).
- displays_2026-09-25/ecir_display_survey.md, v6_check/report.md, v7_check/report.md, inventory_2026-09-25 (RECONCILED.md, refutation_claude.md): NOT ACCESSED (used only through FABLE_BRIEF §8-§11).
- PREREG_v1.md, PREREG_v5_factorial.md, PREREG_v3 ADDENDUM: NOT ACCESSED beyond grep hits.
- The full bodies of supplement.tex / supplement_extra.tex: skimmed by paragraph heads only.

## Forbidden areas
- No FORBIDDEN path was opened, listed, grepped or previewed: nothing under fx_results/, fx_logs/, fx_display_real_partial/, G:/…/transfer/eb_results/factorial/, or msc-thesis/experiments/*factorial*.
- Near-miss: one `ls` of the capsel_run_2026-09-24 root, piped through `head -80`. It stopped at `fill_dryrun.log`, so no fx_* entry name was even printed.
- Scratch files were written to the session scratchpad (<home>/AppData/Local/Temp/claude/…/scratchpad): a unit summary, the pdftotext output and a word-count script. They were extracted only from allowed sources, and no project file was touched. This was done before this folder was created (plan mode was active at the start); it strays from COMMON_RULES §1's single-folder rule only by temporary scratch files.

## Confidence
High for the structure, the registration mapping and the unit ledger (each is checked against main.tex lines and the deviation text). Medium for the line estimates (one mock; float moves not rebuilt) and for the consolidated reviewer counts (the panels reviewed drafts 8 to 13, not draft 13 alone).

## Biggest concern
No redistribution of draft 13's material can remove its two top reject reasons. The start thesis rests on one Instacart cell, and start is confounded with weight on 6 of 7 settings. Both are evidence problems. Nine of nine independent reviews stayed at −1 through every presentation change: panels 2 and 4, plus the Table 3 pair.

Draft 13's own structure amplifies these two reasons. The registered start sentence is repeated in the abstract, the Introduction and the Conclusion, and C46 (4), C51 (3), C54 (3) and PREREG_v6 6 (c) lock that repetition. The scope caveat sits after the result and in the Limitations.

Any Stage 1 architecture that makes "the start" the headline will enlarge the most damaging objection unless the free text carries the scope first.

Separately, draft 13's page fit and its conformance to the registrations both depend on C55. C55 is still unfiled, yet the body already cites it. It must be filed, with the adversarial_v1 §3 fixes, before any Santander, bookmarks or Instacart result is opened. Otherwise Section 6 must re-grow by about 18 lines, and it would not fit.
