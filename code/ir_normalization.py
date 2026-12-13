"""Classical score normalizations of metasearch applied to the released pairs (descriptive; new result file only).

Metasearch and distributed retrieval make the scores of separate systems comparable before merging them by
normalizing each system's scores. The three unsupervised normalizations of Montague and Aslam (2001) are applied
here per label, a label playing the role of a system:

    standard (min-max):  (s - min) / (max - min)
    sum:                 (s - min) / sum(s - min)
    zmuv (z-score):      (s - mean) / sd

Statistics are taken per label from the scores of the calibration rows (the fixed random 30% of the test rows of the
test-split protocol; no label is used), and MAP@K is evaluated on the other 70%, the rows of the repair ladder. A
label whose calibration scores are constant keeps its scores. Each map is increasing and applied per label, so it is
a separable map in the sense of Proposition 2 of the main text and cannot order cells that are tied within a label.
Both arms of each released pair are scored, raw and normalized. The raw point values must reproduce the ladder.
Not registered; added 2026-09-21. The decision to report the outcome was made before it was computed.

Usage:  python code/ir_normalization.py --dataset santander --arrays-dir <dir with weighted/ and unweighted/>
Writes  artifacts/results/canonical/{dataset}_ir_normalization.json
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
from run_experiment import K, atomic_write_json, cal_split, map_at_k  # noqa: E402

EXP = Path(__file__).resolve().parents[1]


def normalize(q: np.ndarray, va: np.ndarray, kind: str, const_to_floor: bool = False) -> tuple[np.ndarray, int]:
    """Per-label normalization with statistics from the calibration rows; returns the map's output and the number
    of labels whose calibration scores are all equal. Such a label has no scale to normalize by: by default it keeps
    its raw scores; with ``const_to_floor`` it is set to zero, the image of the minimum under the standard and sum
    normalizations and of the mean under the third (a sensitivity reading, reported only where such labels exist)."""
    out = q.astype(np.float64).copy()
    const = 0
    for j in range(q.shape[1]):
        c = q[va, j].astype(np.float64)
        lo, hi = float(c.min()), float(c.max())
        if not hi > lo:
            const += 1
            if const_to_floor:
                out[:, j] = 0.0
            continue
        if kind == "standard":
            out[:, j] = (out[:, j] - lo) / (hi - lo)
        elif kind == "sum":
            out[:, j] = (out[:, j] - lo) / float((c - lo).sum())
        elif kind == "zmuv":
            out[:, j] = (out[:, j] - float(c.mean())) / float(c.std())
        else:
            raise ValueError(kind)
    return out, const


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="santander")
    ap.add_argument("--arrays-dir", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, default=EXP / "artifacts" / "results" / "canonical")
    args = ap.parse_args()

    ds = get_dataset(args.dataset, args.arrays_dir)
    lad = json.loads((args.out_dir / f"{ds.key}_ladder.json").read_text(encoding="utf-8"))
    pinned = dict(lad["_meta"].get("inputs", {}))
    t0 = time.time()
    y = ds.y("te")
    va, te = cal_split(len(y))
    res: dict = {"models": {}}
    inputs: dict = {}
    for spec in ds.ladder_models():
        if spec.name not in lad or "raw" not in lad[spec.name] or not ds.available(spec.config):
            continue
        key = f"{ds.key}/{spec.config}/predictions.npz"
        h = sha256(ds.npz(spec.config))
        assert pinned.get(key) in (None, h), (key, "array differs from the one the ladder pinned")
        inputs[key] = h
        print(f"[ir-normalization:{ds.key}] {spec.name} ({spec.config})", flush=True)
        q = ds.scores(spec.config)
        entry = {"config": spec.config, "raw": {"map7_te": map_at_k(y[te], q[te])}}
        ref = lad[spec.name]["raw"].get("map7_te")
        entry["reproduces_ladder_raw"] = ref
        assert ref is None or abs(entry["raw"]["map7_te"] - ref) < 1e-9, (spec.name, entry["raw"]["map7_te"], ref)
        for kind in ("standard", "sum", "zmuv"):
            z, const = normalize(q, va, kind)
            entry[kind] = {"map7_te": map_at_k(y[te], z[te]), "labels_with_constant_calibration_scores": const}
            del z
            if const:
                z, _ = normalize(q, va, kind, const_to_floor=True)
                entry[kind]["map7_te_constant_labels_set_to_zero"] = map_at_k(y[te], z[te])
                del z
        entry["frac_cells_exact_1"] = float((q >= 1.0).mean())
        res["models"][spec.name] = entry
        print("   ", {k: round(v["map7_te"], 4) for k, v in entry.items() if isinstance(v, dict) and "map7_te" in v}, flush=True)
        del q
    res["_meta"] = {
        "generated_at": datetime.now(UTC).isoformat(),
        "dataset": ds.key,
        "learner": ds.learner,
        "k": K,
        "elapsed_sec": round(time.time() - t0, 1),
        "inputs": inputs,
        "note": "descriptive, not registered (2026-09-21): per-label standard, sum and zero-mean-unit-variance normalization of metasearch, statistics from the calibration rows' scores without labels, MAP@K on the 70% evaluation split of the test-split protocol; raw values reproduce the ladder",
    }
    path = args.out_dir / f"{ds.key}_ir_normalization.json"
    atomic_write_json(path, res)
    print("wrote", path)


if __name__ == "__main__":
    main()
