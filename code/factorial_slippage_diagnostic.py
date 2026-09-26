#!/usr/bin/env python3
"""Registered descriptive diagnostic C55 (6): the realized share of the promised shift and the score-level slippage
of every weighted arm of the factorial against its twin at the same cap and checkpoint. It enters no rule.

Registered definition (deviation C55 (6), filed before the sealed factorial outputs are opened; run only after the
author opens them):

  For each factorial setting, each weighted arm (W, W0; Wh and W0h where analysed), each budget (B60, B*) and each
  analysed draw, and for Instacart's cell, from the stored test predictions of the weighted arm and of the twin at
  the same cap and checkpoint, the realized share per label j with ln w_j > 0 is the median, over the test cells in
  which both stored probabilities lie strictly inside (0, 1), of (logit p_W - logit p_N) / ln w_j in float32, as
  code/twin_shift.py's pair_ratio computes it for the released pairs; the table reports the median and quartiles of
  the realized share over labels, the number of labels with such a cell, and the share of the weighted arm's test
  cells stored at exactly 1.0; score-level slippage per label is ln w_j (1 - realized share).
  Labelled "registered descriptive diagnostic (C55 (6)); enters no rule".

What is read, and nothing else:
  --analysis    one code/factorial_analysis.py output. Selection mode: selection[arm][budget] gives the selected
                (cap, checkpoint) of the weighted arm, compared_cells[budget][arm]["same_config"] the weighted cell
                and the twin at the same cap and checkpoint as "<config>/T<t>" templates with {draw}, draws the
                draws, per_draw[draw][budget][arm] which draws were analysed, arm_configs (PREREG_v6) which
                configuration arm plays each role, inputs.arrays_content_sha256 the content hash of every cell the
                analysis read. Fixed mode (Instacart): compared_cells["fixed"][arm]["own"] is the pair at the one
                fixed cell (the same cap and checkpoint by construction) and layout is "flat" or "T<t>".
  --arrays      the root of the weighted arms' configurations; --twin-arrays the twin's root where PREREG_v6 keeps
                them apart (as factorial_analysis's --twin-arrays), otherwise --arrays.
  --prior-meta  the prior meta of the analysis (label count and n_pos; the same file the analysis was given).
  ln w_j is the weight the weighted configuration recorded per label in its own run_meta.json (scale_pos_weight, or
  pos_weight; the same field code/datasets.py's spw reads for the released pairs), so Wh and W0h carry their own
  milder weight; the analysis JSON's content hash of each cell must equal the array read here.

Usage:
  python code/factorial_slippage_diagnostic.py --analysis <setting>_factorial.json --arrays <root> [--twin-arrays <root>]
      --prior-meta <run_meta.json> [--setting <name>] [--arms w,w0 | wh,w0h] --out <json>
  Instacart: ... --flat-layout   (or --fixed-checkpoint <t> for a T<t> layout); both are cross-checks of the
      analysis's recorded layout.
Table: scripts/make_slippage_diagnostic_table.py --in <json> [<json> ...] --out <tex>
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
from run_experiment import atomic_write_json  # noqa: E402
from twin_shift import _logit32, pair_ratio  # noqa: E402  (reused, not re-implemented)

_TZ = timezone.utc
LABEL = "registered descriptive diagnostic (C55 (6)); enters no rule"
CODE_VERSION = "factorial_slippage_diagnostic 2026-09-26 (C55 (6))"
DEFINITION = ("per label j with ln w_j > 0: the median over the test cells with both stored float32 probabilities strictly inside "
              "(0, 1) of (logit p_W - logit p_N) / ln w_j (twin_shift.pair_ratio); the twin at the same cap and checkpoint; "
              "median and quartiles over labels; score-level slippage per label = ln w_j (1 - realized share); "
              "share_exact_one = share of an arm's test cells stored at exactly 1.0")
ROLE_OF = {"w": "w", "w0": "w0", "wh": "w", "w0h": "w0"}  # the analysis keys every result by role
TWIN = "n"
BUDGETS = ("B60", "Bstar")
FIXED_BUDGET = "fixed"
PER_LABEL_MAX = 100  # per-label lists are written for L <= 100, as pair_ratio does


def _sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _ref_label(p: Path) -> str:
    """parent/name of a directory or file: recorded instead of a machine path."""
    p = Path(p)
    return f"{p.parent.name}/{p.name}"


def _refuse(msg: str) -> None:
    raise SystemExit(f"refused: {msg}")


# ---- the pair diagnostic -----------------------------------------------------------------------------------------


def _quartiles(v: np.ndarray) -> list[float] | None:
    return [float(np.percentile(v, 25)), float(np.percentile(v, 75))] if len(v) else None


def diagnose_pair(p_w: np.ndarray, p_n: np.ndarray, ln_w: np.ndarray) -> dict:
    """The C55 (6) block of one weighted arm against its same-configuration twin on the test rows.

    p_w, p_n: (n_test, L) stored probabilities (cast to float32); ln_w: (L,) log weights. The realized share per
    label and its summary come from twin_shift.pair_ratio on the whole matrices; the per-label values come from
    pair_ratio on each column alone (the same arithmetic, kept for every L), so that the score-level slippage
    ln w_j (1 - share_j) can be formed per label. Labels with ln w_j <= 0 or without an inner cell are None and
    are excluded from every summary."""
    qw = np.asarray(p_w, dtype=np.float32)
    q0 = np.asarray(p_n, dtype=np.float32)
    if qw.shape != q0.shape or qw.ndim != 2:
        _refuse(f"weighted and twin predictions differ in shape: {qw.shape} against {q0.shape}")
    ln_w = np.asarray(ln_w, dtype=np.float64)
    if ln_w.shape != (qw.shape[1],):
        _refuse(f"{len(ln_w)} log weights for {qw.shape[1]} labels")
    whole = pair_ratio(qw, q0, ln_w)
    per_label = [pair_ratio(qw[:, [j]], q0[:, [j]], ln_w[[j]])["ratio_median"] for j in range(qw.shape[1])]
    have = [j for j, r in enumerate(per_label) if r is not None]
    shares = np.array([per_label[j] for j in have], dtype=np.float64)
    if len(have) != whole["n_labels_with_inner_cells"] or (len(have) and abs(float(np.median(shares)) - whole["ratio_median"]) > 1e-12):
        _refuse("the per-label ratios do not reproduce pair_ratio's summary")  # cannot happen; a guard on the reuse
    slip = [None if per_label[j] is None else float(ln_w[j] * (1.0 - per_label[j])) for j in range(qw.shape[1])]
    slips = np.array([slip[j] for j in have], dtype=np.float64)
    n_inner = [int((((qw[:, j] > 0) & (qw[:, j] < 1) & (q0[:, j] > 0) & (q0[:, j] < 1))).sum()) for j in range(qw.shape[1])]
    small = qw.shape[1] <= PER_LABEL_MAX
    return {
        "realized_share": {
            "median": whole["ratio_median"],
            "quartiles": whole["ratio_quartiles"],
            "n_labels_with_inner_cells": whole["n_labels_with_inner_cells"],
            "n_labels": whole["n_labels"],
            "n_labels_ln_w_positive": int((ln_w > 0).sum()),
            "inner_cells_min": whole["inner_cells_min"],
            "per_label": per_label if small else None,
            "inner_cells_per_label": n_inner if small else None,
        },
        "slippage_nat": {
            "median": float(np.median(slips)) if len(slips) else None,
            "quartiles": _quartiles(slips),
            "per_label": slip if small else None,
        },
        "ln_w": {"median": float(np.median(ln_w)), "min": float(ln_w.min()), "max": float(ln_w.max()), "per_label": ln_w.tolist() if small else None},
        "share_exact_one_W": float((qw == 1.0).mean()),
        "share_exact_one_N": float((q0 == 1.0).mean()),
        "share_exact_zero_W": float((qw == 0.0).mean()),
        "n_test_rows": int(qw.shape[0]),
    }


# ---- reading the analysis ----------------------------------------------------------------------------------------


def _get(d: dict, *keys: str) -> object | None:
    for k in keys:
        if not isinstance(d, dict) or k not in d:
            return None
        d = d[k]
    return d


def cell_templates(analysis: dict, arm: str, budget: str) -> dict:
    """The weighted cell and the twin at the same cap and checkpoint for (arm, budget), as "<config>/T<t>" or
    "<config>" templates with {draw}, taken from the analysis; refuses when the analysis lacks the selection or
    the compared cell."""
    role = ROLE_OF[arm]
    fixed = analysis.get("mode") == "fixed"
    cfg = _get(analysis, "arm_configs", role)
    if arm in ("wh", "w0h"):
        if not (isinstance(cfg, str) and cfg.startswith(f"fx_{arm}_")):
            _refuse(f"arm {arm}: the analysis does not record configuration arm {arm} playing role {role} (arm_configs = {cfg!r}); "
                    "pass --arms w,w0 for a PREREG_v4/v5 analysis")
    elif isinstance(cfg, str) and not cfg.startswith(f"fx_{arm}_"):
        _refuse(f"arm {arm}: the analysis records {cfg!r} playing role {role}; pass --arms wh,w0h")
    if fixed:
        if budget != FIXED_BUDGET:
            _refuse(f"a fixed-mode analysis has the one budget {FIXED_BUDGET!r}, not {budget!r}")
        if role not in (analysis.get("arms") or {}).get("weighted", []):
            _refuse(f"the fixed-mode analysis holds no weighted arm {role} (arms: {analysis.get('arms')})")
        pair = _get(analysis, "compared_cells", FIXED_BUDGET, role, "own")
        if not isinstance(pair, dict) or "weighted" not in pair or "twin" not in pair:
            _refuse(f"the analysis lacks compared_cells[{FIXED_BUDGET}][{role}][own]")
        layout = analysis.get("layout")
        checkpoint = None if layout == "flat" else int(str(layout)[1:])
        return {"weighted": pair["weighted"], "twin": pair["twin"], "cap": None, "checkpoint": checkpoint, "layout": layout}
    sel = _get(analysis, "selection", role, budget)
    if not isinstance(sel, dict) or "cap" not in sel or "checkpoint" not in sel:
        _refuse(f"the analysis lacks the selection of arm {role} at budget {budget} (selection[{role}][{budget}])")
    cap, t = str(sel["cap"]), int(sel["checkpoint"])
    pair = _get(analysis, "compared_cells", budget, role, "same_config")
    if not isinstance(pair, dict) or "weighted" not in pair or "twin" not in pair:
        _refuse(f"the analysis lacks compared_cells[{budget}][{role}][same_config]")
    for side in ("weighted", "twin"):
        if f"_c{cap}_" not in pair[side] or not pair[side].endswith(f"/T{t}") or "{draw}" not in pair[side]:
            _refuse(f"compared cell {pair[side]!r} is not at the selected cap {cap} and checkpoint {t} of arm {role}, budget {budget}")
    return {"weighted": pair["weighted"], "twin": pair["twin"], "cap": cap, "checkpoint": t, "layout": None}


def analysed_draws(analysis: dict, arm: str, budget: str) -> list[str]:
    """The draws the analysis scored for (arm, budget): the full-data reference is not a draw and is skipped."""
    role = ROLE_OF[arm]
    per_draw = analysis.get("per_draw")
    if not isinstance(per_draw, dict):
        _refuse("the analysis holds no per_draw block (a selection-only output?); the diagnostic covers analysed draws only")
    return [d for d in analysis.get("draws", []) if isinstance(_get(per_draw, d, budget, role), dict)]


def _safe_relative(template: str) -> None:
    if Path(template).is_absolute() or ".." in Path(template).parts or template.startswith(("/", "\\")):
        _refuse(f"cell template {template!r} is not a relative path under the arrays root")


def resolve_cell(template: str, draw: str, root: Path) -> tuple[str, Path, Path]:
    """(recorded name, directory holding predictions.npz, configuration directory holding run_meta.json)."""
    _safe_relative(template)
    name = template.replace("{draw}", draw)
    d = root / name
    return name, d, root / Path(name).parts[0]


def load_ln_w(config_dir: Path, L: int) -> tuple[np.ndarray, str]:
    """(ln of the per-label weight the weighted configuration recorded, the field read: scale_pos_weight, else pos_weight)."""
    p = config_dir / "run_meta.json"
    if not p.is_file():
        _refuse(f"{_ref_label(p)} is missing: the weighted configuration's per-label weight is read from it")
    pl = json.loads(p.read_text(encoding="utf-8")).get("per_label")
    if not isinstance(pl, list) or not pl or not isinstance(pl[0], dict):
        _refuse(f"{_ref_label(p)} has no per_label list")
    key = "scale_pos_weight" if "scale_pos_weight" in pl[0] else ("pos_weight" if "pos_weight" in pl[0] else None)
    if key is None:
        _refuse(f"{_ref_label(p)} records neither scale_pos_weight nor pos_weight per label")
    w = np.array([float(d[key]) for d in pl], dtype=np.float64)
    if len(w) != L:
        _refuse(f"{_ref_label(p)} records {len(w)} labels, the prior meta {L}")
    if not (np.isfinite(w).all() and (w > 0).all()):
        _refuse(f"{_ref_label(p)} records a weight that is not a positive finite number")
    return np.log(w), key


def load_predictions(d: Path, name: str) -> tuple[np.ndarray, np.ndarray, str]:
    """(p_te, Y_te, content hash as factorial_analysis records it) of one cell."""
    f = d / "predictions.npz"
    if not f.is_file():
        _refuse(f"{name}/predictions.npz is missing under the arrays root")
    with np.load(f) as z:
        p_te, p_va, y_te = z["p_te"], z["p_va"], z["Y_te"]
    return p_te, y_te, hashlib.sha256(p_te.tobytes() + p_va.tobytes()).hexdigest()


def label_count(prior_meta: Path) -> int:
    pm = json.loads(prior_meta.read_text(encoding="utf-8"))
    return len(pm["per_label"])


# ---- the run -----------------------------------------------------------------------------------------------------


def run(analysis_path: Path, arrays: Path, twin_arrays: Path | None, prior_meta: Path, setting: str | None, arms: list[str],
        flat_layout: bool = False, fixed_checkpoint: int | None = None) -> dict:
    analysis = json.loads(analysis_path.read_text(encoding="utf-8"))
    name = analysis.get("setting")
    if setting is not None and setting != name:
        _refuse(f"--setting {setting!r} but the analysis is of setting {name!r}")
    setting = str(name)
    fixed = analysis.get("mode") == "fixed"
    if (flat_layout or fixed_checkpoint is not None) and not fixed:
        _refuse("--flat-layout / --fixed-checkpoint describe Instacart's fixed cell; this analysis is in the selection mode")
    if fixed:
        layout = analysis.get("layout")
        if flat_layout and layout != "flat":
            _refuse(f"--flat-layout but the analysis records layout {layout!r}")
        if fixed_checkpoint is not None and layout != f"T{fixed_checkpoint}":
            _refuse(f"--fixed-checkpoint {fixed_checkpoint} but the analysis records layout {layout!r}")
    for a in arms:
        if a not in ROLE_OF:
            _refuse(f"unknown arm {a!r}; the arms are w, w0 (PREREG_v4/v5) or wh, w0h (PREREG_v6)")
    L = label_count(prior_meta)
    n_labels = _get(analysis, "k", "n_labels")
    if n_labels is not None and int(n_labels) != L:
        _refuse(f"the prior meta holds {L} labels, the analysis {n_labels}")
    roots = {"weighted": arrays, "twin": twin_arrays if twin_arrays is not None else arrays}
    recorded_roots = analysis.get("arrays_roots")
    warnings: list[str] = []
    if isinstance(recorded_roots, dict):
        for side, role in (("weighted", ROLE_OF[arms[0]]), ("twin", TWIN)):
            if recorded_roots.get(role) != _ref_label(roots[side]):
                warnings.append(f"{side} root {_ref_label(roots[side])} differs from the analysis's recorded {recorded_roots.get(role)!r}")
    analysis_hashes = _get(analysis, "inputs", "arrays_content_sha256") or {}
    budgets = [FIXED_BUDGET] if fixed else list(BUDGETS)
    out: dict = {}
    inputs: dict[str, str] = {}
    ln_w_sources: dict[str, str] = {}
    draws_done: dict[str, list[str]] = {}
    for arm in arms:
        for budget in budgets:
            tpl = cell_templates(analysis, arm, budget)
            draws = analysed_draws(analysis, arm, budget)
            if not draws:
                _refuse(f"the analysis scored no draw for arm {arm} at budget {budget}")
            draws_done[f"{arm}/{budget}"] = draws
            for draw in draws:
                w_name, w_dir, w_cfg = resolve_cell(tpl["weighted"], draw, roots["weighted"])
                n_name, n_dir, _ = resolve_cell(tpl["twin"], draw, roots["twin"])
                ln_w, field = load_ln_w(w_cfg, L)
                src = f"{field} of {w_cfg.name}/run_meta.json"
                ln_w_sources[f"{arm}/{budget}"] = f"{field} of {Path(tpl['weighted']).parts[0]}/run_meta.json"
                p_w, y_w, h_w = load_predictions(w_dir, w_name)
                p_n, y_n, h_n = load_predictions(n_dir, n_name)
                for nm, h in ((w_name, h_w), (n_name, h_n)):
                    rec = analysis_hashes.get(nm)
                    if rec is not None and rec != h:
                        _refuse(f"{nm}: content hash {h[:12]} differs from the analysis's {str(rec)[:12]}; not the arrays the analysis read")
                    inputs[nm] = h
                if not np.array_equal(y_w, y_n):
                    _refuse(f"{w_name} and {n_name} carry different test labels")
                if p_w.shape[1] != L:
                    _refuse(f"{w_name} holds {p_w.shape[1]} labels, the prior meta {L}")
                block = diagnose_pair(p_w, p_n, ln_w)
                block["cells"] = {"weighted": w_name, "twin": n_name, "cap": tpl["cap"], "checkpoint": tpl["checkpoint"]}
                block["ln_w"]["source"] = src
                block["arrays_content_sha256"] = {w_name: h_w, n_name: h_n}
                out.setdefault(arm, {}).setdefault(budget, {})[draw] = block
                print(f"[C55 (6)] {setting} {arm} {budget} {draw}: realized share median {block['realized_share']['median']}, "
                      f"slippage median {block['slippage_nat']['median']} nat, exact-1.0 share W {block['share_exact_one_W']:.5f}", flush=True)
    meta = {
        "label": LABEL,
        "code_version": CODE_VERSION,
        "definition": DEFINITION,
        "generated_at": datetime.now(_TZ).isoformat(),
        "setting": setting,
        "arms": list(arms),
        "roles": {a: ROLE_OF[a] for a in arms},
        "budgets": budgets,
        "draws_analysed": draws_done,
        "full_data_reference": "not computed: the full-data fits are a reference, not a draw",
        "mode": "fixed" if fixed else "selection",
        "layout": analysis.get("layout") if fixed else "fx_{arm}_c{cap}_{draw}/T{t}",
        "ln_w_source": ln_w_sources,
        "inputs": {
            "analysis": {"file": _ref_label(analysis_path), "sha256": _sha256_file(analysis_path), "setting": setting,
                         "spec_version": analysis.get("spec_version"), "plan": _get(analysis, "plan", "path")},
            "prior_meta": {"file": _ref_label(prior_meta), "sha256": _sha256_file(prior_meta), "n_labels": L},
            "arrays_root": _ref_label(roots["weighted"]),
            "twin_arrays_root": _ref_label(roots["twin"]),
            "arrays_content_sha256": dict(sorted(inputs.items())),
            "hashes_checked_against_analysis": sum(1 for k in inputs if k in analysis_hashes),
        },
        "warnings": warnings,
    }
    for w in warnings:
        print(f"[C55 (6)] warning: {w}", flush=True)
    return {"_meta": meta, setting: out}


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--analysis", type=Path, required=True, help="the factorial_analysis output of one setting")
    ap.add_argument("--arrays", type=Path, required=True, help="root of the weighted arms' configurations")
    ap.add_argument("--twin-arrays", type=Path, default=None, help="root of the twin's configurations when kept apart (PREREG_v6)")
    ap.add_argument("--prior-meta", type=Path, required=True, help="the prior meta the analysis was given")
    ap.add_argument("--setting", default=None, help="must equal the analysis's setting when given")
    ap.add_argument("--arms", default="w,w0", help="w,w0 (default) or wh,w0h (PREREG_v6); a subset is allowed")
    ap.add_argument("--flat-layout", action="store_true", help="Instacart's fixed cell in the flat layout (cross-check)")
    ap.add_argument("--fixed-checkpoint", type=int, default=None, help="Instacart's fixed cell in a T<t> layout (cross-check)")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args(argv)
    arms = [a.strip() for a in args.arms.split(",") if a.strip()]
    if not arms:
        ap.error("--arms is empty")
    if args.flat_layout and args.fixed_checkpoint is not None:
        ap.error("--flat-layout and --fixed-checkpoint exclude each other")
    res = run(args.analysis, args.arrays, args.twin_arrays, args.prior_meta, args.setting, arms, args.flat_layout, args.fixed_checkpoint)
    atomic_write_json(args.out, res)
    print(f"[C55 (6)] wrote {args.out.name} ({LABEL})", flush=True)


if __name__ == "__main__":
    main()
