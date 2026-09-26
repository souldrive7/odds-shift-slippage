# W3-17 Direct Comparator: draft 13 against the three Wave 2 architectures

Agent W3-17 (Stage 1, Wave 3), written 2026-09-26. **Not blind**: the four candidates are compared by name.
**Header: no sealed content was exposed while this report was prepared. No incident file was written.** The Wave 3 reviewer folders (`w3_16A_reviewer`, `w3_16B_reviewer`) and `packs/w3_blind/` (the blind key) were not opened.

Abbreviations (all under `C:/dev/capsel_run_2026-09-24/fable_stage1/` unless absolute):
- **D13** = draft 13 (`C:/dev/oss-d13/publications/ecir/main.tex`, cited `main.tex:n`); **PD13** = `packs/P_draft13.md` (draft 13 as an outline).
- **W13** = Phenomenon-first (`agents/w2_13_phenomenon/P.md`; notes **W13N**). **W14** = Diagnostic-method-first (`agents/w2_14_diagnostic/P.md`; **W14N**). **W15** = Mechanism-first (`agents/w2_15_mechanism/P.md`; **W15N**).
- **AUD** = `agents/w1_05_draft_audit/AUDIT.md`; **CLM** = `agents/w1_06_claim_evidence/CLAIMS.md`; **EP** = `packs/EVIDENCE_PACK.md`; **AN** = `agents/w0_04_prereg/ANCHORS.md` (only the rows named below, read to settle divergences); **REPO** = the main development checkout under `C:/dev` (its name contains the forbidden package term).
- Scenarios: S-A weighted arm leads from the weighted prior on several settings; S-B within the margin from the weighted prior, twin leads from the default start; S-C mixed or draw-dependent; S-D twin leads everywhere from both starts; S-E N0 ties or beats W0 on Instacart. Nothing below predicts a sealed result.

## 0. Bottom line

1. **The three new outlines agree on much more than they differ.** They share an 18-item core (section 3.1): score-level slippage, Fig. 1 "promise vs delivery" on p. 2, a diagnostic Table 1 plus a numeric category Table 2, the ledger and the per-draw forest moved to the supplement, the registered start sentence accompanied rather than moved, the unused registered evidence printed, and four floats instead of six. **That core is what removes draft 13's amplifiers.** Which story leads is a second-order choice.
2. **No architecture removes the two evidence-level reject reasons.** These are the one Instacart cell (RR1, AUD:277-301) and the start/weight confound on 6 of 7 settings (RR2, AUD:303-319). All three new outlines de-amplify them by stating the scope first. W14 does it everywhere except the abstract, and the abstract is what bidders read (EP:109).
3. **Ranking: W13 > W15 > W14 > D13 as it stands.** The best plan is a hybrid, "H" (section 6): the W13 spine plus seven named parts of W15 and four of W14.
4. **The registered keep rule defaults to the twin by construction.** R3 keeps the twin, and R3 is rarely reachable on the four benchmarks (C46 (3); CLM:807, :900). A "twin kept" verdict is therefore the structural default, not a surprise. The safest architecture is the one whose central value does not need the verdict to favour the weight. That is the phenomenon-first spine.
5. **Feasibility is bound by the shared pre-opening load, not by the architecture.** Every candidate, draft 13 included, needs C57, C58, C55, C59 (or restoration) and six to eight code items before any sealed file is opened. No candidate is infeasible if its optional items are dropped at a fixed cutoff. Those items are the title change, the C55 (6) diagnostic and the Discussion-variant selector code (section 5).
6. **Defects to carry into Stage 2 whichever candidate wins** (section 3.3):
   - W13 omits the "co-primary after the values were seen" disclosure.
   - W14's abstract has no one-cell scope clause.
   - W14 files no clause for moving the Recipe out of Section 6.
   - The three page budgets use different layout overheads, differing by about 20 lines.
   - The calibration-interaction range is unreconciled.
   - The false-clause fix for the budget sentence's "none H" form is listed only by W15.

## 1. Side-by-side table

