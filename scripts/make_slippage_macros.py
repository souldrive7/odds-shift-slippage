#!/usr/bin/env python3
"""Macros of the registered descriptive diagnostic C55 (6) for the paper's prose, from its JSON outputs only.

Reads one or more outputs of code/factorial_slippage_diagnostic.py (the same inputs as
scripts/make_slippage_diagnostic_table.py, which writes the supplement table) and writes a LaTeX macro file so that
the sentences of the main text (the Limitations) and the supplement quote no hand-typed number. Per (setting, arm,
budget): the median over the analysed draws of the per-draw median realized share over labels (2 decimals), the
median over draws of the weighted arm's share of test cells stored at exactly 1.0 (in percent, 2 decimals), and the
number of draws analysed. Across the settings of the base weight n_-/n_+ (roles w and w0; the milder weight's arms
and the W0-against-N0 comparison are left out of the ranges): the range over settings of those medians at B60 (the
settings with a B60) and at each arm's own selection (B*; Instacart's fixed cell counts as its selection), per start
and over both starts, and the largest share of cells at exactly 1.0 of a default-start arm with its setting. Also the
number and the names of the settings the diagnostic has run on, so a sentence can scope itself.

Macro names: \\nSlipDiag<Setting><Arm><Budget>Share, ...OnePct, ...Draws with Setting in the tags of
factorial_numbers.tex (Slgbm, Sxgb, Corelfivek, Bibtex, Corelsixteenk, Enron, Bookmarks, Ic, IcW, IcNzero, ...Mild;
the same-start outputs mulan_<ds>_n0_<b60|bstar> of PREREG_v8 and santander_lgbm_n0_<b60|bstar> of PREREG_v9 take
<Setting>Nzero<Bsixty|Bstar>, e.g. BibtexNzeroBstar, SlgbmNzeroBsixty), Arm in W, Wzero, Wh, Wzeroh and Budget in
Bsixty, Bstar, Fixed; \\nSlipDiag{W,Wzero}{Bsixty,Bstar}Share{Min,Max}, \\nSlipDiagBstarShare{Min,Max},
\\nSlipDiagWOnePctMax and \\nSlipDiagWOnePctMaxSetting; \\nSlipDiagNSettings and \\nSlipDiagSettings. Every
W0-against-N0 output (Instacart's, the four benchmarks' and Santander LightGBM's cells) is left out of the ranges:
the two arms share a start, so the share is a different quantity from the promise's realized share. The label
(registered descriptive diagnostic (C55 (6)); enters no rule) is checked on every input and written in the header
comment. Every number here is written by this script from the JSON; none is typed by hand.

Usage: python scripts/make_slippage_macros.py --in <diagnostic json> [<json> ...] --out <tex>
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

SETTING_TAGS = {
    "santander_lgbm": "Slgbm", "santander_xgb": "Sxgb", "mulan_corel5k": "Corelfivek", "mulan_bibtex": "Bibtex",
    "mulan_corel16k": "Corelsixteenk", "mulan_enron": "Enron", "mulan_bookmarks": "Bookmarks", "instacart": "Ic",
    "instacart_w": "IcW", "instacart_n0": "IcNzero", "santander_lgbm_mild": "SlgbmMild", "mulan_corel5k_mild": "CorelfivekMild",
    "mulan_bibtex_mild": "BibtexMild", "mulan_corel16k_mild": "CorelsixteenkMild", "mulan_enron_mild": "EnronMild",
}
SETTING_NAMES = {
    "santander_lgbm": "Santander LightGBM", "santander_xgb": "Santander XGBoost", "mulan_corel5k": "corel5k",
    "mulan_bibtex": "bibtex", "mulan_corel16k": "corel16k", "mulan_enron": "enron", "mulan_bookmarks": "bookmarks",
    "instacart": "Instacart", "instacart_w": "Instacart (W)", "instacart_n0": "Instacart (W0 against N0)",
    "santander_lgbm_mild": "Santander LightGBM, milder weight", "mulan_corel5k_mild": "corel5k, milder weight",
    "mulan_bibtex_mild": "bibtex, milder weight", "mulan_corel16k_mild": "corel16k, milder weight",
    "mulan_enron_mild": "enron, milder weight",
}
ARM_TAGS = {"w": "W", "w0": "Wzero", "wh": "Wh", "w0h": "Wzeroh"}
BUDGET_TAGS = {"B60": "Bsixty", "Bstar": "Bstar", "fixed": "Fixed"}
BASE_WEIGHT_ARMS = {"w", "w0"}  # the ranges cover the base weight only
NOT_IN_RANGES = {"instacart_n0"}  # W0 against a twin that already starts at the weighted prior: a different quantity
N0_SETTING = re.compile(r"^(?P<base>.+)_n0_(?P<budget>b60|bstar)$")  # PREREG_v8 (the four benchmarks) and PREREG_v9 (Santander LightGBM): the same comparison
N0_BUDGET_TAGS = {"b60": "Bsixty", "bstar": "Bstar"}
N0_CELL_NAMES = {"b60": "B60 cell", "bstar": "B* cell"}


def setting_tag(setting: str) -> str | None:
    """The macro tag of a setting; a PREREG_v8 / PREREG_v9 same-start output takes its base setting's tag + Nzero + the cell."""
    m = N0_SETTING.match(setting)
    if m is None:
        return SETTING_TAGS.get(setting)
    base = SETTING_TAGS.get(m.group("base"))
    return None if base is None else f"{base}Nzero{N0_BUDGET_TAGS[m.group('budget')]}"


