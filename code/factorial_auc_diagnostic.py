#!/usr/bin/env python3
"""Descriptive diagnostic C46 (6): the within-label AUC of W, W0 and N at their B* selections on the full-data fits
(test rows), per prevalence tercile, and of the released Santander pair at c = 2. It decides nothing.

Registered text (deviation C46 (6), fixed before any factorial result was read): "Descriptive diagnostic, no
decision: the within-label AUC of W, W0 and N at their B* selections on the full-data fits (test rows), per
prevalence tercile, and the within-label AUC of the released Santander pair at c = 2."

Definition used here (stated before the sealed outputs are opened):
  Within-label AUC of label j = the Mann-Whitney AUC of the stored test scores p_te[:, j] against Y_te[:, j] over
  all stored test rows, average ranks for ties; undefined (None, excluded from every summary) when the label has no
  positive or no negative test row. The stored scores are the raw probabilities; a per-label monotone calibration
  leaves the within-label AUC unchanged up to ties, so the calibrated arms have the same AUC.
  Prevalence terciles by the training prevalence n_pos / n_train of the prior meta (the file the analysis was
  given), np.argsort(pi, kind="stable"): rare = the L // 3 lowest (factorial_analysis.rare_tercile_mask, the
  analysis's rare tercile), middle = the next L // 3, common = the rest. Per arm and tercile: mean, median, min,
  max of the defined labels' AUCs and their count; beside them the mean over labels defined in both arms of
  AUC(W) - AUC(N) and AUC(W0) - AUC(N).

What is read, and nothing else:
  --analysis     one code/factorial_analysis.py output in the selection mode. Keys read: setting, mode,
                 selection[role]["Bstar"] (cap, checkpoint) for the roles w, w0, n, arm_configs (PREREG_v6: the
                 configuration arm playing each role), full_data_reference["Bstar"] (the recorded full-data cell
                 names, cross-checked when present), rare_tercile_labels (cross-checked), k.n_labels,
                 inputs.arrays_content_sha256 (the content hash of every cell the analysis read; the arrays read
                 here must match). Refused: a fixed-mode analysis (no selection) and an analysis without the
                 selection.
  --arrays       the root of the configurations (fx_{arm}_c{cap}_full/T{t}/predictions.npz); --twin-arrays the
                 twin's root where PREREG_v6 keeps them apart.
  --prior-meta   the prior meta of the analysis (per_label n_pos, n_train).
  --released-weighted / --released-twin   the two configuration directories of the released pair at c = 2
                 (predictions.npz each, as code/datasets.py locates them: <arrays dir>/weighted_mds2 and
                 <arrays dir>/unweighted_mds2); --released-prior-meta their prior meta (default: the twin
                 directory's run_meta.json). Without them the released-pair block prints "not computed".

Output: a JSON with _meta.label = "descriptive diagnostic (C46 (6)); no decision" and, with --tex, a LaTeX table
body (mean AUC per arm and tercile). --tex-from renders that table from earlier outputs instead.

Usage:
  python code/factorial_auc_diagnostic.py --analysis <setting>_factorial.json --arrays <root> [--twin-arrays <root>]
      --prior-meta <run_meta.json> [--released-weighted <dir> --released-twin <dir> [--released-prior-meta <run_meta.json>]]
      --out <json> [--tex <tex>]
  python code/factorial_auc_diagnostic.py --tex-from <json> [<json> ...] --tex <tex>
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
from factorial_analysis import load_prior, rare_tercile_mask  # noqa: E402  (the analysis's own prevalence and rare tercile)
from run_experiment import atomic_write_json  # noqa: E402

_TZ = timezone.utc
LABEL = "descriptive diagnostic (C46 (6)); no decision"
CODE_VERSION = "factorial_auc_diagnostic 2026-09-26 (C46 (6))"
DEFINITION = ("within-label AUC = Mann-Whitney AUC of the stored test scores against the test labels over all stored test rows, average "
              "ranks for ties, undefined without both classes; terciles by training prevalence n_pos / n_train of the prior meta "
              "(argsort stable): rare = the L // 3 lowest (the analysis's rare tercile), middle = the next L // 3, common = the rest; "
              "arms W, W0, N at their B* selections on the full-data fits; the released pair at c = 2 beside them; no decision")
ROLES = ("w", "w0", "n")
ROLE_TEX = {"w": "W", "w0": "W0", "n": "N"}
TERCILES = ("rare", "middle", "common")
BSTAR = "Bstar"
PER_LABEL_MAX = 100
SETTING_NAMES = {  # as the paper names the settings; an unknown key prints as it is
    "santander_lgbm": "Santander LightGBM", "santander_xgb": "Santander XGBoost", "mulan_corel5k": "corel5k", "mulan_bibtex": "bibtex",
    "mulan_corel16k": "corel16k", "mulan_enron": "enron", "mulan_bookmarks": "bookmarks",
    "santander_lgbm_mild": "Santander LightGBM, milder weight", "mulan_corel5k_mild": "corel5k, milder weight", "mulan_bibtex_mild": "bibtex, milder weight",
    "mulan_corel16k_mild": "corel16k, milder weight", "mulan_enron_mild": "enron, milder weight",
}


def _refuse(msg: str) -> None:
    raise SystemExit(f"refused: {msg}")


def _sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _ref_label(p: Path) -> str:
    p = Path(p)
    return f"{p.parent.name}/{p.name}"


# ---- the statistic --------------------------------------------------------------------------------------------------


def auc_within_label(scores: np.ndarray, y: np.ndarray) -> float | None:
    """Mann-Whitney AUC with average ranks for ties; None when a class is absent."""
    s = np.asarray(scores, dtype=np.float64).ravel()
    pos = np.asarray(y).ravel().astype(bool)
    n1 = int(pos.sum())
    n0 = int(len(pos) - n1)
    if n1 == 0 or n0 == 0:
        return None
    _uniq, inv, counts = np.unique(s, return_inverse=True, return_counts=True)
    starts = np.cumsum(counts) - counts + 1  # 1-based rank of the first member of each tie group
    ranks = (starts + (counts - 1) / 2.0)[inv]
    return float((ranks[pos].sum() - n1 * (n1 + 1) / 2.0) / (n1 * n0))


def auc_per_label(p: np.ndarray, y: np.ndarray) -> list[float | None]:
    if p.shape != y.shape or p.ndim != 2:
        _refuse(f"scores and labels differ in shape: {p.shape} against {y.shape}")
    return [auc_within_label(p[:, j], y[:, j]) for j in range(p.shape[1])]


def terciles_of(prior: np.ndarray) -> dict[str, list[int]]:
    """Label indices per prevalence tercile; the rare tercile is the analysis's (rare_tercile_mask)."""
    L = len(prior)
    order = np.argsort(prior, kind="stable")
    third = L // 3
    out = {"rare": [int(j) for j in order[:third]], "middle": [int(j) for j in order[third: 2 * third]], "common": [int(j) for j in order[2 * third:]]}
    if set(out["rare"]) != set(int(j) for j in np.flatnonzero(rare_tercile_mask(prior))):
        _refuse("the rare tercile does not reproduce factorial_analysis.rare_tercile_mask")  # cannot happen; a guard on the reuse
    return out


