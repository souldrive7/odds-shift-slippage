"""The twin-referenced realized shift (ECIR revision, T4; docs/ecir_plan.md, pre-registered 2026-09-15).

For every capped weighted arm with a same-cap unweighted twin: per label, the median over the test cells strictly
inside (0, 1) in both arms (the stored float32 probabilities) of logit p^w - logit p^0, divided by ln w_j; the pair's
ratio is the median over the labels that have such cells. Beside it the saturation of the weighted arm (share of cells
at exactly 1.0) and the twin-referenced inversion share, (inversion - weighted raw) / (twin raw - weighted raw) on the
evaluation split, read from the committed cap-sweep and twin-bootstrap files.

Pre-registered rule: if every pair whose twin-referenced share is at least 50% has a ratio of at least 0.5 and no
saturated cell, Figure 2B uses this ratio as its axis and the "pays only where" statement stays; otherwise the
statement is removed from the abstract and Contribution 2.

Usage:  python code/twin_shift.py --arrays santander=<dir> santander_xgb=<dir> instacart=<dir> [--out-dir <dir>]
Writes  <out-dir>/twin_realized_shift.json (default artifacts/results/canonical)
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from datasets import get_dataset, sha256  # noqa: E402
from run_experiment import OUT_DIR, K, _log, atomic_write_json  # noqa: E402

CANON = HERE.parent / "artifacts" / "results" / "canonical"
SHARE_MIN = 0.5
RATIO_MIN = 0.5


def _logit32(p: np.ndarray) -> np.ndarray:
    p = p.astype(np.float64)
    return np.log(p) - np.log1p(-p)


def pair_ratio(qw: np.ndarray, q0: np.ndarray, ln_w: np.ndarray) -> dict:
    per_label = []
    n_cells = []
    for j in range(qw.shape[1]):
        a, b = qw[:, j], q0[:, j]
        inside = (a > 0) & (a < 1) & (b > 0) & (b < 1)
        n = int(inside.sum())
        n_cells.append(n)
        if n == 0 or not ln_w[j] > 0:
            per_label.append(None)
            continue
        per_label.append(float(np.median(_logit32(a[inside]) - _logit32(b[inside])) / ln_w[j]))
    vals = np.array([v for v in per_label if v is not None], dtype=np.float64)
    return {
        "ratio_median": float(np.median(vals)) if len(vals) else None,
        "ratio_quartiles": [float(np.percentile(vals, 25)), float(np.percentile(vals, 75))] if len(vals) else None,
        "n_labels_with_inner_cells": int(len(vals)),
        "n_labels": int(qw.shape[1]),
        "ratio_per_label": per_label if qw.shape[1] <= 100 else None,
        "inner_cells_min": int(min(n_cells)),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arrays", nargs="+", required=True, help="<dataset key>=<arrays dir with weighted_mds*/ and unweighted_mds*/>")
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    args = ap.parse_args()
    t0 = time.time()
    points, inputs, sources = [], {}, {}
    for item in args.arrays:
        key, _, d = item.partition("=")
        ds = get_dataset(key, Path(d))
        cs_name, tb_name = f"{key}_capsweep.json", f"{key}_capsweep_twins_bootstrap.json"
        cs = json.loads((CANON / cs_name).read_text(encoding="utf-8"))
        tb = json.loads((CANON / tb_name).read_text(encoding="utf-8"))
        sources[cs_name], sources[tb_name] = sha256(CANON / cs_name), sha256(CANON / tb_name)
        for spec in ds.role("cap_N"):
            c = spec.cap
            s_name, w_cfg = f"S_weighted_mds{c:g}", f"weighted_mds{c:g}"
            if s_name not in tb["models"] or not ds.available(w_cfg):
                continue
            _log(f"[twin_shift:{key}] c={c:g}")
            ln_w = np.log(ds.spw(w_cfg))
            qw = ds.scores(w_cfg).astype(np.float32)
            q0 = ds.scores(spec.config).astype(np.float32)
            r = pair_ratio(qw, q0, ln_w)
            sat = float((qw >= 1.0).mean())
            del q0, qw
            m = cs["models"][s_name]
            s_raw = float(m["map_raw"]["map7_te"])
            inv = float(m["map_elkan_inversion_known_w"]["map7_te"])
            twin_raw = float(tb["models"][s_name]["point"]["twin_raw"])
            share = (inv - s_raw) / (twin_raw - s_raw) if twin_raw != s_raw else None
            points.append({
                "dataset": key, "cap": c, **r,
                "weighted_saturation_frac_exact_1": sat,
                "weighted_raw_map7_te": s_raw, "inversion_map7_te": inv, "twin_raw_map7_te": twin_raw,
                "twin_referenced_inversion_share": share,
            })
            for cfg in (w_cfg, spec.config):
                inputs[f"{key}/{cfg}/predictions.npz"] = sha256(ds.npz(cfg))
    paying = [p for p in points if p["twin_referenced_inversion_share"] is not None and p["twin_referenced_inversion_share"] >= SHARE_MIN]
    holds = all(p["ratio_median"] is not None and p["ratio_median"] >= RATIO_MIN and p["weighted_saturation_frac_exact_1"] == 0.0 for p in paying)
    res = {
        "points": points,
        "decision": {
            "rule": f"every pair with twin-referenced inversion share >= {SHARE_MIN} has ratio >= {RATIO_MIN} and no saturated cell -> Figure 2B axis = ratio, statement stays; otherwise the statement is removed",
            "pairs_with_share_at_least_rule": [f"{p['dataset']} c={p['cap']:g}" for p in paying],
            "holds": bool(holds and len(paying) > 0),
            "outcome": "axis_and_statement_stay" if (holds and paying) else ("statement_removed" if paying else "no_pair_pays_statement_removed"),
        },
        "_meta": {
            "generated_at": datetime.now(UTC).isoformat(), "k": K, "elapsed_sec": round(time.time() - t0, 1), "inputs": inputs, "source_files_sha256": sources,
            "definition": "ratio = median over labels of (median over test cells strictly inside (0,1) in both float32 arms of logit p_w - logit p_0) / ln w_j; share on the 70% evaluation split of the test-split protocol",
        },
    }
    atomic_write_json(args.out_dir / "twin_realized_shift.json", res)
    _log(f"wrote {args.out_dir / 'twin_realized_shift.json'}: outcome {res['decision']['outcome']}")


if __name__ == "__main__":
    main()
