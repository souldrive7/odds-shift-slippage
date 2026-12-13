"""P4 of prereg/PREREG_v1.md section 5: the odds-shift share over the 90% train-row draws, as a range.

For each available draw s the weighted and unweighted arms of that draw give
  share_s = (N_raw - whatif_s) / (N_raw - S_raw),  whatif_s = sigmoid(logit N_s + ln w_s),
the same what-if device as part_whatif, evaluated on all test rows. The released draws are 0-2; P4 adds 3-5.
santander_seeds.json is not touched: its macros are frozen at v0.4.1.

Usage:  python code/odds_share_draws.py --arrays-dir <outputs_matched_pair> [--out-dir <dir>]
Writes  <out-dir>/santander_odds_share_draws.json
"""

from __future__ import annotations

import argparse
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from datasets import get_dataset, sha256  # noqa: E402
from run_experiment import OUT_DIR, K, _log, atomic_write_json, logit, map_at_k, sigmoid  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arrays-dir", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    args = ap.parse_args()
    t0 = time.time()
    ds = get_dataset("santander", args.arrays_dir)
    y = ds.y("te")
    draws, inputs = [], {}
    for s in range(6):
        cs, cn = f"weighted_sub{s}", f"unweighted_sub{s}"
        if not (ds.available(cs) and ds.available(cn)):
            continue
        _log(f"[p4] draw {s}")
        S, N = ds.scores(cs), ds.scores(cn)
        w = ds.spw(cs)
        n_raw, s_raw = map_at_k(y, N), map_at_k(y, S)
        whatif = map_at_k(y, sigmoid(logit(N) + np.log(w)))
        loss = n_raw - s_raw
        draws.append({
            "draw": s, "n_train": int(ds.meta(cs)["n_train"]),
            "N_raw": n_raw, "S_raw": s_raw, "whatif": whatif,
            "odds_shift_share": (n_raw - whatif) / loss if loss > 0 else None,
        })
        for c in (cs, cn):
            inputs[f"santander/{c}/predictions.npz"] = sha256(ds.npz(c))
        del S, N
    shares = [d["odds_shift_share"] for d in draws if d["odds_shift_share"] is not None]
    res = {
        "draws": draws,
        "odds_shift_share": {
            "n_draws": len(shares),
            "min": float(min(shares)) if shares else None,
            "max": float(max(shares)) if shares else None,
            "mean": float(np.mean(shares)) if shares else None,
            "sd": float(np.std(shares, ddof=1)) if len(shares) > 1 else None,
        },
        "_meta": {
            "generated_at": datetime.now(UTC).isoformat(), "dataset": "santander", "k": K,
            "elapsed_sec": round(time.time() - t0, 1), "inputs": inputs,
            "definition": "share = (N_raw - whatif)/(N_raw - S_raw) per draw, MAP@7 on all test rows; "
                          "registered in prereg/PREREG_v1.md section 5 (P4), descriptive",
        },
    }
    atomic_write_json(args.out_dir / "santander_odds_share_draws.json", res)
    rng = res["odds_shift_share"]
    _log(f"wrote {args.out_dir / 'santander_odds_share_draws.json'}: {rng['n_draws']} draws, share {rng['min']} to {rng['max']}")


if __name__ == "__main__":
    main()
