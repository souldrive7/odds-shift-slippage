#!/bin/bash
# After the author's OK: append deviation C56 (the interruptions on both workstations, the restarts, and PREREG_v6 (b)
# run before PREREG_v5's Instacart W on workstation A), commit, push to dev. Runs before any Santander, bookmarks or
# Instacart result is opened.
set -e
set -o pipefail
cd /c/dev/odds-shift-slippage
PY=/c/dev/odds-shift-slippage/.venv/Scripts/python.exe
test -z "$(git status --porcelain)" || { git status --porcelain; echo "main tree not clean"; exit 1; }
test "$(git rev-parse --abbrev-ref HEAD)" = ecir27
"$PY" - <<'EOF'
from pathlib import Path
p = Path("prereg/deviations.md")
s = p.read_text(encoding="utf-8")
row = Path("C:/dev/capsel_run_2026-09-24/C56_draft.md").read_text(encoding="utf-8").strip()
assert row.startswith("| C56 |") and "| C56 |" not in s and "| C55 |" not in s and "| C54 |" in s and s.rstrip().endswith("|")
assert "JST" not in row
p.write_text(s.rstrip("\n") + "\n" + row + "\n", encoding="utf-8", newline="\n")
print("appended C56")
EOF
"$PY" scripts/export_public_release.py | tail -1
"$PY" scripts/export_public_release.py --check | tail -1
git add prereg/deviations.md SHA256SUMS.txt
PATH="/c/dev/odds-shift-slippage/.venv/Scripts:$PATH" git commit -q -m "deviations: C56, the interruptions on both workstations (a drive read error on A, closed terminal on B), the restarts from the same commits, and PREREG_v6 (b) Instacart N0 run before PREREG_v5's Instacart W on workstation A; filed before any Santander, bookmarks or Instacart result was opened

Co-Authored-By: Claude Opus 5.5 (1M context) <[email removed]>"
git log -1 --format='%h %s' | cut -c1-100
git push dev ecir27 2>&1 | tail -1
git ls-remote dev refs/heads/ecir27
