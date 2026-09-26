# Morning of 2026-09-27: opening 1 (procedure for the Stage 2 session, new or continued)

Read first: docs/handoff_2026-09-26_stage2.md sections 5-9 (rulings, outcomes, shortened schedule) and the memory file ecir27-stage2-2026-09-26. Worktrees: C:/dev/odds-shift-slippage = ecir27 (records, 4b298cc pushed); C:/dev/oss-stage2 = stage2 (manuscript, 3521b7f pushed); C:/dev/oss-stage2-code = stage2-code (38f894d, merged into stage2). Python: the repo's .venv; LaTeX: the MiKTeX bin folder under the user's local AppData (absolute path; see the toolchain memory). Never write a LaTeX line with sed or a bash heredoc (backslashes are mangled); use Python or the Edit tool.

## 0. Boundary until the author's go
Sealed and unopened: fx_results/, fx_logs/*.json and analysis_*.log, fx_display_real_partial/, the Drive folder transfer/eb_results/factorial/ in full, msc-thesis/experiments/*factorial*. queue_aw.out will carry the XGBoost selection line (METADATA by D-6; if seen, record the time; avoid reading queue_aw.out until opening 2). Queue progress lines of EB come only from the operational session or the author.

## 1. Signals to wait for
1. The operational session (or the author) pastes EB's milestone lines: "Instacart W ... analysis end" (PREREG_v5 (b)) and "EB v5 queue end" from queue_eb_v5.out / queue_eb_v6.out (progress lines only; no values).
2. AW status by milestone lines only (grep -v the selection line): v4 LightGBM done (13:16 on 09-26); XGBoost v4 full then draws; bookmarks v5; v6 waiting. Opening 1 does not need AW's XGBoost or bookmarks.

## 2. The author's go for opening 1
Group 1 = Santander LightGBM (PREREG_v4), Instacart W0 vs twin (PREREG_v4), Instacart N0 (PREREG_v6 (b)), the four benchmarks with the milder weight (PREREG_v6 (a)), Instacart W (PREREG_v5 (b)). Ask with a ▶ お願い block; record the go time (UTC).

## 3. C60 before any file is opened
Fill docs/audits/2026-09-27_stage1/stage2_day1/C60_template.md: the go time, the planned order and the file list of group 1 (names from the operational session; do not list the sealed folders' contents yourself), items (6) (k) placement, (7) C58 (10) correction, (8) abstract rule (A). File it as a row appended to prereg/deviations.md with a finalize script copied from stage2_day1/finalize_c59.sh (asserts: "| C60 |" absent, "| C59 |" present, no "JST"), regenerate SHA256SUMS.txt, commit on ecir27, push after approval. C60's opening times for groups 2 and 3 are added later by C61/C62 (or C60 says "opening 1 only").

## 4. Opening 1, in the fixed order
For each file: record the UTC time and `sha256sum` BEFORE reading it, in the session ledger; copy the analysis JSONs the scripts need into a working folder under capsel_run_2026-09-24/fx_open_2026-09-27/ (EB files arrive via the Drive transfer folder; verify their SHA-256 against the operational session's report). Order: Santander LightGBM v4 -> Instacart v4 -> Instacart N0 v6 (b) -> the four benchmarks v6 (a) -> Instacart W v5.

## 5. Scripts (worktree C:/dev/oss-stage2; every command twice on numeric steps, gate flakiness)
- Display and fills: `python scripts/make_factorial_display.py --in <folder with the opened *_factorial.json> --out publications/shared/figures --file instacart_w=<instacart_w_factorial.json> --prior-meta <setting>=<run_meta.json> ...` (the numeric Table 2 needs label counts: pass `--prior-meta` per setting with the twin's full-fit run_meta.json, or the analysis's own prior meta; the display refuses a mismatched hash). Default `--k-placement comparison`. Outputs: factorial_numbers.tex, factorial_display.json, tab_factorial_table2_body.tex, tab_factorial_secondary_categories_supp.tex, the S8 sentences.
- C55 (6): `python code/factorial_slippage_diagnostic.py --analysis <FX>/<setting>_factorial.json --arrays <R> --prior-meta <R>/fx_n_cinf_full/run_meta.json --setting <setting> --arms w,w0 --out <OUT>/<setting>_slippage_c55_6.json` (mild: `--arms wh,w0h --twin-arrays <R4>`; Instacart: `--flat-layout`); then `python scripts/make_slippage_diagnostic_table.py --in <OUT>/*_slippage_c55_6.json --out publications/shared/figures/tab_slippage_c55_6_body.tex`.
- C55 (7): `python scripts/make_margin_sensitivity_table.py --in <FX>/*_factorial.json --prereg-v2 artifacts/results/canonical/santander_lgbm_capsel_draws.json artifacts/results/canonical/santander_xgb_capsel_draws.json artifacts/results/canonical/instacart_capsel_draws.json --out-dir <OUT>/margin_sensitivity`.
- C46 (6): `python code/factorial_auc_diagnostic.py --analysis <FX>/<setting>_factorial.json --arrays <R> --prior-meta <R>/fx_n_cinf_full/run_meta.json [--released-weighted <canon>/weighted_mds2 --released-twin <canon>/unweighted_mds2] --out <OUT>/auc/<setting>_auc.json`; then `--tex-from <OUT>/auc/*_auc.json --tex <OUT>/auc/tab_auc_diagnostic_supp.tex`.
- The arrays roots <R>, <R4>, <FX> are the ones the queues used (the operational session's scripts name them); the diagnostic refuses a wrong root by hash.
- Build: publications/ecir/make_ecir.sh (ALLOW_PLACEHOLDER=1 while group 2/3 slots are pending); gates: `python scripts/check_build_gates.py --ecir-dir publications/ecir --allow-placeholder`; `python scripts/check_claims.py`. Set `\HVariantNumber` to the variant the printed registered forms select (the mapping note is TODO-H); record the choice.
- Measure the page (PyMuPDF line count as in hprime_pass2_report.md); if over page 12, apply the pass-2 levers list in stage2_day1/hprime_pass2_report.md (free text only).

## 6. Records after opening 1
- Session ledger: file, time, SHA-256, who opened. S-P rows for the opening (P58: "results of PREREG_v4 Santander LightGBM, Instacart ... opened", one row per opening as P46's form) in supplement_extra.tex; the registered files' hashes unchanged.
- Commit stage2 (fills are generated files: check .gitignore; the figures folder tracks generated tables) and ecir27 (C60, ledger, S-P rows); push after approval.
- Update the handoff and the memory file; note anything seen out of order (e.g. the XGBoost selection line).

## 7. Then
Sections finished against the real fills (free text only); the Discussion variant fixed; Table 1 filled from opened data; the supplement's S8 list checked by the D2 gate; prepare opening 2 (Santander XGBoost v4, bookmarks v5) for when their analysis end is reported.
