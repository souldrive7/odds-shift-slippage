# For the EB operational session, after opening 1 is recorded (C60 filed): run the two array-level diagnostics on EB

The C55 (6) slippage diagnostic and the C46 (6) AUC diagnostic read the per-cell `predictions.npz`, which for Instacart and the MULAN benchmarks exist only on workstation A (EB). Run them there from a checkout of branch `stage2-code` at 38f894d or later (the code is synthetic-tested; it refuses a wrong arrays root by hash). Nothing here trains anything.

```bash
# EB, Git Bash. One-time: a worktree of the code branch.
cd /c/dev/odds-shift-slippage-dev 2>/dev/null || cd /c/dev/odds-shift-slippage
git fetch dev && git worktree add -q /c/dev/oss-stage2-code-eb dev/stage2-code && cd /c/dev/oss-stage2-code-eb
PY=/c/dev/msc-thesis/.venv/Scripts/python.exe
EX=C:/dev/msc-thesis/experiments
LOGS=$EX/factorial_logs
OUT=$EX/factorial_diagnostics_2026-09-27; mkdir -p $OUT/auc
I=$EX/instacart_product
# Instacart (fixed cells, flat layout): W0 vs twin (v4), W vs twin (v5 (b)), W0 vs N0 (v6 (b))
"$PY" code/factorial_slippage_diagnostic.py --analysis $LOGS/instacart_factorial.json --arrays $I/outputs_factorial --prior-meta $I/outputs_matched_pair/unweighted/run_meta.json --setting instacart --arms w0 --flat-layout --out $OUT/instacart_slippage_c55_6.json
"$PY" code/factorial_slippage_diagnostic.py --analysis $LOGS/instacart_w_factorial.json --arrays $I/outputs_factorial --prior-meta $I/outputs_matched_pair/unweighted/run_meta.json --setting instacart_w --arms w --flat-layout --out $OUT/instacart_w_slippage_c55_6.json
"$PY" code/factorial_slippage_diagnostic.py --analysis $LOGS/instacart_n0_factorial.json --arrays $I/outputs_factorial --prior-meta $I/outputs_matched_pair/unweighted/run_meta.json --setting instacart_n0 --arms w0 --flat-layout --out $OUT/instacart_n0_slippage_c55_6.json
# the four benchmarks: v4 (w, w0) and v6 (a) (wh, w0h with the v4 twin root)
for ds in corel5k bibtex corel16k enron; do
  "$PY" code/factorial_slippage_diagnostic.py --analysis $LOGS/mulan_${ds}_factorial.json --arrays $EX/mulan_factorial/outputs/$ds --prior-meta $EX/mulan_factorial/outputs/$ds/fx_n_cinf_full/run_meta.json --setting mulan_$ds --arms w,w0 --out $OUT/mulan_${ds}_slippage_c55_6.json
  "$PY" code/factorial_slippage_diagnostic.py --analysis $LOGS/mulan_${ds}_mild_factorial.json --arrays $EX/mulan_factorial/outputs_v6/$ds --twin-arrays $EX/mulan_factorial/outputs/$ds --prior-meta $EX/mulan_factorial/outputs/$ds/fx_n_cinf_full/run_meta.json --setting mulan_${ds}_mild --arms wh,w0h --out $OUT/mulan_${ds}_mild_slippage_c55_6.json
  "$PY" code/factorial_auc_diagnostic.py --analysis $LOGS/mulan_${ds}_factorial.json --arrays $EX/mulan_factorial/outputs/$ds --prior-meta $EX/mulan_factorial/outputs/$ds/fx_n_cinf_full/run_meta.json --out $OUT/auc/mulan_${ds}_auc.json
done
# copy everything back for AW
cp -r $OUT "/g/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/factorial_diagnostics_2026-09-27"
echo "EB diagnostics done $(date -u +%FT%TZ)"
```
If a call refuses (missing selection, hash mismatch, wrong prior meta), report the message verbatim; do not edit the code or the inputs. The prior-meta file must be the one the analysis was given (the analysis JSON's `inputs.prior_meta`); for the benchmarks that may be a different run_meta than the twin's full fit: use the path the analysis JSON names.
