# ECIR 2027 — claim matrix (2026-09-16)

State this matrix describes: commit `a0b02fd` on `ecir27`, body 12 pages with references on 13,
supplement 18 pages, abstract 2,121 characters. (Written at `92cbfe8`; §4 and §6 updated at `a0b02fd`, which added
the two defensive sentences §4 had marked as missing; §3.2 extended when the optional Instacart tie-rule run landed.) Every number below was resolved from
`artifacts/results/canonical/*.json` or from `publications/shared/figures/numbers.json`; none is typed from memory.
Where a value is a macro in the paper, the macro name is given so the claim can be traced to its source file.

Purpose: decide what the submission asserts most strongly, what it asserts with scope, and what it must stop
asserting. The last column of §1 is the recommendation; §5 collects it into a single reading.

---

## 1. The matrix

| # | Claim | Novelty | Evidence strength | Robustness (what was actually run) | Strongest attack | Recommended final form |
|---|---|---|---|---|---|---|
| **A** | A per-label weight promises a log-odds shift of `ln w_j`; trained learners do not deliver it, and the part of the top-K loss the promised shift does not explain is measurable | **High.** Caplin et al. recover probabilities for one binary classifier; Byrd & Lipton show importance weights losing their effect. Neither measures what a per-label weight does to a ranking *across* labels, which is what a top-K system ships | **Strongest pillar.** Matched pairs trained by one script, identical configuration, weights the only difference; arrays hash-pinned in every result file | 2 datasets × 2 boosting libraries + MLP; 6 train-row draws (P4); 3 seeds; 11 MULAN datasets × 5 learners; second-machine recomputation of every arXiv-era result | The headline pair is **uncapped**, an extreme regime; the recommended configuration shows a far smaller effect | Keep as the headline, stated as a measurement, not a cause |
| **B** | Capping the leaf step keeps scores within `T·η·c` of their start; a label-independent residual is then possible only where log-weights differ by at most `4·T·η·c`; with `w_j = n₋/n₊` the corrected model ranks by frequency | Moderate. The contribution is tying an implementation detail (leaf-step cap) to a *ranking* statement | Proofs checked independently and found correct. The load-bearing hypothesis (both arms start at `logit π̂_j`) is no longer asserted bare — see §3.3 | Cap sweep `c ∈ {0.3, 0.7, 1, 2, 5}`, both libraries; every capped pair inside its budget | "This is a diagnosis, not a method" | Keep as support for A and E; do not lead with it |
| **C** | Cells stored at exactly 1.0 cannot be ordered by any separable map of the stored probabilities; a row-dependent map can order them | High; Proposition 2 is constructive and the stacker is the pre-registered test of it | **Santander: strong.** C4 = **+0.020240**, 95% CI [+0.018885, +0.021533], `p = 0.0`, Holm-rejected at 0.025 | Customer-cluster bootstrap (B = 2000); reproduced on a second machine; a second identical run on this machine agreed leaf for leaf; **insensitive to the tie rule** (spread 0.000000 over the five registered permutations) | **It does not generalise**: on Instacart the same registered test is *equivalent* (−0.000611) | **Scope to Santander** and present Instacart as the boundary, not as a footnote |
| **D** | Per-label isotonic regression with an explicit **prior** fallback repairs most of the loss; the **identity** fallback can hand the top-K to labels with no calibration positives | Moderate-to-high; backed by an implementation survey of what libraries actually do | Strong. Santander: unweighted raw `\nNraw` 0.808, weighted raw `\nSraw` 0.117, repaired `\nSplIsoPrior` 0.784, identity fallback `\nSplIsoId` 0.465 against popularity `\npopMAP` 0.535 | Four metrics at K = 7; two protocols; seed replications; MULAN shows both the gain and the harm (the negative result that motivates the selection rule) | The dead-label direction flips between the diagnostic and the deployment split | Keep; the clause is already scoped to the diagnostic split |
| **E** | Against a same-cap unweighted twin the weight does not pay on MAP@7 | Moderate, but this is the practical payoff | Strong. **9 of 11** paired comparisons favour the twin, 2 level, **0 favour the weighted arm** | Survives without any calibrator (raw-vs-raw favours the twin in all 11 cells); the cap chosen on the validation period still leaves the twin ahead; a weight common to all labels also collapses (`\nScommonSatOnePct` 11 % and `\nIScommonSatOnePct` 21 % of cells at 1.0) | The "11" is eleven nested cap settings over three model–dataset pairs, not eleven independent trials | Keep, and keep the scope parenthesis that says what the eleven are |
| **F** | The collapse reproduces on public benchmarks | Moderate; external replication is what makes the diagnosis more than two datasets | Moderate. 11 MULAN datasets × 5 learners; in the 16 cells where the weight costs more than 0.05 MAP@K the inversion returns a median 84 % where almost nothing saturates and 25 % where it does | Corel16k added as a size check (keeps at least 53 % of its unweighted MAP@K at `w = r`) | The saturation split is **post hoc** (stated), and every cell is a single calibration draw at seed 42 (not stated in either PDF) | Keep; do not add draws before the freeze — state the single draw if a line can be found |
| **G** | Pre-registration, a complete deviation record, and a released library | Moderate as science, **decisive as credibility** | Strong. 2,487 macros with no hand-typed result number; plans pinned by commit hash in Table S-P; deviations C1–C19; cross-machine recomputation; the anonymous mirror exports clean | The two registered per-contrast reporting duties are now printed (achieved power; five-permutation tie-rule sensitivity), and the one that had never been computed was run — see §3.2 | Self-registered rather than filed with a third-party registry (stated) | Keep; this is the differentiator a champion will cite |

