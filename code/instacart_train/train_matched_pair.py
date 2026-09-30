"""Matched LightGBM pair on Instacart top-N products: identical configuration with and
without per-label ``scale_pos_weight``, plus ``max_delta_step`` caps and 90% train-row draws.

Port of santander_train/train_matched_pair.py. Differences:
  * input is the sparse feature/label bundle written by build_features.py (CSR), not a CSV;
  * labels are fitted in parallel worker processes (one LightGBM ``Dataset`` per worker,
    ``set_label`` per label, ``lgb.train``); the parameter mapping is 1:1 with
    ``PerLabelScalePosLGBM`` (train_models.py) and eda.py records the parity check;
  * 50-label blocks are checkpointed atomically so an interrupted config resumes.

Outputs (one directory per config):
  <output-dir>/<config>/predictions.npz   p_te, p_va (float32), Y_te, Y_va (int8)   [gitignored]
  <output-dir>/<config>/run_meta.json     configuration, per-label n_pos / scale_pos_weight / fit_sec  [tracked]
  <output-dir>/<config>/margins.npz       m_te, m_va (float32 raw margins of the final model), with --save-margins only
                                          (ECIR revision, T2)  [gitignored]

The rederive code recomputes w_j from run_meta ``per_label[].n_pos`` and ``n_train``; keep them.
Launch at full scale detached from a console (pythonw.exe or a scheduler); about 3 h per configuration at 8 workers.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from datetime import UTC, datetime
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
from build_features import load_csr_bundle  # noqa: E402
from instacart_io import atomic_savez, atomic_write_json, log, redirect_log, sha256  # noqa: E402
from run_provenance import provenance  # noqa: E402


def _cfg(weighted: bool, mds: float = 0.0, sub: float | None = None, sub_seed: int | None = None, bfa: bool = True) -> dict:
    return {"weighted": weighted, "max_delta_step": float(mds), "train_subsample": sub, "subsample_seed": sub_seed, "boost_from_average": bfa}


CONFIGS: dict[str, dict] = {
    "unweighted": _cfg(False),
    "weighted": _cfg(True),
    "weighted_mds0.3": _cfg(True, 0.3),
    "weighted_mds0.7": _cfg(True, 0.7),
    "weighted_mds1": _cfg(True, 1.0),
    "weighted_mds2": _cfg(True, 2.0),
    "weighted_mds5": _cfg(True, 5.0),
    # Unweighted twins of the cap sweep (same max_delta_step, no scale_pos_weight): the control that says
    # whether a capped-and-calibrated weighted arm gains from the weight or from the cap. Santander has all
    # five; on Instacart the endpoints and the middle of the grid were trained for the ECIR revision.
    "unweighted_mds0.3": _cfg(False, 0.3),
    "unweighted_mds1": _cfg(False, 1.0),
    "unweighted_mds5": _cfg(False, 5.0),
    "weighted_sub0": _cfg(True, 0.0, 0.9, 0),
    "weighted_sub1": _cfg(True, 0.0, 0.9, 1),
    "weighted_sub2": _cfg(True, 0.0, 0.9, 2),
    # Tuned pair (audit round 4, R2): the same configuration trained for 600 rounds, with predictions taken
    # at 200, 400 and 600 rounds from the one run (num_iteration at predict time). Each checkpoint is written
    # as its own config directory (unweighted_t200, ...), so the rederive code treats it like any other pair.
    "unweighted_t600": {**_cfg(False), "n_trees": 600, "checkpoints": (200, 400, 600)},
    "weighted_t600": {**_cfg(True), "n_trees": 600, "checkpoints": (200, 400, 600)},
    "unweighted_sub0": _cfg(False, 0.0, 0.9, 0),
    "unweighted_sub1": _cfg(False, 0.0, 0.9, 1),
    "unweighted_sub2": _cfg(False, 0.0, 0.9, 2),
    # ECIR revision, T5b (docs/ecir_plan.md, amendment 2026-09-15): one scale_pos_weight for every label,
    # exp(median_j ln(n_-/n_+)) over the labels with positives on the fit rows (set in main)
    "weighted_common": {**_cfg(True), "common_weight": True},
}
# PREREG_v2_capsel (2026-09-18): draws 0-4 of the pair at the T6-selected cap c=5, and the W0 arm started at the
# weighted prior (boost_from_average=False) at c=5 and uncapped (full data, Tier 2).
CAPSEL_CONFIGS: dict[str, dict] = {
    **{f"{arm}_mds5_sub{s}": _cfg(arm == "weighted", 5.0, 0.9, s) for s in range(5) for arm in ("weighted", "unweighted")},
    "weighted_bfa0_mds5": _cfg(True, 5.0, bfa=False),
    "weighted_bfa0": _cfg(True, bfa=False),
}
CONFIGS.update(CAPSEL_CONFIGS)
# PREREG_v4 factorial (code written 2026-09-24, before the plan was registered): on Instacart only the start contrast,
# uncapped and at the fixed 60 trees, W0 (weighted, started at its weighted prior) against the unweighted twin on the
# five 50% draws of the Santander factorial (seeds 10-14); no cap or budget selection. The full-data pair is the
# released weighted_bfa0 / unweighted.
FACTORIAL_CONFIGS: dict[str, dict] = {
    f"fx_{arm}_cinf_h{s}": _cfg(arm != "n", 0.0, 0.5, 10 + s, bfa=arm != "w0") for arm in ("w0", "n") for s in range(5)
}
CONFIGS.update(FACTORIAL_CONFIGS)
# PREREG_v5 (code written 2026-09-25, before prereg/PREREG_v5_factorial.md is registered): the weighted arm from the
# DEFAULT start (boost_from_average), uncapped, at the fixed 60 trees, on the same five 50% draws (seeds 10-14) as
# fx_w0 / fx_n above; the full-data reference is the released `weighted`. Runs record PLAN_V5 (--plan).
PLAN_V5 = "prereg/PREREG_v5_factorial.md"
FACTORIAL_V5_CONFIGS: dict[str, dict] = {f"fx_w_cinf_h{s}": _cfg(True, 0.0, 0.5, 10 + s) for s in range(5)}
CONFIGS.update(FACTORIAL_V5_CONFIGS)
# PREREG_v6 (code written 2026-09-25, before prereg/PREREG_v6_factorial.md is registered): N0, the unweighted twin
# started at W0's start (boost_from_average off; for w = n_neg/n_pos the weighted prior's logit is 0), uncapped, 60 trees,
# on the same five 50% draws; compared with PREREG_v4's fx_w0_cinf_h*. Runs record PLAN_V6 (--plan).
PLAN_V6 = "prereg/PREREG_v6_factorial.md"
FACTORIAL_V6_CONFIGS: dict[str, dict] = {f"fx_n0_cinf_h{s}": _cfg(False, 0.0, 0.5, 10 + s, bfa=False) for s in range(5)}
CONFIGS.update(FACTORIAL_V6_CONFIGS)
# PREREG_v11 (code written 2026-09-29, before prereg/PREREG_v11_crossed.md is registered): the capped cell. The unweighted
# twin (default start) and W0 (started at its weighted prior) at cap 5, the cap PREREG_v2 selected for the weighted arm on
# validation, 60 trees, on the same five 50% draws (seeds 10-14); no selection. Runs record PLAN_V11 (--plan).
PLAN_V11 = "prereg/PREREG_v11_crossed.md"
FACTORIAL_V11_CONFIGS: dict[str, dict] = {
    f"fx_{arm}_c5_h{s}": _cfg(arm != "n", 5.0, 0.5, 10 + s, bfa=arm != "w0") for arm in ("n", "w0") for s in range(5)
}
CONFIGS.update(FACTORIAL_V11_CONFIGS)
PLAN_OF = {**{c: PLAN_V5 for c in FACTORIAL_V5_CONFIGS}, **{c: PLAN_V6 for c in FACTORIAL_V6_CONFIGS},
           **{c: PLAN_V11 for c in FACTORIAL_V11_CONFIGS}}  # configurations of later plans
DEFAULT_CONFIGS = ("unweighted", "weighted", "weighted_mds0.3", "weighted_mds0.7", "weighted_mds1", "weighted_mds2", "weighted_mds5")
SUBSAMPLE_CONFIGS = tuple(c for c in CONFIGS if "_sub" in c and c not in CAPSEL_CONFIGS)
TWIN_CONFIGS = tuple(c for c in CONFIGS if c.startswith("unweighted_mds") and c not in CAPSEL_CONFIGS)
TUNED_CONFIGS = tuple(c for c in CONFIGS if "checkpoints" in CONFIGS[c])


def checkpoints_of(cname: str, cfg: dict, n_trees: int) -> list[tuple[str, int]]:
    """(output config name, rounds) for every checkpoint of a config; one entry for ordinary configs."""
    if "checkpoints" in cfg:
        base = cname.split("_t")[0]
        return [(f"{base}_t{k}", int(k)) for k in cfg["checkpoints"]]
    return [(cname, int(n_trees))]


def base_params(args: argparse.Namespace) -> dict:
    """Training parameters shared by every label and config (1:1 with PerLabelScalePosLGBM /
    LGBMClassifier defaults: objective binary, no subsampling, force_row_wise)."""
    return {
        "objective": "binary",
        "num_leaves": int(args.num_leaves),
        "learning_rate": float(args.learning_rate),
        "seed": int(args.seed),
        "verbose": -1,
        "force_row_wise": True,
        "num_threads": int(args.num_threads),
    }


def label_params(base: dict, cfg: dict, spw: float) -> dict:
    params = dict(base)
    if cfg["weighted"]:
        params["scale_pos_weight"] = float(spw)
    if cfg["max_delta_step"] > 0.0:
        params["max_delta_step"] = float(cfg["max_delta_step"])
    if not cfg.get("boost_from_average", True):
        params["boost_from_average"] = False
    return params


def row_mask_for(cfg: dict, n_train: int) -> np.ndarray | None:
    if cfg["train_subsample"] is None:
        return None
    rng = np.random.default_rng(int(cfg["subsample_seed"]))
    return rng.random(n_train) < float(cfg["train_subsample"])


# --------------------------------------------------------------------------------------
# worker process
# --------------------------------------------------------------------------------------

_G: dict = {}


def _worker_init(features_path: Path, labels_path: Path, row_mask: np.ndarray | None, base: dict, n_trees: int, save_margins: bool = False) -> None:
    os.environ["OMP_NUM_THREADS"] = str(base.get("num_threads", 1))
    import lightgbm as lgb

    f = load_csr_bundle(features_path)
    X_tr, X_va, X_te = f["X_tr"], f["X_va"], f["X_te"]
    Y_tr = load_csr_bundle(labels_path, ("Y_tr",))["Y_tr"]
    if row_mask is not None:
        X_tr = X_tr[row_mask]
        Y_tr = Y_tr[row_mask]
    ds = lgb.Dataset(X_tr, label=np.zeros(X_tr.shape[0], dtype=np.float32), params=dict(base), free_raw_data=False).construct()
    _G.update(lgb=lgb, X_va=X_va, X_te=X_te, Y_tr=Y_tr.tocsc(), ds=ds, base=dict(base), n_trees=int(n_trees), n_train=int(X_tr.shape[0]), save_margins=bool(save_margins))


def _fit_block(task: tuple) -> dict:
    cname, cfg, j0, j1, label_cols, block_path = task
    lgb, ds, base = _G["lgb"], _G["ds"], _G["base"]
    n = _G["n_train"]
    m = len(label_cols)
    ckpts = [k for _n, k in checkpoints_of(cname, cfg, _G["n_trees"])]
    p_va_k = {k: np.empty((_G["X_va"].shape[0], m), np.float32) for k in ckpts}
    p_te_k = {k: np.empty((_G["X_te"].shape[0], m), np.float32) for k in ckpts}
    save_m = _G["save_margins"]
    if save_m:  # ECIR revision, T2: raw margins of the final model, predicted separately so p_* are untouched
        m_va = np.empty((_G["X_va"].shape[0], m), np.float32)
        m_te = np.empty((_G["X_te"].shape[0], m), np.float32)
    n_pos = np.empty(m, np.int64)
    spw = np.empty(m, np.float64)
    fit_sec = np.empty(m, np.float64)
    t_block = time.time()
    for jj, col in enumerate(label_cols):
        t0 = time.time()
        y = np.asarray(_G["Y_tr"][:, int(col)].todense()).ravel().astype(np.float32)
        npos = int(y.sum())
        if not cfg["weighted"]:
            w = 1.0
        elif cfg.get("common_weight"):
            w = float(cfg["common_value"])  # T5b: the same weight for every label, computed in main
        else:
            w = (n - npos) / max(npos, 1)
        ds.set_label(y)
        bst = lgb.train(label_params(base, cfg, w), ds, num_boost_round=_G["n_trees"])
        for k in ckpts:
            p_va_k[k][:, jj] = bst.predict(_G["X_va"], num_iteration=k, num_threads=base["num_threads"])
            p_te_k[k][:, jj] = bst.predict(_G["X_te"], num_iteration=k, num_threads=base["num_threads"])
        if save_m:
            m_va[:, jj] = bst.predict(_G["X_va"], num_iteration=ckpts[-1], raw_score=True, num_threads=base["num_threads"])
            m_te[:, jj] = bst.predict(_G["X_te"], num_iteration=ckpts[-1], raw_score=True, num_threads=base["num_threads"])
        n_pos[jj], spw[jj], fit_sec[jj] = npos, w, time.time() - t0
    arrays = {"n_pos": n_pos, "spw": spw, "fit_sec": fit_sec, "label_cols": np.asarray(label_cols, np.int64)}
    for k in ckpts:
        arrays[f"p_va_{k}"], arrays[f"p_te_{k}"] = p_va_k[k], p_te_k[k]
    if save_m:
        arrays["m_va"], arrays["m_te"] = m_va, m_te
    atomic_savez(block_path, **arrays)
    return {"config": cname, "j0": int(j0), "j1": int(j1), "block_sec": round(time.time() - t_block, 1), "mean_fit_sec": round(float(fit_sec.mean()), 2)}


# --------------------------------------------------------------------------------------
# driver
# --------------------------------------------------------------------------------------


def fit_config_parallel(
    *,
    cname: str,
    cfg: dict,
    features_path: Path,
    labels_path: Path,
    label_cols: np.ndarray,
    work_dir: Path,
    args: argparse.Namespace,
    row_mask: np.ndarray | None,
) -> dict:
    """Fit every column in ``label_cols`` for one config; block checkpoints under work_dir/blocks.
    Returns p_va, p_te (n, len(label_cols)) float32, per-label arrays and timing."""
    block_dir = work_dir / "blocks"
    block_dir.mkdir(parents=True, exist_ok=True)
    label_cols = np.asarray(label_cols, dtype=np.int64)
    blocks: list[tuple[int, int, Path]] = []
    for j0 in range(0, len(label_cols), args.block_size):
        j1 = min(j0 + args.block_size, len(label_cols))
        blocks.append((j0, j1, block_dir / f"block_{j0:06d}_{j1:06d}.npz"))
    tasks = [(cname, cfg, j0, j1, label_cols[j0:j1], bp) for j0, j1, bp in blocks if not bp.exists()]
    log(f"[{cname}] {len(label_cols)} labels in {len(blocks)} blocks; {len(blocks) - len(tasks)} already done; n_jobs={args.n_jobs} num_threads={args.num_threads}")
    base = base_params(args)
    n_trees = int(cfg.get("n_trees", args.n_trees))
    t0 = time.time()
    if tasks:
        with Pool(args.n_jobs, initializer=_worker_init, initargs=(features_path, labels_path, row_mask, base, n_trees, args.save_margins)) as pool:
            for i, r in enumerate(pool.imap_unordered(_fit_block, tasks), 1):
                log(f"  [{cname}] block {r['j0']}-{r['j1']} done ({i}/{len(tasks)}) block {r['block_sec']}s mean fit {r['mean_fit_sec']}s elapsed {time.time() - t0:.0f}s")
    wall = time.time() - t0
    m = len(label_cols)
    ckpts = [k for _n, k in checkpoints_of(cname, cfg, n_trees)]
    p_va = {k: None for k in ckpts}
    p_te = {k: None for k in ckpts}
    m_va = m_te = None
    n_pos = np.empty(m, np.int64)
    spw = np.empty(m, np.float64)
    fit_sec = np.empty(m, np.float64)
    for j0, j1, bp in blocks:
        with np.load(bp) as z:
            assert np.array_equal(z["label_cols"], label_cols[j0:j1]), f"block {bp} label mismatch"
            for k in ckpts:
                if p_va[k] is None:
                    p_va[k] = np.empty((z[f"p_va_{k}"].shape[0], m), np.float32)
                    p_te[k] = np.empty((z[f"p_te_{k}"].shape[0], m), np.float32)
                p_va[k][:, j0:j1] = z[f"p_va_{k}"]
                p_te[k][:, j0:j1] = z[f"p_te_{k}"]
            if args.save_margins:
                assert "m_te" in z.files, f"block {bp} has no margins: it was fitted without --save-margins; delete the blocks directory and rerun"
                if m_va is None:
                    m_va = np.empty((z["m_va"].shape[0], m), np.float32)
                    m_te = np.empty((z["m_te"].shape[0], m), np.float32)
                m_va[:, j0:j1] = z["m_va"]
                m_te[:, j0:j1] = z["m_te"]
            n_pos[j0:j1], spw[j0:j1], fit_sec[j0:j1] = z["n_pos"], z["spw"], z["fit_sec"]
    return {"p_va": p_va, "p_te": p_te, "m_va": m_va, "m_te": m_te, "n_pos": n_pos, "spw": spw, "fit_sec": fit_sec, "wall_sec": wall, "n_blocks_fitted": len(tasks), "block_dir": block_dir, "n_trees": n_trees}


def main() -> None:
    p = argparse.ArgumentParser(description="Matched LightGBM pair on Instacart top-N products")
    p.add_argument("--processed-dir", type=Path, default=HERE / "data" / "processed")
    p.add_argument("--output-dir", type=Path, default=HERE / "outputs_matched_pair")
    p.add_argument("--configs", type=str, default=",".join(DEFAULT_CONFIGS))
    p.add_argument("--n-jobs", type=int, default=12)
    p.add_argument("--num-threads", type=int, default=1, help="LightGBM threads per worker")
    p.add_argument("--block-size", type=int, default=50)
    p.add_argument("--n-trees", type=int, default=60)
    p.add_argument("--learning-rate", type=float, default=0.05)
    p.add_argument("--num-leaves", type=int, default=31)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--n-labels", type=int, default=None, help="smoke: first k top-N columns only")
    p.add_argument("--keep-blocks", action="store_true")
    p.add_argument("--save-margins", action="store_true", help="also write margins.npz (float32 raw margins of the final model, m_te / m_va) next to predictions.npz; p_te / p_va are computed exactly as without it")
    p.add_argument("--log", type=Path, default=None)
    p.add_argument("--machine-code", type=str, default=None, help="A or B (PREREG_v2_capsel runs): records provenance and refuses a dirty tree")
    p.add_argument("--allow-uncommitted", action="store_true", help="smoke runs only")
    p.add_argument("--plan", type=str, default="prereg/PREREG_v2_capsel.md", help="the registration recorded in the provenance")
    args = p.parse_args()
    redirect_log(args.log)

    configs = [c.strip() for c in args.configs.split(",") if c.strip()]
    unknown = [c for c in configs if c not in CONFIGS]
    if unknown:
        sys.exit(f"unknown configs: {unknown}; choose from {list(CONFIGS)}")
    if args.save_margins and any("checkpoints" in CONFIGS[c] for c in configs):
        sys.exit("--save-margins stores the final model's margins only; it is not available for checkpoint configs")
    later = [c for c in configs if c in PLAN_OF]  # PREREG_v5 / v6 configurations: alone, under their own plan
    if later:
        plans = sorted({PLAN_OF[c] for c in later})
        names = ", ".join(Path(p).stem.split("_")[0] for p in plans)
        if len(later) != len(configs) or len(plans) != 1:
            sys.exit(f"{later} belong to {names}: run them in their own invocation, with --plan {plans[0]}")
        if args.machine_code and args.plan != plans[0]:
            sys.exit(f"{later} belong to {names}: pass --plan {plans[0]} (configurations of other plans run in separate invocations)")
    features_path = args.processed_dir / "features.npz"
    labels_path = args.processed_dir / "labels_topN.npz"
    label_meta = json.loads((args.processed_dir / "label_meta.json").read_text(encoding="utf-8"))
    split = json.loads((args.processed_dir / "split.json").read_text(encoding="utf-8"))
    product_ids = np.asarray(label_meta["top_n"]["product_ids"], dtype=np.int64)
    n_labels_total = len(product_ids)
    label_cols = np.arange(n_labels_total if args.n_labels is None else min(args.n_labels, n_labels_total), dtype=np.int64)
    lab = load_csr_bundle(labels_path)
    Y_tr, Y_va, Y_te = lab["Y_tr"], lab["Y_va"], lab["Y_te"]
    n_train_full = int(Y_tr.shape[0])
    log(f"processed: {args.processed_dir}; {n_labels_total} top-N labels; train/val/test rows {Y_tr.shape[0]}/{Y_va.shape[0]}/{Y_te.shape[0]}; fitting {len(label_cols)} labels")
    args.output_dir.mkdir(parents=True, exist_ok=True)

    for cname in configs:
        cfg = CONFIGS[cname]
        outs = checkpoints_of(cname, cfg, args.n_trees)
        out_dir = args.output_dir / cname
        done = all((args.output_dir / oname / "predictions.npz").exists() for oname, _k in outs)
        if done and args.save_margins:
            done = all((args.output_dir / oname / "margins.npz").exists() for oname, _k in outs)
        if done and (cname in FACTORIAL_CONFIGS or cname in PLAN_OF):  # PREREG_v4/v5/v6: run_meta.json, written last, is the completion record
            done = all((args.output_dir / oname / "run_meta.json").exists() for oname, _k in outs)
        if done:
            log(f"[{cname}] already done, skipping")
            continue
        out_dir.mkdir(parents=True, exist_ok=True)
        mask = row_mask_for(cfg, n_train_full)
        n_train = n_train_full if mask is None else int(mask.sum())
        prov = provenance(args.machine_code, args.allow_uncommitted, mask, plan=args.plan) if args.machine_code else None
        if prov is not None and not prov["prereg_commit"] and not args.allow_uncommitted:
            sys.exit(f"{args.plan} has no commit: training starts after the plan is registered (smoke runs: --allow-uncommitted)")
        if cfg.get("common_weight"):  # T5b: exp of the median ln(n_-/n_+) over the fitted labels with positives
            pos = np.asarray((Y_tr if mask is None else Y_tr[mask])[:, label_cols].sum(0)).ravel().astype(np.float64)
            alive = pos > 0
            cfg = {**cfg, "common_value": float(np.exp(np.median(np.log((n_train - pos[alive]) / pos[alive]))))}
            log(f"[{cname}] common scale_pos_weight {cfg['common_value']:.4f} for every label")
        log(f"[{cname}] weighted={cfg['weighted']} max_delta_step={cfg['max_delta_step']} train_subsample={cfg['train_subsample']} n_train={n_train:,}")
        res = fit_config_parallel(cname=cname, cfg=cfg, features_path=features_path, labels_path=labels_path, label_cols=label_cols, work_dir=out_dir, args=args, row_mask=mask)
        Y_te_d = np.asarray(Y_te[:, label_cols].todense()).astype(np.int8)
        Y_va_d = np.asarray(Y_va[:, label_cols].todense()).astype(np.int8)
        y_tr_pos = np.asarray((Y_tr if mask is None else Y_tr[mask])[:, label_cols].sum(0)).ravel().astype(np.int64)
        assert np.array_equal(y_tr_pos, res["n_pos"]), "n_pos from workers differs from the label bundle"
        per_label = [
            {"label": int(product_ids[c]), "n_pos": int(res["n_pos"][i]), "scale_pos_weight": float(res["spw"][i]), "fit_sec": round(float(res["fit_sec"][i]), 2)}
            for i, c in enumerate(label_cols)
        ]
        for oname, k in outs:
          o_dir = args.output_dir / oname
          o_dir.mkdir(parents=True, exist_ok=True)
          out_npz = o_dir / "predictions.npz"
          atomic_savez(out_npz, compressed=True, p_te=res["p_te"][k], p_va=res["p_va"][k], Y_te=Y_te_d, Y_va=Y_va_d)
          meta = {
            "generated_at": datetime.now(UTC).isoformat(),
            "dataset": "instacart",
            "config": oname,
            "trained_as": cname,
            "checkpoint_rounds": int(k),
            "trained_rounds": int(res["n_trees"]),
            "n_train": n_train,
            "n_train_full": n_train_full,
            "n_val": int(Y_va.shape[0]),
            "n_test": int(Y_te.shape[0]),
            "n_labels": int(len(label_cols)),
            "n_trees": int(k),
            "learning_rate": float(args.learning_rate),
            "num_leaves": int(args.num_leaves),
            "random_state": int(args.seed),
            "weighted": bool(cfg["weighted"]),
            "scale_pos_weight": (None if not cfg["weighted"] else f"{cfg['common_value']} for every label (exp of the median over labels of ln(n_neg/n_pos))" if cfg.get("common_weight") else "n_neg/n_pos per label"),
            "common_weight": cfg.get("common_value"),
            "max_delta_step": float(cfg["max_delta_step"]),
            "train_subsample": cfg["train_subsample"],
            "subsample_seed": cfg["subsample_seed"],
            "boost_from_average": bool(cfg.get("boost_from_average", True)),
            "provenance": prov,
            "subsampling": "none (feature_fraction=1.0, bagging off; LightGBM defaults)",
            "api": "lightgbm.train on one shared Dataset per worker, set_label per label; parameters 1:1 with LGBMClassifier via PerLabelScalePosLGBM (parity recorded in results/eda.json)",
            "split_strategy": split["basis_rule"],
            "label_set": label_meta["top_n"]["info"],
            "label_names": [int(product_ids[c]) for c in label_cols],
            "label_cols": label_cols.tolist(),
            "n_jobs": int(args.n_jobs),
            "num_threads": int(args.num_threads),
            "block_size": int(args.block_size),
            "inputs": {"features.npz": sha256(features_path), "labels_topN.npz": sha256(labels_path)},
            "total_fit_sec": round(float(res["fit_sec"].sum()), 1),
            "wall_sec": round(res["wall_sec"], 1),
            "per_label": per_label,
          }
          if args.save_margins:  # ECIR revision, T2
            atomic_savez(o_dir / "margins.npz", compressed=True, m_te=res["m_te"], m_va=res["m_va"])
            meta["margins"] = {"file": "margins.npz", "keys": ["m_te", "m_va"], "dtype": "float32", "note": "raw margins (log-odds) of the final model, predicted separately from p_te / p_va, which are unchanged"}
          atomic_write_json(o_dir / "run_meta.json", meta)
          log(f"[{oname}] wrote {out_npz}")
        if not args.keep_blocks:
            for bp in res["block_dir"].glob("block_*.npz"):
                bp.unlink()
            try:
                res["block_dir"].rmdir()
            except OSError:
                pass
        log(f"[{cname}] done (wall {res['wall_sec']:.0f}s, fit {meta['total_fit_sec']}s)")
    log("done")


if __name__ == "__main__":
    main()