def _stats(vals: list[float], n_labels: int) -> dict:
    v = np.asarray(vals, dtype=np.float64)
    if len(v) == 0:
        return {"mean": None, "median": None, "min": None, "max": None, "n_defined": 0, "n_labels": n_labels}
    return {"mean": float(v.mean()), "median": float(np.median(v)), "min": float(v.min()), "max": float(v.max()), "n_defined": int(len(v)), "n_labels": n_labels}


def summarize(aucs: list[float | None], terc: dict[str, list[int]]) -> dict:
    out = {t: _stats([aucs[j] for j in idx if aucs[j] is not None], len(idx)) for t, idx in terc.items()}
    out["all"] = _stats([a for a in aucs if a is not None], len(aucs))
    return out


def arm_block(p_te: np.ndarray, y_te: np.ndarray, terc: dict[str, list[int]]) -> dict:
    aucs = auc_per_label(p_te, y_te)
    return {"by_tercile": summarize(aucs, terc), "per_label": aucs if len(aucs) <= PER_LABEL_MAX else None,
            "n_undefined_labels": sum(a is None for a in aucs)}


def differences(aucs: dict[str, list[float | None]], terc: dict[str, list[int]], twin: str = "n") -> dict:
    """Mean over labels defined in both arms of AUC(arm) - AUC(twin), per tercile and over all labels."""
    out: dict = {}
    groups = {**terc, "all": sorted(j for idx in terc.values() for j in idx)}
    for arm, a in aucs.items():
        if arm == twin:
            continue
        n = aucs[twin]
        out[f"{arm}_minus_{twin}"] = {}
        for t, idx in groups.items():
            d = [a[j] - n[j] for j in idx if a[j] is not None and n[j] is not None]
            out[f"{arm}_minus_{twin}"][t] = {"mean": float(np.mean(d)) if d else None, "n_labels": len(d)}
    return out


