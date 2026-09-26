# W1-08 Experiment and Statistics Auditor: constants, uncertainty, additional experiments

Agent W1-08, Stage 1, 2026-09-26. The audit was read-only. No training, analysis, aggregation or fill script was run, and no sealed file was opened. Incident report: none. The only computations were reading stored values from the OPENED PREREG_v2 result files (`C:/dev/capsel_run_2026-09-24/run1_*.json`) and doing arithmetic on printed numbers. Where a number comes from such arithmetic, it is marked "(arithmetic)".

Vocabulary used below:
- **Fixed-model interval**: a paired cluster bootstrap over test rows, with both trained models (and their calibrators) held fixed.
- **Training-draw spread**: how a statistic varies when the models are retrained on row subsamples.
- **Label spread**: how a statistic varies across labels within one run.

Terms and tiers follow COMMON_RULES sections 4-5. Draft 13 means `C:/dev/oss-d13/publications/ecir/`. `main.tex` is cited as `main:line` and `supplement.tex` as `supp:line`; `supplement_extra.tex` is inlined into supplement.tex at lines 323-958, with two trivial differences.

## 0. Ten findings to read first

1. **Fixed-model intervals are much narrower than training variation, wherever training variation was measured.** Standard deviation (SD) of Δ over five 90% draws, against the mean within-draw bootstrap standard error (SE):

   | setting | SD of Δ over draws | mean within-draw SE | ratio |
   |---|---|---|---|
   | Santander LightGBM | 0.0030 | 0.00058 | 5.2× |
   | XGBoost | 0.00105 | 0.00053 | 2.0× |
   | W0 control | 0.00044 | 0.00037 | 1.2× |
   | Instacart | 0.0002 | 0.0005 | 0.4× |

   Sources: `run1_santander_lgbm.json` /summary_A and /summary_W0, `run1_santander_xgb.json` /summary_A, supp:694. Two 90% draws also share 81% of the rows, so even their spread understates the variation a new training sample would produce. For smooth statistics the delete-d jackknife scales the spread across subsamples of fraction f by f/(1-f) in variance: 9 for 90% draws, 1 for 50% draws. So the factorial's 50% draws are the interpretable ones.

2. **The draft already contains a counterexample, but only in the supplement.** On Instacart at c = 5:
   - Full-data slippage is -0.002, with a fixed-model 95% interval of [-0.0030, -0.0002], below zero (`\nISmdsFiveslipCi`, supp:608).
   - All five PREREG_v2 training draws give +0.0011 to +0.0014, the opposite sign (supp:694; `\nDrawSlipIcMin`/`Max`).
   - Table 1 prints -0.002 (main:149) with no caveat.

3. **The variation of metric-level slippage comes from its reference, the shifted twin.** At Santander LightGBM c = 0.3, across draws:
   - the raw gap (twin minus weighted) moves only between 0.097 and 0.099;
   - the promised shift moves between 0.245 and 0.283;
   - slippage moves between -0.184 and -0.148.

   The median over draws is also non-monotone in the cap: -0.164, -0.036, -0.032, -0.150, -0.086 at c = 0.3, 0.7, 1, 2, 5 (`run1_santander_lgbm_draw_slippage.json` /over_draws_by_cap). This is a statistical argument for defining slippage at the score level (EVIDENCE_PACK A3).

4. **The registered start control's R3 is at the edge of the margin, and its direction depends on the protocol.**
   - Deployment protocol: the largest 90% upper bound of N - W0 is 0.00487 against ε = 0.005 (draw 3). Every interval excludes zero, with the twin ahead by 0.0032 to 0.0042.
   - Test-split protocol: W0 is ahead in 4 of 5 draws (-0.0012 to +0.0003), and one interval excludes zero on W0's side (draw 1: [-0.0021, -0.0003]). Source: `run1_santander_lgbm.json` /W0.
   - At ε = 0.0045 the category would be R5, not R3.

5. **W0's uncapped full-data "lead" is a lead over a weak uncapped twin.**
   - Santander: N - W0 = -0.0058 [-0.0068, -0.0048] (main:155, "just over the registered margin"). This lead is smaller than the uncapped twin's own shortfall to the capped twin: calibrated deployment N is 0.8183 uncapped against 0.8277/0.8280 at c = 2/5, while W0 is flat at 0.8236-0.8244 over c = 1, 2, 5 and uncapped (refutation_claude.md:32, RECONCILED.md:723).
   - Instacart shows the same pattern: N is 0.2565 uncapped against 0.2979 at c = 5, and W0 is 0.2818/0.2816 (refutation_claude.md:29).
   - The uncapped Santander N0 is trained and was never scored.

6. **Santander rare-tercile recall is a count over about 150 test positives of 8 labels** (deployment; 99 under the test split). This is read from the granularity of the opened values: every deployment value is k/150 and every test-split value is k/99.
   - The margin 0.02 is three positives; main:235 says so ("about three Santander test positives").
   - main:253's "exceeded W0's by 0.007 to 0.040 in every draw" is 1 to 6 positives per draw. The W gaps are 5-8 positives (LightGBM) and 3-9 (XGBoost).
   - PREREG_v2 never bootstrapped this metric (`code/capsel_draws.py:114-116` bootstraps MAP@7 differences only).

7. **The keep-weight rule is asymmetric by construction** (C46 (5), C49; deviations.md:82, 85).
   - It keeps the weight only on R2 for one utility and R2 or R3 for the other; every R5 keeps the twin.
   - Where R3 is out of reach (the four small benchmarks on MAP@7; Santander rare recall with about 150 positives), keeping the weight needs R2 on both utilities. There a kept twin is a default, not evidence that the weight hurt.
   - On corel5k the rare-recall R3 carries no information (no arm recalled any rare positive; supp:807, main:229). That removes the second hurdle, so the verdict rests on MAP@7 alone.

8. **Supplement mislabel, confirmed** (refutation_claude.md:47, 159-161).
   - supp:694 labels P@7, R@7, NDCG@7 and rare-tercile recall of the PREREG_v2 draws "Not registered (dated 2026-09-21)". But PREREG_v2_capsel.md:62-63 registers them as direction-only secondaries.
   - Two registered secondaries are not printed at all: the 2x2 calibration interaction (+0.0145 to +0.0339) and W_cal - N_raw (negative in all 30 draw x protocol cells) (RECONCILED.md:722).

9. **Figure 2's title claim depends on an unregistered display constant.** The title says "from the weighted prior the four Santander ones do [realize 1 ± 0.1]" (main:173). The band is `BAND = 0.1`, set in `publications/shared/make_fig_configmap.py:70`. The four Santander W0 values are 0.93 (`\nStartWzeroRatio*`), inside the band by 0.03. With ± 0.05 the claim reverses.

10. **No new training run is MUST.** The two MUST items only report results that are already computed (Part 3, M1 and M2). The margin sensitivity and the rare-positive denominators are SHOULD, and they must be filed before any sealed factorial output is opened.

---

## Part 1. Constants audit

Classes: registered / theory-derived / library default / validation-selected / data-derived / exploratory / post-hoc. "Inherited" means the value was fixed in the released configuration before any plan, and a plan later adopted it. The machine-readable form of this table is `constants.json`.

