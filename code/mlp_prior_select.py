"""T1 of the ECIR revision (docs/ecir_plan.md, pre-registered 2026-09-15): the learning rate of the
prior-initialized MLP pair (configs w1p / wrp) and the pre-registered outcome.

  select   For every candidate arrays dir (one per learning rate, each holding w1p/ and wrp/), the unweighted
           arm's raw MAP@7 on the validation period (p_va, Y_va). The best wins; ties go to the first listed.
           Also records each arm's last training loss against the prevalence-only loss.
  decide   Reads the ladder of the selected pair (``<dataset>_ladder.json``) and the released ladder
           (``<released>_ladder.json``) and applies the rule: outcome (a) if the unweighted raw MAP@7 on the
           evaluation rows is at least the popularity score + 0.010 and its within-label AUC exceeds 0.5,
           outcome (b) otherwise.

Both write (merging) ``artifacts/results/canonical/<dataset>_select.json``.

Usage:
  python code/mlp_prior_select.py select --dataset instacart_mlp_prior --lr-dirs 0.001=<dir> 0.0003=<dir>
  python code/run_experiment.py --dataset instacart_mlp_prior --part ladder --arrays-dir <selected dir>
  python code/mlp_prior_select.py decide --dataset instacart_mlp_prior --released instacart_mlp
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from datasets import get_dataset, sha256  # noqa: E402
from run_experiment import OUT_DIR, _log, atomic_write_json, map_at_k  # noqa: E402

POP_MARGIN = 0.010
AUC_MIN = 0.5


def prevalence_only_loss(meta: dict) -> float:
    """Mean unweighted BCE of the constant predictor at each label's training prevalence (all labels)."""
    n = int(meta["n_train"])
    n_pos = np.asarray(meta.get("n_pos_per_label_all") or [d["n_pos"] for d in meta["per_label"]], dtype=np.float64)
    p = np.clip(n_pos / n, 1e-12, 1 - 1e-12)
    return float(np.mean(-(p * np.log(p) + (1 - p) * np.log(1 - p))))


def cmd_select(args: argparse.Namespace) -> dict:
    t0 = time.time()
    rows, inputs = [], {}
    for item in args.lr_dirs:
        lr, _, d = item.partition("=")
        ds = get_dataset(args.dataset, Path(d))
        row: dict = {"lr": lr, "arrays_dir": Path(d).name}
        y = ds.y("va")
        for spec in (ds.N, ds.S):
            meta = ds.meta(spec.config)
            if abs(float(meta["lr"]) - float(lr)) > 1e-12:
                raise SystemExit(f"{d}/{spec.config}: run_meta lr {meta['lr']} is not {lr}")
            if not str(meta.get("bias_init", "")).startswith("prior"):
                raise SystemExit(f"{d}/{spec.config}: run_meta bias_init is {meta.get('bias_init')!r}, not prior")
            row[spec.name] = {
                "config": spec.config,
                "raw_map7_va": map_at_k(y, ds.scores(spec.config, "va")),
                "last_epoch_loss": meta["epoch_losses"][-1],
            }
            inputs[f"{args.dataset}@lr{lr}/{spec.config}/predictions.npz"] = sha256(ds.npz(spec.config))
        row["prevalence_only_loss"] = prevalence_only_loss(ds.meta(ds.N.config))
        rows.append(row)
        _log(f"lr {lr}: unweighted raw MAP@7 (validation) {row[ds.N.name]['raw_map7_va']:.4f}, weighted {row[ds.S.name]['raw_map7_va']:.4f}")
    n_name = get_dataset(args.dataset, Path(args.lr_dirs[0].partition("=")[2])).N.name
    best = max(r[n_name]["raw_map7_va"] for r in rows)
    selected = next(r for r in rows if r[n_name]["raw_map7_va"] == best)  # ties: the first listed
    return {
        "rule": "learning rate = argmax of the unweighted arm's raw MAP@7 on the validation period; ties go to the first listed",
        "candidates": rows,
        "selected_lr": selected["lr"],
        "selected_arrays_dir": selected["arrays_dir"],
        "_meta": {"generated_at": datetime.now(UTC).isoformat(), "dataset": args.dataset, "inputs": inputs, "elapsed_sec": round(time.time() - t0, 1)},
    }


def cmd_decide(args: argparse.Namespace, res: dict) -> dict:
    lad = json.loads((OUT_DIR / f"{args.dataset}_ladder.json").read_text(encoding="utf-8"))
    rel = json.loads((OUT_DIR / f"{args.released}_ladder.json").read_text(encoding="utf-8"))
    lr = res["selected_lr"]
    for cfg in ("w1p", "wrp"):  # the ladder must be computed on the selected learning rate
        want = res["_meta"]["inputs"][f"{args.dataset}@lr{lr}/{cfg}/predictions.npz"]
        got = lad["_meta"]["inputs"][f"{args.dataset}/{cfg}/predictions.npz"]
        if want != got:
            raise SystemExit(f"{args.dataset}_ladder.json was not computed on the selected learning rate {lr} ({cfg})")
    n_new, n_rel = lad["N_mlp_unweighted"], rel["N_mlp_unweighted"]
    pop = lad["popularity_train_prevalence"]["map7_te"]
    raw = n_new["raw"]["map7_te"]
    auc = n_new["within_label_auc_mean_sub200k"]
    outcome = "a" if (raw >= pop + POP_MARGIN and auc > AUC_MIN) else "b"
    res["decision"] = {
        "rule": f"(a) unweighted raw MAP@7 >= popularity + {POP_MARGIN} and within-label AUC > {AUC_MIN}; (b) otherwise",
        "popularity_map7_te": pop,
        "popularity_map7_te_released": rel["popularity_train_prevalence"]["map7_te"],
        "unweighted_raw_map7_te": raw,
        "unweighted_within_label_auc": auc,
        "released_unweighted_raw_map7_te": n_rel["raw"]["map7_te"],
        "released_unweighted_within_label_auc": n_rel["within_label_auc_mean_sub200k"],
        "outcome": outcome,
        "decided_at": datetime.now(UTC).isoformat(),
    }
    _log(f"decision: raw {raw:.4f} vs popularity {pop:.4f} + {POP_MARGIN}; AUC {auc:.3f} -> outcome ({outcome})")
    return res


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=("select", "decide"))
    ap.add_argument("--dataset", default="instacart_mlp_prior")
    ap.add_argument("--lr-dirs", nargs="+", default=None, help="select: <lr>=<arrays dir with w1p/ and wrp/>, the released lr first")
    ap.add_argument("--released", default="instacart_mlp", help="decide: the dataset key of the released pair")
    args = ap.parse_args()
    out = OUT_DIR / f"{args.dataset}_select.json"
    if args.command == "select":
        if not args.lr_dirs:
            raise SystemExit("select needs --lr-dirs")
        res = cmd_select(args)
    else:
        res = cmd_decide(args, json.loads(out.read_text(encoding="utf-8")))
    atomic_write_json(out, res)
    _log(f"wrote {out}")


if __name__ == "__main__":
    main()
