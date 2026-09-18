#!/usr/bin/env python3
"""Check the arrays of the PREREG_v2_capsel draws without computing any metric.

Section 9 of the plan admits a draw only if its arms exist, load, have the expected shape, are finite and in
[0,1], carry no NUL bytes in their run_meta, and -- on the workstation that computes twice -- have identical
content in both computations. This script checks exactly that, so the checks can be finished before the
analysis freeze; it never ranks, never calibrates and never prints a metric.

  python scripts/check_capsel_arrays.py --arrays <dir> [--run2 <dir>] [--configs weighted_mds2_sub0,...]
  python scripts/check_capsel_arrays.py --arrays <dir> --expect-draws 5 --cap 2 --arms weighted,unweighted
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np


def content_hash(d: Path) -> str:
    z = np.load(d / "predictions.npz")
    return hashlib.sha256(z["p_te"].tobytes() + z["p_va"].tobytes()).hexdigest()


def check_one(d: Path) -> list[str]:
    """Structural problems of one config directory, as a list of messages (empty means it passed)."""
    bad: list[str] = []
    npz, meta = d / "predictions.npz", d / "run_meta.json"
    if not npz.exists():
        return [f"{d.name}: predictions.npz missing"]
    if not meta.exists():
        bad.append(f"{d.name}: run_meta.json missing")
    else:
        raw = meta.read_bytes()
        if b"\x00" in raw:
            bad.append(f"{d.name}: run_meta.json contains NUL bytes")
        else:
            m = json.loads(raw.decode("utf-8"))
            for key in ("n_train", "max_delta_step", "subsample_seed"):
                if key not in m:
                    bad.append(f"{d.name}: run_meta has no {key}")
            prov = m.get("provenance")
            if not prov:
                bad.append(f"{d.name}: run_meta has no provenance block")
            elif prov.get("uncommitted_changes"):
                bad.append(f"{d.name}: trained from a dirty tree")
    try:
        z = np.load(npz)
    except Exception as exc:  # a truncated or NUL-filled archive
        return bad + [f"{d.name}: predictions.npz does not load ({exc})"]
    for key in ("p_te", "p_va", "Y_te", "Y_va"):
        if key not in z:
            bad.append(f"{d.name}: {key} missing")
    if bad:
        return bad
    for key in ("p_te", "p_va"):
        a = z[key]
        if a.dtype != np.float32:
            bad.append(f"{d.name}: {key} is {a.dtype}, not float32")
        if not np.isfinite(a).all():
            bad.append(f"{d.name}: {key} has non-finite values")
        if a.min() < 0.0 or a.max() > 1.0:
            bad.append(f"{d.name}: {key} leaves [0, 1]")
    if z["p_te"].shape != z["Y_te"].shape or z["p_va"].shape != z["Y_va"].shape:
        bad.append(f"{d.name}: prediction and label shapes disagree")
    return bad


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arrays", type=Path, required=True)
    ap.add_argument("--run2", type=Path, default=None, help="the second computation of the same configs")
    ap.add_argument("--configs", type=str, default=None, help="comma list; default: every directory with predictions.npz")
    ap.add_argument("--cap", type=str, default=None, help="expect draw configs at this cap, e.g. 2 or 5")
    ap.add_argument("--arms", type=str, default="weighted,unweighted")
    ap.add_argument("--expect-draws", type=int, default=None)
    args = ap.parse_args()

    if args.configs:
        names = [c.strip() for c in args.configs.split(",") if c.strip()]
    else:
        names = sorted(d.name for d in args.arrays.iterdir() if d.is_dir() and (d / "predictions.npz").exists())
    problems: list[str] = []
    labels: dict[str, str] = {}
    for name in names:
        d = args.arrays / name
        bad = check_one(d)
        problems += bad
        if not bad:
            z = np.load(d / "predictions.npz")
            labels[name] = hashlib.sha256(z["Y_te"].tobytes() + z["Y_va"].tobytes()).hexdigest()
    if len(set(labels.values())) > 1:
        problems.append("the label arrays differ between configs: " + ", ".join(sorted(labels)))

    identical, differing = [], []
    if args.run2 is not None:
        for name in names:
            other = args.run2 / name
            if not (other / "predictions.npz").exists():
                problems.append(f"{name}: no second computation in {args.run2}")
                continue
            (identical if content_hash(args.arrays / name) == content_hash(other) else differing).append(name)
        problems += [f"{n}: the two computations differ" for n in differing]

    if args.cap and args.expect_draws:
        for arm in (a.strip() for a in args.arms.split(",")):
            missing = [s for s in range(args.expect_draws) if f"{arm}_mds{args.cap}_sub{s}" not in names]
            if missing:
                problems.append(f"{arm} at c={args.cap}: draws not present: {missing}")

    print(f"[check_capsel_arrays] {len(names)} configs checked in {args.arrays}")
    if args.run2 is not None:
        print(f"[check_capsel_arrays] second computation: {len(identical)} identical, {len(differing)} differing")
    if problems:
        for p in problems:
            print(f"  PROBLEM {p}")
        return 1
    print("[check_capsel_arrays] OK (no metric was computed)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