| Row | D13 (current) | W13 Phenomenon-first | W14 Diagnostic-method-first | W15 Mechanism-first |
|---|---|---|---|---|
| **RQ** | Does a per-label class weight pay once start rule and step budget are taken into account, against a twin tuned and calibrated the same way? A verdict question (PD13:4). | When does a positive-class weight fail to deliver ln w_j? What does the resulting slippage do to the merged list? Should a weighted configuration be kept? Split into RQ1-RQ3 plus the practical question (W13:9-11). | How can a practitioner check, per configuration, whether the weight delivered ln w_j, whether that was feasible, what it costs and whether to keep it? A method question; RQ1-RQ4 map onto the audit's stages (W14:6, :53). | The policy RQ nearly verbatim: when and why does a per-label weight fail to deliver ln w_j, and should a configuration be kept? (W15:11; EP:10). |
| **Central claim** | The textbook inverse is a promise a finite booster keeps only as far as its start and budget allow, so whether a weight pays is decided per configuration against a matched twin under a registered rule (PD13:7). | The realized shift need not equal ln w_j. From the default start the shift falls short under a cap, and without a cap a sixth to a fifth of scores sit at 1.0; from the weighted prior most of it is realized (single runs). The start sets slippage and the budget bounds it. Its sign does not fix its ranking consequence. The keep decision is taken per configuration by the registered audit. Tiers are stated inline; the longest claim of the three (W13:15). | A five-step matched-twin audit finds where the weight does not deliver and returns a keep-or-drop verdict. The remedies it evaluates each close part of the gap, none both utilities, and none is universal (W14:9). | A booster moves at most Tηc from a start the API fixes. So slippage is guaranteed wherever ln w_j > 2Tηc, and is observed as a shortfall or an overshoot. The keep decision comes from a registered audit in which start and weight move together except on the Instacart cell. **The confound sits inside the central claim** (W15:15). |
| **Contributions** | (1) The instrument: metric-level slippage (Def. 1, Fig. 1, Table 1). (2) Theorem 1 (Fig. 2). (3) The registered decision (Table 3, Fig. 3) (PD13:10-12). | (1) Score-level slippage with identities (Def. 1, Fig. 1). (2) The step-budget feasibility bound, Theorem 1 (Fig. 2, Table 1). (3) The registered matched-twin audit (Table 1's registered columns, Table 2) (W13:19-21). | (1) The five-step audit (Section 2, Fig. 1, Eq. (2)). (2) Proposition 2 plus Corollary 1 (Fig. 2). (3) The audit demonstrated and run under registration (Tables 1, 2) (W14:12-14). | (1) The instrument: Def. 1 and identities (Fig. 1, Table 1). (2) Proposition 2 with Lemma 1 and Corollary 1 (Fig. 2). (3) The registered audit laid out along start and budget, with the Instacart cell marked (Table 2) (W15:19-21). |
| **Title** | "Does a Class Weight Pay? A Matched-Twin Audit of Start Rule and Step Budget in Boosted One-vs-Rest Top-K Ranking" (main.tex:63). The EasyChair record differs ("Class Weights, Start Rule, and Textbook Inverse"; AN AB-09). | "Class-Weight Slippage: The Shift a Class Weight Promises and the Shift a Boosted Top-K Ranker Delivers". Fallback: the current title (W13:25, :302). | The current title (W14:17). | The current title (W15:25). |
| **What leads on pp. 1-2** | Abstract: the start and budget thesis, the API start rule, the design and the registered tail (main.tex:71). Intro para. 3 carries the unregistered "depends on where the booster starts" (CLM a1). Para. 4 carries the registered budget and start sentences with no scope first (main.tex:84). No display before p. 5. About 8 blank lines at the foot of p. 2 (AUD:46). | Phenomenon abstract. Promise, then slippage, then a **worked label**: the rarest Santander label has ln w_j = 15.9 nat against a reach of 12 at c = 2, so a shortfall of at least 3.9 nat is certain from metadata (W13:70). Then the Caplin contrast (W13:71), the scope sentence and the registered sentences (W13:73). Fig. 1 at the top of p. 2. | Audit abstract. IR hook (result merging) (W14:51); the gap against Caplin et al. (W14:52); the audit in five steps and RQ1-RQ4 (W14:53); opened answers, including PREREG_v2 R1/R3 (W14:54); scope, then the registered sentences (W14:55). Step-tagged Fig. 1 at the top of p. 2. | Mechanism abstract: population shift, step budget, and the API start "ln w_j below the best constant" (W15:51). Intro P1.2 gives the mechanism in words, including LightGBM's API (W15:64); then RQ answers, scope and the registered sentences (W15:65). Fig. 1 at the top of p. 2. Prop. 2 is stated at about p. 3, l. 41 (W15:187). |
| **Fig. 1** | Uncapped Santander metric-decomposition bars, p. 5, 17.6 lines (AUD:81). Praised by the latest panels (AUD:502), but 43 of 150 read-twice reports concern its labels (AUD:486). | Design C ("promise vs delivery"): (a) c = 2 realized shift vs ln w_j, with the 1:1 line, the 2Tηc bound and the annotated rarest label; (b) uncapped share of scores at 1.0; (c) raw MAP@7 after the inverse. 20 lines. Gate: the blind paired test. Fallback: the existing per-label realized-share figure at c = 2 (W13:192, :304). | Design C, tagged with audit steps 2-4; 19 lines. Fallback: design D, the dot ladder relabelled "ranking consequence" (W14:148, :154). | Design C; 18 lines. Fallback: design D (W15:172, :296). |
| **Main table(s)** | Table 1: start × cap, W vs W0, metric and logit rows under one sign rule (13.3 lines). Table 2: registration ledger (13.8). Table 3: word-coded verdict matrix (20.0) (AUD:79-86). | Table 1 (Section 5): the diagnostic table (diagnosis, consequence, registered draws), with a repeat-purchase row. Table 2 (Section 6): the numeric category table, with marks, (k), sign-specific R5 marks and a "W0 vs N0" row (W13:194-195). | Table 1 (Section 3): the diagnostic table, its column groups named by audit step. Table 2 (Section 6): the numeric category table (W14:149-151). | Table 1 (Section 3): the diagnostic table, whose caption states that the uncapped twin trails the capped twins. Table 2 (Section 6): the numeric category table (W15:173-175). |
| **Floats: count, lines** | 6 floats, about 96 lines as measured (AUD:88); 105.8 on FIGURES' count (EP:117). | 4 floats, 73 lines (20+17+17+19) (W13:224). | 4 floats, 74 lines (19+17+17+21) (W14:174). | 4 floats, 73 lines (18+17+17+21) (W15:44). |
| **Section order** | 1 Intro. 2 Identity and measurement. 3 Default start (Fig. 1, Table 1). 4 Inverse and Theorem 1 (Fig. 2). 5 Post-hoc maps (ledger). 6 Registered decision (Table 3, Fig. 3, Recipe). 7 Related Work. 8 Limitations. 9 Conclusion (PD13:18-26). | 1 Intro (Fig. 1). 2 Slippage and its measurement. 3 RQ1: existence. 4 RQ2: start and budget (Theorem 1, Fig. 2). 5 RQ3: ranking consequences and the calibration check (Table 1). 6 The registered audit (Table 2). 7 Discussion (Recipe). 8 Related Work. 9 Limitations. 10 Conclusion (W13:32-44). | 1 Intro (Fig. 1). 2 The Matched-Twin Audit (Def. 1, Prop. 2/Cor. 1, the five steps, protocol, data). 3 RQ1 (Table 1). 4 RQ2: feasibility (Fig. 2). 5 RQ3: remedies. 6 RQ4: the registered audit (Table 2). 7 Discussion (Recipe). 8 Related Work. 9 Limitations and Registration. 10 Conclusion (W14:29-41). | 1 Intro (Fig. 1). 2 The mechanism (Def. 1, Lemma 1/Prop. 2/Cor. 1, predictions P1-P5 and non-predictions N1-N3). 3 RQ1 (data and protocol, Table 1, Fig. 2). 4 RQ2: what slippage does to the list. 5 RQ3: audit design and rule. 6 Results of the audit (Table 2). 7 Discussion (Recipe). 8 Related Work. 9 Limitations. 10 Conclusion (W15:30-42). |
| **Results/Discussion split** | None. Interpretation is interleaved through Sections 3-6, and the Recipe sits in Section 6 (AUD:92-105). | Sections 3-6 carry results only; Section 7 carries no new number. The audit is read through five pre-written variants (V-A to V-E), selected mechanically and fixed in a dated note before opening (W13:3, :135, :228-238). | Sections 3-6 carry results; Section 7 is interpretation only, with P7.2 a conditional reading (W14:93-95). | Sections 3-5 carry results and design; Section 6 carries registered results only; Section 7 has scenario branches S-A to S-E with no numbers (W15:111, :119-125). |
| **Registered start sentence: where, and how accompanied** | Abstract (:71), Intro (:84) and Conclusion (:276). The Conclusion copy is the paper's last word. The scope caveat comes only after the result (:251) and in the Limitations (:267) (AUD:23-24). **Not accompanied.** | Abstract tail, after an opening whose last sentence states the one-cell same-start scope (W13:56-62). Intro P1.5, after a free scope sentence (W13:73). Conclusion P10.2, after "Only on the Instacart cell does a twin also start at the weighted prior...", followed by a practice sentence, so it is never the last word (W13:162-165). Limitations: L-01 plus the K7 accompaniment (W13:153). | Abstract tail, after F4. The only accompaniment is F2's boundary reading ("bounds it by the booster's start and step budget"); **no one-cell scope in the abstract** (W14:21, :25). Intro P1.5, after a scope sentence (W14:55). Conclusion P10.2, after "At scale, where every weight came with its start:", in the order budget, start, utilities, keep verdict; the keep verdict is the last registered word (W14:112). This order is to be checked against AN:113 ("follows AB-04 in the Conclusion"). Limitations: L-01 plus K7 (W14:106). | Abstract tail, after the last free sentence "... one Instacart cell, the only one with a same-start twin" (W15:51). Intro P1.3, after a scope sentence (W15:65). Section 5, P5.3: the confound is stated before any result (W15:106). Conclusion: a free lead, then AB-04, then IN-02, then P10.3 "Here the start is a boundary condition of the configuration, not a cause separated from the weight." (W15:141-142). Limitations: L-01 plus K7 (W15:134). |
| **Where the confound is first stated** | p. 10 (:251), after Table 3 and Fig. 3; again in the Limitations (:267) (AUD:24, :307). | p. 1 (abstract), then p. 2 (P1.5) (W13:56, :73). | p. 2 (P1.5; N0 is also scoped in P2.1) (W14:55, :60). Not in the abstract. | p. 1 (abstract and central claim), p. 2 (P1.3) and p. 8 (P5.3) (W15:51, :65, :106). |
| **Instacart repeat-purchase baseline (0.303)** | Only in Section 5 (:197), at the end of a fallback paragraph (AUD:161; CLM CA-50). | A reference row in Table 1 plus its caption lead; the P5.4 text; the P9.1 Limitations (W13:116, :153, :194). | The Intro's P1.7 names Table 1's row (p. 2); then P3.4 in Section 3, Table 1's last row, and P9.1 (W14:57, :72, :106, :149). | A reference row in Table 1; the P9.1 Limitations; an optional fill in Section 7 (W15:128, :134, :173). |
| **Abstract free words** | About 124 (my count of main.tex:71 without the `\Fx` macros; AUD:59 counts 126). | 133 / 105 / 82, three pre-written lengths with a rule fixed before opening (W13:56-58). | 125, cut in four steps to 106, 95, 81 and 76 (W14:23-24). | 129 / 79 (W15:50-53). |
| **Page budget and reserve (claimed)** | Measured: 10.2 free lines on v6_same; 8.2-22.1 on the seven standard mocks; 2.2 free lines or a spill on the full-layout mocks (AUD:44-45, :540-544). | Nominal end p. 12, l. 3; worst case p. 12, l. 23. Outcome reserve 20 lines, plus 20 free. Overhead assumed: 38 lines (W13:220-224). | End p. 12, l. 25, after 60 lines of spacing and page-break loss; reserve 22 lines against a measured swing of about 20 (W14:171-175). If C55 is not filed, Fig. 2 goes to the supplement (W14:176). | Typical end p. 12, ll. 6-15; worst case about l. 40. Reserves 22 + 12 + 7. Includes 29 lines of optional fills, cut in a fixed order (W15:196-200). |
| **Page budget, normalized (my estimate; section 2.5)** | 475 content lines + about 79 overhead = 554, i.e. 10 free (matches the measurement). | 457 content lines, about 33 free typical, about 13 free in the worst case. | 457 content lines, the same as W13: about 33 free typical, about 11 worst. | 471 content lines with the fills (about 19 free typical; worst case spills by about 3 unless the first fill is cut); 442 without them. |
| **C55 / C58 / C59 clauses** | C55 as drafted, with the adversarial fixes (word matrix, W/W0/N marks, C46 (2) codes, Conclusion through C55 (3)). Then C57, C58 (K1-K24), and C59 or restoration of V2-02/03 and the Recipe items (PD13:121-124; EP:57, :61). | **C55:** (1a)-(1g) numeric table; (2) enumerations to S8; (3) drops CO-02 from the Conclusion and moves utilities to Section 6; (4); (5) S-J; (6, optional) score-level diagnostic; (7) Recipe to Section 7; a timing clause. **C58:** K1-K24 plus K25 (terminology) and K26 (XGBoost intercept). **C59:** (a) moves V2-02/03/06/07 verbatim to S8 (post-result); (b) restores the Recipe items; (c) maps T-04 to Section 5; (d) V1-01; (e) amends C44; (h) records the V2-08 removal (W13:250-298). | **C55:** (1) numeric table, per-draw plots to the supplement; (2); (3) the Conclusion prints all four sentences, as C51 (3) already requires (**no CO-02 supersession**); utilities leave the Intro; (4); (5); (6) naming map (Theorem 1 becomes Prop. 2/Cor. 1); (7) no rule change; **no clause for the Recipe move**. **C58:** K1-K24. **C59:** restores V2-03's decision sentence in Section 6 and the Recipe items; maps T-04 to Section 5; moves V2-02, V2-03's body form, V2-06 and V2-07 to S8; records V2-08; amends C44 for Section 4 (W14:198-202). | **C55:** (1a)-(1g); (2); (3) drops CO-02; (4); (5); (6, optional); (7) structure map (Sections 3, 4 and 6 keep their numbers; categories defined in Section 5; Recipe in Section 7; Theorem 1 (a)/(b)/(c) becomes Lemma 1/Prop. 2/Cor. 1; "Figure 3" becomes the supplement figure); (8) C46 (6) code or a non-delivery record; the K20 timing clause; **the "none H" form fix**. **C58:** K1-K24. **C59:** (a) **restores V2-02/03 verbatim in the body**; (b) Recipe; (c) V2-06 in the Conclusion; (d) V2-07 to the supplement; (e) V2-08's Conclusion clause to S8; (f) T-04 in Section 4; (g) C44 amended for Section 4; (h) V1-01 (W15:287-291). |
| **New code before opening** | Common core (all four candidates; EP:60-61, AN): the Instacart W merge (make_factorial_display.py:172-176), the placeholder gate, the empty-S8 gate, the Conclusion 6 (d) slot, the abstract-length gate, the C46 (6) AUC diagnostic, the S-J writer. Draft 13 adds the word-matrix writer with W/W0/N marks and codes. | Core, plus: numeric table writer (per-cell (k), sign-specific R5), **three-tier abstract gate**, **Discussion-variant selector**, banned-word gate for hand-written text, optional C55 (6) code (W13:298). | Core, plus: numeric table writer, the abstract shortening chain, an optional score-level diagnostic (W14:198, :264). | Core, plus: table writer with asserts, two-length abstract gate, banned-word check extended to hand-written text, optional C55 (6) (W15:292). |
| **To the supplement** | S8 enumerations, S-F to S-I, S-P, S9 proofs. The ledger (Table 2) and Fig. 3 stay in the body. | S8, S-P (the ledger), S-F to S-J, per-draw forests (MAP and rare), per-label strips, an XGBoost mirror of Fig. 1, the Instacart R-POP probe, G3a, normalization, S9. The proof of (b) is also in the body (W13:46). | S-P, S8, S-D, the PREREG_v2 per-draw figure, the factorial per-draw figures, S-F to S-J, S-R, the XGBoost mirror, strips, the audit schematic, the naming map. **Normalization stays in the body** (W14:83, :152). | S-P, forests, S-F to S-J, S8, the PREREG_v2 figure, strips, the XGBoost mirror, Santander same-start values, S9, MLP detail, G3a (W15:176). |

## 2. Gains and losses relative to draft 13

### 2.1 W13 Phenomenon-first

**Evidence used (newly in the body):**
- the PREREG_v2 secondaries (interaction; the raw twin beats the calibrated W in 30 of 30 cells);
- per-draw capped signs (25 of 25), with the Instacart c = 5 flip;
- the cap asymmetry and W0's cap invariance;
- the rare-recall gap at T = 300/600, counted in positives;
- the test-split direction of the start control;
- G1a;
- V1-01's fixed wording (W13:98, :116-117, :125, :155).

The evidence W13 leaves out:
- **the rare-label "co-primary after the values were seen" disclosure**, which draft 13 prints (:253, CLM CA-60; PREREG_v4 0 (ii) per AUD:172). A grep of W13 finds no "co-primary".
- normalization 0.521, moved to the supplement.

**Reject reasons:**
- *Removed or reduced:*
  - RR3 (the framing judged against its own controls), by printing the controls beside the claims;
  - RR6 (sign convention and twins), with one score-level sign and three named twins;
  - RR7 (ledger);
  - RR11 (float32 censoring stated);
  - RR12 (most inconsistencies);
  - the amplification of RR1/RR2 (scope first everywhere, including the abstract);
  - draft 13's "last word" problem.
- *Kept:*
  - RR1/RR2 as evidence;
  - RR5 (scale);
  - RR10 (no competitor).
- *Created:*
  - a **tier inversion** as the first impression: the protagonist is T3 (W13N:50);
  - "two papers stapled": the abstract opens on the phenomenon, while its registered tail reports the audit (W13:246);
  - a title-change risk, if taken.

**Registration risk: medium.**
- No theorem rename is needed, since registered texts cite Theorem 1 (b), (c) (W13N:20).
- The largest C55: CO-02 dropped, the Recipe moved, a timing clause.
- C59 (a) moves the already-opened PREREG_v2 sentences to S8 *after* their results. The anchors allow this "under a post-result deviation" (AN V2-02, V2-03), but it is the weaker of the two options (section 3.2, item 7).

**Page risk: low to medium.** The claimed reserve is the largest, but it assumes 38 lines of overhead; normalized, the worst case still leaves about 13 lines.

**Reader-reception risk:**
- A new p. 2 Fig. 1, where two earlier replacements lost readers 4 of 6 (FIGURES.md:29-30).
- Its fallback is a weaker figure (W13:304).
- If the title changes, the bidding title carries the preprint-identifying terms (W13:309).
- Positive: its page-2 worked example is metadata arithmetic, so it needs no result and no code to explain.

### 2.2 W14 Diagnostic-method-first

**Evidence used:** the same unused evidence as W13, plus normalization in the body as an "audited remedy" (W14:83) and rare recall counted in positives (W14:88). It keeps the co-primary disclosure (W14:88).

**Reject reasons:**
- *Removed or reduced:* RR3, RR6 (partly), RR7, RR11 and RR12, as in W13. RR10 is reframed: "the matched twin is the right comparator for a keep decision".
- *Kept:*
  - RR1/RR2 remain amplified in the abstract, which has no scope clause (W14:21, :25);
  - RR6 front-loading: Section 2 is 70 lines of definitions and procedure, against draft 13's 59, which AUD:75 already criticised.
- *Created:*
  - "**elementary and unvalidated method**": the factorial validates only step 5 (W14:191, W14N:66);
  - under S-B and S-D the method looks unnecessary;
  - duplication between the five steps and the Recipe, about 10 lines (W14:194).

**Registration risk: low to medium.**
- One supersession fewer than W13 and W15, because CO-02 is kept.
- But two points need a check. First, it files no clause for moving the Recipe; AN:126 notes that the v7_check C55 wording names "its Recipe" as printed in Section 6. Second, its Conclusion order puts the start sentence before the keep verdict (AN:113).
- It needs the theorem-name map.

**Page risk: medium.** It has the thinnest *stated* reserve (22 lines against a swing of about 20), but mostly because its calibration is the most conservative. Its content equals W13's (section 2.5).

**Reader-reception risk:**
- Its practitioner framing matches what reviewers already take away: the Recipe had the highest significance score, S 4 (AUD:173, :227-231).
- But the "elementary" objection lands on the headline itself.
- The Fig. 1 test risk is as in W13; the fallback is design D, a metric-level display in a paper that defines slippage at score level.

### 2.3 W15 Mechanism-first

**Evidence used:** the same, with G1a and the fallback 0.465 as optional fills (W15:100). It adds the Santander same-start values to the supplement. It keeps the co-primary disclosure (W15:115, :136).

**Reject reasons:**
- *Removed or reduced:*
  - RR1/RR2 amplification: it states the confound earliest and most often, including in the central claim and in P5.3;
  - RR3, RR6, RR7, RR11 and RR12;
  - the "built-in confirmation" trap, by labelling P1-P5 as guaranteed, BUILT-IN or heuristic and listing what the bound does not predict (N1-N3) (W15:76-82).
- *Kept:* RR5 and RR10.
- *Amplified:* RR9, the elementary theory. The bound is the p. 3 headline, and the abstract carries the LightGBM API detail, which invites the "API note" summary (AUD:230; W15:219).
- *Created:* the registered primary result arrives on pp. 8-9, latest of all.

**Registration risk: lowest for the opened registrations.**
- It restores V2-02/V2-03/V2-06 verbatim and records the earlier paraphrase, rather than moving them after the results (W15N:39).
- But it proposes changing a registered sentence form: the "none H" fix. That fix is architecture-independent (AN:254, :456) and must be decided by every candidate.

**Page risk: low.** It carries the most content, but its 29 lines of optional fills come with a fixed cut order (W15:200).

**Reader-reception risk:**
- The most exposed to the causal reading under S-A and S-C. "The start sets slippage's initial value", read beside the registered "therefore depends on where the booster starts", invites causation despite the accompaniments (W15N:84).
- The Fig. 1 test risk is as above; the fallback is design D.

### 2.4 Common to all three against draft 13

**Lost from the body:**
- the tested and praised decomposition Fig. 1, unless design C wins (AUD:502);
- the per-draw forest, which panel 4 praised (AUD:170);
- the in-body ledger, which reviewers credit as transparency (AUD:376).

**Gained:** about 29 lines (the ledger plus the forest), room to print the controls, and one sign convention.

**Unused by all three:**
- realized share at T = 300/600, which would need a computation on the S18 arrays (CLM:818);
- Santander N0, which is DO-NOT-SCORE;
- the MULAN w = r "no saturated cell" fact. W14 at most offers it as a T4 fill (W14:177).

**Reception, given the panel history.** Every independent blind review of drafts 11-13 scored overall -1, and rewrites raised clarity from 2 to 3 only in paired comparisons (AUD:18-21). Expect the architecture change to raise clarity. The evidence-level reasons do not move the overall unless the protagonist's tier moves (the C55 (6) diagnostic; W13N:50, W14N:142, W15N:135).

### 2.5 Method for the normalized page estimate (my own, to be replaced by a measured build)

Content = front matter + section text *excluding headings* + float lines.
- D13 measured: 34 + 345 + 96 = 475 (AUD:59-69). The observed end (10.2 free lines) implies about 71 lines of headings and spacing, plus 8 blank lines at the foot of p. 2.
- For 10 sections I add 2.5, giving about 74.

Content per candidate:
- W13: 34 + 350 + 73 = 457 (W13:224).
- W14: 34 + (374 - about 25 heading lines) + 74 = 457 (W14:160-171).
- W15: 34 + about 364 + 73 = 471. Here 364 = 416 / 1.07 minus about 25 heading lines, with the 29 fill lines included (W15:184-198).

Add the registered swing of about 20-22 lines for the worst case. Each outline's stated reserve therefore reflects its overhead assumption (W13 optimistic by about 11 lines, W15 by about 10, W14 conservative by about 11) more than its length.

## 3. Convergence and divergence

### 3.1 What all three new outlines agree on (the robust core)

1. **Score-level Definition 1**, s = (f^N + ln w_j) - f^W, positive meaning a shortfall. Draft 13's metric identity is kept as "predicted cost + ranking consequence". Float32 censoring is stated, with the share at 1.0 printed beside every summary (W13:86-87; W14:62; W15:72).
2. **Three twin roles, each named once:** same-configuration (slippage, bound), own-tuned (decision), same-start N0 (Instacart only) (W13:84; W14:60; W15:75).
3. **Fig. 1 = design C at the top of p. 2**, built from opened data, adopted only if it wins the pre-specified blind paired test (W13:192; W14:154; W15:296).
4. **Four floats of about 73-74 lines:** Fig. 1, the diagnostic Table 1 with a repeat-purchase row and registered-draw columns, Fig. 2 with the y <= 2x frontier and no "1 ± 0.1" claim, and the numeric category Table 2. Table 2 carries (k), sign-specific R5 marks, a "W0 vs N0" row, a median ln w_j column, and no bold, sd or colour.
5. **The ledger goes to S-P and the per-draw forest to the supplement**; V1-01's fixed wording prints in the Limitations.
6. **The registered start sentence is accompanied, not moved.** A free scope sentence comes before each print, and L-01 carries the K7 accompaniment (the N0 start handicap). Each architect rejected a move by deviation as self-serving after four benchmarks were opened (W13N:36; W14N:21, :50; W15N:33, :64).
7. **The C55 policy**: enumerations to S8; utilities in Section 6; the Intro keeps budget and start (EP:24).
8. **The optional C55 (6) score-level diagnostic of the factorial arms** is recommended by all three, if its code and synthetic tests land before opening. **The C46 (6) AUC diagnostic** is delivered (or recorded as not delivered).
9. **Numbering that keeps the registered referents**: "Section 3" (T-02) and "Section 6" (the audit); T-04 is remapped through C59; the Recipe moves to Section 7.
10. **Separate Discussion (no new number) and Limitations sections**; answer-bearing headings for the opened RQs, and a neutral heading for the registered one.
11. **Unused scored evidence printed:** the PREREG_v2 secondaries; per-draw capped signs with the Instacart c = 5 flip; the cap asymmetry and W0's cap invariance; the T = 300/600 rare gap; the test-split direction; W0's near-realization labelled as mostly inserted by the start.
12. **Late Related Work of 0.55-0.75 page**, with the Caplin contrast stated correctly (their network passes, and the inversion succeeds) and already given in the Intro.
13. **The XGBoost intercept wording**: exact only for w = n-/n+ in version 3.2.
14. **Corollary / Theorem 1 (c)** read as a prediction "for label pairs beyond the budget"; the 83% labelled as computed.
15. **The repeat-purchase baseline** in a Table 1 row plus the Limitations.
16. **An abstract with pre-written free openings and a word gate**; the registered tail untouched.
17. **C59 restorations** of Recipe items T-05, T-06, V2-04 and V2-05, and of T-04.
18. **No new training**; the MLP kept as one scoping clause.

### 3.2 Where they differ, and which choice the evidence favours

| # | Item | W13 | W14 | W15 | Which choice is favoured |
|---|---|---|---|---|---|
| 1 | What leads | The phenomenon, with a worked label | The audit procedure | The bound and the API start | **Phenomenon, on the evidence.** The policy makes slippage the protagonist and the bound "not a headline" (EP:10-13). The panels' retained positives are the measurement, the saturation and the calibrate-both warning. Their deflators are "API note" and "elementary bound" (AUD:230, :233-237, :386-400). W15 leads with both deflators, and W14 makes its own headline "elementary" (W14:191). The phenomenon is also the part that does not need a verdict favouring the weight (section 0, point 4). |
| 2 | Theorem naming | "Theorem 1", retitled | Prop. 2 + Cor. 1 | Lemma 1 / Prop. 2 / Cor. 1 | **Slight tilt to W15's demotion.** The theory ruling says (a) is a lemma and (c) a corollary (EP:72), and RR9 recurs in about eight reviews (AUD:393). The cost is one mapping clause in C55. W13's "no reader gain" (W13N X8) understates RR9. This is an author decision at zero page cost. |
| 3 | Section numbering | Sections 3 and 6 kept; T-04 to Section 5 | as W13 | Also keeps Section 4 (popularity, via C44); categories defined in Section 5 | **Taste.** All need two or three maps. S6-01's "where the categories are defined" permits Section 5 in W15 (AN S6-01). |
| 4 | Recipe move to Section 7 | C55 (7) clause | "none needed" | C55 (7) structure map | **Favour an explicit clause (W13/W15).** AN:126 notes that the drafted C55 wording (v7_check) names the Recipe as printed in Section 6. One line in C55 removes a checkable inconsistency. |
| 5 | Title | Phenomenon title | Keep T2 | Keep T2 | **Author decision; tilt to keeping T2** unless a blind title check is run. T2 was a decision already taken and won 6 of 6 (EP:30; AUD:133). The EasyChair record needs updating anyway (AN AB-09). The phenomenon title puts the preprint-identifying terms at bidding (W13:309). Against T2: it names "Start Rule", which feeds RR1 at bidding. |
| 6 | Related Work length | About 0.65 page | About 0.55 | 0.55, up to 0.75 with fill | **Longer, within the page budget.** The corpus minimum is 0.40 and the median 1.3; draft 13 has 0.28 (EP:111-112). Take W15's lineage list and cut to 0.55 first if space is needed. |
| 7 | PREREG_v2 section 12 sentences (opened) | Verbatim to S8 (C59 (a), post-result) | Restore the decision sentence; move the rest | **Restore V2-02, V2-03 (both forms) and V2-06 in the body** | **Favour W15.** The anchors allow "restore, or move verbatim to Supp under a post-result deviation" (AN V2-02, V2-03), and the case-sentence rule says "do not reword a sentence to fit the outcome". Restoring needs only a record of the earlier paraphrase and keeps the only completed repeated-draw start evidence in the body (AUD U36 KEEP). The cost is about +2 lines (W15N:39). |
| 8 | Conclusion budget + utilities (CO-02) | Dropped (C55 (3)) | **Kept (C51 (3) as filed)** | Dropped | **Author decision.** W14's choice avoids one post-benchmark supersession and places the start sentence between two other readings (W14N:52). The cost is 3-4 lines and more of the repetition reviewers dislike (AUD:595). The C55 policy the author already decided drops it (EP:24). |
| 9 | Scope clause in the abstract | Yes | **No** | Yes | **Favour W13/W15.** RR1/RR2 are amplified when the scope follows the result (AUD:22-24), and bidders read the abstract (EP:109). |
| 10 | Abstract lengths | 3 | A 4-step cut chain | 2 | **Two lengths (W15) or W13's S and M only.** Less code. W13's L opening carries numbers that C35 may bar (W13N:63). |
| 11 | Discussion reading | Pre-written variants fixed in a dated note; selector code | Conditional prose | Scenario branches in the outline | **Favour W13's dated note** (it removes post-hoc interpretive choice, which feeds RR7's forking-paths reading). The selector can be a written mapping applied by hand, not code. |
| 12 | Place of the theory | Section 4 (p. 5-6), with a 3-line proof of (b) in the body | Section 2 (p. 3-4) | Section 2 (p. 3) | **Favour later placement (W13) plus W15's predictions list.** It answers "proof off the page" without making the bound the headline. |
| 13 | Normalization 0.521 | Supplement | Body (as an audited remedy) | Absent | **Supplement.** It is dated, and the "best of three" was chosen after the results (AUD U43 CUT_CANDIDATE). |
| 14 | G1a | Body clause | Body clause | Optional fill | **One body clause** (CLM:1117). |
| 15 | Calibration interaction | "+0.0145 to +0.034" | "+0.0145 to +0.0339" | Direction only | **Direction only, or reconcile first.** The reports disagree: deployment only against both protocols (W13N:59; W14N:87; W15N:90). |
| 16 | Co-primary disclosure | **Missing** | Present | Present | **Must print.** Draft 13 prints it (CA-60 keep; PREREG_v4 0 (ii) via AUD:172). |
| 17 | "none H" false clause | Not listed | Not listed | Listed | **Architecture-independent**; the fix must be decided before opening in any candidate (AN:254, :456). |
| 18 | Where the confound is stated before the audit results | In P6.5, inside the result paragraph | In P6.4, after the table | **P5.3, in the design section** | **Favour W15's placement**: the confound is read before any registered fill. |

