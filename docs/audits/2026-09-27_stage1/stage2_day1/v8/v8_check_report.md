# Adversarial check of the PREREG_v8 draft, its code and its queue (2026-09-26 23:21 UTC)

(Transcribed verbatim by the integrator from the checker's hand-back message; the checker could not write this file itself.)

Read-only. Inputs as checked: PREREG_v8_factorial_DRAFT.md (SHA-256 143d35b2d1732883...), fx_queue_eb_v8.sh (2b47847fb2b88d86...), the uncommitted diff of code/mulan_factorial.py and code/factorial_analysis.py on top of ecir27 02cc7fe. Both selftests were run and passed (trainer 89.1 s; analysis "selftest OK", including the new (h2) case). A 20-line synthetic LightGBM 4.6.0 script checked the margin-0 mechanism (section B). Priority scale as in v7_check/report.md.

## Summary

**P0**
- V8-1. The mechanism sentence that the plan registers as printed text is false in general: "below cap 2 no twin starts at margin 0" (6 (a) caption key), "below cap 2 no unweighted booster starts at margin 0" (6 (d) Limitations), "at a cap of 1 or less every leaf of a rare label is clipped ... no unweighted booster started at margin 0 exists below a cap of 2" (0 (vii), section 2). Verified on synthetic data: a label with pi = 0.049 split into 7 leaves at cap 1 and 8 at cap 0.3 (section B). The correct condition is on the label's candidate leaves (none reaches (2 - c)/4 positives), not on its prevalence; C58 (6) already words it correctly ("can be replaced by the prior constant ... may not be a twin"). The cap-2 rule itself is sound as a rule; its stated reason is not. Replacement texts in section B.

**P1**
- V8-2. 0 (ii) "W0's side of every comparison of this plan is known" is false at the three moved settings (bibtex both cells, corel16k B*, enron B*): W0 at cap 2 was never scored on the draws' test rows; only its full-data validation MAP@7 at every cap and checkpoint is in the opened files, and 0 (ii) does not disclose that table (the v7 check's V1 asked for it). 6 (d)'s timing clause repeats the claim.
- V8-3. 0 (iv) "all opened, single runs" is false for the uncapped Santander N0 and the five 90%-draw N0 arms: trained twice, never scored (C58 (3), (5)). Same class as v7's V1.
- V8-4. 6 (b): (i) "Section 6 prints" contradicts C55 (2), under which the N0 sentences print in Supp. S8 and Section 6 points there; (ii) the template "at B* the weighted arm {p} on the four benchmarks." is malformed when {p} is grouped (the display joins groups with ", and" / "; and" and each group already carries "on {S}"); (iii) "at B*" misnames three of the four B* cells, which are at cap 2 with W0's trees, and the shared-predicate form "on the four benchmarks" drops the "(at cap 2)" marks.
- V8-5. 6 (c) copies PREREG_v6 6 (c)'s original clause, which C54 (1) replaced by "; on Instacart it {p'}" with "a twin also started at that prior" (implemented: IC_N0_START, IC_N0_TWIN in scripts/make_factorial_display.py:302-304). With several benchmarks of different predicates the draft's clause names the settings twice and nests semicolons inside a semicolon clause, and Instacart's clause would follow in a different wording. One clause over all named settings in C54 (1)'s form is needed.
- V8-6. 0 (vii)/section 2: "W0 is not affected (its weighted Newton step from margin 0 is near 0)" is false per leaf (observed W0 leaf step -2.000 at cap 2, i.e. clipped); the right reason is that W0's weighted gradient sums to 0 at the root, so its children clip in opposite directions and splits keep their gain. "(or one clipped step after which it stops)" is unverified: both selftests observed only the prior-constant case and check the first tree only; a booster in that case does not stop, it keeps stepping by c per tree until leaves un-clip.
- V8-7. 6 (a) leaves the table's shape open: what the new "twin N0" column group prints in Instacart's rows (the display has a row "Instacart, twin N0" (line 1168); C55 (1)(f) calls it "W0 vs N0"; the draft calls it "twin N0", the same name as the new column group, so one comparison would appear under one name in two places); whether N0's calibrated mean at B* prints (C55 (1)(c)); where the group stands relative to "selected c/T" and "kept".
- V8-8. 6 (e): the confound paragraph (main.tex line 274) says of Instacart "registered after its full-data result was known"; the parallel fact for the benchmarks, "at cells registered after W0's draw results were known", must be in that paragraph, not only in the Limitations' timing statement.
- V8-9. The print rules of 6 (a)-(e) are not implemented (only the two code files changed; scripts/make_factorial_display.py is untouched and its N0 loader (line 453) accepts only Instacart's cell names). The v7 check counted this as P1 (V8) and listed it under "shaped by known outcomes". Pin mocks before the plan commit, or say in section 8 that the display code follows these forms and its mocks are pinned before this plan's opening record.
- V8-10. 0 (iv)'s reason for leaving out Santander XGBoost is not a reason ("share a start ... only by construction of the library, which this plan does not test"). The facts: an unweighted XGBoost twin started at margin 0 needs a fixed base margin of 0 (its automatic intercept is logit(pi_j), C58 (3)), which no registered trainer has, and workstation B is busy.
- V8-11. 0 (ii) should also state that the benchmarks 6 (c)'s clause can name (C46 (4)'s P list) are already fixed by the opened W0 categories, and that the twin's opened draw scores (cap 2 at 60 trees on corel5k, corel16k, enron) are not at any cell of this plan.