def setting_name(setting: str) -> str:
    m = N0_SETTING.match(setting)
    if m is None:
        return SETTING_NAMES.get(setting, setting)
    return f"{SETTING_NAMES.get(m.group('base'), m.group('base'))}, twin N0 ({N0_CELL_NAMES[m.group('budget')]})"


def in_ranges(setting: str) -> bool:
    """False for every W0-against-N0 output (Instacart's, PREREG_v6 6 (b); the benchmarks' cells, PREREG_v8; Santander LightGBM's, PREREG_v9)."""
    return setting not in NOT_IN_RANGES and N0_SETTING.match(setting) is None


def _num(x: float, nd: int) -> str:
    """Fixed decimals; a value that rounds to zero prints as 0.00, never -0.00."""
    v = round(float(x), nd)
    return f"{0.0 if v == 0 else v:.{nd}f}"


def cell_values(by_draw: dict) -> tuple[float | None, float]:
    """(median over draws of the per-draw median realized share, median over draws of the share at exactly 1.0)."""
    meds = [d["realized_share"]["median"] for d in by_draw.values() if d["realized_share"]["median"] is not None]
    ones = [d["share_exact_one_W"] for d in by_draw.values()]
    return (float(np.median(meds)) if meds else None), float(np.median(ones))


def macros_of(diag: dict) -> list[tuple[str, str]]:
    setting = diag["_meta"]["setting"]
    tag = setting_tag(setting)
    if tag is None:
        raise SystemExit(f"refused: no macro tag for the setting {setting!r}")
    out: list[tuple[str, str]] = []
    for arm, by_budget in diag[setting].items():
        for budget, by_draw in by_budget.items():
            a, b = ARM_TAGS.get(arm), BUDGET_TAGS.get(budget)
            if a is None or b is None:
                raise SystemExit(f"refused: no macro tag for arm {arm!r} / budget {budget!r}")
            share, one = cell_values(by_draw)
            base = f"nSlipDiag{tag}{a}{b}"
            out.append((base + "Share", _num(share, 2) if share is not None else "--"))
            out.append((base + "OnePct", _num(100.0 * one, 2)))
            out.append((base + "Draws", str(len(by_draw))))
    return out


