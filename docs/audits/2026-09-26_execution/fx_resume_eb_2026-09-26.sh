#!/bin/bash
# Workstation A (EB), 2026-09-26: resume after PREREG_v4's EB queue stopped. The ten Instacart configurations had
# finished (09-25 12:49 UTC). Bash then failed to read the next line of its script, which it was reading from the project
# drive ("line 55: No such device"). This file therefore runs from a LOCAL copy.
#   1. The rest of PREREG_v4's EB queue, exactly as in fx_queue_eb.sh lines 55-64, from the v4 worktree: the training
#      end line, the Instacart analysis, the run records and logs to the drive, then "EB queue end".
#   2. PREREG_v6 (b), Instacart N0, and its analysis, exactly as in fx_queue_eb_v6.sh lines 36-42, from the v6
#      worktree. It runs BEFORE PREREG_v5's Instacart W. Only the execution order changes (approved by the author on
#      2026-09-26, 07:50 JST), and a deviation will record it.
#   3. Stop. PREREG_v5's Instacart W and PREREG_v6 (a) (the four benchmarks with sqrt weight) wait for the author.
# Refuses to start while an old fx_queue_eb* loop is alive, so that "EB queue end" cannot start v5 behind this script.
# Never opens a result.
# usage (Git Bash on EB): cp "<drive>/fx_resume_eb_2026-09-26.sh" /c/dev/ && nohup bash /c/dev/fx_resume_eb_2026-09-26.sh > /c/dev/fx_resume_eb.console.log 2>&1 &
set -u
PY=/c/dev/msc-thesis/.venv/Scripts/python.exe
EX=C:/dev/msc-thesis/experiments
I=$EX/instacart_product
IO=$I/outputs_factorial
RET="/g/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/factorial"
LOGS=$EX/factorial_logs
WT4=/c/dev/fx-run-eb
WT6=/c/dev/fx-run-eb-v6
C4=6d97d80
C6=5f5e3b1
stamp() { date -u '+%Y-%m-%dT%H:%M:%SZ'; }
say4() { echo "$(stamp) $*" | tee -a "$LOGS/queue_eb.out"; cp "$LOGS/queue_eb.out" "$RET/queue_eb.out" 2>/dev/null || true; }
say6() { echo "$(stamp) $*" | tee -a "$LOGS/queue_eb_v6.out"; cp "$LOGS/queue_eb_v6.out" "$RET/queue_eb_v6.out" 2>/dev/null || true; }
fail() { echo "$(stamp) REFUSED: $*"; exit 1; }