**P2**
- V8-12. Title: "at W0's registered cells" -> "at W0's registered cells (or cap 2)"; three of eight cells are moved.
- V8-13. 6 (b) "The B60 cells print in the supplement only" -> "The B60 sentences"; 6 (a) prints the B60 categories in the body.
- V8-14. 6 (f): cite C60 (8) (registered sentences print in full and the abstract may exceed 250 words) beside C47 (4).
- V8-15. 0 (iii) "19:17 UTC" -> "19:16 UTC" (C60: first file 19:16; ledger 19:16:59-19:17:03).
- V8-16. Section 2 "never selected by any arm on these settings" -> "never selected by W0" (the twin selected cap 2 at 60 trees on corel5k, corel16k and enron; W selected cap 2 at B* on corel5k).
- V8-17. "(n = k)": C60 (6) prints it once per comparison; the B60 and B* cells of this plan come from two analyses and may differ in n; say each cell carries its own count, and how "c2" and "(k)" share one mark.
- V8-18. Section 7: "C57 stands" -- add "(its (3) describes the state before this plan)".
- V8-19. Section 6 header: add C60 (6) and (8) to the applicable printing rules.
- V8-20. Fixed mode performs no run_meta consistency check between N0 and W0 (versions, threads); the selection mode (PREREG_v6 (a)) did (factorial_analysis.py:469). Section 2 asserts "thread settings exactly as PREREG_v4's" without a check.
- V8-21. Queue: `declare -A` is safe on Git for Windows (bash >= 4.3 since 2015; local MSYS bash 5.3), portable form in E; the tag rule "T = 60 -> b60" is right for these four settings but should be positional; no pre-check that the W0 cell directories exist under $MO before training.

## A. Outcome independence

Verified against the four opened files (selection.w0):

| setting | W0 B60 (file) | W0 B* (file) | draft table | N0 configs (draft / queue) |
|---|---|---|---|---|
| corel5k | inf, 60 | 5, 600 | inf,60 / 5,600 | cinf, c5 / cinf, c5 |
| bibtex | 1, 60 | 0.7, 180 | 2,60 (moved) / 2,180 (moved) | c2 / c2 (dedupe -> 5 configs) |
| corel16k | inf, 60 | 1, 600 | inf,60 / 2,600 (moved) | cinf, c2 / cinf, c2 |
| enron | 5, 60 (tie 5/inf, rule -> 5) | 0.7, 300 | 5,60 / 2,300 (moved) | c2, c5 / c2, c5 |

All eight cells match; enron's B60 tie is resolved by PREREG_v4 section 3's registered rule (smaller cap), not by a choice. fx_w0_c2_{h0..h4} are in PREREG_v4's grid (caps list includes "2", draws h0..h4; the files' inputs.arrays_content_sha256 list every configuration). 35 configurations, as the draft says. The caps 2/5/inf are the caps the cells need; nothing is selected; only the cell's checkpoint enters. The forms of 6 (a)-(d) are fixed for every category (subject to V8-4/5). The marks are fixed.

