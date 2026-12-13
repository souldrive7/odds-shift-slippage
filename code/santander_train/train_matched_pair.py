#!/usr/bin/env python3
"""Matched LightGBM pair: identical configuration with and without
per-label ``scale_pos_weight``, plus ``max_delta_step`` variants.

Why: the earlier unweighted baseline (``train_lightgbm_baseline.py``: 100 trees, feature and
bagging subsampling, per-label seeds, ``lgb.train``) and the weighted model of ``run_uq.py``
(``PerLabelScalePosLGBM``: 60 trees, no subsampling, one seed, ``LGBMClassifier``) differ in
more than the weights, which confounds the loss decomposition. Here every config goes
through ``PerLabelScalePosLGBM`` so that only the named arguments differ.

Data loading, time split and preprocessing mirror ``train_lightgbm_baseline.py`` /
``run_uq.py`` exactly (same rows, same ``Y_te`` order), so the outputs are cell-for-cell
comparable with ``outputs_uq_regen/uq_arrays.npz`` and ``outputs_lgbm_baseline/predictions.npz``.

Outputs (one directory per config, each written atomically once that config is done):
  <output-dir>/<config>/predictions.npz   p_te, p_va (float32), Y_te, Y_va (int8)
  <output-dir>/<config>/run_meta.json     full configuration, per-label n_pos / fit_sec

Configs:
  unweighted        LGBMClassifier(n_estimators, lr, num_leaves, random_state)      -- matched LGBM-0
  weighted          + scale_pos_weight = n_-/n_+ per label                           -- LGBM-w (re-run)
  weighted_mds0.7   weighted + max_delta_step=0.7
  weighted_mds2     weighted + max_delta_step=2.0
  fx_{w,w0,n}_c{cap}_{draw}    PREREG_v4 factorial (with --checkpoints)
  fx_n0_c{cap}_{draw}          PREREG_v9 (caps 5, inf on h0..h4) and PREREG_v11 (the rest of the grid; run alone, with
                               --checkpoints and --plan prereg/PREREG_v11_crossed.md)
  fx_{wh,w0h}_c{cap}_{draw}    PREREG_v6: w = sqrt(n_-/n_+); wh as scale_pos_weight (default start), w0h as per-row
                               sample weights (start at the weighted prior); run alone, with --checkpoints and
                               --plan prereg/PREREG_v6_factorial.md

Launch at full scale detached from a console (pythonw.exe or a scheduler); the run takes about 30 min and 17 GB.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import pandas as pd
from io_data import build_xy_pairs_fast, featurize, load_panel_csv
from train_models import PerLabelScalePosLGBM, build_preprocess, split_cat_num

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from run_provenance import provenance  # noqa: E402

def _cfg(weighted: bool, mds: float = 0.0, power: float = 1.0, mult: float = 1.0, sub: float | None = None, sub_seed: int | None = None, common: bool = False, bfa: bool = True) -> dict:
    return {"weighted": weighted, "max_delta_step": float(mds), "weight_power": float(power), "weight_multiplier": float(mult), "train_subsample": sub, "subsample_seed": sub_seed, "common_weight": common, "boost_from_average": bfa}


def common_weight(y_pos: np.ndarray, n: int) -> float:
    """exp(median_j ln(n_neg_j / n_pos_j)) over the labels with positives: one scale_pos_weight for every label."""
    y_pos = np.asarray(y_pos, dtype=np.float64)
    alive = y_pos > 0
    return float(np.exp(np.median(np.log((n - y_pos[alive]) / y_pos[alive]))))


CONFIGS: dict[str, dict] = {
    # Core matched-pair configurations (default --configs)
    "unweighted": _cfg(False),
    "weighted": _cfg(True),
    "weighted_mds0.7": _cfg(True, 0.7),
    "weighted_mds2": _cfg(True, 2.0),
    # Additional cap, weight-dose, and 90% train-row-draw configurations
    "weighted_mds0.3": _cfg(True, 0.3),
    "weighted_mds1": _cfg(True, 1.0),
    "weighted_mds5": _cfg(True, 5.0),
    "weighted_sqrt": _cfg(True, power=0.5),
    "weighted_10r": _cfg(True, mult=10.0),
    "weighted_sub0": _cfg(True, sub=0.9, sub_seed=0),
    "weighted_sub1": _cfg(True, sub=0.9, sub_seed=1),
    "weighted_sub2": _cfg(True, sub=0.9, sub_seed=2),
    "unweighted_sub0": _cfg(False, sub=0.9, sub_seed=0),
    "unweighted_sub1": _cfg(False, sub=0.9, sub_seed=1),
    "unweighted_sub2": _cfg(False, sub=0.9, sub_seed=2),
    # P4 (prereg/PREREG_v1.md section 5): three further draws, same configuration, seeds 3-5
    "weighted_sub3": _cfg(True, sub=0.9, sub_seed=3),
    "weighted_sub4": _cfg(True, sub=0.9, sub_seed=4),
    "weighted_sub5": _cfg(True, sub=0.9, sub_seed=5),
    "unweighted_sub3": _cfg(False, sub=0.9, sub_seed=3),
    "unweighted_sub4": _cfg(False, sub=0.9, sub_seed=4),
    "unweighted_sub5": _cfg(False, sub=0.9, sub_seed=5),
    # Unweighted twins of the cap sweep (the control the paper's c=5 observation lacked): same
    # max_delta_step, no scale_pos_weight. Added 2026-09-12 after the pre-submission audit.
    "unweighted_mds0.3": _cfg(False, 0.3),
    "unweighted_mds0.7": _cfg(False, 0.7),
    "unweighted_mds1": _cfg(False, 1.0),
    "unweighted_mds2": _cfg(False, 2.0),
    "unweighted_mds5": _cfg(False, 5.0),
    # ECIR revision, T5 (docs/ecir_plan.md, pre-registered 2026-09-15): one scale_pos_weight for every label,
    # exp(median_j ln(n_-/n_+)) on the fit rows -- rank-neutral in the ideal, the arm Recipe (1) had not trained
    "weighted_common": _cfg(True, common=True),
}
# PREREG_v2_capsel (2026-09-18): draws 0-4 at every cap for both arms (Experiment A uses c=2, B and own-cap the rest),
# and the W0 arm started at the weighted prior (boost_from_average=False) uncapped, at c=2 and at c=2 in every draw.
CAPSEL_CAPS = (0.3, 0.7, 1.0, 2.0, 5.0)
CAPSEL_CONFIGS: dict[str, dict] = {
    **{f"{arm}_mds{c:g}_sub{s}": _cfg(arm == "weighted", c, sub=0.9, sub_seed=s) for s in range(5) for c in CAPSEL_CAPS for arm in ("weighted", "unweighted")},
    **{f"weighted_bfa0_mds2_sub{s}": _cfg(True, 2.0, sub=0.9, sub_seed=s, bfa=False) for s in range(5)},
    "weighted_bfa0": _cfg(True, bfa=False),
    "weighted_bfa0_mds2": _cfg(True, 2.0, bfa=False),
}
CONFIGS.update(CAPSEL_CONFIGS)
# Descriptive additions of 2026-09-18 (not registered; deviations C37). N0 completes the 2x2 of weight x initial
# score: with w = n_-/n_+ the weighted prior is margin 0, so boost_from_average=False starts BOTH arms at the same
# non-prior point and isolates the start from the weight. The round-budget arms answer "train longer and the
# weight gets its shift": at c=2 the budget T*eta*c reaches 15 and 30 nat against a largest log-weight of 15.9.
EXTRA_CONFIGS: dict[str, dict] = {
    "unweighted_bfa0": _cfg(False, bfa=False),
    "unweighted_bfa0_mds2": _cfg(False, 2.0, bfa=False),
    # the same 2x2 at the other caps, and at w = sqrt(r), where the weighted prior is label-dependent and the
    # control is not degenerate
    "weighted_bfa0_mds1": _cfg(True, 1.0, bfa=False),
    "unweighted_bfa0_mds1": _cfg(False, 1.0, bfa=False),
    "weighted_bfa0_mds5": _cfg(True, 5.0, bfa=False),
    "unweighted_bfa0_mds5": _cfg(False, 5.0, bfa=False),
    "weighted_sqrt_mds2": _cfg(True, 2.0, power=0.5),
    "weighted_sqrt_bfa0_mds2": _cfg(True, 2.0, power=0.5, bfa=False),
    **{f"unweighted_bfa0_mds2_sub{s}": _cfg(False, 2.0, sub=0.9, sub_seed=s, bfa=False) for s in range(5)},
}
CONFIGS.update(EXTRA_CONFIGS)
# PREREG_v4 factorial (code written 2026-09-24, before the plan was registered): arms w (weighted, default start),
# w0 (weighted, started at its weighted prior) and n (the unweighted twin), every cap of the grid and uncapped, on the
# full fit rows and on five 50% draws (seeds 10-14, so no mask coincides with a PREREG_v2 draw). Run with
# --checkpoints: one fit to the largest checkpoint yields every budget.
FX_CAPS = {"0.3": 0.3, "0.7": 0.7, "1": 1.0, "2": 2.0, "5": 5.0, "inf": 0.0}
FX_DRAWS: dict[str, tuple[float | None, int | None]] = {"full": (None, None), **{f"h{s}": (0.5, 10 + s) for s in range(5)}}
FACTORIAL_CONFIGS: dict[str, dict] = {
    f"fx_{arm}_c{tag}_{draw}": _cfg(arm != "n", mds, sub=sub, sub_seed=seed, bfa=arm != "w0")
    for arm in ("w", "w0", "n")
    for tag, mds in FX_CAPS.items()
    for draw, (sub, seed) in FX_DRAWS.items()
}
CONFIGS.update(FACTORIAL_CONFIGS)
# PREREG_v6 (code written 2026-09-25, before prereg/PREREG_v6_factorial.md is registered): the milder weight
# w_j = sqrt(n_neg/n_pos) on the fitted rows. wh: scale_pos_weight, default start; w0h: the same weight as per-row sample
# weights with boost_from_average on, so the trees start at the weighted prior logit(pi_j) + ln w_j. Caps, draws and
# checkpoints as the PREREG_v4 grid; the twin is PREREG_v4's fx_n_* (not retrained). Runs record PLAN_V6 (--plan).
PLAN_V6 = "prereg/PREREG_v6_factorial.md"
FACTORIAL_V6_CONFIGS: dict[str, dict] = {
    f"fx_{arm}_c{tag}_{draw}": {**_cfg(True, mds, power=0.5, sub=sub, sub_seed=seed), **({"weight_as_sample_weight": True} if arm == "w0h" else {})}
    for arm in ("wh", "w0h")
    for tag, mds in FX_CAPS.items()
    for draw, (sub, seed) in FX_DRAWS.items()
}
CONFIGS.update(FACTORIAL_V6_CONFIGS)
# PREREG_v9 (code written 2026-09-27, before prereg/PREREG_v9_factorial.md is registered): n0, the unweighted twin started
# at margin 0 (boost_from_average=False), which is W0's start for w = n_-/n_+, at caps 2, 5 and uncapped on the draws
# h0..h4 only (no full-data configuration; below a cap of 2 a label's first tree from margin 0 can revert to its prior,
# PREREG_v8 0 (vii)). The plan fixes the cells at W0's registered selection; runs record PLAN_V9 (--plan) and run alone.
PLAN_V9 = "prereg/PREREG_v9_factorial.md"
FACTORIAL_V9_CONFIGS: dict[str, dict] = {
    f"fx_n0_c{tag}_{draw}": _cfg(False, FX_CAPS[tag], sub=sub, sub_seed=seed, bfa=False)
    for tag in ("2", "5", "inf")
    for draw, (sub, seed) in FX_DRAWS.items()
    if draw != "full"
}
CONFIGS.update(FACTORIAL_V9_CONFIGS)
# PREREG_v11 (code written 2026-09-29, before prereg/PREREG_v11_crossed.md is registered): n0 tuned like every other arm,
# i.e. on the full PREREG_v4 grid (every cap, full fit rows and the draws h0..h4), so that its B60 and B* cells are selected
# by the same rule as W, W0 and N. The ten cells PREREG_v9 ran (caps 5 and uncapped on h0..h4) are reused, not retrained;
# the fx_n0_c2_h* names, defined in PREREG_v9's code but never run under it, run here under PLAN_V11. Below a cap of 2 a
# label's first tree from margin 0 can be constant (PREREG_v8 0 (vii)); run_meta records it per label (first_tree_constant).
PLAN_V11 = "prereg/PREREG_v11_crossed.md"
V9_RUN = {f"fx_n0_c{tag}_h{s}" for tag in ("5", "inf") for s in range(5)}
FACTORIAL_V11_CONFIGS: dict[str, dict] = {
    f"fx_n0_c{tag}_{draw}": CONFIGS.get(f"fx_n0_c{tag}_{draw}") or _cfg(False, mds, sub=sub, sub_seed=seed, bfa=False)
    for tag, mds in FX_CAPS.items()
    for draw, (sub, seed) in FX_DRAWS.items()
    if f"fx_n0_c{tag}_{draw}" not in V9_RUN
}
CONFIGS.update(FACTORIAL_V11_CONFIGS)
# PREREG_v12 (b) as amended by deviation C75 before any configuration was trained: two complementary halves of the fit
# rows (a permutation with seed FOLD_SEED, half k = every second row of it from position k), each 50% of the rows like the
# registered draws, for the arms w, w0, n and n0 at any cap; configs fx_{arm}_c{cap}_k{k}. The halves share no training row.
PLAN_V12 = "prereg/PREREG_v12_folds.md"
# PREREG_v15 (code written 2026-10-01, before prereg/PREREG_v15_seed.md is registered): the registered cells of PREREG_v4, v9
# and v11 retrained under a second learner seed (--seed, not 42) in one invocation, each to its cell's checkpoint; no new
# configuration, no selection. The plan-ownership guards below stay for every other plan.
PLAN_V15 = "prereg/PREREG_v15_seed.md"
FOLD_SEED, N_FOLDS = 20, 2
FACTORIAL_V12_CONFIGS: dict[str, dict] = {
    f"fx_{arm}_c{tag}_k{k}": {**_cfg(arm in ("w", "w0"), mds, bfa=arm == "n" or arm == "w"), "fold": k}
    for arm in ("w", "w0", "n", "n0")
    for tag, mds in FX_CAPS.items()
    for k in range(N_FOLDS)
}
CONFIGS.update(FACTORIAL_V12_CONFIGS)


def fold_mask(n: int, k: int) -> np.ndarray:
    idx = np.random.default_rng(FOLD_SEED).permutation(n)[k::N_FOLDS]
    mask = np.zeros(n, dtype=bool)
    mask[idx] = True
    return mask
V2_CONFIGS = ("unweighted", "weighted", "weighted_mds0.7", "weighted_mds2")
V3_CONFIGS = tuple(c for c in CONFIGS if c not in V2_CONFIGS and c not in CAPSEL_CONFIGS and c not in EXTRA_CONFIGS and c not in FACTORIAL_CONFIGS
                   and c not in FACTORIAL_V6_CONFIGS and c not in FACTORIAL_V9_CONFIGS and c not in FACTORIAL_V11_CONFIGS
                   and c not in FACTORIAL_V12_CONFIGS)


def _log(msg: str) -> None:
    sys.stderr.write(f"[{time.strftime('%H:%M:%S')}] {msg}\n")
    sys.stderr.flush()


def _time_split_idx(
    fecha: pd.Series, test_frac: float = 0.2, val_frac: float = 0.15
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    order = np.argsort(fecha.values)
    n = len(order)
    n_test = int(n * test_frac)
    n_val = int(n * val_frac)
    n_tr = n - n_test - n_val
    return order[:n_tr], order[n_tr : n_tr + n_val], order[n_tr + n_val :]


def _atomic_savez(path: Path, **arrays: np.ndarray) -> None:
    # The temp name must itself end in .npz -- np.savez_compressed appends .npz otherwise.
    tmp = path.with_name(path.stem + ".partial.npz")
    np.savez_compressed(tmp, **arrays)
    tmp.replace(path)


def main() -> None:
    p = argparse.ArgumentParser(description="Matched LightGBM pair (with / without per-label weights)")
    p.add_argument("--data-dir", type=Path, default=Path("data/raw"))
    p.add_argument("--csv", type=str, default="train_ver2.csv")
    p.add_argument("--output-dir", type=Path, default=Path("outputs_matched_pair"))
    p.add_argument("--configs", type=str, default=",".join(V2_CONFIGS), help=f"comma list; v3 additions: {','.join(V3_CONFIGS)}")
    p.add_argument(
        "--save-features-cache",
        type=Path,
        default=None,
        help="write X_tr/X_va/X_te.npy (float32) and Y_*.npy (int8) here once (input for train_mlp_posweight.py --dataset santander)",
    )
    p.add_argument("--features-cache", type=Path, default=None, help="read X_tr/X_va/X_te.npy, Y_*.npy, meta.json written by --save-features-cache instead of the CSV (same arrays, no preprocessing)")
    p.add_argument("--save-margins", action="store_true", help="also write margins.npz (raw margins and float64 probabilities) next to predictions.npz")
    p.add_argument("--max-rows", type=int, default=None)
    p.add_argument("--test-frac", type=float, default=0.2)
    p.add_argument("--val-frac", type=float, default=0.15)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--machine-code", type=str, default=None, help="A or B (PREREG_v2_capsel runs): records provenance and refuses a dirty tree")
    p.add_argument("--allow-uncommitted", action="store_true", help="smoke runs only")
    p.add_argument("--n-trees", type=int, default=60)
    p.add_argument("--learning-rate", type=float, default=0.05)
    p.add_argument("--num-leaves", type=int, default=31)
    p.add_argument(
        "--checkpoints",
        type=str,
        default=None,
        help="comma list of tree counts (PREREG_v4 factorial): fit to the largest and write <config>/T<k>/ for "
        "every k (--n-trees is then ignored)",
    )
    p.add_argument("--plan", type=str, default="prereg/PREREG_v2_capsel.md", help="the registration recorded in the provenance")
    p.add_argument(
        "--log",
        type=Path,
        default=None,
        help="write progress here instead of stderr. Required under pythonw.exe, which "
        "has no console (launch it detached, e.g. with pythonw.exe).",
    )
    args = p.parse_args()
    ckpts = sorted({int(x) for x in args.checkpoints.split(",") if x.strip()}) if args.checkpoints else None
    if ckpts:
        if args.save_margins:
            sys.exit("--save-margins is not supported with --checkpoints")
        args.n_trees = ckpts[-1]

    if args.log is not None:
        args.log.parent.mkdir(parents=True, exist_ok=True)
        sys.stdout = sys.stderr = open(args.log, "w", encoding="utf-8", buffering=1)  # noqa: SIM115

    configs = [c.strip() for c in args.configs.split(",") if c.strip()]
    unknown = [c for c in configs if c not in CONFIGS]
    if unknown:
        sys.exit(f"unknown configs: {unknown}; choose from {list(CONFIGS)}")
    v6 = [c for c in configs if c in FACTORIAL_V6_CONFIGS]
    if v6 and len(v6) != len(configs):
        sys.exit(f"{v6[:3]}... belong to PREREG_v6: run them in their own invocation, with --plan {PLAN_V6}")
    if v6 and args.machine_code and args.plan != PLAN_V6:
        sys.exit(f"{v6[:3]}... belong to PREREG_v6: pass --plan {PLAN_V6}")
    if v6 and not ckpts:
        sys.exit("PREREG_v6 configurations run with --checkpoints (60,120,...,600), as PREREG_v4's")
    v15 = args.plan == PLAN_V15  # PREREG_v15: registered PREREG_v4 / v9 / v11 cells under a second seed, in one invocation
    if args.machine_code and not v15 and int(args.seed) != 42:  # registered runs of every other plan keep the registered seed
        sys.exit(f"--seed {args.seed}: a learner seed other than 42 is registered in {PLAN_V15} only")
    if v15:
        if int(args.seed) == 42 or not ckpts:
            sys.exit(f"{PLAN_V15} retrains registered cells under a second learner seed: pass --seed (not 42) and --checkpoints")
        if any(c in FACTORIAL_V6_CONFIGS or c in FACTORIAL_V12_CONFIGS for c in configs):
            sys.exit(f"{PLAN_V15} covers the PREREG_v4, v9 and v11 configurations only")
    v12 = [c for c in configs if c in FACTORIAL_V12_CONFIGS]
    if v12 or args.plan == PLAN_V12:
        if len(v12) != len(configs) or args.plan != PLAN_V12 or not ckpts:
            sys.exit(f"the PREREG_v12 configurations (folds) run alone, with --checkpoints and --plan {PLAN_V12}")
    v11 = [c for c in configs if c in FACTORIAL_V11_CONFIGS]
    if not v15 and (args.plan == PLAN_V11 or (v11 and any(c not in FACTORIAL_V9_CONFIGS for c in v11))):
        if len(v11) != len(configs) or args.plan != PLAN_V11:
            sys.exit(f"the PREREG_v11 configurations (n0 on the full grid) run alone, with --plan {PLAN_V11}")
        if not ckpts:
            sys.exit("PREREG_v11 configurations run with --checkpoints (60,120,...,600), as PREREG_v4's")
    v9 = [] if args.plan in (PLAN_V11, PLAN_V15) else [c for c in configs if c in FACTORIAL_V9_CONFIGS]
    if v9 and len(v9) != len(configs):
        sys.exit(f"{v9[:3]}... belong to PREREG_v9: run them in their own invocation, with --plan {PLAN_V9}")
    if v9 and args.machine_code and args.plan != PLAN_V9:
        sys.exit(f"{v9[:3]}... belong to PREREG_v9: pass --plan {PLAN_V9}")
    if v9 and not ckpts:
        sys.exit("PREREG_v9 configurations run with --checkpoints (60,120,...,600), as PREREG_v4's")
    if not v9 and args.plan == PLAN_V9:
        sys.exit(f"--plan {PLAN_V9} is the registration of the fx_n0_* configurations only")

    if args.features_cache is not None:
        cache = args.features_cache
        cmeta = json.loads((cache / "meta.json").read_text(encoding="utf-8"))
        csv_path = cache / cmeta["csv"]
        _log(f"loading features cache {cache} (built from {cmeta['csv']})")
        X_tr_t = np.ascontiguousarray(np.load(cache / "X_tr.npy", mmap_mode="r"), dtype=np.float32)
        X_va_t = np.ascontiguousarray(np.load(cache / "X_va.npy", mmap_mode="r"), dtype=np.float32)
        X_te_t = np.ascontiguousarray(np.load(cache / "X_te.npy", mmap_mode="r"), dtype=np.float32)
        Y_tr = np.ascontiguousarray(np.load(cache / "Y_tr.npy", mmap_mode="r"), dtype=np.int8)
        Y_va = np.ascontiguousarray(np.load(cache / "Y_va.npy", mmap_mode="r"), dtype=np.int8)
        Y_te = np.ascontiguousarray(np.load(cache / "Y_te.npy", mmap_mode="r"), dtype=np.int8)
        Y = Y_tr
        prod_cols = list(cmeta["label_names"])
        tr_idx, va_idx, te_idx = np.arange(len(X_tr_t)), np.arange(len(X_va_t)), np.arange(len(X_te_t))
        _log(f"  X_tr {X_tr_t.shape} X_va {X_va_t.shape} X_te {X_te_t.shape} labels {Y.shape[1]}")
    else:
        csv_path = args.data_dir / args.csv
        if not csv_path.is_file():
            sys.exit(f"Missing {csv_path}. Download train_ver2.csv from the Kaggle competition page first (DATA.md).")

        _log(f"loading panel: {csv_path}")
        df = load_panel_csv(csv_path, max_rows=args.max_rows)
        _log(f"raw rows={len(df):,}")
        X_raw, Y, prod_cols = build_xy_pairs_fast(df)
        X_df, feat_names = featurize(X_raw, prod_cols)
        _log(f"feature rows={X_df.shape[0]:,} feature cols={X_df.shape[1]:,} labels={Y.shape[1]}")

        tr_idx, va_idx, te_idx = _time_split_idx(
            pd.to_datetime(X_raw["fecha_dato"]), args.test_frac, args.val_frac
        )
        _log(f"split: train={len(tr_idx):,} val={len(va_idx):,} test={len(te_idx):,}")

        X_tr, X_va, X_te = X_df.iloc[tr_idx], X_df.iloc[va_idx], X_df.iloc[te_idx]
        Y_tr, Y_va, Y_te = Y[tr_idx], Y[va_idx], Y[te_idx]

        cat_cols, num_cols = split_cat_num(feat_names, prod_cols)
        pre = build_preprocess(cat_cols, num_cols)
        t0 = time.time()
        _log("fitting preprocessor on train ...")
        pre.fit(X_tr)
        _log(f"  preprocessor fit in {time.time() - t0:.1f}s")
        for name, X in (("train", X_tr), ("val", X_va), ("test", X_te)):
            t0 = time.time()
            _log(f"transforming {name} ...")
            arr = np.ascontiguousarray(pre.transform(X), dtype=np.float32)
            _log(f"  {name} shape={arr.shape} in {time.time() - t0:.1f}s")
            if name == "train":
                X_tr_t = arr
            elif name == "val":
                X_va_t = arr
            else:
                X_te_t = arr
        del X_df, X_raw, df

    if args.save_features_cache is not None:
        cache = args.save_features_cache
        cache.mkdir(parents=True, exist_ok=True)
        if not (cache / "X_te.npy").exists():
            _log(f"writing features cache to {cache} ...")
            for name, arr in (("X_tr", X_tr_t), ("X_va", X_va_t), ("X_te", X_te_t), ("Y_tr", Y_tr.astype(np.int8)), ("Y_va", Y_va.astype(np.int8)), ("Y_te", Y_te.astype(np.int8))):
                tmp = cache / f"{name}.partial.npy"
                np.save(tmp, arr)
                tmp.replace(cache / f"{name}.npy")
            (cache / "meta.json").write_text(
                json.dumps({"label_names": prod_cols, "n_train": int(len(tr_idx)), "n_val": int(len(va_idx)), "n_test": int(len(te_idx)), "n_features": int(X_tr_t.shape[1]), "csv": csv_path.name, "split_strategy": "time-based via fecha_dato", "generated_at": datetime.now(UTC).isoformat()}, indent=2),
                encoding="utf-8",
                newline="\n",
            )
            _log("  features cache written")
        else:
            _log(f"features cache already present at {cache}")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    n_labels = Y.shape[1]

    for cname in configs:
        cfg = CONFIGS[cname]
        out_dir = args.output_dir / cname
        out_npz = out_dir / "predictions.npz"
        # with checkpoints, the last checkpoint's run_meta.json is written last: a config interrupted before it is redone
        done_npz = out_dir / f"T{ckpts[-1]}" / "run_meta.json" if ckpts else out_npz
        if done_npz.exists():
            _log(f"[{cname}] already done ({done_npz}), skipping")
            continue
        out_dir.mkdir(parents=True, exist_ok=True)
        # 90% train-row draw (v3 "three seeds": LightGBM's seed only re-samples bin boundaries here)
        if cfg.get("fold") is not None:  # PREREG_v12 (b): one of five disjoint folds
            mask = fold_mask(len(tr_idx), int(cfg["fold"]))
            X_fit, Y_fit = X_tr_t[mask], Y_tr[mask]
        elif cfg["train_subsample"] is not None:
            mask = np.random.default_rng(int(cfg["subsample_seed"])).random(len(tr_idx)) < float(cfg["train_subsample"])
            X_fit, Y_fit = X_tr_t[mask], Y_tr[mask]
        else:
            mask = None
            X_fit, Y_fit = X_tr_t, Y_tr
        prov = provenance(args.machine_code, args.allow_uncommitted, mask, plan=args.plan) if args.machine_code else None
        if prov is not None and (cname in FACTORIAL_V6_CONFIGS or cname in FACTORIAL_V9_CONFIGS or cname in FACTORIAL_V11_CONFIGS or cname in FACTORIAL_V12_CONFIGS) and not prov["prereg_commit"] and not args.allow_uncommitted:
            sys.exit(f"{args.plan} has no commit: training starts after the plan is registered (smoke runs: --allow-uncommitted)")
        y_tr_pos = Y_fit.sum(0).astype(int)
        w_fixed = common_weight(y_tr_pos, len(X_fit)) if cfg["common_weight"] else None
        _log(
            f"[{cname}] training {n_labels} LightGBM models on {len(X_fit):,} rows "
            f"(n_estimators={args.n_trees}, lr={args.learning_rate}, num_leaves={args.num_leaves}, "
            f"random_state={args.seed}, weighted={cfg['weighted']}, max_delta_step={cfg['max_delta_step']}, "
            f"weight_power={cfg['weight_power']}, weight_multiplier={cfg['weight_multiplier']}, train_subsample={cfg['train_subsample']}, "
            f"common_weight={w_fixed})"
        )
        model = PerLabelScalePosLGBM(
            n_estimators=args.n_trees,
            learning_rate=args.learning_rate,
            num_leaves=args.num_leaves,
            random_state=args.seed,
            weighted=cfg["weighted"],
            max_delta_step=cfg["max_delta_step"],
            weight_power=cfg["weight_power"],
            weight_multiplier=cfg["weight_multiplier"],
            weight_fixed=w_fixed,
            boost_from_average=cfg["boost_from_average"],
            weight_as_sample_weight=cfg.get("weight_as_sample_weight", False),
        )
        # Fit label by label (same loop as PerLabelScalePosLGBM.fit) so that progress is logged.
        t_total = time.time()
        per_label: list[dict] = []
        model.models_ = []
        model.scale_pos_ = []
        model.n_labels_ = n_labels
        for j in range(n_labels):
            t0 = time.time()
            sub = PerLabelScalePosLGBM(
                n_estimators=args.n_trees,
                learning_rate=args.learning_rate,
                num_leaves=args.num_leaves,
                random_state=args.seed,
                weighted=cfg["weighted"],
                max_delta_step=cfg["max_delta_step"],
                weight_power=cfg["weight_power"],
                weight_multiplier=cfg["weight_multiplier"],
                weight_fixed=w_fixed,
                boost_from_average=cfg["boost_from_average"],
                weight_as_sample_weight=cfg.get("weight_as_sample_weight", False),
            )
            sub.fit(X_fit, Y_fit[:, j : j + 1])
            model.models_.append(sub.models_[0])
            model.scale_pos_.append(sub.scale_pos_[0])
            dt = time.time() - t0
            per_label.append(
                {
                    "label": prod_cols[j],
                    "n_pos": int(y_tr_pos[j]),
                    "scale_pos_weight": float(sub.scale_pos_[0]),
                    "fit_sec": round(dt, 2),
                }
            )
            _log(
                f"  [{cname}] label {j + 1:2d}/{n_labels} ({prod_cols[j]:24s}) "
                f"n_pos={int(y_tr_pos[j]):>8d} spw={sub.scale_pos_[0]:>12.1f} fit {dt:5.1f}s"
            )
        fit_sec = time.time() - t_total
        if ckpts:
            _log(f"[{cname}] total fit {fit_sec:.1f}s; predicting val/test at checkpoints {ckpts} ...")
            for j, clf in enumerate(model.models_):
                per_label[j]["n_trees_fitted"] = int(clf.booster_.current_iteration())
            if not cfg["boost_from_average"]:  # started at margin 0: is a label's first tree constant (PREREG_v8 0 (vii))?
                probe = X_va_t[: min(len(X_va_t), 200_000)]
                for j, clf in enumerate(model.models_):
                    m1 = clf.booster_.predict(probe, raw_score=True, start_iteration=0, num_iteration=1)
                    per_label[j]["first_tree_constant"] = bool(np.ptp(m1) < 1e-12)
                    per_label[j]["first_tree_value_median"] = float(np.median(m1))
            pairs = zip(model.predict_proba_checkpoints(X_va_t, ckpts), model.predict_proba_checkpoints(X_te_t, ckpts))
            for (k, p_va_k), (k_te, p_te_k) in pairs:
                assert k == k_te
                (out_dir / f"T{k}").mkdir(parents=True, exist_ok=True)
                _atomic_savez(
                    out_dir / f"T{k}" / "predictions.npz",
                    p_te=p_te_k.astype(np.float32),
                    p_va=p_va_k.astype(np.float32),
                    Y_te=Y_te.astype(np.int8),
                    Y_va=Y_va.astype(np.int8),
                )
                _log(f"[{cname}] wrote T{k}/predictions.npz")
                del p_va_k, p_te_k
        else:
            _log(f"[{cname}] total fit {fit_sec:.1f}s; predicting val/test ...")
            p_va64 = model.predict_proba_matrix(X_va_t)
            p_te64 = model.predict_proba_matrix(X_te_t)
            p_va = p_va64.astype(np.float32)
            p_te = p_te64.astype(np.float32)
            _atomic_savez(
                out_npz,
                p_te=p_te,
                p_va=p_va,
                Y_te=Y_te.astype(np.int8),
                Y_va=Y_va.astype(np.int8),
            )
            if args.save_margins:
                _atomic_savez(out_dir / "margins.npz", m_te=model.predict_raw_matrix(X_te_t), m_va=model.predict_raw_matrix(X_va_t), p_te_f64=p_te64, p_va_f64=p_va64)
                _log(f"[{cname}] wrote margins.npz (raw margins and float64 probabilities)")
            del p_va64, p_te64
        meta = {
            "generated_at": datetime.now(UTC).isoformat(),
            "config": cname,
            "csv": csv_path.name,
            "n_train": int(len(X_fit)),
            "n_train_full": int(len(tr_idx)),
            "n_val": int(len(va_idx)),
            "n_test": int(len(te_idx)),
            "n_labels": int(n_labels),
            "n_trees": int(args.n_trees),
            "learning_rate": float(args.learning_rate),
            "num_leaves": int(args.num_leaves),
            "random_state": int(args.seed),
            "weighted": bool(cfg["weighted"]),
            "scale_pos_weight": (None if not cfg["weighted"] else f"{w_fixed} for every label (exp of the median over labels of ln(n_neg/n_pos))" if w_fixed is not None else f"{cfg['weight_multiplier']} * (n_neg/n_pos) ** {cfg['weight_power']} per label"),
            "weight_power": float(cfg["weight_power"]),
            "weight_multiplier": float(cfg["weight_multiplier"]),
            "common_weight": w_fixed,  # one scale_pos_weight for every label (T5), else None
            "train_subsample": cfg["train_subsample"],
            "subsample_seed": cfg["subsample_seed"],
            "max_delta_step": float(cfg["max_delta_step"]),
            "boost_from_average": bool(cfg["boost_from_average"]),
            "provenance": prov,
            "subsampling": "none (feature_fraction=1.0, bagging off; LightGBM defaults)",
            "api": "lightgbm.LGBMClassifier via PerLabelScalePosLGBM, force_row_wise=True",
            "split_strategy": "time-based via fecha_dato (matches run_uq.py / train_lightgbm_baseline.py)",
            "max_rows": args.max_rows,
            "features_cache": None if args.features_cache is None else str(args.features_cache.name),
            "margins": ({"file": "margins.npz", "keys": ["m_te", "m_va", "p_te_f64", "p_va_f64"], "note": "raw margins (log-odds, float64) and the float64 probabilities before the float32 cast"} if args.save_margins else None),
            "label_names": prod_cols,
            "total_fit_sec": round(fit_sec, 1),
            "per_label": per_label,
        }
        if ckpts:
            meta["checkpoints"] = ckpts
        if cfg.get("fold") is not None:
            meta["fold"] = {"k": int(cfg["fold"]), "n_folds": N_FOLDS, "seed": FOLD_SEED, "rows": "permutation(n)[k::n_folds] of the fit rows"}
        if cname in FACTORIAL_V6_CONFIGS:  # PREREG_v6: how the milder weight enters, and where the trees start
            sw = bool(cfg.get("weight_as_sample_weight", False))
            meta["arm"] = cname.split("_")[1]
            meta["weight_applied_as"] = "per-row sample weights (positives w_j, negatives 1)" if sw else "scale_pos_weight"
            meta["initial_score"] = ("the weighted prior logit(pi_j) + ln w_j (boost_from_average with sample weights)" if sw
                                     else "LightGBM's default, the unweighted prior logit(pi_j) (scale_pos_weight is not used for it)")
        (out_dir / "run_meta.json").write_text(
            json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n"
        )
        if ckpts:
            # every checkpoint directory reads like an ordinary arm (predictions.npz + run_meta.json); the last is the
            # completion record
            for k in ckpts:
                (out_dir / f"T{k}" / "run_meta.json").write_text(
                    json.dumps({**meta, "checkpoint": k, "n_trees": k}, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n"
                )
            _log(f"[{cname}] wrote {len(ckpts)} checkpoints under {out_dir}")
        else:
            _log(f"[{cname}] wrote {out_npz}")
    _log("done")


if __name__ == "__main__":
    main()
