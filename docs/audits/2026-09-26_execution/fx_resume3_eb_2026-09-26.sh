#!/bin/bash
# Workstation A (EB), 2026-09-26, after fx_resume_eb_2026-09-26.sh.
# Once that script has written "EB v6 (b) done" (Instacart N0 trained and analysed), run the rest of PREREG_v6 on this
# workstation, the four benchmarks with the milder weight, exactly as in fx_queue_eb_v6.sh lines 44-59, from the v6
# worktree and commit. Then stop.
# This replaces fx_resume2_eb_2026-09-26.sh, which would also have run PREREG_v5's Instacart W; the author cancelled
# that run on 2026-09-26 (deviation C57). The order, v6 (b) then v6 (a), is recorded in deviation C56.
# Runs from a LOCAL copy: bash reads a script while it runs, and a copy on the drive failed once. Never opens a result.
# usage (EB PowerShell, detached so that closing a terminal cannot end it): copy this file to C:\dev\, then
#   Start-Process -FilePath "C:\Program Files\Git\bin\bash.exe" -ArgumentList "/c/dev/fx_resume3_eb_2026-09-26.sh" -WindowStyle Hidden
# Its console output goes to /c/dev/fx_resume3_eb.console.log.
exec >> /c/dev/fx_resume3_eb.console.log 2>&1
set -u
PY=/c/dev/msc-thesis/.venv/Scripts/python.exe
EX=C:/dev/msc-thesis/experiments
MD=$EX/mulan_factorial/data
MO=$EX/mulan_factorial/outputs
MO6=$EX/mulan_factorial/outputs_v6
RET="/g/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/factorial"
LOGS=$EX/factorial_logs
WT6=/c/dev/fx-run-eb-v6
C6=5f5e3b157c16173b2df58ee18bf85c2bb0230465
CK=60,120,180,240,300,360,420,480,540,600
stamp() { date -u '+%Y-%m-%dT%H:%M:%SZ'; }
say6() { echo "$(stamp) $*" | tee -a "$LOGS/queue_eb_v6.out"; cp "$LOGS/queue_eb_v6.out" "$RET/queue_eb_v6.out" 2>/dev/null || true; }
fail() { echo "$(stamp) REFUSED: $*"; exit 1; }
count_bash() {  # count_bash <pattern>: bash processes whose command line matches
  powershell.exe -NoProfile -Command "(Get-CimInstance Win32_Process -Filter \"Name='bash.exe'\" | Where-Object { \$_.CommandLine -match '$1' } | Measure-Object).Count" | tr -d '\r'
}

# 0. checks
case "$(realpath "$0")" in /g/*|G:*) fail "run a local copy of this script, not the one on the drive";; esac
[ "$(count_bash fx_queue_eb)" = "0" ] || fail "an old fx_queue_eb bash process is alive"
[ "$(count_bash fx_resume2_eb)" = "0" ] || fail "fx_resume2_eb_2026-09-26.sh is still alive; stop it first"
cd "$WT6" || fail "no worktree $WT6"
[ "$(git rev-parse HEAD)" = "$C6" ] || fail "$WT6 not at $C6"
[ -z "$(git status --porcelain --untracked-files=no | grep -v 'artifacts/results/factorial_invocations.log')" ] || fail "$WT6 not clean"
grep -q "EB v6 queue end" "$LOGS/queue_eb_v6.out" 2>/dev/null && fail "PREREG_v6's queue already ended"
echo "$(stamp) waiting for 'EB v6 (b) done'"
until grep -q "EB v6 (b) done" "$LOGS/queue_eb_v6.out" 2>/dev/null; do sleep 300; done

# PREREG_v6 (a) on the four benchmarks (fx_queue_eb_v6.sh lines 44-59), from the v6 worktree
cd "$WT6"
PLAN=prereg/PREREG_v6_factorial.md
$PY code/mulan_factorial.py --fetch-only --data-dir $MD > "$LOGS/mulan_v6_fetch.log" 2>&1 || { say6 "MULAN files do not match their pins (see mulan_v6_fetch.log)"; cp "$LOGS/mulan_v6_fetch.log" "$RET/"; exit 1; }
say6 "MULAN v6 training start (after (b); order recorded in C56)"
$PY code/mulan_factorial.py --datasets corel5k,bibtex,corel16k,enron --data-dir $MD --out-root $MO6 --machine-code A --n-jobs 14 --plan $PLAN > "$LOGS/mulan_v6.log" 2>&1
say6 "MULAN v6 training end rc=$?"
for ds in corel5k bibtex corel16k enron; do
  $PY code/factorial_analysis.py --setting mulan_${ds}_mild --arrays $MO6/$ds --twin-arrays $MO/$ds --arms wh,w0h --checkpoints $CK --eps-rare 0.02 --machine-code A --plan $PLAN --out "$LOGS/mulan_${ds}_mild_factorial.json" > "$LOGS/analysis_mulan_${ds}_mild.log" 2>&1
  say6 "MULAN $ds mild analysis end rc=$?"
  cp "$LOGS/mulan_${ds}_mild_factorial.json" "$LOGS/analysis_mulan_${ds}_mild.log" "$RET/" 2>/dev/null || true
done
(cd $EX && tar -czf "$LOGS/eb_run_meta_v6.tgz" $(cd $EX && { find mulan_factorial/outputs_v6 -name run_meta.json; find instacart_product/outputs_factorial -path '*fx_n0_*' -name run_meta.json; } 2>/dev/null))
cp "$LOGS/eb_run_meta_v6.tgz" "$LOGS/mulan_v6.log" "$RET/" 2>/dev/null || true
cp "$WT6/artifacts/results/factorial_invocations.log" "$RET/factorial_invocations_eb_v6.log" 2>/dev/null || true
say6 "EB v6 queue end"
