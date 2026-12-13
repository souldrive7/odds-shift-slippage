# W1-07 Theory Auditor: THEORY.md

Agent W1-07, Stage 1, 2026-09-26. The audit was read-only: I read draft 13, the arXiv source, the code, two inventory files, PREREG_v3/v4/v6, deviations.md, public library documentation and library source.

- **Outcome blindness.** I opened no sealed file, and no incident occurred (see "Forbidden areas").
- **Numbers quoted.** Every number below is one of the following:
  - a released macro from `C:/dev/oss-d13/publications/shared/figures/numbers.tex` (content allowed);
  - a value from a registration;
  - an arithmetic check on synthetic numbers.
- **Checks I ran.** The only computations I ran were closed-form checks in a scratch Python session: the Newton step, XGBoost's one-step intercept, the float32 threshold and the budgets. None of them touched project data.

Notation used throughout:
- `D` = draft 13 source, `C:/dev/oss-d13/publications/ecir/`.
- `R` = repository `C:/dev/odds-shift-slippage/`.
- Score-level slippage: `s_ij = ln w_j - (f^W_ij - f^N_ij) = (f^N_ij + ln w_j) - f^W_ij`. This is the working definition. It equals `-delta_j(x_i)` in Theorem 1's notation (D main.tex:162).

---

## 0. Summary (for the integrator)

**1. The working claim is supported with qualifiers. Two terms must be redefined.**
- Draft 13 defines "class-weight slippage" as a metric difference, `M_sh - M_w` (D main.tex:103-111). The released package does the same: `slippage_loss` (R src/oddslip/core.py:85) and `"slippage"` (R src/oddslip/audit.py:73).
- Draft 13 defines "promised shift" as a metric difference too, `M_0 - M_sh` (D main.tex:108; supplement_extra.tex:8 calls it the "predicted cost").
- Under the fixed terminology, both are score-level. The two old metric quantities become the ranking consequence of slippage, through two exact identities:

  (raw weighted scores) = (shifted twin) - s  
  (inverted weighted scores) = (twin) - s

**2. The sign flips relative to the draft.**
- Score-level slippage is positive for a *shortfall* and negative for an *overshoot*.
- The draft's convention is "positive = the weighted arm did worse" (D main.tex:96). That does not carry over.
- In both Santander headline regimes the two signs are expected to be opposite:
  - Uncapped: metric slippage is `+0.529` (numbers.tex:2533). Every saturated cell must have negative score slippage (overshoot), except where the twin itself scores the cell above `17.33 - ln w_j`.
  - Capped at c=2: metric slippage is `-0.153` (numbers.tex:2549), while the realized share is below 1.

**3. Theorem 1 is correct as printed, and the proof in Supp. S9 (D supplement.tex:967) is complete.** Its useful core is part (b), and it restates cleanly in slippage form:

  `|s_ij(T) - (ln w_j - a_j)| <= 2 T eta c`

  - `a_j` is the weighted arm's start offset over the twin.
  - The start sets slippage's value at initialization. The step budget bounds how far training can move it.
  - This is an exact, non-causal statement. It is the honest content of the phrase "start and budget as boundary conditions".
  - "Step-budget feasibility bound" is a good name for (b). Part (a) is a one-line lemma. Part (c) is a corollary: under the default start with `w = n_-/n_+`, the inverse counts the prior logit twice.

**4. New factual error in the XGBoost start rule. It affects D main.tex:116, D main.tex:255, D supplement_extra.tex:216, deviation C33(a), and RECONCILED.md B6.**
- In XGBoost 3.2.0, with `scale_pos_weight != 1`, the automatic intercept is **one Newton step from margin 0**. That value lies in (-2, 2) nat.
- It equals the weighted prior only when `w n_+ = n_-`, i.e. when `w = n_-/n_+`. For `sqrt(n_-/n_+)` it is neither start. At prevalence 0.001 it gives -1.88, against a weighted prior of -3.45 and a default start of -6.91.
- Sample weights, by contrast, give the exact weighted mean.
- Details in §4.6.

**5. Other code-level facts that bound what the theory can claim:**
- The factorial stores only float32 probabilities. Score slippage is therefore right-censored at margin 17.33.
- The released package's inverse and the paper code's inverse differ on cells stored at 1.0.
- LightGBM silently resets the start of `boost_from_average=False` arms whose first tree cannot split.
- Hessian-based leaf constraints scale with `w`, so a "matched" twin is not matched in effective regularization.

---

## 1. Definitions table

"Draft" = draft 13 (D). "Code" = repository (R). In the Discrepancy column, "OK" means consistent after verification.

