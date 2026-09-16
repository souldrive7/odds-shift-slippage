# Deviations and clarifications (ECIR 2027 submission, branch `ecir27`)

Listed for the registrations in `docs/ecir_plan.md` (T1–T7: 189925a, amendment cdb6844) and `prereg/PREREG_v1.md`.
Each entry states what differed from the registered text, when, and whether any result was affected.

| # | Item | What differed | Recorded | Effect on results |
|---|---|---|---|---|
| 1 | T1 | Configs w1p/wrp run with `torch.set_flush_denormal(True)`: transient subnormal floats slowed an epoch from 61 s to 932 s | amendment cdb6844 (before any T1 result) | registered before results; no hyperparameter changed |
| 2 | AW hardware | Corrected CPU machine checks and four bugchecks on AW (found 2026-09-15); every AW computation was to run twice | amendment cdb6844 | motivates the verification runs V0–V2 |
| 3 | Double computation | Relaxed by the author (09-15 evening) "when other work has priority": main-text candidates twice, supplement-only results and V0–V2 once | 8edf50f | T1 Santander prior-initialized MLP computed once; T1 Instacart, T4, T5, T6 computed twice with identical results |
| 4 | T2 | Moved to EB (the machine that trained the released Instacart pair), environment `C:\dev\msc-thesis\.venv` | amendment cdb6844 | none: both retrained prediction files are byte-identical to the released ones (b25b5a5) |
| 5 | T3 | Guard strengthened: besides equal Y_te/Y_va, one retrained label must reproduce its canonical test column byte for byte | 93e6d09 | stricter than registered |
| 6 | T6 | The code breaks ties between caps in favour of the smaller cap; the registration named no tie rule | 94eac34 (code) | none: the validation MAP@7 values of the five caps are distinct on every learner |
| 7 | T4 | Operational definitions fixed in code: cells strictly inside (0, 1) in both float32 arms; per-label median, then median over labels; shares on the 70% evaluation split from the committed cap-sweep and twin-bootstrap files; XGBoost and Instacart have twins at c ∈ {0.3, 1, 5} only | 94eac34 | consistent with the registered text |
| 8 | T1 | The AW chain stopped once before the ladder (a path lookup error in the chain script) and resumed on the same arrays | chain logs; 8bcb266 | none: training and selection had finished and were verified identical |
| 9 | T1 | The two learning rates gave identical validation MAP@7 (0.05534593961487538); the registered tie rule selected 1e-3 | 8bcb266 | as registered |
| 10 | T1b | Not run: T1 outcome (b), as the amendment allows | 8bcb266 | none |
| 11 | T5b | A 20-label smoke test (24% of cells at 1.0) was seen before the full run | PREREG_v1 §0 | reported with the flag "prior information seen"; the full run (21.11% of cells at 1.0) sits far above the 1% threshold, so the smoke test could not have changed the outcome |
| 12 | V0 | The Santander cap sweep recomputed on EB lacks the twin blocks of the arXiv v1 file (EB holds no twin arrays); all common numbers are identical | EB report 2026-09-15 | the twin blocks are checked by V1 on AW |

## Clarifications fixed before the first governed run of PREREG_v1 (2026-09-16)

No G1a, G3a, XGB-default or P4 result had been computed on real data when these were committed; the scripts were
exercised only on synthetic arrays.