### 3.3 Defects to carry into Stage 2, whichever candidate wins

- **W13 omits the co-primary disclosure.** Restore it using W15's words (W15:115, :136).
- **W14's abstract prints the registered start sentence with no one-cell scope.** Add six to ten words to F4, or adopt W15's last free sentence.
- **W14's Conclusion order** (budget, start, utilities, keep verdict) needs checking against C51 (3) and AN:113 before C55 is worded. **W14 also claims no clause is needed for the Recipe move**; add one line.
- **The three budgets use overheads of 38, about 60 and about 42 lines** (plus headings), so their reserves are not comparable. Re-measure any adopted outline on the full-layout mocks (w0_leads_full, incomplete_full).
- **W15 brings "replication" back into the body twice** (V2-02, V2-06). This is registered wording for PREREG_v2's five draws, so it is not the single-run misuse, but it needs W15's S8 note that the factorial draws are never replications (W15:306).
- **W14 writes "registered check T3"** (W14:65), which clashes with evidence tier T3. W13's "RC-Tk" convention (W13:5, W13N:61) fixes this.
- **Every candidate must also carry:**
  - the fx_queue_aw.sh:51-52 decision (FABLE_NOTES N-04 N2);
  - the C54 (3) timing correction (N1);
  - the mirror allowlist fixes (EP:86).

