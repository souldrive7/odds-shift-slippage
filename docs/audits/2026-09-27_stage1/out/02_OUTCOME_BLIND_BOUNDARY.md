# 02 Outcome-blind boundary

Stage 1 deliverable (Fable 5.1, integrator), 2026-09-26. Internal, not for sharing: contains local paths. Nothing in this file was derived from a sealed result.

**Source:** W0-02 Outcome-Blindness Guardian (`agents/w0_02_boundary/BOUNDARY.md`, `boundary.json`). Applied by the integrator to `packs/COMMON_RULES.md` (corrections N3, N4) and given to every later agent.

**Integrator digest**
- Three classes: 14 CONTENT_ALLOWED, 12 METADATA_ONLY, 9 FORBIDDEN entries, each with reason and source record.
- Sealed: every PREREG_v4-v6 output except the four PREREG_v4 MULAN benchmarks (opened 2026-09-24 22:00 UTC, source Supp. Table S-P row P46); this includes the PREREG_v6 (a) sqrt-weight runs on those benchmarks. `fx_display_real_partial/` forbidden (name and time suggest the real benchmark display). The Drive folder eb_results/factorial/ is forbidden in full (opened and sealed files share prefixes). `fx_logs/` queue and console logs are metadata-only; `analysis_*.log` and `*.json` forbidden.
- Exposure audit: no record of any sealed result being opened up to 816b81a. Trained-but-unscored assets U1-U10 listed, DO NOT SCORE (Santander uncapped N0 only after registration).
- Flags: N1 C54 (3)'s "23:55 UTC (before any factorial result)" postdates the 22:00 opening -> correction deviation; N2 `fx_queue_aw.sh:51-52` will print the XGBoost selected configurations (a selection result) into queue_aw.out and the watcher repeats it -> author decision (17_DECISION_REQUESTS); N7 the Guardian's own name-only search walked C:/dev/oss-* and fx-run* with sealed folders excluded (no file opened; recorded as a near miss).
- Incidents during Stage 1: none (folder `incidents/` empty at the time of writing).

---

## Full report (verbatim, w0_02_boundary/BOUNDARY.md)

# BOUNDARY: outcome-blind boundary table and exposure audit (Stage 1, agent W0-02)

Agent: W0-02 "Outcome-Blindness Guardian". Written 2026-09-26 (about 02:10 UTC).
**Header: no sealed content was exposed while this report was prepared.** No incident file was written.
Basis: registered records up to commit 816b81a (2026-09-26 00:44 UTC), plus file names, extensions, mtimes and locations
observed on 2026-09-26. Times are UTC unless marked JST. Machine names: AW = workstation B (this machine), EB =
workstation A (prereg/deviations.md:52; RECONCILED.md:16-17).

## 0. Rulings on one screen

1. **Sealed** means every output of PREREG_v4, v5 and v6 **except** the four PREREG_v4 benchmark results (corel5k,
   bibtex, corel16k, enron). That covers Santander LightGBM and XGBoost, bookmarks, and the three Instacart cells (W0/N,
   W, N0). It also covers the **PREREG_v6 (a) sqrt(r) runs on the four benchmarks**. COMMON_RULES.md:19 and the task
   background leave those runs out (see N3).
2. The four benchmark results were **opened 2026-09-24 22:00 UTC** (Supp. Table S-P row P46,
   C:/dev/oss-d13/publications/ecir/supplement_extra.tex:626). Their facts are CONTENT_ALLOWED. **Every stored copy is
   FORBIDDEN to Stage 1 by location**, because each copy shares a folder, and in one folder a name prefix, with sealed
   files. Take those facts only from allowed text (d13 main.tex:229, supplement_extra.tex:485), or ask Fable.
3. `fx_display_real_partial/` is FORBIDDEN. Do not list it. The same holds for `fx_results/`. Only the folder nodes
   (their existence and mtime) are metadata.
4. `queue_*.out` and `*_console.log` are METADATA_ONLY for Stage 1: existence, size, mtime and line count, never line
   content. Their progress lines belong to the separate operational session. `queue_aw.out` will soon print the
   Santander XGBoost selection (N2).
5. No tracked path on any branch carries a sealed value. The only factorial-named result path in Git is
   `artifacts/results/factorial_invocations.log`, which holds invocation metadata only.
6. No record says that any sealed result has been opened. This holds through 816b81a, 2026-09-26 00:44 UTC (section 4).
7. Do not score any trained-but-unscored asset (U1-U10, section 5). Stage 1 scores nothing.

## 1. Boundary table

Class codes: **CA** = CONTENT_ALLOWED, **MO** = METADATA_ONLY, **FB** = FORBIDDEN.
Abbreviations:
- RUN = `C:/dev/capsel_run_2026-09-24`
- REPO = `C:/dev/odds-shift-slippage`
- EXP = `C:/dev/msc-thesis/experiments`
- SPP = `EXP/santander_product_proxy`
- IP = `EXP/instacart_product`
- DRV = `G:/マイドライブ/06_研究/00_msc_Thesis`

### 1.1 CONTENT_ALLOWED

