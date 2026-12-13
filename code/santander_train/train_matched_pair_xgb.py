#!/usr/bin/env python3
"""Matched XGBoost pair on Santander: the LightGBM matched pair of train_matched_pair.py re-run with a
second boosting library, so that the step budget (Proposition 2) and the repair ladder are read on a
learner whose leaf-step cap (``max_delta_step``) is implemented independently.

Design choices that keep the pair matched to the LightGBM one (measured on this machine, 2026-09-12):
  * ``grow_policy="lossguide", max_leaves=31, max_depth=0``: best-first growth to 31 leaves, the same policy
    LightGBM uses (``max_depth=5`` would be a different tree family and "31 leaves" would be false);
  * ``reg_lambda=0, reg_alpha=0, min_child_weight=1e-3``: LightGBM's ``lambda_l2=0`` and
    ``min_sum_hessian_in_leaf=1e-3`` (XGBoost's defaults 1 and 1 would forbid small leaves in the
    unweighted arm only, i.e. an unmatched pair);
  * ``base_score=pi_j`` explicitly for BOTH arms: XGBoost 3.x auto-estimates the intercept from the
    weighted labels (0.5 under scale_pos_weight, pi_j without it), which would break the common start
    F_0 = logit(pi_j) that Proposition 2 assumes; LightGBM starts both arms at logit(pi_j);
  * one round at eta=1 with ``max_delta_step=c`` clips every leaf value to [-c, c] on both libraries, so
    the budget T*eta*c carries over unchanged;
  * ``tree_method="hist", max_bin=255`` (LightGBM's default 255 bins); one ``QuantileDMatrix`` built once
    and relabelled per label; ``inplace_predict`` on row chunks (no second copy of the 2.5M x 209 test
    matrix); a fixed ``nthread`` keeps the run deterministic.

Input is the features cache written by train_matched_pair.py --save-features-cache (the same
preprocessed float32 matrices the LightGBM pair was trained on; their SHA-256 are recorded).

Outputs, one directory per config (same layout and keys as the LightGBM pair; ``num_leaves`` is
recorded as 31 so that the rederivation code reads T and eta unchanged):
  <output-dir>/<config>/predictions.npz   p_te, p_va (float32 probabilities), Y_te, Y_va (int8)
  <output-dir>/<config>/margins.npz       m_te, m_va (float32 raw margins; free with inplace_predict)
  <output-dir>/<config>/run_meta.json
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
sys.path.insert(0, str(HERE.parent))
from datasets import sha256  # noqa: E402
from run_provenance import provenance  # noqa: E402
from train_matched_pair import FX_CAPS, FX_DRAWS, _atomic_savez, _cfg  # noqa: E402

CONFIGS: dict[str, dict] = {
    "unweighted": _cfg(False),
    "weighted": _cfg(True),
    "weighted_mds0.3": _cfg(True, 0.3),
    "weighted_mds0.7": _cfg(True, 0.7),
    "weighted_mds1": _cfg(True, 1.0),
    "weighted_mds2": _cfg(True, 2.0),
    "weighted_mds5": _cfg(True, 5.0),
    "unweighted_mds0.3": _cfg(False, 0.3),
    "unweighted_mds1": _cfg(False, 1.0),
    "unweighted_mds5": _cfg(False, 5.0),
}
DEFAULT_CONFIGS = tuple(CONFIGS)  # frozen before the PREREG_v2_capsel additions below
# PREREG_v2_capsel (2026-09-18): the missing full-data twin at the T6-selected cap c=2, draws 0-4 at every cap for
# both arms, and W0 (boost_from_average=False in the shared _cfg): the weighted arm started at XGBoost's automatic
# intercept, which includes scale_pos_weight (the weighted prevalence), with no base margin.
CAPSEL_CONFIGS: dict[str, dict] = {
    "unweighted_mds2": _cfg(False, 2.0),
    **{f"{arm}_mds{c:g}_sub{s}": _cfg(arm == "weighted", c, sub=0.9, sub_seed=s) for s in range(5) for c in (0.3, 0.7, 1.0, 2.0, 5.0) for arm in ("weighted", "unweighted")},
    "weighted_bfa0": _cfg(True, bfa=False),
    "weighted_bfa0_mds2": _cfg(True, 2.0, bfa=False),
    # N0 of deviation C37: the unweighted arm under the same automatic intercept, so that the 2x2 of weight x
    # initial score closes on this library too
    "unweighted_bfa0": _cfg(False, bfa=False),
    "unweighted_bfa0_mds2": _cfg(False, 2.0, bfa=False),
}
CONFIGS.update(CAPSEL_CONFIGS)
# PREREG_v4 factorial (code written 2026-09-24, before the plan was registered): the same arms, caps and draws as the
# LightGBM trainer. w0 starts at XGBoost's automatic intercept (the weighted prior); w and n at the base margin
# logit(pi_j). Run with --checkpoints.
FACTORIAL_CONFIGS: dict[str, dict] = {
    f"fx_{arm}_c{tag}_{draw}": _cfg(arm != "n", mds, sub=sub, sub_seed=seed, bfa=arm != "w0")
    for arm in ("w", "w0", "n")
    for tag, mds in FX_CAPS.items()
    for draw, (sub, seed) in FX_DRAWS.items()
}
CONFIGS.update(FACTORIAL_CONFIGS)
# PREREG_v13 (b) (code written 2026-09-30, before prereg/PREREG_v13_halves.md is registered): n0 on XGBoost, the unweighted
# arm started at margin 0 (base_score 0.5 and a zero base margin), which is W0's start: W0's automatic intercept from the
# weighted labels is 0 for w = n_-/n_+ (every label of the registered fx_w0_cinf_full records intercept_logit 0.0).
PLAN_V13 = "prereg/PREREG_v13_halves.md"
FACTORIAL_V13_CONFIGS: dict[str, dict] = {
    f"fx_n0_c{tag}_{draw}": {**_cfg(False, mds, sub=sub, sub_seed=seed), "margin0": True}
    for tag, mds in FX_CAPS.items()
    for draw, (sub, seed) in FX_DRAWS.items()
}
CONFIGS.update(FACTORIAL_V13_CONFIGS)


def _predict_checkpoints(bst, X: np.ndarray, f0: float, ckpts: list[int], chunk: int = 500_000) -> dict[int, np.ndarray]:
    """{k: float32 probabilities after the first k rounds} for one label (PREREG_v4 factorial). Tree margins are
    accumulated block by block with a zero base margin (a base margin replaces base_score, so each block is the sum of
    its trees alone) and added to the label's intercept ``f0`` (the base margin logit(pi_j), or the automatic intercept
    as a logit): the cost of one prediction with all rounds instead of one per checkpoint."""
    out = {k: np.empty(X.shape[0], np.float32) for k in ckpts}
    for i in range(0, X.shape[0], chunk):
        xb = X[i : i + chunk]
        zero = np.zeros(xb.shape[0], dtype=np.float32)
        acc = np.full(xb.shape[0], f0, dtype=np.float64)
        prev = 0
        for k in ckpts:
            acc += bst.inplace_predict(xb, predict_type="margin", base_margin=zero, iteration_range=(prev, k))
            out[k][i : i + chunk] = 1.0 / (1.0 + np.exp(-np.clip(acc, -700.0, 700.0)))
            prev = k
    return out


def _log(msg: str) -> None:
    sys.stderr.write(f"[{time.strftime('%H:%M:%S')}] {msg}\n")
    sys.stderr.flush()


def _predict(bst, X: np.ndarray, f0: float | None, chunk: int = 500_000) -> tuple[np.ndarray, np.ndarray]:
    """(probabilities, raw margins) as float32, row-chunked to bound memory. ``f0`` is the label's
    intercept logit(pi_j), passed as the base margin of every row (the trees were fitted on it)."""
    p = np.empty(X.shape[0], np.float32)
    m = np.empty(X.shape[0], np.float32)
    for i in range(0, X.shape[0], chunk):
        xb = X[i : i + chunk]
        bm = None if f0 is None else np.full(xb.shape[0], f0, dtype=np.float32)
        m[i : i + chunk] = bst.inplace_predict(xb, predict_type="margin", base_margin=bm)
        p[i : i + chunk] = bst.inplace_predict(xb, predict_type="value", base_margin=bm)
    return p, m


def main() -> None:
    p = argparse.ArgumentParser(description="Matched XGBoost pair on the Santander features cache")
    p.add_argument("--features-cache", type=Path, required=True, help="dir with X_tr/X_va/X_te.npy, Y_*.npy, meta.json")
    p.add_argument("--output-dir", type=Path, required=True)
    p.add_argument("--configs", type=str, default=",".join(DEFAULT_CONFIGS))
    p.add_argument("--n-trees", type=int, default=60)
    p.add_argument("--learning-rate", type=float, default=0.05)
    p.add_argument("--max-leaves", type=int, default=31)
    p.add_argument("--max-bin", type=int, default=255)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--nthread", type=int, default=16)
    p.add_argument("--reg-lambda", type=float, default=0.0, help="L2 on leaf values; 0 = the released pair (matched to LightGBM's lambda_l2=0); 1 = the library default (PREREG_v1 XGB-default)")
    p.add_argument("--min-child-weight", type=float, default=1e-3, help="minimum hessian sum per leaf; 1e-3 = the released pair; 1 = the library default (PREREG_v1 XGB-default)")
    p.add_argument("--n-labels", type=int, default=None, help="smoke: first k labels only")
    p.add_argument("--max-rows", type=int, default=None, help="smoke: first k training rows only")
    p.add_argument("--log", type=Path, default=None)
    p.add_argument("--machine-code", type=str, default=None, help="A or B (PREREG_v2_capsel runs): records provenance and refuses a dirty tree")
    p.add_argument("--allow-uncommitted", action="store_true", help="smoke runs only")
    p.add_argument("--checkpoints", type=str, default=None, help="comma list of round counts (PREREG_v4 factorial): train to the largest, write <config>/T<k>/ for every k (--n-trees is then ignored; no margins.npz)")
    p.add_argument("--plan", type=str, default="prereg/PREREG_v2_capsel.md", help="the registration recorded in the provenance")
    args = p.parse_args()
    ckpts = sorted({int(x) for x in args.checkpoints.split(",") if x.strip()}) if args.checkpoints else None
    if ckpts:
        args.n_trees = ckpts[-1]
    if args.log is not None:
        args.log.parent.mkdir(parents=True, exist_ok=True)
        sys.stdout = sys.stderr = open(args.log, "a", encoding="utf-8", buffering=1)  # noqa: SIM115

    import xgboost as xgb

    configs = [c.strip() for c in args.configs.split(",") if c.strip()]
    unknown = [c for c in configs if c not in CONFIGS]
    if unknown:
        sys.exit(f"unknown configs: {unknown}; choose from {list(CONFIGS)}")
    cache = args.features_cache
    meta_in = json.loads((cache / "meta.json").read_text(encoding="utf-8"))
    label_names = list(meta_in["label_names"])
    L = len(label_names) if args.n_labels is None else min(args.n_labels, len(label_names))
    _log(f"loading features cache {cache} ...")
    t0 = time.time()
    X_tr = np.load(cache / "X_tr.npy", mmap_mode="r")
    Y_tr = np.load(cache / "Y_tr.npy", mmap_mode="r")
    if args.max_rows is not None:
        X_tr, Y_tr = X_tr[: args.max_rows], Y_tr[: args.max_rows]
    X_tr = np.ascontiguousarray(X_tr, dtype=np.float32)
    Y_tr = np.ascontiguousarray(Y_tr[:, :L], dtype=np.int8)
    X_va = np.ascontiguousarray(np.load(cache / "X_va.npy", mmap_mode="r"), dtype=np.float32)
    X_te = np.ascontiguousarray(np.load(cache / "X_te.npy", mmap_mode="r"), dtype=np.float32)
    Y_va = np.ascontiguousarray(np.load(cache / "Y_va.npy", mmap_mode="r")[:, :L], dtype=np.int8)
    Y_te = np.ascontiguousarray(np.load(cache / "Y_te.npy", mmap_mode="r")[:, :L], dtype=np.int8)
    n_full = int(X_tr.shape[0])
    _log(f"  X_tr {X_tr.shape} X_va {X_va.shape} X_te {X_te.shape} labels {L} in {time.time() - t0:.0f}s")
    inputs = {f"features_cache/{name}.npy": sha256(cache / f"{name}.npy") for name in ("X_tr", "X_va", "X_te", "Y_tr", "Y_va", "Y_te")}
    args.output_dir.mkdir(parents=True, exist_ok=True)
    # One QuantileDMatrix per training-row draw; configs are run grouped by draw (full data first).
    configs.sort(key=lambda c: -1 if CONFIGS[c]["subsample_seed"] is None else int(CONFIGS[c]["subsample_seed"]))
    dtr_key, dtr, Y_fit, mask, n = "unset", None, None, None, n_full

    for cname in configs:
        cfg = CONFIGS[cname]
        out_dir = args.output_dir / cname
        out_npz = out_dir / "predictions.npz"
        # with checkpoints, the last checkpoint's run_meta.json is written last: a config interrupted before it is redone
        done_npz = out_dir / f"T{ckpts[-1]}" / "run_meta.json" if ckpts else out_npz
        if done_npz.exists():
            _log(f"[{cname}] already done ({done_npz}), skipping")
            continue
        key = cfg["subsample_seed"]
        if key != dtr_key:
            dtr = None
            t0 = time.time()
            if cfg["train_subsample"] is None:
                mask, X_fit, Y_fit = None, X_tr, Y_tr
            else:
                mask = np.random.default_rng(int(key)).random(n_full) < float(cfg["train_subsample"])
                X_fit, Y_fit = X_tr[mask], Y_tr[mask]
            n = int(X_fit.shape[0])
            dtr = xgb.QuantileDMatrix(X_fit, max_bin=args.max_bin, nthread=args.nthread)
            del X_fit
            dtr_key = key
            _log(f"  QuantileDMatrix built for draw {key} ({n:,} rows) in {time.time() - t0:.0f}s")
        prov = provenance(args.machine_code, args.allow_uncommitted, mask, plan=args.plan) if args.machine_code else None
        auto_intercept = not cfg["boost_from_average"]
        out_dir.mkdir(parents=True, exist_ok=True)
        _log(f"[{cname}] training {L} XGBoost models on {n:,} rows (rounds={args.n_trees}, eta={args.learning_rate}, max_leaves={args.max_leaves}, weighted={cfg['weighted']}, max_delta_step={cfg['max_delta_step']}, nthread={args.nthread})")
        p_va = np.empty((X_va.shape[0], L), np.float32)
        p_te = np.empty((X_te.shape[0], L), np.float32)
        m_va = np.empty((X_va.shape[0], L), np.float32)
        m_te = np.empty((X_te.shape[0], L), np.float32)
        if ckpts:
            pk_va = {k: np.empty((X_va.shape[0], L), np.float32) for k in ckpts}
            pk_te = {k: np.empty((X_te.shape[0], L), np.float32) for k in ckpts}
        per_label = []
        t_total = time.time()
        for j in range(L):
            t0 = time.time()
            y = Y_fit[:, j].astype(np.float32)
            n_pos = int(y.sum())
            spw = float(cfg["weight_multiplier"] * ((n - n_pos) / max(n_pos, 1)) ** cfg["weight_power"]) if cfg["weighted"] else 1.0
            pi = min(max(n_pos / n, 1.0 / n), 1.0 - 1.0 / n)  # the intercept must lie strictly inside (0, 1)
            f0 = float(np.log(pi) - np.log1p(-pi))  # F_0 = logit(pi_j), exactly as LightGBM's boost_from_average
            if cfg.get("margin0"):  # PREREG_v13 (b): N0 starts at margin 0, W0's start
                f0 = 0.0
            # XGBoost 3.x clamps base_score to [1e-6, 1-1e-6] (measured 2026-09-12: a label with pi < 1e-6
            # would start at logit(1e-6) = -13.8, 2.1 nat above its log-prevalence). The base margin is not
            # clamped, so the intercept is set per row as a base margin and base_score is left at 0 (margin 0).
            params = {
                "objective": "binary:logistic",
                "tree_method": "hist",
                "grow_policy": "lossguide",
                "max_leaves": int(args.max_leaves),
                "max_depth": 0,
                "eta": float(args.learning_rate),
                "max_bin": int(args.max_bin),
                "reg_lambda": float(args.reg_lambda),
                "reg_alpha": 0.0,
                "min_child_weight": float(args.min_child_weight),
                "subsample": 1.0,
                "colsample_bytree": 1.0,
                "nthread": int(args.nthread),
                "seed": int(args.seed),
                "base_score": 0.5,  # margin 0: the intercept comes from the base margin below
            }
            if auto_intercept:
                del params["base_score"]  # XGBoost estimates the intercept from the weighted labels
            if cfg["weighted"]:
                params["scale_pos_weight"] = spw
            if cfg["max_delta_step"] > 0.0:
                params["max_delta_step"] = float(cfg["max_delta_step"])
            dtr.set_label(y)
            dtr.set_base_margin(np.empty(0, dtype=np.float32) if auto_intercept else np.full(n, f0, dtype=np.float32))
            bst = xgb.train(params, dtr, num_boost_round=int(args.n_trees))
            if auto_intercept:
                b0 = float(json.loads(bst.save_config())["learner"]["learner_model_param"]["base_score"].strip("[]"))
                f0 = float(np.log(b0) - np.log1p(-b0))  # the automatic intercept as a logit
                f0_used = None
            else:
                f0_used = f0
            if ckpts:
                for part, X_part in ((pk_va, X_va), (pk_te, X_te)):
                    for k, pk in _predict_checkpoints(bst, X_part, f0, ckpts).items():
                        part[k][:, j] = pk
            else:
                p_va[:, j], m_va[:, j] = _predict(bst, X_va, f0_used)
                p_te[:, j], m_te[:, j] = _predict(bst, X_te, f0_used)
            dt = time.time() - t0
            per_label.append({"label": label_names[j], "n_pos": n_pos, "scale_pos_weight": spw, "base_score": pi, "intercept_logit": f0, "intercept_rule": "automatic (base_score as estimated)" if auto_intercept else ("base margin 0 (N0)" if cfg.get("margin0") else "base margin logit(pi_j)"), "fit_sec": round(dt, 2)})
            _log(f"  [{cname}] label {j + 1:2d}/{L} ({label_names[j]:24s}) n_pos={n_pos:>8d} spw={spw:>12.1f} fit {dt:5.1f}s")
            del bst
        fit_sec = time.time() - t_total
        if ckpts:
            for k in ckpts:
                (out_dir / f"T{k}").mkdir(parents=True, exist_ok=True)
                _atomic_savez(out_dir / f"T{k}" / "predictions.npz", p_te=pk_te[k], p_va=pk_va[k], Y_te=Y_te, Y_va=Y_va)
            del pk_va, pk_te
        else:
            _atomic_savez(out_npz, p_te=p_te, p_va=p_va, Y_te=Y_te, Y_va=Y_va)
            _atomic_savez(out_dir / "margins.npz", m_te=m_te, m_va=m_va)
        meta = {
            "generated_at": datetime.now(UTC).isoformat(),
            "config": cname,
            "learner": "xgboost",
            "xgboost_version": xgb.__version__,
            "csv": meta_in.get("csv"),
            "features_cache": str(cache.name),
            "n_train": n,
            "n_train_full": int(meta_in["n_train"]),
            "n_val": int(X_va.shape[0]),
            "n_test": int(X_te.shape[0]),
            "n_labels": int(L),
            "n_trees": int(args.n_trees),
            "learning_rate": float(args.learning_rate),
            "num_leaves": int(args.max_leaves),
            "max_leaves": int(args.max_leaves),
            "grow_policy": "lossguide",
            "max_depth": 0,
            "min_child_weight": float(args.min_child_weight),
            "reg_lambda": float(args.reg_lambda),
            "reg_alpha": 0.0,
            "max_bin": int(args.max_bin),
            "nthread": int(args.nthread),
            "random_state": int(args.seed),
            "weighted": bool(cfg["weighted"]),
            "scale_pos_weight": (f"{cfg['weight_multiplier']} * (n_neg/n_pos) ** {cfg['weight_power']} per label" if cfg["weighted"] else None),
            "weight_power": float(cfg["weight_power"]),
            "weight_multiplier": float(cfg["weight_multiplier"]),
            "train_subsample": cfg["train_subsample"],
            "subsample_seed": cfg["subsample_seed"],
            "boost_from_average": bool(cfg["boost_from_average"]),
            "provenance": prov,
            "max_delta_step": float(cfg["max_delta_step"]),
            "base_score": "automatic intercept estimated by XGBoost from the weighted labels (no base margin); per_label intercept_logit records it" if auto_intercept else "n_pos/n_train per label, applied as a per-row base margin logit(pi_j) (XGBoost clamps base_score itself at 1e-6; the base margin is exact): the common start F_0 of both arms, as LightGBM's boost_from_average",
            "subsampling": "none (subsample=1.0, colsample_bytree=1.0)",
            "api": "xgboost.train on one QuantileDMatrix, set_label per label; inplace_predict for probabilities and margins",
            "split_strategy": meta_in.get("split_strategy"),
            "max_rows": args.max_rows,
            "label_names": label_names[:L],
            "inputs": inputs,
            "total_fit_sec": round(fit_sec, 1),
            "per_label": per_label,
            "margins": {"file": "margins.npz", "keys": ["m_te", "m_va"], "dtype": "float32", "note": "raw margins (log-odds) of the same boosters"},
        }
        if ckpts:
            meta["checkpoints"] = ckpts
            meta["margins"] = None
        (out_dir / "run_meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n")
        if ckpts:
            for k in ckpts:
                (out_dir / f"T{k}" / "run_meta.json").write_text(json.dumps({**meta, "checkpoint": k, "n_trees": k}, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n")
            _log(f"[{cname}] wrote {len(ckpts)} checkpoints under {out_dir} (fit {fit_sec:.0f}s)")
        else:
            _log(f"[{cname}] wrote {out_npz} (fit {fit_sec:.0f}s)")
    _log("done")


if __name__ == "__main__":
    main()
