"""Table 3 prototypes (2026-09-25/26): numeric replacements for the verdict matrix of draft 13 (d13 627d2d7).

HYPOTHETICAL MOCK VALUES ONLY. Inputs are the synthetic analysis files of the page-fit mocks
(C:/dev/capsel_run_2026-09-24/d13_2026-09-25/mocks/<case>/inputs, written by scripts/make_factorial_display.py --mock).
Those mocks plant per-draw DIFFERENCES (twin minus weighted arm) only; their arm-level scores come from a synthetic
12-label template and do not match the planted differences. The arm-level scores printed here are therefore built as
    twin(draw)  = TWIN_LEVEL[setting] + JITTER[draw]            (invented constants below, not derived from any result)
    arm(draw)   = twin(draw) - planted difference(draw)         (the mock's own per-draw difference)
    N0(draw)    = W0(draw) + planted difference of W0 vs N0     (Instacart, PREREG_v6 (b))
so every printed category equals the one the registered categorize() gives on the mock (read_cell re-derives it).
No sealed path is read.

Writes into <out>/<case>/:
  tab_t3_v1_body.tex   V1 numeric main table: settings x arms (N, W, W0) at B*, MAP@7 and rare recall, mean_sd,
                       bold = highest mean, category marks (symbols), B60 marks, kept columns
  tab_t3_v2_body.tex   V2 hybrid: V1 with the category codes R1..R5 as the marks
  tab_t3_v4_body.tex   V4 numbered arm rows x setting columns (accepted-paper orientation), N0 and the milder weight
                       as rows, marks against row (1), B60 and kept as rows
  fig_t3_v3_verdicts.pdf/.png   V3: the draft-13 verdict matrix with the median d printed under each word
  fig_t3_map_sym.pdf/.png       Fig. 3 with its category boxes relabelled to V1/V4's symbols, no verdict column
  fig_t3_map_code.pdf/.png      Fig. 3 with its category boxes relabelled to V2's codes, no verdict column
usage: python make_t3_prototypes.py [case ...]   (default: every case under the d13 mocks)
"""
from __future__ import annotations

import copy
import inspect
import statistics
import sys
from dataclasses import replace
from pathlib import Path

WT = Path("C:/dev/capsel_run_2026-09-24/table3_2026-09-25/wt")
MOCKS = Path("C:/dev/capsel_run_2026-09-24/d13_2026-09-25/mocks")
OUT = Path("C:/dev/capsel_run_2026-09-24/table3_2026-09-25/gen")
sys.path.insert(0, str(WT / "scripts"))
import make_factorial_display as D  # noqa: E402  (the worktree's copy, at 627d2d7)

# ---- HYPOTHETICAL levels (invented for layout only; they are not results and were not derived from any) ----------
TWIN_MAP = {"santander_lgbm": 0.612, "santander_xgb": 0.604, "mulan_corel5k": 0.284, "mulan_bibtex": 0.457,
            "mulan_corel16k": 0.318, "mulan_enron": 0.561, "mulan_bookmarks": 0.347, "instacart": 0.253}
TWIN_RARE = {"santander_lgbm": 0.62, "santander_xgb": 0.61, "mulan_corel5k": 0.21, "mulan_bibtex": 0.38,
             "mulan_corel16k": 0.24, "mulan_enron": 0.33, "mulan_bookmarks": 0.27, "instacart": 0.19}
JITTER = (0.0021, -0.0013, 0.0004, -0.0018, 0.0009)  # per draw h0..h4 (rare: x6)

ARMS = D.ARMS  # ("w", "w0")
BSTAR, B60, FIXED, PRIMARY = "Bstar", "B60", D.FIXED, D.PRIMARY
IC = D.INSTACART.key
SYM = {"R1": r"\blacktriangledown", "R4": r"\triangledown", "R2": r"\blacktriangle", "R3": r"\approx", "R5": r"\diamond"}
SYM_UNI = {"R1": "▼", "R4": "▽", "R2": "▲", "R3": "≈", "R5+": "◇", "R5": "◇", "R5-": "◇", "incomplete": "inc."}
CODE_UNI = {"R1": "R1", "R4": "R4", "R2": "R2", "R3": "R3", "R5+": "R5", "R5": "R5", "R5-": "R5", "incomplete": "inc."}
DASH = r"\mbox{--}"


