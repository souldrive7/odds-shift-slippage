"""Provenance check over the result files: one array, one hash.

Reads the ``_meta.inputs`` block of every ``artifacts/results/canonical/*.json`` and checks that

  1. every array key pinned by more than one result file carries the same SHA-256 in all of them
     (a result computed on a retrained, non-canonical array would pin a different hash);
  2. every hash in ``data/PRIMARY_ARRAYS.sha256`` is pinned by at least one result file;

and prints the hashes that result files pin but the ledger does not list (information only; the ledger
covers the ladder files by definition). Keys without a dataset prefix (``w1/p_te_all.npy``) can be
pinned by different datasets under the same key and are compared per result-file family instead.

Usage:  python scripts/check_result_provenance.py        # exit 1 on any conflict or missing ledger hash
"""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON = ROOT / "artifacts" / "results" / "canonical"
LEDGER = ROOT / "data" / "PRIMARY_ARRAYS.sha256"


def main() -> int:
    by_key: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))  # key -> hash -> [files]
    all_hashes: set[str] = set()
    n_files = 0
    for f in sorted(CANON.glob("*.json")):
        try:
            inputs = json.loads(f.read_text(encoding="utf-8")).get("_meta", {}).get("inputs", {})
        except json.JSONDecodeError:
            continue
        if not inputs:
            continue
        n_files += 1
        for key, h in inputs.items():
            if key.endswith(".json") or not isinstance(h, str):
                continue
            if f.stem.endswith("_capsel_draws"):
                k = f"{f.stem}:{key}"  # the replication pins bare draw keys and ref/<arm>; two learners share a cap, so scope by file
            else:
                k = key if key.count("/") >= 2 or "/" not in key else f"{f.stem.split('_')[0]}:{key}"  # bare MLP keys: per dataset family
            by_key[k][h].append(f.stem)
            all_hashes.add(h)
    bad = 0
    for k, hs in sorted(by_key.items()):
        if len(hs) > 1:
            bad += 1
            print(f"[check_result_provenance] CONFLICT {k}:")
            for h, files in hs.items():
                print(f"    {h[:16]}  {', '.join(files)}")
    ledger = {}
    if LEDGER.exists():
        for line in LEDGER.read_text(encoding="utf-8").splitlines():
            if line.strip():
                h, _, key = line.partition("  ")
                ledger[h] = key
    missing = [f"{h[:16]}  {key}" for h, key in ledger.items() if h not in all_hashes]
    for m in missing:
        print(f"[check_result_provenance] ledger hash pinned by no result file: {m}")
    extra = sorted(h for h in all_hashes if h not in ledger)
    print(f"[check_result_provenance] {n_files} result files, {len(by_key)} array keys, {len(all_hashes)} distinct hashes; ledger {len(ledger)} lines; {len(extra)} pinned hashes outside the ledger")
    if bad or missing:
        print(f"[check_result_provenance] FAIL: {bad} conflict(s), {len(missing)} ledger hash(es) unpinned")
        return 1
    print("[check_result_provenance] OK: every array key carries one hash; every ledger hash is pinned")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