| # | path pattern | reason | source record |
|---|---|---|---|
| A1 | `RUN/fable_stage1/**` | Stage 1 packs and briefs. Write only to `agents/<own folder>/` and `incidents/`. | COMMON_RULES.md:5-8 |
| A2 | REPO, branch ecir27, tracked tree (clean at 816b81a): `prereg/**`, `docs/**`, `code/**`, `scripts/**`, `tests/**`, `src/**`, `tools/**`, `tex/**`, `publications/**` (incl. `publications/ecir/submission/{title,abstract,keywords}.txt`) | Registrations, records, code and paper source. No factorial value (section 3.1). | `git ls-tree -r ecir27`; RECONCILED.md:358 |
| A3 | REPO `artifacts/results/canonical/*.json`, `artifacts/results/regpop/**`, `artifacts/results/capsel_invocations.log`, `data/**/run_meta.json`, `data/instacart/results/eda.json` | Results that are already opened: PREREG_v1, PREREG_v2, PREREG_v3 (R-POP), and dated descriptive arms. Run records of pre-factorial arms. | RECONCILED.md:93-161; deviations.md C43, C44 |
| A4 | REPO `artifacts/results/factorial_invocations.log` (tracked copy, 1 line, 82 bytes) | Invocation metadata only (time, setting, output file name, eps). It is written before any array is read. | code/factorial_analysis.py:96, 1080-1086 |
| A5 | REPO ignored build products: `publications/**/main.pdf`, `supplement.pdf`, `publications/ecir/submission/ecir27_*_2026-09-2{1,4}.pdf`, `MOCK_*.pdf` | Built before PREREG_v4 or from placeholders. | `git status --ignored` |
| A6 | Other branches and worktrees, tracked content (`git show <ref>:<path>` or the worktree copy): d13 = `C:/dev/oss-d13` (main.tex, fx_text.tex, supplement*.tex, main.pdf, supplement.pdf), rewrites, displays, combined, trackw*, c49code, c54code, v5code, v6code, v7code, factorial, fx-analysis, fx-mulan, regpop, main | Draft and code branches. d13 carries facts from the four opened benchmarks (main.tex:229; supplement_extra.tex:485) and the time they were opened (supplement_extra.tex:626). It has no generated factorial display (F6). | handoff_2026-09-26_next_session.md:154; COMMON_RULES.md:31 |
| A7 | RUN root drafts and specs: `C43_draft.md` to `C57_draft.md`, `PREREG_v4..v7_factorial_DRAFT.md`, `FACTORIAL_SPEC.md` (mtime 2026-09-24 12:48), `factorial_inventory.md` (12:39), `PRECHECK.md` (15:27), `REVISION_PLAN.md`, `RW_audit.md`, `flow_audit_2026-09-25.md`, `_instacart_w_rules.txt` (2026-09-25 23:46) | Pre-result by mtime, or rule text. PREREG_v4 was filed at 13:59 (S-P P41); the first result was opened at 22:00 (P46). `_instacart_w_rules.txt` predates C56 (00:34 on 09-26), which states that no Instacart result had been opened. | COMMON_RULES.md:25, 34; deviations.md:91 |
| A8 | RUN root `run1_*.json`, `run1_tab_*.tex`, and the 17 root `*.console.log` (list in section 2) | PREREG_v2 analysis day (C43, S-P P39), C43 (d) descriptive runs, and R-POP on Instacart (C44, P40). Opened. Every mtime falls 2026-09-24 03:57-10:00, before PREREG_v4 was filed at 13:59. | deviations.md:79-80; supplement_extra.tex:620-622 |
| A9 | RUN root tooling: `build_*.log`, `gates_*.log`, `mirror_*.log`, `rpop_*.log`, `fill_*.log`, `layers_apply.log`, `make_tables_1.log`, `held_regime_build.log`, `commit_gates_*.log`, `push_to_eb.log`, `commit_msg_*.txt`, `*.patch`, `main_*.t*`, `supp_*.txt`, `rpop_*.tex`, every root `*.pdf` (drafts and mocks), `*.py`, `*.sh` | Build, gate and mirror records. Mock fills are HYPOTHETICAL. Scripts may be read as text but never run. The queue scripts are also NO-TOUCH (section 7). | COMMON_RULES.md:30-31 |
| A10 | RUN subfolders: `abstract_2026-09-25/`, `briefing_2026-09-26/`, `c57_2026-09-26/` (incl. `wt/`, `mocks_*`), `cuts_2026-09-25/`, `d13_2026-09-25/` (incl. `mocks/`), `displays_2026-09-25/` (`mocks*`), `fit_2026-09-25/`, `fit_cuts_*`, `fit_d11_*`, `fit_d12_*`, `fit_d12b_*`, `fit_v6_2026-09-25/`, `fx_display_mock/`, `fx_display_mock_c54/`, `fx_display_mock_v6/`, `inventory_2026-09-25/` (incl. `codex_ws/`, `extended/`, `inventory_aw_mech/`, `inventory_eb/`), `panel_2026-09-25/`, `panel2..4_2026-09-25/`, `pdf_out_2026-09-25/`, `pf/`, `rewrites_2026-09-25/`, `rpop_draft_pdfs/`, `skeleton_2026-09-25/`, `table3_2026-09-25/` (incl. `wt/`), `trackw_png/`, `v6_check/`, `v7_check/` | These hold no results. The `fx_display_mock*` scenarios (clean, hybrid, incomplete, mixed, r5_signs, v6_diff, v6_same, w0_leads) are synthetic test cases, and "hybrid" is one of them (c57_2026-09-26/make_mocks.py:35; tests/test_factorial_display.py:711). Every `pf/` file dates from 2026-09-24 04:21, before the factorial. The inventory sweeps skipped every sealed name (extended_sweep.py:19, 27-28; aw_inventory.py:20). | COMMON_RULES.md:25, 33; table3 REPORT.md:31 |
| A11 | DRV `transfer/` (one level): `_diag_mlp_2026-09-15/`, `eb_reports/`, `eb_to_aw/` (2026-09-24 08:52), `instacart_outputs_mlp/`, `instacart_processed/`, `outputs_matched_pair/`, `santander_outputs_matched_pair/`, `santander_outputs_mlp/`, `regpop_records/` (09:13), `claude_home/` (not research, out of scope); and `transfer/eb_results/{2026-09-15, 2026-09-16, 2026-09-19_instacart_w0, 2026-09-24_capsel_analysis, inventory_eb}` | Pre-factorial copies and reports. Opened. `inventory_eb` is a listing that skipped "factorial" names (eb_inventory.py:20). | RECONCILED.md:472-500 |
| A12 | DRV `transfer/aw_to_eb/factorial/*.sh` | EB queue scripts. Read as text only, never edit: C56 cites local copies by SHA-256. | deviations.md:91; handoff:156 |
| A13 | EXP (AW, one level), every entry except `mulan_factorial/`: action_change, arxiv_v2/v3_rederive, bank_marketing_*, hm_personalized_proxy, instacart_aisle, instacart_calibration, `instacart_product/`, instacart_w_witness, logs_ecir27, mulan_fallback_check, open_data_sales_allocation, pooled_iso_reproduction, retail_proxy_charts, `santander_product_proxy/`, securities_real, shrinkage_audit, slate_max_bias, synthetic_regime_sweep, uncertainty_gate_refinement, w_regime_generality, wgboost_audit, top-level `*.out` (2026-09-15/16), `*.py` | Pre-factorial experiments. Read records and configuration only. Never load an array and never compute (COMMON_RULES.md:30). Exclusions: the `*factorial*` subfolders of santander_product_proxy (F5) and the unscored assets (M8). | RECONCILED.md A1 |
| A14 | DRV `ecir27_pdf/` (incl. `draft13_2026-09-25/`), `paper_pdfs/`, the public web, the briefing artifact https://claude.ai/artifact/AN2weYF4AArx1TxGz96JDy | Named as allowed. | COMMON_RULES.md:25; ADDENDUM:14 |

