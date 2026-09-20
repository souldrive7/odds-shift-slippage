"""Intervals for class-weight slippage in the capped settings with a same-cap twin (descriptive; new result file only).

Slippage is M(twin logits + ln w_j) - M(weighted raw), MAP@K on the 70% evaluation split of the test-split
protocol: the rows, the twin's what-if and the weighted arm's raw score of the cap sweep (``run_experiment.part_capsweep``),
whose point values this script must reproduce. Both trained models are held fixed; only the evaluation rows are
resampled (B draws, seed 42), by row and, where customer ids of the test rows are given, by customer (all rows of a
drawn customer enter together). The intervals therefore carry the sampling of the evaluation rows, not the variation
between training runs: every setting remains one run. Not registered; added 2026-09-20 (deviation C41 (o)).

Usage:  python code/slippage_bootstrap.py --dataset santander --arrays-dir <dir> [--customer-ids <npz with te_ncodpers>]
Writes  artifacts/results/canonical/{dataset}_slippage_bootstrap.json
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
from run_experiment import K, _row_ap, atomic_write_json, cal_split, logit, sigmoid  # noqa: E402
from topk_metrics import bootstrap_ci  # noqa: E402

EXP = Path(__file__).resolve().parents[1]


def cluster_ci(v: np.ndarray, clusters: np.ndarray, B: int, rng: np.random.Generator) -> dict:
    """Percentile interval of the row mean of ``v`` when whole clusters are resampled with replacement."""
    _, inv = np.unique(clusters, return_inverse=True)
    sums = np.bincount(inv, weights=v)
    cnts = np.bincount(inv).astype(np.float64)
    g = len(sums)
    boots = np.empty(B)
    for b in range(B):
        i = rng.integers(0, g, size=g)
        boots[b] = sums[i].sum() / cnts[i].sum()
    return {"point": float(v.mean()), "ci95": [float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))], "n_clusters": int(g)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="santander")
    ap.add_argument("--arrays-dir", type=Path, required=True)
    ap.add_argument("--customer-ids", type=Path, default=None)
    ap.add_argument("--out-dir", type=Path, default=EXP / "artifacts" / "results" / "canonical")
    ap.add_argument("--B", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    ds = get_dataset(args.dataset, args.arrays_dir)
    cs = json.loads((args.out_dir / f"{ds.key}_capsweep.json").read_text(encoding="utf-8"))
    side_path = args.out_dir / f"{ds.key}_capsweep_twins.json"
    twins = json.loads(side_path.read_text(encoding="utf-8"))["models"] if side_path.exists() else cs["models"]
    tb = json.loads((args.out_dir / f"{ds.key}_capsweep_twins_bootstrap.json").read_text(encoding="utf-8"))
    pinned = dict(tb["_meta"].get("inputs", {}))
    t0 = time.time()
    y = ds.y("te")
    _, te = cal_split(len(y))
    keep = y[te].sum(1) > 0
    clusters = None
    if args.customer_ids is not None:
        ids = np.load(args.customer_ids)["te_ncodpers"]
        assert len(ids) == len(y), (len(ids), len(y))
        clusters = ids[te][keep]
    rng = np.random.default_rng(args.seed)
    idx = None
    out_models: dict = {}
    inputs: dict = {}
    for spec in ds.role("cap_N"):
        c = spec.cap
        s_cfg = f"weighted_mds{c:g}"
        s_name = f"S_{s_cfg}"
        if "unweighted_twin" not in twins.get(s_name, {}) or not ds.available(s_cfg) or not ds.available(spec.config):
            print(f"skip cap {c:g}: arrays or twin entry missing")
            continue
        print(f"[slippage-bootstrap:{ds.key}] cap {c:g}", flush=True)
        provenance = {}
        for cfg in (spec.config, s_cfg):
            h = sha256(ds.npz(cfg))
            key = f"{ds.key}/{cfg}/predictions.npz"
            inputs[key] = h
            provenance[cfg] = {"sha256": h, "pinned_sha256": pinned.get(key), "identical_to_pinned": pinned.get(key) == h}
        assert all(v["identical_to_pinned"] for v in provenance.values()), provenance
        ln_w = np.log(ds.spw(s_cfg))
        qn = ds.scores(spec.config)
        qs = ds.scores(s_cfg)
        rows_n = _row_ap(y[te], qn[te])
        rows_sh = _row_ap(y[te], sigmoid(logit(qn) + ln_w)[te])
        rows_w = _row_ap(y[te], qs[te])
        del qn, qs
        n = len(rows_w)
        assert n == int(keep.sum())
        if idx is None:
            idx = rng.integers(0, n, size=(args.B, n))
        tw = twins[s_name]["unweighted_twin"]
        ref_slip = tw["map_whatif_N_plus_lnw"]["map7_te"] - cs["models"][s_name]["map_raw"]["map7_te"]
        ref_prom = tw["map_raw"]["map7_te"] - tw["map_whatif_N_plus_lnw"]["map7_te"]
        entry = {
            "cap": float(c),
            "twin_config": spec.config,
            "weighted_config": s_cfg,
            "provenance": provenance,
            "row_bootstrap": {
                "slippage_shifted_twin_minus_weighted_raw": bootstrap_ci(rows_sh, rows_w, idx),
                "predicted_cost_twin_raw_minus_shifted_twin": bootstrap_ci(rows_n, rows_sh, idx),
            },
            "reproduces": {"slippage_capsweep": ref_slip, "predicted_cost_capsweep": ref_prom},
        }
        assert abs(entry["row_bootstrap"]["slippage_shifted_twin_minus_weighted_raw"]["point"] - ref_slip) < 1e-9, (c, ref_slip)
        assert abs(entry["row_bootstrap"]["predicted_cost_twin_raw_minus_shifted_twin"]["point"] - ref_prom) < 1e-9, (c, ref_prom)
        if clusters is not None:
            crng = np.random.default_rng(args.seed)
            entry["customer_bootstrap"] = {
                "slippage_shifted_twin_minus_weighted_raw": cluster_ci(rows_sh - rows_w, clusters, args.B, crng),
                "predicted_cost_twin_raw_minus_shifted_twin": cluster_ci(rows_n - rows_sh, clusters, args.B, crng),
            }
        out_models[s_name] = entry
        print("  slippage:", entry["row_bootstrap"]["slippage_shifted_twin_minus_weighted_raw"], entry.get("customer_bootstrap", {}).get("slippage_shifted_twin_minus_weighted_raw"), flush=True)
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
            "customer_ids": None if args.customer_ids is None else {"file": args.customer_ids.name, "sha256": sha256(args.customer_ids)},
            "elapsed_sec": round(time.time() - t0, 1),
            "inputs": inputs,
            "note": "descriptive, not registered (2026-09-20, deviation C41 (o)): both trained models fixed, evaluation rows resampled; 70% evaluation split of the test-split protocol; point values reproduce the cap sweep",
        },
    }
    path = args.out_dir / f"{ds.key}_slippage_bootstrap.json"
    atomic_write_json(path, out)
    print("wrote", path, "caps:", sorted(m["cap"] for m in out_models.values()))


if __name__ == "__main__":
    main()
