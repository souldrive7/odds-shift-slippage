#!/bin/bash
# Workstation A (EB), 2026-09-26, after fx_resume3_eb_2026-09-26.sh.
# Once PREREG_v6 has ended on this workstation ("EB v6 queue end": Instacart N0, then the four benchmarks with the
# milder weight), run PREREG_v5 (b), Instacart W, exactly as in fx_queue_eb_v5.sh lines 28-35, from the v5 worktree
# and commit. Then stop.
# The author cancelled Instacart W earlier on 2026-09-26 and withdrew the cancellation the same morning, before it
# could start: without W, Instacart cannot meet the registered condition of C46 (4)'s start sentence (C51 (2)). The
# order, v6 (b), v6 (a), then v5 (b), is recorded in deviation C56.
# Runs from a LOCAL copy: bash reads a script while it runs, and a copy on the drive failed once. Never opens a result.
# usage (EB PowerShell, detached so that closing a terminal cannot end it): copy this file to C:\dev\, then
#   Start-Process -FilePath "C:\Program Files\Git\bin\bash.exe" -ArgumentList "/c/dev/fx_resume4_eb_2026-09-26.sh" -WindowStyle Hidden
# Its console output goes to /c/dev/fx_resume4_eb.console.log.
exec >> /c/dev/fx_resume4_eb.console.log 2>&1
set -u
PY=/c/dev/msc-thesis/.venv/Scripts/python.exe
EX=C:/dev/msc-thesis/experiments
I=$EX/instacart_product
IO=$I/outputs_factorial
RET="/g/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/factorial"
LOGS=$EX/factorial_logs
WT5=/c/dev/fx-run-eb-v5
C5=0b262296cbba8a56f8287101430819d9367b6bde
stamp() { date -u '+%Y-%m-%dT%H:%M:%SZ'; }
say5() { echo "$(stamp) $*" | tee -a "$LOGS/queue_eb_v5.out"; cp "$LOGS/queue_eb_v5.out" "$RET/queue_eb_v5.out" 2>/dev/null || true; }
fail() { echo "$(stamp) REFUSED: $*"; exit 1; }
count_bash() {  # count_bash <pattern>: bash processes whose command line matches
  powershell.exe -NoProfile -Command "(Get-CimInstance Win32_Process -Filter \"Name='bash.exe'\" | Where-Object { \$_.CommandLine -match '$1' } | Measure-Object).Count" | tr -d '\r'
}

# 0. checks
case "$(realpath "$0")" in /g/*|G:*) fail "run a local copy of this script, not the one on the drive";; esac
[ "$(count_bash fx_queue_eb)" = "0" ] || fail "an old fx_queue_eb bash process is alive"
[ "$(count_bash fx_resume2_eb)" = "0" ] || fail "fx_resume2_eb_2026-09-26.sh is alive"
cd "$WT5" || fail "no worktree $WT5"
[ "$(git rev-parse HEAD)" = "$C5" ] || fail "$WT5 not at $C5"
[ -z "$(git status --porcelain --untracked-files=no | grep -v 'artifacts/results/factorial_invocations.log')" ] || fail "$WT5 not clean"
git log -1 --format=%H -- prereg/PREREG_v5_factorial.md | grep -q . || fail "PREREG_v5 not committed in $WT5"
grep -q "EB v5 queue end" "$LOGS/queue_eb_v5.out" 2>/dev/null && fail "PREREG_v5's queue already ended"
echo "$(stamp) waiting for 'EB v6 queue end'"
until grep -q "EB v6 queue end" "$LOGS/queue_eb_v6.out" 2>/dev/null; do sleep 300; done

# PREREG_v5 (b), Instacart W (fx_queue_eb_v5.sh lines 28-35), from the v5 worktree
cd "$WT5"
PLAN=prereg/PREREG_v5_factorial.md
say5 "Instacart W training start (after PREREG_v6 on this workstation; order recorded in C56)"
IC=""; for s in 0 1 2 3 4; do IC="$IC,fx_w_cinf_h$s"; done
$PY code/instacart_train/train_matched_pair.py --processed-dir $I/data/processed --output-dir $IO --configs "${IC#,}" --n-jobs 8 --num-threads 1 --plan $PLAN --machine-code A --log "$LOGS/instacart_v5.log"
say5 "Instacart W training end rc=$?"
$PY code/factorial_analysis.py --setting instacart_w --arrays $IO --flat-layout --fixed "w=fx_w_cinf_{draw},n=fx_n_cinf_{draw}" --fixed-reference "w=$I/outputs_matched_pair/weighted,n=$I/outputs_matched_pair/unweighted" --prior-meta $I/outputs_matched_pair/unweighted/run_meta.json --eps-rare 0.02 --machine-code A --plan $PLAN --out "$LOGS/instacart_w_factorial.json" > "$LOGS/analysis_instacart_w.log" 2>&1
say5 "Instacart W analysis end rc=$?"
cp "$LOGS/instacart_w_factorial.json" "$LOGS/analysis_instacart_w.log" "$LOGS/instacart_v5.log" "$RET/" 2>/dev/null || true
say5 "EB v5 queue end"