# ---- inputs --------------------------------------------------------------------------------------------------------


def load_predictions(d: Path, name: str) -> tuple[np.ndarray, np.ndarray, str]:
    f = d / "predictions.npz"
    if not f.is_file():
        _refuse(f"{name}/predictions.npz is missing under the arrays root")
    with np.load(f) as z:
        p_te, p_va, y_te = z["p_te"], z["p_va"], z["Y_te"]
    return p_te, y_te, hashlib.sha256(p_te.tobytes() + p_va.tobytes()).hexdigest()


def _get(d: object, *keys: str) -> object | None:
    for k in keys:
        if not isinstance(d, dict) or k not in d:
            return None
        d = d[k]
    return d


def bstar_cells(analysis: dict) -> dict[str, dict]:
    """{role: {config_arm, cap, checkpoint, cell}} of the B* selections; refuses without the full-data selection."""
    if analysis.get("mode") == "fixed":
        _refuse("the diagnostic is defined at the B* selections of the full-data fits; a fixed-mode analysis (Instacart's cell) has no selection")
    sel = analysis.get("selection")
    if not isinstance(sel, dict):
        _refuse("the analysis holds no selection block; the full-data selection is missing")
    cfgs = analysis.get("arm_configs") or {}
    out: dict[str, dict] = {}
    for role in ROLES:
        s = _get(sel, role, BSTAR)
        if not isinstance(s, dict) or "cap" not in s or "checkpoint" not in s:
            _refuse(f"the analysis lacks selection[{role}][{BSTAR}]; the full-data selection is missing")
        cfg = cfgs.get(role)
        arm = cfg.split("_")[1] if isinstance(cfg, str) and cfg.startswith("fx_") else role
        cap, t = str(s["cap"]), int(s["checkpoint"])
        out[role] = {"config_arm": arm, "cap": cap, "checkpoint": t, "cell": f"fx_{arm}_c{cap}_full/T{t}"}
    ref = _get(analysis, "full_data_reference", BSTAR)
    if isinstance(ref, dict):  # cross-check against the names the analysis recorded for its full-data reference
        for role in ("w", "w0"):
            blk = _get(ref, role, "own")
            if isinstance(blk, dict):
                if blk.get("weighted") != out[role]["cell"]:
                    _refuse(f"full_data_reference[{BSTAR}][{role}].weighted = {blk.get('weighted')!r} is not the selected cell {out[role]['cell']!r}")
                if blk.get("twin") != out["n"]["cell"]:
                    _refuse(f"full_data_reference[{BSTAR}][{role}].twin = {blk.get('twin')!r} is not the twin's selected cell {out['n']['cell']!r}")
    return out


