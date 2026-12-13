"""The twin-referenced realized shift for the uncapped pairs (ECIR revision, descriptive extension of T4).

T4 (code/twin_shift.py, pre-registered) covers the capped weighted arms and their same-cap unweighted twins. Figure 2B
moves to the twin-referenced axis, and its message rests on the uncapped models as well: the headline LightGBM pairs
and the MLP pairs, whose twin is the uncapped unweighted model. This script applies the same per-label ratio
(code/twin_shift.py pair_ratio) to those pairs and reads raw, inversion and twin raw MAP@7 from the committed ladder
files, whose pinned input hashes must match the arrays used here. It is descriptive: no rule is attached, and the
registered T4 file is not changed.

For a saturated weighted arm the ratio is taken over the cells strictly inside (0, 1) in both arms, so the cells stored
at exactly 1.0 are excluded; the ratio then describes the unsaturated part of the model only.

Usage:  python code/twin_shift_uncapped.py --arrays santander=<dir> instacart=<dir> santander_mlp=<dir> instacart_mlp=<dir>
                                           [--out-dir <dir>]
Writes  <out-dir>/twin_realized_shift_uncapped.json (default artifacts/results/canonical)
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
from run_experiment import OUT_DIR, K, _log, atomic_write_json  # noqa: E402
from twin_shift import CANON, pair_ratio  # noqa: E402

import json  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arrays", nargs="+", required=True, help="<dataset key>=<arrays dir of the S and N configurations>")
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    args = ap.parse_args()
    t0 = time.time()
    points, inputs, sources = [], {}, {}
    for item in args.arrays:
        key, _, d = item.partition("=")
        ds = get_dataset(key, Path(d))
        lad_name = f"{key}_ladder.json"
        lad = json.loads((CANON / lad_name).read_text(encoding="utf-8"))
        sources[lad_name] = sha256(CANON / lad_name)
        s_spec, n_spec = ds.role("S")[0], ds.role("N")[0]
        pinned = lad["_meta"]["inputs"]
        for spec in (s_spec, n_spec):
            h = sha256(ds.npz(spec.config))
            inputs[f"{key}/{spec.config}/predictions.npz"] = h
            match = [v for k, v in pinned.items() if k.endswith(f"/{spec.config}/predictions.npz")]
            assert match and all(v == h for v in match), f"{key}/{spec.config}: arrays differ from those pinned in {lad_name}"
        _log(f"[twin_shift_uncapped:{key}] {s_spec.config} vs {n_spec.config}")
        ln_w = np.log(ds.spw(s_spec.config))
        qw = ds.scores(s_spec.config).astype(np.float32)
        q0 = ds.scores(n_spec.config).astype(np.float32)
        r = pair_ratio(qw, q0, ln_w)
        sat = float((qw >= 1.0).mean())
        del q0, qw
        S, N = lad[s_spec.name], lad[n_spec.name]
        s_raw = float(S["raw"]["map7_te"])
        inv = float(S["elkan_inversion_known_w"]["map7_te"])
        twin_raw = float(N["raw"]["map7_te"])
        points.append({
            "dataset": key, "cap": None, "weighted_config": s_spec.config, "twin_config": n_spec.config, **r,
            "weighted_saturation_frac_exact_1": sat,
            "weighted_raw_map7_te": s_raw, "inversion_map7_te": inv, "twin_raw_map7_te": twin_raw,
            "twin_referenced_inversion_share": (inv - s_raw) / (twin_raw - s_raw) if twin_raw != s_raw else None,
        })
    res = {
        "points": points,
        "_meta": {
            "generated_at": datetime.now(UTC).isoformat(), "k": K, "elapsed_sec": round(time.time() - t0, 1), "inputs": inputs,
            "source_files_sha256": sources,
            "definition": "as twin_realized_shift.json (T4), for the uncapped weighted arm against the uncapped unweighted model; "
                          "raw, inversion and twin raw MAP@7 on the 70% evaluation split from the committed ladder; descriptive, no rule",
        },
    }
    atomic_write_json(args.out_dir / "twin_realized_shift_uncapped.json", res)
    _log(f"wrote {args.out_dir / 'twin_realized_shift_uncapped.json'}: {len(points)} pairs")


if __name__ == "__main__":
    main()