What is known that bears on the plan, and whether section 0 says so:
- W0's categories at B60 and B* on all four (said). Hence C46 (4)'s P list among the benchmarks, i.e. where 6 (c)'s clause will print (abstract, Introduction, Conclusion), is known now (not said: V8-11).
- W0's validation MAP@7 at cap 2 at every checkpoint on the full-data fit (not said: V8-2). It reveals no draw test score and nothing about N0.
- W0's draw test scores at its own cells (said); not at the moved cells (said the opposite: V8-2).
- The twin's draw test scores at its selected cells; none coincides with a cell of this plan (not said: V8-11).
- Instacart's N0 came out R3/R3 (said, 0 (iii); verified in instacart_n0_factorial.json decisions). The plan's stated motive is the panel reading of 0 (vi), which saw opening 1; disclosed.
- N0 on these settings: nothing exists as far as the repository shows (grep for boost_from_average/bfa0 in code/ finds no benchmark arm; C58 (1)'s earlier margin-0 arms are weighted XGBoost cells). Not checkable beyond the repository from here.

Comparison with the v7 P0s: V1 (section 0 false and selective) is mostly avoided but recurs in two facts (V8-2, V8-3). V2 (PREREG_v6 6 (e) becomes false silently) is avoided: 6 (d) replaces the sentence by registration. V4 (cap set fixed after values, W0 re-selected) is avoided: no selection. V5 (two W0s) is avoided. V10 (C41 (b)'s asymmetry) is already in the Limitations (C58 (4), main.tex line 318). V11 (c = 1) is covered by C58 (6). V12 (rule list) is nearly complete (V8-19).

Replacement texts:

0 (ii) (V8-2, V8-11): "(ii) The four PREREG_v4 benchmark results (corel5k, bibtex, corel16k, enron), opened 2026-09-24 22:00 UTC: the categories and per-draw test scores of W, W0 and the twin at their selected cells, the keep-weight verdicts, and every arm's validation MAP@7 at every cap and checkpoint of the full-data fits. The cells of section 2 are W0's registered selections read from those files; W0's side is known at its own cells, and at the moved cells its validation score only, not its draw test scores; which benchmarks 6 (c)'s clause can name is fixed by those categories. N0's side is not known: no unweighted booster started at margin 0 has been trained on corel5k, bibtex, corel16k, enron or bookmarks under any plan or outside one." (about 15 words longer; the extra words are disclosure.)

0 (iv) (V8-3): replace "all opened, single runs" by "c = 1, 2 and 5 scored, uncapped and the draws never scored (C58 (3)); single runs".

0 (iv) XGBoost (V8-10, 38 words against 41): "Nothing on Santander XGBoost either: its arrays are on workstation B (busy), and an unweighted XGBoost twin started at margin 0 needs a fixed base margin of 0 (its automatic intercept is logit(pi_j), C58 (3)), which no registered trainer has."

6 (d) timing clause (V8-2): "... with W0's categories and its side at its own cells known."

## B. The LightGBM mechanism

Arithmetic. At margin 0, p = 1/2, gradient g = 1/2 - y, hessian h = 1/4; a leaf with n rows and n+ positives has sum g = n/2 - n+, sum h = n/4, Newton step -sum g / sum h = 4 p_leaf - 2, in (-2, 2). Checked leaf by leaf on synthetic data (lambda_l2 = 0, min_child_samples = 20): observed step equals 4 p_leaf - 2 to four decimals in every leaf. So no cap of 2 or more ever clips N0's first tree (cap 2 and uncapped gave identical first trees in every case) -- that part of the plan is right.

Clipping. Cap c clips a leaf when |4p - 2| > c, i.e. p < (2 - c)/4 or p > (2 + c)/4: at cap 1, p < 0.25 or p > 0.75; cap 0.7, p < 0.325; cap 0.3, p < 0.425. When both children of a split clip to the same value -c, the split's gain is exactly zero (2c(G_L + G_R) - c^2(H_L + H_R) - 2cG + c^2 H = 0), so a label's first tree has no split with gain only if every admissible candidate child has p < (2 - c)/4 (or every one p > (2 + c)/4). That is a condition on the label's leaf rates (how concentrated its positives are in feature space), not on its prevalence.

Synthetic evidence (lightgbm 4.6.0, n = 20,000, 31 leaves, min_child_samples 20, boost_from_average False):

| label | cap 0.3 | cap 1 | cap 2 / inf |
|---|---|---|---|
| pi = 0.049 (rare) | 8 leaves, 6 distinct | 7 leaves, 7 distinct, steps [-1.000, +0.513] | 31 leaves, steps [-1.948, +1.091] |
| pi = 0.31 | 31 leaves | 31 leaves | 31 leaves |
| pi = 0.88 (common) | 10 leaves | 31 leaves | 31 leaves |

The rare label split at cap 1 and at cap 0.3 because some leaves reached p >= 0.44. The module's selftest_v8_start passes because synthetic_dataset()'s "rare" label (x1 + e > 2.0, pi about 0.05, weak signal) has no candidate leaf at 25% positives; on it the first tree is the constant logit(pi) = -2.9444 at both caps, which shows the fallback exists, not that it is general. "Rare label" is therefore the wrong condition; the plan needs "a label none of whose candidate first-tree leaves reaches (2 - c)/4 positives" (a quarter at cap 1). Whether that holds for every, most or few labels of bibtex, corel16k and enron at caps 0.7 and 1 is unknown (arrays on workstation A; no real data run).

What LightGBM does in that case: with no split of positive gain in the first iteration it writes a constant tree at the automatic initial score logit(pi_j) even with boost_from_average = False (observed), and continues from there: the label is then the default-start twin one tree behind, not a twin started at margin 0. The second branch ("one clipped step after which it stops") was not observed in either test; in principle a tree of equal leaves at -c would be followed by further trees stepping by c until leaves un-clip, so "stops" is unsupported.

W0. At margin 0 the weighted root gradient is exactly 0 (w n+ (-1/2) + n- (1/2) = 0 for w = n-/n+), so children clip in opposite directions and splits keep their gain; but per leaf the step is 2(w n+_l - n-_l)/(w n+_l + n-_l), also in (-2, 2), and it does clip at small caps (observed -2.000 at cap 2). PREREG_v4's grid already selected W0 at caps 1 and 0.7 on three settings, consistent with this. "Its weighted Newton step from margin 0 is near 0" is false as a per-leaf statement (V8-6).

Consequence. The cap-2 move remains a sound rule ("the smallest grid cap at which every label's first tree from margin 0 can split"), but the reason must be stated as such; as written, a reviewer who trains N0 at cap 1 on bibtex and finds most labels splitting can say the move was a choice, and the caption and Limitations would print a false statement.

Replacement texts:

0 (vii) (V8-1, V8-6; 148 words against 150): "(vii) Found on synthetic data on 2026-09-27, before filing (code/mulan_factorial.py, selftest_v8_start): from margin 0 the unweighted Newton step of a leaf is 4 p_leaf - 2, inside (-2, 2), so at a cap of 2 or more the first tree of N0 splits as usual; at a cap c below 2 every candidate leaf with fewer than (2 - c)/4 positives clips to -c, and a label none of whose candidate leaves reaches that rate has no split with gain, so LightGBM replaces its first tree by the constant logit(pi_j) and that label continues as the default-start twin, one tree behind (C58 (6)): below cap 2 such a label has no twin started at margin 0. W0 is not affected: its weighted gradient sums to 0 at margin 0, so its leaves clip in both directions and splits keep their gain. The comparison cells of section 2 follow from this rule and from W0's registered selections, both known before any N0 was trained."

Section 2 parenthesis (V8-16, V8-1): "(W0's cap-2 configurations are PREREG_v4's, trained and stored, never scored on the draws' test rows; 2 is the smallest cap of the grid at which every label's first tree from margin 0 can split, 0 (vii))".

6 (a) caption key (25 words against 25): "c2: both arms at cap 2 with W0's trees (W0's own cap is below 2, where a label's first tree can revert to its prior)".

6 (d) parenthesis (25 words against 25): "(on the benchmarks at W0's cell, or at cap 2 where W0's cap is smaller and a label's first tree can revert to its prior)".

The docstrings of V8_CAPS and selftest_v8_start should say the same; they currently generalize from one synthetic label.

## C. Consistency with registered text

- C57: no contradiction. C57 says PREREG_v7 "will not be registered"; the draft registers a different plan (no Santander, no selection, fixed cells) and says so in 0 (v) and section 7. C57 (3)'s "only Instacart has a twin" describes the state before this plan (V8-18).
- PREREG_v6 6 (e): replaced explicitly by 6 (d) before any N0 is trained; declared in section 7. C58 (4)'s Limitations sentences stay true for the benchmarks.
- C46 (4): 6 (c) extends the P-list condition mechanically; fine. But the clause form must be C54 (1)'s (V8-5).
- C55 (1)(f), C54 (1): the draft's "Instacart's row 'twin N0'" is the row C55 (1)(f) labels "W0 vs N0" and the display labels "Instacart, twin N0" (V8-7); C55 (2): the N0 sentences print in Supp. S8 (V8-4).
- C53's forms are not used (no keep-weight verdict for W0 against N0, as PREREG_v6 (b)); correct.
- C45's predicate forms: the draft's example "led its twin in every draw on {S}; trailed its twin in every draw on {S}" uses semicolons, while the implemented predicate_statement (display lines 597-611) joins with ", " / ", and" (semicolons only when a predicate holds a comma). 6 (b) should defer to that function rather than restate the joiner.
- Wording rules: no "odds-shift", "replication", "equivalen*", causal start language or "significant" in the draft (grep). "therefore" occurs only inside the quoted C46 sentence.
- "(at cap 2)" placement: "after its name" collides with "(n = k)", which also follows the name inside a group (C45). Fix the order: name, "(at cap 2)", "(n = k)".
- The two twins: 6 (b)'s sentences open with "With both arms started at the weighted arm's prior", so "its twin" reads as N0; acceptable. In 6 (c) the C54 (1) form avoids "its twin" altogether; use it.

Replacement texts:

6 (b) (V8-4, V8-13): "(b) Supp. S8 prints, after PREREG_v6 6 (b)'s Instacart sentences (C55 (2); Section 6 points there), "With both arms started at the weighted arm's prior, at the B* comparison cells the weighted arm {p}." and "On rare-tercile recall@7, with both arms started at the weighted arm's prior, at the B* comparison cells the weighted arm {p}.", {p} over the four benchmarks in C45's predicate forms, grouped as predicate_statement() prints them in the plan's order ("on the four benchmarks" when all share one predicate, then followed by "({S} at cap 2)" naming the moved settings), "(at cap 2)" directly after a moved setting's name and before its "(n = k)". The same two sentences print for the B60 comparison cells after them; the body prints no sentence of this plan but 6 (c)."

6 (c) (V8-5): "(c) One change to C46 (4), extending PREREG_v6 6 (c) as worded by C54 (1) from Instacart to the four benchmarks: when the start sentence names a benchmark or Instacart among the settings where the weight led its twin from its weighted prior, its first sentence ends with one clause "; on {S} it {p'}" over those settings, {p'} C54 (1)'s predicate for W0 against N0 on MAP@7 (benchmarks: the B* comparison cell; Instacart: its cell), grouped as predicate_statement(every=False) prints it, in the plan's order with Instacart last, "(at cap 2)" directly after a moved setting's name and before its "(n = k)"; a setting whose comparison is incomplete takes C54 (1)'s incomplete form. This prints wherever the start sentence prints. Its second sentence ("Whether a class weight pays therefore depends on where the booster starts.") counts a benchmark among the settings of its condition only if W0 against N0 on MAP@7 at its B* comparison cell is R2 there (with or without "(n = k)")."

6 (e) (V8-8, +10 words): "(e) Section 6's paragraph on what a verdict can and cannot separate states the counts as they stand after this plan (a same-start twin on five of the seven settings, the benchmarks' cells registered after W0's draw results were known; start and weight move together on Santander and bookmarks) and keeps its Instacart facts."

## D. Code

Trainer (code/mulan_factorial.py):
- n0 = _cfg("n") with arm "n0" and boost_from_average False (line 199); lgbm_params sets boost_from_average False for n0 (406); label_weight 1 and no scale_pos_weight for n0 (416, 432); trees/rate/leaves/seed from the module constants; draws by the unchanged draw_mask; checkpoints CHECKPOINTS; num_threads = 1 per label when --n-jobs > 1 (495) as PREREG_v4; run_meta records boost_from_average False and scale_pos_weight None (check_v8_run asserts both and that the first label equals a direct unweighted fit with boost_from_average=False). checkpoint_margins keeps a stopped booster's last margin (437-449), as section 2 says. V8_CONFIGS = 15, disjoint from the earlier grids, each equal to PREREG_v4's n at the same cell except arm and start (check_v8_config_names).
- main() guard, exercised with the queue's shapes: the queue's own invocation passes the argument checks and is refused at provenance (dirty tree here; on a clean worktree it is refused with "has no commit" until the plan is committed, lines 1162-1163, via run_provenance.provenance(plan=...) whose prereg_commit is `git log -1 -- <plan>`). Refused at argument parsing: fx_n_* mixed with fx_n0_* under --plan v8; fx_n0_* under --plan v4; fx_n0_* on bookmarks; --plan v8 without --configs; a duplicated configuration. --plan v8 with only PREREG_v4 configs is refused by the dataset/plan check (1157-1159). run() skips finished configurations (config_done), so a restart never recomputes. Nothing is written before the guards (the trainer keeps no invocation log).

Analysis (code/factorial_analysis.py):
- Fixed mode with a path template: resolve() (704-708) builds Path(tpl)/T<k> for a template containing a separator and records ref_label(tpl) = parent/name; the weighted arm stays under --arrays; fixed_cells records ref_label for both (692); the invocation log writes fixed=<ref_label> (1107-1108). Selftest (h2) asserts identical scores and categories to the in-root case and no machine path in the JSON. --fixed with a path template under any plan but v8 is refused (1095-1096); --plan v8 requires fixed mode, T<k> layout, --fixed-checkpoint and a setting name mulan_<ds>_n0_<...> (1092-1094). plan_guard refuses an absent, uncommitted or edited plan file (155-168). A well-formed invocation appends its line to artifacts/results/factorial_invocations.log before plan_guard runs (by design); I did not run one.
- Rare tercile: --prior-meta $MO/<ds>/fx_n_cinf_full/run_meta.json is the file PREREG_v4's analyses used by default (main: `args.prior_meta or (twin_arrays or arrays)/fx_n_cinf_full/run_meta.json` with --arrays $MO/<ds>), and the mild analyses via --twin-arrays; load_prior (402) and rare_tercile_mask (202, stable argsort of n_pos/n_train) are deterministic, so the tercile is identical (corel5k 124, bibtex 53, corel16k 51, enron 17 labels in the opened files).
- Windows paths: parse_arm_map partitions each comma part at the first "=", so "n=C:/dev/.../fx_n0_c5_{draw}" parses; is_path_ref is true by "/" and by is_absolute; ref_label gives "corel5k/fx_n0_c5_{draw}". MSYS path conversion under Git Bash did not corrupt the same shape before: instacart_factorial.json (workstation A) records fixed_reference "outputs_capsel_draws/weighted_bfa0", i.e. the "arm=C:/..." argument arrived intact. A path with a comma or "=" would break parse_arm_map; none of the queue's paths has one.
- Gap (V8-20): no run_meta consistency check in fixed mode.

## E. Queue script

- `declare -A CELLS` needs bash >= 4.0; Git for Windows has shipped bash >= 4.3 since 2015 (this machine's MSYS bash: 5.3). Portable form: `cells_of() { case "$1" in corel5k) echo "inf:60 5:600";; bibtex) echo "2:60 2:180";; corel16k) echo "inf:60 2:600";; enron) echo "5:60 2:300";; esac; }` and `for cell in $(cells_of $ds)`. The table equals section 2's.
- Dedupe: `tr ',' '\n' | awk '!seen[$0]++' | paste -sd, -` works in Git Bash; gives 10/5/10/10 = 35, matching the plan and the trainer's duplicate refusal.
- Tag rule `T = 60 -> b60 else bstar` is correct for these cells (B* checkpoints 600/180/600/300); positional would be safer. Not a defect for this run.
- Guards: worktree at $COMMIT, clean tree except the invocation log, plan committed, both earlier EB queue logs contain their end lines ("EB v5 queue end", "EB v6 queue end"); --fetch-only pin check; PREREG_v4 roots present. Missing: no check that $MO/$ds/fx_w0_c<cap>_h*/T<T> exist (an analysis would fail later with rc != 0, logged, not fatal); no lightgbm version comparison with PREREG_v4's run_meta.
- Paths MD/MO/MO8 as in v6; RET on the shared drive identical to v6 (UTF-8 bytes intact).
- `--fixed-checkpoint $T` per cell, `--fixed "w0=fx_w0_c${cap}_{draw},n=$MO8/$ds/fx_n0_c${cap}_{draw}"`, `--prior-meta $MO/$ds/fx_n_cinf_full/run_meta.json`, `--eps-rare 0.02`, `--plan $PLAN`, `--machine-code A`: consistent with sections 2-5 and 8. `{draw}` is literal inside double quotes.
- Two settings per dataset named mulan_<ds>_n0_b60 / _bstar: consistent with section 3-5. The output file names (mulan_<ds>_n0_<tag>_factorial.json) should be written into section 8 so the display's inputs are registered.
- `set -u` without `set -e`: a failed training still runs the analyses (rc logged); matches v6.

## F. What the display code will need that the plan leaves undefined

- Loader: eight files; accept compared cells "fx_w0_c<cap>_{draw}/T<k>" against "<ds>/fx_n0_c<cap>_{draw}/T<k>"; map the suffix b60/bstar to the two table cells; derive "moved" by comparing the cell's cap with PREREG_v4's selection.w0.{B60,Bstar}.cap (say in 6 (a) that the mark is derived that way, or that section 2's table is authoritative).
- Instacart rows in the new columns (en dash; keep the "Instacart, twin N0" row), N0's B* mean (C55 (1)(c)), column order (proposal: after "weighted-prior start (W0)", before "selected c/T"), header "twin N0" vs the row label.
- "(n = k)" per cell and its rendering with the "c2" superscript (V8-17).
- 6 (a) adds both cells to the body while 6 (b) says "B60 cells print in the supplement only": sentence rule vs table rule differ by design; say "sentences" (V8-13).
- S8 labels ("PREREG_v8 6 (b)"), Table S-P row, S-F rows for the medians (6 (g) covers these in substance).
- The abstract: with 6 (c) the start sentence can grow by up to four settings' predicates plus Instacart; C60 (8) is the overflow rule and should be cited (V8-14).

## What would let a reviewer say the plan was shaped by known outcomes

1. The plan was written after opening 1, i.e. after the author saw that Instacart's only same-start comparison is R3 and after W0's categories on the four benchmarks were known (so the author knows on which benchmarks the same-start clause will reach the abstract). Disclosed in 0 (ii)-(vi) except the P-list point (V8-11); the forms are fixed for every category and no selection exists, which is the defence.
2. The reason given for the cap-2 move is overstated (V8-1). If N0 at cap 1 turns out to split on most labels, the move looks like a choice among {2, 5, inf} made with W0's validation table at cap 2 in hand (V8-2). State it as a rule and disclose the validation table.
3. "W0's side of every comparison is known" and "all opened" are inexact in section 0 (V8-2, V8-3): the v7 check's V1 class, which C57 cites as a reason PREREG_v7 was withdrawn.
4. The print rules are not implemented before filing (V8-9), as in v7.
5. The body's confound paragraph would say of Instacart "registered after its full-data result was known" and of the benchmarks nothing (V8-8).
6. Bookmarks, the one benchmark where R3 is reachable (C46 (3)), is left out for a machine reason; XGBoost for an unclear one (V8-10). Both reasons are legitimate; the XGBoost one must be stated plainly.

## Sources read / not read

Read: v7_check/report.md; the v8 draft; fx_queue_eb_v8.sh and fx_queue_eb_v6.sh; `git diff` of the two code files and the files themselves (guards, provenance via code/run_provenance.py, resolve/ref_label/is_path_ref/parse_arm_map/load_prior/rare_tercile_mask/check_fixed, synthetic_dataset, checkpoint_margins, run/config_done); both selftests (run; logs in the scratchpad as v8_check_trainer_selftest.log and v8_check_analysis_selftest.log); prereg/PREREG_v4_factorial.md, PREREG_v6_factorial.md; deviations rows C37, C41, C45, C46, C47, C49, C51, C53, C54, C55, C56, C57, C58, C60; fx_open_2026-09-27/: the four PREREG_v4 benchmark JSONs (selection, caps, draws, checkpoints, compared_cells, rare_tercile_labels count, plan), C60_row_as_filed.md, OPENING_LEDGER.json, instacart_factorial.json (fixed_reference, fixed_cells only), instacart_n0_factorial.json (decisions, fixed_cells, layout only); main.tex lines 270-280 and 314-322; scripts/make_factorial_display.py (grouping, N0 clause and row constants, loader checks). A synthetic LightGBM script (no project data).

Not read: fx_logs/*.json and analysis_*.log, fx_results/, fx_display_real_partial/, anything under G:/, anything under C:/dev/msc-thesis/experiments/; the decisions, per-draw or summary blocks of the four benchmark JSONs, the mild JSONs, bookmarks and Santander JSONs; no real-data arrays or run_meta files.
