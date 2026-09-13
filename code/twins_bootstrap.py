"""Paired row-bootstrap intervals for the capped unweighted twins (ECIR revision; new result file only).

For every cap c whose ``unweighted_mds{c}`` and ``weighted_mds{c}`` arrays exist, the per-row AP@K of the
twin and of the capped weighted arm are computed on the 70% evaluation split of the test-split protocol
(the same rows, the same calibration split and the same per-label isotonic calibrator with the prior
fallback as the cap sweep), and the differences

    twin raw - weighted raw,  twin per-label-iso-prior - weighted per-label-iso-prior,  twin raw - weighted per-label-iso-prior

are bootstrapped over rows (B draws, seed 42, the protocol of ``run_experiment.part_bootstrap``). The
point values of the twins already live in ``{dataset}_capsweep_twins.json`` (Instacart) and in the
canonical ``santander_capsweep.json``; this file adds only the intervals. Every array is pinned by
SHA-256 and compared with the hash the cap sweep pinned, so a retrained array cannot enter silently.

Usage:  python code/twins_bootstrap.py --dataset santander --arrays-dir <dir with weighted_mds*/ and unweighted_mds*/>
Writes  artifacts/results/canonical/{dataset}_capsweep_twins_bootstrap.json
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from datasets import get_dataset, sha256  # noqa: E402
from run_experiment import K, _row_ap, atomic_write_json, cal_split, per_label_iso_multi  # noqa: E402
from topk_metrics import bootstrap_ci  # noqa: E402

EXP = Path(__file__).resolve().parents[1]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="santander")
    ap.add_argument("--arrays-dir", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, default=EXP / "artifacts" / "results" / "canonical")
    ap.add_argument("--B", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    ds = get_dataset(args.dataset, args.arrays_dir)
    cs = json.loads((args.out_dir / f"{ds.key}_capsweep.json").read_text(encoding="utf-8"))
    side_path = args.out_dir / f"{ds.key}_capsweep_twins.json"
    side = json.loads(side_path.read_text(encoding="utf-8")) if side_path.exists() else None
    pinned = dict(cs["_meta"].get("inputs", {}))
    if side is not None:
        pinned.update(side["_meta"].get("inputs", {}))
    t0 = time.time()
    y = ds.y("te")
    va, te = cal_split(len(y))
    pi_train = ds.pi_train
    rng = np.random.default_rng(args.seed)
    idx = None
    out_models: dict = {}
    inputs: dict = {}
    for spec in ds.role("cap_N"):
        c = spec.cap
        s_cfg = f"weighted_mds{c:g}"
        s_name = f"S_{s_cfg}"
        if s_name not in cs["models"] or not ds.available(s_cfg) or not ds.available(spec.config):
            print(f"skip cap {c:g}: arrays or cap-sweep entry missing")
            continue
        print(f"[twins-bootstrap:{ds.key}] cap {c:g}: {spec.config} vs {s_cfg}", flush=True)
        provenance = {}
        for cfg in (spec.config, s_cfg):
            h = sha256(ds.npz(cfg))
            key = f"{ds.key}/{cfg}/predictions.npz"
            inputs[key] = h
            provenance[cfg] = {"sha256": h, "pinned_sha256": pinned.get(key), "identical_to_pinned": pinned.get(key) == h}
        if not all(v["identical_to_pinned"] for v in provenance.values()):
            print(f"  WARNING cap {c:g}: an array differs from the one the cap sweep pinned; recorded, not skipped")
        qn = ds.scores(spec.config)
        qs = ds.scores(s_cfg)
        cal_n, _, _ = per_label_iso_multi(qn, y, va, pi_train, ("prior",))
        cal_s, _, _ = per_label_iso_multi(qs, y, va, pi_train, ("prior",))
        rows = {
            "twin_raw": _row_ap(y[te], qn[te]),
            "twin_per_label_iso_prior": _row_ap(y[te], cal_n["prior"][te]),
            "S_raw": _row_ap(y[te], qs[te]),
            "S_per_label_iso_prior": _row_ap(y[te], cal_s["prior"][te]),
        }
        del qn, qs, cal_n, cal_s
        n = len(rows["twin_raw"])
        if idx is None:
            idx = rng.integers(0, n, size=(args.B, n))
        assert idx.shape[1] == n
        entry = {
            "cap": float(c),
            "twin_config": spec.config,
            "weighted_config": s_cfg,
            "provenance": provenance,
            "point": {k: float(v.mean()) for k, v in rows.items()},
            "differences": {
                "twin_raw_minus_S_raw": bootstrap_ci(rows["twin_raw"], rows["S_raw"], idx),
                "twin_per_label_iso_prior_minus_S_per_label_iso_prior": bootstrap_ci(rows["twin_per_label_iso_prior"], rows["S_per_label_iso_prior"], idx),
                "twin_raw_minus_S_per_label_iso_prior": bootstrap_ci(rows["twin_raw"], rows["S_per_label_iso_prior"], idx),
            },
        }
        # the point values must reproduce the cap sweep / sidecar entries (same rows, same calibrator)
        ref = cs["models"][s_name]
        entry["reproduces"] = {
            "S_raw_capsweep": ref["map_raw"]["map7_te"],
            "S_per_label_iso_prior_capsweep": ref["map_per_label_iso_prior"]["map7_te"],
        }
        out_models[s_name] = entry
        print(f"  twin pl-iso minus S pl-iso: {entry['differences']['twin_per_label_iso_prior_minus_S_per_label_iso_prior']}", flush=True)
    out = {
        "models": out_models,
        "_meta": {
            "generated_at": datetime.now(UTC).isoformat(),
            "dataset": ds.key,
            "learner": ds.learner,
            "k": K,
            "B": args.B,
            "seed": args.seed,
            "n_rows_with_positives_te": int(idx.shape[1]) if idx is not None else 0,
            "elapsed_sec": round(time.time() - t0, 1),
            "inputs": inputs,
            "note": "paired row bootstrap of the capped unweighted twin against the capped weighted arm, 70% evaluation split of the test-split protocol; point values of the twins are in the cap-sweep files",
        },
    }
    path = args.out_dir / f"{ds.key}_capsweep_twins_bootstrap.json"
    atomic_write_json(path, out)
    print("wrote", path, "caps:", sorted(m["cap"] for m in out_models.values()))


if __name__ == "__main__":
    main()