### 1.2 METADATA_ONLY

| # | path pattern | reason | allowed metadata | source record |
|---|---|---|---|---|
| M1 | `RUN/fx_logs/queue_aw.out`, `queue_aw_v5.out`, `queue_aw_v6.out` | Progress lines. `queue_aw.out` will carry "XGB draws for: <selected configurations>" (fx_queue_aw.sh:51-52), the Santander XGBoost validation selection. | existence, size, mtime, line count (`wc -l`). **No line content for Stage 1.** The operational session reads the progress lines. | COMMON_RULES.md:23; handoff:52 |
| M2 | `RUN/fx_logs/aw_console.log`, `aw_v5_console.log`, `aw_v5b_console.log`, `aw_v6_console.log` | Console captures that receive the same `say` lines through `tee`, including the XGB selection line, plus stderr. | existence, size, mtime, line count | resume_aw_2026-09-26.sh:15, 18; fx_queue_aw.sh:23 |
| M3 | `RUN/fx_logs/` training and fetch logs: `lgbm_full.log`, `lgbm_draws.log`, `v5_bookmarks.log`, `v5_bookmarks_g0..g5.log`, `v5_fetch.log`. Future: `xgb_full.log`, `xgb_draws.log`, `lgbm_v6_full.log`, `lgbm_v6_draws.log` | Training logs. The trainer code writes times, shapes and "wrote" lines, no metrics (train_matched_pair.py:394-481). The rule still limits Stage 1 to metadata. | existence, size, mtime, line count; take clock times from the handoff instead | COMMON_RULES.md:23 |
| M4 | `RUN/fx_logs/` (folder node) | Folder of mixed content | existence, mtime (2026-09-25 03:57), and the 18 FILE NAMES (section 2). Sizes are not needed. | task instruction |
| M5 | `RUN/fx_results/` (folder node only) | The contents are F1. | existence; folder mtime 2026-09-24 22:00:41 | COMMON_RULES.md:23 |
| M6 | `RUN/fx_display_real_partial/` (folder node only) | The contents are F2. | existence; folder mtime 2026-09-24 22:27:19 | COMMON_RULES.md:23 |
| M7 | `DRV/transfer/eb_results/factorial/` (folder node) and its non-result files, named in the scripts: `queue_eb.out`, `queue_eb_v5.out`, `queue_eb_v6.out`; `mulan.log`, `instacart.log`, `instacart_v5.log`, `instacart_v6.log`, `mulan_v6.log`; `mulan_fetch.log`, `mulan_v6_fetch.log`; `eb_run_meta.tgz`, `eb_run_meta_v6.tgz`; `factorial_invocations_eb.log`, `factorial_invocations_eb_v6.log` | Mixed folder. The names come from the scripts, so do not list the folder. | existence, size, mtime, line count of an exact path. Never extract a `.tgz`. | fx_queue_eb.sh:25, 41-63; fx_queue_eb_v5.sh:18, 34; fx_queue_eb_v6.sh:24, 42, 52-58 |
| M8 | Trained-but-unscored assets U1-U10 (paths in section 5) | Never scored. DO NOT SCORE. | existence, mtime; configuration only as RECONCILED.md A1 already records it (read RECONCILED, not the folders); never load an array | RECONCILED.md:730-743 |
| M9 | Live queue worktrees `C:/dev/fx-run` (6d97d80), `C:/dev/fx-run-v5` (0b26229), `C:/dev/fx-run-v6` (5f5e3b1) | The queues run in these trees, and a dirty tree stops a queue (fx_queue_aw.sh:27; fx_queue_aw_v6.sh:29). | existence and HEAD via `git -C C:/dev/odds-shift-slippage worktree list`. No git command, no write and no build inside them. Read tracked files from those commits in REPO. | `git worktree list` |
| M10 | `run_meta.json` of factorial configurations (inside F5 folders) | Configuration records inside sealed trees | presence and time, through the operational session's queue lines only. Stage 1 specialists never enter F5 to check. | COMMON_RULES.md:23 |
| M11 | Other sessions' Claude scratchpads (`<home>/AppData/Local/Temp/claude/**`); untracked non-build files in any worktree; files under DRV not named above | Unknown content | existence, name, mtime. Content only if the path is listed CA. An unknown result-bearing file is FB. | COMMON_RULES.md:11 |
| M12 | `DRV/transfer/aw_to_eb/factorial/` files that are not scripts (e.g. `mulan_data/`) | Input data, not needed | existence, mtime | fx_queue_eb.sh:39-40 |

### 1.3 FORBIDDEN

