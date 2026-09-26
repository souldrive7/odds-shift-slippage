#!/bin/bash
# Registers PREREG_v8 on ecir27 in two commits (code first, then the plan), pushes to the private remote only, and
# hands the commit, the queue script and the kickoff to workstation A via the Drive transfer folder.
# Runs only after the author's approval. Aborts on any failure.
set -e
set -o pipefail
cd /c/dev/odds-shift-slippage
S="<scratchpad>"
PY=/c/dev/odds-shift-slippage/.venv/Scripts/python.exe
test "$(git rev-parse --abbrev-ref HEAD)" = ecir27
test ! -f prereg/PREREG_v8_factorial.md || { echo "prereg/PREREG_v8_factorial.md already exists"; exit 1; }
# only the three code/test files may be modified
git status --porcelain | grep -v -E "^ M (code/mulan_factorial.py|code/factorial_analysis.py|tests/test_factorial_analysis.py)$" | grep -q . && { git status --porcelain; echo "unexpected changes in the tree"; exit 1; }
echo "== 0. tests"
"$PY" -m pytest -q tests/test_factorial_analysis.py tests/test_mulan_factorial.py 2>&1 | tail -1
echo "== 1. the code, before the plan"
"$PY" scripts/export_public_release.py | tail -1
"$PY" scripts/export_public_release.py --check | tail -1
git add code/mulan_factorial.py code/factorial_analysis.py tests/test_factorial_analysis.py SHA256SUMS.txt
git commit -q -F "$S/commit_msg_v8_code.txt"
git log -1 --format='%h %s' | cut -c1-120
echo "== 2. the plan file (approved text; the filing date is today's JST date)"
"$PY" - <<'EOF'
from datetime import datetime, timedelta, timezone
from pathlib import Path
src = Path("<scratchpad>").read_text(encoding="utf-8")
today = datetime.now(timezone(timedelta(hours=9))).strftime("%Y-%m-%d")
assert src.count("Filed: 2026-09-27 (JST)") == 1 and "DRAFT" not in src.split("\n", 1)[1]
body = src.replace("Filed: 2026-09-27 (JST)", f"Filed: {today} (JST)")
Path("C:/dev/odds-shift-slippage/prereg/PREREG_v8_factorial.md").write_text(body, encoding="utf-8", newline="\n")
print("wrote prereg/PREREG_v8_factorial.md, filed", today)
EOF
"$PY" scripts/export_public_release.py | tail -1
"$PY" scripts/export_public_release.py --check | tail -1
git add prereg/PREREG_v8_factorial.md SHA256SUMS.txt
git commit -q -F "$S/commit_msg_prereg_v8.txt"
git log -1 --format='%h %cI %s' | cut -c1-140
echo "== 3. push to the private remote only"
git push -q dev ecir27 2>&1 | tail -1
git ls-remote dev refs/heads/ecir27
echo "== 4. hand-over to workstation A"
T="/g/マイドライブ/06_研究/00_msc_Thesis/transfer/aw_to_eb"
mkdir -p "$T"
C=$(git rev-parse HEAD)
echo "$C" > "$T/PLAN_V8_COMMIT.txt"
cp "$S/fx_queue_eb_v8.sh" "$T/fx_queue_eb_v8.sh"
sed "s/{COMMIT}/$C/g" "$S/EB_N0_KICKOFF.md" > "$T/EB_N0_KICKOFF.md"
sha256sum "$T/fx_queue_eb_v8.sh" "$T/EB_N0_KICKOFF.md" | cut -c1-16,66-
echo "plan v8 commit: $C"
echo "S-P hash of the plan: $(git show HEAD:prereg/PREREG_v8_factorial.md | sha256sum | cut -c1-16); commit time UTC: $(git log -1 --format=%cd --date=iso-strict-local HEAD)"