def diagnose_analysis(analysis_path: Path, arrays: Path, twin_arrays: Path | None, prior_meta: Path) -> tuple[dict, dict]:
    analysis = json.loads(analysis_path.read_text(encoding="utf-8"))
    setting = analysis.get("setting")
    if not isinstance(setting, str):
        _refuse("the analysis names no setting")
    cells = bstar_cells(analysis)
    prior = load_prior(prior_meta)
    L = len(prior)
    n_labels = _get(analysis, "k", "n_labels")
    if n_labels is not None and int(n_labels) != L:
        _refuse(f"the prior meta holds {L} labels, the analysis {n_labels}")
    terc = terciles_of(prior)
    recorded_rare = analysis.get("rare_tercile_labels")
    if recorded_rare is not None and sorted(int(j) for j in recorded_rare) != sorted(terc["rare"]):  # the analysis stores the labels sorted; terciles_of keeps argsort order
        _refuse("the rare tercile of the prior meta differs from the analysis's rare_tercile_labels")
    roots = {"w": arrays, "w0": arrays, "n": twin_arrays if twin_arrays is not None else arrays}
    recorded = _get(analysis, "inputs", "arrays_content_sha256") or {}
    preds: dict[str, np.ndarray] = {}
    y_ref = None
    inputs: dict[str, str] = {}
    for role, c in cells.items():
        if Path(c["cell"]).is_absolute() or ".." in Path(c["cell"]).parts:
            _refuse(f"cell {c['cell']!r} is not a relative path under the arrays root")
        p_te, y_te, h = load_predictions(roots[role] / c["cell"], c["cell"])
        rec = recorded.get(c["cell"]) if isinstance(recorded, dict) else None
        if rec is not None and rec != h:
            _refuse(f"{c['cell']}: content hash {h[:12]} differs from the analysis's {str(rec)[:12]}; not the arrays the analysis read")
        if p_te.shape[1] != L:
            _refuse(f"{c['cell']} holds {p_te.shape[1]} labels, the prior meta {L}")
        if y_ref is None:
            y_ref = y_te
        elif not np.array_equal(y_ref, y_te):
            _refuse(f"{c['cell']} carries different test labels from the first cell read")
        preds[role] = p_te
        inputs[c["cell"]] = h
        c["sha256"] = h
    blocks = {role: arm_block(preds[role], y_ref, terc) for role in ROLES}  # type: ignore[arg-type]
    aucs = {role: auc_per_label(preds[role], y_ref) for role in ROLES}  # type: ignore[arg-type]
    result = {
        "setting": setting,
        "mode": "selection",
        "budget": BSTAR,
        "fits": "full-data fits, test rows",
        "cells": cells,
        "n_test_rows": int(y_ref.shape[0]),  # type: ignore[union-attr]
        "n_labels": L,
        "terciles": terc,
        "prevalence": {"source": _ref_label(prior_meta), "min": float(prior.min()), "median": float(np.median(prior)), "max": float(prior.max())},
        "auc": blocks,
        "differences": differences(aucs, terc),
    }
    meta_inputs = {
        "analysis": {"file": _ref_label(analysis_path), "sha256": _sha256_file(analysis_path), "setting": setting, "spec_version": analysis.get("spec_version"),
                     "plan": _get(analysis, "plan", "path")},
        "prior_meta": {"file": _ref_label(prior_meta), "sha256": _sha256_file(prior_meta), "n_labels": L},
        "arrays_root": _ref_label(arrays),
        "twin_arrays_root": _ref_label(roots["n"]),
        "arrays_content_sha256": dict(sorted(inputs.items())),
        "hashes_checked_against_analysis": sum(1 for k in inputs if isinstance(recorded, dict) and k in recorded),
    }
    for role in ROLES:
        print(f"[C46 (6)] {setting} {ROLE_TEX[role]} at B* ({cells[role]['cell']}): mean within-label AUC "
              + ", ".join(f"{t} {blocks[role]['by_tercile'][t]['mean']}" for t in (*TERCILES, "all")), flush=True)
    return result, meta_inputs


