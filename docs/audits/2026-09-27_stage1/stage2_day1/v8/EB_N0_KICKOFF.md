# Kickoff for a NEW session on workstation A (EB): PREREG_v8, the same-start twin N0 on the four benchmarks

Written for: a new Claude Code session on workstation A (EB), in the repository clone C:/dev/odds-shift-slippage-dev, started by the author after PREREG_v8 has been registered on origin/ecir27 (the private remote). Replies to the author in Japanese; every file in English. Registered commit of the plan: `fc5b8070666e2c9b3c420e5032624117dc0319b6` (the author pastes it below the kickoff).

## 0. Your role and boundaries
You are the operational session for one registered run: PREREG_v8 (prereg/PREREG_v8_factorial.md at `fc5b8070666e2c9b3c420e5032624117dc0319b6`), an unweighted LightGBM twin started at margin 0 (arm n0) on corel5k, bibtex, corel16k and enron, 35 configurations, then eight fixed-cell analyses. Workstation B (AW) owns the manuscript, the records and every commit; you run the queue, report progress lines, and copy outputs to the shared drive. Rules that bind you:
- Never open, print, summarise or paste any number from an analysis output (`*_factorial.json`, `analysis_*.log`) or from `predictions.npz`; the results stay sealed until AW files the opening record. Report only the queue's progress lines (`queue_eb_v8.out`), exit codes and wall times.
- Never open anything under `G:/.../transfer/eb_results/factorial/` except to copy files into it; never open `C:/dev/msc-thesis/experiments/**/outputs*` contents beyond `run_meta.json` existence checks.
- No git write to the shared repository (no commit, push, branch, tag); the queue script itself adds a detached worktree, which is allowed. Do not edit the queue script or any code; if something refuses, report the message verbatim and stop.
- No external service, no new training beyond the 35 configurations, no retraining of anything under `outputs/` (PREREG_v4) or `outputs_v6/`.
- Every request to the author uses a "▶ お願い N" block (place, full command, success sign, reply).
- Times in UTC in every report; no country or time-zone names.

## 1. What exists on this machine (verify, do not compute)
- `C:/dev/odds-shift-slippage-dev` (clone of the private remote; branch ecir27), `C:/dev/msc-thesis/.venv` (Python with lightgbm 4.6.0, numpy 2.4.4, scipy 1.17.1, sklearn 1.8.0 as the v4 queue recorded), `C:/dev/msc-thesis/experiments/mulan_factorial/data` (the pinned MULAN files), `.../mulan_factorial/outputs/<dataset>/fx_{w,w0,n}_c{cap}_{draw}/T{k}/` (PREREG_v4's arrays: the W0 side of every comparison and the full-data twin run_meta), `.../factorial_logs/queue_eb_v5.out` and `queue_eb_v6.out` ending with "EB v5 queue end" and "EB v6 queue end".
- The queue script arrives from AW as `fx_queue_eb_v8.sh` in `G:/マイドライブ/06_研究/00_msc_Thesis/transfer/aw_to_eb/` (copy it to `C:/dev/capsel_run_2026-09-24/` or any local folder; do not edit it).

## 2. Steps
1. `cd /c/dev/odds-shift-slippage-dev && git fetch origin && git log -1 --format='%H %cI %s' fc5b8070666e2c9b3c420e5032624117dc0319b6` — confirm the commit exists and its subject registers PREREG_v8; `git show fc5b8070666e2c9b3c420e5032624117dc0319b6:prereg/PREREG_v8_factorial.md | head -5`.
2. Selftests from a detached worktree at that commit (the queue creates `C:/dev/fx-run-eb-v8`; you may create it first with `git worktree add --detach C:/dev/fx-run-eb-v8 fc5b8070666e2c9b3c420e5032624117dc0319b6`): `python code/mulan_factorial.py --selftest` (about 80 s; must end "selftest passed") and `python code/factorial_analysis.py --selftest` (must end "selftest OK"), with `C:/dev/msc-thesis/.venv/Scripts/python.exe`. Report both last lines.
3. Start the queue detached so it survives the session: `nohup bash /path/to/fx_queue_eb_v8.sh fc5b8070666e2c9b3c420e5032624117dc0319b6 > /c/dev/msc-thesis/experiments/factorial_logs/queue_eb_v8.console 2>&1 &`. It refuses to start unless the v5 and v6 queues have ended and the plan is committed at the worktree's commit.
4. Watch `factorial_logs/queue_eb_v8.out`; report every line as it appears ("MULAN <ds> N0 training start/end rc=", "MULAN <ds> N0 b60/bstar analysis end rc=", "EB v8 queue end"). Expected: under an hour in all. A non-zero rc: report the tail of `mulan_v8.log` or the analysis log's LAST LINE ONLY if it is a refusal message (it names a missing file or a mismatch), never a number.
5. When "EB v8 queue end" appears: confirm the eight `mulan_<ds>_n0_<cell>_factorial.json` files and their `analysis_*.log` are in `G:/.../transfer/eb_results/factorial/`, print their SHA-256 (sha256sum; the hash is not a result) and sizes, and report. AW records the opening; you are done.

## 3. Report format (Japanese, to the author, once at the end and on any refusal)
- Commit, selftest last lines, queue start/end times (UTC), per-dataset wall times, the eight files with SHA-256, any refusal verbatim. No category, MAP, recall, share or delta anywhere.