---

## 2. Claim A in detail — what "slippage" is worth

| Quantity | Value | Source |
|---|---|---|
| Share of the Santander loss the promised shift explains | 23 % (`\noddsShare`) | `santander_whatif.json` |
| The same on Instacart | 32 % (`\nIoddsShare`) | `instacart_whatif.json` |
| The same for the Santander MLP pair | 98 % (`\nModdsShare`), with 2 % unexplained (`\nMsatShare`) | `santander_mlp_whatif.json` |
| The same for the Instacart MLP pair | 113 % (`\nIModdsShare`) — the promised shift **over-predicts** the loss | `instacart_mlp_whatif.json` |
| Across six independent train-row draws (P4) | **18 % to 23 %**, mean 21 %, sd 2.0 | `santander_odds_share_draws.json` |

The P4 run is the strongest robustness statement the paper has for A: the three draws it shares with the frozen
`santander_seeds.json` reproduce that file's shares to the last digit
(0.17573997552524076 / 0.21700347131895825 / 0.21530984508020046), and the three new draws fall inside the same band.

---

## 3. What changed on 2026-09-16, and what it does to the claims

### 3.1 The Instacart stacker (F2 secondary) — a genuine limit on claim C

| Contrast | Point | Interval | Reading |
|---|---|---|---|
| C4 = stacker − separable | **−0.000611** | 90 % [−0.001069, −0.000132], margin 0.0015 | **equivalent** — the Santander gain does not reproduce |
| C1 = stacker − per-label isotonic | +0.000414 | 95 % [−0.000161, +0.001011] | crosses zero |
| C2 = unweighted stacker − weighted stacker | +0.017318 | 95 % [+0.016245, +0.018337] | the unweighted arm stays ahead |
| C3 = unweighted stacker − unweighted isotonic | −0.006879 | 95 % [−0.007621, −0.006180] | the stacker *hurts* the unweighted arm |

MAP@7 on the evaluation rows: S_raw 0.001268, S_iso 0.225396, S_sepLR 0.226420, S_stacker 0.225810,
N_iso 0.250007, N_stacker 0.243128. `C* = 0.1` for all three families; 3,432 eligible labels, 400 in the C
selection, 568 on the isotonic few-positives fallback, none unconverged; the rank-32 PCA of the row context explains
0.271 of the variance for the weighted arm and 0.116 for the unweighted one. Run time 5,785 s on the second machine;
input hashes match `instacart_ladder.json` exactly.

The instructive part is the contrast between fit and ranking. Out-of-fold log-loss at `C*` is 183,804 for the stacker
against 190,210 for the separable model — the stacker fits the calibration rows **better by 6,406** — and it does
order the ties (AUC **0.717** over 3.41 × 10⁹ tied positive–negative pairs, against 0.5 for every separable map; it
reorders 0.5002 of 2.79 × 10¹⁰ saturated within-row pairs). None of that reaches MAP@7. The honest sentence is:
*the order inside the ties is real and, on a 4,000-label catalogue, worth nothing at K = 7.*

### 3.2 The registered tie-rule sensitivity of C4 (deviation C19)

The plan fixes a five-permutation tie-rule sensitivity for every primary contrast. It existed for G3a from the first
governed run and had never been computed for C4. It was added to `code/nonseparable_repair.py`, committed, and run:

| Permutation seed | C4 | S_sepLR MAP@7 | S_raw MAP@7 (control) |
|---|---|---|---|
| 0 | +0.020240 | 0.784462 | 0.106277 |
| 1 | +0.020240 | 0.784462 | 0.103627 |
| 2 | +0.020240 | 0.784462 | 0.110116 |
| 3 | +0.020240 | 0.784462 | 0.117132 |
| 4 | +0.020240 | 0.784462 | 0.095357 |
| **spread** | **0.000000** | 0.000000 | **0.021775** |

For scale: the stacker itself reaches `\nSstackerMap` 0.805 MAP@7 on Santander and the gain it is credited with is
`\nStackerGainSep` +0.020, so the quantity the tie rule leaves untouched is the whole of the claimed effect.

Why C4 does not move: the separable comparator scores each label through its **own** cross-fitted isotonic map, so
cells stored at 1.0 in *different* labels are never tied with one another, and the tie rule has nothing to bind on.
Why the check is not vacuous: the control carried in the same run — the weighted raw arm, whose cells **are** tied —
ranges over **0.095 to 0.117** MAP@7 under those same five orders. That range is also a new, quotable fact about
Santander: roughly 0.022 MAP@7 of the collapse depth is the tie rule's, not the weight's.

