#!/bin/bash
# Workstation B (AW), 2026-09-26: restart the PREREG_v4 queue (Santander LightGBM draws, then XGBoost) and the PREREG_v5
# bookmarks queue after their processes ended at about 07:40 JST (2026-09-25 22:40 UTC) with no crash record and no
# traceback. The trainers skip every finished configuration (the last checkpoint's run_meta.json is written last) and
# redo an interrupted one, so nothing already trained is repeated or changed. Same worktrees, same commits, same
# command lines as the original queues. Meant to be started detached (a hidden window), so that closing a terminal
# cannot end it. usage: bash resume_aw_2026-09-26.sh v4|v5
set -u
L=/c/dev/capsel_run_2026-09-24/fx_logs
Q=/c/dev/capsel_run_2026-09-24
stamp() { date -u '+%Y-%m-%dT%H:%M:%SZ'; }
case "${1:-}" in
  v4)
    echo "$(stamp) AW queue restarted (its processes ended at about 2026-09-25T22:40Z with no crash record; finished configurations are skipped, the interrupted one is redone)" >> $L/queue_aw.out
    exec bash $Q/fx_queue_aw.sh 6d97d80b3424b231743218567b507511d95562bb >> $L/aw_console.log 2>&1 ;;
  v5)
    echo "$(stamp) bookmarks restarted (the six processes ended at about 2026-09-25T22:40Z with no crash record; finished configurations are skipped, interrupted ones are redone)" >> $L/queue_aw_v5.out
    exec bash $Q/fx_queue_aw_v5b.sh 0b262296cbba8a56f8287101430819d9367b6bde >> $L/aw_v5b_console.log 2>&1 ;;
  *) echo "usage: resume_aw_2026-09-26.sh v4|v5"; exit 1 ;;
esac