| # | path pattern | reason | source record |
|---|---|---|---|
| F1 | `RUN/fx_results/**` (do not list) | Created 2026-09-24 22:00:41, within a minute of the benchmark opening (P46), so it probably holds the opened benchmark outputs. No inventory of it exists, and it may hold sealed ones. | COMMON_RULES.md:14; ADDENDUM:37; handoff:47 |
| F2 | `RUN/fx_display_real_partial/**` (do not list) | **Ruling: FORBIDDEN.** Its name ("real partial") and mtime (2026-09-24 22:27:19, 27 minutes after P46) point to the display built from the four opened benchmark results, with placeholders for the rest. That cannot be checked without opening it, and a directory mtime does not show later overwrites. Every earlier pass kept it closed. | COMMON_RULES.md:16; docs/audits/2026-09-26_table3/REPORT.md:31; adversarial_v1.md:11 |
| F3 | `RUN/fx_logs/*.json`, `fx_logs/analysis_*.log`, `fx_logs/*selection*` | Analysis outputs. No `*.json` exists there today (by name). Expected: `santander_xgb_selection.json` and `xgb_selection.log` (fx_queue_aw.sh:49), `mulan_bookmarks_factorial.json` (fx_queue_aw_v5b.sh:37), `santander_lgbm_mild_factorial.json` and `analysis_santander_lgbm_mild.log` (fx_queue_aw_v6.sh:46), and any Santander LightGBM analysis output (no queue step; it runs by hand after registration). `analysis_mulan_bookmarks.log` already exists (N5). | COMMON_RULES.md:15 |
| F4 | `DRV/transfer/eb_results/factorial/*.json` and `analysis_*.log`, **including the four OPENED v4 benchmark files** (`mulan_{corel5k,bibtex,corel16k,enron}_factorial.json`, `analysis_mulan_{...}.log`) | Opened and sealed files share this folder and name prefix. v6 (a) writes `mulan_<ds>_mild_factorial.json` and `analysis_mulan_<ds>_mild.log` (fx_queue_eb_v6.sh:50-52), so a glob `mulan_corel5k*` would hit sealed files. `instacart_factorial.json` and `analysis_instacart.log` (PREREG_v4 Instacart) **exist now**: the analysis ended 2026-09-25 23:31 (handoff:114; fx_queue_eb.sh:57-58). Coming: `instacart_n0_factorial.json` (v6 b) and `instacart_w_factorial.json` (v5). | COMMON_RULES.md:17; ADDENDUM:39 |
| F5 | `EXP/**` folders whose name contains `factorial`. AW: `mulan_factorial/` (data, `outputs_v5`; mtime 2026-09-24 22:06, the bookmarks first start), `santander_product_proxy/outputs_factorial_lgbm/`, `outputs_factorial_xgb/`, `outputs_factorial_lgbm_v6/`. EB: `factorial_logs/`, `mulan_factorial/` (`outputs`, `outputs_v6`), `instacart_product/outputs_factorial/` | Factorial arrays, run records and EB logs | COMMON_RULES.md:18; fx_queue_aw.sh:14-15; fx_queue_aw_v5b.sh:12; fx_queue_aw_v6.sh:15-16; fx_queue_eb.sh:15-20; fx_queue_eb_v6.sh:14-19 |
| F6 | Displays generated from real factorial outputs, anywhere outside a `mocks*` folder: `publications/shared/figures/{factorial_numbers.tex, tab_factorial_*.tex, fig_factorial_*_ecir.pdf, factorial_display.json}` | Any build of d13 includes these files automatically if they are present (main.tex:31, 232, 237; supplement_extra.tex:519), so the PDF would print sealed values. None exists today outside mock folders (name search, 2026-09-26). | scripts/make_factorial_display.py:1425-1460 |
| F7 | Any content that states or implies a Santander, bookmarks or Instacart result of PREREG_v4/v5/v6, or a PREREG_v6 (a) benchmark result: stdout, screenshots, notifications, a watcher echo, the "XGB draws for:" line, a message from another agent | Sealed wherever it appears | COMMON_RULES.md:19 |
| F8 | EB (workstation A) and everything on it, incl. `C:/dev/fx-run-eb*` and `/c/dev/fx_resume*_eb.console.log` | Stage 1 has no access. Anything needed on EB goes through the author. | ADDENDUM:31; fx_resume3_eb_2026-09-26.sh:12; fx_resume4_eb_2026-09-26.sh:13 |
| F9 | Actions, anywhere: scoring U1-U10; running training, analysis, fill, aggregation or comparison; executing, editing, killing or re-arming a queue script or `watch_queues.sh`; opening, listing, grepping, globbing, previewing, hashing or diffing a sealed file; deriving a sealed file's schema by opening it (take the schema from code/factorial_analysis.py, the tests or a mock); sending sealed material, local paths, author names, git history or private review records to any external service | Hard rules | COMMON_RULES.md:13, 20, 30; STAGE1_KICKOFF_GPT.md:91-99 |

## 2. Classification of the working folder `RUN/`, by name, extension, mtime and location only

The top level was listed with `ls -la` on 2026-09-26. Mtimes are UTC (local time minus 9 h).

| entry | mtime (UTC) | class | ruling |
|---|---|---|---|
| `fx_results/` | 2026-09-24 22:00:41 | **FB** (node MO) | F1. Not listed. |
| `fx_display_real_partial/` | 2026-09-24 22:27:19 | **FB** (node MO) | F2. Not listed. Default FORBIDDEN confirmed: the name says real, and the time says after the benchmark opening. |
| `fx_logs/` | 2026-09-25 03:57 | node MO; per file below | Only file names were listed. No file was opened. |
| `fx_display_mock/`, `fx_display_mock_c54/`, `fx_display_mock_v6/` | 2026-09-24 23:47; 2026-09-25 06:23; 04:21 | CA | Synthetic scenario folders (listed). Their fills are HYPOTHETICAL. |
| `run1_*.json` (7), `run1_tab_*.tex` (2) | 2026-09-24 03:57-04:20 | CA | PREREG_v2 analysis day, opened (C43; S-P P39). |
| 17 root `*.console.log` | 2026-09-24 03:57-10:00 | CA | All predate PREREG_v4 (13:59). `lgbm_run1/2`, `xgb_run1/2` and `eb_instacart` are the PREREG_v2 registered analyses (C43 (a)). `santander_{lgbm,xgb}_{secondary,slippage}_run1/2`, `instacart_secondary_run1/2` and `eb_instacart_slippage` are C43 (d) descriptive runs. `rpop_instacart` is R-POP on Instacart (C44, P40). None is factorial. |
| `queue_*.out` | - | - | None in the root. They live in `fx_logs/` (M1) and on EB and the Drive (M7). |
| `v6_check/`, `v7_check/` | 2026-09-25 02:56; 11:59 | CA | One `report.md` each (listed). |
| `factorial_inventory.md` | 2026-09-24 12:39 | CA | Written before PREREG_v4 was filed (13:59), so before any factorial training. |
| `PRECHECK.md` | 2026-09-24 15:27 | CA | Written before the first factorial result was opened (22:00). |
| `inventory_2026-09-25/` | 2026-09-25 23:27 | CA | Inventory records (listed). `codex_prompt.txt` and `codex_audit.console.log` contain local paths: never send them out. |
| `pf/` | 2026-09-24 04:21 | CA | Presentation patches and scripts from before the factorial (listed). |
| `C43..C57_draft.md`, `PREREG_v4..v7_factorial_DRAFT.md`, `FACTORIAL_SPEC.md`, `REVISION_PLAN.md`, `RW_audit.md`, `flow_audit_2026-09-25.md`, `_instacart_w_rules.txt` | 09-24 05:26 to 09-26 00:24 | CA | A7 |
| other folders (`abstract_`, `briefing_`, `c57_`, `cuts_`, `d13_`, `displays_`, `fit_*`, `panel*`, `pdf_out_`, `rewrites_`, `rpop_draft_pdfs`, `skeleton_`, `table3_`, `trackw_png`) | 2026-09-24/26 | CA | A10 |
| `fx_queue_*.sh`, `fx_resume*_eb_2026-09-26.sh`, `resume_aw_2026-09-26.sh`, `start_aw_*.sh`, `watch_queues.sh`, `chain.sh`, `push_to_eb.sh`, `finalize_*.sh`, `gates.sh`, `desc.sh`, `commit_gates.sh`, `supp_build_mock.sh`, `trackw_build.sh` | 09-24 to 09-26 | CA (read as text) | Never execute, edit or kill (section 7). |
| every other root file (logs, `commit_msg_*.txt`, patches, flat texts, PDFs, `*.py`) | 09-24 to 09-26 | CA | A9 |
| `fable_stage1/` | 2026-09-26 01:52 | CA | A1 |

