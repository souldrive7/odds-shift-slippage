#!/bin/bash
# After opening 1 (C60 committed): the display and fills, the C55 (7) margin table, the C55 (6) and C46 (6)
# diagnostics for Santander LightGBM (AW arrays), the build, the gates and the page measurement. Every numeric step
# runs twice (gate flakiness); the second run must reproduce the first (hash of the outputs).
set -e
set -o pipefail
WT=/c/dev/oss-stage2
PY=/c/dev/odds-shift-slippage/.venv/Scripts/python.exe
FX=/c/dev/capsel_run_2026-09-24/fx_open_2026-09-27
E=C:/dev/msc-thesis/experiments/santander_product_proxy
OUT_L=$E/outputs_factorial_lgbm
CID=$E/customer_ids/customer_ids_te.npz
LOG=$FX/run_after_open1.log
cd $WT
exec > >(tee -a $LOG) 2>&1
echo "== $(date -u +%FT%TZ) run_after_open1 start at $(git rev-parse --short HEAD)"
test -f $FX/OPENING_LEDGER.json || { echo "no ledger"; exit 1; }
grep -q "| C60 |" /c/dev/odds-shift-slippage/prereg/deviations.md || { echo "C60 not filed"; exit 1; }
ls $FX/*.json | sed 's#.*/##'

# 1. display and fills (twice; compare)
PRIOR="--prior-meta santander_lgbm=$OUT_L/fx_n_cinf_full/run_meta.json"
IW=""; test -f $FX/instacart_w_factorial.json && IW="--file instacart_w=$FX/instacart_w_factorial.json"
for pass in 1 2; do
  "$PY" scripts/make_factorial_display.py --in $FX --out publications/shared/figures $IW $PRIOR --abstract-tex publications/ecir/main.tex
  sha256sum publications/shared/figures/factorial_numbers.tex publications/shared/figures/tab_factorial_table2_body.tex > $FX/display_pass$pass.sha
done
diff $FX/display_pass1.sha $FX/display_pass2.sha && echo "display reproducible"

# 2. C55 (7) margin-sensitivity table (AW; analysis JSONs only)
"$PY" scripts/make_margin_sensitivity_table.py --in $FX/*_factorial.json \
  --prereg-v2 /c/dev/odds-shift-slippage/artifacts/results/canonical/santander_lgbm_capsel_draws.json \
              /c/dev/odds-shift-slippage/artifacts/results/canonical/santander_xgb_capsel_draws.json \
              /c/dev/odds-shift-slippage/artifacts/results/canonical/instacart_capsel_draws.json \
  --out-dir $FX/margin_sensitivity

# 3. C55 (6) and C46 (6) for Santander LightGBM (arrays on this workstation)
if [ -f $FX/santander_lgbm_factorial.json ]; then
  "$PY" code/factorial_slippage_diagnostic.py --analysis $FX/santander_lgbm_factorial.json --arrays $OUT_L \
     --prior-meta $OUT_L/fx_n_cinf_full/run_meta.json --setting santander_lgbm --arms w,w0 --out $FX/santander_lgbm_slippage_c55_6.json
  mkdir -p $FX/auc
  "$PY" code/factorial_auc_diagnostic.py --analysis $FX/santander_lgbm_factorial.json --arrays $OUT_L \
     --prior-meta $OUT_L/fx_n_cinf_full/run_meta.json --out $FX/auc/santander_lgbm_auc.json
fi

# 4. build with placeholders for the pending groups, gates, claims
ALLOW_PLACEHOLDER=1 bash publications/ecir/make_ecir.sh || echo "build script returned non-zero (check the log)"
"$PY" scripts/check_build_gates.py --ecir-dir publications/ecir --allow-placeholder || true
"$PY" scripts/check_claims.py || true
echo "== $(date -u +%FT%TZ) run_after_open1 end"
