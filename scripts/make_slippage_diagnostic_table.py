#!/usr/bin/env python3
"""The supplement table of the registered descriptive diagnostic C55 (6), from its JSON outputs only.

Reads one or more outputs of code/factorial_slippage_diagnostic.py and writes a complete LaTeX tabular (no caption):
one row per (setting, arm, budget); per row, over the analysed draws, the median of the per-draw median realized
share with its range over draws, the median over draws of the per-draw quartiles over labels, the number of labels
with an inner cell (min-max over draws), the weighted arm's share of test cells stored at exactly 1.0 (median over
draws), the median over draws of the per-draw median score-level slippage in nat, and the number of draws. Every
number in the table is written by this script from the JSON; none is typed by hand. The header comment states the
label: registered descriptive diagnostic (C55 (6)); enters no rule.

PREREG_v8 6 (g) and C65 (2), and PREREG_v9 6 (g): the diagnostic also runs on the same-start twin's cells of the four
benchmarks (outputs whose setting is mulan_<ds>_n0_<b60|bstar>) and of Santander LightGBM (santander_lgbm_n0_<b60|bstar>,
W0's own cells: cap 5 at 60 trees, uncapped at 600 trees): the weighted arm W0 against N0 in the fixed-cell mode. Those
rows print as "<setting>, twin N0" ("corel5k, twin N0", "Santander LightGBM, twin N0") with the cell named "B60 cell" or
"B* cell", and "(at cap c)" when the comparison cell is not W0's own selection (PREREG_v8: cap 2 with W0's trees where
W0's cap is below 2; never on Santander LightGBM). W0's own selection is read from the setting's factorial analysis
(--selection <setting>_factorial.json ...); an N0 output without its analysis is refused, so that no cell is named
from memory. Like the row Instacart (N0), these rows compare two arms that share a start: a share near zero says that
their logits agree, not that a promise was missed.

Usage: python scripts/make_slippage_diagnostic_table.py --in <diagnostic json> [<json> ...] [--selection <analysis json> ...] --out <tex>
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from factorial_slippage_diagnostic import LABEL  # noqa: E402

SETTING_NAMES = {
    "santander_lgbm": "Santander LightGBM",
    "santander_xgb": "Santander XGBoost",
    "mulan_corel5k": "corel5k",
    "mulan_bibtex": "bibtex",
    "mulan_corel16k": "corel16k",
    "mulan_enron": "enron",
    "mulan_bookmarks": "bookmarks",
    "instacart": "Instacart",
    "instacart_n0": "Instacart (N0)",
    "instacart_w": "Instacart (W)",
    "santander_lgbm_mild": "Santander LightGBM, milder weight",
    "mulan_corel5k_mild": "corel5k, milder weight",
    "mulan_bibtex_mild": "bibtex, milder weight",
    "mulan_corel16k_mild": "corel16k, milder weight",
    "mulan_enron_mild": "enron, milder weight",
}
ARM_NAMES = {"w": "W", "w0": "W0", "wh": "Wh", "w0h": "W0h"}
BUDGET_NAMES = {"B60": "B60", "Bstar": "B*", "fixed": "fixed cell"}
HEADER_COMMENT = f"% {LABEL}. Written by scripts/make_slippage_diagnostic_table.py; no number is typed by hand."
N0_SETTING = re.compile(r"^(?P<base>.+)_n0_(?P<budget>b60|bstar)$")  # PREREG_v8 (mulan_<ds>) and PREREG_v9 (santander_lgbm): W0 against N0 at a comparison cell
N0_BUDGET_KEY = {"b60": "B60", "bstar": "Bstar"}
N0_CELL_NAMES = {"b60": "B60 cell", "bstar": "B* cell"}
CAP_TAG = re.compile(r"_c(?P<cap>[0-9.]+|inf)_")


def _tex(s: str) -> str:
    return s.replace("_", r"\_").replace("*", r"$^{*}$")


def n0_of(setting: str) -> tuple[str, str] | None:
    """(base setting, 'b60' | 'bstar') for a PREREG_v8 or PREREG_v9 same-start output, None otherwise."""
    m = N0_SETTING.match(setting)
    return (m.group("base"), m.group("budget")) if m else None


def n0_setting_name(setting: str) -> str:
    base, _ = n0_of(setting)
    return f"{SETTING_NAMES.get(base, base)}, twin N0"


def _cap(text: str) -> float:
    return float("inf") if text == "inf" else float(text)


def read_selections(paths: list[Path]) -> dict[str, dict[str, str]]:
    """setting -> {'B60': cap, 'Bstar': cap} of W0's own selection, from the setting's factorial analysis."""
    out: dict[str, dict[str, str]] = {}
    for p in paths:
        ana = json.loads(p.read_text(encoding="utf-8"))
        sel = (ana.get("selection") or {}).get("w0")
        if not isinstance(sel, dict):
            raise SystemExit(f"refused: {p.name} records no selection of W0 (not a selection-mode factorial analysis)")
        out[str(ana.get("setting"))] = {b: str(sel[b]["cap"]) for b in ("B60", "Bstar") if b in sel}
    return out


def n0_cell_name(setting: str, blocks: dict[str, dict], selections: dict[str, dict[str, str]]) -> str:
    """'B60 cell' / 'B* cell', with '(at cap c)' when the comparison cell is not W0's own selection there."""
    base, tag = n0_of(setting)
    caps = {CAP_TAG.search(b["cells"]["weighted"]).group("cap") for b in blocks.values() if CAP_TAG.search(b["cells"]["weighted"])}
    if len(caps) != 1:
        raise SystemExit(f"refused: {setting}: the draws record {sorted(caps) or 'no'} cap tags in the weighted cell names")
    cell_cap = caps.pop()
    own = selections.get(base, {}).get(N0_BUDGET_KEY[tag])
    if own is None:
        raise SystemExit(f"refused: {setting}: no selection of W0 at {N0_BUDGET_KEY[tag]} for {base!r}; pass --selection {base}_factorial.json")
    name = N0_CELL_NAMES[tag]
    return name if _cap(own) == _cap(cell_cap) else f"{name} (at cap {cell_cap})"


