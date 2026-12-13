"""Deviation C106: display macros for the default-start MAP@7 lead of the twin (abstract and Introduction). Reads the stored
medians and categories of the eight registered default-start comparisons (W against its own-tuned twin, calibrated MAP@7,
twin minus weighted, median over the five draws): summaries.Bstar.w.own.map_at_k of the seven tuned settings' factorial
analysis files and summaries.fixed.w.own.map_at_k of Instacart's fixed cell. No new quantity is computed: the script takes
the minimum and the maximum of the stored medians and counts the settings whose stored category is R1, after checking that
every median equals the macro factorial_numbers.tex already prints for it (\\nFx<Tag>WBstarOwnMapMedian,
\\nFxIcWFixedOwnMapMedian) and that every median is positive (a twin behind at the median would make the range sentence false). Deviation C110 (1) adds the same
display over the seven tuned settings alone (their minimum, maximum and R1 count) and Instacart's fixed-cell median, checked
against \\nFxIcWFixedOwnMapMedian, so that a printed range need not end at the untuned cell.
Writes publications/shared/figures/default_cost_numbers.tex and its sidecar default_cost_numbers.json.

    python scripts/make_default_cost_macros.py [--in artifacts/results/factorial] [--figures publications/shared/figures] [--out DIR]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# macro tag of factorial_numbers.tex -> stem of the factorial analysis file (the seven tuned settings, at B*)
TUNED = (("Slgbm", "santander_lgbm", "Santander LightGBM"), ("Sxgb", "santander_xgb", "Santander XGBoost"),
         ("Corelfivek", "mulan_corel5k", "corel5k"), ("Bibtex", "mulan_bibtex", "bibtex"), ("Corelsixteenk", "mulan_corel16k", "corel16k"),
         ("Enron", "mulan_enron", "enron"), ("Bookmarks", "mulan_bookmarks", "bookmarks"))
INSTACART = ("Ic", "instacart_w", "Instacart (fixed cell)")
NUM = {0: "none", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
TEX = "default_cost_numbers.tex"
SIDECAR = "default_cost_numbers.json"


def printed_macros(figures: Path) -> dict[str, str]:
    """\\newcommand{\\nFx...}{value} of factorial_numbers.tex (the values the paper already prints)."""
    text = (figures / "factorial_numbers.tex").read_text(encoding="utf-8")
    return dict(re.findall(r"\\newcommand\{\\(nFx\w+)\}\{([^}]*)\}", text))


def collect(in_dir: Path, figures: Path) -> list[dict]:
    printed = printed_macros(figures)
    rows = []
    for tag, stem, name, budget, macro in ([(t, s, n, "Bstar", f"nFx{t}WBstarOwnMapMedian") for t, s, n in TUNED]
                                           + [(*INSTACART, "fixed", "nFxIcWFixedOwnMapMedian")]):
        f = in_dir / f"{stem}_factorial.json"
        s = json.loads(f.read_text(encoding="utf-8"))["summaries"][budget]["w"]["own"]["map_at_k"]
        median, category = float(s["median"]), str(s["decision"]["category"])
        if macro not in printed:
            raise SystemExit(f"[make_default_cost_macros] FAIL: factorial_numbers.tex does not define \\{macro}")
        if f"{median:+.4f}" != printed[macro]:
            raise SystemExit(f"[make_default_cost_macros] FAIL: {stem}: stored median {median:+.4f} differs from the printed \\{macro} = {printed[macro]}")
        rows.append({"tag": tag, "setting": name, "file": f.relative_to(ROOT).as_posix() if f.is_relative_to(ROOT) else f.as_posix(),
                     "sha256": hashlib.sha256(f.read_bytes()).hexdigest(), "summary": f"summaries.{budget}.w.own.map_at_k",
                     "median": median, "category": category, "printed_macro": macro, "printed_value": printed[macro]})
    if not all(r["median"] > 0 for r in rows):
        raise SystemExit("[make_default_cost_macros] FAIL: a twin trailed at the median; the range sentence would be false")
    return rows


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--in", dest="in_dir", type=Path, default=ROOT / "artifacts/results/factorial")
    ap.add_argument("--figures", type=Path, default=ROOT / "publications/shared/figures", help="where factorial_numbers.tex is read")
    ap.add_argument("--out", type=Path, default=None, help="output directory (default: --figures)")
    a = ap.parse_args(argv)
    out = a.out or a.figures
    rows = collect(a.in_dir, a.figures)
    lo, hi = min(r["median"] for r in rows), max(r["median"] for r in rows)
    n_r1 = sum(r["category"].startswith("R1") for r in rows)
    macros = {"nFxDefaultMapLeadMin": f"{lo:.4f}", "nFxDefaultMapLeadMax": f"{hi:.4f}",
              "nFxDefaultMapLeadNRone": NUM.get(n_r1, str(n_r1)), "nFxDefaultMapLeadNSettings": NUM.get(len(rows), str(len(rows)))}
    # C110 (B7.8.1): the seven tuned settings apart from Instacart's untuned fixed cell (abstract and Introduction print both)
    tuned = [r for r in rows if r["tag"] != INSTACART[0]]
    ic = next(r for r in rows if r["tag"] == INSTACART[0])
    n_r1_tuned = sum(r["category"].startswith("R1") for r in tuned)
    macros.update({"nFxDefaultMapLeadTunedMin": f"{min(r['median'] for r in tuned):.4f}",
                   "nFxDefaultMapLeadTunedMax": f"{max(r['median'] for r in tuned):.4f}",
                   "nFxDefaultMapLeadTunedNRone": NUM.get(n_r1_tuned, str(n_r1_tuned)),
                   "nFxDefaultMapLeadIc": f"{ic['median']:.4f}"})
    if f"{ic['median']:+.4f}" != ic["printed_value"]:
        raise SystemExit("[make_default_cost_macros] FAIL: Instacart's display value differs from its printed macro")
    lines = ["% AUTO-GENERATED by scripts/make_default_cost_macros.py (deviation C106) -- do not edit. Display only: the minimum and maximum of the",
             "% stored default-start medians (twin minus weighted, calibrated MAP@7, own-tuned twin; seven tuned settings at B*, Instacart's fixed",
             "% cell) and the count of R1 settings; each median equals its printed \\nFx...OwnMapMedian macro (checked)."]
    lines += [rf"\newcommand{{\{k}}}{{{v}}}" for k, v in macros.items()]
    out.mkdir(parents=True, exist_ok=True)
    (out / TEX).write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    sidecar = {"generator": "scripts/make_default_cost_macros.py", "deviation": "C106", "macros": macros,
               "min_setting": min(rows, key=lambda r: r["median"])["setting"], "max_setting": max(rows, key=lambda r: r["median"])["setting"],
               "rows": rows}
    (out / SIDECAR).write_text(json.dumps(sidecar, indent=1) + "\n", encoding="utf-8", newline="\n")
    for r in rows:
        print(f"  {r['setting']:<24} {r['median']:+.4f}  {r['category']}")
    print("\n".join(lines[3:]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
