#!/bin/bash
# Registered PREREG_v4 analysis of the Santander LightGBM setting (training done 2026-09-26 04:16 UTC), run from the
# v4 worktree at the plan's commit with the queue's own arguments. Started by the Stage 2 session on 2026-09-26 night
# under the author's night protocol; output is sealed until opening 1 (C60). Deterministic (seed 42).
set -o pipefail
E=C:/dev/msc-thesis/experiments/santander_product_proxy
OUT_L=$E/outputs_factorial_lgbm
CID=$E/customer_ids/customer_ids_te.npz
CK_L=60,120,180,240,300,360,420,480,540,600
LOGS=/c/dev/capsel_run_2026-09-24/fx_logs
PY=/c/dev/odds-shift-slippage/.venv/Scripts/python.exe
M=$LOGS/queue_aw_analysis.out
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }
cd /c/dev/fx-run || { echo "$(stamp) no worktree" >> $M; exit 1; }
[ "$(git rev-parse --short HEAD)" = "6d97d80" ] || { echo "$(stamp) worktree not at 6d97d80" >> $M; exit 1; }
n=$(ls -d $OUT_L/fx_*_full $OUT_L/fx_*_h? 2>/dev/null | wc -l)
echo "$(stamp) santander_lgbm analysis start ($n configuration folders present)" >> $M
"$PY" code/factorial_analysis.py --setting santander_lgbm --arrays $OUT_L --customer-ids $CID --checkpoints $CK_L --eps-rare 0.02 --machine-code B --out $LOGS/santander_lgbm_factorial.json > $LOGS/analysis_santander_lgbm.log 2>&1
rc=$?
echo "$(stamp) santander_lgbm analysis end rc=$rc" >> $M
