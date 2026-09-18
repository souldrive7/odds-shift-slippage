#!/usr/bin/env python3
"""The paper's decision rule, read on the public benchmarks from the existing dose-response file.

For every MULAN learner cell the released ``mulan_dose_response.json`` already holds MAP@K after per-label
isotonic regression with the prior fallback for the unweighted arm (w = 1) and for the documented weight
(w = r), fitted on the same calibration rows. That is the comparison Recipe (2) asks for, so the decision can
be read on 55 cells without training anything: this script only re-aggregates that file.

Descriptive, not registered (prereg/deviations.md C37): the cells are single runs without intervals, and all of
them are uncapped, so they say what the decision looks like across datasets and learners, not what it is under
a cap. With --capped it reads the capped run instead, when that file exists.

  python code/mulan_twin_decision.py [--capped] [--out artifacts/results/canonical/mulan_twin_decision.json]
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from run_experiment import atomic_write_json  # noqa: E402

ROOT = HERE.parent
RES = ROOT / "artifacts" / "results" / "canonical"
KEY = "map_per_label_iso_prior"
EPS = 0.005


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", type=Path, default=RES / "mulan_dose_response.json")
    ap.add_argument("--out", type=Path, default=RES / "mulan_twin_decision.json")
    ap.add_argument("--eps", type=float, default=EPS)
    args = ap.parse_args()

    src = json.loads(args.source.read_text(encoding="utf-8"))
    cells, skipped = [], []
    for ds, d in src["datasets"].items():
        by_name = d["cells"]
        for learner in sorted({c.split("|")[0] for c in by_name}):
            one, weighted = by_name.get(f"{learner}|w=1"), by_name.get(f"{learner}|w=r")
            if not one or not weighted or KEY not in one or KEY not in weighted:
                skipped.append(f"{ds}|{learner}")
                continue
            cells.append({
                "dataset": ds,
                "learner": learner,
                "twin_cal": one[KEY],
                "weighted_cal": weighted[KEY],
                "delta": one[KEY] - weighted[KEY],
            })
    d = [c["delta"] for c in cells]
    twin = [c for c in cells if c["delta"] > args.eps]
    weight = [c for c in cells if c["delta"] < -args.eps]
    out = {
        "source": args.source.name,
        "eps": args.eps,
        "definition": "delta = MAP@K of the unweighted arm minus the weighted arm, both after per-label isotonic "
                      "regression with the prior fallback on the same calibration rows (the paper's decision protocol)",
        "n_cells": len(cells),
        "n_twin_ahead": len(twin),
        "n_weighted_ahead": len(weight),
        "n_within_eps": len(cells) - len(twin) - len(weight),
        "n_datasets_with_a_weighted_win": len({c["dataset"] for c in weight}),
        "max_twin_lead": max(d) if d else None,
        "max_weighted_lead": min(d) if d else None,
        "cells": sorted(cells, key=lambda c: c["delta"]),
        "skipped": skipped,
        "_meta": {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "note": "re-aggregation of an existing result file; no model was trained and no array was read",
            "registration": "not registered, descriptive (deviations C37)",
        },
    }
    atomic_write_json(args.out, out)
    print(f"{out['n_cells']} cells: twin ahead {out['n_twin_ahead']}, weighted ahead {out['n_weighted_ahead']}, "
          f"within {args.eps}: {out['n_within_eps']} -> {args.out}")


if __name__ == "__main__":
    main()
