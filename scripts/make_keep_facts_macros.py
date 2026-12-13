"""Deviation C118: display macros for the facts a reader needs to judge the two registered keeps (bibtex and Instacart,
Section 6) and for the denominators of the first-tree counts. No new quantity is computed and no category, verdict or
registered macro changes: every value is read from a stored analysis file and checked against the category or the macro
the paper already prints.

bibtex (calibrated MAP@7, twin minus weighted arm, five draws):
  the registered same-start control at cap 2 with W0's trees (PREREG_v8)          mulan_bibtex_n0_bstar_factorial.json
  the tuned same-start twin N0 of the extension planned after the results          crossed/mulan_bibtex_v11_n0twin.json
  that tuned N0 against the default-start twin N                                   crossed/mulan_bibtex_v11_n0_vs_n.json
  the two complementary training halves at the selected cells (descriptive)        halves/mulan_bibtex_v13_halves_bstar_w0_vs_n0.json
  the calibrated re-selection registered after the results (PREREG_v10)            calsel/calsel_mulan_bibtex.json
first-tree counts (corel5k, bookmarks): labels in all, labels fitted (a training positive in the full fit rows) and labels
whose first tree from margin 0 was constant, in N0's selected full-data configuration. The trainers' run_meta.json files
are not part of this repository; ``--summarize-first-tree`` reads them once and writes the small summary
artifacts/results/factorial/first_tree/first_tree_counts.json, which this script then reads like any other result file.

Writes publications/shared/figures/keep_facts_numbers.tex and its sidecar keep_facts_numbers.json.

    python scripts/make_keep_facts_macros.py [--in artifacts/results/factorial] [--figures publications/shared/figures] [--out DIR]
    python scripts/make_keep_facts_macros.py --summarize-first-tree mulan_corel5k=<N0 root> mulan_bookmarks=<N0 root>
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEX = "keep_facts_numbers.tex"
SIDECAR = "keep_facts_numbers.json"
FIRST_TREE = Path("first_tree") / "first_tree_counts.json"
MAP = "map_at_k"
RARE = "rare_tercile_recall_at_k"
# setting -> (analysis file of the tuned same-start twin, macro tag of crossed_numbers.tex, macro tag written here)
FIRST_TREE_SETTINGS = {"mulan_corel5k": ("crossed/mulan_corel5k_v11_n0twin.json", "Corelfive", "Corelfive"),
                       "mulan_bookmarks": ("crossed/mulan_bookmarks_v12_n0twin.json", "Bookmarks", "Bookmarks")}


def fail(msg: str) -> None:
    raise SystemExit(f"[make_keep_facts_macros] FAIL: {msg}")


def load(p: Path) -> dict:
    if not p.is_file():
        fail(f"missing analysis file {p}")
    return json.loads(p.read_text(encoding="utf-8"))


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix() if p.is_relative_to(ROOT) else p.as_posix()


def source(p: Path, summary: str) -> dict:
    return {"file": rel(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "summary": summary}


def printed(figures: Path, name: str, prefix: str) -> dict[str, str]:
    p = figures / name
    if not p.is_file():
        fail(f"missing macro file {p}")
    return dict(re.findall(r"\\newcommand\{\\(" + prefix + r"\w+)\}\{([^}]*)\}", p.read_text(encoding="utf-8")))


def cap_words(cap: str) -> str:
    return "no cap" if cap == "inf" else f"cap {cap}"


def cell_of(template: str) -> tuple[str, int | None]:
    """'fx_w0_c0.7_{draw}/T180' -> ('0.7', 180); 'bibtex/fx_n0_c2_{draw}' -> ('2', None)."""
    m = re.search(r"_c([0-9.]+|inf)_\{draw\}(?:/T(\d+))?$", template)
    if not m:
        fail(f"cannot read a cap from the cell template {template!r}")
    return m.group(1), (int(m.group(2)) if m.group(2) else None)


def collect(in_dir: Path, figures: Path) -> tuple[dict[str, str], dict]:
    fx = printed(figures, "factorial_numbers.tex", "nFx")
    xc = printed(figures, "crossed_numbers.tex", "nXc")
    macros: dict[str, str] = {}
    side: dict = {"generator": "scripts/make_keep_facts_macros.py", "deviation": "C118", "sign": "twin minus weighted arm", "facts": {}}

    # 1. the registered same-start control on bibtex: both arms at cap 2 with W0's trees (PREREG_v8)
    f = in_dir / "mulan_bibtex_n0_bstar_factorial.json"
    d = load(f)
    s = d["summaries"]["fixed"]["w0"]["own"][MAP]
    if not s["decision"]["category"].startswith("R4") or s["n_positive"] != len(s["values"]) or len(s["values"]) != 5:
        fail("bibtex control: the stored category is not R4 with five positive draws")
    if f"{s['median']:+.4f}" != fx.get("nFxBibtexVeightNzeroBstarMapMedian"):
        fail("bibtex control: the stored median differs from the printed \\nFxBibtexVeightNzeroBstarMapMedian")
    cap, _ = cell_of(d["fixed_cells"]["n"])
    if cap != fx.get("nFxBibtexVeightNzeroBstarCap"):
        fail("bibtex control: the stored cap differs from the printed \\nFxBibtexVeightNzeroBstarCap")
    macros.update({"nKfBibtexCtlMedian": f"{s['median']:.4f}", "nKfBibtexCtlMin": f"{s['min']:.4f}", "nKfBibtexCtlMax": f"{s['max']:.4f}",
                   "nKfBibtexCtlCap": cap, "nKfBibtexCtlTrees": fx["nFxBibtexVeightNzeroBstarTrees"]})
    side["facts"]["bibtex_control"] = {**source(f, f"summaries.fixed.w0.own.{MAP}"), "values": s["values"], "category": s["decision"]["category"],
                                       "reading": "N0 minus W0, both at cap 2 with W0's trees: N0 ahead in every draw"}

    # 2. the extension planned after the results: N0 tuned like every other arm, W0 against it at the selected cells
    f = in_dir / "crossed" / "mulan_bibtex_v11_n0twin.json"
    d = load(f)
    s = d["summaries"]["Bstar"]["w0"]["own"][MAP]
    if not s["decision"]["category"].startswith("R5") or s["n_positive"] != len(s["values"]) or len(s["values"]) != 5:
        fail("bibtex extension: the stored category is not R5 with five positive draws")
    if not xc.get("nXcBibtexWzeroNzeroBstarMap", "").startswith("R5"):
        fail("bibtex extension: crossed_numbers.tex does not print R5 for W0 against the tuned N0 at B*")
    sel = d["selection"]["n"]["Bstar"]
    if f"c{sel['cap']}/{int(sel['checkpoint'])}" != xc.get("nXcBibtexNzeroCellBstar"):
        fail("bibtex extension: the stored N0 selection differs from the printed \\nXcBibtexNzeroCellBstar")
    macros.update({"nKfBibtexExtMedian": f"{s['median']:.4f}", "nKfBibtexExtMin": f"{s['min']:.4f}", "nKfBibtexExtMax": f"{s['max']:.4f}",
                   "nKfBibtexExtNzeroCap": cap_words(str(sel["cap"])), "nKfBibtexExtNzeroTrees": str(int(sel["checkpoint"]))})
    side["facts"]["bibtex_extension"] = {**source(f, f"summaries.Bstar.w0.own.{MAP}"), "values": s["values"], "category": s["decision"]["category"],
                                         "reading": "tuned N0 minus W0 at each arm's selected cell: N0 ahead in every draw, within the margin at the median"}

    # 3. the tuned N0 against the default-start twin N (N0 in the weighted role: negative = N0 ahead)
    f = in_dir / "crossed" / "mulan_bibtex_v11_n0_vs_n.json"
    d = load(f)
    s = d["summaries"]["Bstar"]["w0"]["own"][MAP]
    if not s["decision"]["category"].startswith("R2") or s["n_positive"] != 0:
        fail("bibtex N0 against N: the stored category is not R2 with every draw negative")
    macros["nKfBibtexNzeroOverN"] = f"{-s['median']:.4f}"
    side["facts"]["bibtex_nzero_vs_n"] = {**source(f, f"summaries.Bstar.w0.own.{MAP}"), "values": s["values"], "category": s["decision"]["category"],
                                          "reading": "N minus the tuned N0 (N0 in the weighted role): N0 ahead in every draw"}

    # 4. the two complementary training halves at the selected cells (descriptive, PREREG_v13)
    f = in_dir / "halves" / "mulan_bibtex_v13_halves_bstar_w0_vs_n0.json"
    d = load(f)
    s = d["summaries"]["fixed"]["w0"]["own"][MAP]
    eps = float(d["eps"][MAP])
    if len(s["values"]) != 2 or not all(v < -eps for v in s["values"]):
        fail("bibtex halves: W0 is not ahead of the tuned N0 beyond the margin in both halves")
    macros.update({"nKfBibtexHalfOne": f"{-s['values'][0]:.4f}", "nKfBibtexHalfTwo": f"{-s['values'][1]:.4f}"})
    side["facts"]["bibtex_halves"] = {**source(f, f"summaries.fixed.w0.own.{MAP}"), "values": s["values"], "cells": d["fixed_cells"],
                                      "reading": "tuned N0 minus W0 on the two complementary training halves: W0 ahead beyond the margin in both"}

    # 5. the calibrated re-selection registered after the results (PREREG_v10)
    f = in_dir / "calsel" / "calsel_mulan_bibtex.json"
    d = load(f)
    sel = d["selection"]["w0"]["Bstar"]
    cats = [d["summaries"]["Bstar"]["w0"]["own"][m]["decision"]["category"] for m in (MAP, RARE)]
    if not all(c.startswith("R5") for c in cats) or d["keep"]["w0"] != "twin":
        fail("bibtex calibrated re-selection: the stored categories are not R5 on both utilities with the twin kept")
    macros.update({"nKfBibtexCalselWzeroCap": str(sel["cap"]), "nKfBibtexCalselWzeroTrees": str(int(sel["checkpoint"]))})
    side["facts"]["bibtex_calsel"] = {**source(f, "selection.w0.Bstar; summaries.Bstar.w0.own; keep.w0"), "categories": cats, "keep": d["keep"]["w0"],
                                      "reading": "W0 re-selected on calibrated validation MAP@7: unresolved on both utilities, the twin kept"}

    # 6. the first-tree counts' denominators (labels fitted) for the two settings whose selected N0 cap is below 2
    f = in_dir / FIRST_TREE
    ft = load(f)
    side["facts"]["first_tree"] = {**source(f, "settings"), "settings": ft["settings"]}
    for setting, (_, xtag, tag) in FIRST_TREE_SETTINGS.items():
        r = ft["settings"].get(setting)
        if r is None:
            fail(f"first-tree summary has no entry for {setting}")
        if r["n_fitted"] != r["n_labels"] - r["n_untrained"]:
            fail(f"{setting}: fitted labels are not the labels less the untrained ones")
        if f"{r['n_first_tree_constant']} of {r['n_fitted']}" != xc.get(f"nXc{xtag}FirstTreeConstBstar") or str(r["cap"]) != xc.get(f"nXc{xtag}NzeroCapBstar"):
            fail(f"{setting}: the summary differs from the printed \\nXc{xtag}FirstTreeConstBstar / NzeroCapBstar")
        macros.update({f"nKf{tag}Labels": str(r["n_labels"]), f"nKf{tag}Fitted": str(r["n_fitted"]), f"nKf{tag}Untrained": str(r["n_untrained"])})
    side["macros"] = macros
    return macros, side


def summarize_first_tree(in_dir: Path, roots: dict[str, Path]) -> int:
    """One-off: read the N0 trainers' run_meta.json (not shipped) and write the small summary this script reads."""
    out: dict = {"what": "labels in all, labels not fitted for want of a training positive in the full fit rows, labels fitted and labels whose "
                         "first tree from margin 0 was constant, in N0's selected full-data configuration (the run_meta.json files of the "
                         "training outputs are not part of this repository; their SHA-256 are recorded here)",
                 "generator": "scripts/make_keep_facts_macros.py --summarize-first-tree", "settings": {}}
    for setting, (analysis, _, _) in FIRST_TREE_SETTINGS.items():
        if setting not in roots:
            fail(f"--summarize-first-tree needs {setting}=<N0 root>")
        sel = load(in_dir / analysis)["selection"]["n"]["Bstar"]
        meta_path = roots[setting] / f"fx_n0_c{sel['cap']}_full" / "run_meta.json"
        meta = load(meta_path)
        per = meta["per_label"]
        fitted = [r for r in per if not r.get("constant", False)]
        untrained = [r for r in per if r.get("constant", False)]
        if any(r.get("first_tree_constant") is None for r in fitted) or any(r["n_pos"] != 0 for r in untrained):
            fail(f"{setting}: a fitted label has no first-tree record, or an untrained label has a training positive")
        out["settings"][setting] = {"config": f"fx_n0_c{sel['cap']}_full", "cap": str(sel["cap"]), "n_labels": int(meta["n_labels"]),
                                    "n_untrained": len(untrained), "n_fitted": len(fitted),
                                    "n_first_tree_constant": sum(bool(r["first_tree_constant"]) for r in fitted),
                                    "n_train_rows": int(meta["n_train"]), "run_meta_sha256": hashlib.sha256(meta_path.read_bytes()).hexdigest(),
                                    "run_meta_generated_at": meta.get("generated_at")}
    target = in_dir / FIRST_TREE
    if target.exists():
        fail(f"{target} exists; result files are never overwritten")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(out["settings"], indent=1))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--in", dest="in_dir", type=Path, default=ROOT / "artifacts/results/factorial")
    ap.add_argument("--figures", type=Path, default=ROOT / "publications/shared/figures", help="where factorial_numbers.tex and crossed_numbers.tex are read")
    ap.add_argument("--out", type=Path, default=None, help="output directory (default: --figures)")
    ap.add_argument("--summarize-first-tree", nargs="+", default=None, metavar="SETTING=N0_ROOT")
    a = ap.parse_args(argv)
    if a.summarize_first_tree is not None:
        return summarize_first_tree(a.in_dir, {k: Path(v) for k, _, v in (x.partition("=") for x in a.summarize_first_tree)})
    macros, side = collect(a.in_dir, a.figures)
    out = a.out or a.figures
    lines = ["% AUTO-GENERATED by scripts/make_keep_facts_macros.py (deviation C118) -- do not edit. Display only: stored medians, ranges and",
             "% selections of the bibtex comparisons (twin minus weighted arm, calibrated MAP@7; the halves and N0 against N print the size of",
             "% the lead) and the label counts behind the first-tree counts; each is checked against the printed category or macro."]
    lines += [rf"\newcommand{{\{k}}}{{{v}}}" for k, v in macros.items()]
    out.mkdir(parents=True, exist_ok=True)
    (out / TEX).write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    (out / SIDECAR).write_text(json.dumps(side, indent=1) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(lines[3:]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
