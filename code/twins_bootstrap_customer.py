"""Customer-cluster intervals for the capped twin comparisons on Santander (descriptive; new result file only).

``twins_bootstrap.py`` resamples evaluation rows. Santander's rows are customer-months, so a customer contributes
several rows; this script repeats the three paired differences of that file (twin raw - weighted raw, twin
per-label-isotonic - weighted per-label-isotonic, twin raw - weighted per-label-isotonic; 70% evaluation split of the
test-split protocol, the same calibration rows and calibrator) and resamples whole customers instead (B draws,
seed 42). Both trained models and both fitted calibrators are held fixed. The point values must reproduce those of
``{dataset}_capsweep_twins_bootstrap.json``. Instacart has one row per user, so its row bootstrap already resamples
users and is not repeated. Not registered; added 2026-09-21 (deviation C41 (q)).

Usage:  python code/twins_bootstrap_customer.py --dataset santander --arrays-dir <dir> --customer-ids <npz with te_ncodpers>
Writes  artifacts/results/canonical/{dataset}_capsweep_twins_bootstrap_customer.json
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
from slippage_bootstrap import cluster_ci  # noqa: E402

EXP = Path(__file__).resolve().parents[1]
DIFFS = (
    ("twin_raw_minus_S_raw", "twin_raw", "S_raw"),
    ("twin_per_label_iso_prior_minus_S_per_label_iso_prior", "twin_per_label_iso_prior", "S_per_label_iso_prior"),
    ("twin_raw_minus_S_per_label_iso_prior", "twin_raw", "S_per_label_iso_prior"),
)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="santander")
    ap.add_argument("--arrays-dir", type=Path, required=True)
    ap.add_argument("--customer-ids", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, default=EXP / "artifacts" / "results" / "canonical")
    ap.add_argument("--B", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    ds = get_dataset(args.dataset, args.arrays_dir)
    tb = json.loads((args.out_dir / f"{ds.key}_capsweep_twins_bootstrap.json").read_text(encoding="utf-8"))
    pinned = dict(tb["_meta"].get("inputs", {}))
    t0 = time.time()
    y = ds.y("te")
    va, te = cal_split(len(y))
    keep = y[te].sum(1) > 0
    ids = np.load(args.customer_ids)["te_ncodpers"]
    assert len(ids) == len(y), (len(ids), len(y))
    clusters = ids[te][keep]
    pi_train = ds.pi_train
    out_models: dict = {}
    inputs: dict = {}
    for spec in ds.role("cap_N"):
        c = spec.cap
        s_cfg = f"weighted_mds{c:g}"
        s_name = f"S_{s_cfg}"
        if s_name not in tb["models"]:
            continue
        print(f"[twins-bootstrap-customer:{ds.key}] cap {c:g}", flush=True)
        for cfg in (spec.config, s_cfg):
            h = sha256(ds.npz(cfg))
            key = f"{ds.key}/{cfg}/predictions.npz"
            assert pinned.get(key) == h, (key, "array differs from the one the row bootstrap pinned")
            inputs[key] = h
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
        assert len(rows["twin_raw"]) == len(clusters)
        ref = tb["models"][s_name]
        entry = {"cap": float(c), "twin_config": spec.config, "weighted_config": s_cfg, "differences": {}, "row_bootstrap_reference": {}}
        for name, a, b in DIFFS:
            ci = cluster_ci(rows[a] - rows[b], clusters, args.B, np.random.default_rng(args.seed))
            assert abs(ci["point"] - ref["differences"][name]["point"]) < 1e-9, (c, name)
            entry["differences"][name] = ci
            entry["row_bootstrap_reference"][name] = ref["differences"][name]
        out_models[s_name] = entry
        print("  calibrated gap:", entry["differences"]["twin_per_label_iso_prior_minus_S_per_label_iso_prior"], "row:", ref["differences"]["twin_per_label_iso_prior_minus_S_per_label_iso_prior"]["ci95"], flush=True)
    out = {
        "models": out_models,
        "_meta": {
            "generated_at": datetime.now(UTC).isoformat(),
            "dataset": ds.key,
            "learner": ds.learner,
            "k": K,
            "B": args.B,
            "seed": args.seed,
            "n_rows_with_positives_te": int(len(clusters)),
            "n_customers": int(len(np.unique(clusters))),
            "customer_ids": {"file": args.customer_ids.name, "sha256": sha256(args.customer_ids)},
            "elapsed_sec": round(time.time() - t0, 1),
            "inputs": inputs,
            "note": "descriptive, not registered (2026-09-21, deviation C41 (q)): the paired differences of the row bootstrap file with whole customers resampled; trained models and fitted calibrators fixed; point values reproduce the row bootstrap file",
        },
    }
    path = args.out_dir / f"{ds.key}_capsweep_twins_bootstrap_customer.json"
    atomic_write_json(path, out)
    print("wrote", path)


if __name__ == "__main__":
    main()
