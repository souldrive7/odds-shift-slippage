"""Choosing the leaf-step cap on the validation period (ECIR revision, T6; docs/ecir_plan.md, pre-registered 2026-09-15).

For each learner with a cap sweep (Santander LightGBM, Santander XGBoost, Instacart LightGBM) the cap c in
{0.3, 0.7, 1, 2, 5} is chosen by the weighted arm's raw MAP@7 on the validation period (p_va, Y_va); ties go to the
smaller cap. Reported: the selected c, its raw and per-label isotonic (prior fallback) MAP@7 on the evaluation split
of the test-split protocol (from the committed cap sweep), and the same-cap unweighted twin difference with its paired
interval where a twin exists (from the committed twin-bootstrap file).

Pre-registered rule: Recipe (2) states this selection rule; if the selected arm is below its twin beyond the paired
interval (twin minus arm, both after the per-label calibrator, interval above zero), Recipe (2) recommends the twin.

Usage:  python code/cap_select.py --arrays santander=<dir> santander_xgb=<dir> instacart=<dir> [--out-dir <dir>]
Writes  <out-dir>/cap_select_validation.json (default artifacts/results/canonical)
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from datasets import get_dataset, sha256  # noqa: E402
from run_experiment import OUT_DIR, K, _log, atomic_write_json, map_at_k  # noqa: E402

CANON = HERE.parent / "artifacts" / "results" / "canonical"
GRID = (0.3, 0.7, 1.0, 2.0, 5.0)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arrays", nargs="+", required=True, help="<dataset key>=<arrays dir with weighted_mds*/>")
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    args = ap.parse_args()
    t0 = time.time()
    res: dict = {"learners": {}}
    inputs, sources = {}, {}
    for item in args.arrays:
        key, _, d = item.partition("=")
        ds = get_dataset(key, Path(d))
        cs_name, tb_name = f"{key}_capsweep.json", f"{key}_capsweep_twins_bootstrap.json"
        cs = json.loads((CANON / cs_name).read_text(encoding="utf-8"))
        tb = json.loads((CANON / tb_name).read_text(encoding="utf-8"))
        sources[cs_name], sources[tb_name] = sha256(CANON / cs_name), sha256(CANON / tb_name)
        y_va = ds.y("va")
        grid = {}
        for c in GRID:
            cfg = f"weighted_mds{c:g}"
            if not ds.available(cfg):
                raise SystemExit(f"{key}: {cfg} arrays missing in {d}")
            _log(f"[cap_select:{key}] {cfg}")
            grid[f"{c:g}"] = map_at_k(y_va, ds.scores(cfg, "va"))
            inputs[f"{key}/{cfg}/predictions.npz"] = sha256(ds.npz(cfg))
        best = max(grid.values())
        c_sel = next(c for c in GRID if grid[f"{c:g}"] == best)  # ties: the smaller cap
        s_name = f"S_weighted_mds{c_sel:g}"
        m = cs["models"][s_name]
        entry: dict = {
            "validation_raw_map7_by_cap": grid,
            "selected_cap": c_sel,
            "selected_test_raw_map7_te": m["map_raw"]["map7_te"],
            "selected_test_per_label_iso_prior_map7_te": m["map_per_label_iso_prior"]["map7_te"],
        }
        twin = tb["models"].get(s_name)
        if twin is not None:
            dpl = twin["differences"]["twin_per_label_iso_prior_minus_S_per_label_iso_prior"]
            entry["twin"] = {
                "twin_per_label_iso_prior_minus_arm_per_label_iso_prior": dpl,
                "twin_raw_minus_arm_per_label_iso_prior": twin["differences"]["twin_raw_minus_S_per_label_iso_prior"],
                "twin_per_label_iso_prior_map7_te": twin["point"]["twin_per_label_iso_prior"],
            }
            entry["recommend_twin"] = bool(dpl["ci95"][0] > 0)
        else:
            entry["twin"] = None
            entry["recommend_twin"] = None
        res["learners"][key] = entry
    res["decision"] = {
        "rule": "Recipe (2) states the validation-period selection; it recommends the unweighted twin wherever the twin (after the per-label calibrator) beats the selected calibrated arm with a paired interval above zero",
        "recommend_twin_for": [k for k, v in res["learners"].items() if v["recommend_twin"]],
        "no_twin_at_selected_cap": [k for k, v in res["learners"].items() if v["recommend_twin"] is None],
    }
    res["_meta"] = {"generated_at": datetime.now(UTC).isoformat(), "k": K, "elapsed_sec": round(time.time() - t0, 1), "inputs": inputs, "source_files_sha256": sources, "grid": list(GRID), "tie_rule": "smaller cap"}
    atomic_write_json(args.out_dir / "cap_select_validation.json", res)
    selected = {k: v["selected_cap"] for k, v in res["learners"].items()}
    _log(f"wrote {args.out_dir / 'cap_select_validation.json'}: selected caps {selected}")


if __name__ == "__main__":
    main()
