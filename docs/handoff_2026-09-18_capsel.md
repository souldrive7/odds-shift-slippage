# Handoff — 2026-09-18, the capsel replication and the paper around it

**Start here.** Approved plan: the session plan file `ecir-ir-scientific-editor-principal-inv-polished-stearns.md`
(user plans directory), Parts 1-10. Decisions: the W0 initial-score control runs; the deployment protocol is
primary; the title, the mirror slug and the package name are anonymised.

| Step | State |
|---|---|
| Registration | `prereg/PREREG_v2_capsel.md` at 3a60297, pushed 2026-09-18 00:12 JST, before the first draw array (00:39). Deviations C32-C35 |
| Code | `code/capsel_draws.py` (analysis; refuses to run before T_a and logs every call), `code/run_provenance.py`, trainer configs `*_mds{c}_sub{s}` and `weighted_bfa0*`, `publications/shared/make_fig_capsel.py`, `tests/test_capsel_rules.py` (the registered rule, 8 tests) |
| AW (machine B) | **finished**: Experiment A and B, own-cap twins, W0 controls, the retrained $w=\sqrt{r}$ arm. All 35 double-computed arms are byte-identical. Arrays in `…santander_product_proxy/outputs_capsel_draws{,_run2}` and `…_xgb{,_run2}` |
| EB (machine A) | Instacart `{unweighted,weighted}_mds5_sub0..4`, then `weighted_bfa0_mds5`, `weighted_bfa0`; about 5.5 h per draw; status in Drive `transfer/eb_reports/capsel_2026-09-18/status.md`. Then the Santander draw-0 pair into `outputs_capsel_draws_A` (machine sensitivity) |
| Paper | Title and outcome-invariant abstract in EasyChair (the author pasted them; one further abstract edit is pending, see below). Body 12 pages, supplement 20, CI green |
| Anonymity | Table S-P has no commit hashes; the mirror ships `prereg/`, renames the package, neutralises machine names and first-version references, and refuses PDFs that differ from the submission copies. PDF timestamps are UTC and the supplement no longer names another publisher. The scan passes with 0 matches |

## Open items

1. **The author has to paste the corrected abstract into EasyChair** (deadline 2026-09-22 08:59 JST): the current
   version adds the weight condition $n_-/n_+$ to the proof sentence. Text: `publications/ecir/submission/abstract.txt`.
2. **A new anonymous-repository slug** is needed; `main.tex:47` carries `wtslip-anon-src-XXXX` and the build fails
   without `ALLOW_PLACEHOLDER=1` until it is replaced.
3. **2026-09-24 12:00 JST**: run `docs/ecir_capsel_analysis_runbook.md` (three commands), then fill the nine
   placeholders from `docs/ecir_capsel_case_sentences.md`, regenerate the figure and Table S-D rows.
4. Freeze 09-26, mirror refresh and upload 10-03 (paper deadline 2026-10-06 08:59 JST).

## Rules that still apply

- No metric on any capped draw before 2026-09-24T03:00Z; the analysis refuses and logs.
- Do not edit tracked files in the worktree `C:\dev\capsel-aw` (the trainers refuse a dirty tree).
- Every number in the paper is a macro from a result file; v0.4.1 macros stay unchanged; regenerate the manifest
  last, as its own step, before committing.
- Audit findings are verified before they are applied: three audits on 09-18 produced one real defect in the
  paper (a LaTeX macro destroyed by an earlier edit), one false claim in the supplement, a missing register row,
  and several stale pointers; a verification pass then found ten more, all fixed in 614618a..c7b6061.
