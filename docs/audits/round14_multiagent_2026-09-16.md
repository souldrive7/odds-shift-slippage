# Round 14: multi-agent review of the ECIR 2027 submission (2026-09-16)

Produced by a six-phase workflow of 34 read-only agents (assess, rebut, proofread, improve, completeness, verdict)
against commit df05681 / build ecir27_full_2026-09-16.pdf. MULAN material was out of scope by the author's instruction.
Findings filed 52; the three most severe per lens (18) went through an adversarial refuter; 8 survived.
The two P0 items were re-verified against the result files by the session that commissioned the review.

---

> **Scope note.** Everything resting on the MULAN dose-response data was **out of scope** by instruction and was neither assessed nor verified: Section 5 of the main text, Figure 3, supplement sections S2 and S6 and their tables, and every macro named `Mulan`/`Dose`/`Collapse`/`Tau` or after a per-dataset name. Two non-MULAN items that *depend* on that material are flagged in "Residual risks" and nowhere else.

---

## 1. Verdict

The submission is **correct** to an unusual degree and **under-defended** in exactly three places. I re-ran `verify_numbers.py` myself — `OK: no hand-typed result numbers; all macros defined`, 2,476 macros — and every JSON value I resolved matched its macro. Of the eleven findings that reached me as surviving, I verified the three highest-stakes ones directly against the result files, the LaTeX source and the built PDFs. **Two are confirmed P0.** The rest are scoping, reporting and package polish.

The adversarial refuter did its job well: it correctly killed five of the six P0s filed by the lenses, and in one case (CE-F2) the proposed "fix" would have **breached the pre-registration**. The picture that emerges is a paper whose numbers are sound and whose *framing* leaks — the strongest results are stated without their metric, and the abstract makes one claim its own supplement contradicts.

**Mean lens score: 3.5 / 5.**

| Lens | Score | One line |
|---|---|---|
| R1 — experiments | 4 | Design is disciplined; both P0s fell; residual is reporting scope. |
| R2 — IR novelty | 3 | Both P0s refuted on facts, but the acceptance risks behind them are real and unfixed. |
| R3 — theory | 4 | No mathematical error found. T4–T9 unrefuted and unassessed. |
| CE — claims | 4 | Macro discipline verified clean. F1 survives and is the strongest defect. |
| AC — defensibility | 3 | All three P0s refuted; the structural problems (26 `\Supp`, Recipe 2) stand. |
| RP — package | 4 | Register is exceptional; the mirror ships none of it. |
| Completeness — evidence/definitions | 3 | A promised library with no body counterpart; "saturated" undefined. |
| Completeness — pre-registration | 3 | P4 and T7 advertised by name, outcome nowhere. |

---

## 2. Confirmed P0 items (verified by me, not taken from the digest)

### P0-A — The headline verdict names no metric, and the metric the theory names contradicts it

**Location:** `main.tex:84` (Table 1, RQ4), `main.tex:59` (abstract), `main.tex:224` (Conclusion), with the bare clause at `main.tex:162`.

**What I checked.** From `artifacts/results/canonical/santander_metrics.json`:

| | unweighted twin (raw) | repaired weighted | direction |
|---|---|---|---|
| precision@7 | 0.17490363 | **0.17492587** | weighted **ahead** by +2.2e-5 |
| recall@7 | 0.96906212 | **0.97188653** | weighted **ahead** |
| MAP@7 | **0.80771380** | 0.78390696 | unweighted ahead +0.024 |
| NDCG@7 | — | — | unweighted ahead +0.017 |

And `main.tex:100` reads, verbatim: *"optimality claims concern precision@$K$"*.

I then opened all three `*_capsweep_twins_bootstrap.json` files. Their `point` keys are **only** `twin_raw`, `twin_per_label_iso_prior`, `S_raw`, `S_per_label_iso_prior` — no `prec7`, no `rec7`, no `ndcg7`. So the "9 of 11" that answers RQ4 is computed from **MAP@7 alone**, and all three places that state it name no metric:

