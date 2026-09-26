#!/bin/bash
# After the author's OK: append deviation C59 (the opened registrations' print locations), regenerate the manifest, commit on ecir27. No push (the push is a separate request).
set -e
set -o pipefail
cd /c/dev/odds-shift-slippage
PY=/c/dev/odds-shift-slippage/.venv/Scripts/python.exe
ROW=/c/Users/sould/AppData/Local/Temp/claude/c--dev-odds-shift-slippage/4a7f740a-1714-43de-bd80-20e2dacd71b9/scratchpad/C59_row.md
test -z "$(git status --porcelain)" || { git status --porcelain; echo "main tree not clean"; exit 1; }
test "$(git rev-parse --abbrev-ref HEAD)" = ecir27
"$PY" - "$ROW" <<'PYEOF'
import sys
from pathlib import Path
p = Path("prereg/deviations.md")
s = p.read_text(encoding="utf-8")
row = Path(sys.argv[1]).read_text(encoding="utf-8").strip()
assert row.startswith("| C59 |") and row.endswith("|") and row.count("\n") == 0
assert "| C59 |" not in s and "| C55 |" in s and "| C58 |" in s and s.rstrip().endswith("|")
for bad in ("JST", "odds-shift", "Japan", "Tokyo", "Claude", "Codex"):
    assert bad not in row, bad
p.write_text(s.rstrip("\n") + "\n" + row + "\n", encoding="utf-8", newline="\n")
print("appended C59")
PYEOF
"$PY" scripts/export_public_release.py | tail -1
"$PY" scripts/export_public_release.py --check | tail -1
git add prereg/deviations.md SHA256SUMS.txt
git commit -q -F - <<'MSG'
deviations: C59, the unrecorded post-result changes of the working drafts to the sentences of the opened registrations (PREREG_v2 sections 11-12 and the case and hand sentences, T4-T6, PREREG_v3 with C44, PREREG_v1 section 6) and where each prints now, with the record of the case-document and fill-script disagreement; filed after the four PREREG_v4 benchmarks had been opened and before any Santander, bookmarks or Instacart result was opened

Co-Authored-By: Claude Fable 5.1 <[email removed]>
MSG
git log -1 --format='%h %ci %s' | cut -c1-110
git show HEAD:prereg/deviations.md | sha256sum | cut -c1-16
