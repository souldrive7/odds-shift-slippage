"""PREREG_v15 (b): merge the benchmark determinism comparisons into the one file the display reads (deviation C98).

  python scripts/merge_seed_checks.py            # writes artifacts/results/factorial/seed/mulan_v15_seed_check_all.json
  python scripts/merge_seed_checks.py --check    # exits 1 if the committed merged file differs from the merge of its sources

Sources (artifacts/results/factorial/seed/): mulan_v15_seed_check.json (workstation A: corel5k, bibtex, corel16k, enron;
C94) and bookmarks_v15_seed_check_rerun.json (workstation B, the bookmarks cell rerun in the registered thread configuration;
C97). The first bookmarks run (bookmarks_v15_seed_check.json, C96; 5 of 10 identical through the thread configuration) is kept
beside them and not counted (C97, C98).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / "artifacts/results/factorial/seed"
SOURCES = [("mulan_v15_seed_check.json", "workstation A, four benchmarks"), ("bookmarks_v15_seed_check_rerun.json", "workstation B, one bookmarks cell, registered thread configuration; C97")]
OUT = SEED / "mulan_v15_seed_check_all.json"


def merge() -> dict:
    parts = [(json.loads((SEED / f).read_text(encoding="utf-8")), note) for f, note in SOURCES]
    return {"plan": "prereg/PREREG_v15_seed.md", "seed": 2,
            "sources": [f"{f} ({note})" for (f, note) in SOURCES],
            "n_identical": sum(p["n_identical"] for p, _ in parts), "n_compared": sum(p["n_compared"] for p, _ in parts),
            "rows": [r for p, _ in parts for r in p["rows"]]}


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--check", action="store_true"); a = ap.parse_args()
    text = json.dumps(merge(), indent=1) + "\n"
    if a.check:
        cur = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        same = json.loads(cur) == json.loads(text) if cur else False
        print("merged file", "matches" if same else "DIFFERS from", "its sources;", "sha256", hashlib.sha256(text.encode()).hexdigest()[:16])
        return 0 if same else 1
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print("wrote", OUT, hashlib.sha256(text.encode()).hexdigest()[:16])
    return 0


if __name__ == "__main__":
    sys.exit(main())