| # | Constant | Value | Defined at | Class | How to set it on a new dataset (one sentence) | If there is no answer: action |
|---|---|---|---|---|---|---|
| 1 | K | 7 in every setting | main:96; PREREG_v2_capsel.md:61 ("Kaggle definition"); PREREG_v4_factorial.md:55; FACTORIAL_SPEC.md:37 | data-derived (the Santander competition metric), then registered; Instacart and the benchmarks inherit it | K is the length of the list the application shows, fixed before any run. | For Instacart and the benchmarks K = 7 is inherited, not derived. Limiting wording: "K = 7 follows the Santander benchmark; the factorial reports MAP@3/5/10 descriptively (PREREG_v4:63-67, Supp. S-G)". No new run needed. |
| 2 | w_j | n_-,j/n_+,j on the fitted rows | main:80, 116; PREREG_v2:28; PREREG_v4:41 | theory-derived / library-recommended ("balanced" weight, XGBoost docs), registered | Use n_-/n_+ computed on the fitted rows; it needs no tuning, and its weighted prior is logit 0 for every label. | Note for the start story: with this weight W0 starts every label at logit 0, so "weighted prior" and "common zero start" coincide. Only the √ arm separates them (W0h starts at logit(π̂)/2, PREREG_v6:44). State this. |
| 3 | milder w_j | sqrt(n_-/n_+) | main:235; PREREG_v6:42-51 | registered; the dose and its five settings were chosen after four benchmark results were opened (PREREG_v6:14-19) | A second dose half-way in log scale checks dose dependence; it is not tuned. | Limiting wording: "two doses; the second was added after four benchmark results were opened". |
| 4 | cap grid | {0.3, 0.7, 1, 2, 5, ∞} | main:130, 235; PREREG_v2:43; PREREG_v4:44; first used in the pre-plan cap sweep of 09-07/08 (RECONCILED.md:94) | exploratory origin, registered since PREREG_v2 | Use a log-spaced grid whose 2Tηc spans from below the smallest to above the largest ln w_j, plus uncapped. | A true rationale can be stated after the fact. At T = 60, 2Tηc is 1.8 / 4.2 / 6 / 12 / 30 nat against Santander ln w_j of 4.36-15.93 (PREREG_v3_rpop.md:27; arithmetic). So the bound binds every label at c ≤ 0.7 and none at c = 5. Say this is a rationale found afterwards, not the reason for the choice. |
| 5 | selected caps | c = 2 Santander (LightGBM and XGBoost); c = 5 Instacart | main:133; PREREG_v2:20-21; rule T6 at supp:734-750 | validation-selected (registered T6 rule; prior information seen, C22 at deviations.md:58) | Select the cap on the validation-period raw MAP@K of each arm separately (as PREREG_v4 does), never for one arm and then held for the other. | PREREG_v2 selected for W and held that cap for N and W0 (main:226 says so). The twin's own choice is c = 5 in 5 of 5 draws, and the own-cap secondary is also R1 (0.0162-0.0239). Already disclosed; keep. |
| 6 | trees T | 60 for the released pairs, PREREG_v2 and the Instacart cell; 300/600 at c = 2 (single runs); factorial T_max 600 (LightGBM) / 300 (XGBoost), checkpoints every 60 trees, B* chosen on validation | main:116, 155, 235; PREREG_v2:22; PREREG_v4:45-46; C37 (b) deviations.md:73 | 60: inherited, never tuned (C41 (h), deviations.md:77); 300/600: exploratory; T_max: registered, set by compute; B*: validation-selected | Select T on validation per arm, up to a T_max at which 2Tηc exceeds the largest ln w_j at the smallest cap. | T = 60 itself has no answer; the factorial's B* is the answer, and the text should say so. Check (arithmetic): at T = 600 LightGBM, 2Tηc = 18 nat at c = 0.3 (> 15.93), so B* can reach the full shift at every cap. At XGBoost T_max = 300, 2Tηc = 9 nat at c = 0.3 (< 15.93), so the bound still binds there. Add a limiting clause. |
| 7 | η | 0.05 | main:116; PREREG_v2:22; PREREG_v4:44 | inherited (LightGBM's default is 0.1, XGBoost's 0.3); never tuned | Fix a small η (≤ 0.1) and select T; η enters Theorem 1 only through Tηc. | No η sensitivity exists. Limiting wording: "stated for η = 0.05; Theorem 1 depends on η only through Tηc". |
| 8 | step budget | Tηc (the cap acts before η) | main:96, 164 (Theorem 1(b)); C41 (q) at deviations.md:77 | theory-derived | Computed, not set. | None. |
| 9 | ε, MAP@7 | 0.005 in every setting | main:114, 224, 235; PREREG_v2:86-87; PREREG_v1.md:36; PREREG_v4:76-77 | registered, stated as "practical resolution ... not noise-derived" (PREREG_v2:86-87; main:224). It was first fixed in PREREG_v1, where the author noted it matches 2 × the training-draw SD of the repaired weighted arm (0.0057) | Fix it before any run as the smallest MAP@K change that would change a deployment decision, then check that the test set can resolve it (R3 needs SE < ε/1.645). | Sensitivity analysis (Part 3, S1). Print the relative size: about 0.6% of Santander's calibrated MAP@7 and about 1.7% of Instacart's (arithmetic); it varies on the benchmarks. Print the PREREG_v1 noise trace too. |
| 10 | ε, rare | 0.02 recall@7 | main:235; PREREG_v4:77-78 ("three positives of Santander's rare tercile ... not a single hit or two") | data-derived on Santander (3 of about 150 rare-tercile test positives), registered, applied unchanged to settings whose denominators differ by orders of magnitude | Set ε = k/P_rare with k = 3 positives and P_rare the rare tercile's test positives, and report P_rare. | Print P_rare per setting (the factorial output stores `n_rare_positives`, `code/factorial_analysis.py:307`) and the margin in positives. Limiting wording for Instacart (0.02 is many positives there) and corel5k (no positive recalled). |
| 11 | rare tercile | the L//3 labels with the lowest training prevalence; micro recall@7 over their test positives | main:235; PREREG_v2:62-63; PREREG_v3:56-59; PREREG_v4:60; FACTORIAL_SPEC.md:39-41; `code/capsel_draws.py:232-233`; `code/factorial_analysis.py:122, 200-203` | registered convention, inherited PREREG_v2 → v3 → v4; the tercile itself is arbitrary | Take the rarest third by training prevalence, use micro recall, and report the number of labels and of test positives. | Santander: 8 labels, about 150 positives (deployment) / 99 (test split). Tail cuts other than the tercile were not studied: limiting wording. |
| 12 | draw fraction | 90% (PREREG_v2, P4); 50% (factorial) | main:124, 226, 229, 235; PREREG_v2:33-36; PREREG_v4:47-48; supp:320 | 90%: inherited from the pre-plan seed draws (PREREG_v2:35-36: "masks equal those of the released uncapped draws"), registered; 50%: registered design | Use half-samples: for smooth statistics their spread approximates full-sample training variability (delete-d factor 1), while 90% draws understate it (variance factor 9). | Wording. main:235 "any two share a quarter of the rows" should read "a quarter of the full training rows (half of each draw's)". main:226's 81% is of the full rows (90% of each draw's). State the understatement for 90% draws. |
| 13 | number of draws | 5 (PREREG_v2, factorial); 6 uncapped (P4: 3 pre-existing + 3 new) | PREREG_v2:34; PREREG_v4:47; PREREG_v1:122-125; C27 at deviations.md:63 | registered; set by compute | Use at least five half-samples, read as a robustness label: with five independent draws, "the same sign in every draw" has probability 1/16 (two-sided) under a symmetric null. | Already "no test across draws" (main:224). Add the 1/16 fact, or say "a robustness label, not a test". |
| 14 | calibration protocol | deployment (fit on the validation period, apply to test; PREREG_v2 primary and the factorial) and test split (a fixed 30%/70% split of the test rows, `default_rng(42)`) | main:114; PREREG_v1:32; PREREG_v2:51-57; PREREG_v4:58-59 | deployment: registered primary; test split: the earlier protocol, registered primary only in PREREG_v1 | Calibrate on a held-out period that precedes the test period (the deployment protocol). | The test split shares customers: 47% of evaluation rows share a customer with a calibration row (main:269; T3 +0.0004). The start-control direction flips with the protocol (finding 4; supp:604). Name the protocol wherever a start result prints; the body should use deployment only. |
| 15 | categories and interval levels | R1-R5; 95% intervals for R1 and stable R2; 90% for R3; b = range when n ∈ {3, 4} | main:224; PREREG_v2:85-95; `code/capsel_draws.py:134-161`; C45 and C51 (5) at deviations.md:81, 87 | registered | Keep the rule; before any run, check from the expected SE whether R3 can be reached. | R1's "more than the margin" is a point-estimate condition (the interval need only exclude zero). R3 is a per-draw two one-sided test (TOST) at 5% per side. Nothing controls error across draws or across the roughly 100 cells. Say so once. |
| 16 | realized-share band | 1 ± 0.1 | main:173 (Figure 2 title and caption); `publications/shared/make_fig_configmap.py:70` (`BAND = 0.1`) | post-hoc display constant | None: it is a display guide. | Remove it from the claim (finding 9): print the values (W0 0.93; default start at most 0.75) instead of "realizes 1 ± 0.1", or keep the band as a guide only. |
| 17 | saturation / tie | score stored at exactly 1.0 in float32 (margin ≥ about 17.33 nat) | main:114, 128; supp:385; C9 at deviations.md:36 | representation-derived (float32 storage) | Count cells equal to the storage maximum and state the precision; no threshold is needed. | The supplement uses five other thresholds: q ≥ 1-1e-3 (supp:212, 225); 1-1e-9 (supp:258, 663); inner cells in (1e-6, 1-1e-6) (supp:314); "strictly inside (0,1)" (T4, supp:716); more than 1% of cells (T5 supp:732; PREREG_v1:62). Add one sentence in S8 on why each differs. |
| 18 | bootstrap | B = 2000, percentile, seed 42. Clusters: customers (Santander), users (Instacart, one row per user), rows (benchmarks). Models and calibrators fixed | main:114, 241; PREREG_v1:35; PREREG_v2:70-74; PREREG_v4:61; `code/capsel_extra.py:121-129` (the full-data W0 contrasts use the same `compare()`) | registered; B is conventional | Resample the unit that links test rows (customer, user, session), with B ≥ 2000. | Always write "test rows resampled, models fixed". Customer versus row resampling changes little (24 of 24 verdicts kept, supp:625). |
| 19 | keep-weight rule | Keep W if it is R2 on one utility and R2 or R3 on the other; otherwise keep the twin; undecided if a comparison is incomplete | main:229, 255; fx_text.tex:45, 53; C46 (5), C49, C50, C51 (4), C53 at deviations.md:82, 85, 86, 87, 89 | registered through deviations: C46 before any factorial result; C49-C53 after the four benchmark results and before any other | Fix the two utilities and margins first, then apply the rule mechanically. | Asymmetry (finding 7; Part 2.3 (c)). Limiting wording: "the twin is the default; where a margin cannot be resolved, a kept twin is not evidence against the weight". |
| 20 | learner configuration | LightGBM: 31 leaves, at least 20 rows per leaf, no row or feature subsampling, seed 42. XGBoost matched to it: lossguide, 31 leaves, max_bin 255, reg_lambda 0, min_child_weight 1e-3 | main:116; PREREG_v2:22-24; supp:452; PREREG_v1:45-65 (XGB-default check, reading D) | library defaults for LightGBM (apart from T and η); XGBoost matched to LightGBM rather than at its own defaults, with a registered defaults check | Keep library defaults, except T (selected) and a fixed small η. | "One seed" is moot. Without subsampling the booster is deterministic given the rows (bit-identical across thread counts, C52 (3), deviations.md:88). It is not deterministic across machines for saturating arms (C33 (b), deviations.md:69: up to 0.17 in probability; C34: 35% of cells differ). Limiting sentence, Part 3 D4. |
| 21 | benchmark selection | PREREG_v4: the four MULAN sets with the most labels among those whose earlier run took under 1,200 s (corel5k, bibtex, corel16k001, enron). PREREG_v5: MULAN sets with ≥ 100 labels and ≥ 10,000 test rows (bookmarks) | main:235; PREREG_v4:34-37; PREREG_v5:31-34 | registered. The v4 rule is set by compute; the v5 rule by size, filed after mocks showed R3 unreachable (PREREG_v5:16-19) and before any v4 result was read | Choose by a pre-stated size rule that makes the margin resolvable (test rows such that the expected SE < ε/1.645), not by runtime. | Limiting wording: "the four sets chosen by runtime cannot resolve the margin; bookmarks was added for that, before any result". |

