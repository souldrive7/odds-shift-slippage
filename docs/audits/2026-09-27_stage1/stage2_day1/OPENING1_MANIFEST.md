# Opening 1 manifest (prepared 2026-09-26 night; paths read from the queue scripts, no output opened)

## Where the analysis outputs are (sealed until the go)
- Workstation B (AW): `LOGS = C:/dev/capsel_run_2026-09-24/fx_logs/` holds the analysis JSONs written by the queues: `mulan_bookmarks_factorial.json` (PREREG_v5 (a)), the Santander LightGBM v4 analysis JSON, `santander_xgb_selection.json` (selection only; its `configs_for_draws` is the D-6 metadata: opening it reveals the selection, so it stays closed until opening 2), later `santander_xgb_factorial.json` and `santander_lgbm_mild_factorial.json` (v6). `analysis_*.log` beside them.
- Workstation A (EB): `LOGS = C:/dev/msc-thesis/experiments/factorial_logs/` on EB, copied by the queue to the Drive `transfer/eb_results/factorial/`: `instacart_factorial.json` (PREREG_v4, opened 09-26 08:31 local by the queue; sealed for this session), `instacart_n0_factorial.json` (PREREG_v6 (b)), `instacart_w_factorial.json` (PREREG_v5 (b)), `mulan_{corel5k,bibtex,corel16k,enron}_factorial.json` (PREREG_v4, opened 2026-09-24 22:00 UTC), `mulan_{ds}_mild_factorial.json` (PREREG_v6 (a)).

## Arrays (predictions.npz per cell) for the diagnostics
- AW: `E = C:/dev/msc-thesis/experiments/santander_product_proxy`; v4 LightGBM `E/outputs_factorial_lgbm`; v4 XGBoost `E/outputs_factorial_xgb`; v6 LightGBM `E/outputs_factorial_lgbm_v6` (twin root = the v4 LightGBM root); customer ids `E/customer_ids/customer_ids_te.npz`; checkpoints LightGBM 60..600 by 60, XGBoost 60..300 by 60.
- EB: `EX = C:/dev/msc-thesis/experiments`; Instacart `EX/instacart_product/outputs_factorial` (flat layout; fixed cells w0=fx_w0_cinf_{draw}, n=fx_n_cinf_{draw}, w=fx_w_cinf_{draw}, n0=fx_n0_cinf_{draw}; prior meta `EX/instacart_product/outputs_matched_pair/unweighted/run_meta.json`); MULAN v4 `EX/mulan_factorial/outputs/<ds>`, v6 `EX/mulan_factorial/outputs_v6/<ds>` (twin root = v4). These arrays are on EB only: the C55 (6) slippage diagnostic and the C46 (6) AUC diagnostic for Instacart and the benchmarks must run ON EB (checkout of branch stage2-code from dev; venv `C:/dev/msc-thesis/.venv`), or the needed cells must be transferred. The margin-sensitivity table (C55 (7)) needs only the analysis JSONs and runs on AW.

## Order of opening 1 (each file: UTC time and sha256 recorded before it is read)
1. Santander LightGBM v4 (AW LOGS)
2. Instacart W0 vs twin, PREREG_v4 (Drive: instacart_factorial.json)
3. Instacart N0, PREREG_v6 (b) (Drive: instacart_n0_factorial.json)
4. The four benchmarks with the milder weight, PREREG_v6 (a) (Drive: mulan_*_mild_factorial.json)
5. Instacart W, PREREG_v5 (b) (Drive: instacart_w_factorial.json)
6. bookmarks, PREREG_v5 (a) (AW LOGS: mulan_bookmarks_factorial.json), if its analysis end has been reached
Copies go to `C:/dev/capsel_run_2026-09-24/fx_open_2026-09-27/` (a new folder outside the sealed trees; the four opened v4 benchmark files are copied there too for the display).

## Commands after the opening (worktree C:/dev/oss-stage2; run each numeric step twice)
```
PY=/c/dev/odds-shift-slippage/.venv/Scripts/python.exe
FX=/c/dev/capsel_run_2026-09-24/fx_open_2026-09-27
E=C:/dev/msc-thesis/experiments/santander_product_proxy
# display and fills (Table 2 needs label counts: --prior-meta per setting with the twin's full-fit run_meta.json)
$PY scripts/make_factorial_display.py --in $FX --out publications/shared/figures --file instacart_w=$FX/instacart_w_factorial.json \
   --prior-meta santander_lgbm=$E/outputs_factorial_lgbm/fx_n_cinf_full/run_meta.json [--prior-meta <setting>=<run_meta.json> ...]
# C55 (7) margin table (AW)
$PY scripts/make_margin_sensitivity_table.py --in $FX/*_factorial.json --prereg-v2 artifacts/results/canonical/santander_lgbm_capsel_draws.json artifacts/results/canonical/santander_xgb_capsel_draws.json artifacts/results/canonical/instacart_capsel_draws.json --out-dir $FX/margin_sensitivity
# C55 (6) slippage diagnostic, Santander LightGBM (AW)
$PY code/factorial_slippage_diagnostic.py --analysis $FX/<santander_lgbm analysis>.json --arrays $E/outputs_factorial_lgbm --prior-meta $E/outputs_factorial_lgbm/fx_n_cinf_full/run_meta.json --setting santander_lgbm --arms w,w0 --out $FX/santander_lgbm_slippage_c55_6.json
# C46 (6) AUC, Santander LightGBM (AW); released pair paths as code/datasets.py locates them
$PY code/factorial_auc_diagnostic.py --analysis $FX/<santander_lgbm analysis>.json --arrays $E/outputs_factorial_lgbm --prior-meta $E/outputs_factorial_lgbm/fx_n_cinf_full/run_meta.json --out $FX/auc/santander_lgbm_auc.json
# EB (Instacart, benchmarks): the same two diagnostics with EX roots, run on EB; results back via the Drive
# build, gates, claims, page
ALLOW_PLACEHOLDER=1 bash publications/ecir/make_ecir.sh   # placeholders remain for Santander XGBoost v4 and v6 until openings 2 and 3
$PY scripts/check_build_gates.py --ecir-dir publications/ecir --allow-placeholder; $PY scripts/check_claims.py
```
The prior-meta hash must equal `inputs.prior_meta.sha256` of each analysis JSON (the display refuses otherwise); if an analysis was given another prior meta, pass that file.

## Records
C60 row (template stage2_day1/C60_template.md) filed before the first file is read; S-P rows for the opening (P58...); the session ledger (file, time, sha256); commits on ecir27 (records) and stage2 (fills, generated tables), push after approval.

## Addendum (2026-09-26 12:23 UTC)
The AW v4 queue trains only; it runs no Santander analysis. The registered Santander LightGBM v4 analysis was therefore started by this session from the v4 worktree /c/dev/fx-run (6d97d80) with the queue's arguments (`analysis_santander_lgbm_v4.sh`, below-normal priority); its output `fx_logs/santander_lgbm_factorial.json` and `analysis_santander_lgbm.log` stay sealed until C60; the milestone file is `fx_logs/queue_aw_analysis.out`. The same must be done for Santander XGBoost v4 after "XGB draws end" (opening 2) and for the v6 setting the v6 queue analyses itself. Scripts for the night: `open1.py` (check / open: ledger, copies, C60 from the template, commit), `run_after_open1.sh` (display, margin table, Santander diagnostics, build, gates), `EB_DIAGNOSTICS_AFTER_OPENING1.md` (for the EB session).
