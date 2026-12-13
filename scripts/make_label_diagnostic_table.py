#!/usr/bin/env python3
"""The supplement table and the macros of the registered descriptive diagnostic C64, from its JSON outputs only.

Reads one or more outputs of code/factorial_label_diagnostic.py (the label-level diagnostic: score-level slippage
against the recall@K difference and the step-budget guarantee of Theorem 1 (b), label by label; deviation C64) and
writes (a) a complete LaTeX tabular for the supplement (no caption) and (b) a LaTeX macro file, so that the paper
quotes no hand-typed number. Labelled "registered descriptive diagnostic (C64); enters no rule". (The code and its
outputs carry the label string "(C65)": the record number the code anticipated before the deviation log assigned C64
to the diagnostic and C65 to the PREREG_v8 opening; the definition is the same and the label is checked as written.)

Table, one row per (setting, weighted arm, budget or fixed cell), over the analysed draws (medians over draws unless
stated):
  2 T eta c            the step budget of the cell (Theorem 1 (b)); "--" when the cell is uncapped (no bound);
  labels               labels used (ln w_j > 0, an inner cell, a test positive), median over draws;
  rho(s, d recall)     Spearman correlation of score-level slippage s_j with the recall@K difference (weighted minus
                       twin), median over draws [min, max over draws];
  rho(ln w, d exp)     Spearman correlation of ln w_j with the exposure@K difference, median [min, max];
  d recall, binds      median recall@K difference among the labels whose bound binds (ln w_j > 2 T eta c from the
                       default start), median over draws, with the median label count in parentheses;
  d recall, free       the same among the other labels;
  guarantee            labels whose guarantee held / labels checked, summed over the draws (uncapped cells: 0/0);
  rare rho             rho(s, d recall) on the rare tercile, median over draws, with the median label count.

Macros (\\nLabDiag...): per row, with Setting in the tags of factorial_numbers.tex (Slgbm, Corelfivek, ..., Ic, IcW,
...Mild), Arm in W, Wzero, Wh, Wzeroh and Budget in Bsixty, Bstar, Fixed:
  \\nLabDiag<Setting><Arm><Budget>{Labels, Bound, Rho, RhoMin, RhoMax, RhoExp, RhoExpMin, RhoExpMax, BindsN, BindsDRec,
  FreeN, FreeDRec, GuarMet, GuarChecked, RareN, RareRho}
and the inputs of the Discussion sentence of C64 (3):
  \\nLabDiagBstarRhoMedian, \\nLabDiagBstarRhoMin, \\nLabDiagBstarRhoMax, \\nLabDiagBstarNArms   over the settings' arms
      at B* (a fixed cell counts as B*): one value per (setting, weighted arm), the median over its draws of
      rho(s, d recall) over all labels; every weighted arm enters (W, W0, Wh, W0h, and Instacart's W0 and W), so
      "over settings" means over the (setting, arm) pairs of the table, each start counted on its own;
  \\nLabDiagGuarMet, \\nLabDiagGuarChecked   the guarantee, summed over ALL label-cells of the table (every setting,
      arm, budget and draw);
  \\nLabDiagVerdict   "tracked" when \\nLabDiagBstarRhoMedian <= -0.3 (larger slippage, smaller recall difference for
      the weighted arm), "did not track" otherwise;
  \\nFxLabelDiagSentence   the Discussion sentence in the fixed form of C64 (3), its numbers the macros above, rhos to
      two decimals; it names the supplement table by its letter (SUPP_TABLE below).
Also \\nLabDiagNSettings and \\nLabDiagSettings. Every number here is written by this script from the JSON; none is
typed by hand.

Usage: python scripts/make_label_diagnostic_table.py --in <label json> [<json> ...] --out-table <tex> --out-macros <tex>
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "code"))
from factorial_label_diagnostic import LABEL  # noqa: E402


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


_slip = _load("make_slippage_macros")  # the setting / arm / budget tags and names shared with Table S-K's macros
SETTING_TAGS, ARM_TAGS, BUDGET_TAGS = _slip.SETTING_TAGS, _slip.ARM_TAGS, _slip.BUDGET_TAGS
SETTING_NAMES = dict(_slip.SETTING_NAMES)
ARM_NAMES = {"w": "W", "w0": "W0", "wh": "Wh", "w0h": "W0h"}
BUDGET_NAMES = {"B60": "B60", "Bstar": "B*", "fixed": "fixed cell"}
PRINTED_LABEL = "registered descriptive diagnostic (C64); enters no rule"
SUPP_TABLE = "S-O"  # the supplement table's letter (S-L is the repair ladder; S-M, S-N are taken)
TRACK_THRESHOLD = -0.3  # C64 (3): "tracked" when the median rho over the settings' arms at B* is at most -0.3
HEADER_COMMENT = f"% {PRINTED_LABEL}. Written by scripts/make_label_diagnostic_table.py; no number is typed by hand."


def _tex(s: str) -> str:
    return s.replace("_", r"\_").replace("*", r"$^{*}$")


def _num(x: float | None, nd: int) -> str:
    """Fixed decimals; a value that rounds to zero prints without a sign; None prints as --."""
    if x is None:
        return "--"
    v = round(float(x), nd)
    return f"{0.0 if v == 0 else v:.{nd}f}"


def _count(x: float | None) -> str:
    """A median of integer counts: an integer, or one decimal when the median falls between two counts."""
    if x is None:
        return "--"
    return str(int(round(x))) if float(x).is_integer() else f"{float(x):.1f}"


def _bound(x: float | None) -> str:
    if x is None:
        return "--"
    return str(int(round(x))) if abs(x - round(x)) < 1e-9 else f"{x:.1f}"


def _med(values: list) -> float | None:
    v = [float(x) for x in values if x is not None]
    return float(np.median(v)) if v else None


def _range(values: list) -> tuple[float | None, float | None]:
    v = [float(x) for x in values if x is not None]
    return (min(v), max(v)) if v else (None, None)


def row_values(blocks: dict[str, dict]) -> dict:
    """Over the draws of one (setting, arm, budget): the numbers of one table row."""
    A = [b["all_labels"] for b in blocks.values()]
    R = [b["rare_tercile"] for b in blocks.values()]
    bounds = {b["cell"]["two_T_eta_c"] for b in blocks.values()}
    if len(bounds) != 1:
        raise SystemExit(f"refused: the draws of one cell record different step budgets {sorted(map(str, bounds))}")
    rho = [a["spearman_slippage_vs_delta_recall"] for a in A]
    rho_exp = [a["spearman_ln_w_vs_delta_exposure"] for a in A]
    return {
        "bound": bounds.pop(),
        "labels": _med([a["n_labels"] for a in A]),
        "rho": _med(rho), "rho_min": _range(rho)[0], "rho_max": _range(rho)[1],
        "rho_exp": _med(rho_exp), "rho_exp_min": _range(rho_exp)[0], "rho_exp_max": _range(rho_exp)[1],
        "binds_n": _med([a["bound_binds"]["n_labels"] for a in A]),
        "binds_d_recall": _med([a["bound_binds"]["median_delta_recall"] for a in A]),
        "free_n": _med([a["bound_free"]["n_labels"] for a in A]),
        "free_d_recall": _med([a["bound_free"]["median_delta_recall"] for a in A]),
        "guar_met": int(sum(a["guarantee"]["n_met"] for a in A)),
        "guar_checked": int(sum(a["guarantee"]["n_checked"] for a in A)),
        "rare_n": _med([r["n_labels"] for r in R]),
        "rare_rho": _med([r["spearman_slippage_vs_delta_recall"] for r in R]),
        "n_draws": len(blocks),
    }


def check(diagnostics: list[dict]) -> None:
    for diag in diagnostics:
        # the outputs computed on 2026-09-27 carry the anticipated "(C65)" string (the record was numbered C64 at filing; stage2 0f6f26d)
        if diag.get("_meta", {}).get("label") not in (LABEL, LABEL.replace("(C64)", "(C65)")):
            raise SystemExit(f"refused: a JSON without the label {LABEL!r} is not an output of the label-level diagnostic")


def rows_of(diagnostics: list[dict]) -> list[tuple[str, str, str, dict]]:
    rows = []
    for diag in diagnostics:
        setting = diag["_meta"]["setting"]
        for arm, by_budget in diag[setting].items():
            for budget, by_draw in by_budget.items():
                rows.append((setting, arm, budget, row_values(by_draw)))
    return rows


def selection_budget(by_budget: dict) -> str | None:
    """The budget that counts as B* for one arm: 'Bstar' when present, else the fixed cell."""
    return "Bstar" if "Bstar" in by_budget else ("fixed" if "fixed" in by_budget else None)


def summary(diagnostics: list[dict]) -> dict:
    """The inputs of the Discussion sentence (C64 (3)): rho(s, d recall) per (setting, arm) at B*, the guarantee totals."""
    per_arm: list[tuple[str, str, float | None]] = []
    met = checked = 0
    for diag in diagnostics:
        setting = diag["_meta"]["setting"]
        for arm, by_budget in diag[setting].items():
            for budget, by_draw in by_budget.items():
                for b in by_draw.values():
                    met += int(b["all_labels"]["guarantee"]["n_met"])
                    checked += int(b["all_labels"]["guarantee"]["n_checked"])
            sel = selection_budget(by_budget)
            if sel is not None:
                per_arm.append((setting, arm, _med([b["all_labels"]["spearman_slippage_vs_delta_recall"] for b in by_budget[sel].values()])))
    vals = [v for _, _, v in per_arm if v is not None]
    median = float(np.median(vals)) if vals else None
    return {
        "per_arm": per_arm, "n_arms": len(vals), "median": median,
        "min": min(vals) if vals else None, "max": max(vals) if vals else None,
        "verdict": None if median is None else ("tracked" if median <= TRACK_THRESHOLD else "did not track"),
        "guar_met": met, "guar_checked": checked,
    }


def render_table(diagnostics: list[dict]) -> str:
    check(diagnostics)
    L = [
        HEADER_COMMENT,
        "% columns: 2 T eta c (the cell's step budget; -- uncapped), labels used (median over draws), Spearman rho of score-level slippage "
        "with the recall@K difference, weighted minus twin (median over draws [min, max]), rho of ln w_j with the exposure@K difference "
        "(median [min, max]), median recall@K difference where the bound binds and where it does not (median over draws; labels in "
        "parentheses), guarantee held / checked summed over draws, rho(s, d recall) on the rare tercile (median over draws; labels)",
        r"\begingroup\setlength{\tabcolsep}{2.5pt}\footnotesize",
        r"\begin{tabular}{@{}lllcccccccc@{}}",
        r"\toprule",
        r"setting & arm & budget & $2T\eta c$ & labels & $\rho(s_j,\Delta\mathrm{rec})$ [min, max] & $\rho(\ln w_j,\Delta\mathrm{exp})$ [min, max] "
        r"& $\Delta$rec, binds ($n$) & $\Delta$rec, free ($n$) & guarantee & rare $\rho$ ($n$) \\",
        r"\midrule",
    ]
    for setting, arm, budget, v in rows_of(diagnostics):
        rho = "--" if v["rho"] is None else f"{_num(v['rho'], 2)} [{_num(v['rho_min'], 2)}, {_num(v['rho_max'], 2)}]"
        rho_exp = "--" if v["rho_exp"] is None else f"{_num(v['rho_exp'], 2)} [{_num(v['rho_exp_min'], 2)}, {_num(v['rho_exp_max'], 2)}]"
        binds = f"{_num(v['binds_d_recall'], 3)} ({_count(v['binds_n'])})"
        free = f"{_num(v['free_d_recall'], 3)} ({_count(v['free_n'])})"
        rare = f"{_num(v['rare_rho'], 2)} ({_count(v['rare_n'])})"
        L.append(" & ".join([
            _tex(SETTING_NAMES.get(setting, setting)), _tex(ARM_NAMES.get(arm, arm)), _tex(BUDGET_NAMES.get(budget, budget)),
            _bound(v["bound"]), _count(v["labels"]), rho, rho_exp, binds, free, f"{v['guar_met']}/{v['guar_checked']}", rare,
        ]) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    return "\n".join(L) + "\n"


def sentence(s: dict) -> str:
    """C64 (3)'s fixed form; the numbers are the summary macros, so the sentence changes only through them."""
    return ("Label by label, score-level slippage \\nLabDiagVerdict{} the recall@7 difference (Spearman $\\rho$ over settings from "
            "$\\nLabDiagBstarRhoMin$ to $\\nLabDiagBstarRhoMax$, \\Supp{" + SUPP_TABLE + "}); the step-budget guarantee of "
            "\\cref{thm:correction}~(b) held in \\nLabDiagGuarMet{} of \\nLabDiagGuarChecked{} label-cells.")