| Symbol | Draft 13 definition (file:line) | Code definition (file:line) | Discrepancy |
|---|---|---|---|
| `f`, raw score / logit (`F^w_j`, `F^0_j`) | "logits are in nat" (main.tex:96). Theorem 1 uses `F^w_j(x)`, `F^0_j(x)` (main.tex:162). | Raw margins: `predict(raw_score=True)` (santander_train/train_models.py:203-205; mulan_factorial.py:411-422), saved only with `--save-margins` (santander_train/train_matched_pair.py:423-425; instacart_train/train_matched_pair.py:403-405). Everything the audit reads is the logit of *stored float32 probabilities*: `_logit32` (twin_shift.py:38-40); `logit` with clip `EPS=1e-15` (run_experiment.py:53, 98-100; core.py:30-36). | **Raw margin vs logit(float32 p).** A float32 of `sigma(z)` equals 1.0 for `z >= 17.33`. So `f^W` is censored there, and near-1 logits carry quantization error of about 0.1-1 nat for z between 15 and 17. The checkpointed factorial fits cannot save margins (santander_train/train_matched_pair.py:218-219; instacart_train/train_matched_pair.py:304-305). MULAN factorial margins are not saved (mulan_factorial.py:494). The working definition's "raw score" is therefore not what the registered factorial can compute. |
| `w_j` | `w_j=n_{-,j}/n_{+,j}` (main.tex:116). Milder weight `sqrt(n_-/n_+)` (main.tex:235). Positive-class loss multiplier. | `n_neg/max(n_pos,1)` on the fitted rows (mulan_factorial.py:388-395). Also `(n-n_pos)/max(n_pos,1)` (santander_train/train_matched_pair_xgb.py:222) and `multiplier*(n_neg/max(n_pos,1))**power` (train_models.py:133, 176). | OK, per label. Computed on the rows each draw fits, which Theorem 1(c) needs. For labels with no positives, `w = n` and the label is not trained (mulan_factorial.py:467). |
| `ln w_j` | Natural log, in nat (main.tex:96). | `np.log` (core.py:62; audit.py:52; twin_shift.py:86). | OK. |
| start `s_0` (default start, weighted prior) | Default start = `logit pi_j`. Weighted prior = `logit pi_j + ln w_j`, "the best constant of the w_j-weighted loss" (main.tex:96). Theorem 1(b) uses `s^init_j` and offset `a_j` (main.tex:164). | **LightGBM:** `BoostFromScore` averages labels with sample weights only. `scale_pos_weight` multiplies gradients and hessians only (library source, see §4.6). Checked by test (tests/test_lightgbm_start_rule.py:37-56, 62-91). W0 is `scale_pos_weight` with `boost_from_average=False`, i.e. margin 0 for `w=r` (mulan_factorial.py:147-157, 379-380; train_models.py:152-154, 183-184). W0h uses sample weights with `boost_from_average` on (mulan_factorial.py:404-405). **XGBoost, Santander:** base margin `logit pi_j` for W and N; automatic intercept for W0 (santander_train/train_matched_pair_xgb.py:223-256). **XGBoost, MULAN:** automatic intercept, no base margin (learners.py:49-53). | (i) The XGBoost automatic intercept equals the weighted prior only for `w = n_-/n_+` (§4.6). (ii) The LightGBM `boost_from_average=False` start is not guaranteed when the first tree cannot split (§4.5 L5). (iii) The weighted prior's best-constant derivation is correct: minimizing `-w n+ ln p - n- ln(1-p)` gives `logit p = logit pi + ln w`. |
| `T`, `eta`, `c` | `T` trees at rate `eta`; leaf-step cap `c` = `max_delta_step` clips every tree's leaf values to `[-c,c]` (main.tex:96). | `T=60`, `eta=0.05` for the released pairs (numbers.tex:888-889). Factorial: 600 trees with checkpoints every 60, `LEARNING_RATE=0.05`, caps `{0.3,0.7,1,2,5,inf}` (mulan_factorial.py:127-138, 369-385). | Verified in both libraries: the leaf value is clipped **before** multiplication by `eta`, so each tree moves a score by at most `eta c`. LightGBM docs: "the final max output of leaves is learning_rate * max_delta_step". XGBoost `CalcWeight` clips `dw`; `ApplyTreeSplit` multiplies by `learning_rate`. Both libraries compute the **split gain from the clipped leaf value** (§4.5). |
| step budget | "`T eta c` is the largest move a capped arm can make" (main.tex:96). | `n_trees*learning_rate*cap` (audit.py:61-66). | OK, as a bound on *one* arm's move from its start. The twin-referenced bound is `2T eta c`. A budget-truncated "what-if" uses `min(ln w_j, T eta c)` (run_experiment.py:669, 683), the one-sided value; Theorem 1(b) would give `2T eta c`. This is a choice, not an error; state which. |
| promised shift | **Metric**: `M_0 - M_sh` (main.tex:108). Supp. calls it the "predicted cost" (supplement_extra.tex:8, 289). Score sense in places: "the shift an intervention promises" (main.tex:88), "a promise" (main.tex:82). | `promised_shift = predicted_loss = m_un - m_wi` (audit.py:71; core.py:81): metric. | **Mixed usage inside the draft.** Fixed terminology says promised shift = `ln w_j` (score). Rename the metric one "predicted cost" (Supp. already does). |
| realized shift | "realize a median of only X to Y of `ln w_j`" (main.tex:130). "Realized share: median over labels of the logit shift over `ln w_j` (a logit-level reading)" (main.tex:133). | **Three operationalizations.** (1) `b_prior`, a twin-free prevalence-matching offset (run_experiment.py:662; arXiv main.tex:153). (2) `b_direct`, the per-label median of `logit q - logit N` over cells in `(1e-6, 1-1e-6)` in both arms (run_experiment.py:663-666). (3) The twin ratio: per-label median over cells strictly inside `(0,1)` in both float32 arms of `(logit p^w - logit p^0)/ln w_j`, then the median over labels (twin_shift.py:43-58). | Different inclusion windows, and (1) is not twin-referenced. For W0 the ratio contains the start offset `a_j = ln w_j`: it equals 1 at `T=0` by construction (§3). Excluding cells at 1.0 removes exactly the overshooting cells (censoring bias, §4.5 L6). |
| slippage | **Metric**: `M_sh - M_w`, "positive when the trained ranker loses more than the promise predicts" (main.tex:103-111). "An audit residual" (main.tex:84). | Metric: `slippage_loss = m_wi - m_w` (core.py:85; audit.py:73). | **Definition change required** (score-level, working def.). Theorem 1's `delta_j = D_j - ln w_j` (main.tex:162) equals `-s`. The metric version equals the ranking consequence of `s` on the shifted twin (§3.2). |
| shifted twin | "The logits of an unweighted twin with the same configuration plus `ln w_j`" (main.tex:84, 105). "The twin under post-hoc logit adjustment" (main.tex:112). | `sigmoid(logit(qn)+ln_w)` (run_experiment.py:707, 757); `odds_shift` (core.py:59-62). Both clip logits at `1e-15`. | OK. For `w=n_-/n_+` it is exactly `f^N - logit pi_j`: the twin re-based to a balanced prior. |
| inverse correction | "Subtracting `ln w_j` at serving" (main.tex:71, 80). `F^w_j - ln w_j` (main.tex:163-165). | Paper code: `qc/(qc+w(1-qc))` with `qc = clip(q, 1e-15, 1-1e-15)` (run_experiment.py:257-259; mulan_dose.py:167-168). R-POP: `logit(float64 p) - ln w` (rpop.py:227). **Package:** `q/(q+w(1-q))` **without clip** (core.py:65-69). | **Package vs paper code differ on cells stored at 1.0.** Paper code maps them to `1 - w_j*1e-15`, which orders them by prevalence. The package leaves them at 1.0, so the column index orders them. core.py:3-5 claims numerical identity with the paper code; that is false for saturated arms. |
| saturation | "Stored at exactly 1.0" (main.tex:128, 145). | `(p == 1.0)` (audit.py:57); `(qw >= 1.0)` (twin_shift.py:90); `frac_exact_1` and `frac_ge_1m1e9` (run_experiment.py:678). Supp.: `rho >= 1-1e-3` (supplement.tex:212), `q >= 1-1e-3` (supplement.tex:225), `q >= 1-1e-9` (supplement.tex:258). | **Three thresholds.** Exactly 1.0 means float32 margin `>= 17.33`. `1-1e-3` means margin `>= 6.9`. `1-1e-9` means margin `>= 20.7` in float64, and is identical to `==1.0` for float32 arrays. Name the threshold wherever "saturates" is printed. |
| tie | "ties broken by label column index" (main.tex:96). Prop. 2(ii) (main.tex:192). | Stable `argsort` (core.py:52; PREREG_v3_rpop.md:54). | OK. The inverse's treatment of ties at 1.0 depends on the EPS clip (row above). |
| realized share | main.tex:133 (Table 1), 173 (Figure 2 caption: "over test cells not stored at 0 or 1 in either arm"). Supp. T4 (supplement.tex:716-719). | twin_shift.py:54; make_fig_configmap.py:14-24, 71. | See "realized shift". Median over cells, then median over labels. Undefined where `ln w_j <= 0` (twin_shift.py:51). |
| twin / matched twin | "N, the twin, the unweighted model ... from the default start (its best constant), at its weighted arm's cap and budget (in the factorial, tuned on its own)" (main.tex:96). | Registered: the primary is "each arm at its own selected configuration" (PREREG_v4_factorial.md:70-71); the secondary is "the twin at the same configuration as the weighted arm" (PREREG_v4_factorial.md:73). | **Two different twins under one name.** Score slippage and Theorem 1(b) need the *same-configuration* twin. The keep-weight decision uses the *own-tuned* twin. Name both (§3.4). |
| same-start twin N0 | "N0, a twin from W0's start (Instacart)" (main.tex:96). | Instacart N0: `boost_from_average=False` (instacart_train/train_matched_pair.py:98, 138-139). XGBoost "N0" = the twin (RECONCILED.md:118, 529; refutation_claude.md:57-59). | OK. XGBoost "N0" keeps `logit pi_j` because 3.2.0 uses the unweighted label mean. LightGBM N0 at caps below about 2 can silently revert to `logit pi_j` (§4.5 L5; RECONCILED.md:581 B19). |

---

## 2. Population identity

**Statement** (D main.tex:98-101, Prop. 1). Take:
- a label `j` with weight `w_j > 0`, a constant that multiplies the loss of the positives only;
- a strictly proper binary loss `l`;
- the minimizer `q_ij` of the population risk `E[w_j y l(1,q) + (1-y) l(0,q)]` over **all measurable** scorers.

