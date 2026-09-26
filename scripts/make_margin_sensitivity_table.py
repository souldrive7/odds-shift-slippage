#!/usr/bin/env python3
"""Margin-sensitivity table of deviation C55 (7), from the analysis JSONs only.

supplement only; every decision, sentence and body table stays at the registered margins 0.005 and 0.02
(deviation C55 (7)).

Registered text (C55 (7)): "A margin-sensitivity table, supplement only: the unchanged categorize() re-applied to
every primary comparison of PREREG_v4-v6 at MAP@7 margins 0.0025, 0.005 and 0.01 and rare-tercile recall@7 margins
0.01, 0.02 and 0.04; every decision, sentence and body table stays at the registered margins (0.005 and 0.02).
Supp. Table S-I adds, per setting, the standard deviation over draws of each primary difference and the number of
rare-tercile positives on the test rows. The same re-categorization of PREREG_v2's draws prints beside it, labelled
'chosen after its results'."

What is read, and nothing else:
  --in          one or more code/factorial_analysis.py outputs (selection mode: PREREG_v4/v5 settings and the
                PREREG_v6 milder weight, whose arm_configs name the configuration arms that play W and W0; fixed
                mode: Instacart's cell and PREREG_v6's W0 against N0). Keys read: setting, mode, eps, arms, draws,
                arm_configs, compared_cells, per_draw[draw][budget][arm]["own"] (delta_map / delta_rare with point,
                ci95, ci90, boot_se; n_rare_positives), summaries[budget][arm]["own"][metric] (draws, values,
                decision.category: the registered category, which the re-categorization at the registered margin
                must reproduce), rare_tercile_labels (the --arrays fallback only).
  --prereg-v2   the opened PREREG_v2 draw files (artifacts/results/canonical/*_capsel_draws.json): setting, eps,
                protocols.primary, draws[protocol][draw].delta, summary_A[protocol].decision, W0[protocol][draw]
                .N_minus_W0.delta and summary_W0[protocol].N_minus_W0.decision where present.
  --arrays      optional: only when an analysis block stores no n_rare_positives, the count is recomputed from the
                compared cell's Y_te under this root (rows with at least one positive, the analysis's
                rare_tercile_labels); without it the table prints "not stored".

Categories: the registered capsel_draws.categorize(), imported and re-applied to the per-draw points and intervals
of the primary comparison (each arm at its own selection; Instacart's fixed cell) at every margin; the registered
margin's column is marked; "(n = k)" below five draws and "incomplete" below three are carried as categorize()
prints them. Every number in the tables is written by this script; none is typed by hand.

Writes into --out-dir:
  tab_margin_sensitivity_supp.tex             (a) rows setting x arm x budget; the category at each margin per metric
  tab_si_additions_supp.tex                   (b) the S-I additions: sd over draws of each primary difference
                                                  (MAP@7 / rare-tercile recall@7) and the rare-tercile positives
  tab_margin_sensitivity_prereg_v2_supp.tex   (c) PREREG_v2's draws re-categorized, "chosen after its results"
  margin_sensitivity.json                     every number of the three tables and the inputs' hashes

Usage:
  python scripts/make_margin_sensitivity_table.py --in <setting>_factorial.json [...] \
      [--prereg-v2 artifacts/results/canonical/santander_lgbm_capsel_draws.json ...] [--arrays <root>] --out-dir <dir>
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from capsel_draws import categorize  # noqa: E402  (the registered rule, reused unchanged)
from run_experiment import atomic_write_json  # noqa: E402

HEADER = "supplement only; every decision, sentence and body table stays at the registered margins 0.005 and 0.02 (deviation C55 (7))"
LABEL_V2 = "chosen after its results"
CODE_VERSION = "make_margin_sensitivity_table 2026-09-26 (C55 (7))"
MARGINS = {"map": (0.0025, 0.005, 0.01), "rare": (0.01, 0.02, 0.04)}
REGISTERED = {"map": 0.005, "rare": 0.02}
METRIC_KEYS = {"map": ("map_at_k", "delta_map"), "rare": ("rare_tercile_recall_at_k", "delta_rare")}
METRIC_TEX = {"map": "MAP@7", "rare": "rare-tercile recall@7"}
PRIMARY = "own"
FIXED = "fixed"
BUDGETS = ("B60", "Bstar")
BUDGET_TEX = {"B60": "B60", "Bstar": r"B$^{*}$", FIXED: "fixed cell"}
ARM_TEX = {"w": "W", "w0": "W0", "wh": "Wh", "w0h": "W0h", "n": "N", "n0": "N0"}
SETTING_ORDER = ("santander_lgbm", "santander_xgb", "mulan_corel5k", "mulan_bibtex", "mulan_corel16k", "mulan_enron", "mulan_bookmarks", "instacart",
                 "santander_lgbm_mild", "mulan_corel5k_mild", "mulan_bibtex_mild", "mulan_corel16k_mild", "mulan_enron_mild", "instacart_n0")
SETTING_NAMES = {
    "santander_lgbm": "Santander LightGBM", "santander_xgb": "Santander XGBoost", "mulan_corel5k": "corel5k", "mulan_bibtex": "bibtex",
    "mulan_corel16k": "corel16k", "mulan_enron": "enron", "mulan_bookmarks": "bookmarks", "instacart": "Instacart", "instacart_n0": "Instacart",
    "santander_lgbm_mild": "Santander LightGBM, milder weight", "mulan_corel5k_mild": "corel5k, milder weight", "mulan_bibtex_mild": "bibtex, milder weight",
    "mulan_corel16k_mild": "corel16k, milder weight", "mulan_enron_mild": "enron, milder weight",
}
NOT_STORED = "not stored"
_TZ = timezone.utc


def _refuse(msg: str) -> None:
    raise SystemExit(f"refused: {msg}")


def _sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _ref_label(p: Path) -> str:
    p = Path(p)
    return f"{p.parent.name}/{p.name}"


def _tex(s: str) -> str:
    return s.replace("_", r"\_")


def _margin_tex(eps: float) -> str:
    return f"{eps:g}".replace("0.", ".", 1)


def code_of(category: str) -> str:
    """The printed cell: the code (R1..R5, incomplete) with "(n = k)" carried; the R5 qualifier and the
    "stable" word of R2 are not printed (the JSON keeps the full category)."""
    code = category.split(" ", 1)[0]
    if "(n = " in category:
        code += " " + category[category.index("(n = "):]
    return code


def sd_draws(points: list[float]) -> float | None:
    return float(np.std(points, ddof=1)) if len(points) > 1 else None


def categories_at(points: list[float], ci95: list[list[float]], ci90: list[list[float]], margins: tuple[float, ...]) -> dict[str, str]:
    return {f"{eps:g}": categorize(points, ci95, ci90, eps)["category"] for eps in margins}


# ---- the factorial analyses ---------------------------------------------------------------------------------------


def arm_labels(res: dict, arm: str, budget: str) -> tuple[str, str]:
    """(the weighted arm's printed name, the twin's) from the configuration names the analysis records."""
    cfg = (res.get("arm_configs") or {}).get(arm)
    w_name = cfg.split("_")[1] if isinstance(cfg, str) and cfg.startswith("fx_") else arm
    twin_tpl = ((res.get("compared_cells") or {}).get(budget, {}).get(arm, {}).get(PRIMARY) or {}).get("twin", "")
    n_name = twin_tpl.split("_")[1] if isinstance(twin_tpl, str) and twin_tpl.startswith("fx_") else "n"
    return ARM_TEX.get(w_name, w_name), ARM_TEX.get(n_name, n_name)


def blocks_of(res: dict, budget: str, arm: str, dkey: str) -> list[tuple[str, dict]]:
    out = []
    for d in res.get("draws", []):
        blk = ((res.get("per_draw") or {}).get(d, {}).get(budget, {}).get(arm, {}) or {}).get(PRIMARY)
        if isinstance(blk, dict) and blk.get(dkey) is not None:
            out.append((d, blk))
    return out


def rare_positives_from_arrays(res: dict, budget: str, arm: str, draw: str, arrays: Path) -> int:
    tpl = res["compared_cells"][budget][arm][PRIMARY]["weighted"]
    name = tpl.replace("{draw}", draw)
    if Path(name).is_absolute() or ".." in Path(name).parts:
        _refuse(f"cell template {tpl!r} is not a relative path under the arrays root")
    f = arrays / name / "predictions.npz"
    if not f.is_file():
        _refuse(f"{name}/predictions.npz is missing under the arrays root (needed for the rare-positive count)")
    with np.load(f) as z:
        y = z["Y_te"]
    rare = np.asarray(res["rare_tercile_labels"], dtype=int)
    keep = y.sum(1) > 0
    return int(y[keep][:, rare].sum())


def read_row(res: dict, budget: str, arm: str, arrays: Path | None) -> dict:
    """One (setting, arm, budget) primary comparison: the categories at every margin per metric, the sd over draws
    of each primary difference and the rare-tercile positives on the test rows."""
    setting = res["setting"]
    w_name, n_name = arm_labels(res, arm, budget)
    row: dict = {"setting": setting, "setting_name": SETTING_NAMES.get(setting, setting), "arm": arm, "arm_name": w_name, "twin_name": n_name,
                 "budget": budget, "budget_name": BUDGET_TEX[budget].replace(r"B$^{*}$", "B*"), "comparison": PRIMARY, "metrics": {}}
    for metric, (mkey, dkey) in METRIC_KEYS.items():
        blks = blocks_of(res, budget, arm, dkey)
        draws = [d for d, _ in blks]
        pts = [float(b[dkey]["point"]) for _, b in blks]
        ci95 = [list(b[dkey]["ci95"]) for _, b in blks]
        ci90 = [list(b[dkey]["ci90"]) for _, b in blks]
        sm = ((res.get("summaries") or {}).get(budget, {}).get(arm, {}).get(PRIMARY) or {}).get(mkey)
        if not isinstance(sm, dict) or "decision" not in sm:
            _refuse(f"{setting} {budget}/{arm}/{PRIMARY}/{mkey}: the analysis holds no summary decision")
        if [int(d[1:]) for d in draws] != list(sm.get("draws", [])) or pts != list(sm.get("values", [])):
            _refuse(f"{setting} {budget}/{arm}/{PRIMARY}/{mkey}: the summary's draws or values differ from the per-draw blocks")
        cats = categories_at(pts, ci95, ci90, MARGINS[metric])
        reg = cats[f"{REGISTERED[metric]:g}"]
        if reg != sm["decision"]["category"]:
            _refuse(f"{setting} {budget}/{arm}/{PRIMARY}/{mkey}: category {sm['decision']['category']!r} in the file, categorize() at the registered margin gives {reg!r}")
        row["metrics"][metric] = {"draws": draws, "points": pts, "boot_se": [float(b[dkey]["boot_se"]) for _, b in blks], "n_draws": len(pts),
                                  "categories": cats, "codes": {k: code_of(v) for k, v in cats.items()}, "registered_margin": REGISTERED[metric],
                                  "registered_category": reg, "sd_draws": sd_draws(pts)}
    # the rare-tercile positives on the test rows: stored per block by factorial_analysis (n_rare_positives)
    map_blks = blocks_of(res, budget, arm, "delta_map")
    counts = sorted({int(b["n_rare_positives"]) for _, b in map_blks if b.get("n_rare_positives") is not None})
    if counts:
        row["n_rare_positives"] = counts[0] if len(counts) == 1 else f"{counts[0]}--{counts[-1]}"
        row["n_rare_positives_source"] = "per_draw[...].n_rare_positives of the analysis"
    elif arrays is not None and map_blks:
        got = sorted({rare_positives_from_arrays(res, budget, arm, d, arrays) for d, _ in map_blks})
        row["n_rare_positives"] = got[0] if len(got) == 1 else f"{got[0]}--{got[-1]}"
        row["n_rare_positives_source"] = "recomputed from Y_te of the compared cells under --arrays (the analysis stores none)"
    else:
        row["n_rare_positives"] = NOT_STORED
        row["n_rare_positives_source"] = "the analysis stores no n_rare_positives and no --arrays root was given"
    return row


def read_analysis(path: Path, arrays: Path | None) -> tuple[dict, list[dict]]:
    res = json.loads(path.read_text(encoding="utf-8"))
    setting = res.get("setting")
    if not isinstance(setting, str) or "per_draw" not in res or "summaries" not in res:
        _refuse(f"{path.name}: not a scored factorial_analysis output (setting, per_draw and summaries are needed)")
    eps = res.get("eps") or {}
    got = {"map": eps.get("map_at_k"), "rare": eps.get("rare_tercile_recall_at_k")}
    if got != REGISTERED:
        _refuse(f"{path.name}: eps {got} differ from the registered margins {REGISTERED}; the table marks the registered column and cannot with other margins")
    fixed = res.get("mode") == FIXED
    budgets = [FIXED] if fixed else list(BUDGETS)
    arms = list((res.get("arms") or {}).get("weighted") or [])
    if not arms:
        _refuse(f"{path.name}: the analysis names no weighted arm (arms.weighted)")
    rows = [read_row(res, b, a, arrays) for a in arms for b in budgets if (res.get("summaries") or {}).get(b, {}).get(a, {}).get(PRIMARY)]
    if not rows:
        _refuse(f"{path.name}: no primary comparison ({PRIMARY!r}) in the summaries")
    meta = {"file": _ref_label(path), "sha256": _sha256_file(path), "setting": setting, "mode": FIXED if fixed else "selection",
            "spec_version": res.get("spec_version"), "plan": (res.get("plan") or {}).get("path") if isinstance(res.get("plan"), dict) else None,
            "arm_configs": res.get("arm_configs")}
    return meta, rows


# ---- PREREG_v2's draw files ---------------------------------------------------------------------------------------


def read_prereg_v2(path: Path) -> tuple[dict, list[dict]]:
    """The primary-protocol comparisons of one opened PREREG_v2 draw file (W against N at the fixed cap; the start
    control W0 against N where the file holds it), re-categorized at the MAP@7 margins. PREREG_v2 registered MAP@7
    only, so no rare-label column exists for it."""
    res = json.loads(path.read_text(encoding="utf-8"))
    setting = res.get("setting")
    if not isinstance(setting, str) or "draws" not in res or "summary_A" not in res:
        _refuse(f"{path.name}: not a PREREG_v2 draw file (setting, draws and summary_A are needed)")
    if res.get("eps") != REGISTERED["map"]:
        _refuse(f"{path.name}: eps {res.get('eps')} differs from PREREG_v2's registered margin {REGISTERED['map']}")
    proto = (res.get("protocols") or {}).get("primary", "deployment")
    rows = []

    def one(name: str, per_draw: dict, sm: dict, extract) -> dict:
        draws = sorted(per_draw, key=int)
        blks = [extract(per_draw[d]) for d in draws]
        pts = [float(b["point"]) for b in blks]
        if [int(d) for d in draws] != list(sm.get("draws", [])) or pts != list(sm.get("values", [])):
            _refuse(f"{path.name} {name}: the summary's draws or values differ from the per-draw blocks")
        cats = categories_at(pts, [list(b["ci95"]) for b in blks], [list(b["ci90"]) for b in blks], MARGINS["map"])
        reg = cats[f"{REGISTERED['map']:g}"]
        if reg != sm["decision"]["category"]:
            _refuse(f"{path.name} {name}: category {sm['decision']['category']!r} in the file, categorize() at the registered margin gives {reg!r}")
        return {"setting": setting, "setting_name": SETTING_NAMES.get(setting, setting), "comparison": name, "protocol": proto, "label": LABEL_V2,
                "fixed_cap": res.get("fixed_cap_A"), "draws": [int(d) for d in draws], "points": pts, "n_draws": len(pts), "categories": cats,
                "codes": {k: code_of(v) for k, v in cats.items()}, "registered_margin": REGISTERED["map"], "registered_category": reg, "sd_draws": sd_draws(pts),
                "n_rare_positives": NOT_STORED}

    rows.append(one("W vs N", res["draws"][proto], res["summary_A"][proto], lambda b: b["delta"]))
    if isinstance(res.get("W0"), dict) and proto in res["W0"] and proto in (res.get("summary_W0") or {}):
        rows.append(one("W0 vs N", res["W0"][proto], res["summary_W0"][proto]["N_minus_W0"], lambda b: b["N_minus_W0"]["delta"]))
    meta = {"file": _ref_label(path), "sha256": _sha256_file(path), "setting": setting, "protocol": proto, "label": LABEL_V2}
    return meta, rows


# ---- tables -------------------------------------------------------------------------------------------------------


def _order(rows: list[dict]) -> list[dict]:
    def key(r: dict) -> tuple:
        s = r["setting"]
        i = SETTING_ORDER.index(s) if s in SETTING_ORDER else len(SETTING_ORDER)
        return (i, s, ("w", "wh", "w0", "w0h").index(r.get("arm", "w")) if r.get("arm", "w") in ("w", "wh", "w0", "w0h") else 9, list(BUDGET_TEX).index(r["budget"]) if r.get("budget") in BUDGET_TEX else 9)
    return sorted(rows, key=key)


def _cell(codes: dict[str, str], eps: float, reg_code: str) -> str:
    c = codes[f"{eps:g}"]
    txt = _tex(c)
    return txt if c.split(" ")[0] == reg_code.split(" ")[0] else txt + r"$^{\dagger}$"


def render_margin_table(rows: list[dict]) -> str:
    L = [
        f"% {HEADER}",
        f"% Written by scripts/make_margin_sensitivity_table.py ({CODE_VERSION}) from the analysis JSONs; no number is typed by hand.",
        "% Categories: the unchanged capsel_draws.categorize() re-applied to the per-draw points and intervals of the primary comparison",
        "% (each arm at its own selection; Instacart's fixed cell) at each margin; (reg.) marks the registered margin's column;",
        "% (n = k) below five draws and incomplete below three are carried; a dagger marks a code that differs from the registered margin's.",
        r"\begingroup\setlength{\tabcolsep}{3pt}\footnotesize",
        r"\begin{tabular}{@{}lllcccccc@{}}",
        r"\toprule",
        r" & & & \multicolumn{3}{c}{" + METRIC_TEX["map"] + r" margin} & \multicolumn{3}{c}{" + METRIC_TEX["rare"] + r" margin} \\",
        r"\cmidrule(lr){4-6}\cmidrule(lr){7-9}",
        "setting & arm & budget & " + " & ".join(_margin_tex(e) + (" (reg.)" if e == REGISTERED["map"] else "") for e in MARGINS["map"])
        + " & " + " & ".join(_margin_tex(e) + (" (reg.)" if e == REGISTERED["rare"] else "") for e in MARGINS["rare"]) + r" \\",
        r"\midrule",
    ]
    for r in _order(rows):
        arm = r["arm_name"] if r["twin_name"] == "N" else f"{r['arm_name']} vs {r['twin_name']}"
        cells = []
        for metric in ("map", "rare"):
            m = r["metrics"][metric]
            cells += [_cell(m["codes"], e, m["codes"][f"{REGISTERED[metric]:g}"]) for e in MARGINS[metric]]
        L.append(" & ".join([_tex(r["setting_name"]), arm, BUDGET_TEX[r["budget"]], *cells]) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    return "\n".join(L) + "\n"


def _sd(x: float | None) -> str:
    return r"\mbox{--}" if x is None else f"{x:.4f}".replace("0.", ".", 1)


def render_si_additions(rows: list[dict]) -> str:
    """C55 (7)'s S-I additions in Table S-I's settings x start x budget layout: per cell the sd over draws of the
    primary difference, MAP@7 / rare-tercile recall@7; per setting the rare-tercile positives on the test rows."""
    L = [
        f"% {HEADER}",
        f"% S-I additions (C55 (7)). Written by scripts/make_margin_sensitivity_table.py ({CODE_VERSION}); no number is typed by hand.",
        "% Per cell: the standard deviation over the analysed draws (ddof = 1) of the primary difference twin - weighted, MAP@7 / rare-tercile",
        "% recall@7, 4 decimals (leading zero dropped); an en dash where fewer than two draws have a value. Last column: the number of",
        "% rare-tercile positives on the test rows (rows with at least one positive), from the analysis; 'not stored' where it holds none.",
        r"\begingroup\setlength{\tabcolsep}{3pt}\footnotesize",
        r"\begin{tabular}{@{}lccccc@{}}",
        r"\toprule",
        r" & \multicolumn{2}{c}{default} & \multicolumn{2}{c}{weighted-prior} & rare \\",
        r" & \multicolumn{2}{c}{start (W)} & \multicolumn{2}{c}{start (W0)} & positives \\",
        r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}",
        r" & B60 & B$^{*}$ & B60 & B$^{*}$ & (test) \\",
        r"\midrule",
    ]
    by_setting: dict[str, list[dict]] = {}
    for r in _order(rows):
        by_setting.setdefault(r["setting"], []).append(r)
    for setting, rs in by_setting.items():
        cells = {(r["arm"], r["budget"]): r for r in rs}
        rare_pos = sorted({str(r["n_rare_positives"]) for r in rs})
        rare_txt = " / ".join(rare_pos)

        def pair(r: dict | None) -> str:
            return r"\mbox{--}" if r is None else f"{_sd(r['metrics']['map']['sd_draws'])} / {_sd(r['metrics']['rare']['sd_draws'])}"

        name = SETTING_NAMES.get(setting, setting)
        if any(r["budget"] == FIXED for r in rs):
            w = next((r for r in rs if r["arm"] in ("w", "wh") and r["budget"] == FIXED), None)
            w0 = next((r for r in rs if r["arm"] in ("w0", "w0h") and r["budget"] == FIXED), None)
            if w0 is not None and w0["twin_name"] != "N":
                name += f", W0 vs {w0['twin_name']}"
            left = r"\multicolumn{2}{c}{fixed cell: " + pair(w) + "}" if w is not None else r"\mbox{--} & \mbox{--}"
            right = r"\multicolumn{2}{c}{fixed cell: " + pair(w0) + "}" if w0 is not None else r"\mbox{--} & \mbox{--}"
            L.append(f"{_tex(name)} & {left} & {right} & {_tex(rare_txt)}" + r" \\")
        else:
            four = [pair(cells.get((a, b))) for a in ("w", "w0") for b in BUDGETS]
            L.append(f"{_tex(name)} & " + " & ".join(four) + f" & {_tex(rare_txt)}" + r" \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    return "\n".join(L) + "\n"


def render_prereg_v2(rows: list[dict]) -> str:
    L = [
        f"% {HEADER}",
        f"% PREREG_v2's draws re-categorized at the MAP@7 margins, labelled '{LABEL_V2}' (C55 (7)): PREREG_v2's results were known when",
        f"% the margins of this table were chosen. Written by scripts/make_margin_sensitivity_table.py ({CODE_VERSION}); no number is typed by hand.",
        "% PREREG_v2 registered MAP@7 only (its files hold no rare-label interval), so no rare-label column exists here. Primary protocol",
        "% (deployment), the fixed cap, five 90% draws; (reg.) marks the registered margin 0.005; a dagger marks a code that differs from it.",
        r"\begingroup\setlength{\tabcolsep}{3pt}\footnotesize",
        r"\begin{tabular}{@{}llcccc@{}}",
        r"\toprule",
        r" & & \multicolumn{3}{c}{" + METRIC_TEX["map"] + r" margin} & sd over \\",
        r"\cmidrule(lr){3-5}",
        "setting & comparison & " + " & ".join(_margin_tex(e) + (" (reg.)" if e == REGISTERED["map"] else "") for e in MARGINS["map"]) + r" & draws \\",
        r"\midrule",
    ]
    for r in _order(rows):
        reg = r["codes"][f"{REGISTERED['map']:g}"]
        cells = [_cell(r["codes"], e, reg) for e in MARGINS["map"]]
        L.append(" & ".join([_tex(r["setting_name"]) + f" ({LABEL_V2})", r["comparison"], *cells, _sd(r["sd_draws"])]) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    return "\n".join(L) + "\n"


# ---- command line -------------------------------------------------------------------------------------------------


def build(analyses: list[Path], prereg_v2: list[Path], arrays: Path | None) -> dict:
    metas, rows = [], []
    for p in analyses:
        m, r = read_analysis(p, arrays)
        metas.append(m)
        rows += r
    v2_metas, v2_rows = [], []
    for p in prereg_v2:
        m, r = read_prereg_v2(p)
        v2_metas.append(m)
        v2_rows += r
    return {
        "_meta": {
            "header": HEADER,
            "code_version": CODE_VERSION,
            "generated_at": datetime.now(_TZ).isoformat(),
            "margins": {k: list(v) for k, v in MARGINS.items()},
            "registered_margins": dict(REGISTERED),
            "rule": "capsel_draws.categorize, unchanged, re-applied per margin to the per-draw points and 95% / 90% intervals of the primary comparison",
            "inputs": {"analyses": metas, "prereg_v2": v2_metas, "arrays_root": None if arrays is None else _ref_label(arrays)},
        },
        "factorial": _order(rows),
        "prereg_v2": {"label": LABEL_V2, "rows": _order(v2_rows)},
    }


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="inputs", type=Path, nargs="+", required=True, help="factorial_analysis outputs")
    ap.add_argument("--prereg-v2", type=Path, nargs="*", default=[], help="the opened PREREG_v2 draw files (*_capsel_draws.json)")
    ap.add_argument("--arrays", type=Path, default=None, help="arrays root, only for the rare-positive count when an analysis stores none")
    ap.add_argument("--out-dir", type=Path, required=True)
    args = ap.parse_args(argv)
    out = build(list(args.inputs), list(args.prereg_v2), args.arrays)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "tab_margin_sensitivity_supp.tex").write_text(render_margin_table(out["factorial"]), encoding="utf-8", newline="\n")
    (args.out_dir / "tab_si_additions_supp.tex").write_text(render_si_additions(out["factorial"]), encoding="utf-8", newline="\n")
    if out["prereg_v2"]["rows"]:
        (args.out_dir / "tab_margin_sensitivity_prereg_v2_supp.tex").write_text(render_prereg_v2(out["prereg_v2"]["rows"]), encoding="utf-8", newline="\n")
    atomic_write_json(args.out_dir / "margin_sensitivity.json", out)
    print(f"[C55 (7)] wrote {len(out['factorial'])} factorial rows and {len(out['prereg_v2']['rows'])} PREREG_v2 rows into {args.out_dir.name} ({HEADER})", flush=True)


if __name__ == "__main__":
    main()
