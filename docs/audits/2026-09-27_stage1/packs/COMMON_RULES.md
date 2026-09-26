# Common rules for every Stage 1 agent (read first, obey throughout)

Stage 1 of the ECIR 2027 paper redesign. Integrator: Fable 5.1. You are one specialist agent. You write ONE report into your own folder and nothing else.

## 1. Where you may write
- Only inside `C:/dev/capsel_run_2026-09-24/fable_stage1/agents/<your folder>/`. Create it if absent.
- Never edit, create or delete anything else: no manuscript, no prereg/, no scripts, no baseline, no experiment asset, no git command that writes (no add/commit/stash/checkout/reset/branch/worktree). `git status`, `git log`, `git show <path>`, `git ls-tree`, `git branch --list`, `git tag`, `git worktree list` are fine.
- Do not touch experiment queues, queue scripts, watchers, or workstation A ("EB"; AW is workstation B). Do not start or stop any process.

## 2. Outcome blindness (hard boundary)
The authoritative table is `C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_02_boundary/BOUNDARY.md` (read its instruction block).
Classify every source you touch as CONTENT_ALLOWED, METADATA_ONLY or FORBIDDEN. Unknown result-bearing files are FORBIDDEN.

FORBIDDEN (never open, list contents of, grep, preview, hash-and-diff, or infer results from):
- `C:/dev/capsel_run_2026-09-24/fx_results/` (entire tree)
- `C:/dev/capsel_run_2026-09-24/fx_logs/` : every `*.json` and every `analysis_*.log`
- `C:/dev/capsel_run_2026-09-24/fx_display_real_partial/` (entire tree)
- `G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/factorial/` : every `*.json` and `analysis_*.log`
- `C:/dev/msc-thesis/experiments/**` : every folder whose name contains `factorial`
- any file that prints Santander, bookmarks or Instacart results of PREREG_v4, v5 or v6, and the PREREG_v6 (a) sqrt-weight runs on the four benchmarks (all sealed); the only opened factorial results are the four PREREG_v4 MULAN benchmarks (corel5k, bibtex, corel16k, enron), opened 2026-09-24 22:00 UTC, and their facts are taken only from the d13 text, never from result files
- the Drive folder `G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/factorial/` is FORBIDDEN in full (opened and sealed files share name prefixes there)
- `queue_*.out` files live in `fx_logs/`: their progress lines are METADATA_ONLY, but any line naming selected configurations or values is FORBIDDEN
- never send sealed material, local paths, author names, git history or private review records to any external service

METADATA_ONLY (existence, path, size, mtime, line count, schema/field names WITHOUT values):
- `queue_*.out` progress lines; `run_meta.json` presence and time; training-log times and line counts; sealed folders' existence and mtime.

CONTENT_ALLOWED: everything else named in your task, including draft 13 source/PDF/mocks, prereg/PREREG_v1-v6 and deviations.md, C43-C57 drafts, docs/audits/*, docs/handoff_*, panel/abstract/displays/table3/briefing folders, the OPENED results (PREREG_v2 runs in capsel_run root such as `run1_*.json`, and the four PREREG_v4 MULAN benchmark results corel5k/bibtex/corel16k/enron), publications/, tex/bibliography, Drive ecir27_pdf and paper_pdfs, the public web.

If you expose sealed content by accident: STOP that line of work immediately, write `C:/dev/capsel_run_2026-09-24/fable_stage1/incidents/<your folder>_<timestamp>.md` with what, when, how much, then finish your report without using the exposed content and say so in the report header.

## 3. Reading discipline
- Do not run training, analysis, aggregation, fill scripts, or comparisons. Reading scripts is fine; running them is not (except pure listing commands like ls/git log/sha256sum on ALLOWED files).
- Draft 13: source in `C:/dev/oss-d13/publications/ecir/` (main.tex, fx_text.tex, supplement.tex, supplement_extra.tex, main.pdf, supplement.pdf). Mock PDFs with HYPOTHETICAL fills: `C:/dev/capsel_run_2026-09-24/d13_2026-09-25/main_v6same.pdf` and `main_v6diff.pdf`. Fills in mocks are placeholders, not results.
- Sentence-level bilingual guide (47 units, 211 sentences, ECIR scores): `C:/dev/capsel_run_2026-09-24/briefing_2026-09-26/units_1.json .. units_4.json`, `overview.json`, `figures.json`.
- Existing work you must verify and reuse, not redo: `C:/dev/odds-shift-slippage/docs/audits/2026-09-26_inventory/` (all past experiments; RECONCILED.md, refutation_claude.md), `.../2026-09-26_table3/` (Table 3 prototypes), `.../2026-09-26_briefing/FABLE_BRIEF.md`, `C:/dev/capsel_run_2026-09-24/displays_2026-09-25/ecir_display_survey.md`, `C:/dev/capsel_run_2026-09-24/panel_2026-09-25/rubric.md`, `C:/dev/capsel_run_2026-09-24/panel3_2026-09-25/` (reverse outlines), `C:/dev/capsel_run_2026-09-24/v6_check/report.md`, `v7_check/report.md`.
- Registrations: `C:/dev/odds-shift-slippage/prereg/` (PREREG_v1.md, PREREG_v2_capsel.md, PREREG_v3_rpop.md + ADDENDUM, PREREG_v4/v5/v6_factorial.md, deviations.md with C1-C54 and C56). Unregistered drafts: `C:/dev/capsel_run_2026-09-24/C55_draft.md`, `C57_draft.md` (withdrawn), `PREREG_v7_factorial_DRAFT.md` (withdrawn, never to be registered).

## 4. Fixed terminology (use exactly these)
matched twin; promised shift (log w_j); shifted twin; realized shift; class-weight slippage (score-level difference, never a metric difference); ranking consequence; same-start twin (N0, only where it exists); matched-twin audit. Never write "odds-shift" (anonymity leak). Never phrase the start rule causally ("causes", "decides", "explains"); it is a boundary condition. Never call a single run a replication; never call within-margin "equivalence"; never call registered "outcome-blind".

## 5. Evidence tiers (use these four)
T1 registered primary; T2 registered secondary or control with its registered scope stated; T3 dated but unregistered, single full-data run or descriptive; T4 exploratory.

## 6. Report format (mandatory tail of every report)
End your report with these sections:
- `## Sources read` (paths or URLs, one per line)
- `## Sources NOT read` (what you deliberately skipped or could not access, with BLOCKED/NOT ACCESSED)
- `## Forbidden areas` (confirm you did not open any; list any near-miss)
- `## Confidence` (low/medium/high, one line why)
- `## Biggest concern` (one paragraph)
Write in English. Be concrete: cite file and line (`path:line`) or page for every claim about the draft or the registrations.
