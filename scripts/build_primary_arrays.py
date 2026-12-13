"""Regenerate data/PRIMARY_ARRAYS.sha256 from the result files.

The ledger lists one line per ``_meta.inputs`` entry of every ``artifacts/results/canonical/*_ladder*.json``
file (the files that define the paper's matched pairs), in the order the files sort and the order the
entries were recorded:

    <sha256>  <result stem>:<array key>

Usage:  python scripts/build_primary_arrays.py            # rewrite the ledger
        python scripts/build_primary_arrays.py --check    # exit 1 if the ledger differs from the result files
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON = ROOT / "artifacts" / "results" / "canonical"
LEDGER = ROOT / "data" / "PRIMARY_ARRAYS.sha256"


def ledger_text() -> str:
    lines = []
    for f in sorted(CANON.glob("*_ladder*.json")):
        inputs = json.loads(f.read_text(encoding="utf-8")).get("_meta", {}).get("inputs", {})
        for key, h in inputs.items():
            if key.endswith(".json"):
                continue
            lines.append(f"{h}  {f.stem}:{key}")
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    text = ledger_text()
    n = text.count("\n")
    if args.check:
        current = LEDGER.read_text(encoding="utf-8") if LEDGER.exists() else ""
        if current != text:
            print(f"[build_primary_arrays] FAIL: {LEDGER.relative_to(ROOT)} differs from the ladder files ({n} lines expected)")
            return 1
        print(f"[build_primary_arrays] OK: {n} lines")
        return 0
    LEDGER.write_text(text, encoding="utf-8", newline="\n")
    print(f"[build_primary_arrays] wrote {n} lines to {LEDGER.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