Then, wherever `p_ij = P(y_ij=1 | x_i)` lies in (0,1):

  `logit q_ij = logit p_ij + ln w_j`

**Derivation, two lines.**
1. Conditionally on `x`, the weighted risk is `(w p + 1 - p) [p' l(1,q) + (1-p') l(0,q)]`, where `p' = w p/(w p + 1 - p)`.
2. Strict propriety gives `q = p'`, hence `logit q = ln(w p/(1-p)) = logit p + ln w`.

Supp. S9 gives the same argument as a tilted distribution (D supplement.tex:963). Prop. 1(a) and (b) (D supplement.tex:965) follow by adding a row-constant or label-specific constant. I checked them and they are correct. One boundary detail: when the base gap exactly equals the log-weight gap, the pair becomes a tie decided by the tie rule. The draft's "reverses exactly the pairs whose base logit gap is smaller" is right about strict reversals.

**Assumptions**, each labelled with how the finite booster in the paper violates it (V = violated, H = holds):
- A1 (V). Minimization is over all measurable functions. The booster is an additive model of `T` trees with 31 leaves each: approximation error.
- A2 (V). The risk is the population risk. The booster minimizes empirical risk on the fitted rows. Rare labels have very few positives: the largest Santander weight is 8,248,932 (numbers.tex:10), i.e. about one positive per 8 million rows. The weighted risk has a small effective sample size.
- A3 (V). Minimization is exact. The booster is truncated at `T` rounds with shrinkage `eta` and cap `c`. This is the step budget, Theorem 1(b).
- A4 (V). The start is irrelevant. That is true only in the converged limit. At finite `T` the start is an initial condition. The default start is `ln w_j` below the weighted arm's best constant.
- A5 (H). The weight is constant per label and applied to positives only. `scale_pos_weight` and positive-row sample weights both satisfy it (library source, §4.6).
- A6 (V). Regularization is neutral to the weight. LightGBM `min_sum_hessian_in_leaf=1e-3` and XGBoost `min_child_weight` act on **weighted** hessian sums, while `min_data_in_leaf=20` counts rows. The same nominal setting constrains the twin more than the weighted arm on rare labels (§4.5 L4; D supplement.tex:772).
- A7 (V). Scores are stored exactly. They are stored as float32 probabilities, and a margin of 17.33 or more is stored as 1.0.
- A8 (V). The partition is common. The weight changes gradients, and therefore the splits. The identity says nothing about which trees are grown.
- A9 (V). Minimization is by exact arithmetic. It is by Newton leaf steps: a leaf's Newton value from the default start overshoots `ln w_j` (main.tex:128; D supplement.tex:973). The formula `(w-1)/(1+(w-1)pi)` is correct (checked in closed form).
- A10 (H, but needed for ranking). The identity is about scores. A top-K list also needs a tie rule.

**Known exact case, for the Related Work.** For a *correctly specified* logistic regression with an intercept, class weighting or case-control sampling changes only the intercept, by `ln w`, asymptotically (Prentice and Pyke 1979, Biometrika 66:403-411; Manski and Lerman 1977, WESML; King and Zeng 2001 cite this as "prior correction"). There, slippage vanishes asymptotically. The boosters violate A1, A3, A4, A6-A9, which is why the finite question is non-trivial.

---

## 3. Slippage decomposition

### 3.1 Well-posedness and sign

The working definition `s_ij = ln w_j - (f^W_ij - f^N_ij)` is well-posed per cell `(i,j)` under three conditions:
1. Both arms score the same rows.
2. `w_j` is fixed.
3. The twin is fixed.

**Slippage is a property of the pair, not of the weighted model.**
- The same W0 has `s(T=0) = 0` against N.
- Against N0 it has `s(T=0) = ln w_j`.
- So "the matched twin" must be defined once (§3.4).

**Sign.** `s` is "predicted minus realized". That is consistent with the draft's phrase "predicted minus realized" (D main.tex:96). It is **not** consistent with the draft's "positive = the weighted arm did worse":
- `s > 0` is a shortfall, `s < 0` an overshoot.
- The ranking effect of a shortfall can be positive or negative.
- Santander shows this: capped arms fall short of `ln w_j` (realized share 0.19-0.75, numbers.tex:2609-2610), yet lose *less* than predicted (metric slippage -0.217 to -0.026, numbers.tex:2564-2565).

**Recommendation.** "Class-weight slippage is positive when the weighted arm realized less than the promised shift (a shortfall) and negative when it realized more (an overshoot); its ranking consequence has no fixed sign."

### 3.2 The exact bridge to ranking consequences

This follows from the definition alone, with no assumption:

- (E1) `f^W_ij = (f^N_ij + ln w_j) - s_ij`. Raw weighted scores are the shifted twin minus slippage.
- (E2) `f^W_ij - ln w_j = f^N_ij - s_ij`. The inverse is the twin minus slippage.

Consequences:
- The draft's metric slippage `M_sh - M_w` is exactly the ranking consequence of `s` applied to the shifted twin. The draft's "inverse returns X%" is the ranking consequence of `s` applied to the twin.
- A pair (j, k) that the twin orders `j` above `k` in row `i`, with logit gap `g > 0`, stays ordered after the inverse iff `s_ij - s_ik < g`.
- Theorem 1(a) is the special case where `s_i.` is constant over labels.

### 3.3 Decomposition

Write each arm's score as start plus tree sum: `f^A_ij = s0^A_j + m^A_ij`. Let `a_j = s0^W_j - s0^N_j`. Then:

  `s_ij = (ln w_j - a_j)  -  (m^W_ij - m^N_ij)`

The first bracket is (i), the start term. The second is the tree term, which contains (ii) and (iii).

**(i) Start term, `ln w_j - a_j`. Known exactly from the configuration; it needs no data.**

| Arm | `a_j` | Start term |
|---|---|---|
| W, default start | 0 | `ln w_j` |
| W0 (`w=r`, start 0) and W0h (sample weights) | `ln w_j` | 0 |
| Zero-margin control at `sqrt(r)` | `2 ln w_j` (D supplement_extra.tex:280) | `-ln w_j` |
| XGBoost `sqrt(r)` under the automatic intercept | none of the above (§4.6) | none of the above |

**(ii) Budget term.** `|m^W - m^N| <= 2 T eta c` (Theorem 1(b)). With `c = inf` there is no bound.

**(iii) Finite-sample, structural and regularization effects.** This is everything that makes `m^W - m^N` differ from what the two arms would need in the population. Relative to the population targets `g^W = logit p + ln w` and `g^N = logit p`:

  `s = e^W - e^N`, where `e^A = g^A - f^A` is each arm's logit-scale error against its own target.

Each `e^A` splits into four parts:
- approximation error (tree class);
- estimation error (finite and weighted sample);
- optimization error (truncation from the start, bounded by the budget);
- regularization bias (hessian-scaled constraints, §4.5 L4).

Slippage cancels whatever error the two arms share. That cancellation is the case for the matched twin.

**(iv) Calibration.** It does not enter the raw-score `s` at all. It enters the *ranking consequence* after calibration.
- A per-label non-decreasing map removes any per-label monotone component of `f^W` relative to `f^N`.
- After separable calibration, only three things matter:
  - the part of `s` that changes the **within-label order** of `f^W` relative to `f^N`;
  - ties at 1.0 (D main.tex:192, Prop. 2(ii));
  - calibrator estimation error.
- In the population both arms calibrate to `p` (D supplement.tex:969). So the calibrated matched-twin comparison, which is the keep-weight decision, measures **only finite-learner effects of the weight**. Population theory predicts no calibrated difference, in either direction.

