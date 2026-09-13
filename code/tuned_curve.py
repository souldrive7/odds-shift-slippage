"""Tuned Instacart pair (ECIR revision, E7): the training curve of both arms at the stored checkpoints, and the
pre-registered choice of T* (docs/ecir_plan.md): the smallest checkpoint whose VALIDATION-period raw MAP@7 of
the unweighted arm is within 0.005 of the best checkpoint's. Test values are reported alongside but do not
enter the choice.

Usage:  python code/tuned_curve.py --arrays-dir <dir with unweighted_t200/ ... weighted_t600/>
Writes  artifacts/results/canonical/instacart_tuned_curve.json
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
from datasets import sha256  # noqa: E402
from run_experiment import K, atomic_write_json, map_at_k  # noqa: E402

EXP = Path(__file__).resolve().parents[1]
TOL = 0.005  # pre-registered tolerance on the validation-period raw MAP@7


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--arrays-dir", type=Path, required=True)
    ap.add_argument("--checkpoints", type=str, default="200,400,600")
    ap.add_argument("--out-dir", type=Path, default=EXP / "artifacts" / "results" / "canonical")
    args = ap.parse_args()
    t0 = time.time()
    ckpts = [int(c) for c in args.checkpoints.split(",")]
    curve: dict = {}
    inputs: dict = {}
    for k in ckpts:
        for arm, cfg in (("N", f"unweighted_t{k}"), ("S", f"weighted_t{k}")):
            p = args.arrays_dir / cfg / "predictions.npz"
            if not p.exists():
                print(f"missing {p}")
                continue
            with np.load(p) as z:
                row = {
                    "map7_va": map_at_k(z["Y_va"].astype(np.int8), z["p_va"].astype(np.float64)),
                    "map7_te_all": map_at_k(z["Y_te"].astype(np.int8), z["p_te"].astype(np.float64)),
                    "frac_exact_1_te": float((z["p_te"] >= 1.0).mean()),
                }
            meta = json.loads((args.arrays_dir / cfg / "run_meta.json").read_text(encoding="utf-8"))
            row["n_trees"] = meta["n_trees"]
            row["wall_sec_of_training_run"] = meta.get("wall_sec")
            curve.setdefault(str(k), {})[arm] = row
            inputs[f"instacart/{cfg}/predictions.npz"] = sha256(p)
            print(f"[tuned-curve] T={k} {arm}: va {row['map7_va']:.4f} te {row['map7_te_all']:.4f} sat {row['frac_exact_1_te']:.4f}", flush=True)
    n_va = {k: v["N"]["map7_va"] for k, v in curve.items() if "N" in v}
    t_star = None
    if n_va:
        best = max(n_va.values())
        t_star = min(int(k) for k, v in n_va.items() if v >= best - TOL)
    out = {
        "checkpoints": curve,
        "t_star": t_star,
        "rule": f"smallest checkpoint whose validation-period raw MAP@7 of the unweighted arm is within {TOL} of the best checkpoint's (pre-registered 2026-09-13, docs/ecir_plan.md)",
        "_meta": {"generated_at": datetime.now(UTC).isoformat(), "dataset": "instacart", "k": K, "elapsed_sec": round(time.time() - t0, 1), "inputs": inputs},
    }
    path = args.out_dir / "instacart_tuned_curve.json"
    atomic_write_json(path, out)
    print("wrote", path, "T* =", t_star)


if __name__ == "__main__":
    main()