def load(case: str):
    inp = MOCKS / case / "inputs"
    results, _ = D.load_results(inp, {})
    v6, _ = D.load_v6(inp, {})
    cells = D.collect(results)
    lay = D.layout_of_cells(cells)
    cells.update(D.collect_v6(v6))
    kept = D.keep_verdicts(cells, lay)
    mild = D.mild_verdicts(cells) if D.MILD_KEY in cells else None
    return cells, lay, kept, mild


# ---- hypothetical arm levels --------------------------------------------------------------------------------------
def twin_levels(key: str, metric: str, draws: list[int]) -> dict[int, float]:
    base = (TWIN_MAP if metric == "map" else TWIN_RARE)[key]
    k = 1.0 if metric == "map" else 6.0
    return {d: base + k * JITTER[d] for d in draws}


def arm_levels(key: str, metric: str, c: D.Cell) -> dict[int, float]:
    tw = twin_levels(key, metric, c.draws)
    return {d: tw[d] - p for d, p in zip(c.draws, c.points)}


def mean_sd(v: dict[int, float]) -> tuple[float | None, float | None]:
    xs = list(v.values())
    if not xs:
        return None, None
    return statistics.fmean(xs), (statistics.stdev(xs) if len(xs) > 1 else None)


def fmt(x: float, nd: int) -> str:
    s = f"{x:.{nd}f}"
    return s.replace("0.", ".", 1) if s.startswith("0.") else s


def num(x: float | None, sd: float | None, nd: int, mark: str = "", bold: bool = False, with_sd: bool = True) -> str:
    """$.579^{mark}_{.004}$; bold the mean only."""
    if x is None:
        return DASH
    m = fmt(x, nd)
    m = r"\mathbf{" + m + "}" if bold else m
    sup = "^{" + mark + "}" if mark else ""
    sub = "_{" + fmt(sd, nd) + "}" if (with_sd and sd is not None) else ""
    return "$" + m + sup + sub + "$"


def sym(c: D.Cell) -> str:
    return SYM.get(c.code, "")


def code(c: D.Cell) -> str:
    return r"\mathrm{" + c.code + "}" if c.code in SYM else ""


def bold_set(vals: dict[str, float | None], nd: int) -> set[str]:
    shown = {k: round(v, nd) for k, v in vals.items() if v is not None}
    if not shown:
        return set()
    top = max(shown.values())
    return {k for k, v in shown.items() if v == top}


def kept_cell(verdicts, key, arm_mark=D.KEEP_ARM_MARK) -> str:
    if verdicts is None or key not in verdicts:
        return DASH
    return D.keep_cell(verdicts, key, arm_mark)


def b60_pair(cells_s: dict, a: str, marker, small: bool = False) -> str:
    cm, cr = cells_s.get((a, B60, PRIMARY, "map")), cells_s.get((a, B60, PRIMARY, "rare"))
    if cm is None:
        return DASH
    def one(c):
        return "inc." if c.code == "incomplete" else "$" + marker(c) + "$"
    txt = one(cm) + "/" + one(cr)
    return r"{\scriptsize " + txt + "}" if small else txt


def reduced_suffix(cs: list[D.Cell]) -> str:
    ns = {c.n for c in cs if c.code != "incomplete"}
    return (r"\textsuperscript{(" + str(min(ns)) + ")}") if ns and min(ns) < D.REGISTERED_DRAWS else ""


