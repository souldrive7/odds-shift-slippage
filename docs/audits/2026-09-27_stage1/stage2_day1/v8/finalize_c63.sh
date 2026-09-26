#!/bin/bash
# Appends the approved C63 row to prereg/deviations.md on ecir27, commits with the manifest, pushes to the private remote.
set -e
set -o pipefail
cd /c/dev/odds-shift-slippage
S="<scratchpad>"
PY=/c/dev/odds-shift-slippage/.venv/Scripts/python.exe
test -z "$(git status --porcelain)" || { git status --porcelain; echo "tree not clean"; exit 1; }
test "$(git rev-parse --abbrev-ref HEAD)" = ecir27
"$PY" - <<'EOF'
from pathlib import Path
p = Path("prereg/deviations.md")
s = p.read_text(encoding="utf-8")
row = Path("<scratchpad>").read_text(encoding="utf-8").strip()
assert row.startswith("| C63 |") and row.endswith("|") and "\n" not in row
assert "JST" not in row and "| C63 |" not in s and "| C60 |" in s and s.rstrip().endswith("|")
p.write_text(s.rstrip("\n") + "\n" + row + "\n", encoding="utf-8", newline="\n")
print("appended C63")
EOF
"$PY" scripts/export_public_release.py | tail -1
"$PY" scripts/export_public_release.py --check | tail -1
git add prereg/deviations.md SHA256SUMS.txt
git commit -q -m "deviations: C63, where the two registered outcome sentences print (the keep-weight sentence in the abstract and Section 6, the budget and start sentences in the Introduction and the Conclusion; no sentence three times), after the blind panel of the opening-1 build

Co-Authored-By: Claude Fable 5.1 [email removed]"
git log -1 --format='%h %cI %s' | cut -c1-140
git push -q dev ecir27 2>&1 | tail -1
echo "S-P hash: $(git show HEAD:prereg/deviations.md | sha256sum | cut -c1-16); commit time: $(git log -1 --format=%cd --date=iso-strict-local HEAD)"
