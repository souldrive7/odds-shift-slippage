"""Deviation C79: descriptive forensic diagnostics of the bibtex reversal and an independent recomputation of PREREG_v13 (a).

Written 2026-09-30, after the openings of C73 and C78; decides nothing and replaces no registered or planned result.
Reads only existing prediction arrays (PREREG_v4 W/W0/N, PREREG_v11 N0, PREREG_v13 halves) and run_meta files; trains nothing.
For each benchmark, budget (B60, B*), sample (full, h0..h4, k0, k1) and pair, it recomputes with capsel_draws.compare
(deployment protocol, per-label isotonic with the prior fallback, K = 7, row bootstrap, seed 42) the weighted-role arm
minus the twin on calibrated and raw MAP@7 and rare-tercile recall@7, each arm's calibration gain (calibrated minus raw)
and the number of fallback (dead) labels; and, per sample, the labels without a positive in the fit rows and the label
prevalences (from run_meta). The five overlapping draws and the two halves are reported separately, never pooled.

    python scripts/forensic_v13.py --v4 <mulan outputs> --v11 <outputs_v11> --v13 <outputs_v13> --out <file.json>
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import capsel_draws as cd  # noqa: E402
import factorial_analysis as fa  # noqa: E402

CELLS = {  # PREREG_v13 section 1: (cap, trees) per budget and arm
    "corel5k": {"B60": {"w": ("1", 60), "w0": ("inf", 60), "n": ("2", 60), "n0": ("1", 60)}, "Bstar": {"w": ("2", 600), "w0": ("5", 600), "n": ("2", 60), "n0": ("1", 60)}},
    "bibtex": {"B60": {"w": ("5", 60), "w0": ("1", 60), "n": ("5", 60), "n0": ("inf", 60)}, "Bstar": {"w": ("0.7", 300), "w0": ("0.7", 180), "n": ("0.7", 480), "n0": ("inf", 120)}},
    "corel16k": {"B60": {"w": ("1", 60), "w0": ("inf", 60), "n": ("2", 60), "n0": ("2", 60)}, "Bstar": {"w": ("5", 600), "w0": ("1", 600), "n": ("2", 60), "n0": ("2", 60)}},
    "enron": {"B60": {"w": ("5", 60), "w0": ("5", 60), "n": ("2", 60), "n0": ("2", 60)}, "Bstar": {"w": ("0.7", 180), "w0": ("0.7", 300), "n": ("2", 60), "n0": ("2", 60)}},
}
SAMPLES = ("full", "h0", "h1", "h2", "h3", "h4", "k0", "k1")
# pairs: (label, weighted-role arm, its cell owner, twin arm, its cell owner); "W0 at N0's cell" etc.
PAIRS = (("W0-N0 own", "w0", "w0", "n0", "n0"), ("W0-N0 at W0's cell", "w0", "w0", "n0", "w0"), ("W0-N0 at N0's cell", "w0", "n0", "n0", "n0"),
         ("W-N own", "w", "w", "n", "n"), ("N0-N own", "n0", "n0", "n", "n"), ("W0-W own", "w0", "w0", "w", "w"))


def cell_dir(roots: dict, ds: str, arm: str, cap: str, trees: int, sample: str) -> Path:
    base = roots["v13"] if sample.startswith("k") else (roots["v11"] if arm == "n0" else roots["v4"])
    return base / ds / f"fx_{arm}_c{cap}_{sample}" / f"T{trees}"


def label_support(roots: dict, ds: str, sample: str) -> dict | None:
    """From the N (or, for halves, any) configuration's run_meta: labels without a positive, and prevalences."""
    base = roots["v13"] if sample.startswith("k") else roots["v4"]
    metas = sorted((base / ds).glob(f"fx_*_{sample}/run_meta.json"))
    if not metas:
        return None
    m = json.loads(metas[0].read_text(encoding="utf-8"))
    n_pos = np.array([r["n_pos"] for r in m["per_label"]], dtype=float)
    n = float(m.get("n_train") or m.get("n_fit") or 0) or None
    return {"n_labels_without_positive": int((n_pos == 0).sum()), "n_pos": n_pos.astype(int).tolist(), "n_rows": n}


EXPECTED = {"w": (True, True), "w0": (True, False), "n": (False, True), "n0": (False, False)}  # (weighted, boost_from_average)


