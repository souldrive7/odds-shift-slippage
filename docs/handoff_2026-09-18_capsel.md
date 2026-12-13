# Handoff — 2026-09-18, the capsel replication and the paper around it

**Start here.** Approved plan: the session plan file `ecir-ir-scientific-editor-principal-inv-polished-stearns.md`
(user plans directory), Parts 1-10. Decisions: the W0 initial-score control runs; the deployment protocol is
primary; the title, the mirror slug and the package name are anonymised; the analysis freeze T_a stays at
2026-09-24 12:00 JST (the author confirmed on 09-18 that it is not moved even if training finishes earlier).

| Step | State |
|---|---|
| Registration | `prereg/PREREG_v2_capsel.md` at 3a60297, pushed 2026-09-18 00:12 JST, before the first draw array (00:39). Deviations C32-C36 |
| Code | `code/capsel_draws.py` (analysis; refuses before T_a, logs every call), `code/fill_case_sentences.py` (writes the registered sentence for the reported category), `code/run_provenance.py`, `scripts/check_capsel_arrays.py` (structure only, no metric), `publications/shared/make_fig_capsel.py` (figure + merged table body), trainer configs `*_mds{c}_sub{s}` and `weighted_bfa0*`, `tests/test_capsel_rules.py` |
| AW (machine B) | **finished and checked**: Experiment A and B, own-cap twins, W0 controls, the retrained $w=\sqrt{r}$ arm. LightGBM 12 draw configs and XGBoost 13 configs are byte-identical across the two computations; the control arms pass the array checks |
| EB (machine A) | Instacart draws 0-4, then `weighted_bfa0_mds5`, `weighted_bfa0`, then the Santander draw-0 pair (machine sensitivity) if it starts before 09-22 12:00 JST. Training runs from `C:\dev\capsel-wt` at d070f8b; the checker runs from a second worktree so the training commit never changes. A first array check fires automatically when draw 4 finishes, a full one at the end. Status in Drive `transfer/eb_reports/capsel_2026-09-18/` |
| Paper | Body 12 pages, supplement 19, CI green. Sections read one claim per sentence; the replication paragraph states that the cap is fixed at the full-data selection and that the draws are subsamples of one file; the estimand is named as a difference between two pipelines; the 11-setting inventory is labelled descriptive |
| Anonymity | Table S-P without commit hashes; the mirror ships `prereg/`, renames the package, neutralises machine names and first-version references, and refuses PDFs that differ from the submission copies; PDF timestamps are UTC and no other publisher is named. The scan passes with 0 matches |

## What happens on 2026-09-24 (runbook: `docs/ecir_capsel_analysis_runbook.md`)

1. Three `capsel_draws.py` commands (Santander LightGBM and XGBoost twice on machine B with `--run2-arrays`,
   Instacart once on machine A).
2. `make_fig_capsel.py` writes Figure 3 and the merged body of Table S-D; both are picked up automatically.
3. `fill_case_sentences.py --dry-run`, then for real: it writes the sentence fixed on 09-18 for the category
   each JSON reports into the six body placeholders. Numbers in them are `\nCapsel...` macros from
   `make_tables.py`.
4. The abstract's last result sentence is the only piece written by hand, from
   `docs/ecir_capsel_case_sentences.md`.
5. Then the audits of `docs/ecir_final_audit_plan.md`, the freeze on 09-26, the mirror refresh and the upload
   on 10-03 (paper deadline 2026-10-06 08:59 JST).

## Open items for the author

1. **EasyChair abstract** (deadline 2026-09-22 08:59 JST): the outcome-invariant text of
   `publications/ecir/submission/abstract.txt`. The author plans a final pass on it on 09-19; the result
   sentence is added later, when the paper PDF is updated (EasyChair accepts updates until the paper deadline).
2. **Declare the preprint on the submission form** (decision of 2026-09-18, recorded in
   `docs/audits/2026-09-18_final.md`). The anonymous mirror ships result files byte-identical to the
   author's public repository, so a code search on one of their values reaches a page that names the
   author. The mirror is left as it is -- rewriting the numbers would cost the verifiability the paper
   rests on -- and the preprint is declared instead. This is an author action at submission time.
3. **A new anonymous-repository slug**: `main.tex:47` carries `wtslip-anon-src-XXXX` and the build fails
   without `ALLOW_PLACEHOLDER=1` until it is replaced.

## Rules that still apply

- No metric on any capped draw before 2026-09-24T03:00Z; the analysis refuses and logs. Array checks are
  allowed and are already done on machine B.
- Do not check out another commit in a worktree that is training (provenance would change mid-queue).
- Every number in the paper is a macro from a result file; v0.4.1 macros stay unchanged; regenerate the
  manifest last, as its own step, before committing.
- Audit findings are refuted before they are applied. On 09-18 three audits produced one real defect in the
  paper (a LaTeX macro destroyed by a shell edit), one false claim in the supplement, a missing register row
  and several stale pointers; a verification pass found ten more, including two errors the readability rewrite
  had introduced and a second broken macro. All are fixed in 614618a..2698e04.