# ---- V1 / V2: settings as rows --------------------------------------------------------------------------------
def rows_numeric(cells, lay, kept, mild, marker, with_sd=True, b60_small=False):
    """Body rows of V1/V2 (list of (kind, text))."""
    out = []
    ncol = 1 + 3 + 3 + 2 + 1 + (1 if mild is not None else 0)

    def block(key: str, budget: str, twin_override: dict[str, dict[int, float]] | None = None, arms=ARMS, ref_cells=None):
        """(cells for N, W, W0) per metric at `budget`; returns 6 strings."""
        cs = cells[key] if ref_cells is None else ref_cells
        res = []
        for m, nd in (("map", 3), ("rare", 2)):
            arm_c = {a: cs.get((a, budget, PRIMARY, m)) for a in ARMS}
            draws = sorted({d for c in arm_c.values() if c is not None and c.code != "incomplete" for d in c.draws})
            tw = twin_override[m] if twin_override else twin_levels(key, m, draws)
            means = {"n": mean_sd(tw)}
            for a in ARMS:
                c = arm_c[a]
                if a not in arms or c is None or c.code == "incomplete":
                    means[a] = (None, None)
                else:
                    lv = {d: tw[d] - p for d, p in zip(c.draws, c.points)}
                    means[a] = mean_sd(lv)
            bold = bold_set({k: v[0] for k, v in means.items()}, nd)
            res.append(num(*means["n"], nd, bold="n" in bold, with_sd=with_sd) if draws else DASH)
            for a in ARMS:
                c = arm_c[a]
                if a not in arms or c is None:
                    res.append(DASH)
                elif c.code == "incomplete":
                    res.append("inc.")
                else:
                    res.append(num(*means[a], nd, marker(c), bold=a in bold, with_sd=with_sd))
        return res

    def row(label, key, cells_row, extra):
        return label + " & " + " & ".join(cells_row + extra) + r" \\"

    for i, s in enumerate(lay.settings):
        if s.key == "santander_lgbm":
            out.append(r"\multicolumn{" + str(ncol) + r"}{@{}l}{Santander} \\")
        if s.key == "mulan_corel5k":
            out.append(r"\midrule")
        cs = cells[s.key]
        red = reduced_suffix([c for c in cs.values()])
        label = (r"\quad " + s.name.split(" ", 1)[1]) if s.key.startswith("santander") else s.name
        if all(c.code == "incomplete" for k, c in cs.items() if k[2] == PRIMARY):
            kept_txt = [kept_cell(kept, s.key)] + ([kept_cell(mild, s.key)] if mild is not None else [])
            out.append(label + r" & \multicolumn{8}{c}{fewer than three draws: incomplete} & " + " & ".join(kept_txt) + r" \\")
            continue
        body = block(s.key, BSTAR)
        extra = [b60_pair(cs, "w", marker, b60_small), b60_pair(cs, "w0", marker, b60_small), kept_cell(kept, s.key)]
        if mild is not None:
            extra.append(kept_cell(mild, s.key))
        out.append(row(label + red, s.key, body, extra))
    # Instacart: its one cell (uncapped, 60 trees) against N; then W0 against N0 when analysed
    out.append(r"\midrule")
    out.append(r"\multicolumn{" + str(ncol) + r"}{@{}l}{Instacart, one cell: no cap, 60 trees} \\")
    ic = cells[IC]
    ic_cells = {(a, BSTAR, PRIMARY, m): ic[(a, FIXED, PRIMARY, m)] for a in lay.ic_arms for m in ("map", "rare")}
    red = reduced_suffix(list(ic_cells.values()))
    body = block(IC, BSTAR, arms=lay.ic_arms, ref_cells=ic_cells)
    extra = [DASH, DASH, kept_cell(kept, IC)] + ([DASH] if mild is not None else [])
    out.append(row(r"\quad twin N" + red, IC, body, extra))
    if D.N0_KEY in cells:
        n0 = cells[D.N0_KEY]
        tw_over = {}
        w0_cells = {}
        for m in ("map", "rare"):
            cw0, cn0 = ic[("w0", FIXED, PRIMARY, m)], n0[("w0", FIXED, PRIMARY, m)]
            w0 = arm_levels(IC, m, cw0)
            tw_over[m] = {d: w0[d] + p for d, p in zip(cn0.draws, cn0.points) if d in w0}
            w0_cells[("w0", BSTAR, PRIMARY, m)] = cn0
        body = block(IC, BSTAR, twin_override=tw_over, arms=("w0",), ref_cells=w0_cells)
        extra = [DASH, DASH, DASH] + ([DASH] if mild is not None else [])
        out.append(row(r"\quad twin N0", IC, body, extra))
    return out


