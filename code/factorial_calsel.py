"""PREREG_v10: two sensitivity analyses of the registered factorial, filed after its results (analysis class B/F).

E2, calibrated selection. The registered factorial selects every arm's cap and number of trees on the raw validation
MAP@K of its full-data fit (factorial_analysis.RULES["selection"]), a score the weight distorts and the deployment
calibration later repairs. E2 re-selects every arm (w, w0, n) on a calibrated validation MAP@K instead: the validation
rows of each full-data cell are split once, by a fixed seeded permutation, into a calibration half (per-label isotonic
regression with the prior fallback, capsel_draws.calibrate) and a selection half (MAP@K of the calibrated scores);
B60 and Bstar are then chosen with factorial_analysis.select (same tie rule). Everything after the selection is the
registered analysis unchanged (factorial_analysis._score): the draws at the selected cells, the deployment protocol,
the paired cluster bootstrap, the categories R1-R5 and the margins; the keep-weight rule of C49 at Bstar, own twin.

I1, inference-time logit adjustment of the calibrated twin. The twin at its registered (raw-selected) Bstar cell is
calibrated under the deployment protocol and its label scores are moved by alpha * ln w_j (logit of the calibrated
probability plus alpha times the log weight of the plan, w_j = n_-,j / n_+,j from the prior meta) at serving; no
model is trained. alpha is chosen on the same validation split from ALPHA_GRID: among the alphas whose calibrated
validation MAP@K is within the MAP@K margin of alpha = 0, the one with the largest validation rare-tercile
recall@K (ties: the smaller alpha). The adjusted twin then plays the weighted arm against the twin in every draw with
the registered categories and the keep-weight rule.

Scope: the main weight only (arms w, w0, n); the milder weight and Instacart's fixed cell are not re-analysed.
Where the calibrated selection picks a cell whose draws were not trained (Santander XGBoost trained draws at its
registered cells only), that comparison is incomplete by the registered rule (fewer than three draws), and the
full-data reference is still reported.

Usage (after PREREG_v10 is committed):
  python code/factorial_calsel.py --setting mulan_bibtex --arrays <root>/bibtex --eps-rare 0.02 --machine-code A --out <json>
  python code/factorial_calsel.py --setting santander_lgbm --arrays <root> --customer-ids <ids.npz> --eps-rare 0.02 --machine-code B --out <json>
  python code/factorial_calsel.py --setting santander_xgb ... --checkpoints 60,120,180,240,300
  python code/factorial_calsel.py --selftest
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import tempfile
import zlib
from datetime import datetime
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import factorial_analysis as fa  # noqa: E402
from capsel_draws import calibrate, summary  # noqa: E402
from factorial_analysis import (  # noqa: E402
    ARMS, B60_CHECKPOINT, BUDGETS, CAP_TAGS, CHECKPOINTS_DEFAULT, DRAWS_DEFAULT, EPS_MAP, METRICS, TWIN, UTC, WEIGHTED,
    ArrayReader, MissingCell, _clusters, _log, _score, cell_name, check_run_meta, compare_pairs, config_name, load_prior,
    plan_guard, rare_tercile_mask, row_metrics_k, select,
)
from run_experiment import atomic_write_json, map_at_k  # noqa: E402
from run_provenance import provenance  # noqa: E402

ROOT = HERE.parent
PLAN_V10 = "prereg/PREREG_v10_calsel.md"
SPEC_VERSION = "CALSEL_SPEC 2026-09-28"
VAL_SPLIT_SEED = 1010  # the one validation split (calibration half, selection half), shared by E2 and I1
ALPHA_GRID = (0.0, 0.1, 0.25, 0.5, 0.75, 1.0)
LA_KEY = ("la", "twin", 0)  # the adjusted twin's key in the rows of compare_pairs
LOG = fa.LOG  # the factorial's invocation log (run_provenance ignores its appends); lines start with "calsel"
RULES_V10 = {
    "validation_split": f"np.random.default_rng({VAL_SPLIT_SEED}).permutation(n_va): the first n_va // 2 rows fit the calibrator, the "
    "rest select; the same split for every cell of a setting",
    "e2_selection": "per arm (w, w0, n) on the full-data fits: per-label isotonic regression with the prior fallback fitted on the "
    "calibration half, MAP@K of the calibrated scores on the selection half (run_experiment.map_at_k); B60: the cap at "
    "checkpoint 60; Bstar: (cap, checkpoint); factorial_analysis.select's tie rule",
    "e2_after_selection": "factorial_analysis._score unchanged: draws at the selected cells, deployment protocol, paired cluster "
    "bootstrap, capsel_draws.summary / categorize, margins of the plan",
    "keep_rule": "C49 at Bstar, own twin: kept if one utility is R2 and the other R2 or R3; undecided if either has fewer than "
    "three draws; otherwise the twin",
    "i1_score": "logit(clip(calibrated twin probability, 1e-9, 1 - 1e-9)) + alpha * ln w_j, ln w_j = ln((n_train - n_pos) / n_pos) "
    "with n_pos clipped to [1, n_train - 1], from the prior meta",
    "i1_alpha": f"from {list(ALPHA_GRID)} on the validation split (twin at its registered Bstar cell, calibrated on the "
    "calibration half): among the alphas whose selection-half MAP@K is at least that of alpha = 0 minus the MAP@K margin, "
    "the largest selection-half rare-tercile recall@K; ties: the smaller alpha",
    "i1_decision": "the adjusted twin in the weighted arm's role against the twin (twin minus adjusted), every draw, the "
    "registered categories and the keep-weight rule",
}


def code_of(category: str) -> str:
    """'R2 weighted advantage (n = 4)' -> 'R2'; 'incomplete' -> 'incomplete'."""
    return category.split()[0] if category.startswith("R") else "incomplete"


def keep_verdict(cat_map: str, cat_rare: str) -> str:
    """C49 (the display's keep_verdict) on two category strings."""
    cm, cr = code_of(cat_map), code_of(cat_rare)
    if "incomplete" in (cm, cr):
        return "undecided"
    if (cm == "R2" and cr in ("R2", "R3")) or (cr == "R2" and cm in ("R2", "R3")):
        return "kept"
    return "twin"


def val_split(n_va: int, seed: int = VAL_SPLIT_SEED) -> tuple[np.ndarray, np.ndarray]:
    perm = np.random.default_rng(seed).permutation(n_va)
    h = n_va // 2
    return np.sort(perm[:h]), np.sort(perm[h:])


def calibrated_val(a: dict, prior: np.ndarray, k: int, fit: np.ndarray, sel: np.ndarray) -> np.ndarray:
    cal, _ = calibrate(a["p_va"][fit], a["Y_va"][fit], a["p_va"][sel], prior)
    return cal


def log_weights(meta_path: Path) -> np.ndarray:
    pm = json.loads(meta_path.read_text(encoding="utf-8"))
    n_train = int(pm["n_train"])
    n_pos = np.clip(np.array([d["n_pos"] for d in pm["per_label"]], dtype=np.float64), 1, n_train - 1)
    return np.log((n_train - n_pos) / n_pos)


def adjusted(cal: np.ndarray, ln_w: np.ndarray, alpha: float) -> np.ndarray:
    q = np.clip(cal.astype(np.float64), 1e-9, 1 - 1e-9)
    return np.log(q) - np.log1p(-q) + alpha * ln_w


def rare_recall(m: dict) -> float | None:
    den = float(m["rare_pos"].sum())
    return None if den == 0 else float(m["rare_hit"].sum()) / den


def choose_alpha(vals: dict[float, dict], eps_map: float) -> float:
    base = vals[0.0]["map_at_k"]
    ok = [a for a in ALPHA_GRID if vals[a]["map_at_k"] >= base - eps_map]
    best = max((vals[a]["rare_tercile_recall_at_k"] or 0.0) for a in ok)
    return min(a for a in ok if (vals[a]["rare_tercile_recall_at_k"] or 0.0) == best)


def analyse_calsel(setting: str, arrays: Path, prior_meta: Path, customer_ids: Path | None, k: int, checkpoints: list[int], eps_map: float, eps_rare: float, draws: list[str],
                   role_names: dict[str, str] | None = None, role_roots: dict[str, Path] | None = None) -> dict:
    """role_names / role_roots (PREREG_v14): a role played by another arm from its own root, as factorial_analysis --roles
    (e.g. {"n": "n0"} with N0's root: E2 with N0 as the twin); with them I1 is not computed."""
    names = {**{a: a for a in ARMS}, **(role_names or {})}
    roots = {**{a: arrays for a in ARMS}, **(role_roots or {})}
    checkpoints = sorted(int(t) for t in checkpoints)
    if B60_CHECKPOINT not in checkpoints:
        raise SystemExit(f"refused: checkpoint {B60_CHECKPOINT} (budget B60) is not among {checkpoints}")
    prior = load_prior(prior_meta)
    L = len(prior)
    rare = rare_tercile_mask(prior)
    k_eff = min(k, L)
    ln_w = log_weights(prior_meta)
    reader = ArrayReader(arrays)
    result: dict = {
        "setting": setting, "spec_version": SPEC_VERSION, "registered_spec": fa.SPEC_VERSION, "rules_v10": RULES_V10, "rules_registered": fa.RULES,
        "k": {"requested": k, "effective": k_eff, "n_labels": L}, "eps": {"map_at_k": eps_map, "rare_tercile_recall_at_k": eps_rare},
        "arms": {"weighted": list(WEIGHTED), "twin": TWIN}, "caps": list(CAP_TAGS), "checkpoints": checkpoints, "draws": list(draws),
        "rare_tercile_labels": [int(j) for j in np.flatnonzero(rare)],
    }
    fit = sel_rows = None
    sel_raw: dict[str, dict] = {}
    sel_cal: dict[str, dict] = {}
    for arm in ARMS:
        raw_vals: dict[tuple[str, int], float] = {}
        cal_vals: dict[tuple[str, int], float] = {}
        for cap in CAP_TAGS:
            check_run_meta(roots[arm], config_name(names[arm], cap, "full"), checkpoints)
            for t in checkpoints:
                try:
                    a = reader.get_dir(cell_name((names[arm], cap, t), "full"), roots[arm] / config_name(names[arm], cap, "full") / f"T{t}")
                except MissingCell as e:
                    raise SystemExit(f"refused: full-data cell {e} is missing; the selection needs every cell") from e
                if fit is None:
                    fit, sel_rows = val_split(len(a["Y_va"]))
                    result["validation_split"] = {"seed": VAL_SPLIT_SEED, "n_validation": int(len(a["Y_va"])), "n_fit": int(len(fit)), "n_select": int(len(sel_rows)),
                                                  "rows_sha256": hashlib.sha256(fit.astype(np.int64).tobytes()).hexdigest()}
                raw_vals[(cap, t)] = map_at_k(a["Y_va"], a["p_va"], k_eff)
                cal_vals[(cap, t)] = map_at_k(a["Y_va"][sel_rows], calibrated_val(a, prior, k_eff, fit, sel_rows), k_eff)
                del a
        sel_raw[arm] = {"B60": select({c: v for c, v in raw_vals.items() if c[1] == B60_CHECKPOINT}), "Bstar": select(raw_vals)}
        sel_cal[arm] = {"validation_calibrated_map_at_k": {cap: {str(t): float(cal_vals[(cap, t)]) for t in checkpoints} for cap in CAP_TAGS},
                        "B60": select({c: v for c, v in cal_vals.items() if c[1] == B60_CHECKPOINT}), "Bstar": select(cal_vals)}
        for b in BUDGETS:  # select() names its value after the raw rule; say what it is here
            sel_cal[arm][b]["validation_calibrated_map_at_k"] = sel_cal[arm][b].pop("validation_raw_map_at_k")
        _log(f"{arm}: registered Bstar c{sel_raw[arm]['Bstar']['cap']} T{sel_raw[arm]['Bstar']['checkpoint']}; calibrated Bstar c{sel_cal[arm]['Bstar']['cap']} T{sel_cal[arm]['Bstar']['checkpoint']}")
    result["selection_registered_recomputed"] = sel_raw
    result["selection"] = sel_cal
    result["selection_changed"] = {arm: {b: (sel_raw[arm][b]["cap"], sel_raw[arm][b]["checkpoint"]) != (sel_cal[arm][b]["cap"], sel_cal[arm][b]["checkpoint"]) for b in BUDGETS} for arm in ARMS}

    def cell_of(sel: dict, arm: str, budget: str) -> tuple[str, str, int]:
        return (arm, sel[arm][budget]["cap"], sel[arm][budget]["checkpoint"])

    pairs_plan: dict = {b: {arm: {"own": (cell_of(sel_cal, arm, b), cell_of(sel_cal, TWIN, b))} for arm in WEIGHTED} for b in BUDGETS}
    pid_of = {pair: f"{pair[0][0]}/c{pair[0][1]}/T{pair[0][2]}|{pair[1][0]}/c{pair[1][1]}/T{pair[1][2]}" for b in pairs_plan.values() for x in b.values() for pair in x.values()}
    cells = sorted({c for pair in pid_of for c in pair}, key=lambda c: (ARMS.index(c[0]), CAP_TAGS.index(c[1]), c[2]))

    def resolve(c: tuple, draw: str) -> tuple[str, Path]:
        return cell_name((names[c[0]], c[1], c[2]), draw), roots[c[0]] / config_name(names[c[0]], c[1], draw) / f"T{c[2]}"

    result = _score(result, reader, pairs_plan, pid_of, cells, resolve, draws, True, prior, rare, k_eff, prior_meta, customer_ids, eps_map, eps_rare)
    result["keep"] = {arm: keep_verdict(result["summaries"]["Bstar"][arm]["own"]["map_at_k"]["decision"]["category"],
                                        result["summaries"]["Bstar"][arm]["own"]["rare_tercile_recall_at_k"]["decision"]["category"]) for arm in WEIGHTED}
    _log(f"E2 keep at Bstar: {result['keep']}")
    if role_names or role_roots:  # PREREG_v14: E2 with another twin; I1 is not part of it
        result["roles"] = {"names": names, "roots": {r: str(Path(v).name) for r, v in roots.items()}}
        return result

    # I1: the twin at its registered Bstar cell, adjusted by alpha * ln w_j at serving
    tc = cell_of(sel_raw, TWIN, "Bstar")
    a = reader.get(*tc[:2], "full", tc[2])
    cal_sel = calibrated_val(a, prior, k_eff, fit, sel_rows)
    y_sel = a["Y_va"][sel_rows]
    del a
    vals = {}
    for al in ALPHA_GRID:
        m = row_metrics_k(y_sel, adjusted(cal_sel, ln_w, al), rare, k_eff)
        vals[al] = {"map_at_k": float(m["ap"].mean()), "rare_tercile_recall_at_k": rare_recall(m)}
    alpha = choose_alpha(vals, eps_map)
    _log(f"I1: twin cell c{tc[1]} T{tc[2]}; alpha {alpha}")
    la: dict = {"twin_cell": cell_name(tc, "{draw}"), "alpha_grid": list(ALPHA_GRID), "validation": {str(al): v for al, v in vals.items()}, "alpha": alpha}
    per_draw: dict[str, dict] = {}
    clusters_keep, unit = _clusters(reader.y_te, customer_ids)  # type: ignore[arg-type]
    for draw in ["full", *draws]:
        try:
            a = reader.get(*tc[:2], draw, tc[2])
        except MissingCell as e:
            _log(f"I1 {draw}: {e} missing")
            continue
        cal_te, n_dead = calibrate(a["p_va"], a["Y_va"], a["p_te"], prior)
        twin_rows = {"cal": row_metrics_k(a["Y_te"], cal_te, rare, k_eff), "raw": row_metrics_k(a["Y_te"], a["p_te"], rare, k_eff), "n_dead": n_dead}
        la_rows = row_metrics_k(a["Y_te"], adjusted(cal_te, ln_w, alpha), rare, k_eff)
        rows = {tc: twin_rows, LA_KEY: {"cal": la_rows, "raw": la_rows, "n_dead": n_dead}}
        per_draw[draw] = compare_pairs(rows, {"la": (LA_KEY, tc)}, clusters_keep)["la"]
        del a
    la["full_data_reference"] = per_draw.pop("full", None)
    la["per_draw"] = per_draw
    la["summaries"] = {metric: summary({int(d[1:]): blk for d, blk in per_draw.items() if blk[key] is not None}, key, eps_map if metric == "map_at_k" else eps_rare) for metric, key in METRICS.items()}
    la["keep"] = keep_verdict(la["summaries"]["map_at_k"]["decision"]["category"], la["summaries"]["rare_tercile_recall_at_k"]["decision"]["category"])
    la["bootstrap_unit"] = unit
    _log(f"I1 keep (adjusted twin against the twin): {la['keep']}")
    result["logit_adjustment"] = la
    return result


# ---- self-test on synthetic arrays (no plan needed) --------------------------------------------------------------


def _write_npz(d: Path, y_va: np.ndarray, y_te: np.ndarray, z_va: np.ndarray, z_te: np.ndarray) -> None:
    d.mkdir(parents=True, exist_ok=True)
    np.savez(d / "predictions.npz", p_te=(1 / (1 + np.exp(-z_te))).astype(np.float32), p_va=(1 / (1 + np.exp(-z_va))).astype(np.float32), Y_te=y_te, Y_va=y_va)


def write_selection_synthetic(root: Path, checkpoints: list[int], n_va: int = 1600, n_te: int = 700, L: int = 12, seed: int = 3) -> Path:
    """Arrays in the spec layout where the raw and the calibrated selection of W disagree: W's cell (2, 120) ranks well
    within labels (quality 1.6) but carries a large label-dependent logit offset that wrecks the raw cross-label order;
    W's cell (5, 60) is mediocre (0.7) with no offset; every other W cell is poor (0.2). The twin and W0 are plain.
    Raw selection of W: (5, 60); calibrated selection: (2, 120)."""
    rng, pi, y_va, y_te = fa._synthetic_labels(seed, n_va, n_te, L)
    n_full = 10_000
    per_label = fa._synthetic_per_label(pi, n_full)
    lpi = np.log(pi) - np.log1p(-pi)
    offset = 6.0 * np.linspace(-1, 1, L)[rng.permutation(L)]
    for arm in ARMS:
        for cap in CAP_TAGS:
            for draw in ("full", *DRAWS_DEFAULT):
                cfg = root / config_name(arm, cap, draw)
                meta = {"config": cfg.name, "arm": arm, "cap": cap, "draw": draw, "checkpoints": list(checkpoints), "n_train": n_full if draw == "full" else n_full // 2, "n_train_full": n_full, "per_label": per_label, "synthetic": True}
                for t in checkpoints:
                    q, off = (0.9, 0.0) if arm != "w" else ({("2", 120): (1.6, 1.0), ("5", 60): (0.7, 0.0)}.get((cap, t), (0.2, 0.0)))
                    r = np.random.default_rng(zlib.crc32(f"{arm}|{cap}|{t}|{draw}".encode()))
                    z_va = lpi + q * (2 * y_va - 1) + r.normal(0, 1, y_va.shape) + off * offset
                    z_te = lpi + q * (2 * y_te - 1) + r.normal(0, 1, y_te.shape) + off * offset
                    _write_npz(cfg / f"T{t}", y_va, y_te, z_va, z_te)
                    (cfg / f"T{t}" / "run_meta.json").write_text(json.dumps({**meta, "checkpoint": t}), encoding="utf-8", newline="\n")
                (cfg / "run_meta.json").write_text(json.dumps(meta), encoding="utf-8", newline="\n")
    return fa._synthetic_customer_ids(rng, root, n_te)


def selftest() -> None:
    global ALPHA_GRID
    checks: list[tuple[str, bool]] = []
    # the keep rule (C49)
    kv = [("R2 weighted advantage", "R3 practically equivalent", "kept"), ("R3 practically equivalent", "R2 stable weighted advantage", "kept"),
          ("R2 weighted advantage", "R5 unresolved", "twin"), ("R1 stable twin advantage", "R2 weighted advantage", "twin"),
          ("incomplete", "R2 weighted advantage", "undecided"), ("R2 weighted advantage (n = 4)", "R2 weighted advantage (n = 3)", "kept"),
          ("R4 directional twin advantage", "R3 practically equivalent", "twin")]
    checks.append(("keep rule truth table", all(keep_verdict(a, b) == v for a, b, v in kv)))
    # the validation split
    f1, s1 = val_split(1001)
    f2, s2 = val_split(1001)
    checks.append(("split deterministic, disjoint, complete", np.array_equal(f1, f2) and np.array_equal(s1, s2) and len(np.intersect1d(f1, s1)) == 0 and len(f1) + len(s1) == 1001))
    # alpha choice
    vals = {0.0: {"map_at_k": 0.50, "rare_tercile_recall_at_k": 0.10}, 0.1: {"map_at_k": 0.498, "rare_tercile_recall_at_k": 0.12}, 0.25: {"map_at_k": 0.497, "rare_tercile_recall_at_k": 0.12},
            0.5: {"map_at_k": 0.49, "rare_tercile_recall_at_k": 0.20}, 0.75: {"map_at_k": 0.48, "rare_tercile_recall_at_k": 0.25}, 1.0: {"map_at_k": 0.47, "rare_tercile_recall_at_k": 0.30}}
    checks.append(("alpha: largest rare recall within the MAP margin, ties to the smaller alpha", choose_alpha(vals, 0.005) == 0.1))
    checks.append(("alpha 0 leaves the calibrated order", np.array_equal(np.argsort(-adjusted(np.array([[0.2, 0.5, 0.1]]), np.array([3.0, 0.0, 5.0]), 0.0), axis=1), np.array([[1, 0, 2]]))))
    with tempfile.TemporaryDirectory() as td:
        cps = [60, 120, 180]
        # (a) raw and calibrated selections of W disagree as planted; every step runs end to end
        root = Path(td) / "sel"
        ids = write_selection_synthetic(root, cps)
        r = analyse_calsel("synthetic_sel", root, root / config_name(TWIN, "inf", "full") / "run_meta.json", ids, 7, cps, EPS_MAP, 0.01, list(DRAWS_DEFAULT))
        rs, cs = r["selection_registered_recomputed"]["w"]["Bstar"], r["selection"]["w"]["Bstar"]
        checks.append(("raw selection of W is the planted (5, 60)", (rs["cap"], rs["checkpoint"]) == ("5", 60)))
        checks.append(("calibrated selection of W is the planted (2, 120)", (cs["cap"], cs["checkpoint"]) == ("2", 120)))
        checks.append(("E2 categories and keep verdicts exist", set(r["keep"]) == set(WEIGHTED) and all(v in ("kept", "twin", "undecided") for v in r["keep"].values())))
        la = r["logit_adjustment"]
        checks.append(("I1 alpha from the grid, five draws compared", la["alpha"] in ALPHA_GRID and len(la["per_draw"]) == 5))
        # (b) a null: the weighted arms differ from the twin by a per-label logit shift only, which the calibrator undoes;
        # the calibrated selections of all arms coincide and every E2 difference is zero
        root2 = Path(td) / "null"
        ids2 = fa.write_synthetic(root2, "null", cps)
        r2 = analyse_calsel("synthetic_null", root2, root2 / config_name(TWIN, "inf", "full") / "run_meta.json", ids2, 7, cps, EPS_MAP, 0.01, list(DRAWS_DEFAULT))
        same = all((r2["selection"][a]["Bstar"]["cap"], r2["selection"][a]["Bstar"]["checkpoint"]) == (r2["selection"][TWIN]["Bstar"]["cap"], r2["selection"][TWIN]["Bstar"]["checkpoint"]) for a in WEIGHTED)
        checks.append(("null: calibrated selections coincide across arms", same))
        pts = [r2["per_draw"][d]["Bstar"][a]["own"]["delta_map"]["point"] for d in DRAWS_DEFAULT for a in WEIGHTED]
        checks.append(("null: every calibrated difference is at most 1e-3 (float32 storage)", max(abs(p) for p in pts) <= 1e-3))
        checks.append(("null: the twin is kept (no R2)", all(v == "twin" for v in r2["keep"].values())))
        # (c) alpha forced to 0: the adjusted twin equals the twin in every draw
        saved = ALPHA_GRID
        ALPHA_GRID = (0.0,)
        try:
            r3 = analyse_calsel("synthetic_alpha0", root2, root2 / config_name(TWIN, "inf", "full") / "run_meta.json", ids2, 7, cps, EPS_MAP, 0.01, list(DRAWS_DEFAULT))
        finally:
            ALPHA_GRID = saved
        la0 = r3["logit_adjustment"]
        checks.append(("alpha 0: every adjusted-minus-twin difference is exactly zero", all(la0["per_draw"][d]["delta_map"]["point"] == 0.0 and la0["per_draw"][d]["delta_rare"]["point"] == 0.0 for d in DRAWS_DEFAULT)))
        checks.append(("alpha 0: the twin is kept", la0["keep"] == "twin"))
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(("PASS " if ok else "FAIL ") + n)
    if bad:
        raise SystemExit(f"selftest failed: {bad}")
    print(f"selftest: {len(checks)} checks passed")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--setting")
    ap.add_argument("--arrays", type=Path, help="root holding the fx_* configs of the main weight (w, w0, n)")
    ap.add_argument("--prior-meta", type=Path, default=None, help="default <arrays>/fx_n_cinf_full/run_meta.json")
    ap.add_argument("--customer-ids", type=Path, default=None, help="Santander: npz with te_ncodpers")
    ap.add_argument("--k", type=int, default=7)
    ap.add_argument("--checkpoints", default=",".join(str(t) for t in CHECKPOINTS_DEFAULT))
    ap.add_argument("--eps-map", type=float, default=EPS_MAP)
    ap.add_argument("--eps-rare", type=float, default=None)
    ap.add_argument("--draws", default=",".join(DRAWS_DEFAULT))
    ap.add_argument("--machine-code", default=None)
    ap.add_argument("--allow-uncommitted", action="store_true", help="smoke runs only; recorded in the provenance")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--plan", default=PLAN_V10, help="the registration guarded and recorded (PREREG_v14 for --roles)")
    ap.add_argument("--roles", default=None, help='PREREG_v14: role=arm pairs, e.g. "n=n0" (N0 plays the twin)')
    ap.add_argument("--role-arrays", default=None, help="PREREG_v14: role=root pairs for roles whose configurations are not under --arrays")
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    absent = [f"--{f.replace('_', '-')}" for f in ("setting", "arrays", "eps_rare", "machine_code", "out") if getattr(args, f) is None]
    if absent:
        ap.error("required: " + ", ".join(absent))
    if args.setting.startswith("santander") and args.customer_ids is None:
        ap.error("Santander settings are resampled by customer: pass --customer-ids")
    if args.setting.startswith("instacart"):
        ap.error("Instacart's registered cell is fixed (no selection): PREREG_v10 does not re-analyse it")
    draws = [d.strip() for d in args.draws.split(",") if d.strip()]
    checkpoints = [int(t) for t in args.checkpoints.split(",") if t.strip()]
    now = datetime.now(UTC)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a", encoding="utf-8", newline="\n") as f:
        f.write(f"calsel {now.isoformat()} setting={args.setting} out={args.out.name} eps_map={args.eps_map} eps_rare={args.eps_rare} plan={args.plan} roles={args.roles}\n")
    role_names = dict(x.split("=", 1) for x in args.roles.split(",")) if args.roles else None
    role_roots = {r: Path(v) for r, v in (x.split("=", 1) for x in args.role_arrays.split(","))} if args.role_arrays else None
    if (role_names or role_roots) and args.plan == PLAN_V10:
        ap.error("--roles/--role-arrays are PREREG_v14's: pass --plan prereg/PREREG_v14_calsel_n0.md")
    plan = plan_guard(plan=args.plan)  # before any array is read
    prov = provenance(args.machine_code, args.allow_uncommitted, plan=args.plan)
    prior_meta = args.prior_meta or args.arrays / config_name(TWIN, "inf", "full") / "run_meta.json"
    result = analyse_calsel(args.setting, args.arrays, prior_meta, args.customer_ids, args.k, checkpoints, args.eps_map, args.eps_rare, draws,
                            role_names=role_names, role_roots=role_roots)
    result["plan"] = plan
    result["provenance"] = prov
    result["generated_at"] = now.isoformat()
    atomic_write_json(args.out, result)
    _log(f"wrote {args.out}")


if __name__ == "__main__":
    main()