**What is measurable with the available runs:**
- (i) Exactly, from `run_meta`.
- The tree term per cell. Measurable from stored arrays wherever both arms are strictly inside (0,1) in float32. It is censored at stored 1.0.
  - Under caps with `T=60`, `c<=5`, every start `<= 0`: `T eta c <= 15 < 17.33`. So **no censoring is possible**. This is a consequence of (b); see §4.4.
  - For uncapped arms and for B* budgets up to 600 trees, censoring is possible.
- The start's total effect on slippage, direct plus trajectory. W and W0 share data, weight, seed, cap and trees, and have identical gradients (tests/test_lightgbm_start_rule.py:48-56). So `s^W - s^W0` is an exact single-factor contrast per run. It is T3: single runs.
- The budget's role. Measurable through the cap sweep (single runs) and the factorial checkpoints (sealed).
- Splitting (iii) into truncation vs estimation vs approximation is **not identifiable on real data**. It needs known marginals: the synthetic study of Supp. S5 (D supplement.tex:239-254) is the only place.
- (iv) Measurable as the gap between the raw and calibrated comparisons, plus the within-label AUCs (D main.tex:195).

**What is confounded:**
- At **metric level**, a W0-vs-N lead mixes the weight with the start. This holds in every factorial setting except Instacart's cell, the only one with N0 (D main.tex:251, 267).
- At **score level** there is no confound. The start term is known by construction, and `s^{W0 vs N} = -(m^W0 - m^N)` is the tree term alone.
- **"Separating the weight from the start" is partly ill-posed for W0**, because the weighted prior is a function of `w`. The absolute start can be held fixed (N0). But N0 then starts `ln w_j` away from *its own* best constant, which is the mirror handicap (RECONCILED.md:570 B8; deviation C41(b)).
- No twin matches both criteria at once: same absolute start and each arm at its own best constant.

### 3.4 Is "boundary condition" honest?

Yes, with a precise meaning. In the mathematics:
- the start is an **initial condition**: it sets `s(T=0) = ln w_j - a_j`;
- the step budget is a **reachability radius**: it bounds `|s(T) - s(0)| <= 2T eta c`.

Neither statement is causal. Both are identities or bounds on the training map.

**Recommended wording:** "the start sets slippage's initial value and the step budget bounds how far training can move it; both are coordinates of the audit, not explanations of the ranking outcome."

This respects the rule against causal phrasing of the start (COMMON_RULES §4). It also avoids under-claiming: at score level the start's role is *arithmetic*, not a hypothesis.

What the theory does not license:
- saying that the start or budget *explains* a ranking or keep-weight outcome;
- generalizing a single W-vs-W0 contrast (T3) beyond its run.

**Matched-twin definition to adopt.** Two twins, two jobs.

| Name | Definition | Used for | Registration |
|---|---|---|---|
| Matched twin (same configuration) | Same data and hyperparameters (T, eta, c, leaves), no weight, started at its own best constant `logit pi_j` | Slippage and Theorem 1(b) | PREREG_v4 secondary, PREREG_v4_factorial.md:73 |
| Own-tuned twin | The twin at its own validation selection | The keep-weight decision | PREREG_v4 primary, PREREG_v4_factorial.md:70-71 |
| Same-start twin | N0 | A secondary control, Instacart only | PREREG_v6 |

D main.tex:96 currently merges the first two under "N".

---

## 4. Theorem 1

### 4.1 Exact statement (D main.tex:160-166) and proof status

Fix a row `x`. Let `D_j = F^w_j(x) - F^0_j(x)` and `delta_j = D_j - ln w_j`. Note `delta_j = -s`.

**(a)** If `delta_j` does not depend on `j`, subtracting `ln w_j` returns the within-row order of `F^0`.
- Condition: row-wise label-independence of the residual.
- It is sufficient, not necessary. The necessary and sufficient condition for a pair is §3.2.

**(b)** The setup: the twin starts from a constant `s^init_j`; the weighted arm starts from `s^init_j + a_j`; both add `T` trees with leaves clipped to `[-c,c]` and scaled by `eta`. Then:
- `|F^w_j - s^init_j - a_j| <= T eta c` and `|D_j - a_j| <= 2 T eta c`.
- Shared start (`a_j=0`):
  - a label-independent residual requires `|ln w_j - ln w_k| <= 4 T eta c` for all `j, k`;
  - `delta_j = 0` requires `|ln w_j| <= 2 T eta c`.
- Weighted prior (`a_j = ln w_j`): `|delta_j| <= 2T eta c`.
- Conditions:
  - the same `T` and `eta` for both arms;
  - one tree per round per label;
  - leaf values clipped before shrinkage (verified in both libraries, §1);
  - constant starts.

**(c)** Both arms start at `logit pi_j`. Then:
- the prevalence-matching offset `b_j` satisfies `|b_j| <= T eta c`;
- if `w_j = (1-pi_j)/pi_j`, the corrected score of `j` exceeds that of `k` in every row whenever `ln w_k - ln w_j > T eta c`.
- Conditions:
  - `w_j = n_-/n_+` on the *same fitted rows* as the start;
  - `T eta c` finite.
- Only the weighted arm's start is used. "Both arms" is stronger than needed.

**Proof status.** A full, short proof is in Supp. S9 (D supplement.tex:967): telescoping for (b); monotone bisection plus interval comparison for (c). I verified every step. The sketch at D main.tex:167 is correct.

Minor gaps:
- The existence of `b_j` uses continuity and the limits of the mean as `b -> +/-inf`. It is not stated.
- `b_j` is never used in the ECIR body. It is a leftover from arXiv Prop. 2 (arXiv main.tex:151-157), where it defined the twin-free realized shift.
- The arXiv version is Prop. 2 plus Corollary 2 (arXiv main.tex:151-163), with the same content and no longer proofs.
- The proof is standard: a bounded-increment telescoping argument. It is not cited to a source, and needs no citation.

### 4.2 Is "Theorem" the right weight? Recommended restructure

The mathematical content is a 3-line bound. An ECIR reviewer is likely to see "Theorem" plus a telescoping proof as inflated. Recommended structure:

- **Lemma (row-constant residual)** = old (a) + the pairwise condition of §3.2.
- **Proposition, "step-budget feasibility bound"** = old (b) in slippage form:

  `|s_ij(T) - (ln w_j - a_j)| <= B_W + B_N`, where `B_A = T_A eta c_A`. This reduces to `2T eta c` for a same-configuration twin.

  Consequences:
  - Default start: `s_ij >= ln w_j - 2T eta c` in every row. A shortfall is **guaranteed** for every label with `ln w_j > 2T eta c`: a sign prediction that is checkable before training from metadata alone. audit.py tier 0 already computes the budget (R src/oddslip/audit.py:61-66).
  - Weighted prior: `|s| <= 2T eta c`.
  - Uncapped: nothing.
- **Corollary, "the inverse counts the prior twice"** = old (c), generalized:
  - For `w_j = r_j^e` (`e >= 0`, `r_j = n_-/n_+`) from the default start: `F^W_j - ln w_j = (1+e) logit pi_j + m^W_j(x)`, with `|m^W_j| <= T eta c`.
  - So after the inverse, labels with `(1+e) |logit pi_j - logit pi_k| > 2 T eta c` are in prevalence order in every row.
  - `e=1` recovers (c). `e=1/2` covers PREREG_v6's `sqrt(n_-/n_+)` arms, which the current (c) does not.
  - The twin and the raw weighted arm lock at `|logit pi_j - logit pi_k| > 2T eta c`, i.e. the `e=0` threshold.
  - Also: `(inverse) - (twin) = logit pi_j + (m^W - m^N)` exactly. **Relative to the twin, the inverse adds the prior logit a second time, up to `+/- 2T eta c`.**
- **Remark (no saturation under a small budget)** is in §4.4.

