# ADVERSARIAL.md: the reviewer who wants to reject (Stage 1, agent W3-18)

Agent W3-18 "Adversarial Reviewer". Written 2026-09-26. **Header: no sealed content was exposed while this report was prepared. No incident file was written.**

Inputs: `packs/EVIDENCE_PACK.md`; the four candidates `packs/P_draft13.md` (**D13**), `agents/w2_13_phenomenon/P.md` (**PHE**), `agents/w2_14_diagnostic/P.md` (**DIA**), `agents/w2_15_mechanism/P.md` (**MEC**); the audits `THEORY.md`, `CLAIMS.md`, `STATS.md`, `NOVELTY.md`, `ECIR_CORPUS.md` (all under `fable_stage1/agents/w1_*`); draft 13 source `C:/dev/oss-d13/publications/ecir/main.tex` (cited `main.tex:line`); for three verbatim checks, `agents/w0_04_prereg/ANCHORS.md` and `prereg/PREREG_v2_capsel.md:104-120`. Paths below are relative to `C:/dev/capsel_run_2026-09-24/fable_stage1/` unless absolute. Paragraph IDs are each candidate's own (`D13 P3.5`, `PHE P1.2`, `DIA P2.4`, `MEC P2.7`), with the outline file's line where useful (`PHE:154`).

Codes used in the tables:
- **Severity.** FATAL = alone enough for a strong reviewer to reject; MAJOR = pushes to reject in combination; MINOR = noted, does not move the score alone.
- **Fix.** **W** wording; **P** presentation or placement; **R** a dated record (deviation or correction) filed before any sealed result is opened, then wording; **E+** evidence obtainable before the deadline without training, but only if registered before opening (C55 (6), S1); **E−** only by evidence not available before the deadline (new training, new data, a validation study).

---

## 0. Summary (one screen)

1. **One reject reason is shared by all four and cannot be removed before the deadline:** start and weight move together on 6 of 7 factorial settings; the only same-start twin is one fixed uncapped 60-tree Instacart cell whose full-data result was known at filing, whose uncapped twin is its own weakest configuration, and on which every model trails a repeat-purchase heuristic (0.303). Only wording can limit it. With w = n−/n+ the weighted prior is logit 0 for every label (`w1_08_experiment_stats/STATS.md:74`), so "W0" is also "every label started at zero"; a reviewer can attribute any W0 lead to the zero start rather than to the weight.
2. **The second shared reason is tier:** every score-level slippage number is a dated single full-data run on two datasets and one weight (T3); the registered factorial computes no slippage, realized share or saturation (`EVIDENCE_PACK.md:123`; `CLAIMS.md:785, 868`). The only pre-deadline evidence fix is C55 (6), a registered descriptive diagnostic filed before any sealed file is opened.
3. **Per candidate, the single most damaging reason:**
   - D13: "the paper's headline start sentence is contradicted by its own controls and printed three times before the caveat" (FATAL; W+P+R; the architecture keeps it).
   - PHE: "the protagonist is a known residual (differential miscalibration / logit-adjustment residual) that the registered experiment never measures" (FATAL without C55 (6), MAJOR with it).
   - DIA: "the method is elementary and unvalidated; its pre-training check is empty where practitioners operate, and the registered factorial runs only its last step" (FATAL; E−).
   - MEC: "the mechanism is a telescoping bound plus a documented API default; its checks are built in, it is silent on the headline uncapped collapse and on the registered verdict" (FATAL-leaning; cannot be fixed).
4. **Checkable errors found in the new outlines** (each a W fix): PHE P9.2 "two to five times narrower ... where both were measured" is false (ratios 5.2, 2.0, 1.2, 0.4; `STATS.md:16-21`); PHE and MEC P9.3 print "each plan's commit precedes the result files it governs" but omit the PREREG_v4 0(iv) exception (`CLAIMS.md:740`); DIA's abstract says "a registered factorial runs the audit" (it runs step 5 only); DIA P7.3's "verbatim" V2-04 differs from the anchor's filled form (`w0_04_prereg/ANCHORS.md:137`); PHE P4.1 and MEC P2.4 state as fact that "later releases" of XGBoost compute an exact class-weighted intercept (merged to master, no release verified: `THEORY.md:535`, `NOVELTY.md:138`); PHE, DIA and MEC present the markers under the y ≤ 2x frontier as a check, although the bound guarantees them (`THEORY.md:307-308`).
5. **Outcomes.** S-A (weighted arm leads from the weighted prior): the registered "depends on where the booster starts" sentence gets a causal reading and an attribution to the weight; DIA survives best if its abstract gains a confound clause, else MEC. S-D (twin everywhere): "so what, use the twin", which the XGBoost documentation and Nikolaou et al. 2016 already say; PHE survives best, DIA worst. S-E (N0 ties or beats W0): the start story loses its only same-start support; DIA survives best, D13 worst.
6. **Vulnerability ranking (least → most):** PHE < DIA < MEC < D13. PHE leads only if C55 (6) is filed; otherwise PHE and DIA tie.
7. **Three fixes that reduce vulnerability most across all candidates:** (i) C55 (6) + S1 filed before opening; (ii) repair every checkable registration statement before opening (C57/C58/C59, verbatim restoration, no forward citation, a mirror anonymity gate), and teach the registration in one sentence; (iii) confound-first and tier-first wording at every print site, abstract included.

---

## 1. Per-candidate reject reviews and attack tables

### 1.1 Draft 13 (D13, `packs/P_draft13.md`)

**(a) The reject review a strong reviewer would write.**

> The paper's headline, that whether a class weight pays "depends on where the booster starts", is not supported by its own design. Start and weight move together in six of the seven factorial settings. The only same-start comparison is one fixed, uncapped, 60-tree Instacart cell whose full-data result the authors knew when they registered it. Its uncapped twin is its own weakest configuration (0.041 MAP@7 below the capped twin), and there every model, weighted or not, trails a repeat-purchase heuristic (0.303). The body's evidence for the start is single full-data runs against the twin at its worst cap. Calibrated W0 is flat across caps and equals W at c = 5. The one registered repeated-draw start control is inside its margin by 0.00013 and changes direction with the calibration protocol, which the text does not say ("the twin ahead in each"). Yet the start sentence is printed in the abstract, the introduction and the conclusion before any caveat. The "class-weight slippage" of Definition 1 is a metric gap between a logit-adjusted twin and the weighted model, which is the comparison Menon et al. already draw, and it has the opposite sign of the score-level shortfall the same paper shows in Table 1. The "theorem" is a telescoping bound on clipped leaves. The start rule is documented library behaviour that XGBoost has just changed. The registration apparatus has no precedent at this venue, occupies more than a page, and contains statements a reader can check and falsify: a deviation cited as filed does not exist; registered decision sentences were paraphrased; registered secondaries are labelled "not registered". Related work gets a quarter page and misdescribes two consistency citations. Weak reject. I would support a Findings paper.

**(b) Attack table.**