## 4. Outcome robustness (central value; does the architecture still read honestly?)

**D13**
- S-A: "the start is the decisive configuration choice" (PD13:108). AB-02 prints three times, including as the last word, with the scope only on p. 10 → **partly honest**: the causal reading is invited (AUD:22-24).
- S-B: the default start's cost, with the twin as default (PD13:109). A title and thesis built on the start meet a start sentence in its no-lead form → **honest but mismatched** (RR3).
- S-C: per-configuration decision, "varied by setting" (PD13:110) → **honest**.
- S-D: the twin as the safe default; the mechanism sections are unchanged (PD13:111) → **honest**; the start thesis is left empty.
- S-E: the start story loses its only same-start support (PD13:112), while the unregistered thesis at main.tex:82 still says "depends on where the booster starts" → **does not read honestly without rewriting Section 1**.

**W13 Phenomenon-first**
- S-A: the phenomenon and bound are unchanged; the practical output is "start the weight at its weighted prior and audit it" (W13:232). Scope comes first at every AB-02 print → **honest**; a residual causal reading of AB-02 remains.
- S-B: "removing the start's part of slippage made the weight harmless, not useful" (W13:233) → **honest; its strongest fit**.
- S-C: the verdict moves with setting and draw, which is the reason for a per-configuration audit (W13:234) → **honest**.
- S-D: "a clean negative result for the textbook shortcut" (W13:235) → **honest**; the phenomenon still carries the paper.
- S-E: V-E is appended, and Instacart no longer separates weight from start; the phenomenon is unchanged (W13:236) → **honest**.

