"""The other top-K measures of the registered replication, read per draw (descriptive; the reading is fixed before T_a).

DESCRIPTIVE AND NOT REGISTERED. The registered analysis (``capsel_draws.py``) decides on MAP@7 alone, and that does
not change. For every draw it also writes, for the two identically calibrated arms, precision@7, recall@7, NDCG@7 and
the recall@7 of the rare-label tercile (``summarize``), which no registered rule reads. This script fixes, before
T_a = 2026-09-24T03:00Z and with no draw read, what is reported from them, so that the reading cannot be chosen
after the values are seen (docs/ecir_capsel_analysis_runbook.md, section 2d):

  for each setting, each protocol and each of the four measures, the per-draw difference twin minus weighted
  (calibrated arms), its minimum, median and maximum over the draws the registered analysis kept, the number of
  draws in which it is positive and negative, and the number of draws in which its sign agrees with the sign of
  the MAP@7 difference of the same draw.

Point differences only: no interval, no test, no category, no margin. Whatever the counts are, they are reported.
It reads one file, the registered result of the setting, and refuses to read it before T_a.
``--self-test`` reads nothing: it runs the same function on a synthetic result built in memory.

Usage (after T_a, after the registered analysis of the setting):
  python code/capsel_secondary_metrics.py --registered-result artifacts/results/canonical/santander_lgbm_capsel_draws.json
Writes artifacts/results/canonical/<setting>_draw_secondary_metrics.json (a new file; nothing else is touched).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import UTC, datetime
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_experiment import atomic_write_json  # noqa: E402

EXP = Path(__file__).resolve().parents[1]
T_A = datetime(2026, 9, 24, 3, 0, 0, tzinfo=UTC)
MEASURES = ("p7", "r7", "ndcg7", "rare_tercile_recall7")
SUFFIX = "_capsel_draws.json"


def sign(x: float) -> int:
    return (x > 0) - (x < 0)


def read(result: dict) -> dict:
    """The fixed reading, for both protocols of one registered result."""
    out: dict = {}
    for proto, draws in result["draws"].items():
        kept = [str(s) for s in result["summary_A"][proto]["draws"]]
        rec: dict = {"draws": kept}
        d_map = {s: draws[s]["arms"]["N_cal"]["map7"] - draws[s]["arms"]["W_cal"]["map7"] for s in kept}
        for m in MEASURES:
            diffs = {}
            for s in kept:
                a, b = draws[s]["arms"]["N_cal"].get(m), draws[s]["arms"]["W_cal"].get(m)
                if a is not None and b is not None:
                    diffs[s] = a - b
            if not diffs:
                rec[m] = {"n": 0}
                continue
            v = np.array(list(diffs.values()), dtype=np.float64)
            rec[m] = {
                "twin_minus_weighted_per_draw": diffs,
                "n": int(len(v)), "min": float(v.min()), "median": float(np.median(v)), "max": float(v.max()),
                "n_positive": int((v > 0).sum()), "n_negative": int((v < 0).sum()),
                "n_sign_agrees_with_map7": int(sum(sign(diffs[s]) == sign(d_map[s]) for s in diffs)),
            }
        rec["map7_twin_minus_weighted_per_draw"] = d_map
        out[proto] = rec
    return out


def self_test() -> None:
    arms = lambda n, w: {"arms": {"N_cal": n, "W_cal": w}}  # noqa: E731
    base = {"map7": 0.80, "p7": 0.17, "r7": 0.97, "ndcg7": 0.85, "rare_tercile_recall7": 0.5}
    draws = {
        "0": arms({**base, "map7": 0.82}, {**base, "p7": 0.16, "r7": 0.98, "ndcg7": 0.84}),                  # map +, p +, r -, ndcg +
        "1": arms({**base, "map7": 0.79}, {**base, "p7": 0.18, "r7": 0.96, "ndcg7": 0.86}),                  # map -, p -, r +, ndcg -
        "2": arms({**base, "map7": 0.81, "rare_tercile_recall7": None}, {**base, "p7": 0.17, "r7": 0.97}),   # map +, ties elsewhere
    }
    got = read({"draws": {"deployment": draws}, "summary_A": {"deployment": {"draws": [0, 1, 2]}}})["deployment"]
    assert got["p7"]["n_positive"] == 1 and got["p7"]["n_negative"] == 1 and got["p7"]["n_sign_agrees_with_map7"] == 2, got["p7"]
    assert got["r7"]["n_sign_agrees_with_map7"] == 0 and got["ndcg7"]["n_sign_agrees_with_map7"] == 2, (got["r7"], got["ndcg7"])
    assert got["rare_tercile_recall7"]["n"] == 2, got["rare_tercile_recall7"]
    print("self-test passed; nothing was read and nothing was written")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--registered-result", type=Path)
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--out-dir", type=Path, default=EXP / "artifacts" / "results" / "canonical")
    args = ap.parse_args()
    if args.self_test:
        self_test()
        return
    now = datetime.now(UTC)
    if now < T_A:
        sys.exit(f"refused: capped draws may not be analysed before T_a = {T_A.isoformat()} (PREREG_v2_capsel section 9)")
    assert args.registered_result is not None and args.registered_result.name.endswith(SUFFIX), "--registered-result <setting>_capsel_draws.json"
    setting = args.registered_result.name[: -len(SUFFIX)]
    raw = args.registered_result.read_bytes()
    out = {
        "protocols": read(json.loads(raw.decode("utf-8"))),
        "_meta": {
            "generated_at": now.isoformat(),
            "setting": setting,
            "source": {"file": args.registered_result.name, "sha256": hashlib.sha256(raw).hexdigest()},
            "status": "descriptive; not registered; the reading was committed before T_a with no draw read",
            "definition": "twin minus weighted, both arms calibrated per label with the prior fallback, as written by capsel_draws.summarize; point differences only",
        },
    }
    dest = args.out_dir / f"{setting}_draw_secondary_metrics.json"
    assert not dest.exists(), f"{dest} exists: a new file only"
    atomic_write_json(dest, out)
    for proto, rec in out["protocols"].items():
        for m in MEASURES:
            if rec[m].get("n"):
                print(f"{setting} {proto} {m}: twin ahead in {rec[m]['n_positive']} of {rec[m]['n']} draws, sign agrees with MAP@7 in {rec[m]['n_sign_agrees_with_map7']}")
    print("wrote", dest)


if __name__ == "__main__":
    main()
