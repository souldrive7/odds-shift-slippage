# Handoff, 2026-09-22 (evening): displays, the external review, and what the analysis day inherits

Start here. This supersedes `docs/handoff_2026-09-20_presentation_revision.md` for everything about figures, tables
and the body, and it does not change the analysis-day procedure, which stays in
`docs/ecir_capsel_analysis_runbook.md`.

Branch `ecir27`, pushed to `dev` only. Nothing in `publications/` changed today: every candidate below lives in a
scratch worktree and on the project drive, and the paper source is still the V6.6 text.

## 1. The state of the two machines

* **This workstation** owns every commit. It is unstable: `scripts/check_release_safety.py` was run six times on
  identical inputs and failed once with `TypeError: expected string or bytes-like object, got 're.Pattern'` at
  `pat.finditer(line)`, which cannot happen from the code; the same session saw a segmentation fault in
  `make_fig_mechanism.py` and an "internal error in regular expression engine" while importing matplotlib. All three
  passed on retry. **On the analysis day run every numeric step twice and compare the outputs, not the exit codes.**
  `scripts/export_public_release.py` calls that gate as a subprocess, so a failed manifest regeneration is usually
  the machine: retry before investigating.
* **The second workstation** has been idle since 2026-09-20, holds no commits of its own, and its worktrees are
  unchanged (`capsel-wt` d070f8b, `capsel-check` 508003e, its `main` checkout 4301866). Its last delivery was the
  Instacart start control at the selected cap, already verified and committed here. It must not commit or push, and
  it must not compute any metric on a capped draw before the freeze.

## 2. What is decided and prepared for the analysis day

Everything is applied in a fresh worktree **before** the fills, by `apply_layers.sh` from the prepared folder on the
project drive. The runbook's section 2e carries the exact order.

| piece | status | page cost |
|---|---|---|
| presentation revision, narrative layer, significance layer | decided earlier | as recorded |
| scope layer: 55 public learner cells inside Figure 1, the weighted arm shipped three ways | decided 2026-09-22; skips `SC2 SC3 CAPIC` | +2.1 lines |
| `patch_bodyback.py`: three sentences of registered material returned to the body | decided 2026-09-22 | +6 lines |
| split Section 6 into the registered decision and the diagnostics; move the mechanism figure next to Theorem 1 | decided 2026-09-22, to be done after the fills | 0 lines (reordering) |

`patch_bodyback.py` restores, in registered wording: the five categories the rule chooses between, named R1 to R5,
which also decodes the `R1` annotation the replication figure prints; what the registered tail-utility test compared,
what its rule selected and why the outcome is indeterminate; and one clause in the Conclusion saying that scores
fitted per label are compared across labels in a row, which is the failure a binary metric would not show. The same
clause costs about twelve lines if it is placed on page 2 instead, because pages 2 to 4 sit on a float cliff.

Line budget: the layers plus these sentences need about seven to eight lines that the filled layout does not have at
every outcome. The short outcomes absorb it; the mixed outcome does not. Find the rest on the day, against the real
fills, and record what was cut.

## 3. What is prepared but held

| candidate | what it is | measured cost | measured effect |
|---|---|---|---|
| the configuration map | every released configuration by the share of the promised shift it realized against its step budget, both starts, the spread over labels, the Theorem 1(b) threshold drawn | +28 lines as a fourth float | the only display that has moved the form's significance item (3.0 to 4.0) and the overall recommendation (-0.67 to +0.33) in one round; a second round moved clarity only |
| the protocol table | five readings of the released pairs; calibrating only the weighted arm reverses which arm leads on one column | +19 lines | 6 of 6 readers prefer it, significance better in 6 of 6 |
| the three-tier table | what the audit detects before training, after one fit, after a twin | +22 lines | 2 of 3 prefer it |
| the audit schematic | the author's three-panel figure: promise, realization, decision | +6 to +12 lines depending on what it displaces | clarity better in 5 of 6, significance never better; decided for the supplement and the talk, not the body |

All four are on the project drive with their scripts, and all four draw only on released result files: no training,
no metric on any draw of the frozen replication.

## 4. The external review of 2026-09-22, audited

Its arithmetic was reproduced exactly: 37 supplement pointers, 25 of them to one section, two numbered figures and
one table in the current build, five placeholders. Its inference was tested by giving four readers the body alone.
All four could state the research questions, the primary comparison and its protocol, the registered margin, the
interval rule, the start control and its registration scope, and the per-dataset verdict. The two things none of
them could reach are exactly what `patch_bodyback.py` now returns. Of the 25 pointers to one section, 17 attach to a
claim whose headline number is already in the body, five are configuration detail, and three state a conclusion
whose value is only in the supplement. The full audit is in `docs/audits/2026-09-22_external_review_audit.md`.

Two of its proposals were rejected on measurement rather than on taste: splitting or replacing Figure 1 lost readers
in two separate tests, and a new registered-decision display duplicates the replication figure that enters the body
on the analysis day.

## 5. What the next session should do first

1. Read this file, then `docs/ecir_capsel_analysis_runbook.md` sections 2 to 2e.
2. Do not touch the second workstation before the freeze; if it is needed, ask the author first.
3. Run every gate twice on this machine and compare, per section 1.
4. On the analysis day, apply the layers before the fills, then the fills, then `patch_bodyback.py`, then the
   Section 6 split, measuring the page after each step.
5. Leave the four held candidates alone unless the author reopens them.