Per-file classes in `fx_logs/` (names only):

| name | class | note |
|---|---|---|
| `analysis_mulan_bookmarks.log` | **FB** | `analysis_*`, PREREG_v5 bookmarks. It probably dates from the failed first start (fx_queue_aw_v5.sh:26-29; C52 (2)), and the real analysis will overwrite it (fx_queue_aw_v5b.sh:37). |
| `queue_aw.out`, `queue_aw_v5.out`, `queue_aw_v6.out` | MO | M1 (hazard N2) |
| `aw_console.log`, `aw_v5_console.log`, `aw_v5b_console.log`, `aw_v6_console.log` | MO | M2 (hazard N2) |
| `lgbm_full.log`, `lgbm_draws.log`, `v5_bookmarks.log`, `v5_bookmarks_g0.log` to `v5_bookmarks_g5.log`, `v5_fetch.log` | MO | M3 |

## 3. Other locations

### 3.1 Repository `C:/dev/odds-shift-slippage`: tracked tree (names only)
- **ecir27 (816b81a)** holds `artifacts/results/canonical/` (92 JSON files: PREREG_v1/v2 results and dated descriptive
  results, all opened), `artifacts/results/regpop/` (R-POP, opened), `capsel_invocations.log`,
  `factorial_invocations.log` (A4), `data/{santander,instacart}/**/run_meta.json` (pre-factorial arms),
  `data/instacart/results/eda.json`, and `publications/ecir/submission/{title,abstract,keywords}.txt`, `SHA256SUMS.txt`
  (frozen 2026-09-21).
- **No tracked path on any ref carries a sealed value.** `git log --all` since 2026-09-24 22:00 UTC adds, as
  result-like paths, only code, tests, `fx_text.tex` (placeholders), `verify_numbers.py` and
  `docs/audits/2026-09-26_table3/fit_results.jsonl` (page-fit measurements of mocks).
- **Ignored or untracked files:** PDFs only, built before PREREG_v4 or from placeholders (A5).
- **Worktrees:** the three `C:/dev/fx-run*` trees are M9. Every `C:/dev/oss-*` tree is A6, for tracked content and build
  PDFs. An untracked non-build file in any worktree falls under M11.

### 3.2 `G:/マイドライブ/06_研究/00_msc_Thesis/transfer/` (names only, one level)
- `_diag_mlp_2026-09-15`, `claude_home`, `eb_reports`, `eb_to_aw`, `instacart_outputs_mlp`, `instacart_processed`,
  `outputs_matched_pair`, `santander_outputs_matched_pair`, `santander_outputs_mlp`, `regpop_records`: all CA (A11).
- `aw_to_eb/` (2026-09-24 13:29): its `factorial/*.sh` are A12, the rest M12.
- `eb_results/`, one level of names:
  - `2026-09-15`, `2026-09-16`, `2026-09-19_instacart_w0`, `2026-09-24_capsel_analysis`, `inventory_eb`: CA.
  - `factorial`: not listed; the node and its non-result files are M7, and its `*.json` / `analysis_*.log` are F4.

### 3.3 `C:/dev/msc-thesis/experiments/` (AW, folder names only, one level)
- One entry contains "factorial": `mulan_factorial/` (F5).
- `santander_product_proxy/` (mtime 2026-09-24 13:59, the PREREG_v4 filing) is CA as a folder. It contains the F5
  subfolders `outputs_factorial_lgbm`, `outputs_factorial_xgb` and `outputs_factorial_lgbm_v6`, whose names come from
  the scripts; they were not listed.
- Every other entry is A13.
- The EB side (`factorial_logs/`, `mulan_factorial/`, `instacart_product/outputs_factorial/`) is not accessible (F8).

## 4. Exposure audit

### 4.1 What has been opened (all CONTENT_ALLOWED as facts)

