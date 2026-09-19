# Handoff — 2026-09-19 (evening JST), after the start-control session

**Start here.** This file supersedes `docs/handoff_2026-09-19_fable.md` for the paper's state; that file still holds
the machine and Drive layout, the audit findings of the morning and the rules, which are unchanged. The session plan
(approved by the author, with every decision recorded) is the user plan file
`please-start-in-plan-fizzy-unicorn.md`; deviation C41 in `prereg/deviations.md` records what was done and why.

## 1. What changed today (all committed on `ecir27`, pushed to `dev` only)

1. **The registered uncapped W0 contrast now exists.** PREREG_v2_capsel section 5 registers full-data W0 contrasts
   uncapped and at c = 2; no code computed the uncapped one. `code/capsel_extra.py --merge-start-control` adds the
   block `start_control_full` to `capsel_extra.json` (LightGBM and XGBoost, uncapped and c = 2; every other key of the
   file is unchanged, checked by diff). Full-data arms only; no draw read; both computations of the uncapped arms are
   byte-identical (`docs/audits/2026-09-19_capsel_double_computation.md`). The block also reproduces the released
   decomposition macros from the released arrays to the printed digit (regression check).
2. **The paper's construction is now "the start, not the weight, is what the inverse gets wrong" (construction A of
   the plan).** Evidence, Santander full data, both libraries: started at its weighted prior (W0) the booster leaves
   0.0% of cells at 1.0 uncapped (W: 16.6%), realizes 0.93 of ln w_j, has slippage -0.009 uncapped and -0.019 at c = 2
   (W: +0.529 and -0.153), and the textbook inverse returns 0.814 against the twin's raw 0.808 (uncapped) and 0.823
   (c = 2). Calibrated, W0 is ahead of the twin uncapped (twin minus weighted -0.0059 [-0.0069, -0.0049] deployment,
   -0.0072 test split) and behind it at c = 2 (+0.0035 [+0.0027, +0.0042]; +0.0005 test split). The abstract,
   Contribution 3, Section 3 ("The start is part of the configuration"), Section 6 ("A start and a budget"), the Recipe
   (new step: start the booster at its weighted prior if a weight is used) and the Conclusion say this; the registered
   sentences, categories, margins and the Recipe (2) mapping are untouched. Recipe (1) keeps the unweighted default,
   with both values printed (the author's decision).
3. **Fig. 3's grey diamond had the wrong sign** (`W_cal - N_raw` on a twin-minus-weighted axis); the figure script now
   draws `N_raw - W_cal`. No metric was computed; the figure is generated on 09-24.
4. **Page budget.** With the six placeholders filled (R1 x 3, the G2 start sentence, the section-11 qualifier, the
   R1 conclusion) and a dummy Fig. 3 of the real size, the body ends on page 12 with about one line to spare
   (measured with a layout mock; the mock files are not in the repository). About 20 lines were cut to make room
   (C41 (f) lists them; no evidence left the paper). If the 09-24 fill overflows, the reserve cuts are: the
   "shares above 100%" clause is already gone, so next are `main.tex` "Over six draws ..." (keep, registered),
   the Fig. 1 caption's interval sentence (-0.3), Table 1's caption "(a reference, not a bound)" (-0.3), the Limitations
   "Registration" paragraph's second sentence (-1), and the Related Work clause on cost-sensitive boosting (-1).
5. **Clarity items of audit D** applied: Theorem 1(c)'s conditions restored in the Conclusion, the corrected score
   defined in the theorem, WGB expanded with its citation, the sign convention stated once (Section 2), the "so ... so"
   sentence split, Fig. 1's caption says raw, Table 1's caption names the in-sample row's row set, the decomposition
   sentence uses the all-row macros `\nwhatifN`/`\nwhatifS`. References added (all already in the bib): Tsoumakas 2011
   (MULAN, was uncited), Lipton 2018 and Alexandari 2020 (label shift), Dembczynski 2012, Rahimi 2020, Matsubara 2024.
6. **Abstract** rewritten around construction A: 228 words, no number, no direction of the replication; the last
   sentence now says "a registered tail-utility test is indeterminate" (the case-sentence template said "untested";
   C41 (e)). The title is unchanged. `publications/ecir/submission/abstract.txt` holds the text for EasyChair.
7. **Supplement S8**: the start paragraph names W, N, W0, N0, the two full-data c = 2 references (released pair,
   weighted arm trained on workstation A; the replication's retrain on workstation B, `\nStartTwinGapTs` +0.014 against
   +0.015), the W0 reading and the uncapped values, and one descriptive sentence on rare-label recall (W0 0.63 against
   the twin's 0.15 uncapped). Table S-P: row P33 (C41); the "this version" row now sits last.
8. **Records**: C41 in `prereg/deviations.md`; `REPRODUCE.md` row for the merge command; `scripts/check_claims.py`
   gained the claim `started-right-keeps-the-promise` (7 claims).

## 2. Open items, in order

| When | Item |
|---|---|
| now | EB runs `transfer/aw_to_eb/aw_instacart_w0_2026-09-19.md` (the wrapper `eb_instacart_w0.py` imports from EB's checker worktree 508003e; full-data Instacart arms at c = 5 and uncapped, both protocols, user bootstrap). When `transfer/eb_results/2026-09-19_instacart_w0/instacart_start_control.json` appears: verify the input hashes against `status.md`, copy it to `artifacts/results/canonical/instacart_start_control.json`, add its macros in `make_tables.py` (same names with an `Ic` tag), one sentence in S8 and the Instacart values in C41, commit |
| by 2026-09-21 23:59 UTC | Paste `publications/ecir/submission/abstract.txt` (228 words) into EasyChair; the title and keywords are unchanged |
| 2026-09-24 12:00 JST | `docs/ecir_capsel_analysis_runbook.md` unchanged. Then: `fill_case_sentences.py --dry-run`; compare the start-control sentence it chooses (by the category of Delta0 alone) with the G1-G3 table of `docs/ecir_capsel_case_sentences.md`; if Delta0 is R2 or R3 while Delta is R1 or R4, append the plan's section 11 qualification to the Recipe (2) verdict sentence by hand, in the registered wording; replace `\nbootB` in Fig. 3's caption by a macro from the capsel JSON's `_meta.bootstrap.B` (add it to `make_tables.py`); build without `ALLOW_PLACEHOLDER`; if the body overflows, use the reserve cuts above; then the audits of `docs/ecir_final_audit_plan.md` |
| after 09-24 | Fig. 3: confirm the grey diamond of the full-data row sits on the twin's side (N_raw - W_cal = +0.0115 at c = 2) |

## 3. Rules (unchanged)

No metric on any capped draw before T_a (EB and AW); registered sentences, categories, margins and the Recipe (2)
mapping fixed; numbers only as macros; v0.4.1 macros unchanged; body exactly 12 pages; no new training; do not modify
`code/capsel_draws.py` or `code/fill_case_sentences.py`; never check out the training worktrees; manifest regenerated
alone as the last step; submission checksums in a separate commit after the source commit; push only to `dev`.
Shell heredocs mangle backslashes on this machine: write edit scripts to a file (the Write tool) and run them.