| # | Item | Clarification of `prereg/PREREG_v1.md` |
|---|---|---|
| C1 | G3a | The PSP@7 margin is the dataset's MAP@7 margin (Santander 0.005, Instacart 0.0015); the P@7 margin is 0.001 |
| C2 | G3a | alpha* is selected from {0, 0.1, ..., 1.0} only; 1.25 and 1.5 are reported as a policy extension and never selected |
| C3 | G3a | dP@7 is non-inferior when the bootstrap 5th percentile is above -0.001, equivalent when the 90% interval lies inside (-0.001, 0.001), and W is better on P@7 when the 95th percentile is below -0.001 |
| C4 | G3a | dPSP@7 is "supported" in a direction when the share of bootstrap draws on the null side of +delta (or -delta) is below 0.05; the Holm step over F1 = {G1a C4, G3a} is applied once both results exist |
| C5 | G3a | The tie-rule sensitivity applies the five column permutations with alpha* held fixed and reports the point contrasts |
| C6 | G3a | Descriptive tail: the 8 labels with the fewest training positives (Santander) or a third of the labels (Instacart); PSP_w@7 uses w_j as inverse propensity on labels with at least 10 training positives |
| C7 | G3a | Both calibrated arms (S+iso, N+iso) are fitted on the calibration rows and evaluated in-sample there for the alpha* choice, symmetrically |
| C8 | XGB-default | Implemented as `--reg-lambda 1 --min-child-weight 1` on `code/santander_train/train_matched_pair_xgb.py`, output directory `outputs_matched_pair_xgb_default` |
| C9 | G1a | Logits are clipped symmetrically to +-17.3287 nat (the float32 rounding threshold); "float32 floor" is read as the symmetric lower bound |
| C10 | G1a | C is chosen separately for each model family (S+stacker, S+sepLR, N+stacker) by the 5-fold out-of-fold log-loss on the calibration rows, summed over labels with at least 20 calibration positives; ties to the smaller C |
| C11 | G1a | Cross-fitting folds: calibration rows get fold ids from a seeded permutation (seed 42) modulo 5; the evaluation-row value of feature (a) is the logit of the mean of the five fold isotonic probabilities; a fold without positives for a label predicts the training prior |
| C12 | G1a | Labels with 1-19 calibration positives, or whose final fit reaches 1000 lbfgs iterations, use the per-label isotonic score (prior fallback) fitted on all calibration rows; labels without calibration positives use the training prior |
| C13 | G1a | The descriptive S-margin+stacker arm is not run: the canonical Santander pair stores no margins, and the margin pair is a different run |
| C14 | G1a | The Holm step over F1 uses the one-sided p-values of the registered directions: C4 (share of bootstrap draws <= +0.005) and G3a (p_H0_le_delta of santander_tail_utility.json); the Instacart G1a (F2) was run on 2026-09-16 on the second machine at commit d2608b9 (1 h 36 min): C4 is equivalent at -0.0006 with the 90% interval inside the registered margin, its Holm block is empty because F1 is the Santander pair alone, and it carries no tie-rule sensitivity because it ran before the code of C19 existed |
| C15 | G1a | The within-row reordering share counts pairs of evaluation-row cells both stored at exactly 1.0 whose stacker order differs from the column-index order |
| C16 | G1a | "equivalent" for C4 uses the 90% cluster-bootstrap interval inside (-0.005, 0.005); "supported" requires the Holm-adjusted rejection |
| C17 | T7 | Registered as optional (docs/ecir_plan.md, 189925a). Not run before the cutoff: no result exists and none is cited |
| C18 | P4 | Registered as descriptive and conditional on idle compute (prereg/PREREG_v1.md section 5). Run on the second machine on 2026-09-16, after the cap-sweep and MULAN results were known: six train-row draws, of which draws 0-2 are the three draws of santander_seeds.json and reproduce its shares exactly. The result is artifacts/results/canonical/santander_odds_share_draws.json (santander_seeds.json is frozen at v0.4.1 and was not recomputed); it is cited in Supp. S8 |
| C19 | G1a, G3a | PREREG_v1.md section 1 fixes, for every primary contrast, a five-permutation tie-rule sensitivity and the achieved power at twice the margin. Both are computed for G3a (santander_tail_utility.json: /primary/tie_rule_sensitivity, where all five permutations return the same dP@7 and dPSP@7, and power_2delta) and are now reported in Supp. S8. For the G1a C4 contrast only the power was computed at first. The sensitivity was added to code/nonseparable_repair.py and run on 2026-09-16 (commit 04da52a, after the primary result was known), with the mechanism and the five seeds tail_utility.py already used: _row_ap breaks ties by column index, so permuting the label order permutes the tie rule. C4 is identical under all five permutations (spread 0.000000), because the separable comparator scores each label through its own cross-fitted isotonic map, so cells stored at 1.0 in different labels are not tied with one another. The run carries the weighted raw arm as a control, and that arm does move (MAP@7 0.095 to 0.117 over the same five orders), so the check is not inert. The recomputation also reproduced every other value of the committed file, and a second identical run on the same machine agreed leaf for leaf. The same check was then run on the Instacart F2 contrast as well, although the plan does not require it there (2026-09-16, second machine, commit f2954be): that run reproduced the first Instacart result leaf for leaf and its contrast is likewise identical under all five permutations, while its collapsed weighted raw arm moves from 0.0007 to 0.0012 MAP@7 |