- `main.tex:84` — "Not against a same-cap unweighted twin (ahead in 9, level in 2 of 11)"
- `main.tex:224` — "Against same-cap unweighted twins the weight did not pay."
- `main.tex:59` — same sentence in the abstract.

Meanwhile `main.tex:162` reports the null in a bare trailing clause — *"under precision@7, the metric of the optimality claims, the gap is `\nciNminusSPrec`"* — with **no explanation and no `\Supp` pointer**, unlike both its neighbours in the same sentence. The explanation exists, but only at `supplement_extra.tex:11`.

**Why P0.** A reviewer who reads `main.tex:100` and then resolves `−0.000` has a complete reject sentence handed to them. **Not** because a number is wrong — it is disclosed — but because the paper never says why the null is uninformative. Note in mitigation, which the fix should preserve: precision@7 is *not* blind in general (`ciNminusSrawPrec = +0.094 [+0.093, +0.095]` separates the collapsed arm cleanly), and NDCG@7 independently supports the headline pair.

### P0-B — The abstract's dead-label clause is contradicted by the submission's own Table S3

**Location:** `main.tex:59`, trailing clause.

**What I checked.** From `santander_deploy.json` and `santander_ladder.json`:

| protocol | identity fallback | popularity | dead labels | direction |
|---|---|---|---|---|
| deployment (validation period) | **0.555682** | 0.535937 | 2 | **ABOVE** popularity |
| test split (diagnostic) | 0.464524 | 0.535380 | 3 | below popularity |

The abstract reads: *"…returns 97% (96% **with the calibrator fitted on the validation period**) if labels without calibration positives are mapped to their prior, **and stays below popularity if they are passed through**."*

The unscoped clause sits **immediately after** the parenthetical that names the deployment protocol — so a reader naturally carries that protocol into a claim that is false under it. And the counter-value is printed in the submission: `publications/shared/figures/tab_deploy_body.tex` line 3 renders `per-label iso, dead$\to$identity & 0.556` in supplement **Table S3**.

**Why P0.** An abstract claim falsified by the paper's own table, at a cost of six words to fix. Two things the original finding got wrong and the fix must not repeat: Proposition 3 at `main.tex:127` already quantifies over a free $m$ and needs no repair; and the deployment data **confirm** Recipe (4) (prior 0.780 vs identity 0.556 under that very protocol) — only the incidental popularity yardstick flips.

### Deliberately *not* called P0

**The mirror gap (RP P0-1).** Confirmed factually — `grep -c prereg` on `scripts/export_anonymous_mirror.py` returns **0**, `ALLOW_PREFIXES` has no `prereg/` path, `NEVER` lists `docs/ecir_plan.md`, and the Table S-P caption says *"Deviations and clarifications are listed in `prereg/deviations.md`."* But `main.tex:219` is honest — *"our development repository"*, *"self-registered rather than filed with a third-party registry"* — and the S-P caption is scoped *"(development repository; times in UTC)"*. That makes it **P1**: a dangling pointer, not a misrepresentation. Note the naive fix is unsafe: `prereg/deviations.md:11` contains `C:\dev\msc-thesis\.venv`, and `PREREG_v1.md:1`/`:9` carry the venue, branch and JST stamps.

---

## 3. Refuted findings, and why they were dropped