def diagnose_released_pair(weighted_dir: Path, twin_dir: Path, prior_meta: Path) -> tuple[dict, dict]:
    prior = load_prior(prior_meta)
    L = len(prior)
    terc = terciles_of(prior)
    p_w, y_w, h_w = load_predictions(weighted_dir, _ref_label(weighted_dir))
    p_n, y_n, h_n = load_predictions(twin_dir, _ref_label(twin_dir))
    if not np.array_equal(y_w, y_n):
        _refuse("the released pair's two configurations carry different test labels")
    if p_w.shape[1] != L:
        _refuse(f"the released pair holds {p_w.shape[1]} labels, its prior meta {L}")
    meta_path = twin_dir / "run_meta.json"
    run_meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.is_file() else {}
    aucs = {"w": auc_per_label(p_w, y_w), "n": auc_per_label(p_n, y_n)}
    result = {
        "cells": {"w": {"cell": _ref_label(weighted_dir), "sha256": h_w}, "n": {"cell": _ref_label(twin_dir), "sha256": h_n}},
        "max_delta_step": run_meta.get("max_delta_step"),
        "n_trees": run_meta.get("n_trees"),
        "n_test_rows": int(y_w.shape[0]),
        "n_labels": L,
        "terciles": terc,
        "prevalence": {"source": _ref_label(prior_meta), "min": float(prior.min()), "median": float(np.median(prior)), "max": float(prior.max())},
        "auc": {"w": arm_block(p_w, y_w, terc), "n": arm_block(p_n, y_n, terc)},
        "differences": differences(aucs, terc),
    }
    meta_inputs = {"weighted": {"file": _ref_label(weighted_dir), "sha256": h_w}, "twin": {"file": _ref_label(twin_dir), "sha256": h_n},
                   "prior_meta": {"file": _ref_label(prior_meta), "sha256": _sha256_file(prior_meta), "n_labels": L}}
    for role in ("w", "n"):
        print(f"[C46 (6)] released pair {ROLE_TEX[role]}: mean within-label AUC "
              + ", ".join(f"{t} {result['auc'][role]['by_tercile'][t]['mean']}" for t in (*TERCILES, "all")), flush=True)
    return result, meta_inputs


# ---- the table -----------------------------------------------------------------------------------------------------


def _f(x: float | None) -> str:
    return r"\mbox{--}" if x is None else f"{x:.3f}"


def render_tex(results: list[dict]) -> str:
    """Mean within-label AUC per arm and prevalence tercile (and over all labels), the number of labels with a
    defined AUC in parentheses when it is below the tercile's size; one block per setting, the released pair last."""
    for r in results:
        if r.get("_meta", {}).get("label") != LABEL:
            raise SystemExit(f"refused: a JSON without the label {LABEL!r} is not a C46 (6) output")
    L = [
        f"% {LABEL}. Written by code/factorial_auc_diagnostic.py ({CODE_VERSION}); no number is typed by hand.",
        "% Mean within-label AUC (Mann-Whitney, average ranks for ties, all stored test rows) of each arm at its B* selection on the",
        "% full-data fits, per training-prevalence tercile of the prior meta and over all labels; (k) = labels with a defined AUC when",
        "% fewer than the tercile's labels have both classes on the test rows; the released pair at c = 2 beside them. Descriptive only.",
        r"\begingroup\setlength{\tabcolsep}{4pt}\footnotesize",
        r"\begin{tabular}{@{}llcccc@{}}",
        r"\toprule",
        r"setting & arm & rare & middle & common & all \\",
        r"\midrule",
    ]

    def cell(st: dict) -> str:
        txt = _f(st["mean"])
        return txt if st["n_defined"] == st["n_labels"] or st["mean"] is None else f"{txt} ({st['n_defined']})"

    def rows(name: str, block: dict, roles: tuple[str, ...]) -> None:
        for i, role in enumerate(roles):
            bt = block["auc"][role]["by_tercile"]
            L.append(" & ".join([name.replace("_", r"\_") if i == 0 else "", ROLE_TEX[role], *[cell(bt[t]) for t in (*TERCILES, "all")]]) + r" \\")

    for r in results:
        fx = r.get("factorial")
        if isinstance(fx, dict):
            rows(f"{SETTING_NAMES.get(fx['setting'], fx['setting'])} (B$^{{*}}$, full-data fits)", fx, ROLES)
    for r in results:
        rp = r.get("released_pair")
        if isinstance(rp, dict):
            cap = rp.get("max_delta_step")
            rows("released pair" + (f" (c = {cap:g})" if isinstance(cap, (int, float)) else ""), rp, ("w", "n"))
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    return "\n".join(L) + "\n"