def _f(x: float | None, nd: int = 3) -> str:
    """Fixed decimals; a value that rounds to zero prints without a sign."""
    if x is None:
        return "--"
    v = round(float(x), nd)
    return f"{0.0 if v == 0 else v:.{nd}f}"


def row_values(blocks: dict[str, dict]) -> dict:
    """Over the draws of one (setting, arm, budget): the numbers of one table row (None where no draw has a value)."""
    meds = [b["realized_share"]["median"] for b in blocks.values() if b["realized_share"]["median"] is not None]
    q25 = [b["realized_share"]["quartiles"][0] for b in blocks.values() if b["realized_share"]["quartiles"] is not None]
    q75 = [b["realized_share"]["quartiles"][1] for b in blocks.values() if b["realized_share"]["quartiles"] is not None]
    n_lab = [b["realized_share"]["n_labels_with_inner_cells"] for b in blocks.values()]
    ones = [b["share_exact_one_W"] for b in blocks.values()]
    slips = [b["slippage_nat"]["median"] for b in blocks.values() if b["slippage_nat"]["median"] is not None]
    med = lambda v: float(np.median(v)) if v else None  # noqa: E731
    return {
        "share_median": med(meds), "share_min": min(meds) if meds else None, "share_max": max(meds) if meds else None,
        "q25": med(q25), "q75": med(q75),
        "n_labels_min": min(n_lab), "n_labels_max": max(n_lab), "n_labels_total": blocks[next(iter(blocks))]["realized_share"]["n_labels"],
        "share_exact_one_W": med(ones),
        "slippage_median": med(slips),
        "n_draws": len(blocks),
    }


def rows_of(diagnostics: list[dict], selections: dict[str, dict[str, str]] | None = None) -> list[tuple[str, str, str, dict]]:
    """(setting name, arm name, budget or cell name, values) per row, as the table prints them."""
    rows = []
    for diag in diagnostics:
        setting = diag["_meta"]["setting"]
        n0 = n0_of(setting)
        for arm, by_budget in diag[setting].items():
            for budget, by_draw in by_budget.items():
                if n0 is None:
                    names = (SETTING_NAMES.get(setting, setting), ARM_NAMES.get(arm, arm), BUDGET_NAMES.get(budget, budget))
                else:
                    names = (n0_setting_name(setting), ARM_NAMES.get(arm, arm), n0_cell_name(setting, by_draw, selections or {}))
                rows.append((*names, row_values(by_draw)))
    return rows


def render(diagnostics: list[dict], selections: dict[str, dict[str, str]] | None = None) -> str:
    for diag in diagnostics:
        if diag.get("_meta", {}).get("label") != LABEL:
            raise SystemExit(f"refused: a JSON without the label {LABEL!r} is not a C55 (6) output")
    L = [
        HEADER_COMMENT,
        "% columns: realized share (median over draws of the per-draw median over labels; range over draws), its quartiles over labels "
        "(median over draws), labels with an inner cell (min-max over draws, of L), share of the weighted arm's test cells stored at "
        "exactly 1.0 (median over draws), score-level slippage ln w_j (1 - share) in nat (median over labels, median over draws), draws",
        "% rows 'twin N0' (PREREG_v8 6 (g), C65 (2): the four benchmarks; PREREG_v9 6 (g): Santander LightGBM at W0's own cells): W0 against "
        "the twin started at the weighted prior, at the B60 / B* comparison cell; '(at cap c)' marks a cell that is not W0's own selection "
        "(both arms at that cap with W0's trees); a share near zero says the two arms' logits agree",
        r"\begingroup\setlength{\tabcolsep}{3pt}\footnotesize",
        r"\begin{tabular}{@{}lllccccccc@{}}",
        r"\toprule",
        r"setting & arm & budget & share & range & [q25, q75] & labels & at 1.0 & slippage (nat) & draws \\",
        r"\midrule",
    ]
    for setting, arm, budget, v in rows_of(diagnostics, selections):
        rng = "--" if v["share_min"] is None else f"[{_f(v['share_min'])}, {_f(v['share_max'])}]"
        quart = "--" if v["q25"] is None else f"[{_f(v['q25'])}, {_f(v['q75'])}]"
        labels = f"{v['n_labels_min']}" if v["n_labels_min"] == v["n_labels_max"] else f"{v['n_labels_min']}--{v['n_labels_max']}"
        L.append(" & ".join([
            _tex(setting), _tex(arm), _tex(budget),
            _f(v["share_median"]), rng, quart, f"{labels} of {v['n_labels_total']}", _f(v["share_exact_one_W"], 4),
            _f(v["slippage_median"]), str(v["n_draws"]),
        ]) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="inputs", type=Path, nargs="+", required=True, help="diagnostic JSON files")
    ap.add_argument("--selection", type=Path, nargs="*", default=[], help="factorial analyses (W0's own selection) for the N0 rows' cell names")
    ap.add_argument("--out", type=Path, required=True, help="the .tex table body")
    args = ap.parse_args(argv)
    diagnostics = [json.loads(p.read_text(encoding="utf-8")) for p in args.inputs]
    selections = read_selections(args.selection)
    text = render(diagnostics, selections)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {args.out.name}: {len(rows_of(diagnostics, selections))} rows ({LABEL})", flush=True)


if __name__ == "__main__":
    main()
