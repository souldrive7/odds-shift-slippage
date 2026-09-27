#!/usr/bin/env python3
"""Registered descriptive diagnostic C65: does score-level slippage predict the ranking consequence, label by label?

For each opened factorial setting, weighted arm, budget (or fixed cell) and analysed draw, at the same configuration
as the twin (the same cap and checkpoint; the pairs of C55 (6)), per label j with ln w_j > 0:
  - the realized share of ln w_j and the score-level slippage s_j = ln w_j (1 - share_j), exactly as C55 (6)
    computes them (code/factorial_slippage_diagnostic.py, twin_shift.pair_ratio per label);
  - the step-budget bound of Theorem 1 (b) at the cell: 2 T eta c with T the checkpoint, eta = 0.05, c the cap
    (uncapped: no bound); from the default start a label with ln w_j > 2 T eta c cannot realize its promise ("bound
    binds"); the guarantee is checked per label: share_j <= 2 T eta c / ln w_j (default start) or
    |share_j - 1| <= 2 T eta c / ln w_j (weighted-prior start), with a float32 tolerance;
  - the ranking consequence under the registered deployment protocol (capsel_draws.calibrate on each arm's
    validation rows, applied to its test rows, identically for both arms; top-K by the same stable argsort as
    capsel_draws.row_metrics; the rows with at least one positive, as the registered metrics use): label j's
    recall@K (test positives of j in the top K of their rows) and exposure@K (rows that show j in their top K) for
    the weighted arm and the twin, and their differences, weighted minus twin;
  - summaries over the labels with ln w_j > 0, an inner cell and at least one test positive: Spearman rank
    correlations of s_j with the recall@K difference and of ln w_j with the exposure@K difference; the median
    recall@K difference among the labels whose bound binds and among the others; the guarantee count; the
    rare-tercile subset (the analysis's rare labels) separately; and the sum over the rare labels reproduced against
    capsel_draws.summarize (a self-check of the implementation, not a result).
Labelled "registered descriptive diagnostic (C65); enters no rule". It changes no category, verdict or sentence; the
supplement prints its table and the Discussion quotes one descriptive sentence fixed by C65.

What is read: exactly what C55 (6)'s diagnostic reads (the analysis JSON, the two cells' predictions.npz, the
weighted configuration's run_meta.json for ln w_j, the prior meta), plus each cell's p_va and Y_va for the calibrator.

Usage (as factorial_slippage_diagnostic.py, whose readers it reuses):
  python code/factorial_label_diagnostic.py --analysis <setting>_factorial.json --arrays <root> [--twin-arrays <root>]
      --prior-meta <run_meta.json> [--setting <name>] [--arms w,w0 | wh,w0h] [--flat-layout | --fixed-checkpoint <t>]
      [--fixed-trees <t>] --out <json>
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import factorial_slippage_diagnostic as fsd  # noqa: E402  (readers and the C55 (6) arithmetic, reused)
from capsel_draws import K, calibrate, row_metrics, summarize  # noqa: E402
from factorial_analysis import load_prior  # noqa: E402
from run_experiment import atomic_write_json  # noqa: E402
from twin_shift import pair_ratio  # noqa: E402

_TZ = timezone.utc
LABEL = "registered descriptive diagnostic (C65); enters no rule"
CODE_VERSION = "factorial_label_diagnostic 2026-09-27 (C65)"
ETA = 0.05  # the learning rate of every factorial arm (PREREG_v4 section 2)
GUARANTEE_TOL = 1e-3  # float32 storage of the probabilities and the median over rows
DEFINITION = ("per label j with ln w_j > 0 at the same configuration as the twin: realized share and slippage as C55 (6); "
              "bound 2 T eta c (Theorem 1 (b)), binds when ln w_j > 2 T eta c from the default start; guarantee share_j <= "
              "2 T eta c / ln w_j (default start) or |share_j - 1| <= 2 T eta c / ln w_j (weighted-prior start); recall@K and "
              "exposure@K of label j under the registered deployment protocol (calibrated, rows with a positive, stable "
              "argsort), weighted minus twin; Spearman correlations and medians over the labels with a test positive")


def _refuse(msg: str) -> None:
    fsd._refuse(msg)


def load_cell(d: Path, name: str) -> dict:
    f = d / "predictions.npz"
    if not f.is_file():
        _refuse(f"{name}/predictions.npz is missing under the arrays root")
    with np.load(f) as z:
        arm = {k: z[k] for k in ("p_te", "p_va", "Y_te", "Y_va")}
    arm["hash"] = hashlib.sha256(arm["p_te"].tobytes() + arm["p_va"].tobytes()).hexdigest()
    return arm


def cap_of(config: str) -> float:
    m = re.search(r"_c(0\.3|0\.7|1|2|5|inf)_", config)
    if not m:
        _refuse(f"no cap tag in the configuration name {config!r}")
    return float("inf") if m.group(1) == "inf" else float(m.group(1))


def per_label_consequence(y: np.ndarray, s_w: np.ndarray, s_n: np.ndarray, k: int) -> dict[str, np.ndarray]:
    """On the rows with at least one positive: per label, test positives, hits in the top k and rows showing the
    label in the top k, for the weighted arm and the twin (the same stable argsort as capsel_draws.row_metrics)."""
    keep = y.sum(1) > 0
    y = y[keep]
    L = y.shape[1]
    out = {"positives": y.sum(0).astype(np.int64), "n_rows": int(keep.sum())}
    for tag, s in (("W", s_w[keep]), ("N", s_n[keep])):
        idx = np.argsort(-s, axis=1, kind="stable")[:, :k]
        shown = np.zeros((len(y), L), dtype=bool)
        np.put_along_axis(shown, idx, True, axis=1)
        out[f"hits_{tag}"] = (shown & (y == 1)).sum(0).astype(np.int64)
        out[f"exposure_{tag}"] = shown.sum(0).astype(np.int64)
    return out


def _spearman(a: np.ndarray, b: np.ndarray) -> float | None:
    if len(a) < 3 or np.ptp(a) == 0 or np.ptp(b) == 0:
        return None
    r = spearmanr(a, b).statistic
    return None if not np.isfinite(r) else float(r)


def _median(v: np.ndarray) -> float | None:
    return float(np.median(v)) if len(v) else None


def diagnose_cell(w: dict, n: dict, ln_w: np.ndarray, prior: np.ndarray, rare: np.ndarray, cap: float, trees: int, start: str, k: int) -> dict:
    """One weighted cell against its same-configuration twin: the C65 block."""
    qw, q0 = np.asarray(w["p_te"], dtype=np.float32), np.asarray(n["p_te"], dtype=np.float32)
    if qw.shape != q0.shape or not np.array_equal(w["Y_te"], n["Y_te"]):
        _refuse("the weighted arm and the twin differ in shape or test labels")
    L = qw.shape[1]
    share = np.array([pair_ratio(qw[:, [j]], q0[:, [j]], ln_w[[j]])["ratio_median"] if ln_w[j] > 0 else None for j in range(L)], dtype=object)
    have_share = np.array([r is not None for r in share])
    share_f = np.array([r if r is not None else np.nan for r in share], dtype=np.float64)
    slip = ln_w * (1.0 - share_f)
    budget = 2.0 * trees * ETA * cap if np.isfinite(cap) else np.inf
    bound_share = np.where(ln_w > 0, budget / np.where(ln_w > 0, ln_w, 1.0), np.nan)
    binds = (ln_w > budget) & (ln_w > 0)
    if start == "default":
        met = share_f <= bound_share + GUARANTEE_TOL
    else:
        met = np.abs(share_f - 1.0) <= bound_share + GUARANTEE_TOL
    cal_w, dead_w = calibrate(w["p_va"], w["Y_va"], w["p_te"], prior)
    cal_n, dead_n = calibrate(n["p_va"], n["Y_va"], n["p_te"], prior)
    c = per_label_consequence(w["Y_te"], cal_w, cal_n, k)
    pos = c["positives"].astype(np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        rec_w = np.where(pos > 0, c["hits_W"] / pos, np.nan)
        rec_n = np.where(pos > 0, c["hits_N"] / pos, np.nan)
    d_rec = rec_w - rec_n
    d_exp = (c["exposure_W"] - c["exposure_N"]).astype(np.float64)
    # self-check: the registered rare-tercile recall@K of both arms from the same per-label counts
    rm_w, rm_n = row_metrics(w["Y_te"], cal_w, rare.astype(np.float64)), row_metrics(n["Y_te"], cal_n, rare.astype(np.float64))
    reg_w, reg_n = summarize(rm_w)["rare_tercile_recall7"], summarize(rm_n)["rare_tercile_recall7"]
    rp = float(pos[rare].sum())
    mine_w = float(c["hits_W"][rare].sum() / rp) if rp > 0 else None
    mine_n = float(c["hits_N"][rare].sum() / rp) if rp > 0 else None
    if k == K and reg_w is not None and (abs(mine_w - reg_w) > 1e-9 or abs(mine_n - reg_n) > 1e-9):
        _refuse(f"the per-label hits do not reproduce capsel_draws' rare-tercile recall@{K} ({mine_w} vs {reg_w}; {mine_n} vs {reg_n})")
    use = have_share & (pos > 0) & (ln_w > 0)
    use_finite = use & np.isfinite(bound_share)

    def block(mask: np.ndarray) -> dict:
        m = mask & use
        binds_m, free_m = m & binds, m & ~binds
        return {
            "n_labels": int(m.sum()),
            "spearman_slippage_vs_delta_recall": _spearman(slip[m], d_rec[m]),
            "spearman_share_vs_delta_recall": _spearman(share_f[m], d_rec[m]),
            "spearman_ln_w_vs_delta_exposure": _spearman(ln_w[m], d_exp[m]),
            "median_delta_recall": _median(d_rec[m]),
            "median_delta_exposure": _median(d_exp[m]),
            "median_slippage_nat": _median(slip[m]),
            "median_share": _median(share_f[m]),
            "bound_binds": {"n_labels": int(binds_m.sum()), "median_delta_recall": _median(d_rec[binds_m]), "median_share": _median(share_f[binds_m])},
            "bound_free": {"n_labels": int(free_m.sum()), "median_delta_recall": _median(d_rec[free_m]), "median_share": _median(share_f[free_m])},
            "guarantee": {"n_checked": int((mask & use_finite).sum()), "n_met": int((mask & use_finite & met).sum())},
        }

    small = L <= fsd.PER_LABEL_MAX
    return {
        "cell": {"cap": None if not np.isfinite(cap) else cap, "trees": int(trees), "start": start, "two_T_eta_c": None if not np.isfinite(budget) else float(budget), "k": int(k)},
        "all_labels": block(np.ones(L, dtype=bool)),
        "rare_tercile": block(rare),
        "calibration": {"n_dead_W": int(dead_w), "n_dead_N": int(dead_n), "rows_with_a_positive": c["n_rows"]},
        "self_check_rare_tercile_recall": {"weighted": mine_w, "twin": mine_n, "capsel_draws": [reg_w, reg_n]},
        "per_label": None if not small else {
            "ln_w": ln_w.tolist(), "share": [None if not have_share[j] else float(share_f[j]) for j in range(L)],
            "slippage_nat": [None if not have_share[j] else float(slip[j]) for j in range(L)],
            "bound_binds": binds.tolist(), "guarantee_met": [bool(met[j]) if (have_share[j] and np.isfinite(bound_share[j])) else None for j in range(L)],
            "positives": c["positives"].tolist(), "recall_W": [None if pos[j] == 0 else float(rec_w[j]) for j in range(L)],
            "recall_N": [None if pos[j] == 0 else float(rec_n[j]) for j in range(L)],
            "exposure_W": c["exposure_W"].tolist(), "exposure_N": c["exposure_N"].tolist(), "rare": rare.tolist()},
    }


def run(analysis_path: Path, arrays: Path, twin_arrays: Path | None, prior_meta: Path, setting: str | None, arms: list[str],
        flat_layout: bool = False, fixed_checkpoint: int | None = None, fixed_trees: int | None = None) -> dict:
    analysis = json.loads(analysis_path.read_text(encoding="utf-8"))
    name = analysis.get("setting")
    if setting is not None and setting != name:
        _refuse(f"--setting {setting!r} but the analysis is of setting {name!r}")
    setting = str(name)
    fixed = analysis.get("mode") == "fixed"
    if (flat_layout or fixed_checkpoint is not None) and not fixed:
        _refuse("--flat-layout / --fixed-checkpoint describe a fixed cell; this analysis is in the selection mode")
    if fixed:
        layout = analysis.get("layout")
        if flat_layout and layout != "flat":
            _refuse(f"--flat-layout but the analysis records layout {layout!r}")
        if fixed_checkpoint is not None and layout != f"T{fixed_checkpoint}":
            _refuse(f"--fixed-checkpoint {fixed_checkpoint} but the analysis records layout {layout!r}")
        if layout == "flat" and fixed_trees is None:
            _refuse("a flat fixed cell records no checkpoint: pass --fixed-trees (Instacart's cells: 60)")
    for a in arms:
        if a not in fsd.ROLE_OF:
            _refuse(f"unknown arm {a!r}; the arms are w, w0 (PREREG_v4/v5) or wh, w0h (PREREG_v6)")
    L = fsd.label_count(prior_meta)
    prior = load_prior(prior_meta)
    rare_labels = analysis.get("rare_tercile_labels")
    if not isinstance(rare_labels, list):
        _refuse("the analysis records no rare_tercile_labels")
    rare = np.zeros(L, dtype=bool)
    rare[np.array(rare_labels, dtype=int)] = True
    k = int((analysis.get("k") or {}).get("effective", K))
    roots = {"weighted": arrays, "twin": twin_arrays if twin_arrays is not None else arrays}
    analysis_hashes = (analysis.get("inputs") or {}).get("arrays_content_sha256") or {}
    budgets = [fsd.FIXED_BUDGET] if fixed else list(fsd.BUDGETS)
    out: dict = {}
    inputs: dict[str, str] = {}
    draws_done: dict[str, list[str]] = {}
    for arm in arms:
        start = "default" if arm in ("w", "wh") else "weighted_prior"
        for budget in budgets:
            tpl = fsd.cell_templates(analysis, arm, budget)
            draws = fsd.analysed_draws(analysis, arm, budget)
            if not draws:
                _refuse(f"the analysis scored no draw for arm {arm} at budget {budget}")
            draws_done[f"{arm}/{budget}"] = draws
            trees = tpl["checkpoint"] if tpl["checkpoint"] is not None else fixed_trees
            cap = cap_of(tpl["weighted"]) if tpl["cap"] is None else (float("inf") if tpl["cap"] == "inf" else float(tpl["cap"]))
            for draw in draws:
                w_name, w_dir, w_cfg = fsd.resolve_cell(tpl["weighted"], draw, roots["weighted"])
                n_name, n_dir, _ = fsd.resolve_cell(tpl["twin"], draw, roots["twin"])
                ln_w, field = fsd.load_ln_w(w_cfg, L)
                w, n = load_cell(w_dir, w_name), load_cell(n_dir, n_name)
                for nm, h in ((w_name, w["hash"]), (n_name, n["hash"])):
                    rec = analysis_hashes.get(nm)
                    if rec is not None and rec != h:
                        _refuse(f"{nm}: content hash {h[:12]} differs from the analysis's {str(rec)[:12]}; not the arrays the analysis read")
                    inputs[nm] = h
                if w["p_te"].shape[1] != L:
                    _refuse(f"{w_name} holds {w['p_te'].shape[1]} labels, the prior meta {L}")
                block = diagnose_cell(w, n, ln_w, prior, rare, cap, int(trees), start, k)
                block["cells"] = {"weighted": w_name, "twin": n_name, "ln_w_source": f"{field} of {Path(tpl['weighted']).parts[0]}/run_meta.json"}
                out.setdefault(arm, {}).setdefault(budget, {})[draw] = block
                a = block["all_labels"]
                print(f"[C65] {setting} {arm} {budget} {draw}: n {a['n_labels']}, rho(slippage, d recall) {a['spearman_slippage_vs_delta_recall']}, "
                      f"rho(ln w, d exposure) {a['spearman_ln_w_vs_delta_exposure']}, guarantee {a['guarantee']['n_met']}/{a['guarantee']['n_checked']}", flush=True)
    meta = {
        "label": LABEL, "code_version": CODE_VERSION, "definition": DEFINITION, "generated_at": datetime.now(_TZ).isoformat(),
        "setting": setting, "arms": list(arms), "roles": {a: fsd.ROLE_OF[a] for a in arms}, "budgets": budgets, "draws_analysed": draws_done,
        "k": k, "eta": ETA, "mode": "fixed" if fixed else "selection", "layout": analysis.get("layout") if fixed else "fx_{arm}_c{cap}_{draw}/T{t}",
        "inputs": {"analysis": {"file": fsd._ref_label(analysis_path), "sha256": fsd._sha256_file(analysis_path), "setting": setting, "plan": (analysis.get("plan") or {}).get("path")},
                   "prior_meta": {"file": fsd._ref_label(prior_meta), "sha256": fsd._sha256_file(prior_meta), "n_labels": L},
                   "arrays_root": fsd._ref_label(roots["weighted"]), "twin_arrays_root": fsd._ref_label(roots["twin"]),
                   "arrays_content_sha256": dict(sorted(inputs.items())), "hashes_checked_against_analysis": sum(1 for kk in inputs if kk in analysis_hashes)},
    }
    return {"_meta": meta, setting: out}


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--analysis", type=Path, required=True)
    ap.add_argument("--arrays", type=Path, required=True)
    ap.add_argument("--twin-arrays", type=Path, default=None)
    ap.add_argument("--prior-meta", type=Path, required=True)
    ap.add_argument("--setting", default=None)
    ap.add_argument("--arms", default="w,w0")
    ap.add_argument("--flat-layout", action="store_true")
    ap.add_argument("--fixed-checkpoint", type=int, default=None)
    ap.add_argument("--fixed-trees", type=int, default=None, help="the trees of a flat fixed cell (Instacart: 60)")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    arms = [s.strip() for s in a.arms.split(",") if s.strip()]
    res = run(a.analysis, a.arrays, a.twin_arrays, a.prior_meta, a.setting, arms, a.flat_layout, a.fixed_checkpoint, a.fixed_trees)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_json(a.out, res)
    print(f"[C65] wrote {a.out}")


if __name__ == "__main__":
    main()