# 0. checks, before anything is written
case "$(realpath "$0")" in /g/*|G:*) fail "run a local copy of this script, not the one on the drive";; esac
n_old=$(powershell.exe -NoProfile -Command "(Get-CimInstance Win32_Process -Filter \"Name='bash.exe'\" | Where-Object { \$_.CommandLine -match 'fx_queue_eb' } | Measure-Object).Count" | tr -d '\r')
[ "$n_old" = "0" ] || fail "$n_old old fx_queue_eb bash process(es) still alive; stop them first"
grep -q "Instacart training start" "$LOGS/queue_eb.out" || fail "PREREG_v4's Instacart training never started"
grep -q "EB queue end" "$LOGS/queue_eb.out" && fail "PREREG_v4's queue already ended"
cd "$WT4" || fail "no worktree $WT4"
[ "$(git rev-parse HEAD)" = "$(git rev-parse $C4)" ] || fail "$WT4 not at $C4"
[ -z "$(git status --porcelain --untracked-files=no | grep -v 'artifacts/results/factorial_invocations.log')" ] || fail "$WT4 not clean"
for s in 0 1 2 3 4; do for a in w0 n; do
  [ -f "$IO/fx_${a}_cinf_h$s/run_meta.json" ] || fail "fx_${a}_cinf_h$s has no run_meta.json (training not complete)"
done; done
cd "$WT6" || fail "no worktree $WT6"
[ "$(git rev-parse HEAD)" = "$(git rev-parse $C6)" ] || fail "$WT6 not at $C6"
[ -z "$(git status --porcelain --untracked-files=no | grep -v 'artifacts/results/factorial_invocations.log')" ] || fail "$WT6 not clean"
git log -1 --format=%H -- prereg/PREREG_v6_factorial.md | grep -q . || fail "PREREG_v6 not committed in $WT6"

# 1. PREREG_v4, the rest of fx_queue_eb.sh (lines 55-64), from the v4 worktree
cd "$WT4"
say4 "Instacart training end (all ten run_meta.json present; the queue stopped here on 09-25 when bash could not read its script from the drive; resumed from a local copy)"
$PY code/factorial_analysis.py --setting instacart --arrays $IO --flat-layout --fixed "w0=fx_w0_cinf_{draw},n=fx_n_cinf_{draw}" --fixed-reference "w0=$I/outputs_capsel_draws/weighted_bfa0,n=$I/outputs_matched_pair/unweighted" --prior-meta $I/outputs_matched_pair/unweighted/run_meta.json --eps-rare 0.02 --machine-code A --out "$LOGS/instacart_factorial.json" > "$LOGS/analysis_instacart.log" 2>&1
say4 "Instacart analysis end rc=$?"
cp "$LOGS/instacart_factorial.json" "$LOGS/analysis_instacart.log" "$RET/" 2>/dev/null || true
(cd $EX && tar -czf "$LOGS/eb_run_meta.tgz" $(cd $EX && find mulan_factorial/outputs instacart_product/outputs_factorial -name run_meta.json 2>/dev/null))
cp "$LOGS/eb_run_meta.tgz" "$LOGS/mulan.log" "$LOGS/instacart.log" "$LOGS/mulan_fetch.log" "$RET/" 2>/dev/null || true
cp "$WT4/artifacts/results/factorial_invocations.log" "$RET/factorial_invocations_eb.log" 2>/dev/null || true
say4 "EB queue end"

# 2. PREREG_v6 (b), Instacart N0 (fx_queue_eb_v6.sh lines 36-42), from the v6 worktree, before PREREG_v5's Instacart W
cd "$WT6"
PLAN=prereg/PREREG_v6_factorial.md
IC=""; for s in 0 1 2 3 4; do IC="$IC,fx_n0_cinf_h$s"; done
say6 "Instacart N0 training start (before PREREG_v5's Instacart W; execution order changed on 2026-09-26, approved by the author; a deviation records it)"
$PY code/instacart_train/train_matched_pair.py --processed-dir $I/data/processed --output-dir $IO --configs "${IC#,}" --n-jobs 8 --num-threads 1 --plan $PLAN --machine-code A --log "$LOGS/instacart_v6.log"
say6 "Instacart N0 training end rc=$?"
$PY code/factorial_analysis.py --setting instacart_n0 --arrays $IO --flat-layout --fixed "w0=fx_w0_cinf_{draw},n=fx_n0_cinf_{draw}" --prior-meta $I/outputs_matched_pair/unweighted/run_meta.json --eps-rare 0.02 --machine-code A --plan $PLAN --out "$LOGS/instacart_n0_factorial.json" > "$LOGS/analysis_instacart_n0.log" 2>&1
say6 "Instacart N0 analysis end rc=$?"
cp "$LOGS/instacart_n0_factorial.json" "$LOGS/analysis_instacart_n0.log" "$LOGS/instacart_v6.log" "$RET/" 2>/dev/null || true
cp "$WT6/artifacts/results/factorial_invocations.log" "$RET/factorial_invocations_eb_v6.log" 2>/dev/null || true

# 3. stop here
say6 "EB v6 (b) done; PREREG_v5 Instacart W and PREREG_v6 (a) held for the author's decision"