**W14 Diagnostic-method-first**
- S-A: the verdict is a property of the configuration, which is the audit's premise (W14:184) → **honest in the body**; the abstract lacks the scope clause.
- S-B: "do not ship this weight here"; the audit locates the default-start cost (W14:185) → **honest**, but the method's necessity looks weak when the verdict is uniform.
- S-C: "the strongest case for the method" (W14:186) → **honest; its strongest fit**.
- S-D: "a cheap negative test… significance is lowest here" (W14:187) → **honest but thin**.
- S-E: "the audit's step 4-5 design is what catches it" (W14:188) → **honest**.

**W15 Mechanism-first**
- S-A: Sections 2-4 are unchanged, a configuration can pay, and Recipe (3) becomes the default (W15:206). The mechanism narrative next to AB-02 invites a causal reading → **honest only because of P5.3 and P10.3** (W15N:84).
- S-B: the configuration without the default start's slippage costs no more than the margin and is still not kept (W15:207) → **honest**, with the "two papers" risk (W15:219).
- S-C: "the bound says where the promise can be kept, only the audit says whether keeping it pays" (W15:208) → **honest**.
- S-D: "slippage describes how the weight fails to shift scores, not whether the twin wins" (W15:209) → **honest**.
- S-E: "the Instacart lead … goes with the shared start" (W15:124, :211) → **honest**.

