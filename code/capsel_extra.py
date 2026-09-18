#!/usr/bin/env python3
"""The descriptive arms of deviation C37: the initial-score 2x2 and the round budget, at the selected cap.

Neither enters the registered decision. They answer two objections that the registered design cannot:

  N0 completes the 2x2 of weight x initial score. W and N start at the unweighted prior; W0 starts at the
  weighted prior, which for w = n_-/n_+ is margin 0; N0 starts at that same non-prior point without the weight.
  Only with N0 can a shift of the twin's own start be told apart from the weight.

  The round budget asks whether a longer run lets the weight realize its shift: at c = 2 the budget T*eta*c is
  6 nat at T = 60, 30 at T = 300 and 60 at T = 600, against a largest log-weight of about 15.9.

Both arms of every pair are calibrated separately, per label with the prior fallback, under the paper's two
protocols, exactly as the registered analysis does.

  python code/capsel_extra.py --santander-dir <outputs_matched_pair> --extra-dir <outputs_capsel_extra>
      --capsel-dir <outputs_capsel_draws> --rounds-dirs <t300> <t600> --out artifacts/results/canonical/capsel_extra.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from capsel_draws import compare, load  # noqa: E402
from run_experiment import atomic_write_json  # noqa: E402

ROOT = HERE.parent


INPUTS: dict[str, str] = {}


def note_input(arm_dir: Path) -> None:
    """Hash the arm's predictions once, under a key that names the run and the arm."""
    key = f"{arm_dir.parent.name.removeprefix('outputs_')}/{arm_dir.name}/predictions.npz"
    if key in INPUTS:
        return
    h = hashlib.sha256()
    with open(arm_dir / "predictions.npz", "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    INPUTS[key] = h.hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--capsel-dir", type=Path, required=True, help="W, N and W0 at the selected cap")
    ap.add_argument("--extra-dir", type=Path, required=True, help="N0 arms (outputs_capsel_extra)")
    ap.add_argument("--rounds-dirs", type=Path, nargs="*", default=[], help="outputs_rounds_t300 outputs_rounds_t600")
    ap.add_argument("--prior-meta", type=Path, required=True)
    ap.add_argument("--customer-ids", type=Path, required=True)
    ap.add_argument("--canonical-dir", type=Path, default=None, help="released LightGBM arms (W and N at every cap)")
    ap.add_argument("--xgb-canonical-dir", type=Path, default=None, help="released XGBoost arms")
    ap.add_argument("--xgb-dir", type=Path, default=None, help="the XGBoost capsel directory (N at c=2, W0)")
    ap.add_argument("--xgb-extra-dir", type=Path, default=None, help="the XGBoost N0 directory")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    pm = json.loads(args.prior_meta.read_text(encoding="utf-8"))
    prior = np.array([d["n_pos"] for d in pm["per_label"]], dtype=np.float64) / float(pm["n_train"])
    rare = np.zeros(len(prior))
    rare[np.argsort(prior, kind="stable")[: len(prior) // 3]] = 1.0
    clusters = np.load(args.customer_ids)["te_ncodpers"]

    def pair(w_dir: Path, n_dir: Path, tag: str) -> dict:
        note_input(w_dir), note_input(n_dir)
        w, n = load(w_dir), load(n_dir)
        assert np.array_equal(w["Y_te"], n["Y_te"]), f"{tag}: label arrays differ"
        out = {}
        for proto in ("deployment", "test_split"):
            out[proto] = compare(w, n, prior, proto, clusters, rare, 42, False)
        return out

    res: dict = {"note": "descriptive, not registered (deviations C37); no registered decision uses these numbers"}

    # the 2x2 at the selected cap: every contrast that the four arms allow
    arms = {
        "W": args.capsel_dir / "weighted_mds2",
        "N": args.capsel_dir / "unweighted_mds2",
        "W0": args.capsel_dir / "weighted_bfa0_mds2",
        "N0": args.extra_dir / "unweighted_bfa0_mds2",
    }
    missing = [k for k, v in arms.items() if not (v / "predictions.npz").exists()]
    if missing:
        raise SystemExit(f"missing arms: {missing}")
    res["initial_score_2x2"] = {
        "N_minus_W": pair(arms["W"], arms["N"], "N-W"),
        "N0_minus_W0": pair(arms["W0"], arms["N0"], "N0-W0"),
        "W0_minus_W": pair(arms["W"], arms["W0"], "W0-W"),
        "N0_minus_N": pair(arms["N"], arms["N0"], "N0-N"),
    }
    # the same 2x2 at the other caps, at the square-root weight, and on the second library: one setting is not a
    # mechanism, so the question is whether the reading survives a change of cap, of weight and of learner
    variants: dict = {}
    canon = args.canonical_dir or args.capsel_dir
    for cap in ("1", "5"):
        w, n = canon / f"weighted_mds{cap}", canon / f"unweighted_mds{cap}"
        w0, n0 = args.extra_dir / f"weighted_bfa0_mds{cap}", args.extra_dir / f"unweighted_bfa0_mds{cap}"
        if all((d / "predictions.npz").exists() for d in (w, n, w0, n0)):
            variants[f"lgbm_c{cap}"] = {"N_minus_W": pair(w, n, f"c{cap}"), "N0_minus_W0": pair(w0, n0, f"c{cap}0")}
    sq, sq0 = args.extra_dir / "weighted_sqrt_mds2", args.extra_dir / "weighted_sqrt_bfa0_mds2"
    n_c2, n0_c2 = args.capsel_dir / "unweighted_mds2", args.extra_dir / "unweighted_bfa0_mds2"
    if all((d / "predictions.npz").exists() for d in (sq, sq0, n_c2, n0_c2)):
        variants["lgbm_sqrt_c2"] = {"N_minus_W": pair(sq, n_c2, "sqrt"), "N0_minus_W0": pair(sq0, n0_c2, "sqrt0")}
    if args.xgb_dir and args.xgb_extra_dir:
        xcanon = args.xgb_canonical_dir or args.xgb_dir
        w, n = xcanon / "weighted_mds2", args.xgb_dir / "unweighted_mds2"
        w0, n0 = args.xgb_dir / "weighted_bfa0_mds2", args.xgb_extra_dir / "unweighted_bfa0_mds2"
        if all((d / "predictions.npz").exists() for d in (w, n, w0, n0)):
            variants["xgb_c2"] = {"N_minus_W": pair(w, n, "xgb"), "N0_minus_W0": pair(w0, n0, "xgb0")}
    if variants:
        res["initial_score_variants"] = variants

    for v in arms.values():
        note_input(v)
    res["saturation"] = {
        k: float((np.load(v / "predictions.npz")["p_te"] == 1.0).mean()) for k, v in arms.items()
    }

    # the round budget: the same pair at more rounds
    rounds = {}
    for d in args.rounds_dirs:
        meta = json.loads((d / "weighted_mds2" / "run_meta.json").read_text(encoding="utf-8"))
        rounds[str(meta["n_trees"])] = pair(d / "weighted_mds2", d / "unweighted_mds2", d.name)
    if rounds:
        res["round_budget"] = rounds

    res["_meta"] = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "registration": "not registered, descriptive (deviations C37)",
        "protocols": "deployment (calibrators on the validation period, all test rows) and test split (30/70)",
        "bootstrap": {"B": 2000, "seed": 42, "unit": "customer"},
        "inputs": dict(sorted(INPUTS.items())),
    }
    atomic_write_json(args.out, res)
    two = res["initial_score_2x2"]
    for k, v in two.items():
        print(f"{k:14s} deployment {v['deployment']['delta']['point']:+.4f}  test-split {v['test_split']['delta']['point']:+.4f}")
    for name, v in res.get("initial_score_variants", {}).items():
        a, b = v["N_minus_W"]["deployment"]["delta"]["point"], v["N0_minus_W0"]["deployment"]["delta"]["point"]
        print(f"{name:14s} shared unweighted start {a:+.4f}  shared weighted start {b:+.4f}")
    for t, v in rounds.items():
        print(f"T={t:>3s}         deployment {v['deployment']['delta']['point']:+.4f}  test-split {v['test_split']['delta']['point']:+.4f}")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
