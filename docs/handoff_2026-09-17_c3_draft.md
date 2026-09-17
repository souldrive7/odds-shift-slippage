# Handoff — 2026-09-17, draft C''' (branch `ecir27-c3-draft`)

The author could not respond and asked for a draft on a separate version, with questions deferred. This branch holds
that draft. **Branch `ecir27` is unchanged (327ae42). Nothing was pushed. EasyChair was not touched.**

| | |
|---|---|
| Base | tag `ecir27-c3-draft-base-2026-09-17` = 327ae42 (unit U1) |
| Commits | 4ee1b21 (rewrite), e45edda (reviewer and fact-check round), this handoff |
| Build | `make_ecir.sh` passes: body ends on page 12, v0.4.1 keys unchanged, supplement 19 pages, abstract 260 words, no 5-gram shared with the arXiv abstract |
| Checks | `check_result_provenance`, `build_primary_arrays --check`, `check_release_safety`, `export_anonymous_mirror` pass |
| PDFs | Drive `ecir27_pdf/ecir27_{full,supplement}_2026-09-17_e45edda_c3draft.pdf` |

## 1. Decisions assumed (defaults of the C''' report; the author may override any)

- D1 claim hierarchy C''': population promise -> top-K what-if on the twin -> signed class-weight slippage (Definition 1)
  -> inversion (Theorem 1 and its reach) -> post-hoc maps (Propositions 2-3) -> same-cap twins under the same
  calibration protocol, fitted separately to each arm -> selection protocol.
- D2 title "When Weighted Odds Fail: Measuring Class-Weight Slippage in One-vs-Rest Top-K Ranking" (not "Diagnosing":
  slippage does not predict whether the inversion helps, and "Diagnosing" is in the arXiv title).
- D3 abstract restores the Instacart share with its tie note (T2, C21), reports the capped Santander slippage sign,
  quotes 96% (validation-fitted) only.
- D4 calibrator-mismatch result demoted to an evaluation-contract paragraph in Section 6.
- D5 Figure 2 kept as the registered B figure. Readability test (two independent agents, image only): B 2/5
  five-second readability, 2/5 sign clarity; draft C' (signed slippage per setting + twin lead under the same
  protocol) 3/5 and 3/5, both 4/5 risk of reading settings as independent trials. C' is not clearly better, costs
  about five lines, and replacing B departs from T4's registered consequence. Draft C' script and image:
  session scratchpad `c3/fig2c_draft.py`; image copied to Drive as `ecir27_fig2_alternative_C_2026-09-17_draft.png`.
- D6 slippage macros as ranges plus the per-cap values the text cites; D7 deviation C31; D8 no push.

## 2. What the rounds found and what was applied

A read-only ECIR-reviewer pass and a claim-by-claim fact check (about 200 claims verified against the canonical JSON)
were applied in e45edda. Wrong statements fixed: Instacart user count wording; registered Santander tests use a
customer-cluster bootstrap; the c=5 mismatch turns an unresolved comparison into an apparent win (not a reversal).
Scope fixes: "with a twin" on every capped count; "uncapped boosters"; T1, P4, G3a ("not shown to exceed"), stacker
("separable model marginally ahead"), Table S3/S7, Kaggle MAP@7 definition, MULAN same-protocol comparison.

## 3. Reviewer attacks still standing (not solvable by wording alone)

1. Slippage is a residual the protocol never uses; the split depends on the reference (M_shift, not M_inv). The draft
   answers with the reference-point argument and the within-label AUC sentence; a stronger answer would put the
   realized-shift ratio against slippage in the body (Table S33 has it), at a page cost.
2. Negative capped slippage looks mechanical on Santander (realized ratio 0.19-0.75 in all eight settings). The
   Instacart counterexample (ratios 0.02 and 0.20, slippage positive) is in the text; it is one dataset, single runs.
3. The practical advice is a matched ablation; per-label affine normalizations (min-max, z-score) were not evaluated
   (stated in Limitations); twin intervals are row bootstraps although 47% of Santander evaluation rows share
   customers with calibration rows (stated in Section 2).

## 4. Open questions for the author

- Q1 Merge this draft into `ecir27`, take parts of it, or discard it?
- Q2 Title: Measuring (draft) or Diagnosing?
- Q3 Figure 2: keep B, or switch to C' (needs a deviation entry for T4 before editing, a new script, REPRODUCE and
  exporter ALLOW_FILES updates, about five body lines)?
- Q4 EasyChair abstract length limit (the draft abstract has 260 words); paste by 2026-09-21 23:59 GMT.
- Q5 Customer-cluster bootstrap for the Santander twin intervals: a compute-only rerun from stored arrays (no
  training), which would be a new result before the 2026-09-24 cutoff. Run or state as a limitation (current)?
- Q6 Push `ecir27` / this branch to `dev` for CI?
- Q7 Terminology migration outside the paper (README heading, library README and docstrings, pyproject description)
  is not done; the mirror README title was updated.

## 5. Build and checks

```
export PATH="/c/Users/sould/AppData/Local/Programs/MiKTeX/miktex/bin/x64:$PATH"
export PYTHON="C:/dev/odds-shift-slippage/.venv/Scripts/python.exe"
bash publications/ecir/make_ecir.sh
```

Regenerate `SHA256SUMS.txt` alone (`scripts/export_public_release.py`) before `git add`; the exporter needs a clean
tree.