## 5. Feasibility by the 2026-10-02 first PDF and the 10-04 freeze

**The binding constraint.** Every pre-opening record must be filed before any Santander, bookmarks or Instacart result is opened (EP:61). Results are expected between 09-26 and 09-28 (W13N:50). Each day spent on pre-opening items shortens the fill, write and measure window before 10-02.

**Recommendation.** Set one gate, the end of 09-28:
- all records and code committed;
- the Fig. 1 blind paired test decided;
- C55 (6) filed only if its code and synthetic tests exist by then.

Otherwise drop the item and use its fallback.

| Pre-opening item | D13 | W13 | W14 | W15 |
|---|---|---|---|---|
| C57 withdrawal note | yes | yes | yes | yes |
| C58 K1-K24 + the C54 (3) timing correction | yes | yes, + K25 terminology, K26 intercept | yes (it needs a terminology note too) | yes, + K20 |
| C55 worded for the table form | word matrix | numeric, (1a)-(1g) | numeric | numeric, (1a)-(1g) |
| C55 section, Recipe and theorem maps | - | Recipe to Section 7 | theorem naming (**add** the Recipe clause) | full structure map |
| CO-02 supersession | via C55 (3) | yes | **no** | yes |
| C59 | restore or C59 | moves to S8 + restorations | mixed | **restorations** |
| "none H" form fix (decision) | needed | needed (not listed) | needed (not listed) | listed |
| fx_queue_aw.sh:51-52 decision | yes | yes | yes | yes |
| Common code core (6 items + S-J writer) | yes | yes | yes | yes |
| Category-table writer | matrix + marks | numeric | numeric | numeric + asserts |
| Abstract gate | single | three-tier | four-step chain | two-length |
| Discussion-variant note / selector | - | yes | - | - |
| Fig. 1 design C + blind paired test | - | yes | yes | yes |
| Table 1 / Fig. 2 builders from opened data (can follow the opening, but compete for the same days) | - | yes | yes | yes |
| Title check + EasyChair update | EasyChair only (AB-09) | + blind title check if the title changes | EasyChair only | EasyChair only |
| Optional C55 (6) diagnostic | - | optional | optional | optional |

