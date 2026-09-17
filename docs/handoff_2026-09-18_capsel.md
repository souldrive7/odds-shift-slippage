# Handoff — 2026-09-18 capsel replication in progress

**Start here.** Plan approved 2026-09-18: the session plan file `ecir-ir-scientific-editor-principal-inv-polished-stearns.md` (user plans directory) (Parts 1-10). Decisions: W0 initial-score control runs; deployment protocol primary; new title and anonymized slug/package.

| Step | State |
|---|---|
| Registration | `prereg/PREREG_v2_capsel.md` at 3a60297 (pushed to dev 2026-09-18 00:12 JST), deviation C32 |
| Code | d070f8b: trainer configs (`*_mds{c}_sub{s}`, `weighted_bfa0*`), `code/run_provenance.py`, `code/capsel_draws.py` (dry run reproduces the full-data test-split gap +0.014558478768301153) |
| Tier 0 | passed on both machines, deviation C33 (XGBoost auto intercept stops at logit −2 for labels with about one positive; LightGBM arrays compare within a machine only) |
| AW queue (machine B) | running from the clean worktree `C:\dev\capsel-aw` (d070f8b); script `aw_queue.sh` (session scratchpad), log `C:\dev\msc-thesis\experiments\santander_product_proxy\capsel_queue.out` and `capsel_logs\`; outputs `outputs_capsel_draws{,_run2}` and `outputs_capsel_draws_xgb{,_run2}`. Order: LightGBM A + W0 controls, XGBoost A (with the c=2 twin, W0), both twice; then B and twins at all caps, √r twice |
| EB queue (machine A) | Instacart `{unweighted,weighted}_mds5_sub0..4`, then `weighted_bfa0_mds5`, `weighted_bfa0`; worktree `C:\dev\capsel-wt`; status in Drive `transfer/eb_reports/capsel_2026-09-18/status.md`; then the Santander draw-0 pair into `outputs_capsel_draws_A` if done before 09-22 12:00 JST |
| Title/abstract | f33874a: title "When Weighted Odds Fail: Class Weights and Their Textbook Inverse in Boosted One-vs-Rest Top-K Ranking", 196-word outcome-invariant abstract; `submission/*.txt` regenerated; **the author pastes them into EasyChair by 2026-09-21 23:59 GMT** |

## Rules while waiting
- No metric on any capped draw before 2026-09-24T03:00Z; `capsel_draws.py` refuses and logs.
- Do not edit tracked files in `C:\dev\capsel-aw` (the trainers refuse a dirty tree per config). The main checkout may be edited.
- After a crash: check NUL bytes, delete the partial config, rerun once.

## Remaining (plan Part 10, in order)
1. Outcome-invariant paper work (Part 8): claim-based sections, generalized Theorem 1 (start offset, twin 2Tηc note, exact Newton step), overclaim table 8.8, Table 2 removed, supplement moves, S8 initial-score paragraph corrected.
2. Anonymity blockers (10.4): remove commit hashes from Supp. Table S-P (2f24467 is public) and "first release"; add `oddslip`, hashes and "first release" to the scans; new 4open slug and neutral package name in the mirror; re-export the mirror with PDFs; move old submission PDFs.
3. 2026-09-24 12:00 JST: analysis (`capsel_draws.py` per setting; Santander twice on AW with `--run2-arrays`, Instacart on EB), commit with the manifest last, apply the Part 7 case sentences.
4. Figure 3 (replication dot plot), final abstract with [REPL-RESULT], freeze 09-26, audits, mirror 10-01, upload 10-03.