"Step-budget feasibility bound" is **apt for (b)**: it bounds which promised shifts are reachable. It is **not apt for (c)**, which is a ranking corollary, or for (a), which is algebra. Its role is diagnostic:
- it says which labels cannot keep the promise in a given configuration;
- it says why the inverse is locked to prevalence there.

It does not predict how much slippage occurs inside the feasible region.

### 4.3 Tightness

- **One arm, `|F - s0| <= T eta c`.** Attained whenever every tree puts `x` in a leaf clipped the same way.
  - This is the *typical* case for the weighted arm on rare labels at the default start.
  - A positive-containing leaf has Newton value up to `1/pi_j`. That is about 79 at `ln w = 4.36` and about `8e6` at `ln w = 15.93`, `>> c`. So it clips at `+c` in every round until the target is approached.
  - So the one-arm bound is close to tight in practice.
- **Twin-referenced, `2 T eta c`.** Attained only when the twin moves the maximum in the opposite direction at the same `x`. That is possible when `c < 1`: positive-free leaves have Newton value about `-1/(1-p)` and clip at `-c`, while the two arms' trees differ. It is not typical.
  - **Practical prediction:** default-start realized share is at most about `T eta c / ln w_j` for rare labels, with `2 T eta c / ln w_j` the hard ceiling.
- **Figure 2 (configmap).** It draws the (b) threshold as the vertical line `x = 0.5` (make_fig_configmap.py:23-24, 71).
  - For default-start markers the theorem's actual frontier is `y <= 2x`, where `y` = the median over labels of the realized share and `x` = `T eta c / median ln w_j`. This holds up to numpy's even-count median averaging (24 Santander labels), by AM-HM.
  - W0 markers are not subject to it, since the start supplies `a_j = ln w_j`.
  - Adding the `y = 2x` line would show the bound rather than one point of it.

### 4.4 What the theorem predicts: saturation uncapped, partial realization capped

**Uncapped (`c = inf`).** (b) and (c) are vacuous. The draft says so (D main.tex:183). Saturation is **not** a consequence of Theorem 1. It comes from the Newton-overshoot heuristic (D main.tex:128; D supplement.tex:973, which itself says "a heuristic") combined with float32 storage.

A provable one-round version can be stated as a lemma:
- From the default start, a leaf whose unclipped Newton value is `v` stores its rows at exactly 1.0 after one round iff `logit pi_j + eta v >= 17.33`.
- For `w = r`, `v <= 1/pi_j`, so one-round saturation needs `pi_j <~ 0.0021` at `eta = 0.05`. This is a synthetic arithmetic check.
- Saturation of more prevalent labels needs several rounds of overshoot.

**Unit slip in D main.tex:128.** The sentence gives the unshrunk Newton value `(w_j-1)/(1+(w_j-1)pi_j)` nat and calls it "far above `ln w_j`". The first-round move is `eta` times that:
- for the most prevalent Santander label (`ln w = 4.36`, `pi` about 0.0126) it is about 1.96 nat, **below** `ln w_j`;
- it is far above `ln w_j` only for rare labels, or after accumulation.

Add `eta`, or say "a single leaf's Newton value".

**Capped.** Three things follow:
1. *Sign.* The default start gives a guaranteed shortfall (`s > 0` in every row) for `ln w_j > 2T eta c`. Checks:
   - At `c <= 0.7` this holds for all 24 Santander labels (`2T eta c = 4.2 < 4.36`; D main.tex:130; PREREG_v3_rpop.md:25-26).
   - At `c = 5` (`2T eta c = 30 > 15.93`) it holds for no label.
   - On Instacart it is vacuous at the selected `c = 5` and already at `c >= 2` (`2T eta c = 12 > 7.74`; PREREG_v3_rpop.md:27-28).
2. *No saturation (corollary of (b) plus float32).* Under a cap, a stored 1.0 needs `s0 + a + T eta c >= 17.33`.
   - With `T = 60` and `c <= 5`, `T eta c <= 15`. Every start is `<= 0`, so **no capped released arm can store a 1.0**.
   - "A cap removes the saturation" (D main.tex:130) is therefore a theorem consequence, not an empirical finding, and should be printed as such.
   - It does **not** hold for the factorial's B* at up to 600 trees (`T eta c` up to 150).
3. *Magnitude.* Not predicted. There is a mechanism, verified in library source: both libraries compute the split gain from the *clipped* leaf value (XGBoost `CalcGain` calls `CalcWeight`; LightGBM `GetLeafGain` uses `CalculateSplittedLeafOutput` under `USE_MAX_OUTPUT`). Under a binding cap:
   - boosting becomes near **sign-gradient boosting** with step `eta c`;
   - the weight acts only through leaves whose gradient sign it flips, i.e. mixed leaves where `w * sum_pos(1-p) > sum_neg p > sum_pos(1-p)`;
   - so W and N grow similar trees and the realized shift is small. Instacart `c=0.3` has a realized share of 0.02 (numbers.tex:2611).
   - This is a heuristic explanation (T4 level). It is not a theorem.

### 4.5 Counterexamples and limits

- **L1, vacuous regimes.** Uncapped; Santander `c=5`; Instacart `c >= 2` for (b). For (c): Instacart `c=5` (`T eta c = 15 >` spread 5.92), where R-POP's registration itself calls (c) vacuous (PREREG_v3_rpop.md:73-78). "At `c=5` no label is excluded, yet slippage `!= 0`" (D main.tex:130) is correctly framed as "not all".
- **L2, own-tuned twins (the factorial primary).**
  - The twin runs at its own `(T_N, c_N)` (PREREG_v4_factorial.md:70-71). As printed, (b) does not cover it. The bound becomes `T_W eta c_W + T_N eta c_N`, and it is vacuous if either arm is uncapped.
  - Score slippage for the factorial must use the registered **secondary** same-configuration twin.
- **L3, the start absorbs `ln w_j` (W0).**
  - `s(T=0) = 0` by construction. (b) only says `|s| <= 2T eta c`, a bound that *loosens* with `T` and is vacuous uncapped.
  - So "W0 nearly realizes the shift" (D main.tex:84, 155; Figure 2 caption D main.tex:173, "from the weighted prior the four Santander ones do") is mostly **inserted, not learned**.
  - The informative content is that the two tree sums stay close (`m^W0 ~ m^N`). The population identity predicts equal *targets* for the tree parts from the two starts, but different loss curvature, so closeness is not guaranteed at finite `T`.
  - Print "realizes" for W0 with that qualifier.
- **L4, hessian-scaled constraints: the twin is not matched in effect.**
  - LightGBM `min_sum_hessian_in_leaf = 1e-3` (default) and XGBoost `min_child_weight` constrain *weighted* hessian sums.
  - For a label with `pi = 1.2e-7` (`ln w = 15.93`), a twin leaf needs about `1e-3/pi ~ 8,000` rows to be admissible. The weighted arm's positive-containing leaves pass with one positive (hessian about `w pi ~ 1`).
  - With the default `min_child_weight = 1` (XGB-default, D supplement.tex:772) the asymmetry is larger, and XGBoost's `CalcWeight` returns 0 below the threshold.
  - The bound still holds, but part (iii) of the slippage is a regularization asymmetry the start/budget framing does not see.