| # | Type | Where (D13 ID; draft line) | What the paper says or does | Evidence that contradicts it | Severity | Fix |
|---|---|---|---|---|---|---|
| D-1 | confound / overclaim | P1.4, P9.1, abstract (`main.tex:71, 84, 276`) | Registered start sentence ("Whether a class weight pays therefore depends on where the booster starts.") printed three times; the scope caveat comes only at `main.tex:251, 267` | `CLAIMS.md:23-29, 685-687, 803`; `EVIDENCE_PACK.md:66`; `STATS.md:42-45` (uncapped W0 lead is over a twin weaker than its capped self) | FATAL | P + R (accompany each copy; moving a copy needs a deviation before opening). The architecture keeps it as headline, so the fix is partial. |
| D-2 | overclaim (causal) | P1.3 (`main.tex:82`) | "whether the shift is realized ... depends on where the booster starts and how far it may go" (unregistered) | Theorem 1(b) gives a bound, not a dependence (`CLAIMS.md:684`; `THEORY.md:205-219, 436`) | MAJOR | W ("is bounded by") |
| D-3 | relabeling / sign conflict | P2.3, Definition 1 (`main.tex:103-111`, "total effect") | Slippage defined as a metric gap M_sh − M_w | Metric and score signs are opposite in both Santander regimes (`THEORY.md:29-34, 73`; `CLAIMS.md:30-33, 1064-1076`); "total effect" reads causally (`CLAIMS.md:730`); at metric level the nearest work is Menon's reweighting vs post-hoc adjustment (`NOVELTY.md:311-313`) | MAJOR | W + P (the architecture defines it this way; a redefinition is a redesign) |
| D-4 | overclaim (single run against a registered margin) | P3.5 (`main.tex:155`) | "just over the registered margin"; Instacart "five times the margin" | The Santander 95% fixed-model interval includes the margin; the lead exceeds it by about 0.6 SE once training variation is counted; the uncapped twin trails the capped twins by more than the lead; a margin needs at least three draws (`STATS.md:42-45, 118, 141`; `CLAIMS.md:711-715, 1052-1057`) | MAJOR | W + P (print the twin's own-cap values and the interval) |
| D-5 | factual error a reviewer can check | P2.5, P6.9 (`main.tex:116, 255`) | "XGBoost's own automatic intercept starts a weighted arm at its weighted prior and so runs W0"; Recipe (3) "XGBoost: the automatic intercept" | True only for w = n−/n+ in 3.2.0; false for the registered sqrt weight (`THEORY.md:388-405`; `FABLE_NOTES.md` N-01; `NOVELTY.md:425-432`) | MAJOR | W |
| D-6 | factual slip | P3.1 (`main.tex:128`) | Newton step called "far above ln w_j"; "the prediction explains" | η is omitted; for the most prevalent label the first move is 1.96 nat < 4.36 (`THEORY.md:320-324`); "explains" (`CLAIMS.md:731`) | MINOR | W |
| D-7 | built-in presented as a finding | P3.3 (`main.tex:130`) | "A cap removes the saturation" | With T = 60 and c ≤ 5 no capped arm can store 1.0 (`THEORY.md:331-334`) | MINOR | W |
| D-8 | post-hoc display constant; built-in | P4.2, Fig. 2 (`main.tex:173`) | "the four Santander ones do [realize 1 ± 0.1]" | The band was set with the values known; ±0.05 reverses the claim (`STATS.md:61, 88`); W0's near-realization is inserted by its start (`THEORY.md:347-351`) | MAJOR | W + P |
| D-9 | computed, not observed; counts chosen afterwards | P4.3 (`main.tex:183`) | 83% of pairs; 4 of 11; 2 of 11 | `STATS.md:197-203, 213-216` | MINOR | W |
| D-10 | overclaim contradicted by registered evidence | P6.1 (`main.tex:202`) | "in our runs that reversed two verdicts" | Registered PREREG_v2 secondaries: the raw twin beats the calibrated W in 30 of 30 draw × protocol cells (`CLAIMS.md:754`; `STATS.md:57-59`) | MAJOR | W (print M1) |
| D-11 | registration statement a reviewer can falsify | P6.4 (`main.tex:226`) | PREREG_v2 section 12 R1/R3 sentences paraphrased ("led" is R4 wording); "the twin ahead in each" | Paraphrased after opening with no deviation (`ANCHORS.md:135-136`; `EVIDENCE_PACK.md:57`); under the test split W0 is ahead in 4 of 5 draws; R3's largest bound is 0.00487 against 0.005 (`STATS.md:37-40`) | MAJOR | R + W |
| D-12 | registration statement a reviewer can falsify | P8.3 (`main.tex:271`; Table 2 `:219`) | "C45–C55 ..." as filed; "each plan was committed before the results it governs, with three exceptions" | C55 exists only as a draft (`CLAIMS.md:739`; `EVIDENCE_PACK.md:58`); a fourth exception, PREREG_v4 0(iv) (`CLAIMS.md:740`); "seen before filing" is incomplete (`CLAIMS.md:741`); C54 (3)'s timestamp falls after the opening (`EVIDENCE_PACK.md:50`) | MAJOR | R + W |
| D-13 | mislabel; overstated implication | P6.8 (`main.tex:253`; S8:372) | Registered direction-only secondaries called "Descriptive" / "Not registered"; "as Theorem 1(c) implies" | `CLAIMS.md:744`; (c) is pairwise, not list-level (`THEORY.md:416-420`) | MINOR | W + R |
| D-14 | registered evidence withheld | Section 6 as a whole | The calibration interaction, the 30/30 cells, G1a and the per-draw capped slippage are not in the body | `CLAIMS.md:34-43, 1080-1091` | MAJOR (against "single runs") | P |
| D-15 | unsupported generalization | P1.5 contribution 1 (`main.tex:88`); §3 heading (`:118`); P9.1 (`:276`) | "nothing in it is specific to class weights"; "Trained Rankers Miss"; "a booster ... saturates" | Untested; the MLP pairs are a counter-case; lgbm_default saturates on 4 of 11 MULAN sets (`CLAIMS.md:717-724`) | MINOR | W |
| D-16 | disclosure placement | P5.4 (`main.tex:197`) | The repeat-purchase baseline (0.303) appears only in §5 | Must be in the main table or the Limitations (`EVIDENCE_PACK.md:29`; `CLAIMS.md:1106`) | MAJOR | P |
| D-17 | sign flip left unprinted | P3.4, Table 1 (`main.tex:149`) | Instacart c = 5 slippage −0.002 | All five draws are positive, the opposite sign (`STATS.md:25-28`) | MINOR | W |
| D-18 | novelty objection | P1.3, P7.1-7.2 (`main.tex:82, 260`) | The Caplin contrast ("repair ... by modelling the learner") | Caplin et al. test exactly whether a weighted learner realizes the promised distortion, and theirs passes; their JET 2025 paper, Kini 2021, Zhang & Yu 2005 and Prentice & Pyke are missing; `main.tex:78` misattributes consistency to Koyejo/Dembczynski; related work is 0.28 pages, below every accepted paper surveyed (`NOVELTY.md:23-28, 370-403`; `ECIR_CORPUS.md:32`) | MAJOR | W + P |
| D-19 | novelty objection (public start) | title; P1.3 | The start rule as a subject of the title and the thesis | The start rule is textbook and library-documented; LightGBM issue #6807; XGBoost PR #12549 (`NOVELTY.md:29-33, 136-138, 280-282`) | MAJOR | W; the objection itself cannot be removed |
| D-20 | overhead / density | Table 2, P5.3; 61-68 registered lines | Registration ledger in the body; 53 codes; five senses of "twin" | No ECIR paper among 28 cites a preregistration (`ECIR_CORPUS.md:26, 35, 487-493`); `EVIDENCE_PACK.md:43, 67` | MAJOR | P |
| D-21 | process-fatal | §9 budget (`P_draft13.md:103`) | 0-2 free lines, or a spill, under the longest outcome | Over-length is a desk reject (`ECIR_CORPUS.md:11`) | FATAL if it spills | P |
| D-22 | resolution of a co-primary utility | P6.2, P6.8 | Rare-recall margin 0.02; "in every draw" | About 150 positives; margin = 3 positives; never bootstrapped; R3 unreachable; the rule defaults to the twin (`STATS.md:47-55, 145-154`) | MAJOR | W + R (S1) |
| D-23 | outline inconsistency | P3.3 (`P_draft13.md:41`) | "loses less than predicted on Santander (all 11 runs)" | The draft says 8 Santander runs; two of the three Instacart runs lose more than predicted (`main.tex:130`) | MINOR | W |

### 1.2 Phenomenon-first (PHE, `agents/w2_13_phenomenon/P.md`)

**(a) The reject review a strong reviewer would write.**

> The paper names "class-weight slippage", the gap between ln w_j and the logit shift a weighted booster realizes over an unweighted twin, and makes it the protagonist. Yet the registered experiment never measures it. Every score-level number comes from one full-data run per configuration, on two datasets with one weight; the registered factorial reports keep/drop categories only. The quantity itself is the residual of prior correction, or post-hoc logit adjustment: the differential miscalibration of two fits. Caplin et al. already test whether a class-weighted learner realizes the weighted optimum. That boosted trees are poorly calibrated, and do not respond to a class weight as the population argument predicts, has been known for decades. Worse, the phenomenon's sign does not track harm. Under the caps the paper's bound covers, the shortfall coincides with the weighted arm ranking better than the promise predicts; the harmful uncapped overshoot lies outside the bound. Once both arms are calibrated, which is the basis of the paper's own keep decision, any per-label monotone part of slippage disappears. The page-2 worked example is the one label whose shortfall the cap arithmetic guarantees. The registered part is decoupled from the phenomenon, confounds start with weight on six of seven settings, and rests its only same-start comparison on one Instacart cell where every model trails a trivial baseline. A careful characterization of a known effect under a new name. Weak reject; Findings.

**(b) Attack table.**

| # | Type | Where (PHE ID; outline line) | What the outline says or does | Evidence that contradicts it | Severity | Fix |
|---|---|---|---|---|---|---|
| H-1 | protagonist unregistered at scale | §2 claim (`PHE:15`); contribution 1 (`:19`); P3.1-P3.3; P9.2 (`:154`) | Slippage is the central phenomenon | "No score-level value on any draw" (`CLAIMS.md:785`); the factorial computes none, and float32 censors it (`EVIDENCE_PACK.md:123`; `THEORY.md:476`); the outline's own biggest reason (`PHE:242`) | FATAL without C55 (6); MAJOR with it | E+ (C55 (6) before opening), otherwise W (say "the registered audit measures decisions, not slippage" in the body) |
| H-2 | overclaim | §2 claim (`PHE:15`) | "(dated single full-data runs, backed by registered checks and repeated draws)" | The repeated draws carry metric-level signs only, never score-level slippage (`CLAIMS.md:785`; `STATS.md:117`) | MAJOR | W ("its metric-level ranking consequence has the same sign in the repeated draws") |
| H-3 | novelty: relabeling | P1.3 (`:71`), P2.4 (`:86`), P8.2 (`:145`) | A new phenomenon | s = e^W − e^N, the residual of the prior-correction identity against a matched fit (`THEORY.md:169-179, 452-465`); Caplin's loss calibration (`NOVELTY.md:23-28, 311-316`); boosted trees miscalibrated (`NOVELTY.md:168`); tree splitting insensitive to class balance (`NOVELTY.md:73-75`) | MAJOR | W (claim "we name and operationalize"; `THEORY.md:465`); cannot be removed |
| H-4 | the phenomenon's sign does not track harm | P1.4 (`:72`), P5.1 (`:113`) | "Slippage reorders the top-K list" (§5 heading) | Capped shortfall: the arm ranks *better* than predicted (25 of 25 draw × cap cells); the harm is uncapped, where the bound is vacuous and the account is a heuristic (`THEORY.md:131-135, 313-318, 437`; `STATS.md:117`) | MAJOR | W (say plainly that a shortfall under a cap was benign on Santander); P |
| H-5 | decoupled from the paper's decision | P5.5 (`:117`), P6.1 (`:123`) | Slippage motivates the keep decision | Calibration removes each label's monotone part of slippage; in the population both arms calibrate to p (`THEORY.md:181-187, 441`) | MAJOR | W (a bridge sentence: what survives calibration is within-label order and ties) |
| H-6 | cherry-picked worked example | P1.2 (`:70`); Fig. 1 annotation (`:192`) | Rarest label: ln w_j = 15.9 > 2Tηc = 12, shortfall "certain" | That is the arithmetic case; the empirical phenomenon lives inside the feasible region (`THEORY.md:326-330`) | MINOR | P (annotate a feasible label too) |
| H-7 | built-in check presented as evidence | contribution 2 (`:20`, "checked against every released configuration"); P4.3 (`:106`) | "the default-start points lie below the frontier y ≤ 2x" | Guaranteed by the bound, up to median averaging (`THEORY.md:307-308`) | MAJOR | W (label it built-in; the informative check is c = 5, where nothing is excluded and 0.75 is realized) |
| H-8 | overclaim (inserted, not learned) | abstract openings L/S (`:56-57`); P10.1 (`:161`) | "started at the weighted prior they realized most of it" | W0 begins with zero slippage; "realizes" as a learning outcome is unsupported (`THEORY.md:347-351, 439`) | MAJOR | W ("starts on it and stays close") |
| H-9 | falsifiable number | P9.2 (`:154`) | "fixed-model intervals are two to five times narrower than the spread across training draws where both were measured" | Ratios 5.2 / 2.0 / 1.2 / 0.4 (0.7 and 1.1 under the test split); Instacart's interval is wider than its spread (`STATS.md:16-21, 128-134`) | MINOR-MAJOR | W ("up to five times on Santander LightGBM") |
| H-10 | registration statement a reviewer can falsify | P9.3 (`:155`) | V1-01 "each plan's commit precedes the result files it governs" plus three exceptions | Omits PREREG_v4 0(iv): the Santander 60-tree full-fit cells repeat configurations scored before filing (`CLAIMS.md:740, 743`; DIA lists it as K2, `DIA:108`) | MAJOR | W + R |
| H-11 | post-result move | P6.3 (`:125`) | PREREG_v2 section 12 sentences verbatim to S8 by C59 (a) | Moved after the results were opened; disclosed (`ANCHORS.md:135-136`) | MINOR | R (already planned) |
| H-12 | unsupported generalization | title (`:25`); P10.1 | "the Shift a Boosted Top-K Ranker Delivers" | Score-level evidence: LightGBM and XGBoost, two datasets, w = n−/n+; the MULAN settings carry no slippage measurement (`CLAIMS.md:723`; `EVIDENCE_PACK.md:12`) | MINOR | W |
| H-13 | overclaim on a coarse utility | P5.4 (`:116`), P7.2 (`:136`) | "a larger budget closes the MAP@7 gap ... but not the rare-label gap" | 6 and 4 positives of about 150, no interval, margin = 3 positives, R3 unreachable (`STATS.md:47-50, 121, 152`) | MAJOR | W ("not shown to close") |
| H-14 | anonymity; reopened decision | title (`:25`); open decisions (`:302, 309`) | The title uses the promised/delivered-shift vocabulary | These terms retrieve the author's preprint (`NOVELTY.md:327, 341-343`); the current title won 6 of 6 blind readers and is an author decision (`EVIDENCE_PACK.md:7, 30`) | MINOR (reviewer); process risk | W |
| H-15 | structure | P6 on pp. 7-8 | The only T1 result is late | `PHE:246` (own admission); reviewers bid on title and abstract (`ECIR_CORPUS.md:9`) | MINOR | P |
| H-16 | overstated check | P5.2 (`:114`) | "RC-T4 held, so the inverse does not pay below a realized share of one half" | A necessary-condition check on 11 released runs, stated as a law (`CLAIMS.md:937-944`) | MINOR | W ("in the released runs") |
| H-17 | inconsistent number | P5.5 (`:117`) | Calibration interaction "+0.0145 to +0.034" | `STATS.md:59` gives +0.0339; `CLAIMS.md:35, 949` give +0.0366 over 30 draw × protocol cells | MINOR | W (one source, protocol named) |
| H-18 | unverified fact | P4.1 (`:104`) | "later releases compute a class-weighted intercept" | Merged to master on 2026-09-11; the release that ships it is not verified (`NOVELTY.md:138`; `THEORY.md:535`) | MINOR | W ("a change merged in 2026") |
| H-19 | theory label | P4.2; open decisions (`:306`) | "Theorem 1" kept | A telescoping bound read as inflated (`THEORY.md:271-273`) | MINOR | W |

### 1.3 Diagnostic-method-first (DIA, `agents/w2_14_diagnostic/P.md`)

**(a) The reject review a strong reviewer would write.**

> The contribution is a "five-step matched-twin audit": fit the unweighted model, add ln w_j, take the difference, compare T·η·c with ln w_j, then compare calibrated arms under a validation rule. Steps 1 and 5 are what any practitioner already does when comparing against an unweighted baseline. Steps 2-4 are an identity and a one-line bound. The paper gives no evidence that the diagnostic steps are accurate or change any decision. The registered factorial computes none of them; it tests keep/drop categories only. There is no comparison with an existing diagnostic, such as Caplin et al.'s loss-calibration curve or a per-label reliability check. The advertised pre-training feasibility check is empty exactly where practitioners work: uncapped (the libraries' default), at the validated caps on Instacart and at c = 5 on Santander, and at tuned budgets where 2Tηc exceeds every ln w_j. The abstract's "a registered factorial runs the audit" overstates what was registered. "Each remedy closes only part of the gap" rests on single runs and on rare-label differences of 4-6 positives out of about 150, below a 3-positive margin the design cannot resolve. If the factorial keeps the twin everywhere, the audit reduces to "use the unweighted model", which the XGBoost documentation already advises when probabilities matter. Weak reject.