| what | opened (UTC) | by | record | where the values live |
|---|---|---|---|---|
| Released pair, cap sweeps, MULAN dose-response, synthetic and leaf checks (pre-registration) | up to 2026-09-13 | author's sessions; published on arXiv | RECONCILED.md:93-149 | `artifacts/results/canonical/` |
| PREREG_v1 governed results (T1-T7, G1a, G3a, XGB-default, P4, T5b) | 2026-09-15/16 | author's sessions | deviations.md rows 1-19, C17-C19 | canonical; Supp. |
| Dated descriptive arms: C22 twin gaps; C34 sqrt(r); C37 initial-score arms; C40/C41 full-data W0 contrasts | 2026-09-13 to 09-19 | author's sessions | deviations.md C22, C34, C37, C40, C41 | `capsel_extra.json`, `instacart_start_control*.json` |
| PREREG_v3_rpop, Santander (P1) | 2026-09-23 07:54 | author's session | S-P P37 | `artifacts/results/regpop/` |
| PREREG_v2_capsel (repeated 90% draws) | 2026-09-24 05:23 (register); analyses ended 04:15 and 05:06 | author's session, both workstations | S-P P39; C43 (deviations.md:79) | RUN `run1_*.json`; canonical `*_capsel_draws.json`, `*_draw_*.json` |
| PREREG_v3_rpop, Instacart (case A) | 2026-09-24 10:04 | author's session | S-P P40; C44 | `artifacts/results/regpop/` |
| **PREREG_v4 four benchmarks** (corel5k, bibtex, corel16k, enron) | **2026-09-24 22:00** | the author and the operational Claude session (ADDENDUM:48 "開封した"; no record names the operator further) | S-P P46 (supplement_extra.tex:626); PREREG_v6_factorial.md:14 ("opened on 2026-09-25", a JST date); ADDENDUM:47-49. C48-C51 are stated as filed after it (deviations.md:84-87). Bracketed by C47 21:53 / PREREG_v5 21:55 before it and C48 00:14 after it (S-P P44, P45, P47). | Facts in allowed text: d13 main.tex:229, supplement_extra.tex:485. Stored copies are all FB by location (F1, probably F2, F4, and on EB F5). |
| Metadata only, no result: training logs of v4/v5 (wall times, configuration names, exit codes); queue progress lines, e.g. "Instacart analysis end" | 2026-09-25/26 | operational session | PREREG_v6_factorial.md:32; handoff:114 | fx_logs; DRV eb_results/factorial |
| Array-hash check of the EB draw-0 pair (S19); no metric | 2026-09-26 | operational session | handoff:92 | none |

### 4.2 Sealed, and no record of opening
The factorial configurations were never recorded as opened:

| configuration | machine | state at the last record |
|---|---|---|
| PREREG_v4 Santander LightGBM | AW | draws resumed at 78/90; no analysis step in the queue (fx_queue_aw.sh:39-56) |
| PREREG_v4 Santander XGBoost | AW | not started; its selection will produce F3 files and the N2 line |
| **PREREG_v4 Instacart W0/N** | EB | trained 2026-09-25 12:49; **analysis output exists** since 23:31 (F4) |
| PREREG_v5 bookmarks | AW | training; analysis runs automatically at the end |
| PREREG_v5 Instacart W | EB | queued last |
| PREREG_v6 (a) Santander LightGBM Wh/W0h | AW | waiting |
| PREREG_v6 (a) four benchmarks Wh/W0h | EB | after (b); sealed by practice (N3) |
| PREREG_v6 (b) Instacart N0 | EB | training since 2026-09-25 23:31 |

Affirmations that nothing sealed was opened:
- C48 through C54: 2026-09-25 00:14 to 06:19 (deviations.md:84-90).
- PREREG_v6 (03:56): "none except the four benchmarks' has been opened" (PREREG_v6_factorial.md:33-35).
- **C56** (2026-09-26 00:34, 2bff950): "Filed before any Santander, bookmarks or Instacart result was opened"
  (deviations.md:91).
- FABLE_BRIEF.md:129 (2026-09-25 22:30).
- handoff_2026-09-26_next_session.md:46-52 (816b81a, 2026-09-26 00:44).
- RECONCILED.md:5-6.
- refutation_claude.md:8-12.
- table3 REPORT.md:31 and adversarial_v1.md:7-11.
- c57_withdrawn/REPORT.txt:4.
- archive_2026-09-26.py:2.

**Conclusion: no record exists of any sealed result having been opened.** The conclusion holds up to 2026-09-26 00:44
UTC. The operational session keeps running after that point, so Fable should ask it to re-affirm at integration.

### 4.3 Exposure of non-sealed material to external agents
On 2026-09-25 two Codex passes received local paths and an evidence bundle: the audit (`codex_prompt.txt`) and a disk
exploration with command execution.
- FABLE_BRIEF.md:139 records that the exploration opened no sealed path (checked from its 42 commands).
- codex_audit.md:128 says the benchmark values were absent from what it received.
- Both passes predate COMMON_RULES.md:20.
- No sealed content was involved. The Codex refutation never ran (HTTP 401).

### 4.4 Near misses, inconsistencies and hazards (for Fable)
- **N1: a timing statement in a registered record.**
  - C54 (3) (deviations.md:90) says the interpretive sentences print "as they have since 2026-09-24 23:55 UTC (before
    any factorial result)".
  - 23:55 UTC comes after the 22:00 UTC opening (P46). The commit at that minute is Track W draft 5, 05f1508
    (2026-09-25 08:55:07 JST = 23:55 UTC).
  - Either the zone should read JST (23:55 JST = 14:55 UTC, the time of C45, S-P P42), or the parenthetical is
    inexact.
  - Recommend adding it to the correction deviation. It is a record defect, not an exposure.
- **N2: the XGBoost selection in the queue lines.**
  - fx_queue_aw.sh:51-52 writes "XGB draws for: <selected configurations>" to `queue_aw.out` and `aw_console.log`.
  - watch_queues.sh:18 echoes every new AW line verbatim to the operational session.
  - PREREG_v4_factorial.md:107-110 frames the selection as validation-only, but the selected cells are part of the
    registered B60/B* result.
  - Decide before Santander XGBoost's full-data fits end (around 09-27/28) whether the operational session may see
    the line. Stage 1 never reads it.
- **N3: a gap in the scope of the seal.**
  - COMMON_RULES.md:19 and the task background seal only the Santander, bookmarks and Instacart results.
  - The PREREG_v6 (a) sqrt(r) results on the four benchmarks are neither named sealed nor opened.
  - Ruling here: sealed until C55 and the correction deviation are registered. Recommend that Fable add them to
    COMMON_RULES.
- **N4: a machine-name error in the pack.** COMMON_RULES.md:8 says 'workstation B ("EB")'. The records say EB =
  workstation A and AW = workstation B (deviations.md:52; RECONCILED.md:16-17; ADDENDUM:23, 27). Fix the pack.
- **N5: an existing sealed log.**
  - `fx_logs/analysis_mulan_bookmarks.log` already exists (name only), probably from the failed first bookmarks start.
  - Nothing records it as opened.
  - It will be overwritten by the real analysis.
- **N6: a gap in the extended sweep.**
  - extended_sweep.py:19, 27-28 skipped `fx_results`, `fx_logs` and "factorial" names, but not
    `fx_display_real_partial`.
  - Its output mentions that folder 0 times (grep count), and the sweep reads only `run_meta.json` and counts file
    extensions.
  - No exposure.
