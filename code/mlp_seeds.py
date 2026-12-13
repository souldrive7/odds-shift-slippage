"""Seed replications of the shared-trunk MLP pairs (ECIR revision; new result file only).

The released MLP pairs are single stochastic runs (seed 42). This part reads additional runs of the same
trainer with other seeds (``outputs_mlp_seed<k>/<dataset>/{w1,wr}``) and reports, per seed, the ladder of
both arms on the test-split protocol (``run_experiment.ladder_block``: raw, per-label isotonic with every
fallback policy, pooled, inversion, saturation, within-label AUC), so that the spread across seeds of every
headline number of the MLP pairs is a number in the release.

Usage:  python code/mlp_seeds.py --dataset instacart_mlp --seed-dirs 42=<dir> 43=<dir> 44=<dir>
Writes  artifacts/results/canonical/{dataset}_seeds.json   (e.g. instacart_mlp_seeds.json)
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
from run_experiment import K, atomic_write_json, cal_split, ladder_block  # noqa: E402

EXP = Path(__file__).resolve().parents[1]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="instacart_mlp")
    ap.add_argument("--seed-dirs", nargs="+", required=True, help="<seed>=<arrays dir with w1/ and wr/>")
    ap.add_argument("--out-dir", type=Path, default=EXP / "artifacts" / "results" / "canonical")
    ap.add_argument("--merge-from", type=Path, default=None, help="a seeds JSON computed elsewhere (e.g. on the GPU host): its seeds and inputs are merged in")
    ap.add_argument("--merge-tagged", nargs="*", default=[], help="<label>=<json>: merged with the seed keys renamed to <seed>_<label> (e.g. cpu_pod=... for the same seed on another machine)")
    ap.add_argument("--out-name", type=str, default=None, help="output file name (default {dataset}_seeds.json)")
    args = ap.parse_args()
    t0 = time.time()
    seeds: dict = {}
    inputs: dict = {}
    y_ref = None
    if args.merge_from is not None:
        prev = json.loads(args.merge_from.read_text(encoding="utf-8"))
        seeds.update(prev["seeds"])
        inputs.update(prev["_meta"]["inputs"])
        print(f"[mlp-seeds] merged seeds {sorted(prev['seeds'])} from {args.merge_from.name}")
    for item in args.merge_tagged:
        label, path = item.split("=", 1)
        prev = json.loads(Path(path).read_text(encoding="utf-8"))
        for s, e in prev["seeds"].items():
            seeds[f"{s}_{label}"] = e
        inputs.update({k.replace("/seed", f"/{label}_seed", 1): v for k, v in prev["_meta"]["inputs"].items()})
        print(f"[mlp-seeds] merged tagged seeds {sorted(prev['seeds'])} as *_{label} from {Path(path).name}")
    for item in args.seed_dirs:
        seed, d = item.split("=", 1)
        ds = get_dataset(args.dataset, Path(d))
        y = ds.y("te")
        if y_ref is None:
            y_ref = y
        assert np.array_equal(y, y_ref), f"seed {seed}: test labels differ from the first seed"
        va, te = cal_split(len(y))
        pi_train = ds.pi_train
        entry: dict = {}
        for spec in (ds.S, ds.N):
            m = ds.meta(spec.config)
            assert int(m["random_state"]) == int(seed), (spec.config, m["random_state"], seed)
            q = ds.scores(spec.config)
            w_used = ds.spw(spec.config) if spec.role == "S" else None
            entry[spec.name] = ladder_block(spec.name, q, y, va, te, pi_train, w_used)
            entry[spec.name]["run_meta"] = {k: m.get(k) for k in ("generated_at", "device", "epochs", "hidden", "lr", "weight_decay", "batch_size", "total_fit_sec")}
            inputs[f"{ds.key}/seed{seed}/{spec.config}/predictions.npz"] = sha256(ds.npz(spec.config))
            del q
        seeds[str(seed)] = entry
        print(f"[mlp-seeds:{ds.key}] seed {seed}: S raw {entry[ds.S.name]['raw']['map7_te']:.4f} N raw {entry[ds.N.name]['raw']['map7_te']:.4f} S pl-iso {entry[ds.S.name]['per_label_iso_prior']['map7_te']:.4f}", flush=True)
    keys = [("raw", "map7_te"), ("per_label_iso_prior", "map7_te"), ("elkan_inversion_known_w", "map7_all"), ("saturation", "frac_exact_1")]
    spread = {}
    for arm in ("S_mlp_posweight", "N_mlp_unweighted"):
        spread[arm] = {}
        for a, b in keys:
            vals = [seeds[s][arm][a][b] for s in seeds if s.isdigit() and a in seeds[s][arm] and b in seeds[s][arm][a]]  # the spread is over seeds, not machines
            if vals:
                spread[arm][f"{a}.{b}"] = {"min": float(min(vals)), "max": float(max(vals)), "n_seeds": len(vals)}
    out = {
        "seeds": seeds,
        "spread": spread,
        "_meta": {"generated_at": datetime.now(UTC).isoformat(), "dataset": args.dataset, "k": K, "elapsed_sec": round(time.time() - t0, 1), "inputs": inputs, "note": "seed replications of the MLP pair; seed 42 is the released pair, the others were trained with --device cuda on a second host"},
    }
    path = args.out_dir / (args.out_name or f"{args.dataset}_seeds.json")
    atomic_write_json(path, out)
    print("wrote", path, "seeds:", sorted(seeds))


if __name__ == "__main__":
    main()