The same check was then run on the Instacart F2 contrast, which the plan does not require (it fixes the check for
*primary* contrasts). It reproduced the first Instacart run with **zero differing leaves**, and it gives the same
reading: C4 is −0.000611 under all five permutations (spread 0.000000) and the separable comparator's MAP@7 is
0.226420 every time, while the collapsed weighted raw arm ranges over **0.000732 to 0.001243** — a factor of 1.70 on
its own scale, larger in relative terms than Santander's 1.23 and far smaller in absolute terms, because saturation
has already taken that arm's score down to about a thousandth.

One disclosure follows from both runs and is now in S8. On each dataset the **column-index tie order that the paper
reports sits above every permutation tried** (Santander 0.117432 against a maximum of 0.117132; Instacart 0.0012680
against 0.0012431). The collapse depth the paper prints is therefore the mildest of the orders examined — the
weighted arm looks *better* under the reported convention than under the alternatives, not worse.

### 3.3 Theorem 1(c)'s hypothesis is no longer a bare assertion

The ECIR condensation had dropped the justification that both arms start at `logit π̂_j`. It is restored (in S8, with
a pointer from the body): LightGBM's `BoostFromScore` averages the labels with instance weights only and
`scale_pos_weight` enters the gradients alone, so it does not move the first score; the XGBoost runs set the same
per-label base margin explicitly. The numerical check ships with the repository as `init_score_check` in
`data/instacart/results/eda.json`: for both arms, the raw score of a one-round model with no admissible split equals
`logit π̂_j`.

---

## 4. Attack surface, and what answers each attack

| Attack | Does it land? | The answer that exists today |
|---|---|---|
| "The headline is an unclipped-Newton artefact at `w` up to 8.2 M, and your own cap dissolves it" | **Partly.** The uncapped pair carries the headline; the recommended configuration is much smaller | The cap sweep, the twin comparison and Recipe (2) are exactly this concession, made before the reviewer makes it. **Answered at `a0b02fd`**: the Limitations now names the regime ("read on uncapped pairs") and prints the magnitudes the recommended configuration buys — the twin leads by +0.015 [+0.013, +0.016] and +0.036 [+0.035, +0.037] at the validation-selected cap — so the concession sits where a reviewer weighs the effect size |
| "On Instacart every rung is below a trivial repeat-purchase baseline (0.303 against 0.250 and 0.225), so RQ4 is moot there" | **Partly.** The fact is disclosed five times and defended zero times | The arms of each pair differ only in `w_j`, so the contrast measures the weight, not the standing of the learner. Section 3 said this already; **answered in the Discussion at `a0b02fd`**, where the Limitations carries the one-clause form |
| "The stacker is your remedy and it does not work" | No | It was never proposed as a remedy; it is the pre-registered test of Proposition 2. Its Instacart null is now reported |
| "Your twin verdict depends on the calibrator" | No | Raw-vs-raw favours the twin in all 11 cells, intervals strictly above zero |
| "Your MULAN split is post hoc" | Partly | Stated in the abstract and in §5 as "a split chosen after the results" |
| "Every MULAN cell is one calibration draw" | **Yes, and it is unstated** | No answer in the PDFs. Either state it or accept the risk |
| "The plans are self-registered" | Partly | Stated in the Limitations |

---

## 5. The sharpened reading

1. **Lead with A and E.** "A per-label weight promises a shift the learner does not deliver, and under a matched cap
   the unweighted twin is never behind" is the pair of claims that survived every robustness check run for this
   paper: six train-row draws, two libraries, three seeds, a second machine, a calibrator-free reading, and eleven
   cap settings.
2. **Scope C to Santander and say so in the body.** The Instacart null is not a weakness to bury; it converts a
   single-dataset positive into a statement about *when* row context pays. A reviewer who finds an undisclosed null
   rejects; a reviewer who is handed one by the authors trusts the rest.
3. **Keep B as scaffolding.** With the initialization hypothesis justified, the theory is no longer disputable on its
   own terms, but it is not what the paper is for.
4. **Retire any suggestion that the stacker is a general remedy.** Two datasets, one gain, one null.
5. **Do not add experiments before the 09-26 freeze.** The two remaining gaps (MULAN calibration draws; a second
   dataset for the tie-rule control) are worth more as stated limitations than as rushed runs.

---

## 6. Open items on the schedule

| Date | Item | State |
|---|---|---|
| 09-24 | Experiment cutoff | Everything registered is now run except the Instacart tie-rule sensitivity (optional; C19 covers the Santander one) |
| 09-26 | Numbers freeze | Nothing pending that adds a macro |
| 10-02 | Final build, mirror export | Mirror exports clean; the two defensive sentences are in as of `a0b02fd`, paid for inside their own paragraphs |
| 10-03 | PDF upload | Submission copies and their SHA-256 are written by `make_ecir.sh` |
| 12-07 | Notification; `ecir27` may be pushed public afterwards | — |
