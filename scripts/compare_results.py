"""Compare recomputed result files with committed ones (verification runs V0/V1/V2 of the ECIR revision).

For each file name, the recomputed JSON in --new-dir is compared with the committed JSON, read either from a git
revision (--rev, e.g. the arXiv v1 commit 5ca000f) or from a directory (--ref-dir):

  * body: every key outside ``_meta`` must be equal; numeric mismatches are reported with their largest absolute
    difference, so a float round-off (<= --tol) is told apart from a real difference;
  * inputs: the SHA-256 pinned under the same ``_meta.inputs`` key must agree (keys present on one side only are
    listed, not failed).

Usage:
  python scripts/compare_results.py --new-dir <dir> --rev 5ca000f --files santander_ladder.json santander_tie.json
  python scripts/compare_results.py --new-dir <dir> --ref-dir artifacts/results/canonical --files instacart_margin.json
Prints one line per file and writes <new-dir>/compare_summary.json. Exit 1 if any file is not identical within --tol.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load_ref(name: str, rev: str | None, ref_dir: Path | None) -> dict:
    if rev is not None:
        out = subprocess.run(["git", "-C", str(ROOT), "show", f"{rev}:artifacts/results/canonical/{name}"], capture_output=True, check=True)
        return json.loads(out.stdout.decode("utf-8"))
    return json.loads((ref_dir / name).read_text(encoding="utf-8"))


def _walk(a, b, path: str, diffs: list[str], num: list[float]) -> None:
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                diffs.append(f"{path}/{k}: missing on one side")
            else:
                _walk(a[k], b[k], f"{path}/{k}", diffs, num)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            diffs.append(f"{path}: length {len(a)} vs {len(b)}")
            return
        for i, (x, y) in enumerate(zip(a, b)):
            _walk(x, y, f"{path}[{i}]", diffs, num)
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        if a != b:
            num.append(abs(float(a) - float(b)))
            diffs.append(f"{path}: {a!r} vs {b!r}")
    elif a != b:
        diffs.append(f"{path}: {a!r} vs {b!r}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--new-dir", type=Path, required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--rev", type=str, help="git revision holding the committed files")
    g.add_argument("--ref-dir", type=Path, help="directory holding the committed files")
    ap.add_argument("--files", nargs="+", required=True)
    ap.add_argument("--tol", type=float, default=1e-9, help="largest absolute numeric difference still reported as round-off")
    args = ap.parse_args()
    summary, bad = {}, 0
    for name in args.files:
        new_path = args.new_dir / name
        if not new_path.exists():
            summary[name] = {"status": "MISSING_NEW"}
            bad += 1
            print(f"MISSING_NEW {name}")
            continue
        new = json.loads(new_path.read_text(encoding="utf-8"))
        try:
            ref = _load_ref(name, args.rev, args.ref_dir)
        except (subprocess.CalledProcessError, FileNotFoundError):
            summary[name] = {"status": "MISSING_REF"}
            bad += 1
            print(f"MISSING_REF {name}")
            continue
        diffs: list[str] = []
        num: list[float] = []
        _walk({k: v for k, v in new.items() if k != "_meta"}, {k: v for k, v in ref.items() if k != "_meta"}, "", diffs, num)
        structural = len(diffs) - len(num)
        ia, ib = new.get("_meta", {}).get("inputs", {}), ref.get("_meta", {}).get("inputs", {})
        common = sorted(set(ia) & set(ib))
        conflicts = [k for k in common if ia[k] != ib[k]]
        max_num = max(num) if num else 0.0
        if not diffs and not conflicts:
            status = "IDENTICAL"
        elif structural == 0 and not conflicts and max_num <= args.tol:
            status = "ROUNDOFF"
        else:
            status = "DIFFERENT"
            bad += 1
        summary[name] = {
            "status": status,
            "body_differences": len(diffs),
            "structural_differences": structural,
            "numeric_differences": len(num),
            "max_abs_numeric_difference": max_num,
            "input_hashes_agree": f"{len(common) - len(conflicts)}/{len(common)}",
            "input_hash_conflicts": conflicts,
            "input_keys_one_side_only": sorted(set(ia) ^ set(ib)),
            "first_differences": diffs[:20],
        }
        print(f"{status} {name}: body differences {len(diffs)} (numeric {len(num)}, max |d| {max_num:.3g}), input hashes {len(common) - len(conflicts)}/{len(common)} agree")
    (args.new_dir / "compare_summary.json").write_text(json.dumps({"reference": args.rev or str(args.ref_dir), "tol": args.tol, "files": summary}, indent=2), encoding="utf-8", newline="\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