def write_numeric(path: Path, cells, lay, kept, mild, marker, sep="2.0pt", b60_small=False):
    mildcol = mild is not None
    cols = "@{}l" + "ccc" + "ccc" + "cc" + "c" + ("c" if mildcol else "") + "@{}"
    last = 11 if mildcol else 10
    L = [
        "% AUTO-GENERATED by table3_2026-09-25/make_t3_prototypes.py from HYPOTHETICAL mock values (page-fit prototype).",
        r"\begingroup\setlength{\tabcolsep}{" + sep + r"}\footnotesize",
        r"\begin{tabular}{" + cols + "}",
        r"\toprule",
        r" & \multicolumn{3}{c}{$\mapseven$, B$^{*}$} & \multicolumn{3}{c}{rare recall@7, B$^{*}$} & \multicolumn{2}{c}{B60}"
        + r" & \multicolumn{" + ("2" if mildcol else "1") + r"}{c}{kept} \\",
        r"\cmidrule(lr){2-4}\cmidrule(lr){5-7}\cmidrule(lr){8-9}\cmidrule(l){10-" + str(last) + "}",
        r" & N & W & W0 & N & W & W0 & W & W0 & $n_-/n_+$" + (r" & $\sqrt{\cdot}$" if mildcol else "") + r" \\",
        r"\midrule",
    ]
    L += rows_numeric(cells, lay, kept, mild, marker, b60_small=b60_small)
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


# ---- V4: numbered arm rows x setting columns ---------------------------------------------------------------------
V4_MILD_ROWS = False  # True: the milder weight's numbers as rows Wh / W0h (too tall for a top float; measured 2026-09-26)
V4_SD = False  # the sd over the draws as a subscript (True: 56-64 pt too wide with 8 setting columns, measured 2026-09-26)
V4_HEAD = {"santander_lgbm": "LightGBM", "santander_xgb": "XGBoost", "mulan_corel5k": "corel5k", "mulan_bibtex": "bibtex",
           "mulan_corel16k": "corel16k", "mulan_enron": "enron", "mulan_bookmarks": "bookmarks", "instacart": r"one cell$^{\ddagger}$"}