Further constants a reviewer may ask about (short form):

| # | Constant | Value | Defined at | Class | New-dataset rule / action |
|---|---|---|---|---|---|
| 22 | evaluation rows | rows with at least one positive. Santander: 73,495 of 2,538,132 test rows (deployment), 51,403 (test-split evaluation) | `code/capsel_draws.py:63-67`; PREREG_v2:61; `run1_santander_lgbm.json` /draws/*/n_rows_with_positives | data-derived convention (Kaggle) | Print the N of rows that enter MAP@K; the body never does. |
| 23 | tie rule | stable argsort, ties broken by label column index; sensitivity over 5 permutations | main:96; PREREG_v1:34 | registered | The uncapped weighted raw MAP@7 moves between 0.095 and 0.117 over five label orders (C19, deviations.md:46; supp:752), so the uncapped slippage moves by about 0.02 (arithmetic). Column order is the mildest. Print it beside Figure 1. |
| 24 | prior fallback | training prevalence for labels whose calibration rows hold one class | main:114; PREREG_v2:52-54 | registered protocol | Keep; report the number of dead labels (2-3 on Santander). |
| 25 | Instacart label set and cell | top 4,000 products; one factorial cell, uncapped, 60 trees | main:116, 235; PREREG_v4:38-40 | set by compute | Limiting wording (main:267 already has it). |
| 26 | Instacart sensitivity ε | 0.0015 | PREREG_v1:36 (2 × seed SD); PREREG_v2:100 | noise-derived | Already reported (R1 holds at it; supp:694). |
| 27 | G3a tail constants | the 8 rarest labels; PSP A = 0.55, B = 1.5; P@7 margin 0.001; α ∈ {0, 0.1, ..., 1} | PREREG_v1:102-107; C1-C3, C6 at deviations.md:28-33 | registered | Keep as registered. |
| 28 | the "half" thresholds | T4: realized share ≥ 1/2 and half of the twin's lead; collapse: under half of the unweighted MAP@K | supp:716 (T4); supp:540 (collapse) | T4 registered; collapse post-hoc (its sensitivity at 0.3/0.7/0.9 is printed) | Keep; label them. |
| 29 | benchmark splits | factorial: 60/40 fit/validation, seed 42; bookmarks: 70/30 train/test | PREREG_v4:49; PREREG_v5:33-34 | registered | Keep. |

---

## Part 2. Statistics and uncertainty of the central results

### 2.1 One row per family of central results

| Family (tier) | Unit of analysis and N | What the interval or spread is, and whether the draft names it correctly | Effect size reported? | Significance claim and the test behind it | Overlap | What a reviewer will attack | Honest wording |
|---|---|---|---|---|---|---|---|
| **F1 Uncapped decomposition** (Fig. 1; Table 1 uncapped rows; main:124-128, 145-147). T3 full-data run; the six-draw share is P4, registered descriptive (T2) | Test rows with a positive. Santander: 73,495 rows for raw and what-if; calibrated bars on the 51,403 test-split evaluation rows; 24 labels. Instacart: 131,209 users; 4,000 labels. One full-data run per pair, plus six 90% uncapped draws (Santander LightGBM) | Only a range over six 90% training draws: share 18-23%, slippage +0.49 to +0.64. That is a training-draw spread. The share is registered (P4, PREREG_v1:120-125); the slippage range is a re-aggregation dated 09-21 (C41 (q)). There is no fixed-model interval. **Named correctly** (main:124: "over six 90% training-row draws"). Not said: the draws overlap by 81%, and three of them informed the expectation (supp:788) | Yes: 0.162 promised, 0.529 slippage (MAP@7 points), shares, and 16.6% / 19.4% / 11% of cells stored at 1.0 | None. "Loses more than predicted" is a sign statement that holds in 6 of 6 draws | 90% draws, 81% shared | (i) The slippage size depends on the tie order: weighted raw MAP@7 is 0.095-0.117 over five label orders, and column order is the mildest. (ii) "The XGBoost pair repeats the split" (main:128) is one run of another library. (iii) The metric-level size is dominated by the shifted-twin reference (finding 3) | "In six overlapping 90% training draws, the uncapped weighted arm lost 0.49 to 0.64 MAP@7 more than the shifted twin predicts (column-index tie order; other label orders make the loss deeper). One XGBoost run splits the drop similarly." |
| **F2 Capped realized share and slippage intervals** (main:130, 133, 148-150, 173; supp:608-623). T3 single runs; draw-level slippage is descriptive and was fixed before T_a (C42 (j)) | Realized share: the label is the unit (24 or 4,000 labels), each label's median over cells inside (0, 1). Slippage: the 51,403 test-split evaluation rows (Santander), fixed-model bootstrap over customers or users. There are 11 capped settings with a twin (8 Santander, 3 Instacart), one run each. PREREG_v2 draws: 5 × 90% at c = 2 (both libraries) and c = 5 (Instacart), and Santander LightGBM at all five caps | Realized-share bars are the IQR over labels, a **label spread**. **Named correctly**: main:173 "a spread, not uncertainty". The slippage interval is **fixed-model**; **named correctly**: main:130 "resamples customers or users with both models fixed". Draw ranges exist but are used only in S8 | Yes: realized share 0.19-0.75 (default start), 0.93 (W0); slippage -0.026 to -0.217 | "Every slippage interval below zero" (main:130) is fixed-model, and the count was chosen after the results (disclosed at main:130, 271) | Draws: 81% | (i) A fixed-model interval excluding zero does not give a reproducible sign: Instacart c = 5 (finding 2). (ii) Metric slippage is not monotone in the cap. (iii) The realized share discards cells at 0 or 1, which censors the uncapped arms | "On Santander the weighted arm lost less than the shifted twin predicts at every cap, in the full-data run and in each of five 90% training draws (LightGBM; XGBoost at c = 2). On Instacart at c = 5 slippage is near zero, and its sign differs between the full-data run and the draws." (Supported: LightGBM 25 of 25 draw × cap cells negative, `\nDrawSlipSlgbmCapsAllNeg` = 5 of 5 caps.) |
| **F3 Full-data W0 leads** (Table 1, W0 columns; main:155; supp:600-606). Santander uncapped and c = 2: registered secondary contrasts, descriptive (PREREG_v2:48-49, 100), computed before T_a (C41 (a)). Instacart: unregistered, dated (C40 (c)) | Rows with a positive (deployment). Santander 73,495 rows, customer clusters (about 1.08 rows per customer, supp:625); Instacart users. One run per setting | Fixed-model interval, printed only in S8 (`\nStartWzeroDeltaZeroUncLgbm` = -0.0058 [-0.0068, -0.0048]); the body prints points. Labelled "single full-data runs" (main:155, 269), which is correct. But "just over the registered margin" and "five times the margin" set a single-run point against a margin whose registered use needs at least three draws (n < 3 gives "incomplete", `capsel_draws.py:137-138`) | Points only | None claimed; the 95% interval of the Santander lead includes the margin | none | (i) It is a lead over an uncapped twin that trails the capped twins by more (finding 5). (ii) The interval straddles the margin. (iii) Under the test-split protocol the lead is -0.0072. (iv) The uncapped N0 exists and was never scored | "Uncapped, W0 scored 0.0058 MAP@7 above an uncapped twin (one run; that twin is itself about 0.01 below the capped twins). At the selected cap the twin led W0 by 0.0035." |
| **F4 PREREG_v2 draws** (main:224-226; supp:671-694). T1 (the W0 control is T2) | Unit: the training draw, 5 × 90% per setting. Within a draw: 73,495 rows (Santander, customer clusters) or Instacart users | A within-draw fixed-model 95%/90% interval, used only inside the rules; SD over draws and mean SE reported as descriptive (supp:694). **Named correctly** ("These ranges vary only the training draw", supp:694; main:114). But supp:671, 675, 694 call it the "registered replication", although the draws come from one training set and the effect was already seen on the full data (disclosed) | Ranges in the body; medians in S8. Δ is 0.0164-0.0242 (LightGBM), 0.0150-0.0176 (XGBoost), 0.0390-0.0395 (Instacart). That is about 2-3% of the calibrated MAP@7 on Santander and about 13% on Instacart (arithmetic) | None: "significant" and "confirmed" are barred (PREREG_v2:99) | 81% | (i) Overlap. (ii) Only five draws. (iii) One period. (iv) SD 5 × SE (Part 2.2). (v) The W0 R3 is at the edge and flips with the protocol (finding 4). (vi) The cap was chosen for W and held for N and W0 | "In each of five 90% subsamples of one training set (any two share 81% of the rows), the twin led by 0.016-0.024 (Santander LightGBM). The spread across subsamples was five times the within-subsample bootstrap error." Start control: "W0 stayed within the margin in every draw, the twin ahead in each under the deployment protocol, W0 ahead in four of five under the test-split protocol." |
| **F5 Factorial categories** (main:224, 229-251; supp:807-863). T1, sealed | Unit: the draw, 5 × 50% (pairwise a quarter of the full rows). About 100 categories: 7 settings × {W, W0} × {B60, B*} × 2 utilities = 56, plus the Instacart cell (W, W0, N0 × 2), plus the √ arm (5 × 2 × 2 × 2 = 40) (arithmetic) | Per-draw fixed-model interval (Fig. 3, main:241, correctly named); mean SE in S-I (C46 (3), C54 (4)). The SD over draws is not planned for print | **Not in the body**: Table 3 codes the results as words. Medians are in S-F; the Table 3 prototype V1 would add means (table3 REPORT.md:37-50) | None, and no multiplicity control | 25% of the full rows | (i) Categories without effect sizes. (ii) About 100 cells with "every draw" language and no error control. (iii) B* is chosen on the full-data validation rows but evaluated on retrains with half the rows. (iv) R3 is out of reach on the four benchmarks. (v) The Santander full-fit 60-tree cells repeat earlier arrays (RECONCILED B2) | See Part 2.3 (c)-(d) |
| **F6 Rare-tercile recall** (main:235, 253; supp:694). PREREG_v2: registered direction-only secondary (T2). Factorial: co-primary (T1). Full-data values: T3 | Unit: the rare-tercile test **positive** (micro recall), not the row. Santander: about 150 positives (deployment) / 99 (test split) over 8 labels. Instacart: 1,333 labels, much larger denominator. corel5k: no positive recalled | PREREG_v2: **no interval** (this metric was not bootstrapped). Factorial: a ratio bootstrap (`code/factorial_analysis.py:295-316`). main:253 labels it "Descriptive", which is correct. supp:694 wrongly says "Not registered" | Recall differences, never in positives | None | as the draws | Differences of 1 to 8 positives described as holding "in every draw". Also the T = 300/600 rare gaps (0.040 / 0.027) are 6 / 4 positives (arithmetic from 0.680 vs 0.640 / 0.653) | "Of the about 150 test positives of the eight rarest Santander labels, the calibrated twin recalled 1 to 6 more than W0 and 5 to 8 more than W in each draw (descriptive)." |
| **F7 R-POP** (main:253, 276; supp:790-805). T1 (PREREG_v3), direction only | Unit: the row's list on raw scores. Santander: 73,495 rows (about 514,000 slots, arithmetic). One full-data run per setting | No interval. The criterion is a strict direction, with no effect-size threshold, measured once (PREREG_v3:100-105, 121-123). "A small effect" (main:253) is correct | Yes: ARP +1.7%; the twin's rarest-third share is 0.06% of slots, the inverse's 0 | "Registered check ... measured" is correct; there is no test | none | A single-run direction criterion, applied to a deterministic transform (INV) of a fixed model, passes for any non-zero effect. About 300 of 514,000 slots are at stake (arithmetic) | "As Theorem 1(c) predicts, subtracting ln w_j raised the mean prevalence of the listed labels by 1.7% and removed the rarest third's few slots (0.06% of the twin's). Registered direction, single run, no interval." |

### 2.2 Fixed-model versus training variation (all values read from the opened PREREG_v2 files)

| Comparison (Santander unless named) | Range of Δ over 5 draws | SD over draws | Mean within-draw SE | SD / SE |
|---|---|---|---|---|
| LightGBM N - W, deployment | 0.0164 to 0.0242 | 0.0030 | 0.00058 | 5.2 |
| LightGBM N - W, test split | 0.0148 to 0.0226 | 0.0031 | 0.0007 | 4.4 |
| XGBoost N - W, deployment | 0.0150 to 0.0176 | 0.00105 | 0.00053 | 2.0 |
| XGBoost N - W, test split | 0.0130 to 0.0143 | 0.00048 | 0.00065 | 0.7 |
| Instacart N - W, deployment | 0.0390 to 0.0395 | 0.0002 | 0.0005 | 0.4 |
| LightGBM N - W0, deployment | 0.0032 to 0.0042 | 0.00044 | 0.00037 | 1.2 |
| LightGBM N - W0, test split | -0.0012 to +0.0003 | 0.00054 | 0.00049 | 1.1 |
| LightGBM W0 - W, deployment | 0.0124 to 0.0200 | 0.0030 | 0.00052 | 5.8 |
| LightGBM capped slippage, per cap (c = 0.3 / 0.7 / 1 / 2 / 5) | width 0.036 / 0.032 / 0.013 / 0.004 / 0.003 | – | – | driven by the promised shift, not the raw gap (finding 3) |

How to read this table:
- Where the weighted arm is near a steep region (default start, capped LightGBM), training variation dominates. The 5.2× ratio comes mostly from draw 4 (0.0164 against 0.0215-0.0242 for the others).
- A single full-data point therefore needs both components: SE_total² ≈ SE_fixed² + SD_train². Here SD_train is the SD over independent training samples, which 90% draws understate by about a factor of 3 in SD (delete-d, smooth-statistic heuristic).
- Example: the uncapped W0 lead of 0.0058 against ε = 0.005. With SE_fixed ≈ 0.0005 and SD_train ≈ 3 × 0.00044 ≈ 0.0013 (the c = 2 value; uncapped is unknown), the lead exceeds the margin by about 0.6 SE (arithmetic). "Just over the margin" is therefore not resolved.

### 2.3 Specific issues

**(a) "R3 rarely reachable on small benchmarks": correct, disclosed before the results, and it should be quantified.**
- Sources: C46 (3) (deviations.md:82), PREREG_v5:16-19, main:224, S-I (supp:852).
- Condition: R3 needs |Δ_s| + 1.645·SE_s < ε in every draw. With Δ ≈ 0 this means SE < 0.0030 for MAP@7, and SE < 0.012 for rare recall at ε = 0.02.
- With a per-row SD σ of AP differences, SE ≈ σ/√n_test (arithmetic):
  - For corel5k (500 test rows), R3 needs σ < 0.067.
  - For bibtex (2,515 rows), σ < 0.15.
  - For bookmarks (at least 10,000 rows), σ < 0.3, so R3 is reachable.
- On Santander rare recall (about 150 positives, margin = 3 positives), R3 is also practically out of reach. So "rarely reachable" holds for the Santander co-primary utility too; the draft says this only for the benchmarks.
- Exception: a degenerate R3 when no arm recalls anything (corel5k rare). The draft discloses it (main:229; supp:807).
- Suggested sentence: "R3 needs every draw's 90% interval inside the margin. It is out of reach where the test set is small (the four benchmarks on MAP@7, Santander's rare tercile with about 150 positives), so there a near-zero difference prints as R5 and the rule keeps the twin by default."

**(b) The 0.005 margin's rationale.**
- main:224 says it "was set as the resolution a keep-weight decision needs, not derived from noise" (PREREG_v2:86-87). A reviewer will find this unanchored, for three reasons:
  1. No external anchor is given.
  2. One absolute value is applied to settings whose calibrated MAP@7 runs from about 0.26 (Instacart) to 0.83 (Santander).
  3. The records hold a noise anchor that the paper does not use: PREREG_v1:36 notes that 2 × the training-draw SD of the repaired weighted arm (three 90% draws) is 0.0057 on Santander.
- Honest wording: "0.005 MAP@7 (about 0.6% of Santander's calibrated MAP@7) was fixed before the runs as a decision resolution. On Santander it is close to twice the training-draw SD of the calibrated weighted arm (PREREG_v1). It is not an equivalence bound."
- Pair this with the margin-sensitivity table (Part 3, S1).

**(c) The keep-weight rule's asymmetry** (finding 7).
- Suggested sentence: "The rule makes the twin the default. Keeping the weight needs a lead on one utility and no loss beyond the margin on the other. Where a margin cannot be resolved, only a lead on both utilities keeps the weight."
- This is a property of the rule, fixed before the results (C46 (5)). Stating it is safe under every scenario from S-A to S-E.

**(d) Multiplicity and "every draw".**
- There are about 100 factorial categories with no error control. Five-of-five same-sign draws has probability 1/16 even under independence and a symmetric null.
- Suggested sentence (main:224, after "There is no test across draws."): "The categories are robustness labels, not tests, and no error rate is controlled across the settings, arms, budgets and utilities."

**(e) Protocol dependence of the start results.**
- Deployment: the twin is ahead of W0 in every PREREG_v2 draw.
- Test split: W0 is ahead in 4 of 5 draws.
- Full data at c = 2 and 5: N0 - W0 is beyond the margin in W0's favour under the test split only (supp:604; RECONCILED B5).
- Every start sentence in the body should carry "(deployment protocol)".

**(f) Single run versus registered draw, Sections 1-6.**

| Place | Current text | Status | Fix |
|---|---|---|---|
| main:84 (Introduction) | "From the default start our boosted pairs miss that prediction: uncapped ... capped ..." | single full-data runs, with P4 draws behind the uncapped part; not labelled | add "(single runs; the uncapped part over six training draws)" |
| main:128 | "The XGBoost pair repeats the split." | one run | "One XGBoost run splits the drop similarly." ("repeats" is close to "replication") |
| main:128 | "On Instacart the promised shift accounts for 32%" | one run, unlabelled | "(one run)" |
| main:130 | "in all 8 Santander runs ... (every slippage interval below zero)" | single runs, fixed-model intervals; count chosen afterwards (labelled at the end of the paragraph) | Replace with the draw result (Part 3, M2) |
| main:149 | Table 1 Instacart capped slippage -0.002 | single run; the sign reverses in the draws | footnote or caption clause (finding 2) |
| main:155 | "just over the registered margin", "five times the margin" | single-run points against a registered margin | "(one run; its 95% interval [-0.0068, -0.0048] includes the margin)"; drop "five times" |
| main:183 | 4 of 11, 83%, 2 of 11 | single runs; counts chosen afterwards (disclosed only at main:271); 83% is computed | "(single runs; counts chosen after the results)"; reword 83%, see (g) |
| main:195 | AUC ranges, "the gap is unresolved" | single runs; row bootstrap with models fixed | "(single runs)" |
| main:202 | "in our runs that reversed two verdicts" | single runs called "verdicts", the word used for registered decisions | "reversed the sign of two single-run comparisons". Better: cite the registered interaction, positive in every draw (Part 3, M1) |
| main:226 | PREREG_v2 R1, R3 | T1 / T2; labelled | add "under the deployment protocol" |
| main:253 | rare-label gaps "in every draw" | registered direction-only secondary, labelled "Descriptive" | give the counts in positives (F6) |
| main:276 (Conclusion) | "it nearly realizes the shift on Santander" | single run, unlabelled here | "(single full-data runs)" |
| supp:671, 675, 694, 788, 917, 928 | "registered replication", "stability replication" | draws from one training set; P4 includes three pre-existing draws | "registered repeated-draw comparison"; P4: "stability check over six draws" |
| supp:327, 330, 504 | "seed replications of the MLP pairs" | one run per seed | "retrains with two further seeds" |

**(g) Numbers in draft 13 that are computed rather than observed.**

| Number | Where | What it is | Suggested label |
|---|---|---|---|
| 83% of Santander label pairs at c = 0.3 | main:183 (`\nSmdsPointThreePairsBeyondBudgetPct`) | the share of label pairs with \|ln w_j - ln w_k\| > Tηc = 0.9 nat, computed from the weights (C31, deviations.md:67; the same kind as PREREG_v3:27's 19.6% at c = 2). The ordering "in every row" is guaranteed by Theorem 1(c); it was not measured | "for 83% of the label pairs the log-weights differ by more than Tηc, so Theorem 1(c) fixes their order in every row (a count from the weights)" |
| all 24 labels have ln w_j > 2Tηc at c ≤ 0.7; none excluded at c = 5 | main:130 | arithmetic on metadata (2Tηc = 4.2 < 4.36 = min ln w_j) | "by arithmetic on the weights" |
| 4 of 11 runs spread beyond 4Tηc | main:183 (`\nnSpreadExcl`) | arithmetic on metadata; count chosen afterwards (C31) | as above |
| 81% overlap; "a quarter" | main:226, 235 | design constants 0.9² and 0.5² (C41 (q)) | "(by design)" |
| "about three Santander test positives" | main:235 | 0.02 × about 150 | fine; also add the 150 |
| Newton step (w_j - 1)/(1 + (w_j - 1)π̂) | main:128 | analytic | fine |
| promised shift 0.162 + slippage 0.529 = drop; shares 18-23%, 32%, 5% | main:112, 128, 183 | the identity of Eq. (1) applied to three observed MAP@7 values | fine ("accounts for", not "explains"; main:128 says "explains") |
| "five times the margin"; "just over the registered margin" | main:155 | ratio and comparison of a single-run point with ε | drop, or add the interval |
| Tηc = 6, 30, 60 nat | main:155; supp:604 | arithmetic | fine |
| realized-share medians 0.19-0.75, 0.93 | main:130, 148; Fig. 2 | observed, through a chosen estimator: the median over labels of each label's median over cells inside (0, 1) (`make_fig_configmap.py:7-10`) | name the estimator once in the body |
| 13 of 33 booster cells lose more than predicted | supp:663 | a re-aggregation that mixes 22 default-start LightGBM cells with 11 weighted-prior XGBoost cells (RECONCILED B15) | split by start (9 of 22; 4 of 11) |

**(h) Counts chosen after the results** (disclosed as a class at main:271; the individual labels are missing in the body):
- main:130: the 8 Santander runs; "every interval below zero"; the realized-share range 0.19-0.75.
- main:183: 4 of 11; 83%; 2 of 11.
- main:195: AUC 0.65-0.77 against 0.91-0.93, and gaps 0.08-0.20 at c ≤ 1.
- main:202: "reversed two verdicts".
- supp:665: ρ = 0.89 over 14 settings.
- supp:716: 8 of 11 with a share below one half.
- supp:663: 13 of 33.
- supp:625: 24 of 24 customer verdicts.
- The six-draw slippage range (main:124) is a 09-21 re-aggregation of a registered file.

**(i) Wording flags (terminology rules).**
- supp:754 prints G1a's registered outcome word "equivalent". It is registered (PREREG_v1:37, C16), but it conflicts with the rule "never call within-margin equivalence". Print it as quoted registered wording: 'the registered outcome "equivalent" (90% interval inside ±0.005)'.
- main:128 and supp:788 use "explains" for a share of an arithmetic identity. It is not a causal claim about the start, but "accounts for" is safer.
- No instance of label spread called "uncertainty", or of a fixed-model interval called "training uncertainty", was found in main.tex or supplement.tex (searched for uncertain, variab, spread, noise).

---

## Part 3. Additional experiments (proposals only; none is run in Stage 1)

Premises (verified):
- E3 is cancelled (v7_check/report.md; RECONCILED C6).
- Trained but never scored (RECONCILED.md:106-107, 111, 114, 119; D2 at :730-743; refutation_claude.md:252-262):
  - the uncapped Santander N0 (S14);
  - the five 90% N0 draws at c = 2 (S15);
  - the XGBoost "N0", whose start is the twin's (X06/X07);
  - the clamped XGBoost family (X02, superseded);
  - the workstation A (EB) draw-0 pair (S19);
  - the calibrated same-cap W vs N at c ≠ 2 in the draws (S10);
  - the calibrated scores of P4 draws 3-5.
- Refutation of the "predictable" argument: the uncapped N0 is not predictable, because the default-start twin drops 0.0097 uncapped (refutation_claude.md:32).
- Machines and cut-offs: AW (workstation B) is busy until about 10-01 and EB (workstation A) until about 10-02. Training cut-offs are 2026-10-01 12:00 JST (PREREG_v4:118) and 2026-10-02 12:00 JST (PREREG_v5:70, PREREG_v6:112). The paper is due 2026-10-05 23:59 AoE (PRECHECK.md:11).
- Timing basis (RECONCILED.md:594-598):
  - Santander 60-tree 90% draw: 120-125 s;
  - 600-tree full fit: 11-14 min;
  - XGBoost 60-round full fit: 7-10 min;
  - Instacart full-data 60-tree arm: 2.8-3.5 h.

| ID | Proposal | Reject reason it targets | Claim it serves | Can existing assets substitute? | Outcome-blind design | Registration / deviation | Time and compute | Paper if success / null / reverse | Safe limiting sentence if not run | Class |
|---|---|---|---|---|---|---|---|---|---|---|
| **M1** | Print PREREG_v2's registered secondaries and correct supp:694's label | Registration completeness (a reviewer checks the plan against the paper). "Calibrating only the weighted arm" rests on two single runs (main:202) | §5/§6: the calibrator lifts the twin too, so both arms must be calibrated | **Yes, fully.** Values in `run1_*.json` /draws/*/interaction and /one_sided_Wcal_minus_Nraw, and in `*_draw_secondary_metrics.json`: interaction +0.0145 to +0.0339 in every draw; W_cal - N_raw negative in 30 of 30 draw × protocol cells; P@7/R@7/NDCG@7/rare recall sign agreement 120 of 120 | Already registered (PREREG_v2:62-65) as direction-only | A correction record for supp:694's "Not registered" label (in the correction deviation the inventory already plans) | < 1 h of text; no compute | main:202's two single-run examples become "in every draw of the three registered settings (registered secondary, direction only)". No null or reverse case: the values are known | None acceptable: a registered item must be reported | **MUST (reporting only)** |
| **M2** | Put the per-draw capped slippage into the body | "Single runs behind the deciding differences" (the blind-review reasons recorded in C41 (n), deviations.md:77) | §3 capped slippage sign (main:130); Table 1 capped slippage row | **Yes, fully.** `run1_santander_lgbm_draw_slippage.json`: negative in 5 of 5 draws at each of the 5 caps. XGBoost c = 2: 5 of 5 negative. Instacart c = 5: 5 of 5 **positive**, against -0.002 on the full data | Fixed before T_a with no draw read (C42 (j); runbook 2c, `docs/ecir_capsel_analysis_runbook.md:173-200`) | None new (C43 (d) records it) | < 1 h of text; no compute | main:130: "negative in the full-data run and in each of five 90% training draws at every cap (LightGBM; XGBoost at c = 2)". Table 1 gains a clause on Instacart c = 5's sign. No null or reverse case | "Capped slippage values are single full-data runs; their intervals hold both models fixed." | **MUST (reporting only)** |
| **S1** | Margin sensitivity, rare-positive denominators and SD over draws, as supplement columns | "The margin's justification" (C41 (n)); the "three positives" attack; fixed-model versus training variation | Every category; the keep-weight verdict | Partly. Per-draw points and intervals are stored (factorial JSON sealed; PREREG_v2 opened). The factorial output already stores `n_rare_positives` and per-draw points; `sd_draws` is computed for PREREG_v2 | File **before any Santander, bookmarks or Instacart factorial output is opened**: (i) re-apply the unchanged `categorize()` at ε_MAP ∈ {0.0025, 0.005, 0.01} and ε_rare ∈ {0.01, 0.02, 0.04}, supplement only; decisions and every printed sentence stay at the registered margins. (ii) S-I adds the SD over draws and P_rare per setting. (iii) The same re-categorization of PREREG_v2 is labelled "chosen after the results" (its results are known: W0's R3 would fail at 0.0045) | A dated descriptive deviation (in the manner of C42 (h)/(j)). It changes no rule, sentence or category | 2-3 h of code in `scripts/make_factorial_display.py` with synthetic tests; zero training; no machine contention | The supplement prints whatever comes out. The body gains one clause: "categories are unchanged (or: change at ...) when the margins are halved or doubled (Supp.)". Stable → answers the attack. Unstable → an honest limitation beats a reviewer finding it | "The margins were fixed before the runs as decision resolutions; categories near a margin (for example, the start control's largest 90% bound, 0.0049) would change with it." | **SHOULD** (time-critical: before the first sealed output is opened) |
| **S2** (= b) | Score-level slippage display from stored predictions | Fig. 1 misread; the metric-level definition conflicts with the redesign's score-level central phenomenon (EVIDENCE_PACK A3) | "A class weight's promised shift need not equal the realized shift" (the existence claim) | **Minimal version: yes, with no array read.** The per-label median score-level slippage is ln w_j·(1 - r_j), from the stored `ratio_per_label` in `artifacts/results/canonical/twin_realized_shift.json` (11 capped settings) and ln w_j from the capsweep files. The per-cell distribution needs arrays: capped settings from probabilities (no saturation under caps); uncapped from stored margins (S08: a separate Santander run, supp:385; I07: Instacart margins whose probability files are byte-identical to the released pair, supp:698) | The statistic is fixed in advance: the per-label quantiles (10/25/50/75/90) over test cells of ln w_j - (f^W - f^N), saturated cells flagged. Arrays pinned by hash. Record beforehand what is already known (the realized-share medians, the saturation shares, the maximum margin) | A dated descriptive record before computing (in the manner of C42 (h)) | Minimal version: 1 h, zero compute. Full version: 2-4 h of code (reusing `code/twin_shift.py` pair_ratio), minutes of compute for Santander (AW, reading only). The Instacart margins are on EB only (about 2 GB per arm): after about 10-02 or by drive copy | Success: Fig. 1/2 show slippage in nats per label (uncapped overshoot, capped shortfall), which matches the score-level definition. If cells concentrate slippage at the representation limit, the text says so. There is no null (descriptive) | "Score-level slippage is summarized per label by the median realized share of ln w_j (Fig. 2); its spread over cells is not reported." | **SHOULD** (stored predictions only; conditional on the Theory Auditor adopting the score-level definition; if adopted, at least the minimal version is needed) |
| D1 (= a) | Score the uncapped Santander N0 (S14) under a registered reading | The start/weight confound; the uncapped W0 lead in Table 1 | main:155's uncapped W0 lead | No: never scored, and not predictable (refutation_claude.md:32) | Plan before scoring: N0 - W0 under both protocols, customer bootstrap, reported whatever it shows. Readings: N0 ahead beyond ε means "the uncapped W0 lead does not survive a same-start twin"; within ε means "not separable from the start"; W0 ahead means "expected from N0's own start handicap (C41 (b); RECONCILED B8): uninformative" | A new dated plan, filed after four benchmark results were opened, and it must say so | Under 1 h on AW plus about 10 lines of code (RECONCILED.md:734) | Twin ahead: Table 1's uncapped W0 lead is withdrawn. Within ε: one clause. W0 ahead: uninformative by construction. **Only one of three outcomes is informative, it is a single run, and it cannot change a registered verdict** | "The uncapped W0 lead is one run against an uncapped twin, which trails the capped twins by more than that lead; a twin started at W0's point was trained uncapped but not scored." | **DO_NOT_RUN** |
| D2 | Score the five 90% N0 draws at c = 2 (S15) | Same confound | Start control | No | as D1 | New plan | 1-2 AW hours (RECONCILED.md:735) | At c = 2, W0 against N is already R3 in the draws. A W0 lead over N0 is expected (start handicap) | "N0 draws were trained and not scored; the full-data N0 values are in Supp. S8." | **DO_NOT_RUN** |
| D3 (= c) | Per-label realized share against ln w_j from existing checkpoints | Theorem 1(b) (step-budget bound) looks modest | Diagnostic axis | **Largely yes.** `fig2_mechanism_ecir.pdf` (the main:176-181 fallback) already plots per-label realized share against ln w_j with the Tηc line for W and W0 at c = 2; Supp. Fig. S1 does the uncapped case. The factorial checkpoints are **sealed** and not usable | Only a released-array extension (T = 300/600 at c = 2, S18) would be new | A dated descriptive record | Hours of code, minutes of compute; no page room in the body | A supplement panel at most | "Figure 2 and Supp. Fig. S1 show the realized share per label against ln w_j." | **DO_NOT_RUN** (supplement-only option) |
| D4 (= d) | Seed / training-variability estimate on one small setting (needs training) | "Single runs" | All single-run statements | **Yes.** LightGBM without subsampling is deterministic given the rows (C52 (3)), so a seed changes nothing. Training variation is already measured by row draws (PREREG_v2, P4, the factorial). Machine variation is documented (C33 (b), C34) | – | – | New training on busy machines | Would duplicate the draws | "The boosters use no subsampling, so a seed changes nothing; training variation is measured by row draws (five per setting), and differences between machines by the retrains reported in Supp. S7-S8." | **DO_NOT_RUN** |
| D5 (= e) | Customer-cluster bootstrap for the twin-minus-weighted intervals | Clustered test rows | Every interval | **Yes, done.** Registered analyses cluster by customer (PREREG_v2:71; PREREG_v4:61); the full-data W0 contrasts use the same `compare()` (`code/capsel_extra.py:121-129`); the capped twins were redone by customer (supp:625-640; 24 of 24 verdicts kept) | – | – | – | – | – | **DO_NOT_RUN** (exists) |
| D6 (= f) | A second period / time window | "Draws are row subsamples of one period" (main:269; panel weakness (c), FABLE_BRIEF.md:49) | External validity of PREREG_v2 R1 and the W0 readings | No | A registered plan before training: shift the split back by k months; W, N and W0 at c = 2 and uncapped; report N - W and N - W0 | A new plan | A new feature/split build (effort unknown), at least 6 full fits, analysis, and page space. Machines free only after 10-01/02 | Same direction: the Limitations soften. Reverse: a new limitation. Either way it is **one more single run** | "The draws are row subsamples of one period; a second time window was not run." | **DO_NOT_RUN** |
| D7 (= g) | More labels at scale | Scale (FABLE_BRIEF.md:49) | Scope | No | – | – | An Instacart-size arm takes 2.8-3.5 h; larger label sets are infeasible before 10-05 on the free machine time | – | main:267 already states the scope | **DO_NOT_RUN** |
| D8 (= h) | Head-tail utility frontier from stored predictions (exploratory) | "Does the weight buy tail utility?" | Keep-weight decision | **Partly.** Registered G3a (PREREG_v1 §4) already compared the twin reranked by α ln w_j with the calibrated W (α* = 0, indeterminate; supp:770), and `santander_tail_utility.json` holds its frontier. A new c = 2 frontier on rare-tercile recall would be a reranking (logit-adjustment) baseline, which the author excluded ("no new competing-method baselines", EVIDENCE_PACK A4.8) | – | – | Hours; no page room | T4 at best | "A registered tail-utility test (G3a) is indeterminate; reranking frontiers are not otherwise explored." | **DO_NOT_RUN** |
| D9 | Score the clamped XGBoost family (X02) | – | – | Superseded implementation (`train_matched_pair_xgb.py:225-227`) | – | – | – | – | – | **DO_NOT_RUN** |
| D10 | Score the EB draw-0 pair (S19) | Machine sensitivity | – | The full-data released-versus-retrained comparison at c = 2 already shows it (supp:600) | An array-hash check against AW computes no metric (optional, for the records only) | Record only (RECONCILED B13) | Minutes | – | – | **DO_NOT_RUN** (hash check optional) |
| D11 | Verify the "83%" ordering by counting stored rankings | A reviewer asks whether it was observed | main:183 | The theorem guarantees it under its conditions | – | – | – | – | The (g) rewording of Part 2.3 | **DO_NOT_RUN** (reword instead) |