- **L5, LightGBM resets the start when the first tree cannot split.**
  - Verified in the v4.6.0 `gbdt.cpp`. With `boost_from_average=False` and no `init_score`, a single-leaf first tree is replaced by `ObtainAutomaticInitialScore`. For `scale_pos_weight` arms that is `logit pi_j`, because `BoostFromScore` ignores label weights.
  - Mechanism (derived, and consistent with RECONCILED.md:581 B19): at margin 0, an unweighted child of 20 rows with `k` positives has Newton value `2(2k/20 - 1)`, which is `-1.8` for `k=1`. With `c < 1.8`, positive-poor and positive-free children clip to the same `-c`. By the clipped-gain rule above, every split then has zero gain.
  - So **LightGBM N0 at small caps can silently become N**.
  - W0 at `w=r` is not affected: positive-containing children sit near +2 and positive-free near -2.
  - The registered Instacart N0 is uncapped, so it is not affected.
- **L6, storage and censoring.**
  - The theorem is about raw margins. The audit reads `logit(float32 p)`, which is censored at 17.33.
  - In saturated cells the realized shift is only lower-bounded, so uncapped `s` is only upper-bounded: `s <= ln w_j + f^N - 17.33`.
  - The realized-share statistic drops those cells (twin_shift.py:48), which removes exactly the overshoot.
  - Use a censoring-aware median. It is identified when fewer than half of a label's cells are censored.
  - Or report the censored share beside the median.
- **L7, ties and the inverse.**
  - (a) to (c) assume exact logits.
  - On stored 1.0 cells, the paper's inverse orders labels by prevalence through the `1e-15` clip (run_experiment.py:257-259). This is an implementation-made prevalence lock, uncapped.
  - The package keeps them tied at 1.0 (core.py:65-69).
  - The uncapped "inverse returned X%" (D main.tex:183) depends on this choice.
- **L8, per-row vs per-label.**
  - The bound is per cell. The realized share is a per-label median.
  - A label can have median share 1 and still lose within-label order (AUC) through dispersion of `s` over rows.
  - Only the order-changing part of `s` survives calibration (§3.3 (iv)).
- **L9, (c) is not a list-level theorem.** See §4.7.

### 4.6 Library start rules: verified, plus one correction