# ---- command line --------------------------------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--analysis", type=Path, default=None, help="a factorial_analysis output in the selection mode")
    ap.add_argument("--arrays", type=Path, default=None, help="root of the configurations (fx_{arm}_c{cap}_full/T{t})")
    ap.add_argument("--twin-arrays", type=Path, default=None, help="the twin's root when kept apart (PREREG_v6)")
    ap.add_argument("--prior-meta", type=Path, default=None, help="the prior meta the analysis was given")
    ap.add_argument("--released-weighted", type=Path, default=None, help="the released weighted configuration directory at c = 2 (weighted_mds2)")
    ap.add_argument("--released-twin", type=Path, default=None, help="the released unweighted configuration directory at c = 2 (unweighted_mds2)")
    ap.add_argument("--released-prior-meta", type=Path, default=None, help="prior meta of the released pair (default: <released-twin>/run_meta.json)")
    ap.add_argument("--out", type=Path, default=None, help="the JSON output")
    ap.add_argument("--tex", type=Path, default=None, help="a LaTeX table body of this output (or of --tex-from)")
    ap.add_argument("--tex-from", type=Path, nargs="*", default=None, help="earlier outputs to render together with --tex")
    args = ap.parse_args(argv)

    if args.tex_from is not None:
        if args.tex is None or args.analysis is not None or args.released_weighted is not None:
            ap.error("--tex-from takes --tex and nothing to compute")
        results = [json.loads(p.read_text(encoding="utf-8")) for p in args.tex_from]
        args.tex.parent.mkdir(parents=True, exist_ok=True)
        args.tex.write_text(render_tex(results), encoding="utf-8", newline="\n")
        print(f"[C46 (6)] wrote {args.tex.name} from {len(results)} outputs ({LABEL})", flush=True)
        return
    if args.analysis is None and args.released_weighted is None:
        ap.error("nothing to compute: pass --analysis (with --arrays and --prior-meta) and/or --released-weighted with --released-twin")
    if args.out is None:
        ap.error("--out is required")
    if (args.released_weighted is None) != (args.released_twin is None):
        ap.error("--released-weighted and --released-twin go together")
    out: dict = {"_meta": {"label": LABEL, "code_version": CODE_VERSION, "definition": DEFINITION, "generated_at": datetime.now(_TZ).isoformat(), "inputs": {}}}
    if args.analysis is not None:
        if args.arrays is None or args.prior_meta is None:
            ap.error("--analysis needs --arrays and --prior-meta")
        fx, inputs = diagnose_analysis(args.analysis, args.arrays, args.twin_arrays, args.prior_meta)
        out["factorial"] = fx
        out["_meta"]["inputs"]["factorial"] = inputs
    else:
        out["factorial"] = "not computed: no --analysis was given"
    if args.released_weighted is not None:
        pm = args.released_prior_meta or (args.released_twin / "run_meta.json")
        rp, inputs = diagnose_released_pair(args.released_weighted, args.released_twin, pm)
        out["released_pair"] = rp
        out["_meta"]["inputs"]["released_pair"] = inputs
    else:
        out["released_pair"] = "not computed: no --released-weighted / --released-twin was given"
    atomic_write_json(args.out, out)
    print(f"[C46 (6)] wrote {args.out.name} ({LABEL})", flush=True)
    if args.tex is not None:
        args.tex.parent.mkdir(parents=True, exist_ok=True)
        args.tex.write_text(render_tex([out]), encoding="utf-8", newline="\n")
        print(f"[C46 (6)] wrote {args.tex.name}", flush=True)


if __name__ == "__main__":
    main()