def range_macros(diagnostics: list[dict]) -> list[tuple[str, str]]:
    """Ranges over the base-weight settings: per arm at B60 and at the arm's own selection (B*, or the fixed cell)."""
    at: dict[tuple[str, str], list[float]] = {("w", "B60"): [], ("w0", "B60"): [], ("w", "Bstar"): [], ("w0", "Bstar"): []}
    ones_w: list[tuple[float, str]] = []
    for diag in diagnostics:
        setting = diag["_meta"]["setting"]
        if not in_ranges(setting):
            continue
        for arm, by_budget in diag[setting].items():
            if arm not in BASE_WEIGHT_ARMS:
                continue
            for budget, by_draw in by_budget.items():
                share, one = cell_values(by_draw)
                key = (arm, "Bstar" if budget == "fixed" else budget)
                if share is not None and key in at:
                    at[key].append(share)
                if arm == "w":
                    ones_w.append((one, SETTING_NAMES.get(setting, setting)))
    out: list[tuple[str, str]] = []
    for (arm, budget), vals in at.items():
        name = f"nSlipDiag{ARM_TAGS[arm]}{BUDGET_TAGS[budget]}Share"
        out.append((name + "Min", _num(min(vals), 2) if vals else "--"))
        out.append((name + "Max", _num(max(vals), 2) if vals else "--"))
    both = at[("w", "Bstar")] + at[("w0", "Bstar")]
    out.append(("nSlipDiagBstarShareMin", _num(min(both), 2) if both else "--"))
    out.append(("nSlipDiagBstarShareMax", _num(max(both), 2) if both else "--"))
    if ones_w:
        one, where = max(ones_w)
        out.append(("nSlipDiagWOnePctMax", _num(100.0 * one, 2)))
        out.append(("nSlipDiagWOnePctMaxSetting", where))
    return out


def render(diagnostics: list[dict]) -> str:
    for diag in diagnostics:
        if diag.get("_meta", {}).get("label") != LABEL:
            raise SystemExit(f"refused: a JSON without the label {LABEL!r} is not a C55 (6) output")
    settings = [d["_meta"]["setting"] for d in diagnostics]
    lines = [
        f"% AUTO-GENERATED by scripts/make_slippage_macros.py -- do not edit. {LABEL}.",
        "% Per (setting, arm, budget): Share = median over the analysed draws of the per-draw median over labels of the realized share",
        "% of ln w_j (2 decimals); OnePct = the weighted arm's share of test cells stored at exactly 1.0, median over draws, in percent;",
        "% Draws = draws analysed. Ranges (Min/Max): over the settings of the base weight n_-/n_+ (W0 against N0 excluded: Instacart's",
        "% cell, the four benchmarks' PREREG_v8 cells and Santander LightGBM's PREREG_v9 cells, tags ...Nzero...), per arm at B60 and at the arm's own selection (B*;",
        "% Instacart's fixed cell counts as its selection), and over both starts at B*.",
        "% Inputs: " + "; ".join(
            f"{d['_meta']['setting']} <- {d['_meta']['inputs']['analysis']['file']} ({d['_meta']['inputs']['analysis']['sha256'][:16]})"
            for d in diagnostics),
        f"\\newcommand{{\\nSlipDiagNSettings}}{{{len(settings)}}}",
        "\\newcommand{\\nSlipDiagSettings}{" + ", ".join(setting_name(s) for s in settings) + "}",
    ]
    for diag in diagnostics:
        for name, value in macros_of(diag):
            lines.append(f"\\newcommand{{\\{name}}}{{{value}}}")
    for name, value in range_macros(diagnostics):
        lines.append(f"\\newcommand{{\\{name}}}{{{value}}}")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="inputs", type=Path, nargs="+", required=True, help="diagnostic JSON files")
    ap.add_argument("--out", type=Path, required=True, help="the .tex macro file")
    args = ap.parse_args(argv)
    diagnostics = [json.loads(p.read_text(encoding="utf-8")) for p in args.inputs]
    text = render(diagnostics)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {args.out.name}: {sum(1 for ln in text.splitlines() if ln.startswith(chr(92)))} macros ({LABEL})", flush=True)


if __name__ == "__main__":
    main()