| ID | Filed | Now | Why it fell |
|---|---|---|---|
| **R1-02** | P0 | P2 | The body already scopes the headline as uncapped (`main.tex:118`: *"the uncapped pairs, which carry the headline numbers, saturate instead"*), already prints a capped raw score in the same paragraph (0.634 at the *worst* cap, against the 0.117 headline), and already concedes *"the gain is the cap's, not the weight's"* (`main.tex:182`). The c=2 row is in the cited Supp. S7. |
| **R1-03** | P1 | P2 | Its central premise is false: PREREG_v1 §1 contains **no** rule requiring an outcome per item, and §5 registers P4 as *"descriptive, when CPU is idle"*. No registered rule is breached. What survives is one undefined acronym in a register table. |
| **R2-1** | P0 | P2 | The Instacart baseline is disclosed in **five** places, including `main.tex:70` before any Instacart number and Table 2's last row. The 600-round run is a semicolon-separated *third* clause reporting a registered miss, not an inverted control. The proposed replacement would have injected **two wrong numbers** (0.078 is the T\*=200 checkpoint, not 600). |
| **R2-2** | P0 | P2 | "Cannot separate any system" silently drops the collapsed rungs: `SrawPrec=0.081` against `popPrec=0.171`, and `ciNminusSrawPrec = +0.094`. Precision@7 separates fine; it saturates only among *repaired* rungs. Supp. S8 already carries a dedicated paragraph and Table S19 on exactly this. |
| **R2-3** | P1 | P2 | Related Work *does* cite propensity (`Jain2016XMLLoss`), and the body reports a **registered inverse-propensity contrast** (PSP@7, `main.tex:219`). All three round-13 citations were applied. The bibliography is 51 entries, not 56. Residual: no Schnabel/Saito/Joachims. |
| **T1** | P1 | P2 | Drops half of Theorem 1(c) (the $\|b_j\| \le T\eta c$ bound, which is near-tight at *every* cap). The proposed sentence — "Theorem 1 predicts the failure at tight caps" — is **contradicted by the paper's own data**: the caps where (b) bites carry the mildest failures (−8%, −2%) while the worst (−48%) falls where (b) is silent. |
| **T2** | P1 | P2 | The c=5 counter-example is in the wrong regime: the pairwise ln-w spread is 11.56 against $4T\eta c = 60$ at c=5, so the clause's condition is nowhere near triggered. And ratio=0.75 shows $\delta \ne 0$, not that $\delta$ depends on $j$. |
| **T3** | P1 | P2 | The S9 paragraph **opens** with the weight-dependent mechanism the finding calls missing. And the unweighted twin does *not* saturate nothing: `frac_p32_exact_1 = 1.9e-4` with max margin 8,370 nat. The contrast is graded, not switched on. |
| **F2** | P1 | **Dropped entirely** | `prereg/PREREG_v1.md:124` registers verbatim: *"The abstract uses a range or \"about one fifth\", not a point value."* Applying the proposed fix would **breach the registration** and reinstate the round-13 finding the rewrite closed. |
| **F3** | P1 | P2 | Half wrong: slippage is defined as a *signed* residual at `main.tex:59` and `:70`, so the split holds for all three families. Only the Conclusion parenthetical is defective. |
| **MR-1** | P0 | P2 | The number **is** in the submission (Table S34, `tab_cap_select_body.tex` row 1: `0.813`), the macro already exists (`\nSmdsTwoplIsoPrior`), and the proposed sentence compares 0.813 (capped + calibrated) against 0.808 (uncapped raw) — a baseline mismatch round 13 already flagged as a double standard. |
| **MR-2** | P0 | P2 | The "decisive control" missed its registered bar by a wide margin (0.064 achieved vs 0.303 required), and the proposed replacement **deletes the registered-miss disclosure** while keeping the favourable half. Its offset would delete the body's only pointer to the √r/10r doses. |
| **MR-3** | P1 | P2 | The link is already made at `main.tex:182` and stated outright in the supplement. The proposed sentence is **false**: at c=5 the weight still costs 0.103–0.108 MAP@7 raw; the arm is level only *after* repair. It would also violate the T4 pre-registration. |
| **P1-1** | P1 | P2 | No build break: the figure is committed to the repo, and `make_ecir.sh` runs no figure script. A provenance gap only. |
| **P1-2** | P1 | P2 | Table 2 **is** traced — rows `:121/:129/:131/:139` name "Table 2 columns …" with their result files. Only the intermediate filename is unnamed, which breaches no stated promise. |

**Pattern worth noting:** five refuted findings proposed replacement text that was factually wrong or would have broken something else (R2-1, T1, MR-1, MR-2, MR-3), and one would have breached the pre-registration (F2). Treat proposed fixes from an adversarial pass as hypotheses, not patches.

