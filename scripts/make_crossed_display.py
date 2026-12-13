"""PREREG_v11 display: macros, supplement tables and a plain summary from the extension's analysis files.

Written 2026-09-29, before any result file of PREREG_v11 was opened (section 6 of the plan). Reads only
factorial_analysis.py outputs; every printed number and verdict word comes from them. Missing files or incomplete
settings print as "incomplete" (plan section 5).

Inputs (--in <dir>), names as the queues write them:
  santander_lgbm_v11_n0twin.json, santander_lgbm_v11_n0_vs_n.json      selection mode, roles w=w,w0=w0,n=n0 / w=w,w0=n0,n=n
  mulan_<ds>_v11_n0twin.json, mulan_<ds>_v11_n0_vs_n.json               the same, ds in corel5k bibtex corel16k enron
  santander_lgbm_v11_c2t60_{w_vs_n,w0_vs_n0,n0_vs_n,w0_vs_w}.json       fixed mode at cap 2 / 60 trees (supplement only)
  instacart_v11_c5.json                                                 fixed mode, W0_c5 against N_c5
Outputs (--out <dir>): crossed_numbers.tex (macros \\nXc...), tab_crossed_supp.tex, tab_crossed_did_supp.tex,
crossed_summary.md, crossed_display.json (everything above as data).

    python scripts/make_crossed_display.py --in <dir> --out <dir>
    python scripts/make_crossed_display.py --mock <dir>     # synthetic analysis files, then the display (no data)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from factorial_calsel import keep_verdict  # noqa: E402  (C49: the registered keep rule on two category strings)

SETTINGS = (("santander_lgbm", "Santander LightGBM", "SantLgbm"), ("santander_xgb", "Santander XGBoost", "SantXgb"),
            ("mulan_corel5k", "corel5k", "Corelfive"), ("mulan_bibtex", "bibtex", "Bibtex"), ("mulan_corel16k", "corel16k", "Corelsixteen"),
            ("mulan_enron", "enron", "Enron"), ("mulan_bookmarks", "bookmarks", "Bookmarks"))
# the plan whose analysis files hold each setting (PREREG_v11 for five; PREREG_v12 (a) bookmarks; PREREG_v13 (b) Santander XGBoost)
FILE_TAG = {"mulan_bookmarks": "v12", "santander_xgb": "v13"}
BUDGETS = ("B60", "Bstar")
METRICS = {"map": "map_at_k", "rare": "rare_tercile_recall_at_k"}
KEEP_BUDGET = "Bstar"
FIXED_CELL = ("w_vs_n", "w0_vs_n0", "n0_vs_n", "w0_vs_w")
# the registered predicates (make_factorial_display.PREDICATE, C45), subject: the arm in the weighted role
PREDICATE = {
    "R1": "trailed {twin} in every draw",
    "R4": "trailed {twin} in every draw",
    "R3": "stayed within the margin of {twin} in every draw",
    "R2": "led {twin} in every draw",
    "R5": "trailed or led {twin} depending on the draw",
    "R5+": "trailed {twin} in every draw, by at most the margin at the median",
    "R5-": "led {twin} in every draw, by at most the margin at the median",
    "incomplete": "was analysed in too few draws against {twin}",
}
NUMBER_WORDS = {0: "none", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven"}


def code_of(summary: dict | None) -> str:
    """'R2 weighted advantage' -> 'R2'; R5 with every draw on one side -> 'R5+' / 'R5-'; missing -> 'incomplete'."""
    if not summary or "decision" not in summary:
        return "incomplete"
    cat = summary["decision"]["category"]
    if not cat.startswith("R"):
        return "incomplete"
    code = cat.split()[0]
    if code == "R5":
        vals = summary.get("values") or []
        if vals and all(v > 0 for v in vals):
            return "R5+"
        if vals and all(v < 0 for v in vals):
            return "R5-"
    return code


def base(code: str) -> str:
    return code[:2] if code.startswith("R5") else code


def load(d: Path, name: str) -> dict | None:
    p = d / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def cell_summary(res: dict | None, budget: str, arm: str, metric: str, cmp: str = "own") -> dict | None:
    try:
        return res["summaries"][budget][arm][cmp][METRICS[metric]]
    except (KeyError, TypeError):
        return None


def selection_of(res: dict | None, role: str) -> dict:
    out = {}
    for b in BUDGETS:
        try:
            s = res["selection"][role][b]
            out[b] = {"cap": s["cap"], "trees": int(s["checkpoint"])}
        except (KeyError, TypeError):
            out[b] = None
    return out


def setting_block(d: Path, key: str, n0_root: Path | None = None) -> dict:
    tag = FILE_TAG.get(key, "v11")
    twin = load(d, f"{key}_{tag}_n0twin.json")   # W0 (role w0) against N0 (role n)
    vsn = load(d, f"{key}_{tag}_n0_vs_n.json")    # N0 (role w0) against N (role n)
    blk: dict = {"complete": twin is not None and vsn is not None and not twin.get("missing_cells") and not vsn.get("missing_cells"),
                 "n0_selection": selection_of(twin, "n"), "w0_selection": selection_of(twin, "w0"), "n_selection": selection_of(vsn, "n")}
    for tag, res in (("w0_vs_n0", twin), ("n0_vs_n", vsn), ("w_vs_n0", twin)):
        arm = "w" if tag == "w_vs_n0" else "w0"
        blk[tag] = {b: {m: {"code": code_of(cell_summary(res, b, arm, m)), "median": (cell_summary(res, b, arm, m) or {}).get("median"),
                            "values": (cell_summary(res, b, arm, m) or {}).get("values")} for m in METRICS} for b in BUDGETS}
    km, kr = blk["w0_vs_n0"][KEEP_BUDGET]["map"]["code"], blk["w0_vs_n0"][KEEP_BUDGET]["rare"]["code"]
    blk["keep_vs_n0"] = keep_verdict(base(km) if km != "incomplete" else "incomplete", base(kr) if kr != "incomplete" else "incomplete") if blk["complete"] else "undecided"
    blk["first_tree_constant"] = first_tree_counts(blk["n0_selection"], n0_root)
    return blk


def first_tree_counts(sel: dict, n0_root: Path | None) -> dict:
    """Plan section 3: labels whose first tree from margin 0 was constant, in N0's selected full-data configuration
    (the trainers record it per label in run_meta.json); {} without the N0 root."""
    out = {}
    if n0_root is None:
        return out
    for b, c in sel.items():
        if c is None:
            continue
        meta = n0_root / f"fx_n0_c{c['cap']}_full" / "run_meta.json"
        if meta.exists():
            per = json.loads(meta.read_text(encoding="utf-8"))["per_label"]
            flags = [r.get("first_tree_constant") for r in per if not r.get("constant", False)]
            out[b] = {"cap": c["cap"], "n_constant": sum(bool(f) for f in flags), "n_labels": len(flags), "recorded": all(f is not None for f in flags)}
    return out


def instacart_block(d: Path) -> dict:
    res = load(d, "instacart_v11_c5.json")
    blk = {"complete": res is not None and not res.get("missing_cells")}
    blk["w0_vs_n"] = {m: {"code": code_of(cell_summary(res, "fixed", "w0", m)), "median": (cell_summary(res, "fixed", "w0", m) or {}).get("median"),
                          "values": (cell_summary(res, "fixed", "w0", m) or {}).get("values")} for m in METRICS}
    km, kr = blk["w0_vs_n"]["map"]["code"], blk["w0_vs_n"]["rare"]["code"]
    blk["keep"] = keep_verdict(base(km), base(kr)) if blk["complete"] else "undecided"
    return blk


def fixed_cell_block(d: Path) -> dict:
    out = {}
    for tag in FIXED_CELL:
        res = load(d, f"santander_lgbm_v11_c2t60_{tag}.json")
        arm = "w" if tag == "w_vs_n" else "w0"
        per = {}
        if res is not None:
            for draw in res["draws"]:
                blkd = res["per_draw"][draw]["fixed"][arm]["own"]
                # the analysis reports twin minus weighted-role arm; the display prints weighted-role minus twin
                per[draw] = {"map": -blkd["delta_map"]["point"], "rare": -blkd["delta_rare"]["point"]}
        out[tag] = per
    did = {}
    if out["w_vs_n"] and out["w0_vs_n0"]:
        for draw in out["w_vs_n"]:
            if draw in out["w0_vs_n0"]:
                did[draw] = {m: out["w0_vs_n0"][draw][m] - out["w_vs_n"][draw][m] for m in METRICS}
    out["did"] = did
    return out


def join_names(names: list[str]) -> str:
    if len(names) <= 1:
        return "".join(names)
    return ", ".join(names[:-1]) + " and " + names[-1]


def sentences(blocks: dict, ic: dict) -> dict[str, str]:
    done = [(lab, blocks[k]) for k, lab, _ in SETTINGS if blocks[k]["complete"]]
    kept = [lab for lab, b in done if b["keep_vs_n0"] == "kept"]
    twin = [lab for lab, b in done if b["keep_vs_n0"] == "twin"]
    s: dict[str, str] = {}
    lead = f"With that twin tuned like every other arm ({NUMBER_WORDS.get(len(done), str(len(done)))} settings, planned after the results)"
    if not done:
        s["Keep"] = ""
    elif not kept:
        s["Keep"] = f"{lead}, the rule kept it over the weight in every setting." if len(done) == len(SETTINGS) else f"{lead}, the rule kept it over the weight on {join_names([lab for lab, _ in done])} (the other settings incomplete)."
    elif not twin:
        s["Keep"] = f"{lead}, the rule kept the weight over it on {join_names(kept)}."
    else:
        s["Keep"] = f"{lead}, the rule kept the weight over it on {join_names(kept)} and kept it on {join_names(twin)}."
    # the Limitations' compact form (both parts; empty parts dropped)
    parts = []
    if len(done) == len(SETTINGS):
        parts.append(f"tunes that twin like every other arm on {NUMBER_WORDS.get(len(done), str(len(done)))} settings, where the rule kept the weight " + ("nowhere" if not kept else f"on {join_names(kept)} only"))
    if ic["complete"]:
        parts.append("caps Instacart's twin at 5, where the rule keeps " + {"twin": "the twin", "kept": "the weight"}[ic["keep"]])
    s["Limit"] = ("an extension planned after the results " + ", and ".join(parts)) if parts else ""
    # the Conclusion's clauses (free prose around them; empty when the extension is incomplete)
    if len(done) == len(SETTINGS):
        nw = NUMBER_WORDS.get(len(done), str(len(done)))
        s["ConclusionNzero"] = (f"; with that twin tuned like every other arm ({nw} settings, planned after the results) the rule kept the weight nowhere"
                                if not kept else f"; with that twin tuned like every other arm ({nw} settings, planned after the results) the rule kept the weight on {join_names(kept)} only")
    else:
        s["ConclusionNzero"] = ""
    s["ConclusionIc"] = ("" if not ic["complete"] else
                         {"twin": " With both arms capped at 5 (planned after the results), the rule keeps the twin on Instacart.",
                          "kept": " With both arms capped at 5 (planned after the results), the rule still keeps the weight on Instacart."}[ic["keep"]])
    if ic["complete"]:
        p = PREDICATE[ic["w0_vs_n"]["map"]["code"]].format(twin="the twin")
        pr = PREDICATE[ic["w0_vs_n"]["rare"]["code"]].format(twin="the twin")
        verdict = {"kept": "the rule keeps the weight there", "twin": "the rule keeps the twin there"}[ic["keep"]]
        s["Instacart"] = f"With both arms capped at 5 (five draws, planned after the results), W0 {p} on MAP@7 and {pr} on rare-tercile recall@7; {verdict}."
    else:
        s["Instacart"] = ""
    return s


def tex_escape(t: str) -> str:
    return t.replace("%", r"\%").replace("&", r"\&").replace("_", r"\_")


def macro_name(*parts: str) -> str:
    return "nXc" + "".join(parts)


def write_outputs(blocks: dict, ic: dict, fixed: dict, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    sents = sentences(blocks, ic)
    lines = ["% generated by scripts/make_crossed_display.py (PREREG_v11); do not edit"]
    for k, lab, tag in SETTINGS:
        b = blocks[k]
        lines.append(rf"\newcommand{{\{macro_name(tag, 'Keep')}}}{{{b['keep_vs_n0']}}}")
        for bud in BUDGETS:
            sel = b["n0_selection"][bud]
            cell = '--' if sel is None else 'c{}/{}'.format(sel['cap'], sel['trees'])  # Python 3.10: no nested quotes in f-strings
            lines.append(rf"\newcommand{{\{macro_name(tag, 'NzeroCell', 'Bsixty' if bud == 'B60' else 'Bstar')}}}{{{cell}}}")
            for m in METRICS:
                for cmp, ctag in (("w0_vs_n0", "WzeroNzero"), ("n0_vs_n", "NzeroN")):
                    lines.append(rf"\newcommand{{\{macro_name(tag, ctag, 'Bsixty' if bud == 'B60' else 'Bstar', m.capitalize())}}}{{{b[cmp][bud][m]['code']}}}")
    for k, lab, tag in SETTINGS:  # plan section 3: labels with a constant first tree at N0's B* configuration (run_meta record)
        ft = blocks[k]["first_tree_constant"].get("Bstar")
        if ft and ft["recorded"]:
            lines.append(rf"\newcommand{{\{macro_name(tag, 'FirstTreeConstBstar')}}}{{{ft['n_constant']} of {ft['n_labels']}}}")
            lines.append(rf"\newcommand{{\{macro_name(tag, 'NzeroCapBstar')}}}{{{ft['cap']}}}")
    n_done = sum(blocks[k]["complete"] for k, _, _ in SETTINGS)
    n_kept = sum(blocks[k]["keep_vs_n0"] == "kept" for k, _, _ in SETTINGS)
    lines += [rf"\newcommand{{\nXcSettingsDone}}{{{NUMBER_WORDS[n_done]}}}", rf"\newcommand{{\nXcSettingsKept}}{{{NUMBER_WORDS[n_kept]}}}",
              rf"\newcommand{{\nXcIcKeep}}{{{ic['keep']}}}",
              rf"\newcommand{{\nXcIcMap}}{{{ic['w0_vs_n']['map']['code']}}}", rf"\newcommand{{\nXcIcRare}}{{{ic['w0_vs_n']['rare']['code']}}}"]
    med = ic["w0_vs_n"]["map"]["median"]
    lines.append(rf"\newcommand{{\nXcIcMapMedian}}{{{'--' if med is None else f'{-med:+.3f}'}}}")  # weighted minus twin
    for key, text in sents.items():
        lines.append(rf"\newcommand{{\nXc{key}Sentence}}{{{tex_escape(text)}}}")
    (out / "crossed_numbers.tex").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    # supplement table: one row per setting
    def cell(b: dict, cmp: str, bud: str, m: str) -> str:
        c = b[cmp][bud][m]
        return c["code"] if c["median"] is None else f"{c['code']} ({(0.0 - c['median']) + 0.0:+.4f})"
    rows = [r"\begin{tabular}{@{}llllll@{}}", r"\toprule",
            r"Setting & N0$^*$ cell (B60; B$^*$) & W0 vs N0$^*$ B60 (MAP; rare) & W0 vs N0$^*$ B$^*$ (MAP; rare) & Kept & N0$^*$ vs N B$^*$ (MAP; rare) \\", r"\midrule"]
    for k, lab, _ in SETTINGS:
        b = blocks[k]
        cells = "; ".join("--" if b["n0_selection"][x] is None else f"c{b['n0_selection'][x]['cap']}/{b['n0_selection'][x]['trees']}" for x in BUDGETS)
        rows.append(f"{lab} & {cells} & {cell(b, 'w0_vs_n0', 'B60', 'map')}; {cell(b, 'w0_vs_n0', 'B60', 'rare')} & "
                    f"{cell(b, 'w0_vs_n0', 'Bstar', 'map')}; {cell(b, 'w0_vs_n0', 'Bstar', 'rare')} & {b['keep_vs_n0']} & "
                    f"{cell(b, 'n0_vs_n', 'Bstar', 'map')}; {cell(b, 'n0_vs_n', 'Bstar', 'rare')} \\\\")
    icm, icr = ic["w0_vs_n"]["map"], ic["w0_vs_n"]["rare"]
    rows.append(r"\midrule")
    rows.append(f"Instacart (cap 5, 60 trees) & fixed & \\multicolumn{{2}}{{l}}{{W0 vs N: {icm['code']}; {icr['code']}}} & {ic['keep']} & -- \\\\")
    rows += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_crossed_supp.tex").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")

    did = [r"\begin{tabular}{@{}lrrrrr@{}}", r"\toprule", r"Draw & W$-$N & W0$-$N0 & N0$-$N & W0$-$W & (W0$-$N0)$-$(W$-$N) \\", r"\midrule"]
    for m, mlab in (("map", "MAP@7"), ("rare", "rare-tercile recall@7")):
        did.append(rf"\multicolumn{{6}}{{l}}{{{mlab}, cap 2, 60 trees, calibrated}} \\")
        draws = sorted(fixed["did"]) or sorted(fixed["w_vs_n"])
        for dr in draws:
            vals = [fixed[t].get(dr, {}).get(m) for t in FIXED_CELL] + [fixed["did"].get(dr, {}).get(m)]
            did.append(dr + " & " + " & ".join("--" if v is None else f"{v:+.4f}" for v in vals) + r" \\")
    did += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_crossed_did_supp.tex").write_text("\n".join(did) + "\n", encoding="utf-8", newline="\n")

    data = {"settings": blocks, "instacart": ic, "fixed_cell": fixed, "sentences": sents}
    (out / "crossed_display.json").write_text(json.dumps(data, indent=2, sort_keys=True), encoding="utf-8", newline="\n")
    md = ["# PREREG_v11 display (generated)", "", "| Setting | complete | N0* B60 | N0* B* | W0 vs N0* B* MAP | rare | keep vs N0* | N0* vs N B* MAP | rare |", "|---|---|---|---|---|---|---|---|---|"]
    for k, lab, _ in SETTINGS:
        b = blocks[k]
        sel = ["--" if b["n0_selection"][x] is None else f"c{b['n0_selection'][x]['cap']}/{b['n0_selection'][x]['trees']}" for x in BUDGETS]
        md.append(f"| {lab} | {b['complete']} | {sel[0]} | {sel[1]} | {cell(b, 'w0_vs_n0', 'Bstar', 'map')} | {cell(b, 'w0_vs_n0', 'Bstar', 'rare')} | "
                  f"{b['keep_vs_n0']} | {cell(b, 'n0_vs_n', 'Bstar', 'map')} | {cell(b, 'n0_vs_n', 'Bstar', 'rare')} |")
    icm_med = '--' if icm['median'] is None else '{:+.4f}'.format(-icm['median'])  # Python 3.10: no nested quotes in f-strings
    md += ["", f"Instacart c5: complete {ic['complete']}, MAP {icm['code']} (median weighted minus twin {icm_med}), rare {icr['code']}, keep {ic['keep']}", ""]
    md += [f"- {k}: {v}" for k, v in sents.items()]
    md += ["", "First tree constant (N0's selected full-data configuration): " + "; ".join(f"{lab}: {blocks[k]['first_tree_constant']}" for k, lab, _ in SETTINGS)]
    (out / "crossed_summary.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")


def build(d: Path, out: Path, n0_roots: dict[str, Path] | None = None) -> dict:
    blocks = {k: setting_block(d, k, (n0_roots or {}).get(k)) for k, _, _ in SETTINGS}
    ic = instacart_block(d)
    fixed = fixed_cell_block(d)
    write_outputs(blocks, ic, fixed, out)
    return {"settings": blocks, "instacart": ic, "fixed_cell": fixed}


# ---- mock (synthetic analysis files; no data) ---------------------------------------------------------------------------

def _mock_summary(code: str, values: list[float]) -> dict:
    cat = {"R1": "R1 twin advantage", "R2": "R2 weighted advantage", "R3": "R3 equivalent", "R4": "R4 twin ahead", "R5": "R5 indeterminate"}[code]
    return {"values": values, "median": sorted(values)[2], "decision": {"category": cat}}


def _mock_selection_file(p: Path, code_map: str, code_rare: str, cells: dict) -> None:
    vals = {"R1": [0.01] * 5, "R2": [-0.01] * 5, "R3": [0.001, -0.001, 0.0, 0.002, -0.002], "R4": [0.006] * 5, "R5": [0.01, -0.01, 0.0, 0.02, -0.02]}
    summ = {b: {a: {"own": {"map_at_k": _mock_summary(code_map, vals[code_map]), "rare_tercile_recall_at_k": _mock_summary(code_rare, vals[code_rare])}} for a in ("w", "w0")} for b in BUDGETS}
    sel = {r: {b: {"cap": c[0], "checkpoint": c[1]} for b, c in zip(BUDGETS, cells[r], strict=True)} for r in cells}
    p.write_text(json.dumps({"summaries": summ, "selection": sel, "missing_cells": [], "draws": [f"h{i}" for i in range(5)]}), encoding="utf-8")


def _mock_fixed_file(p: Path, arm: str, code: str, shift: float) -> None:
    per = {f"h{i}": {"fixed": {arm: {"own": {"delta_map": {"point": shift + 0.001 * i}, "delta_rare": {"point": 2 * shift}}}}} for i in range(5)}
    summ = {"fixed": {arm: {"own": {"map_at_k": _mock_summary(code, [shift] * 5), "rare_tercile_recall_at_k": _mock_summary(code, [2 * shift] * 5)}}}}
    p.write_text(json.dumps({"summaries": summ, "per_draw": per, "draws": [f"h{i}" for i in range(5)], "missing_cells": []}), encoding="utf-8")


def mock(root: Path) -> dict:
    d = root / "in"
    d.mkdir(parents=True, exist_ok=True)
    cells = {"w0": (("5", 60), ("inf", 600)), "n": (("2", 60), ("1", 420)), "w": (("2", 60), ("2", 60))}
    for i, (k, _, _) in enumerate(SETTINGS):
        t = FILE_TAG.get(k, "v11")
        _mock_selection_file(d / f"{k}_{t}_n0twin.json", ("R3", "R3", "R2", "R1", "R5", "R3", "R3")[i], ("R5", "R3", "R3", "R3", "R3", "R1", "R3")[i], cells)
        _mock_selection_file(d / f"{k}_{t}_n0_vs_n.json", "R3", "R5", cells)
    for tag, arm, code, shift in (("w_vs_n", "w", "R1", 0.015), ("w0_vs_n0", "w0", "R3", 0.002), ("n0_vs_n", "w0", "R1", 0.006), ("w0_vs_w", "w0", "R2", -0.012)):
        _mock_fixed_file(d / f"santander_lgbm_v11_c2t60_{tag}.json", arm, code, shift)
    _mock_fixed_file(d / "instacart_v11_c5.json", "w0", "R1", 0.016)
    return build(d, root / "out")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="inp", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--n0-root", action="append", default=[], help="setting=<N0 root> (e.g. santander_lgbm=<...>_v11_n0_all): first-tree counts")
    ap.add_argument("--mock", type=Path, help="write synthetic analysis files under <dir>/in and the display under <dir>/out")
    a = ap.parse_args()
    if a.mock:
        r = mock(a.mock)
        print((a.mock / "out" / "crossed_summary.md").read_text(encoding="utf-8"))
        return
    if a.inp is None or a.out is None:
        ap.error("--in and --out are required (or --mock)")
    roots = {k: Path(v) for k, _, v in (x.partition("=") for x in a.n0_root)}
    build(a.inp, a.out, roots)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
