#!/bin/bash
# PREREG_v8 on workstation A (EB): the unweighted twin started at the weighted prior (N0) on the four benchmarks, at
# the comparison cells of PREREG_v8 section 2 (W0's registered cell, or cap 2 with W0's trees where W0's cap is below
# 2), then the fixed-cell analyses (one per setting and cell).
# Usage (EB, Git Bash):  bash fx_queue_eb_v8.sh <commit of the PREREG_v8 registration on origin/ecir27>
# Refuses to start unless the registered PREREG_v5 and v6 queues have ended and the plan file is committed.
set -u
COMMIT="$1"
REPO=/c/dev/odds-shift-slippage-dev
WT=/c/dev/fx-run-eb-v8
PY=/c/dev/msc-thesis/.venv/Scripts/python.exe
EX=C:/dev/msc-thesis/experiments
MD=$EX/mulan_factorial/data
MO=$EX/mulan_factorial/outputs
MO8=$EX/mulan_factorial/outputs_v8
RET="/g/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/factorial"
LOGS=$EX/factorial_logs
PLAN=prereg/PREREG_v8_factorial.md
mkdir -p "$LOGS" "$RET"
stamp() { date -u '+%Y-%m-%dT%H:%M:%SZ'; }
say() { echo "$(stamp) $*" | tee -a "$LOGS/queue_eb_v8.out"; cp "$LOGS/queue_eb_v8.out" "$RET/queue_eb_v8.out" 2>/dev/null || true; }
# The comparison cells (PREREG_v8 section 2), "<cap>:<trees>", the B60 cell first, the B* cell second.
cells_of() { case "$1" in corel5k) echo "inf:60 5:600";; bibtex) echo "2:60 2:180";; corel16k) echo "inf:60 2:600";; enron) echo "5:60 2:300";; esac; }

cd "$REPO" && git fetch origin +refs/heads/ecir27:refs/remotes/origin/ecir27 >/dev/null 2>&1
[ -d "$WT" ] || git worktree add --detach C:/dev/fx-run-eb-v8 "$COMMIT" >/dev/null 2>&1
cd "$WT" || { say "no worktree $WT"; exit 1; }
[ "$(git rev-parse HEAD)" = "$(git rev-parse "$COMMIT")" ] || { say "worktree not at $COMMIT"; exit 1; }
[ -z "$(git status --porcelain --untracked-files=no | grep -v 'artifacts/results/factorial_invocations.log')" ] || { say "worktree not clean"; exit 1; }
git log -1 --format=%H -- $PLAN | grep -q . || { say "plan not committed"; exit 1; }
grep -q "EB v5 queue end" "$LOGS/queue_eb_v5.out" 2>/dev/null || { say "the PREREG_v5 queue has not ended; refusing"; exit 1; }
grep -q "EB v6 queue end" "$LOGS/queue_eb_v6.out" 2>/dev/null || { say "the PREREG_v6 queue has not ended; refusing"; exit 1; }
say "EB v8 queue start at $(git rev-parse --short HEAD); lightgbm $($PY -c 'import lightgbm; print(lightgbm.__version__)')"

$PY code/mulan_factorial.py --fetch-only --data-dir $MD > "$LOGS/mulan_v8_fetch.log" 2>&1 || { say "MULAN files do not match their pins (see mulan_v8_fetch.log)"; cp "$LOGS/mulan_v8_fetch.log" "$RET/"; exit 1; }
# PREREG_v4's roots, the full-data twin run_meta and W0's cells at every checkpoint the plan reads must exist before anything is trained
for ds in corel5k bibtex corel16k enron; do
  [ -f "$MO/$ds/fx_n_cinf_full/run_meta.json" ] || { say "PREREG_v4 root of $ds not found under $MO"; exit 1; }
  for cell in $(cells_of $ds); do cap=${cell%%:*}; T=${cell##*:}
    for s in 0 1 2 3 4; do [ -f "$MO/$ds/fx_w0_c${cap}_h$s/T$T/predictions.npz" ] || { say "W0 cell fx_w0_c${cap}_h$s/T$T of $ds not found"; exit 1; }; done
  done
done
say "PREREG_v4 roots and W0 cells verified"

for ds in corel5k bibtex corel16k enron; do
  cfgs=""
  for cell in $(cells_of $ds); do cap=${cell%%:*}; for s in 0 1 2 3 4; do cfgs="$cfgs,fx_n0_c${cap}_h$s"; done; done
  cfgs=$(echo "${cfgs#,}" | tr ',' '\n' | awk '!seen[$0]++' | paste -sd, -)
  say "MULAN $ds N0 training start (${cfgs//,/ })"
  $PY code/mulan_factorial.py --datasets $ds --data-dir $MD --out-root $MO8 --configs "$cfgs" --machine-code A --n-jobs 14 --plan $PLAN >> "$LOGS/mulan_v8.log" 2>&1
  say "MULAN $ds N0 training end rc=$?"
  i=0
  for cell in $(cells_of $ds); do
    cap=${cell%%:*}; T=${cell##*:}; i=$((i+1)); tag=$([ $i = 1 ] && echo b60 || echo bstar)
    $PY code/factorial_analysis.py --setting mulan_${ds}_n0_${tag} --arrays $MO/$ds --fixed "w0=fx_w0_c${cap}_{draw},n=$MO8/$ds/fx_n0_c${cap}_{draw}" --fixed-checkpoint $T --prior-meta $MO/$ds/fx_n_cinf_full/run_meta.json --eps-rare 0.02 --machine-code A --plan $PLAN --out "$LOGS/mulan_${ds}_n0_${tag}_factorial.json" > "$LOGS/analysis_mulan_${ds}_n0_${tag}.log" 2>&1
    say "MULAN $ds N0 $tag (cap $cap, T$T) analysis end rc=$?"
    cp "$LOGS/mulan_${ds}_n0_${tag}_factorial.json" "$LOGS/analysis_mulan_${ds}_n0_${tag}.log" "$RET/" 2>/dev/null || true
  done
done

(cd $EX && tar -czf "$LOGS/eb_run_meta_v8.tgz" $(cd $EX && find mulan_factorial/outputs_v8 -name run_meta.json 2>/dev/null))
cp "$LOGS/eb_run_meta_v8.tgz" "$LOGS/mulan_v8.log" "$RET/" 2>/dev/null || true
cp "$WT/artifacts/results/factorial_invocations.log" "$RET/factorial_invocations_eb_v8.log" 2>/dev/null || true
say "EB v8 queue end"