def render_macros(diagnostics: list[dict]) -> str:
    check(diagnostics)
    settings = [d["_meta"]["setting"] for d in diagnostics]
    s = summary(diagnostics)
    lines = [
        f"% AUTO-GENERATED by scripts/make_label_diagnostic_table.py -- do not edit. {PRINTED_LABEL}.",
        "% Per (setting, arm, budget): the columns of Supp. Table " + SUPP_TABLE + " (medians over draws; rho to 2 decimals, recall@K",
        "% differences to 3). Summary: rho(s, d recall) per (setting, weighted arm) at B* (a fixed cell counts as B*), the median over",
        "% its draws; every weighted arm enters (W, W0, Wh, W0h, Instacart's W0 and W); the guarantee summed over every label-cell of",
        f"% the table. Verdict: 'tracked' when the median rho is at most {TRACK_THRESHOLD}, 'did not track' otherwise (C64 (3)).",
        "% Inputs: " + "; ".join(
            f"{d['_meta']['setting']} <- {d['_meta']['inputs']['analysis']['file']} ({d['_meta']['inputs']['analysis']['sha256'][:16]})"
            for d in diagnostics),
        "% per-arm rho at B*: " + "; ".join(f"{st}/{arm} {_num(v, 3)}" for st, arm, v in s["per_arm"]),
        f"\\newcommand{{\\nLabDiagNSettings}}{{{len(settings)}}}",
        "\\newcommand{\\nLabDiagSettings}{" + ", ".join(SETTING_NAMES.get(x, x) for x in settings) + "}",
    ]
    for setting, arm, budget, v in rows_of(diagnostics):
        tag, a, b = SETTING_TAGS.get(setting), ARM_TAGS.get(arm), BUDGET_TAGS.get(budget)
        if tag is None or a is None or b is None:
            raise SystemExit(f"refused: no macro tag for {setting!r} / {arm!r} / {budget!r}")
        base = f"nLabDiag{tag}{a}{b}"
        for name, value in (
            ("Labels", _count(v["labels"])), ("Bound", _bound(v["bound"])),
            ("Rho", _num(v["rho"], 2)), ("RhoMin", _num(v["rho_min"], 2)), ("RhoMax", _num(v["rho_max"], 2)),
            ("RhoExp", _num(v["rho_exp"], 2)), ("RhoExpMin", _num(v["rho_exp_min"], 2)), ("RhoExpMax", _num(v["rho_exp_max"], 2)),
            ("BindsN", _count(v["binds_n"])), ("BindsDRec", _num(v["binds_d_recall"], 3)),
            ("FreeN", _count(v["free_n"])), ("FreeDRec", _num(v["free_d_recall"], 3)),
            ("GuarMet", str(v["guar_met"])), ("GuarChecked", str(v["guar_checked"])),
            ("RareN", _count(v["rare_n"])), ("RareRho", _num(v["rare_rho"], 2)),
        ):
            lines.append(f"\\newcommand{{\\{base}{name}}}{{{value}}}")
    for name, value in (
        ("nLabDiagBstarNArms", str(s["n_arms"])), ("nLabDiagBstarRhoMedian", _num(s["median"], 2)),
        ("nLabDiagBstarRhoMin", _num(s["min"], 2)), ("nLabDiagBstarRhoMax", _num(s["max"], 2)),
        ("nLabDiagVerdict", s["verdict"] or "--"), ("nLabDiagGuarMet", str(s["guar_met"])), ("nLabDiagGuarChecked", str(s["guar_checked"])),
        ("nLabDiagTable", SUPP_TABLE),
    ):
        lines.append(f"\\newcommand{{\\{name}}}{{{value}}}")
    lines.append("\\newcommand{\\nFxLabelDiagSentence}{" + ("" if s["verdict"] is None else sentence(s)) + "}")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="inputs", type=Path, nargs="+", required=True, help="outputs of code/factorial_label_diagnostic.py")
    ap.add_argument("--out-table", type=Path, required=True, help="the .tex table body")
    ap.add_argument("--out-macros", type=Path, required=True, help="the .tex macro file")
    args = ap.parse_args(argv)
    diagnostics = [json.loads(p.read_text(encoding="utf-8")) for p in args.inputs]
    table, macros = render_table(diagnostics), render_macros(diagnostics)
    for path, text in ((args.out_table, table), (args.out_macros, macros)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    s = summary(diagnostics)
    print(f"wrote {args.out_table.name}: {len(rows_of(diagnostics))} rows; {args.out_macros.name}: "
          f"{sum(1 for ln in macros.splitlines() if ln.startswith(chr(92)))} macros; verdict {s['verdict']} "
          f"(median rho {_num(s['median'], 3)} over {s['n_arms']} arms, guarantee {s['guar_met']}/{s['guar_checked']}) ({PRINTED_LABEL})", flush=True)


if __name__ == "__main__":
    main()