def integrity(roots: dict, ds: str) -> dict:
    """PREREG_v13 (a) configurations: completeness, plan, arm settings, one mask per half shared by every arm, halves
    that partition the fit rows (row counts add up to the full-data fit)."""
    full_n = json.loads((roots["v4"] / ds / "fx_n_cinf_full" / "run_meta.json").read_text(encoding="utf-8"))["n_train"]
    need = sorted({(arm, cap) for cells in CELLS[ds].values() for arm, (cap, _t) in cells.items()})
    rep: dict = {"missing": [], "bad_arm_settings": [], "plans": set(), "masks": {}, "n_train": {}}
    for k in ("k0", "k1"):
        masks, ns = set(), set()
        for arm, cap in need:
            f = roots["v13"] / ds / f"fx_{arm}_c{cap}_{k}" / "T600" / "run_meta.json"
            if not f.exists():
                rep["missing"].append(f.parent.parent.name)
                continue
            m = json.loads(f.read_text(encoding="utf-8"))
            if (bool(m["weighted"]), bool(m["boost_from_average"])) != EXPECTED[arm]:
                rep["bad_arm_settings"].append(f.parent.parent.name)
            rep["plans"].add((m.get("provenance") or {}).get("plan"))
            masks.add((m.get("provenance") or {}).get("train_mask_sha256"))
            ns.add(m["n_train"])
        rep["masks"][k] = sorted(x for x in masks if x)
        rep["n_train"][k] = sorted(ns)
    rep["plans"] = sorted(x for x in rep["plans"] if x)
    one_mask = all(len(v) == 1 for v in rep["masks"].values()) and rep["masks"]["k0"] != rep["masks"]["k1"]
    partition = all(len(v) == 1 for v in rep["n_train"].values()) and rep["n_train"]["k0"][0] + rep["n_train"]["k1"][0] == full_n
    rep["full_n_train"] = full_n
    rep["verdict"] = "PASS" if not rep["missing"] and not rep["bad_arm_settings"] and one_mask and partition and rep["plans"] == ["prereg/PREREG_v13_halves.md"] else "HOLD"
    return rep


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--v4", type=Path, required=True)
    ap.add_argument("--v11", type=Path, required=True)
    ap.add_argument("--v13", type=Path, required=True)
    ap.add_argument("--datasets", default=",".join(CELLS))
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    roots = {"v4": a.v4, "v11": a.v11, "v13": a.v13}
    out: dict = {"note": __doc__.splitlines()[0], "datasets": {}}
    for ds in a.datasets.split(","):
        prior = fa.load_prior(a.v4 / ds / "fx_n_cinf_full" / "run_meta.json")
        rare = fa.rare_tercile_mask(prior)
        res: dict = {"integrity": integrity(roots, ds), "support": {s: label_support(roots, ds, s) for s in SAMPLES}, "pairs": {}}
        for bud, cells in CELLS[ds].items():
            for lab, wa, wo, na, no in PAIRS:
                key = f"{bud} | {lab}"
                res["pairs"][key] = {}
                for s in SAMPLES:
                    pw = cell_dir(roots, ds, wa, *cells[wo], s)
                    pn = cell_dir(roots, ds, na, *cells[no], s)
                    if not (pw / "predictions.npz").exists() or not (pn / "predictions.npz").exists():
                        res["pairs"][key][s] = {"available": False, "missing": [str(p.parent.name) for p in (pw, pn) if not (p / "predictions.npz").exists()]}
                        continue
                    w, n = cd.load(pw), cd.load(pn)
                    c = cd.compare(w, n, prior, "deployment", np.arange(len(w["Y_te"])), rare, 42, False)
                    A = c["arms"]
                    rare_cal = None if A["W_cal"]["rare_tercile_recall7"] is None else A["W_cal"]["rare_tercile_recall7"] - A["N_cal"]["rare_tercile_recall7"]
                    rare_raw = None if A["W_raw"]["rare_tercile_recall7"] is None else A["W_raw"]["rare_tercile_recall7"] - A["N_raw"]["rare_tercile_recall7"]
                    res["pairs"][key][s] = {
                        "available": True, "cells": [pw.parent.name + "/" + pw.name, pn.parent.name + "/" + pn.name],
                        "map_cal": -c["delta"]["point"], "map_cal_ci95": [-c["delta"]["ci95"][1], -c["delta"]["ci95"][0]],
                        "map_raw": A["W_raw"]["map7"] - A["N_raw"]["map7"], "rare_cal": rare_cal, "rare_raw": rare_raw,
                        "cal_gain_weighted_role": A["W_cal"]["map7"] - A["W_raw"]["map7"], "cal_gain_twin": A["N_cal"]["map7"] - A["N_raw"]["map7"],
                        "dead_labels": [c["n_dead_W"], c["n_dead_N"]], "n_rows": c["n_rows_with_positives"],
                    }
        out["datasets"][ds] = res
        print(f"{ds} done", flush=True)
    a.out.write_text(json.dumps(out, indent=1), encoding="utf-8", newline="\n")
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