**The least new writing and code.**
- **D13 needs the least**, but it fixes none of the amplifiers and spills on the full-layout mocks (AUD:540-544).
- **Among the new outlines, W15 needs the least new code.** It has two abstract lengths, no selector, and the fewest post-result moves. Its new prose is Section 2's prediction list and 0.75 page of Related Work.
- **W14 is close.** Its extra work is the five-step block, the abstract chain and the theorem map.
- **W13 as specified needs the most.** It adds three openings, the selector, the variants note, K25/K26 and, optionally, a title check.

**Feasibility.**
- No candidate is infeasible as a structure.
- **W13 in full** (title change + selector code + C55 (6)) is the most likely to miss the 09-28 gate. W13 without those three items is feasible.
- For **any** candidate, adding C55 (6) is feasible only if its code (realized share and the share at 1.0 per arm, draw and checkpoint, against the same-configuration twin that PREREG_v4 section 5 registers as the secondary comparison; REPO/prereg/PREREG_v4_factorial.md:73) and its synthetic tests are committed before opening, because the float32 censoring at 600-tree budgets must be handled (W14:264).

## 6. Ranking and the hybrid

**Ranking.**
1. **W13 Phenomenon-first.** Its central value does not depend on the verdict favouring the weight; it fits the twin-default rule; it follows the policy's protagonist; its p. 2 worked label uses the bound without making it the headline. It is the most honest under S-B and S-D. Weaknesses: the T3 tier of its protagonist, the title risk, the heaviest pre-opening extras, and the missing co-primary disclosure.
2. **W15 Mechanism-first.** It has the best registration hygiene (restoration, the structure map, the "none H" fix), the most explicit handling of the built-in consequences (P1-P5, N1-N3), the earliest confound, and the best page discipline. It ranks second because it leads with the two elements reviewers already discount ("elementary bound", "API note") and is the most exposed to the causal reading under S-A and S-C.
3. **W14 Diagnostic-method-first.** It keeps the title and matches reviewers' practical takeaway, and it is strongest under S-C. It ranks third because it makes the least novel element the headline, its abstract omits the scope, its Section 2 is the heaviest, and its value is thinnest under S-B and S-D.
4. **D13 as it stands** keeps both amplifiers, the metric-level sign conflict, six floats and the unfiled-C55 dependence. It remains the fallback if the redesign's gate is missed.

**The single best hybrid, "H"** (spine W13; net about +8 to +11 lines over W13, so tag about 15 lines as cut-first):

