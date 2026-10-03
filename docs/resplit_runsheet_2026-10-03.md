# Run sheet: PREREG_v16_resplit (5x2 cross-validation on the four benchmarks), 2026-10-03

Plan: `prereg/PREREG_v16_resplit.md`. Code: `code/mulan_resplit.py`, `code/resplit_analysis.py`,
`scripts/make_resplit_display.py`, `tests/test_resplit.py`.

Machines (plan section 9): workstation A (EB) trains and analyses **enron and bibtex**; workstation B (AW) trains
**corel5k and corel16k twice** (roots `run1`, `run2`) and analyses `run1` twice. Every block below is complete: it sets
its own variables, so each can be pasted on its own into a fresh Git Bash window.

Expected wall times (240 configurations per benchmark, at A's recorded rate with 14 processes; the inventory of
2026-10-03, section 3 (a1)):

| benchmark | configurations | wall (A's rate) | machine |
|---|---|---|---|
| enron | 240 | about 38 min | A |
| bibtex | 240 | about 125 min | A |
| corel16k | 240 x 2 | about 72 min per computation | B |
| corel5k | 240 x 2 | about 80 min per computation | B |

A: about 2.7 h of training plus about 10 min of analyses. B: about 2.5 h per computation at A's rate (B ran the pilot's
enron configurations in 7.5-8.3 s against A's 10.3 s, so likely less), twice, plus the analyses.
Cut-off (kill point K2): every training run and analysis finished by **2026-10-04 06:00 JST**.

Keep both machines awake for the whole run (no sleep, no Windows Update restart): EB stalled once on 2026-09-26.

`--n-jobs` is at least 2 on purpose: the registered fits ran one LightGBM thread per label in a process pool; the
trainer refuses `--n-jobs 1`.

Order: Step 0 (commits and push, the author's approval) -> A1 and B1 (pilot gates) -> A2 and B2 (training, in
parallel on the two machines) -> A3 and B3 (manifests, B's comparison, sealed analyses) -> Step 4 (opening deviation,
then the display). Nothing in A3 or B3 prints a category or a number: the results are sealed in the JSON and log files
until the opening deviation that records their SHA-256 is committed.

---

### Step 0: commit the code, then the plan, then push (workstation B, the author's approval first)

▶ Where: workstation B (AW), Git Bash, the worktree `C:/dev/oss-a1` (branch `prereg-v16`)

```bash
cd /c/dev/oss-a1
git status --porcelain
/c/dev/odds-shift-slippage/.venv/Scripts/python.exe -m pytest tests/test_resplit.py -q -p no:cacheprovider
git add code/mulan_resplit.py code/resplit_analysis.py scripts/make_resplit_display.py tests/test_resplit.py
git commit -m "PREREG_v16 code, before the plan: 5x2 cross-validation re-partitioned replicates on the four benchmarks (trainer through mulan_factorial.run_config, pilot gate, per-replicate analysis through factorial_analysis.analyse, categories over the replicates, 5x2cv F, display)"
CODE_COMMIT=$(git rev-parse HEAD)
sed -i "s/<code commit>/${CODE_COMMIT:0:12}/g" prereg/PREREG_v16_resplit.md
grep -c "${CODE_COMMIT:0:12}" prereg/PREREG_v16_resplit.md
git add prereg/PREREG_v16_resplit.md docs/resplit_runsheet_2026-10-03.md
git commit -m "Register PREREG_v16_resplit: 5x2 cross-validation on the four benchmarks, filed after the results and before any configuration was trained"
git log --oneline -3
git push dev prereg-v16
```

▶ Success: `22 passed`; the `grep -c` prints `2` (the two places of the plan that name the code commit); two new commits
on top of `6837478`; `git push` ends with `prereg-v16 -> prereg-v16`.

▶ Reply: the output of `git log --oneline -3`.

---

### Step A1: pilot gate on workstation A (kill point K1)

▶ Where: workstation A (EB), Git Bash, any directory

```bash
REPO=/c/dev/odds-shift-slippage-dev
WT=/c/dev/fx-run-eb-v16
PY=/c/dev/msc-thesis/.venv/Scripts/python.exe
MD=C:/dev/msc-thesis/experiments/mulan_factorial/data
LOGS=C:/dev/msc-thesis/experiments/factorial_logs/v16
RET="/g/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/v16"
PLAN=prereg/PREREG_v16_resplit.md
mkdir -p "$LOGS" "$RET"
git -C $REPO fetch origin +refs/heads/prereg-v16:refs/remotes/origin/prereg-v16
PLAN_COMMIT=$(git -C $REPO log -1 --format=%H origin/prereg-v16 -- $PLAN)
echo "plan commit: $PLAN_COMMIT"
[ -d $WT ] || git -C $REPO worktree add --detach $WT $PLAN_COMMIT
cd $WT
echo "worktree at $(git rev-parse HEAD); dirty files: $(git status --porcelain --untracked-files=no | wc -l)"
$PY code/mulan_resplit.py --pilot --data-dir $MD --out-root $LOGS/pilot_A --datasets enron --n-jobs 14 --configs fx_w_c0.7_full,fx_w0_c5_full,fx_n_c2_full,fx_n0_c2_full --pilot-expected artifacts/results/factorial/mulan_enron_factorial.json --pilot-expected artifacts/results/factorial/crossed/mulan_enron_v11_n0twin.json --pilot-report $LOGS/pilot_enron_A.json
echo "pilot exit $?"
cp $LOGS/pilot_enron_A.json "$RET/"
```

▶ Success: `worktree at <the plan commit>; dirty files: 0`, then
`pilot enron: 40 of 40 checkpoints identical (40 compared): PASSED` and `pilot exit 0` (about 1 min).
If the pilot prints `FAILED` or exits 1: stop; workstation A trains nothing under this plan (K1).

▶ Reply: the last three lines.

---

### Step B1: pilot gate on workstation B (kill point K1)

▶ Where: workstation B (AW), Git Bash, any directory

```bash
REPO=/c/dev/odds-shift-slippage
WT=/c/dev/fx-run-v16
PY=/c/dev/odds-shift-slippage/.venv/Scripts/python.exe
MD=C:/dev/msc-thesis/experiments/mulan_factorial/data
LOGS=/c/dev/ext11_run/logs/v16
PLAN=prereg/PREREG_v16_resplit.md
mkdir -p $LOGS
PLAN_COMMIT=$(git -C $REPO log -1 --format=%H prereg-v16 -- $PLAN)
echo "plan commit: $PLAN_COMMIT"
[ -d $WT ] || git -C $REPO worktree add --detach $WT $PLAN_COMMIT
cd $WT
echo "worktree at $(git rev-parse HEAD); dirty files: $(git status --porcelain --untracked-files=no | wc -l)"
$PY code/mulan_resplit.py --pilot --data-dir $MD --out-root $LOGS/pilot_B --datasets enron --n-jobs 20 --configs fx_w_c0.7_full,fx_w0_c5_full,fx_n_c2_full,fx_n0_c2_full --pilot-expected artifacts/results/factorial/mulan_enron_factorial.json --pilot-expected artifacts/results/factorial/crossed/mulan_enron_v11_n0twin.json --pilot-report $LOGS/pilot_enron_B.json
echo "pilot exit $?"
```

▶ Success: `dirty files: 0`, `pilot enron: 40 of 40 checkpoints identical (40 compared): PASSED`, `pilot exit 0`.
If it does not pass: stop; B trains nothing; corel5k and corel16k move to A only if they can finish by 06:00 JST (K1).

▶ Reply: the last three lines.

---

### Step A2: training on workstation A (enron, then bibtex; about 2.7 h)

▶ Where: workstation A (EB), Git Bash; leave the window open until it ends

```bash
WT=/c/dev/fx-run-eb-v16
PY=/c/dev/msc-thesis/.venv/Scripts/python.exe
MD=C:/dev/msc-thesis/experiments/mulan_factorial/data
OUT=C:/dev/msc-thesis/experiments/mulan_factorial/outputs_v16
LOGS=C:/dev/msc-thesis/experiments/factorial_logs/v16
RET="/g/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/v16"
mkdir -p $OUT $LOGS "$RET"
cd $WT
date -u '+%Y-%m-%dT%H:%M:%SZ training start' | tee -a $LOGS/train_A.log
$PY code/mulan_resplit.py --machine-code A --n-jobs 14 --data-dir $MD --out-root $OUT --datasets enron,bibtex 2>&1 | tee -a $LOGS/train_A.log
echo "train exit ${PIPESTATUS[0]}" | tee -a $LOGS/train_A.log
date -u '+%Y-%m-%dT%H:%M:%SZ training end' | tee -a $LOGS/train_A.log
for d in enron bibtex; do echo "$d: $(find $OUT/$d -name predictions.npz | wc -l) of 2400 checkpoints" | tee -a $LOGS/train_A.log; done
cp $LOGS/train_A.log "$RET/"
```

▶ Success: `train exit 0`, then `enron: 2400 of 2400 checkpoints` and `bibtex: 2400 of 2400 checkpoints`.
If it stops early (crash, reboot): paste the same block again; finished configurations are skipped, and a failed one is
rerun unchanged.

▶ Reply: the last four lines (exit, end time, two counts).

---

### Step B2: training on workstation B, twice (corel16k, then corel5k; two computations in sequence)

▶ Where: workstation B (AW), Git Bash; leave the window open until it ends

```bash
WT=/c/dev/fx-run-v16
PY=/c/dev/odds-shift-slippage/.venv/Scripts/python.exe
MD=C:/dev/msc-thesis/experiments/mulan_factorial/data
OUT1=C:/dev/msc-thesis/experiments/mulan_factorial/outputs_v16_run1
OUT2=C:/dev/msc-thesis/experiments/mulan_factorial/outputs_v16_run2
LOGS=/c/dev/ext11_run/logs/v16
mkdir -p $OUT1 $OUT2 $LOGS
cd $WT
for OUT in $OUT1 $OUT2; do
  date -u "+%Y-%m-%dT%H:%M:%SZ training start $OUT" | tee -a $LOGS/train_B.log
  $PY code/mulan_resplit.py --machine-code B --n-jobs 20 --data-dir $MD --out-root $OUT --datasets corel16k,corel5k 2>&1 | tee -a $LOGS/train_B.log
  echo "train exit ${PIPESTATUS[0]} $OUT" | tee -a $LOGS/train_B.log
  for d in corel16k corel5k; do echo "$OUT $d: $(find $OUT/$d -name predictions.npz | wc -l) of 2400 checkpoints" | tee -a $LOGS/train_B.log; done
done
date -u '+%Y-%m-%dT%H:%M:%SZ training end' | tee -a $LOGS/train_B.log
```

▶ Success: two `train exit 0` lines and four `2400 of 2400 checkpoints` lines.
If it stops early: paste the same block again (finished configurations are skipped).

▶ Reply: the last seven lines.

---

### Step A3: manifest and sealed analyses on workstation A, then transfer

▶ Where: workstation A (EB), Git Bash

```bash
WT=/c/dev/fx-run-eb-v16
PY=/c/dev/msc-thesis/.venv/Scripts/python.exe
MD=C:/dev/msc-thesis/experiments/mulan_factorial/data
OUT=C:/dev/msc-thesis/experiments/mulan_factorial/outputs_v16
LOGS=C:/dev/msc-thesis/experiments/factorial_logs/v16
RET="/g/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/v16"
cd $WT
$PY code/mulan_resplit.py --datasets enron,bibtex --data-dir $MD --out-root $OUT --manifest $LOGS/manifest_A.json
for d in enron bibtex; do $PY code/resplit_analysis.py --dataset $d --arrays $OUT/$d --machine-code A --out $LOGS/${d}_resplit.json 2>&1 | tail -n 1; done
cp $LOGS/enron_resplit.json $LOGS/enron_resplit.log $LOGS/bibtex_resplit.json $LOGS/bibtex_resplit.log $LOGS/manifest_A.json $LOGS/train_A.log "$RET/"
cd "$RET" && sha256sum enron_resplit.json enron_resplit.log bibtex_resplit.json bibtex_resplit.log manifest_A.json pilot_enron_A.json
```

▶ Success: `manifest: 4800 checkpoints`, then two lines
`wrote ...\<dataset>_resplit.json (10 of 10 replicates; complete: True) sha256 ...; sealed log ... sha256 ...`, then six
`sha256sum` lines. No category or number is printed (sealed). Do not open the JSON or log files.

▶ Reply: the two `wrote` lines and the six `sha256sum` lines.

---

### Step B3: double computation check, manifest and sealed analyses (twice) on workstation B

▶ Where: workstation B (AW), Git Bash

```bash
WT=/c/dev/fx-run-v16
PY=/c/dev/odds-shift-slippage/.venv/Scripts/python.exe
MD=C:/dev/msc-thesis/experiments/mulan_factorial/data
OUT1=C:/dev/msc-thesis/experiments/mulan_factorial/outputs_v16_run1
OUT2=C:/dev/msc-thesis/experiments/mulan_factorial/outputs_v16_run2
LOGS=/c/dev/ext11_run/logs/v16
cd $WT
$PY code/mulan_resplit.py --datasets corel16k,corel5k --data-dir $MD --out-root $OUT1 --compare-root $OUT2 --manifest $LOGS/manifest_B.json
echo "double computation exit $?"
mkdir -p $LOGS/second
for d in corel16k corel5k; do
  $PY code/resplit_analysis.py --dataset $d --arrays $OUT1/$d --machine-code B --out $LOGS/${d}_resplit.json 2>&1 | tail -n 1
  $PY code/resplit_analysis.py --dataset $d --arrays $OUT1/$d --machine-code B --out $LOGS/second/${d}_resplit.json 2>&1 | tail -n 1
  $PY code/resplit_analysis.py --compare $LOGS/${d}_resplit.json $LOGS/second/${d}_resplit.json
done
cd $LOGS && sha256sum corel16k_resplit.json corel16k_resplit.log corel5k_resplit.json corel5k_resplit.log manifest_B.json pilot_enron_B.json
```

▶ Success: `manifest: 4800 checkpoints`, `double computation: 4800 of 4800 / 4800 checkpoints identical; 0 different, ...:
IDENTICAL`, `double computation exit 0`; for each benchmark two `wrote ... (10 of 10 replicates; complete: True)` lines and
one `... IDENTICAL (generated_at, provenance and arrays_root excluded)` line; six `sha256sum` lines. If the comparison
prints `NOT IDENTICAL` or `DIFFERENT`: that benchmark is not used from B (K3).

▶ Reply: every line from `double computation` on.

---

### Step 4: opening (workstation B, the AW Claude session; after A3 and B3)

1. Copy A's files from the shared drive and B's from `C:/dev/ext11_run/logs/v16` into `artifacts/results/resplit/`
   (`<dataset>_resplit.json`, `<dataset>_resplit.log`, `manifest_A.json`, `manifest_B.json`, `pilot_enron_A.json`,
   `pilot_enron_B.json`), verifying every SHA-256 against the replies of A3 and B3, without opening them.
2. Commit the opening deviation (the next C number) recording the time, the SHA-256 of every file, the pilot and double
   computation counts, and the replicates analysed, before any of the files is read.
3. Then the display:

▶ Where: workstation B (AW), Git Bash, the worktree `C:/dev/oss-a1`

```bash
cd /c/dev/oss-a1
/c/dev/odds-shift-slippage/.venv/Scripts/python.exe scripts/make_resplit_display.py --in artifacts/results/resplit --registered artifacts/results/factorial --out publications/shared/figures
```

▶ Success: the path of `resplit_summary.md` and the body sentence (with its macros) are printed;
`publications/shared/figures/resplit_numbers.tex` and `tab_resplit_body.tex` exist.

▶ Reply: none needed (the session reads the files itself).

---

Kill points (plan section 10): K1 pilot not 40 of 40 on a machine; K2 anything unfinished at 2026-10-04 06:00 JST
(a benchmark without all ten replicates is reported as not run); K3 B's two computations or analyses disagree. At a kill
point: stop, record it in a deviation; nothing of the stopped part enters the paper.