---

## 4. Ranked actions

Effort, gain and deadline are in the structured `top_actions` field. Summary, with **⚑ = needs the author to decide**:

| # | Action | Effort | Deadline |
|---|---|---|---|
| 1 | Scope the abstract dead-label clause (6 words) — **closes P0-B** | 15 min | **09-21** |
| 2 | Qualify "did not pay" by metric ×4 + interpret the precision null — **closes P0-A** | 1.5 h | 09-21 / 10-02 |
| 3 | Print `\nnTwinWeightedLead` = "behind in none" (exists, printed **zero** times) | 15 min | 10-02 |
| 4 | Fix the Conclusion MLP parenthetical (113% ≠ "nearly all") | 10 min | 10-02 |
| 5 | Three PDF-visible copy defects, incl. the orphaned "Contributions." heading | 2 h | 10-02 |
| 6 | ⚑ Record P4 and T7 as not run (recommend recording, not running) | 30 min | 09-24 / 10-02 |
| 7 | ⚑ Close the mirror's dangling pointers (recommend rewording, not shipping) | 0.5–3 h | 10-01 |
| 8 | ⚑ Stake novelty in the Intro + add the IPS citation | 1.5 h | 10-02 |
| 9 | ⚑ coverage@7 — **the only action the freeze binds** (macros absent) | 2 h | **09-26** |
| 10 | ⚑ Deliver or delete the library promise; define "saturated" | 45 min | 10-02 |

**Sequencing.** Action 5(c) first — it is the only substantial free space I could find. Then 1+2+3 as one abstract pass before 09-21, re-running `verify_numbers.py`. Then 9 if and only if the freeze is comfortable. Then 8 with the reclaimed page.

**Page budget, measured.** Built PDF character counts: p9 3,137 · p10 2,713 · p11 3,218 · **p12 3,059**. Body ends p12, references start p13, 16 pages total; supplement 17 pages. That is roughly **two lines of slack**. Every addition above names its offset.

---

## 5. Acceptance estimate: **30–45%**

The paper's correctness is in the top decile of what an ECIR PC sees: pre-registered decision rules with hash-pinned plans, matched pairs with same-cap twins, a verifier proving no number is hand-typed, and negative results reported where the reader needs them (the registered tail test is *indeterminate* and says so). That reliably clears the "is this sound?" bar. What it does not yet clear is the "is this new, and does it change what I do?" bar, and two things actively push against it. First, the reviewer who does the obvious check — read `main.tex:100`, then resolve the precision@7 gap — currently finds an unexplained null next to the paper's own optimality metric, which reads as self-refutation until the sentence in Supp. S8 is lifted into the body (P0-A). Second, half the empirical evidence comes from a dataset where every learner trails a trivial repeat-purchase baseline, which is disclosed five times and defended zero times in the Discussion — so RQ4 looks moot on Instacart even though the *paired* comparison is perfectly valid there. Against that, a champion has real ammunition: 9 ahead / 2 level / **0 behind** across eleven registered same-cap comparisons, a validation-selected cap where the twin still leads on both datasets, and a dead-label policy argument backed by a 17-implementation survey. The distribution is bimodal — a reviewer who reads the supplement scores this a clear accept; one who reads only the 12-page body sees a two-dataset, one-run study whose controls are all citations to an external PDF, and 26 `\Supp` pointers is a lot to ask of someone under no obligation to follow them.

**What would move it most, in order:** (1) **Action 2** — closing P0-A removes the single cleanest reject sentence available and costs one offsetting cut; (2) **Action 8** — staking the delta over Caplin and Byrd on page 2 instead of page 11, because the novelty judgement is formed before the reviewer ever reaches Related Work; (3) **naming the metric on the twin count** (Action 3 + the twin half of Action 2), which converts the paper's strongest, most stable, most pre-registered result from an unqualified assertion into a precisely scoped one. Items 1, 4, 5 are near-free and should be done regardless. Items 6, 7, 9, 10 protect against specific reviewer behaviours rather than raising the modal score.