- **LightGBM 4.6.0** (pinned: R requirements.txt).
  - `BinaryLogloss::BoostFromScore` computes `pavg = sum(is_pos * weights_)/sum(weights_)` and uses sample weights only.
  - `GetGradients` multiplies by `label_weight` (from `scale_pos_weight`) and by `weights_`.
  - Sources: https://raw.githubusercontent.com/microsoft/LightGBM/v4.6.0/src/objective/binary_objective.hpp and https://lightgbm.readthedocs.io/en/latest/Parameters.html.
  - So `scale_pos_weight` gives the default start, and positive-row sample weights give the weighted prior with identical gradients. D main.tex:82, 155 and test_lightgbm_start_rule.py are **correct**.
  - Caveat: the start reset of §4.5 L5 (https://raw.githubusercontent.com/microsoft/LightGBM/v4.6.0/src/boosting/gbdt.cpp).
- **XGBoost 3.2.0** (pinned). Verified in https://raw.githubusercontent.com/dmlc/xgboost/release_3.2.0/src/objective/regression_obj.cu and .../src/objective/init_estimation.cc:
  - `RegLossObj::InitEstimation` calls `FitIntercept` when `scale_pos_weight != 1`. That is **one Newton step from margin 0** (dummy prediction 0; `FitStump`; `PredTransform`).
  - Otherwise it calls `FitInterceptGlmLike`: the (weighted) sample mean of labels.
  - Consequences:
    - Unweighted (N, "N0"): `logit pi_j`. This matches RECONCILED.md:118 and 529 and refutation_claude.md:57-59 ("XGBoost 'N0' is the twin"). **Confirmed.**
    - `w = n_-/n_+`: the Newton step from 0 is `2(w n_+ - n_-)/(w n_+ + n_-) = 0`, which **is** the weighted prior. So "XGBoost W0 = automatic intercept" (Santander, PREREG_v2/v4) and "MULAN XGBoost `w=r` cells start at the weighted prior" (RECONCILED.md:530, 726) are **confirmed**.
    - **Any other `w`:** the intercept is `2(w n_+ - n_-)/(w n_+ + n_-)`, confined to (-2, 2) nat. It is not the weighted prior `ln(w n_+/n_-)`. Synthetic checks at `w = sqrt(r)`: at `pi = 1e-3` it gives -1.88 against -3.45 (weighted prior) and -6.91 (default); at `pi = 1e-5` it gives -1.99 against -5.76 and -11.51.
    - The "logit -2.0 for labels with about one positive" in deviation C33(a) (prereg/deviations.md:69) and D supplement_extra.tex:216 is this Newton-step floor.
    - D supplement_extra.tex:216 says the intercept is estimated "from the weighted labels". That is imprecise: it is one Newton step whenever `scale_pos_weight != 1`.
  - Versions:
    - 2.0-2.1 used one Newton step for all objectives, so an unweighted intercept of about `2(2pi - 1)`, not `logit pi`.
    - PR #10298 (merged 2024-11-07) introduced the closed-form mean: https://github.com/dmlc/xgboost/pull/10298.
    - Issue #12547 (opened 2026-09-09, closed with PR #12549) makes the `scale_pos_weight` intercept exact in a later release: https://github.com/dmlc/xgboost/issues/12547.
  - Docs: https://xgboost.readthedocs.io/en/stable/tutorials/intercept.html ("Since 2.0.0 ... estimated with one step Newton method" for some objectives; "base_margin ... overrides the base_score").
  - **Corrections needed:**
    1. **RECONCILED.md:568 (B6).** Its proposed replacement text, "under the pinned version 3.2.0 is that weighted prior", is **false for `sqrt(r)`**. The earlier MULAN XGBoost `sqrt(r)` cells started at the one-step intercept (between -2 and 0). That is neither the default start nor the weighted prior. So PREREG_v6's "nothing started at `logit pi_j + ln w_j` for this weight" (PREREG_v6_factorial.md:30-31) stays **true** for XGBoost `sqrt(r)` under 3.2.0, if 3.2.0 was the runtime version, which RECONCILED.md:530 says is unrecorded.
    2. **D main.tex:116** ("XGBoost's own automatic intercept starts a weighted arm at its weighted prior") and **D main.tex:255**, Recipe (3) ("XGBoost: the automatic intercept"). Both are true only for `w = n_-/n_+`. Replace with: "pass the weight as per-row sample weights (both libraries then start at the weighted prior) or set the start explicitly (LightGBM `init_score`, XGBoost `base_margin`); XGBoost's automatic intercept reaches it only for `w_j = n_{-,j}/n_{+,j}` in version 3.2."
    3. **D supplement_extra.tex:216** and **C33(a)**: state the one-step rule.

### 4.7 Part (c), popularity bias, and R-POP

**Is (c) a popularity-bias result?** Yes, in the recommender sense of exposure tilted toward prevalent items.
- The mechanism is exact: under the default start with `w = n_-/n_+`, `ln w_j = -logit pi_j`. So the inverse *adds* the prior logit to a model that never absorbed the promised shift: `(inverse) = (twin) + logit pi_j + (m^W - m^N)` (§4.2).
- The textbook inverse is therefore a post-hoc logit adjustment in the popularity-*promoting* direction.
- It is conditional on three things: the default start, `w = r` (or `r^e`, via the generalization), and a budget small against the log-prevalence gaps.

**How it relates to R-POP (PREREG_v3_rpop.md).**
- PREREG_v3 tests the list-level direction: ARP up and APLT down, at Santander `c=2`. It calls this "the ranked-list consequence that the theorem predicts" (PREREG_v3_rpop.md:37-40).
- (c) is a **pairwise, every-row** lock for pairs beyond `T eta c` in `ln w`. At `c = 2` that is 19.6% of pairs (PREREG_v3_rpop.md:26). The twin is locked on 0% of pairs, since `2T eta c = 12` exceeds the spread of 11.56.
- (c) guarantees nothing for the other 80%. And a list-level mean (ARP) does not follow from a partial pairwise lock.
- **A counterexample to "implies"** (synthetic): two labels with logit gap 0.75 and budget `T eta c = 3`. The weighted arm moves the rarer label `+3` and the more prevalent `-3` relative to the twin's moves. Then `inverse - twin` favours the rare label by `6 - 0.75`, and a list can become *less* popular than the twin's.
- A list-level implication holds only in the limit where every pair is beyond `T eta c`. There the inverse's list *is* the popularity baseline in every row.
- **Therefore** D main.tex:253 ("as Theorem 1(c) implies") and D supplement.tex:790 ("as Theorem 1(c) implies") should read "as Theorem 1(c) predicts for label pairs beyond the step budget". The frozen registration text stays as filed.
- The Instacart probe is out of (c)'s domain, and D supplement.tex:790 says so correctly.

---

## 5. Verdict on the central claim

**Verdict: supported with qualifiers, and two terms need redefining. It does not need a new name.** "Class-weight slippage" can stay. The metric quantities printed today under that name, and under "promised shift", must be renamed:
- "ranking consequence of slippage" (the draft's `M_sh - M_w`);
- "predicted cost" (the draft's `M_0 - M_sh`).

**Wording the theory supports** (3 sentences):

> In a one-vs-rest top-K ranker built from per-label boosted binary scorers, a positive-class weight `w_j` promises to move label `j`'s logits by `ln w_j` in the population, and a finite booster can realize less or more than that; we call the per-cell difference between the promised and the realized shift, measured against a matched unweighted twin with the same configuration started at its own best constant, class-weight slippage. The start fixes slippage's value at initialization (`ln w_j` minus the weighted arm's start offset), and under a leaf-step cap `c` training can move it by at most `2T eta c`, so from the default start every label with `ln w_j > 2T eta c` falls short in every row, and after subtracting `ln w_j` labels farther apart than `T eta c` in `ln w_j` are ranked by prevalence in every row. Because the raw weighted scores equal the shifted twin minus slippage and the inverted scores equal the twin minus slippage, we measure slippage's ranking consequences directly, and we decide whether to keep a weighted configuration by a registered comparison of separately calibrated arms, which the theory does not settle.

**Claims the theory cannot support**, and which should not be printed:
1. That the start rule or the step budget *causes*, *explains* or *decides* a ranking or keep-weight outcome. At score level their role is arithmetic; at metric level it is confounded or single-run.
2. That slippage has a sign-definite ranking consequence. Shortfall helped capped Santander; overshoot hurt uncapped Santander.
3. Any bound on uncapped slippage or on uncapped saturation. Theorem 1 is vacuous there, and saturation rests on a heuristic.
4. That W0 "realizes" the shift as a learning outcome. The start inserts it; only `|s| <= 2T eta c` follows, and only under a cap.
5. That Theorem 1(c) *implies* the list-level popularity metrics (§4.7).
6. That per-label calibration should favour either arm. In the population both calibrate to `p`, so every calibrated difference is a finite-learner effect, and any keep-weight verdict is empirical.
7. That Theorem 1(b) bounds the factorial's primary comparisons. The own-tuned twins have different budgets (§4.5 L2).
8. That XGBoost's automatic intercept is the weighted prior for any `w` (§4.6).
9. Anything about multiclass softmax, neural rankers, pairwise or listwise learning-to-rank, or class weighting in general.
10. That slippage is a new quantity (§6).

---

## 6. Novel-concept check (theory side)

**Closest known formulations:**
- **Prior-shift / Elkan correction error.** Saerens et al. 2002; Elkan 2001; King and Zeng 2001 (prior correction). The correction `logit q - ln w` is exact for the Bayes-optimal or correctly specified model (Prentice and Pyke 1979). The error of applying it to a finite learner is known to depend on calibration (Alexandari et al. 2020, bias-corrected calibration before label-shift adaptation). Slippage is this correction error, measured per cell.
- **Logit adjustment** (Menon et al. 2021, ICLR). They contrast loss re-weighting with post-hoc logit adjustment. For `w = n_-/n_+`, the shifted twin is exactly the post-hoc logit-adjusted twin, and the draft notes this (D main.tex:112). Slippage is **the per-cell residual between loss re-weighting and post-hoc logit adjustment of a matched fit**. Theorem 1(a) parallels class-wise offset results (D main.tex:183, Wang2026BeyondLA).
- **Importance weights lose effect with training** (Byrd and Lipton 2019). **Imbalance corrections miscalibrate** (Wallace and Dahabreh 2012; van den Goorbergh et al. 2022). **Post-hoc threshold shift of calibrated AdaBoost matches cost-sensitive boosting variants** (Nikolaou et al. 2016, cited in the draft at D main.tex:260). This is the closest precedent for "twin plus post-hoc shift vs in-training weight" in boosting.
- **Differential miscalibration.** `s = e^W - e^N` (§3.3): the difference between the two arms' logit-scale deviations from their own population targets.

**The delta, and the honest novelty claim:**
- The *quantity* is not new. It is the residual of the prior-correction / logit-adjustment identity, evaluated against a matched unweighted fit rather than the unknown `p`.
- What is new, and defensible:
  1. The **twin-referenced, per-cell operationalization**. It needs no true marginals, and it nets out the error both arms share.
  2. The **start + budget feasibility bound** for capped boosters, with the start entering additively at initialization. I did not find this in the cited literature; W1-09 (literature) should confirm.
  3. The **exact identities** linking slippage to the ranking of raw and inverted scores in a cross-label top-K list, a setting the binary-decision literature does not address.
  4. The **"inverse counts the prior twice" corollary** for `w = n_-/n_+` from the default start, a popularity-bias mechanism of the textbook inverse.
  5. The **API-dependent start rules** of LightGBM and XGBoost (`scale_pos_weight` vs sample weights; the one-step intercept).
- Suggested phrasing: "we name and operationalize" the residual. Avoid "we introduce a new quantity".

---

## 7. Findings list (priority for the integrator; all read-only, nothing edited)

| # | Priority | Finding | Where |
|---|---|---|---|
| F1 | P0 | Slippage and promised shift are metric-level in draft and package. The redesign needs score-level definitions and the renamed metric quantities. The sign convention "positive = worse" does not transfer; signs are expected opposite in both Santander regimes. | D main.tex:96, 103-111, 108; supplement_extra.tex:8, 289; R core.py:81-85; audit.py:71-73 |
| F2 | P0 | Two twins under one name: same-configuration (slippage, Thm 1(b)) vs own-tuned (decision). | D main.tex:96; PREREG_v4_factorial.md:70-73 |
| F3 | P1 | XGBoost 3.2.0 automatic intercept is one Newton step from 0 when `scale_pos_weight != 1`. It is the weighted prior only for `w = n_-/n_+`. RECONCILED B6's correction text is false for `sqrt(r)`. | D main.tex:116, 255; supplement_extra.tex:216; deviations.md:69 (C33a); RECONCILED.md:568 |
| F4 | P1 | Score slippage in factorial runs is computable only from float32 probabilities, censored at margin 17.33. Realized-share medians drop censored cells. | twin_shift.py:48; santander_train/train_matched_pair.py:218-219; instacart_train/train_matched_pair.py:304-305; mulan_factorial.py:494 |
| F5 | P1 | "W0 nearly realizes the shift" is largely by construction (`s(0) = 0`). | D main.tex:84, 155, 173 |
| F6 | P2 | "As Theorem 1(c) implies" should be "predicts for pairs beyond the budget". (c) is pairwise; R-POP is list-level. | D main.tex:253; supplement.tex:790 |
| F7 | P2 | Theorem 1 should be restated in slippage form as a Proposition. Generalize (c) to `w = r^e` (covers PREREG_v6); drop or use `b_j`. | D main.tex:160-167 |
| F8 | P2 | Package inverse (no clip) differs from paper inverse (clip `1e-15`) on stored 1.0 cells. The package docstring claims identity. | R core.py:3-5, 65-69; run_experiment.py:257-259 |
| F9 | P2 | Newton-step sentence omits `eta`. For the most prevalent Santander label the first-round move is below `ln w_j`. | D main.tex:128 |
| F10 | P2 | "A cap removes the saturation" is a consequence of (b) plus float32 for `T eta c <= 15`. Print it as such. It does not hold at B* budgets. | D main.tex:130 |
| F11 | P3 | Three saturation thresholds; three realized-shift operationalizations; the budget-truncated what-if uses `T eta c`, not `2T eta c`. | supplement.tex:212, 225, 258; run_experiment.py:662-669, 678, 683; twin_shift.py:48-54 |
| F12 | P3 | LightGBM start reset for `boost_from_average=False` arms whose first tree cannot split (N0 at small caps). | gbdt.cpp v4.6.0; RECONCILED.md:581 |
| F13 | P3 | Hessian-scaled leaf constraints make the twin more constrained on rare labels. | A6; D supplement.tex:772 |
| F14 | P3 | Contribution 2 says the budget "bounds what the inverse can recover". It bounds the realized shift. | D main.tex:89 |
| F15 | P3 | Configmap: the default-start frontier is `y <= 2x`; the vertical line at `x = 0.5` is one point of it. | make_fig_configmap.py:23-24, 71 |

Verified correct:
- Prop. 1 and its proof;
- Theorem 1 (a)-(c) and the proofs in Supp. S9;
- the Newton-step formula;
- the LightGBM start rule and the W0 = sample-weight identity;
- the cap semantics in both libraries;
- XGBoost "N0" = twin;
- the XGBoost W0 start = the weighted prior at `w = n_-/n_+`;
- the budget arithmetic behind D main.tex:130 ("at `c <= 0.7` all labels have `ln w_j > 2T eta c`") and D main.tex:183 (4 of 11 runs spread beyond `4T eta c`: plausible from the spreads 11.56 and 5.92; the individual runs were not recounted).

---

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/oss-d13/publications/ecir/main.tex (all 282 lines)
- C:/dev/oss-d13/publications/ecir/fx_text.tex (all; placeholders only, no theory)
- C:/dev/oss-d13/publications/ecir/supplement.tex (lines 1-82, 200-259, 700-809, 955-977; section index via grep)
- C:/dev/oss-d13/publications/ecir/supplement_extra.tex (lines 8, 130, 164, 216, 276-322 and grep hits)
- C:/dev/oss-d13/publications/arxiv/main.tex (lines 119-188), arxiv/supplement.tex (grep for proofs)
- C:/dev/oss-d13/publications/shared/figures/numbers.tex (selected released macros only, by grep)
- C:/dev/oss-d13/publications/shared/make_fig_configmap.py (grep)
- C:/dev/odds-shift-slippage/src/oddslip/core.py, audit.py
- C:/dev/odds-shift-slippage/tests/test_lightgbm_start_rule.py
- C:/dev/odds-shift-slippage/code/twin_shift.py, learners.py (38-57), mulan_factorial.py (1-200, 360-499, 660-739), run_experiment.py (50-56, 95-110, 250-265, 655-700 and grep), rpop.py (grep), santander_train/train_matched_pair_xgb.py (1-130, 195-274), santander_train/train_models.py (145-186 and grep), santander_train/train_matched_pair.py and instacart_train/train_matched_pair.py (grep)
- C:/dev/odds-shift-slippage/requirements.txt
- C:/dev/odds-shift-slippage/prereg/PREREG_v3_rpop.md (lines 1-120), PREREG_v4_factorial.md and PREREG_v6_factorial.md (grep), deviations.md (C31, C33, C37, C40, C41)
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_inventory/RECONCILED.md and refutation_claude.md (grep for start/intercept facts)
- https://xgboost.readthedocs.io/en/stable/tutorials/intercept.html
- https://lightgbm.readthedocs.io/en/latest/Parameters.html
- https://raw.githubusercontent.com/dmlc/xgboost/release_3.2.0/src/objective/regression_obj.cu
- https://raw.githubusercontent.com/dmlc/xgboost/release_3.2.0/src/objective/init_estimation.cc
- https://raw.githubusercontent.com/dmlc/xgboost/release_3.2.0/src/tree/param.h
- https://raw.githubusercontent.com/dmlc/xgboost/release_3.2.0/src/tree/hist/evaluate_splits.h
- https://raw.githubusercontent.com/microsoft/LightGBM/v4.6.0/src/objective/binary_objective.hpp
- https://raw.githubusercontent.com/microsoft/LightGBM/v4.6.0/src/boosting/gbdt.cpp
- https://raw.githubusercontent.com/microsoft/LightGBM/v4.6.0/src/treelearner/feature_histogram.hpp
- https://github.com/dmlc/xgboost/issues/12547
- https://github.com/dmlc/xgboost/pull/10298

## Sources NOT read
- C:/dev/oss-d13/publications/ecir/main.pdf, supplement.pdf and the mock PDFs: NOT ACCESSED. The source was sufficient for the theory.
- The remaining lines of supplement.tex / supplement_extra.tex (tables, register): NOT ACCESSED. They are not theory.
- PREREG_v1, PREREG_v2_capsel, PREREG_v5, the PREREG_v3 addendum, and the C55/C57/v7 drafts: NOT ACCESSED. They are not needed for the theory.
- The briefing units_*.json, the panels, the Table 3 prototypes, FABLE_BRIEF.md: NOT ACCESSED. They are out of scope for W1-07.
- Result JSON files (the opened canonical results): NOT ACCESSED. I used only released numbers.tex macros.
- The library sources were read through a summarizing fetch tool. The quoted fragments are that tool's quotations, not a local checkout.
- The version that ships PR #12549: NOT VERIFIED.

## Forbidden areas
- I did not open, list, grep or preview any FORBIDDEN path: fx_results/, fx_logs/ (*.json, analysis_*.log), fx_display_real_partial/, the Drive eb_results/factorial/, the msc-thesis *factorial* folders, and any sealed PREREG_v4/v5/v6 Santander, bookmarks or Instacart output.
- Near-miss: D main.tex:31 inputs `../shared/figures/factorial_numbers.tex` when it exists. I listed `shared/figures/` filtered to "numbers|factorial". Only numbers.json and numbers.tex exist, so no factorial numbers file exists and none was opened.
- numbers.tex was read only by grep for named released macros. None of them is a factorial macro.
- No incident file was written.

## Confidence
High. Every identity, proof and library rule was checked against source, and the arithmetic was checked in closed form. It is medium only for the heuristic mechanisms (clip quantization, one-round saturation) and for which XGBoost version ran the earlier MULAN cells, which is unrecorded.

## Biggest concern
The redesign moves "class-weight slippage" from a metric difference to a score difference. The draft, the package and every registered sentence built on the old sign ("positive = the weighted arm did worse") will then describe the opposite quantity. In both Santander headline regimes the signs of the two quantities are expected to disagree: uncapped overshoot with a metric loss, capped shortfall with a metric gain. Worse, the registered factorial stored only float32 probabilities, so its score-level slippage is right-censored exactly where the weight overshoots. Unless the paper does three things, a reader will be able to show a figure whose "slippage" contradicts the text:
1. Defines slippage per cell against the same-configuration twin.
2. States that its sign means shortfall versus overshoot and not "worse".
3. Reports the censored share beside every score-level summary.