Registered runs in progress: no change is proposed. v6 (b) Instacart N0 must be read with both of these asymmetries:
- the start handicap (RECONCILED B8);
- the cap asymmetry: the uncapped twin loses 0.041 against c = 5, while W0 does not move (refutation_claude.md:29).

Otherwise a W0 lead over N0 (scenario S-E's complement) would be over-read.

**Summary.**
- MUST: M1 and M2, both reporting of results that are already computed, with zero compute.
- SHOULD: S1 (before any sealed output is opened) and S2 (stored predictions only).
- DO_NOT_RUN: everything that needs training, every unregistered scoring of the N0 assets, and every duplicate.

The start/weight confound on 6 of 7 settings cannot be removed honestly before the deadline. It must be limited in wording (PREREG_v6 6 (e)'s registered sentence plus RECONCILED B8's asymmetry sentence).

---

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/EVIDENCE_PACK.md (Part A; Part B pending)
- C:/dev/oss-d13/publications/ecir/main.tex (all)
- C:/dev/oss-d13/publications/ecir/fx_text.tex (all)
- C:/dev/oss-d13/publications/ecir/supplement.tex (lines 1-977, the S8 section in full)
- C:/dev/oss-d13/publications/ecir/supplement_extra.tex (diffed against supplement.tex:327-958: two trivial differences)
- C:/dev/oss-d13/publications/shared/figures/numbers.tex (macro values used by main.tex and S8)
- C:/dev/oss-d13/publications/shared/make_fig_configmap.py (lines 1-100)
- C:/dev/odds-shift-slippage/prereg/PREREG_v1.md, PREREG_v2_capsel.md, PREREG_v3_rpop.md, PREREG_v3_rpop_ADDENDUM_instacart.md, PREREG_v4_factorial.md, PREREG_v5_factorial.md, PREREG_v6_factorial.md (all)
- C:/dev/odds-shift-slippage/prereg/deviations.md (all rows C1-C54, C56)
- C:/dev/capsel_run_2026-09-24/FACTORIAL_SPEC.md, PRECHECK.md
- C:/dev/odds-shift-slippage/docs/ecir_capsel_analysis_runbook.md (sections 2c-2d read in full; the rest by keyword)
- C:/dev/odds-shift-slippage/docs/ecir_capsel_case_sentences.md
- C:/dev/capsel_run_2026-09-24/run1_santander_lgbm.json, run1_santander_xgb.json, run1_santander_lgbm_draw_secondary_metrics.json, run1_santander_xgb_draw_secondary_metrics.json, run1_instacart_draw_secondary_metrics.json, run1_santander_lgbm_draw_slippage.json, run1_santander_xgb_draw_slippage.json (opened PREREG_v2 results; stored values printed, nothing recomputed)
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_inventory/RECONCILED.md (sections Summary, A1, A3, B, C, D, E)
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_inventory/refutation_claude.md (all)
- C:/dev/capsel_run_2026-09-24/v7_check/report.md
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_briefing/FABLE_BRIEF.md (sections 3-6, 9, 10, 11)
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_table3/REPORT.md
- C:/dev/odds-shift-slippage/code/capsel_draws.py (lines 60-240), code/factorial_analysis.py (keyword lines), code/capsel_extra.py (lines 121-129)
- C:/dev/odds-shift-slippage/artifacts/results/canonical/twin_realized_shift.json (key structure and the first point only: a released pre-factorial T4 result, printed in Supp. Table twin_shift)

## Sources NOT read
- Mock PDFs (main_v6same.pdf, main_v6diff.pdf) and main.pdf/supplement.pdf: NOT ACCESSED (source text sufficed).
- briefing_2026-09-26/units_*.json, overview.json, figures.json: NOT ACCESSED (not needed for statistics).
- panel_2026-09-25/rubric.md, panel3 reverse outlines, displays survey, v6_check/report.md: NOT ACCESSED.
- The Instacart PREREG_v2 primary result file (instacart_capsel_draws.json): not in the capsel_run root, so Instacart per-draw intervals come from the macros in numbers.tex.
- Other canonical result files (capsel_extra.json, instacart_start_control*.json): NOT ACCESSED directly; their values come from numbers.tex and from RECONCILED/refutation, which verified them.
- The inventory's other passes (inventory_A/B.md, codex_audit.md, extended sweep): NOT ACCESSED (RECONCILED and the refutation were verified instead, as instructed).

## Forbidden areas
- Not opened, listed, grepped or previewed: fx_results/, fx_logs/*.json, fx_logs analysis logs, fx_display_real_partial/, G:/.../eb_results/factorial/, any msc-thesis experiments folder containing "factorial", any file printing PREREG_v4-v6 Santander, bookmarks or Instacart results.
- Near misses, both metadata only:
  1. `ls -la C:/dev/capsel_run_2026-09-24/` listed the root, which includes the names of the sealed directories; their contents were not listed.
  2. Before reading numbers.tex, I checked by filename that `C:/dev/oss-d13/publications/shared/figures/` holds no `factorial_numbers.tex`. It holds none, so draft 13's factorial fills are placeholders.
- No factorial or sealed content was seen. The only factorial facts used are the registrations, the deviations and the already-opened statement that four MULAN benchmark results were opened.

## Confidence
Medium-high. Every number is read from registered texts, opened PREREG_v2 files, or numbers.tex, with file:line cited. The delete-d scaling, the R3 reachability arithmetic and the rare-recall denominators (inferred from value granularity) are heuristics or inferences and are marked as such.

## Biggest concern
The draft's most-cited qualitative results rest on single full-data runs, whose only intervals hold the trained models fixed:
- the W0 leads ("just over the registered margin", "five times the margin");
- the Instacart c = 5 slippage sign;
- the §4/§5 counts.

The one place where this can be checked shows the two can disagree in sign (Instacart c = 5). The one registered same-start-adjacent result (W0 R3) sits 0.00013 inside the margin and flips direction with the calibration protocol. The uncapped W0 lead is a lead over an uncapped twin that is weaker than the capped twins. If the redesign keeps "the start is a boundary condition" as a pillar, it must either confine every start sentence to (i) the registered PREREG_v2 draws under the deployment protocol and (ii) the factorial categories, or print the single-run values with their interval, protocol and twin-cap caveats. It must also file the margin-sensitivity and denominator reporting (S1) before the first sealed factorial output is opened, because afterwards any sensitivity table reads as outcome-driven.