- **N7: this agent's own near miss.**
  - A name-only `find` for generated display files traversed `C:/dev/oss-*` (including `oss-factorial`, a code
    worktree) and `C:/dev/fx-run*`.
  - It pruned `fx_results`, `fx_display_real_partial` and `fx_logs`, and printed only paths under mock folders.
  - No file was opened, and nothing was written in any worktree.
- **N8: conflicting pack rules on hashing.**
  - STAGE1_KICKOFF_GPT.md:86 lists "hash" as METADATA_ONLY.
  - COMMON_RULES.md:13 forbids hash-and-diff.
  - Ruling: Stage 1 hashes no sealed file.
- **N9: the build-inclusion hazard.** d13 includes generated factorial displays automatically if they are present
  (F6). A generation from real outputs into any `shared/figures` would put sealed values into every later build. None
  exists today.

## 5. Trained but unscored: DO NOT SCORE

The assets below come from RECONCILED.md:730-743. They are distinct from the sealed factorial outputs, which are
analysed by their registered scripts only after C55 and the correction deviation.

| id | asset | path | source |
|---|---|---|---|
| U1 | S14 Santander N0 uncapped (two computations) | `SPP/outputs_capsel_extra{,_run2}/unweighted_bfa0` (AW) | RECONCILED.md:106, 734 |
| U2 | S15 N0 at c = 2 on the five 90% draws (two computations) | `SPP/outputs_capsel_extra{,_run2}/unweighted_bfa0_mds2_sub{0-4}` (AW) | :107, 735 |
| U3 | X07 XGBoost "N0" uncapped (its start is the twin's) | `SPP/outputs_capsel_extra_xgb/unweighted_bfa0` (AW) | :119, 736 |
| U4 | X02 clamped XGBoost, 10 arms (superseded) | `SPP/outputs_matched_pair_xgb_clamped/*` (AW) | :114, 737 |
| U5 | S19 machine-A pair, draw 0 (array-hash check only) | `SPP/outputs_capsel_draws_A/{weighted,unweighted}_mds2_sub0` (EB only) | :111, 738; handoff:92 |
| U6 | S10 calibrated same-cap W vs N at c != 2, 40 arms (raw and own-cap already scored) | `SPP/outputs_capsel_draws{,_run2}/*_mds{0.3,0.7,1,5}_sub*` (AW) | :102, 739 |
| U7 | S07 calibrated scores of draws 3-5 | `SPP/outputs_matched_pair/{weighted,unweighted}_sub{3,4,5}` (EB only) | :99, 740 |
| U8 | S17 sqrt(r) retrain, CAN pin (bookkeeping only) | `SPP/outputs_capsel_draws{,_run2}/weighted_sqrt` (AW) | :109, 741 |
| U9 | I05 ladders at T = 400/600; M02 lr 3e-4 test ladder; X01 margins | `IP/outputs_matched_pair/{weighted,unweighted}_t{400,600}`; `*_mlp_prior_lr*`; `SPP/outputs_matched_pair_xgb/*` | :127, 121, 113, 742 |
| U10 | H01 thesis "balanced" arm (no arrays kept; would need retraining) | `SPP/outputs_real_full` etc. | :132, 743 |

- **Only exception:** U1 may be used if it is registered first, by the author's decision (handoff:133; ADDENDUM:103).
  Stage 1 does not score it.
- **Never trained, so nothing to score:** the P06 MULAN `*_mds2` learners (RECONCILED.md:148), and PREREG_v7/E3,
  whose queues exit without a committed plan (RECONCILED.md:35).

## 6. Agent instruction block (paste verbatim into every later agent prompt)

```text
OUTCOME-BLIND BOUNDARY (W0-02, 2026-09-26). Sealed = every PREREG_v4/v5/v6 factorial output except the four PREREG_v4
benchmark results (corel5k, bibtex, corel16k, enron; opened 2026-09-24 22:00 UTC): Santander LightGBM/XGBoost,
bookmarks, Instacart (W0/N, W, N0) and the PREREG_v6 sqrt-weight runs on the four benchmarks.
DENY (never open, list, grep, glob, preview, hash, diff, or infer from):
- C:/dev/capsel_run_2026-09-24/fx_results/** and fx_display_real_partial/** (do not even list them)
- C:/dev/capsel_run_2026-09-24/fx_logs/: *.json, analysis_*.log, *selection*
- G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/factorial/: *.json, analysis_*.log (the opened benchmark
  files too: same folder and name prefix as sealed ones)
- C:/dev/msc-thesis/experiments/**/*factorial* (mulan_factorial, outputs_factorial_*, factorial_logs)
- generated factorial_numbers.tex, tab_factorial_*.tex, fig_factorial_*.pdf, factorial_display.json outside mocks*
- the EB machine; any queue or console line naming selected configurations ("XGB draws for:")
METADATA ONLY (existence, size, mtime, line count; never line content): fx_logs/queue_*.out, fx_logs/*_console.log,
training logs (lgbm_*, xgb_*, v5_bookmarks*), non-result files in eb_results/factorial; fx_results/ and
fx_display_real_partial/ as folder nodes; live worktrees C:/dev/fx-run, fx-run-v5, fx-run-v6 (no git, no write inside).
ALLOW: prereg/ and deviations.md, docs/ (audits, handoffs), tracked repo files on any branch, artifacts/results/canonical
and regpop, draft 13 (C:/dev/oss-d13) and mock PDFs (fills are HYPOTHETICAL), capsel_run panels, briefing, displays,
table3, inventory, v6_check, v7_check, C43-C57 drafts, run1_*.json and root *.console.log (PREREG_v2, R-POP: opened),
Drive ecir27_pdf. Benchmark facts only from allowed text (d13 main.tex:229, supplement_extra.tex:485) or via Fable.
DO NOT SCORE U1-U10 (RECONCILED.md D2), incl. Santander uncapped N0. Run no training, analysis, fill or aggregation.
Never start, stop, edit or re-arm queues, queue scripts or watch_queues.sh: they belong to the operational session.
Send no sealed material, local paths, author names, git history or private reviews to any external service.
Unknown result-bearing file = FORBIDDEN.
INCIDENT: if sealed content reaches you, stop that line of work at once, do not quote or use it, write
C:/dev/capsel_run_2026-09-24/fable_stage1/incidents/<agent>_<UTC timestamp>.md (what, path, when, how much, how),
state it in your report header, and continue only on unrelated work.
```

## 7. Operational separation
- **The operational session.** A separate Claude session watches the queues: it runs `watch_queues.sh` in the
  background and re-arms it after each event (handoff:122). It also handles anomalies (ADDENDUM:19).
- **What Stage 1 agents never touch:**
  - the queues and the queue/resume scripts;
  - `watch_queues.sh`;
  - EB;
  - the `C:/dev/fx-run*` worktrees;
  - any process.
- **What they may do:** read scripts as text (COMMON_RULES.md:30). For run status, they use the handoff or ask Fable,
  never the queue lines.
- **Who opens sealed results.** No one, until C55 and the correction deviation are registered (ADDENDUM:51-54).
- **Training cut-offs:** PREREG_v4 2026-10-01 12:00 JST (PREREG_v4_factorial.md:118); PREREG_v5/v6 2026-10-02 12:00
  JST.

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/ADDENDUM_CLAUDE_2026-09-26.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/STAGE1_KICKOFF_GPT.md:67-118
- C:/dev/odds-shift-slippage/docs/handoff_2026-09-26_next_session.md
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_briefing/FABLE_BRIEF.md
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_inventory/RECONCILED.md:1-185, 716-765 (grep for the rest)
- C:/dev/odds-shift-slippage/prereg/deviations.md:1-91 (C43-C56 rows in full)
- C:/dev/odds-shift-slippage/prereg/PREREG_v6_factorial.md:1-40; PREREG_v5_factorial.md:3-14; PREREG_v4_factorial.md:100-118
- C:/dev/oss-d13/publications/ecir/supplement_extra.tex:600-632 (Table S-P); main.tex:29-31, 226-237 (grep)
- C:/dev/capsel_run_2026-09-24/fx_queue_aw.sh; watch_queues.sh; fx_queue_eb.sh:1-64; fx_queue_eb_v6.sh:36-59; fx_queue_eb_v5.sh:28-35; fx_queue_aw_v6.sh:44-48; fx_resume_eb_2026-09-26.sh:1-30; the output and redirect lines of all other queue and resume scripts (grep)
- C:/dev/capsel_run_2026-09-24/archive_2026-09-26.py; sanitize_archive.py
- C:/dev/odds-shift-slippage/code/factorial_analysis.py:94-108, 1080-1089; the log lines of code/santander_train/train_matched_pair.py, train_matched_pair_xgb.py, code/mulan_factorial.py, code/instacart_train/train_matched_pair.py (grep); scripts/make_factorial_display.py (output names, grep)
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_inventory/{aw_inventory.py, eb_inventory.py, extended_sweep.py:1-60}; mention counts in the inventory markdown files
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_table3/REPORT.md:31; adversarial_v1.md:1-12; docs/audits/2026-09-26_c57_withdrawn/REPORT.txt:1-6; refutation_claude.md:5-12
- C:/dev/capsel_run_2026-09-24/c57_2026-09-26/make_mocks.py:35 and tests/test_factorial_display.py (grep "hybrid")
- git: log of deviations.md; `log --all` since 2026-09-24 21:00 JST (names and subjects); `ls-tree -r ecir27`; `status --ignored`; `worktree list`
- Listings: RUN top level (`ls -la`); `fx_logs/` (names only); `pf/`, `v6_check/`, `v7_check/`, `inventory_2026-09-25/`, `fx_display_mock*/`; C:/dev/oss-d13/publications/ecir/; DRV transfer/ (one level); transfer/eb_results/ (names, one level); EXP (one level)
- Memory folder: one grep ("real_partial|22:00 UTC|..."), no match

## Sources NOT read
- RUN/fx_results/, RUN/fx_display_real_partial/: NOT ACCESSED (forbidden; not listed)
- Contents of every file in RUN/fx_logs/: NOT ACCESSED (names only)
- DRV transfer/eb_results/factorial/: NOT ACCESSED (not listed; names taken from the scripts)
- EXP/mulan_factorial/ and the subfolders of EXP/santander_product_proxy/: NOT ACCESSED
- EB (workstation A): BLOCKED by rule
- DRV transfer/aw_to_eb/ contents: NOT ACCESSED (not needed)
- RUN/C55_draft.md, PREREG_v7_factorial_DRAFT.md, v6_check/report.md, v7_check/report.md: NOT READ (not needed for the boundary)
- RECONCILED.md sections A2 to C, refutation_claude.md, codex_*.md: grep only
- Memory files: grep only

## Forbidden areas
No forbidden area was opened, listed, grepped, hashed or previewed. `fx_results/`, `fx_display_real_partial/` and
`eb_results/factorial/` were not listed. `fx_logs/` was listed with `ls -1` (names only), as the task permits.
- **Near miss N7 (this agent).** A name-only `find` for generated display files (factorial_numbers.tex,
  fig_factorial*, tab_factorial*, factorial_display.json, *_factorial.json) traversed `C:/dev/oss-*` and
  `C:/dev/fx-run*`, with the three sealed RUN folders pruned. It matched only mock folders. Nothing was opened.
- The queue scripts were read as text, to learn output names and redirections. No queue, watcher or process was
  touched.

## Confidence
High for the classes. Every rule rests on a registered record or on the queue scripts' own output names. Medium for
completeness: the future output name of the hand-run Santander LightGBM analysis is not fixed anywhere, and events
after 2026-09-26 00:44 UTC are not in any record.

## Biggest concern
A sealed result already sits beside the opened ones, one glob away. The PREREG_v4 Instacart analysis ended at 23:31 UTC
on 09-25, and its `instacart_factorial.json` and `analysis_instacart.log` were copied to
`G:/.../eb_results/factorial/`. That Drive folder syncs to AW. It is also where an agent would look for "the four
opened benchmark results", whose files share the folder and the `mulan_<ds>_` prefix with the sealed v6 (a) outputs.
A well-meant request such as "read the opened MULAN results" therefore leads straight to exposure. That is why F4 bars
the whole folder, and why benchmark facts must come from allowed text or from Fable.

A second, slower risk is not a Stage 1 matter. The Santander XGBoost selection will appear in `queue_aw.out` and in the
watcher's echo (N2) within one or two days. The author should rule whether the operational session may see it before
it happens.