**(b) Attack table.**

| # | Type | Where (DIA ID; outline line) | What the outline says or does | Evidence that contradicts it | Severity | Fix |
|---|---|---|---|---|---|---|
| G-1 | method unvalidated | §2 claim (`DIA:9`); P7.2 (`:95`); P10.3 (`:113`) | The audit "detects" non-delivery and "is what we recommend running before a class weight ships" | No test that steps 3-4 predict or change step 5; the factorial computes no slippage (`EVIDENCE_PACK.md:123`; `THEORY.md:476`); own admission (`DIA:191, 194`) | FATAL | E− (validation); E+ (C55 (6)) gives descriptive data only, not validation |
| G-2 | overclaim a reviewer can check against the registration | abstract F4 (`:21`); §2 claim ("applies at scale"); contribution 3 (`:14`) | "A registered factorial runs the audit" | The registration defines step 5 categories only (`CLAIMS.md:868`; PREREG_v4 primary/secondary, `THEORY.md:79`) | MAJOR | W ("runs step 5 of the audit"), or E+ with C55 (6) |
| G-3 | missing baseline (diagnostic) | contribution 1 (`:12`); P8.2 (`:101`) | The audit is the method | No comparison with a loss-calibration curve (Caplin), a per-label reliability check, or plain validation against the unweighted model (`NOVELTY.md:166, 174-179`) | MAJOR | W (argue why a twin beats binned frequencies: no labels, shared error cancels, `NOVELTY.md:289-294`); E− for an empirical comparison |
| G-4 | vacuous where used | contribution 2 (`:13`); RQ2 heading; P4.1 (`:76`) | "Before any weighted training the audit flags labels whose promise is infeasible" | Vacuous uncapped (the libraries' default leaf-step cap is none), at Santander c = 5, at Instacart c ≥ 2, and at B* up to 600 trees (2Tηc = 18 > 15.93) (`THEORY.md:313, 326-330`; `STATS.md:78`) | MAJOR | W (scope the claim to "capped, fixed small budgets") |
| G-5 | elementary | P2.4 (`:63`), P2.5 (`:64`) | Proposition 2 and Corollary 1 as the method's non-obvious output | "Elementary once leaves are clipped" (`NOVELTY.md:155-160, 283-285`); `THEORY.md:269, 273` | MAJOR | cannot be removed; W (frame as a check; Corollary 1 is the defensible new statement) |
| G-6 | overclaim on a coarse utility | §2 claim ("none both utilities"); RQ3 heading "Each Only in Part"; P5.1-P5.2 | Remedies close only part | The rare-label side is 1-6 (W0) and 4-6 (T = 300/600) of about 150 positives, direction only, no interval; margin 3 positives (`STATS.md:47-50, 121, 152`) | MAJOR | W ("none was shown to close both; the rare side cannot be resolved at about 150 positives") |
| G-7 | overclaim | contribution 3 (`:14`) | "each remediation candidate audited as one more configuration" in the factorial | The factorial covers start and budget only; the inverse, normalization and calibration-as-remedy are single released runs (`DIA:89` vs `:14`) | MINOR | W |
| G-8 | "verbatim" that is not | P7.3 (`:96`) | V2-04 "In our replication the twin met that bar in every draw at both selected caps with a twin" | The anchor's filled form is "in every draw of every setting" (`ANCHORS.md:137`); section 11's mapping is at `PREREG_v2_capsel.md:104-111` | MINOR | W (check against the case document before printing) |
| G-9 | registered "replication" in the body | P7.3 (V2-04 "In our replication") | Five 90% draws that share 81% of their rows | `STATS.md:23, 194` | MINOR | W (registered text; add "five 90% subsamples of one training set" beside it) |
| G-10 | confound absent from the abstract | abstract (`:21`, `:25`) | AB-01/AB-02 print after F4 with no confound clause ("no room for a second accompaniment") | `CLAIMS.md:687`; the abstract decides bidding (`ECIR_CORPUS.md:9`) | MAJOR | W (shorten F2 or F3 to add "elsewhere start and weight move together") |
| G-11 | title | title retained (`:17`) | "Audit of Start Rule and Step Budget" | The registered audit cannot separate start from weight on 6 of 7 settings (`EVIDENCE_PACK.md:28`) | MINOR | W |
| G-12 | cost claim | contribution 1; P1.3 (`:53`) | "steps 1, 2 and 4 cost one unweighted fit and the configuration" | The decisive step 5, as registered, needs own-tuned arms, both starts, B60/B* and five retrains per configuration (`DIA:89`) | MINOR | W |
| G-13 | outcome fragility | §10 (`:185-187`) | Under S-B/S-D step 5 returns one verdict everywhere | Own admission: "significance is lowest here" (`DIA:187, 194`) | MAJOR (outcome-dependent) | E− |
| G-14 | registration overhead | §9 (`:174`) | About 60 registered lines stay in the body | `ECIR_CORPUS.md:26, 487-493` | MAJOR (shared) | P |
| G-15 | duplication | P2.5 vs P7.3 | Five steps in §2 and the Recipe in §7 | `DIA:194` | MINOR | P |

### 1.4 Mechanism-first (MEC, `agents/w2_15_mechanism/P.md`)

**(a) The reject review a strong reviewer would write.**

> The "mechanism" has two parts. A booster whose leaf values are clipped at c moves each score at most T·η·c from its start. LightGBM starts a scale_pos_weight arm at the unweighted prior. The first is a telescoping bound that follows from the definition of max_delta_step. The second is documented library behaviour; XGBoost has just merged an exact class-weighted intercept. The predictions the paper "checks" are true by construction: no capped 60-tree arm can store 1.0, the markers lie under the frontier, and W0 sits near the promise because it starts there. The mechanism is silent on what matters. It does not predict the size of the shortfall inside the feasible region (0.75 realized at c = 5, where nothing is excluded). It does not predict the dramatic uncapped collapse (0.808 → 0.117), which rests on a Newton-step heuristic. The registered primary experiment tests a keep/drop decision that the paper itself says the mechanism cannot predict, so the theory and the only T1 evidence never meet. Pages 2-4 hold theory an IR audience will read as elementary, before any IR consequence. Everything mechanistic rests on single runs. Start is confounded with weight. The body prints "pre-registered replication" for overlapping 90% subsamples of one training set. Weak reject; possibly Findings.

**(b) Attack table.**

| # | Type | Where (MEC ID; outline line) | What the outline says or does | Evidence that contradicts it | Severity | Fix |
|---|---|---|---|---|---|---|
| M-1 | elementary mechanism plus an API note | §2 claim (`MEC:15`); P1.2 (`:64`); P2.4-P2.5 (`:73-74`) | Start plus step budget as the mechanism | Bound "elementary once leaves are clipped"; start rule public (textbooks, docs, issue #6807, PR #12549) (`NOVELTY.md:29-33, 136-138, 155-160, 283-285`; `THEORY.md:269, 273`) | FATAL-leaning | cannot be removed; P (shorten pp. 2-4) |
| M-2 | built-in "predictions" checked | P2.7 P1-P3 (`:77-79`); P3.2 (`:87`) | "P1 holds, and P2 holds as it must"; "every marker on or under the bound's frontier" | P2 and P3 are labelled built-in, but P1's frontier check is also guaranteed (`THEORY.md:307-308, 331-334, 347-351`) | MAJOR | W (label P1's frontier as built-in; the informative evidence is magnitude, which N1 says is unpredicted) |
| M-3 | the mechanism is silent on the headline effect | P2.7 P5 (`:81`), N1 (`:82`) | Uncapped overshoot "a heuristic"; magnitude not predicted | The 0.808 → 0.117 collapse and 0.75 at c = 5 lie outside the bound (`THEORY.md:313-318, 335-339`) | MAJOR | E− |
| M-4 | decoupled from the only T1 evidence | P2.7 N2, N3 (`:82`); P5.1 (`:104`) | The bound does not cover the own-tuned twin or the calibrated verdict | `THEORY.md:187, 344-347, 441-442` | MAJOR | cannot be removed; W (say it, as P7.1 does) |
| M-5 | generality without a tier in the abstract | P0.1-P0.5 (`:51`), P0.1' (`:53`) | "the realized shift falls short ... and overshoots into saturated scores"; "Where the budget binds, subtracting ln w_j favours prevalent labels" | No "(single runs)"; the list-level popularity effect is +1.7% in one run, about 300 of 514,000 slots (`STATS.md:122`; `CLAIMS.md:872-879`) | MAJOR | W |
| M-6 | "why" promised, a bound delivered | RQ (`:11`); §7 title (`:39`) | "When and why does ... fail" | The theory licenses "bounds", not "explains" (`THEORY.md:217-219, 436`) | MINOR | W |
| M-7 | "replication" in the body | P6.1 (`:113`, V2-02 verbatim); P10.1 (`:140`, V2-06); P7.2 (V2-04) | "In the pre-registered replication ..."; "in the pre-registered replication the twin led in every draw" | Five 90% draws of one training set, 81% shared rows (`STATS.md:23, 194`); PHE and DIA move V2-02 to S8 | MINOR-MAJOR | W (gloss) or R (move to S8 under C59) |
| M-8 | registration statement a reviewer can falsify | P9.3 (`:136`) | V1-01 fixed wording plus five exceptions | Omits the PREREG_v4 0(iv) repeat of the Santander 60-tree cells (`CLAIMS.md:740`) | MAJOR | W + R |
| M-9 | the mechanism omits a term | P9.2 (`:135`) | Hessian-scaled constraints mentioned only in the Limitations | Part (iii) of slippage is a regularization asymmetry that the start/budget framing does not see (`THEORY.md:352-356, 169-179`) | MINOR | W |
| M-10 | structure | §5 plan (`:30-42`); why-not (`:219`) | Theory on pp. 2-4; the T1 result on pp. 8-9 | The corpus pairs a 1-3-page theory block with its check (`ECIR_CORPUS.md:379-381`); diagnostic papers skew to Findings (`ECIR_CORPUS.md:21-24`) | MAJOR | P |
| M-11 | title/abstract mismatch | title (`:25`) vs abstract (`:51`) | "Does a Class Weight Pay? A Matched-Twin Audit ..." over a mechanism-first abstract | Title and abstract "have to be representative" (`ECIR_CORPUS.md:9`) | MINOR | W |
| M-12 | unverified fact | P2.4 (`:73`) | "later releases compute it exactly" | Release not verified (`THEORY.md:535`; `NOVELTY.md:138`) | MINOR | W |
| M-13 | unsupported generalization (hedged) | P7.3 (`:127`) | "the instrument applies to any intervention that promises a known logit shift ... which we do not test" | Untested (`CLAIMS.md:721`) | MINOR | W (drop it, or keep the hedge) |

---

## 2. Attacks common to all four

| # | Shared attack (as a reviewer writes it) | Evidence | Exposure (D13 / PHE / DIA / MEC) | Can an architecture or wording neutralize it? | How the paper must live with it |
|---|---|---|---|---|---|
| C-1 | "Start and weight are confounded on 6 of 7 settings; your only same-start twin is one Instacart cell. With w = n−/n+ the weighted prior is logit 0 for every label, so a W0 lead may be the zero start's, not the weight's." | `EVIDENCE_PACK.md:28`; `STATS.md:74`; `THEORY.md:199-203` (N0 carries the mirror handicap: no twin matches both the absolute start and its own best constant) | high / medium / medium / medium-high | **No.** No architecture removes it, and E3 is cancelled. Santander N0 assets exist but are DO-NOT-SCORE unless registered first (`CLAIMS.md:804`), and even then single runs, protocol-dependent. Wording can only limit it. | A free clause before every copy of the registered start sentence, abstract included: "elsewhere start and weight move together, so a verdict belongs to a configuration." Print L-01 verbatim plus the N0-handicap accompaniment. Never lean on the start sentence elsewhere (`CLAIMS.md:1049-1063`). |
| C-2 | "Score-level slippage is measured in single runs; your registered experiment never measures it." | `EVIDENCE_PACK.md:123`; `CLAIMS.md:785`; `THEORY.md:476` (float32 censoring at 17.33) | medium / **high** / high / high | **Partly, by evidence:** C55 (6), a registered descriptive diagnostic of every factorial arm against its same-configuration twin at B60 and B*, with the censored share. Code and synthetic tests only, no training; it must be filed before the first sealed file is opened. It stays descriptive and is censored at 600-tree budgets. | Without it: one body sentence ("the registered audit measures decisions; slippage is measured in dated single runs"), plus M2's per-draw metric-level signs (25 of 25 negative on Santander LightGBM; Instacart c = 5 reversed) (`STATS.md:254`). |
| C-3 | "The Instacart cell: one fixed uncapped cell, result known at filing, a twin at its weakest configuration, and every model below a repeat-purchase heuristic." | `EVIDENCE_PACK.md:29`; `STATS.md:44` (N 0.2565 uncapped vs 0.2979 at c = 5; W0 0.2818/0.2816); `STATS.md:269-273` | high / medium / medium / medium | **No.** | A reference row in the main table plus one Limitations clause ("the pairs test the keep-weight decision, not the best recommender"); print the twin's own-cap values beside every uncapped lead. PHE, DIA and MEC do this. D13 does not (§5 only). |
| C-4 | "Your co-primary utility on Santander is about 150 positives; the margin is 3 positives; R3 is unreachable; the rule keeps the twin by default. The rare-label verdict is a coin decided by a handful of hits and a rule biased toward the twin." | `STATS.md:47-55, 82, 145-154`; the utility was made co-primary after the PREREG_v2 values were seen (`main.tex:253`) | high / medium / high (G-6) / medium | **No.** It can be pre-empted in part by S1 (margin sensitivity, rare-positive denominators, draw SD), filed before opening (`STATS.md:255`). | State the counts in positives, and the rule's asymmetry ("a kept twin is not evidence that the weight hurt"; `STATS.md:164-166`). |
| C-5 | "Fixed-model intervals are several times too narrow; your single-run signs flip under training draws (Instacart c = 5); your start control is inside its margin by 0.00013 and flips with the protocol." | `STATS.md:14-28, 37-40, 128-141` | high / medium (H-9) / low / low | **By presentation**, where draws exist (M1, M2 are no-compute reporting). | Name the protocol in every start sentence; print the draw spread next to fixed-model intervals; never compare a single run with a margin. |
| C-6 | "The registration apparatus is unfamiliar overhead, and parts of it can be checked and falsified." | No ECIR precedent (`ECIR_CORPUS.md:26, 487-493`); ~60 registered body lines remain in every redesign (`DIA:174`); falsifiable items (`CLAIMS.md:44-48, 735-744, 1092-1101`; `EVIDENCE_PACK.md:50, 57-58`); the mirror ships prereg files carrying the anonymity-leaking term and a time-zone abbreviation (`EVIDENCE_PACK.md:86`), which is FATAL if shipped; a squashed mirror cannot show commit order, so "each plan's commit precedes ..." is unverifiable to a reviewer; C48-C54 and PREREG_v6 were filed after four benchmark results were opened | high / medium / medium / medium | **Partly, by records:** C57, C58, C59 and C55 filed before opening remove every falsifiable statement; an export gate fixes the mirror. **Not removable:** self-registration with no third-party timestamp, and rules added after a partial opening. | Teach the registration in one sentence, keep the ledger in the supplement, list every exception (including PREREG_v4 0(iv)), and never cite an unfiled record. |
| C-7 | "The theory is modest: a telescoping bound, vacuous uncapped, silent on magnitude and on the calibrated verdict." | `THEORY.md:271-296, 311-339, 435-446`; `NOVELTY.md:283-285` | medium / medium / high / **high** | **No.** Renaming (Lemma / Proposition / Corollary) and pairing each result with a check reduce the charge of inflation. | Claim a feasibility check from metadata, plus Corollary 1 (the prior counted twice, the most defensible new statement; `NOVELTY.md:284-285`); keep it under a page. |
| C-8 | "Known elements: Elkan/Saerens, Menon, Caplin (a test of realization, which passes), Byrd-Lipton/Kini, Friedman's start, the XGBoost docs ('cannot re-balance'; a finite max_delta_step), LightGBM #6807, XGBoost #12549." | `NOVELTY.md:15-42, 254-316, 347-364` | high / high / medium / high | **No**; ruling category (2) stands. | The differentiation sentences (`NOVELTY.md:287-309`); Caplin described as passing; cite JET 2025, Kini, Zhang & Yu, Prentice & Pyke; never claim the start rule. |
| C-9 | "No competing imbalance method; one weight family; K = 7 inherited; one period; two libraries; MULAN sets are not IR data." | `EVIDENCE_PACK.md:12, 30`; `STATS.md:73, 79` (no η sensitivity) | all | **No** (the author decided against new baselines). | An out-of-scope sentence after the contributions (`ECIR_CORPUS.md:370-372`); the result-merging framing for IR relevance (`NOVELTY.md:447-470`). |
| C-10 | "'Promised shift', 'shifted twin' and 'class-weight slippage' identify the authors' preprint." | `NOVELTY.md:327, 341-343` | all (PHE's title most) | Renaming to "realization gap" reduces it; it does not remove it. | An author decision; do not put the terms in the title. |

---

## 3. Attacks specific to the redesign policy (slippage as the central phenomenon)

**3.1 "Slippage is a relabeling of miscalibration / the logit-adjustment residual."** The strongest case:
1. The quantity is s = e^W − e^N, the difference of two fits' logit-scale errors against their own population targets. It is the residual of the textbook prior correction, measured against a matched fit instead of the unknown marginal (`THEORY.md:169-179, 452-458`). For w = n−/n+ the shifted twin is exactly the post-hoc logit-adjusted twin (`THEORY.md:74, 453`).
2. Caplin et al. define "loss calibration" as a test of whether a class-weighted learner reports the weighted optimum. Theirs passes (`NOVELTY.md:23-28, 166, 174-179`). Boosted trees are known to be poorly calibrated (`NOVELTY.md:168`), and tree splitting is known to be insensitive to class balance (`NOVELTY.md:73-75`).
3. Two facts make the relabel charge sharper than "known elements":
   - **the sign does not track harm.** The capped shortfall coincides with the arm ranking better than predicted; the harm is the uncapped overshoot, outside the bound (`THEORY.md:131-135, 437`).
   - **the paper's own decision is taken after calibration**, which removes each label's monotone part of slippage (`THEORY.md:181-187`). So the per-label median the paper headlines is the part its decision cannot see.

Exposure:
- **PHE: highest.** Slippage is its protagonist and its title.
- **MEC: high.** It names the start/budget as the mechanism of slippage and concedes, in P7.1 S-D, that slippage "describes how the weight fails to shift scores, not whether the twin wins".
- **DIA: medium.** Slippage is an instrument, and DIA P7.1 concedes that it is "the residual of the textbook prior correction", which hands the reviewer the sentence.
- **D13: medium,** in a different form. Its metric-level slippage is the metric gap between loss reweighting and post-hoc adjustment, Menon's comparison (`NOVELTY.md:311-313`).

**3.2 "A phenomenon paper without a registered measurement of the phenomenon at scale is incomplete."**
- Evidence: `CLAIMS.md:785` (no score-level value on any draw); `EVIDENCE_PACK.md:123` (the factorial computes none). The phenomenon rests on 11 capped and 4 uncapped released pairs, and uncapped it is censored: 18 of 24 Santander labels are readable, and the Instacart median over unsaturated cells is −1.12, which excludes exactly the overshooting cells (`CLAIMS.md:783`; `THEORY.md:363-368`).
- Exposure:
  - **PHE: FATAL** without C55 (6), MAJOR with it.
  - **MEC: MAJOR.** Its P9.2 says so.
  - **DIA: MAJOR.** Steps 3-4 are unregistered, and G-2 makes it checkable.
  - **D13: MINOR-MAJOR.** It does not claim slippage as the protagonist, but its Definition 1 quantity is equally single-run.
- Only C55 (6) moves this attack, and C55 (6) is available only before opening.

**3.3 "The mechanism is an API note."**
- LightGBM's `BoostFromScore` ignores `scale_pos_weight`. This is documented and was reported in issue #6807 (`NOVELTY.md:134-136`; `THEORY.md:382-387`).
- XGBoost's one-step intercept equals the weighted prior only for w = n−/n+, and PR #12549 (merged 2026-09-11) makes it exact (`THEORY.md:388-405`; `NOVELTY.md:138`). In the next XGBoost release, then, "the default start" of a scale_pos_weight arm may be the weighted prior, and half of the start story becomes a LightGBM default.
- Exposure:
  - **D13: highest.** The start is its headline, and the title names "Start Rule".
  - **MEC: high.** Start is half its mechanism, and it keeps the same title.
  - **DIA: medium.** Start is step 4's coordinate, and it keeps the same title.
  - **PHE: medium-low.** Start is "a bound"; P4.1 says "the start rule is ... textbook, not a finding".

**3.4 "The diagnostic method is elementary."**
- The steps are: fit an unweighted model; add ln w_j; subtract; compare T·η·c with ln w_j; validate against the unweighted model (`NOVELTY.md:155-160`).
- The pre-training flag is empty where practitioners work: uncapped, at B*, at c = 5, and on Instacart at c ≥ 2 (G-4).
- There is no evidence that any step changes a decision (G-1).
- Exposure:
  - **DIA: FATAL.** The method is its protagonist.
  - **PHE: MEDIUM.** Its contribution 3 is the audit, but its value does not rest on it.
  - **MEC: MEDIUM.**
  - **D13: MEDIUM.** It has a Recipe and the "instrument" contribution 1.

| policy attack | D13 | PHE | DIA | MEC |
|---|---|---|---|---|
| 3.1 relabeling | medium | **high** | medium | high |
| 3.2 unmeasured at scale | minor-major | **fatal w/o C55 (6)** | major | major |
| 3.3 API note | **high** | medium-low | medium | high |
| 3.4 elementary method | medium | medium | **fatal** | medium |

---

## 4. Outcome-specific attacks

**S-A: the weighted arm leads from the weighted prior on several settings.**
- Registered forms: "From its weighted prior the weight led its twin on {P}." When the condition is met (W at B* in H on a P setting), AB-02 follows: "Whether a class weight pays therefore depends on where the booster starts." (`CLAIMS.md:997-1003`)
- The attack:
  - (1) The sentence is literally true of configurations: the same weight trails from one start and leads from the other. It is unsupported as a statement about the *weight*. "Pays" credits the weight, while without N0 the gain may be the start's alone. With w = n−/n+, W0 is "every label started at logit 0" (`STATS.md:74`), and the twin was never started there outside Instacart.
  - (2) R2 ("led") is a point-estimate rule: every draw below zero and the median beyond the margin, with no interval requirement (`main.tex:224`). Five same-sign draws have probability 1/16 under a symmetric null, and about 100 cells carry no error control (`STATS.md:85, 168-170`). A lead on a small benchmark may be chance.
  - (3) B* is chosen on the full-data validation rows and evaluated on 50% retrains (`STATS.md:120`).
  - (4) Recipe (3)'s advice to run the weight from the weighted prior becomes the practical output, and for XGBoost that output depends on the library version.
- Who survives best:
  - **DIA**, on content. A verdict that changes with the start is its premise ("the verdict is a property of the configuration"), and W0 becomes one more audited configuration. But its abstract prints AB-02 with no confound clause (G-10), so it survives best **only after that one wording fix**.
  - **MEC** next. It states the confound before any result (P5.3) and adds a boundary-condition sentence after the Conclusion copy (P10.3). Its thesis ("the start sets slippage's initial value") still invites the causal story "start inserts the promise, so the weight pays".
  - PHE third.
  - D13 last. Its §10 calls the start "the decisive configuration choice" (`P_draft13.md:108`), and it prints the sentence three times before the caveat.

**S-D: the twin leads everywhere, from both starts.**
- The attack is "So what? Use the twin."
  - The XGBoost documentation already says not to re-balance when probabilities matter (`NOVELTY.md:153`).
  - Nikolaou et al. 2016 found that cost-sensitive boosting variants perform alike once calibrated (`NOVELTY.md:70`).
  - Population theory predicts no calibrated difference (`THEORY.md:187`).
  - The keep rule defaults to the twin wherever R3 is unreachable (`STATS.md:52-55`; `CLAIMS.md:900`). "Twin in every setting" is therefore partly the rule's default, not a finding.
- Under S-D, slippage is also irrelevant to the decision (MEC P7.1 S-D says so), and "decide per configuration" is unnecessary when every configuration gets the same answer.
- Who survives best:
  - **PHE.** Its core is opened and result-independent, and its S-D reading is the cleanest negative: "even with the promise inserted at the start, the weight did not pay" (`PHE:235`).
  - MEC next (the mechanism stands, admittedly decoupled).
  - D13 third. The title question gets a clean "no", but its thesis "has to be decided per configuration" (`main.tex:82`) collapses.
  - **DIA last.** The audit returns a constant verdict, and its own §10 says "significance is lowest here" (`DIA:187`).

**S-E: N0 ties or beats W0 on Instacart.**
- The attack: the only same-start comparison shows the start, not the weight, carrying the Instacart lead. The only other same-start evidence (Santander full data) depends on the protocol (`CLAIMS.md:803`). A reviewer will then generalize to the six settings without N0: "your only control says the start does the work; why believe the weight does it elsewhere?"
- A second-order trap: over-reading S-E is also wrong, since N0 starts ln w_j from its own best constant (`THEORY.md:202`), and the uncapped twin is the weakest configuration (`STATS.md:269-273`).
- Who survives best:
  - **DIA.** Its step 5 ("name the start; use a same-start twin where one exists") is exactly what catches it (`DIA:188`).
  - PHE next (the phenomenon is unchanged; the start was only a bound).
  - MEC third (score-level start arithmetic still holds; the start's role in the verdict does not).
  - **D13 last.** The start is its headline and its title names "Start Rule".

Note on S-B, the likeliest registered form (`CLAIMS.md:1000`): "From its weighted prior the weight led its twin in no setting, and the outcome varied by setting." A reviewer reads "varied by setting" as a non-result. That hurts D13 and DIA, whose thesis is per-configuration verdicts, less than PHE and MEC, whose core is result-independent.

| outcome | best | second | worst | why the worst fails |
|---|---|---|---|---|
| S-A | DIA (after the abstract fix; otherwise MEC) | MEC | D13 | "decisive" start; sentence printed three times before the caveat |
| S-D | PHE | MEC | DIA | the method returns a constant verdict |
| S-E | DIA | PHE | D13 | its headline loses its only same-start support |

---

## 5. Ranking by vulnerability (least → most) and the three fixes

1. **Phenomenon-first (PHE), least vulnerable.** Its central value is opened and survives every outcome, and its tiers are labelled at every claim. Its fatal reason (the protagonist is unregistered) is the only one of the four that an evidence fix available before the deadline can remove (C55 (6)). What remains is the relabeling charge and five wording errors (H-2, H-7, H-8, H-9, H-10). **If C55 (6) is not filed, PHE and DIA tie.**
2. **Diagnostic-method-first (DIA).** It absorbs S-A, S-C and S-E best and keeps the tested title. But its fatal reason (an elementary, unvalidated method whose pre-training check is empty where practitioners work) cannot be removed before the deadline, and it collapses under S-D.
3. **Mechanism-first (MEC).** It is the most honest about built-in consequences, but it leads pages 2-4 with the paper's two weakest elements (a telescoping bound and a documented API default). Its mechanism is silent on the headline uncapped collapse and on the registered verdict, and it prints "replication" in the body.
4. **Draft 13 (D13), most vulnerable.** It is measured at −1 in nine blind reviews (`EVIDENCE_PACK.md:65`). The start is its headline, with the registered sentence printed three times before the caveat. Its slippage is metric-level with the opposite sign. It has at least five checkable registration errors and a page budget with no margin.

**The three fixes that reduce vulnerability most across all candidates** (the first two must precede the opening of any sealed Santander, bookmarks or Instacart result):
1. **File C55 (6) and S1 before opening.**
   - C55 (6): a registered descriptive score-level slippage diagnostic for every factorial arm and draw at B60 and B* against the same-configuration twin (median realized share, share stored at 1.0, censoring reported).
   - S1: margin sensitivity at half and double margins, rare-positive denominators and draw SD, supplement only.
   - What it does: moves C-2 and 3.2 from FATAL to MAJOR for PHE and MAJOR to MINOR for the others, pre-empts C-4 and S-A's chance-lead charge, and costs code plus synthetic tests, with no training.
2. **Repair every checkable registration statement before opening, then print the registration minimally.**
   - Records: C57; C58 (including the XGBoost intercept, the C54 (3) time, the S8:372 label and PREREG_v4 0(iv)); C59 (PREREG_v2 sections 11-12 restored or moved verbatim with a post-result label); C55 worded for the chosen table.
   - Hygiene: no forward citation of an unfiled record; an export gate for the mirror's anonymity leaks; V1-01 printed with every exception.
   - Presentation: one teaching sentence in the body and the ledger in the supplement.
   - What it does: removes D-11, D-12, H-10, M-8 and G-8 and the fatal-if-shipped mirror leak.
3. **Confound-first, tier-first wording at every print site, the abstract included.**
   - A free clause "elsewhere start and weight move together" before every copy of the registered start sentence (DIA's abstract needs it most).
   - W0 "starts on the promise" (inserted, not learned).
   - Every uncapped W0 lead with the twin's own-cap value and interval; "(single runs)" in every abstract.
   - Built-in consequences labelled (no capped 1.0; the y ≤ 2x frontier); rare-label gaps in positives.
   - Caplin described as passing, with JET 2025 cited; the XGBoost intercept scoped to w = n−/n+ in 3.2 with PR #12549 cited as merged, not released; the repeat-purchase baseline in the main table.
   - What it does: limits C-1, C-3, C-5, 3.3 and every S-A attack, which are the only defences available against the confound.

---

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/EVIDENCE_PACK.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/FABLE_NOTES.md, OUTLINE_TEMPLATE.md, RUBRIC_OUTLINE.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/P_draft13.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_13_phenomenon/P.md (all)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_14_diagnostic/P.md (all)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_15_mechanism/P.md (all)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_07_theory/THEORY.md (all)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_06_claim_evidence/CLAIMS.md (lines 1-135, 673-1110; headings of the rest)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_08_experiment_stats/STATS.md (all)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_09_literature/NOVELTY.md (lines 1-470, 595-612)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_10_ecir_corpus/ECIR_CORPUS.md (lines 1-40, 193-260, 312-420, 484-493)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_02_boundary/BOUNDARY.md (instruction block and table, lines 1-80)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_04_prereg/ANCHORS.md (grep for V2-01..V2-08 only, to check verbatim claims)
- C:/dev/oss-d13/publications/ecir/main.tex (lines 71, 78-90, 116-133, 155, 173, 183, 197, 202, 224-235, 251-276)
- C:/dev/odds-shift-slippage/prereg/PREREG_v2_capsel.md (lines 100-120, sections 11-12)

## Sources NOT read
- `fable_stage1/packs/w3_blind/` and every Wave 3 reviewer or comparator folder: NOT ACCESSED (deliberately, per the task; only the folder name was seen in a directory listing).
- W0-01 BASELINE.md, W0-03 ASSETS.md, W1-05 AUDIT.md, W1-11 FIGURES.md, W1-12 REPRO.md: NOT ACCESSED directly; their findings were used through the EVIDENCE_PACK digest (lines 48-123).
- The rest of CLAIMS.md Matrix A rows (136-672) and the ECIR deep-survey table rows: NOT ACCESSED (the summaries sufficed).
- supplement.tex, supplement_extra.tex, main.pdf, the mock PDFs, the briefing units, and PREREG_v1/v3-v6 beyond what the audits quote: NOT ACCESSED.
- The public web: NOT ACCESSED in this session. The library defaults (no leaf-step cap by default) and the XGBoost/LightGBM facts come from THEORY.md and NOVELTY.md, which fetched them.

## Forbidden areas
- Not opened, listed, grepped or previewed: `fx_results/`, `fx_logs/` (any file), `fx_display_real_partial/`, the Drive `eb_results/factorial/`, any msc-thesis folder named *factorial*, and any file printing PREREG_v4-v6 Santander, bookmarks or Instacart results or the PREREG_v6 (a) sqrt benchmark runs.
- Near misses (metadata only): `ls` of `fable_stage1/packs` and `fable_stage1/agents` showed folder names, including `w3_blind` and `codex_ping`, which were not opened. The grep of `prereg/` touched only PREREG_v2_capsel.md and deviations.md, both CONTENT_ALLOWED.
- No sealed fact is used. The only factorial facts are registered designs and the opened-benchmark statements quoted from draft 13's text.

## Confidence
Medium-high. Every attack cites an audit line, an outline line or a draft line, and three verbatim claims were checked against the registration anchors. The rankings and the "best survivor" calls are judgments of how a strong reviewer weighs these items, not measurements; none was blind-tested.

## Biggest concern
Every candidate, including the three redesigns, still hands a hostile reviewer the same two sentences: "start and weight are confounded on six of seven settings, with one Instacart cell below a trivial baseline" and "the registered experiment never measures the paper's central quantity". The first cannot be fixed before the deadline. The second can be fixed only by filing C55 (6) (and S1) **before the first sealed result is opened**, and the machines are expected to finish around 10-01/10-02. If the opening happens first, the phenomenon- and mechanism-first architectures lose their only evidence-level repair, and the redesign reduces to a re-ordering that the nine blind reviews of drafts 11-13 suggest will not move the verdict (clarity 2 → 3, overall still −1). A smaller, concrete concern: the three new outlines introduce checkable errors of their own (H-9, H-10/M-8, G-2, G-8, H-18/M-12). A redesign sold as "honest" cannot print a false "two to five times" or omit a registration exception that the old draft's audit had already found.