def write_v4(path: Path, cells, lay, kept, mild, sep="1.4pt", with_sd=None):
    """Rows: per utility the arms N, W, W0 (and N0) numbered (1), (2), ...; then W and W0's B60 categories; then the
    kept arm for each weight. Columns: the settings, Instacart's one cell last. The block's name stands in a first
    column (one word per row), so no row is spent on it."""
    with_sd = V4_SD if with_sd is None else with_sd
    cols = [s for s in lay.settings] + [D.INSTACART]
    has_mild = D.MILD_KEY in cells
    has_n0 = D.N0_KEY in cells
    nc = len(cols)
    L = [
        "% AUTO-GENERATED by table3_2026-09-25/make_t3_prototypes.py from HYPOTHETICAL mock values (page-fit prototype).",
        r"\begingroup\setlength{\tabcolsep}{" + sep + r"}\footnotesize",
        r"\begin{tabular}{@{}ll" + "c" * nc + "@{}}",
        r"\toprule",
        r" & & \multicolumn{2}{c}{Santander} & \multicolumn{" + str(nc - 3) + r"}{c}{benchmarks (LightGBM)} & Instacart \\",
        r"\cmidrule(lr){3-4}\cmidrule(lr){5-" + str(nc + 1) + r"}\cmidrule(l){" + str(nc + 2) + "-" + str(nc + 2) + "}",
        " & & " + " & ".join(r"{\scriptsize " + V4_HEAD[s.key] + "}" + reduced_suffix(list(cells[s.key].values())) for s in cols) + r" \\",
        r"\midrule",
    ]
    arm_rows = [("n", "N"), ("w", "W"), ("w0", "W0")]
    if has_mild and V4_MILD_ROWS:
        arm_rows += [("wh", "Wh"), ("w0h", "W0h")]
    if has_n0:
        arm_rows += [("n0", "N0")]
    rownum = 0

    def emit(names: list[str], rows: list[tuple[str, list[str]]]) -> None:
        for i, (lab, txt) in enumerate(rows):
            L.append((names[i] if i < len(names) else "") + " & " + lab + " & " + " & ".join(txt) + r" \\")

    def cell_of(s, tag, m):
        if s is D.INSTACART:
            ic = cells[IC]
            return ic[(tag, FIXED, PRIMARY, m)] if tag in ("w", "w0") and tag in lay.ic_arms else None
        if tag in ("w", "w0"):
            return cells[s.key][(tag, BSTAR, PRIMARY, m)]
        if tag in ("wh", "w0h") and has_mild and s.key in cells[D.MILD_KEY]:
            return cells[D.MILD_KEY][s.key][({"wh": "w", "w0h": "w0"}[tag], BSTAR, PRIMARY, m)]
        return None

    blocks = (("map", 3, [r"$\mapseven$"]), ("rare", 2, ["rare", "recall@7"]))
    for bi, (m, nd, names) in enumerate(blocks):
        lv: dict[str, dict[str, tuple]] = {}
        for s in cols:
            per = {}
            arm_c = {t: cell_of(s, t, m) for t, _ in arm_rows if t not in ("n", "n0")}
            draws = sorted({d for c in arm_c.values() if c is not None and c.code != "incomplete" for d in c.draws})
            tw = twin_levels(s.key, m, draws)
            per["n"] = (mean_sd(tw), None) if draws else ((None, None), None)
            for t, c in arm_c.items():
                if c is None:
                    per[t] = ((None, None), None)
                elif c.code == "incomplete":
                    per[t] = ((None, None), c)
                else:
                    per[t] = (mean_sd({d: tw[d] - p for d, p in zip(c.draws, c.points)}), c)
            if s is D.INSTACART and has_n0:
                cn0 = cells[D.N0_KEY][("w0", FIXED, PRIMARY, m)]
                w0 = arm_levels(IC, m, cells[IC][("w0", FIXED, PRIMARY, m)])
                per["n0"] = (mean_sd({d: w0[d] + p for d, p in zip(cn0.draws, cn0.points) if d in w0}), cn0)
            else:
                per["n0"] = ((None, None), None)
            lv[s.key] = per
        first = rownum + 1
        n0_row = first + len(arm_rows) - 1
        rows = []
        for t, lab in arm_rows:
            rownum += 1
            txt = []
            for s in cols:
                per = lv[s.key]
                bold = bold_set({k: v[0][0] for k, v in per.items()}, nd)
                (mu, sd), c = per[t]
                if t in ("n", "n0"):
                    txt.append(num(mu, sd, nd, bold=t in bold, with_sd=with_sd) if mu is not None else DASH)
                    continue
                if c is not None and c.code == "incomplete":
                    txt.append("inc.")
                    continue
                if mu is None:
                    txt.append(DASH)
                    continue
                mark = sym(c) if c is not None else ""
                if s is D.INSTACART and t == "w0" and has_n0:
                    cn0 = cells[D.N0_KEY][("w0", FIXED, PRIMARY, m)]
                    # the comparison with N0 as a subscript mark naming its row (the sd slot is free without sd)
                    sub = SYM.get(cn0.code, "") + r"\text{(" + str(n0_row) + ")}"
                    m_txt = num(mu, None, nd, mark, bold=t in bold, with_sd=False)
                    txt.append(m_txt[:-1] + "_{" + sub + "}$")
                    continue
                txt.append(num(mu, sd, nd, mark, bold=t in bold, with_sd=with_sd))
            rows.append((f"({rownum}) {lab}", txt))
        emit(names, rows)
        L.append(r"\midrule")
    rows = []
    for a, lab in (("w", "W"), ("w0", "W0")):
        rownum += 1
        rows.append((f"({rownum}) {lab}", [b60_pair(cells[s.key], a, sym) if s is not D.INSTACART else DASH for s in cols]))
    emit(["B60"], rows)
    L.append(r"\midrule")
    rows = []
    rownum += 1
    rows.append((f"({rownum}) $n_-/n_+$", [kept_cell(kept, s.key) for s in cols]))
    if mild is not None:
        rownum += 1
        rows.append((f"({rownum}) $\\sqrt{{\\cdot}}$", [kept_cell(mild, s.key) for s in cols]))
    emit(["kept"], rows)
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


