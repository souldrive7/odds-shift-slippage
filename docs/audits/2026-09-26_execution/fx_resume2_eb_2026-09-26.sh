#!/bin/bash
# Workstation A (EB), 2026-09-26, after fx_resume_eb_2026-09-26.sh: once it has written "EB v6 (b) done" (Instacart N0
# trained and analysed), run the rest of PREREG_v6 on this workstation, then PREREG_v5's Instacart W, exactly as in
# fx_queue_eb_v6.sh lines 44-59 and fx_queue_eb_v5.sh lines 28-35, each from its own worktree and commit. The order
# (v6 (b), v6 (a) benchmarks, v5 Instacart W) is the author's decision of 2026-09-26, recorded in deviation C56. Runs from a
# LOCAL copy (bash reads a script while it runs; the drive copy failed once). Never opens a result.
# usage (EB PowerShell, detached so that closing a terminal cannot end it): copy this file to C:\dev\, then
#   Start-Process -FilePath "C:\Program Files\Git\bin\bash.exe" -ArgumentList "/c/dev/fx_resume2_eb_2026-09-26.sh" -WindowStyle Hidden
# Its console output goes to /c/dev/fx_resume2_eb.console.log.
exec >> /c/dev/fx_resume2_eb.console.log 2>&1
set -u
PY=/c/dev/msc-thesis/.venv/Scripts/python.exe
EX=C:/dev/msc-thesis/experiments
I=$EX/instacart_product
IO=$I/outputs_factorial
MD=$EX/mulan_factorial/data
MO=$EX/mulan_factorial/outputs
MO6=$EX/mulan_factorial/outputs_v6
RET="/g/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/factorial"
LOGS=$EX/factorial_logs
WT5=/c/dev/fx-run-eb-v5
WT6=/c/dev/fx-run-eb-v6
C5=0b262296cbba8a56f8287101430819d9367b6bde
C6=5f5e3b157c16173b2df58ee18bf85c2bb0230465
CK=60,120,180,240,300,360,420,480,540,600
stamp() { date -u '+%Y-%m-%dT%H:%M:%SZ'; }
say5() { echo "$(stamp) $*" | tee -a "$LOGS/queue_eb_v5.out"; cp "$LOGS/queue_eb_v5.out" "$RET/queue_eb_v5.out" 2>/dev/null || true; }
say6() { echo "$(stamp) $*" | tee -a "$LOGS/queue_eb_v6.out"; cp "$LOGS/queue_eb_v6.out" "$RET/queue_eb_v6.out" 2>/dev/null || true; }
fail() { echo "$(stamp) REFUSED: $*"; exit 1; }

# 0. checks
case "$(realpath "$0")" in /g/*|G:*) fail "run a local copy of this script, not the one on the drive";; esac
n_old=$(powershell.exe -NoProfile -Command "(Get-CimInstance Win32_Process -Filter \"Name='bash.exe'\" | Where-Object { \$_.CommandLine -match 'fx_queue_eb' } | Measure-Object).Count" | tr -d '\r')
[ "$n_old" = "0" ] || fail "$n_old old fx_queue_eb bash process(es) alive"
cd "$WT6" || fail "no worktree $WT6"
[ "$(git rev-parse HEAD)" = "$C6" ] || fail "$WT6 not at $C6"
[ -z "$(git status --porcelain --untracked-files=no | grep -v 'artifacts/results/factorial_invocations.log')" ] || fail "$WT6 not clean"
cd "$WT5" || fail "no worktree $WT5"
[ "$(git rev-parse HEAD)" = "$C5" ] || fail "$WT5 not at $C5"
[ -z "$(git status --porcelain --untracked-files=no | grep -v 'artifacts/results/factorial_invocations.log')" ] || fail "$WT5 not clean"
grep -q "EB v5 queue end" "$LOGS/queue_eb_v5.out" 2>/dev/null && fail "PREREG_v5's queue already ended"
grep -q "EB v6 queue end" "$LOGS/queue_eb_v6.out" 2>/dev/null && fail "PREREG_v6's queue already ended"
echo "$(stamp) waiting for 'EB v6 (b) done'"
until grep -q "EB v6 (b) done" "$LOGS/queue_eb_v6.out" 2>/dev/null; do sleep 300; done

# 1. PREREG_v6 (a) on the four benchmarks (fx_queue_eb_v6.sh lines 44-59), from the v6 worktree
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

# 2. PREREG_v5 (b), Instacart W (fx_queue_eb_v5.sh lines 28-35), from the v5 worktree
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