| Part | Taken from | Where it goes in H |
|---|---|---|
| Section order and headings; P1.1-P1.6 with the worked label; Section 2 (score-level Def. 1, three twins, identities, protocol, data); Sections 3 and 5; Fig. 1 with the annotated rarest label; Table 1 diagnostic; Table 2 numeric; Related Work at about 0.65 page; Limitations; P10.3 practice ending | W13 (W13:32-44, :65-165, :192-195) | spine |
| Abstract free text: W13's S opening (105 words) as the default, M as the fallback, L dropped (numbers; C35) | W13 (W13:57-58) | abstract |
| Discussion variants V-A to V-E and the budget readings, fixed in a dated note before opening, selected by a written mapping (code optional) | W13 (W13:228-238) | Section 7 |
| The predictions list: P1-P5 labelled guaranteed, BUILT-IN or heuristic, and N1-N3 (not predicted) | W15 (W15:76-82) | Section 4, replacing W13's P4.3-P4.4 |
| N3: "population theory predicts no calibrated difference, so the keep decision is empirical" | W15 (W15:104) | opening of Section 6 |
| The confound paragraph before any registered result | W15 (W15:106) | Section 6 design, ahead of P6.3; W13's P6.5 scope sentence becomes a back-reference |
| PREREG_v2 V2-02/V2-03 restored verbatim in Section 6; V2-06 in the Conclusion; C59 as restoration plus record | W15 (W15:113, :140, :291) | Section 6, Section 10 |
| Rare-label co-primary disclosure | W15 (W15:115, :136) | Section 6 and the Limitations |
| The "none H" form-fix decision; the C55 structure/mapping clause; the optional-fill cut order | W15 (W15:290, :200) | pre-opening records |
| Lemma 1 / Prop. 2 "step-budget feasibility bound" / Cor. 1, with the C55 mapping clause. **Author decision**; reversible to W13's "Theorem 1" at no page cost | W15 (W15:74) | Section 4 |
| The Introduction's out-of-scope sentence naming Table 1's repeat-purchase row, so the baseline appears on p. 2 | W14 (W14:57) | P1.6 |
| "Each remediation candidate is audited as one more configuration" | W14 (W14:64) | Section 7, P7.2 |
| Page budgeting with the measured draft-13 overhead (about 60-74 lines), not 38 | W14 (W14:156) | the budget rule |
| Conclusion keeping the budget and utilities sentences (no CO-02 supersession). **Author decision**; default is the decided C55 policy (drop) | W14 (W14:112) | Section 10, optional |
| Title: keep T2 unless the author runs W13's blind title check | W14/W15 (W13's own fallback) | title |

**What choosing H loses:**
- **From W14:** the audit as protagonist, which is the best reading under S-A and S-C. Only V-C keeps it. H also loses the numbered five-step block practitioners could lift; the three-step Recipe carries the procedure instead.
- **From W15:** the bound on p. 3. In H it comes on about p. 5, which weakens the mechanism-first reading for readers who stop early.
- **From D13:**
  - the tested, praised decomposition Fig. 1, unless design C wins;
  - the in-body per-draw forest and ledger;
  - continuity of the metric-level "slippage" with the public preprint and the earlier registered texts (a C58 terminology note is needed);
  - one section heading (10 sections against 9).
- **Under H, if C55 (6) is not filed,** the first impression rests on a T3 phenomenon. Say it plainly in the captions of Fig. 1 and Table 1.
- **If the title stays T2,** the bidding title still names "Start Rule", partly undoing the de-emphasis of the start.

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/EVIDENCE_PACK.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/P_draft13.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/FABLE_NOTES.md, OUTLINE_TEMPLATE.md, RUBRIC_OUTLINE.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_13_phenomenon/P.md and NOTES.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_14_diagnostic/P.md and NOTES.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_15_mechanism/P.md and NOTES.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_05_draft_audit/AUDIT.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_06_claim_evidence/CLAIMS.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_04_prereg/ANCHORS.md: rows AB-01 to S6-02 (lines 100-116), S6-12 (126), V2-02, V2-03, V2-08 (135-141), V1-01 (148), T-06 (161), L-01, L-02, CO-01 to CO-03 (166-170), G-03 (175), D9 (254), R22 (456), mapping lines 304, 394, 405, 422 (read to settle divergences)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_11_figures/FIGURES.md: lines 20-40 and grep hits for "lost/replacement" (lines 29-30, 233, 458-460, 553-554)
- C:/dev/oss-d13/publications/ecir/main.tex lines 63-73 (title and abstract; free-word count)
- REPO/prereg/PREREG_v4_factorial.md lines 40-80 (draws, selection, secondary same-configuration comparison)
- REPO/prereg/deviations.md rows C49 and C51 (grep for "Conclusion")

## Sources NOT read
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w3_16A_reviewer/ and w3_16B_reviewer/: NOT ACCESSED (task instruction; folder names were seen in one directory listing only).
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/w3_blind/ (the blind key) and packs/codex_ping/: NOT ACCESSED.
- The rest of ANCHORS.md, THEORY.md, STATS.md, NOVELTY.md, ECIR_CORPUS.md, REPRO.md, ASSETS.md, BASELINE.md, BOUNDARY.md: NOT ACCESSED beyond the digests in EVIDENCE_PACK and the rows listed above (not required by the task; the candidate outlines cite them by line).
- The draft-13 PDFs, mocks, mock figure images, briefing units, panel folders and the Table 3 prototypes: NOT ACCESSED (their findings reached me through AUDIT and CLAIMS).
- claims.json, anchors.json: NOT ACCESSED.

## Forbidden areas
None was opened, listed, grepped, previewed or hashed:
- `fx_results/`, `fx_logs/`, `fx_display_real_partial/`;
- the Drive `eb_results/factorial/` tree;
- any `msc-thesis/experiments/*factorial*` folder;
- any queue file;
- workstation A.

The four opened benchmark facts were not used. Near-misses: one `ls` of `fable_stage1/agents/` showed the w3_16A/B folder names (not opened). No script was run except `ls`, `wc`, `grep`, `sed`, `cut` on allowed files and `mkdir` for my own folder.

## Confidence
Medium. The comparison of registration handling, displays, scope placement and outcome forms is high: every cell cites the outline's own line, and the disputed points were checked against the anchor rows. The page estimates are low to medium: they are normalized arithmetic on the outlines' own counts, not a build. Reader reception of design C and of each lead is unknown until the blind tests run.

## Biggest concern
The choice among the three new architectures matters less than two things none of them controls. First, the evidence-level reject reasons (one Instacart cell; start confounded with weight on 6 of 7 settings) survive every layout. The panel record (every independent review of drafts 11-13 at -1; presentation moved only paired clarity) says the overall will not move unless the protagonist's tier moves. That needs the C55 (6) score-level diagnostic, filed and coded before opening. Second, every candidate, draft 13 included, carries a long pre-opening list: C57, C58, C55 worded for the new table, C59, the "none H" decision, six to eight code items, and the Fig. 1 blind test. That list competes for the two or three days before the sealed results can be opened. If the gate slips past about 09-28, the 10-02 PDF will be written with an untested Fig. 1, unmeasured page fit and hastily filled registered slots, which is how draft 13 accumulated its unrecorded paraphrases. I recommend fixing the gate and the fallbacks (design D or the current Fig. 1; no C55 (6); title T2) before choosing the architecture, so that the choice cannot delay the opening.