# ---- V3: the verdict matrix with the median d under each word ----------------------------------------------------
V3_ROW, V3_CELL_H = 16.6, 15.6


def build_v3_draw():
    src = inspect.getsource(D.draw_verdicts)
    reps = [
        ("def draw_verdicts(", "def draw_verdicts_v3("),
        ('        h = VM_ROW if kind == "row" else VM_GROUP_ROW\n', '        h = V3_ROW if kind == "row" else VM_GROUP_ROW\n'),
        ("        y0 = yc - VM_CELL_H / 2\n", "        y0 = yc - V3_CELL_H / 2\n"),
        ("                    _box(ax, x0, y0, hw, VM_CELL_H, g)\n                    _word(ax, x0 + hw / 2, yc, g, FIG_PT)\n",
         "                    _box(ax, x0, y0, hw, V3_CELL_H, g)\n                    _word(ax, x0 + hw / 2, yc + 3.5, g, FIG_PT)\n"
         "                    if c.median is not None:\n"
         "                        _word(ax, x0 + hw / 2, yc - 3.7, replace(g, bold=False), FIG_PT, text=v3_median(c, m))\n"),
        ("                        _reduced_mark(ax, x0 + hw - 0.3, y0 + VM_CELL_H - 0.3, g)\n",
         "                        _reduced_mark(ax, x0 + hw - 0.3, y0 + V3_CELL_H - 0.3, g)\n"),
        ("                _box(ax, x0, y0, vw, VM_CELL_H, g, rounded=True)\n", "                _box(ax, x0, y0, vw, V3_CELL_H, g, rounded=True)\n"),
    ]
    for old, new in reps:
        assert src.count(old) == 1, old
        src = src.replace(old, new)
    ns = D.__dict__
    ns.update({"V3_ROW": V3_ROW, "V3_CELL_H": V3_CELL_H, "replace": replace, "v3_median": v3_median})
    exec(compile(src, "draw_verdicts_v3", "exec"), ns)
    return ns["draw_verdicts_v3"]


def v3_median(c: D.Cell, m: str) -> str:
    nd = 3 if m == "map" else 2
    s = f"{c.median:+.{nd}f}".replace("0.", ".", 1)
    return s.replace("-", "\u2212")


# ---- Fig. 3 relabelled ------------------------------------------------------------------------------------------
def draw_fig3(cells, out: Path, stem: str, labels: dict[str, str]):
    saved = D.GLYPH
    try:
        D.GLYPH = {k: replace(g, label=labels[k]) for k, g in saved.items()}
        return D.draw_figure(cells, out, stem, ("map",), verdicts=False)
    finally:
        D.GLYPH = saved


def main(cases: list[str]) -> None:
    draw_v3 = build_v3_draw()
    for case in cases:
        cells, lay, kept, mild = load(case)
        o = OUT / case
        o.mkdir(parents=True, exist_ok=True)
        write_numeric(o / "tab_t3_v1_body.tex", cells, lay, kept, mild, sym)
        write_numeric(o / "tab_t3_v2_body.tex", cells, lay, kept, mild, code, sep="1.5pt", b60_small=True)
        write_v4(o / "tab_t3_v4_body.tex", cells, lay, kept, mild)
        sz3 = draw_v3(cells, o, kept, mild, stem="fig_t3_v3_verdicts")
        s1 = draw_fig3(cells, o, "fig_t3_map_sym", SYM_UNI)
        s2 = draw_fig3(cells, o, "fig_t3_map_code", CODE_UNI)
        print(f"{case}: wrote {o} (V3 matrix {sz3} cm, Fig.3 symbols {s1} cm, codes {s2} cm)")


if __name__ == "__main__":
    main(sys.argv[1:] or sorted(p.name for p in MOCKS.iterdir() if p.is_dir()))
