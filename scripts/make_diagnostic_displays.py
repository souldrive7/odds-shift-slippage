#!/usr/bin/env python3
"""Write the supplement tables and macro files of the two registered descriptive diagnostics from an opened results folder.

The build (publications/ecir/make_ecir.sh) reads four generated files under publications/shared/figures/ and guards each
with \\IfFileExists, so a missing diagnostic output leaves the paper buildable:
  tab_slippage_c55_6_body.tex, slippage_c55_6_numbers.tex   C55 (6), Supp. Table S-K (scripts/make_slippage_diagnostic_table.py,
                                                             scripts/make_slippage_macros.py)
  tab_label_c64_body.tex, label_c64_numbers.tex               C64, Supp. Table S-O and the Discussion sentence
                                                             (scripts/make_label_diagnostic_table.py)
This script enumerates the diagnostic outputs of the opened folder in the order the tables print them, skips (and
lists) the ones that do not exist yet (Santander XGBoost and the Santander milder weight follow their openings;
bookmarks waits for its arrays), and calls the four writers. Nothing is computed here: every number comes from the
diagnostics' JSON, which were computed from the opened arrays by code/factorial_slippage_diagnostic.py and
code/factorial_label_diagnostic.py.

Layout of the opened folder (the working folder of the opening records C60 and C65):
  <open>/santander_lgbm_slippage_c55_6.json                       C55 (6) on workstation B's arrays
  <open>/eb_diagnostics/<setting>_slippage_c55_6.json             C55 (6) on workstation A's arrays, including the eight
                                                                  PREREG_v8 cells mulan_<ds>_n0_<b60|bstar> (C65 (2))
  <open>/santander_lgbm_n0_<b60|bstar>_slippage_c55_6.json        C55 (6) on PREREG_v9's two cells (or under eb_diagnostics/;
                                                                  absent until PREREG_v9's opening record: skipped)
  <open>/label_c64/<setting>_label_c64.json                       C64
  <open>/<setting>_factorial.json                                 the analyses (W0's own selection names the N0 rows' cells)

Usage: python scripts/make_diagnostic_displays.py --open-dir <folder> [--figures-dir publications/shared/figures]
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent
FIGURES = ROOT / "publications" / "shared" / "figures"

# Table S-K's row order: the base weight per setting (Santander, the four benchmarks, Instacart's arms and its N0 row),
# then the milder weight, then W0 against N0 at the same-start twin's cells, B60 cell before B* cell: Santander LightGBM
# (PREREG_v9 6 (g); its outputs santander_lgbm_n0_{b60,bstar}_slippage_c55_6.json follow its opening) before the four
# benchmarks (PREREG_v8 6 (g), C65 (2)), in the plans' order.
SLIPPAGE_SETTINGS = (
    "santander_lgbm", "santander_xgb", "mulan_corel5k", "mulan_bibtex", "mulan_corel16k", "mulan_enron", "mulan_bookmarks",
    "instacart_w", "instacart", "instacart_n0",
    "santander_lgbm_mild", "mulan_corel5k_mild", "mulan_bibtex_mild", "mulan_corel16k_mild", "mulan_enron_mild",
    "santander_lgbm_n0_b60", "santander_lgbm_n0_bstar",
    "mulan_corel5k_n0_b60", "mulan_corel5k_n0_bstar", "mulan_bibtex_n0_b60", "mulan_bibtex_n0_bstar",
    "mulan_corel16k_n0_b60", "mulan_corel16k_n0_bstar", "mulan_enron_n0_b60", "mulan_enron_n0_bstar",
)
# Table S-O's row order (C64 (4) runs on no PREREG_v8 or PREREG_v9 cell: W0 against N0 shares a start and has no promise to track).
LABEL_SETTINGS = (
    "santander_lgbm", "santander_xgb", "mulan_corel5k", "mulan_bibtex", "mulan_corel16k", "mulan_enron", "mulan_bookmarks",
    "instacart_w", "instacart",
    "santander_lgbm_mild", "mulan_corel5k_mild", "mulan_bibtex_mild", "mulan_corel16k_mild", "mulan_enron_mild",
)
# the settings whose factorial analysis names W0's own selection for the N0 rows' cell names (Santander LightGBM's analysis is at
# the top of the opened folder, the benchmarks' likewise)
N0_BASES = ("santander_lgbm", "mulan_corel5k", "mulan_bibtex", "mulan_corel16k", "mulan_enron")


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def slippage_file(open_dir: Path, setting: str) -> Path:
    top = open_dir / f"{setting}_slippage_c55_6.json"
    return top if top.is_file() else open_dir / "eb_diagnostics" / f"{setting}_slippage_c55_6.json"


def present(paths: list[tuple[str, Path]], what: str) -> list[Path]:
    found = [p for _, p in paths if p.is_file()]
    missing = [s for s, p in paths if not p.is_file()]
    print(f"[{what}] {len(found)} output(s) found" + (f"; not yet: {', '.join(missing)}" if missing else ""), flush=True)
    return found


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--open-dir", type=Path, required=True, help="the opened results folder (see the layout above)")
    ap.add_argument("--figures-dir", type=Path, default=FIGURES)
    a = ap.parse_args(argv)
    open_dir, fig = a.open_dir, a.figures_dir
    if not open_dir.is_dir():
        raise SystemExit(f"refused: {open_dir} is not a folder")
    fig.mkdir(parents=True, exist_ok=True)

    slip_table, slip_macros = _load("make_slippage_diagnostic_table"), _load("make_slippage_macros")
    label = _load("make_label_diagnostic_table")

    slip_in = present([(s, slippage_file(open_dir, s)) for s in SLIPPAGE_SETTINGS], "C55 (6)")
    if slip_in:
        selections = slip_table.read_selections([p for p in (open_dir / f"{b}_factorial.json" for b in N0_BASES) if p.is_file()])
        diags = [json.loads(p.read_text(encoding="utf-8")) for p in slip_in]
        (fig / "tab_slippage_c55_6_body.tex").write_text(slip_table.render(diags, selections), encoding="utf-8", newline="\n")
        (fig / "slippage_c55_6_numbers.tex").write_text(slip_macros.render(diags), encoding="utf-8", newline="\n")
        print(f"[C55 (6)] wrote tab_slippage_c55_6_body.tex ({len(slip_table.rows_of(diags, selections))} rows) and slippage_c55_6_numbers.tex", flush=True)

    label_in = present([(s, open_dir / "label_c64" / f"{s}_label_c64.json") for s in LABEL_SETTINGS], "C64")
    if label_in:
        diags = [json.loads(p.read_text(encoding="utf-8")) for p in label_in]
        (fig / "tab_label_c64_body.tex").write_text(label.render_table(diags), encoding="utf-8", newline="\n")
        (fig / "label_c64_numbers.tex").write_text(label.render_macros(diags), encoding="utf-8", newline="\n")
        s = label.summary(diags)
        print(f"[C64] wrote tab_label_c64_body.tex ({len(label.rows_of(diags))} rows) and label_c64_numbers.tex: verdict {s['verdict']} "
              f"(median rho {s['median']:.3f} over {s['n_arms']} arms; guarantee {s['guar_met']}/{s['guar_checked']})", flush=True)


if __name__ == "__main__":
    main()
