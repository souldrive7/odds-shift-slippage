"""Tests of the numeric category table (the body's Table 2, deviation C55 (1)) and Supp. Table S-J (C55 (5)) of
scripts/make_factorial_display.py, on synthetic analysis outputs only (the display's --mock cases, built in a
temporary directory). No real array or result file is read.

What is checked: every mark equals the category the analysis JSON records (every primary and secondary cell of every
mock, read from the JSON files independently of the display's Cell); the "W0 vs N0" row's form (C55 (1)(f)); the
per-cell "(k)" and the incomplete mark; the kept columns against the JSON's verdicts; the milder weight's column;
Instacart's default-start slots with and without the W file; no bold and no sd; the median ln w_j from the label
counts and the prior-meta hash check; the refusals when levels and differences disagree; the --category-table switch;
and a pdflatex width test of the body inside a table* in llncs at \\scriptsize with \\tabcolsep 4pt.
"""

from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import math
import os
import re
import shutil
import statistics
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "make_factorial_display.py"
if not SCRIPT.is_file():
    pytest.skip("scripts/make_factorial_display.py is not part of this tree", allow_module_level=True)
if "make_factorial_display" in sys.modules:
    fd = sys.modules["make_factorial_display"]
else:
    _spec = importlib.util.spec_from_file_location("make_factorial_display", SCRIPT)
    fd = importlib.util.module_from_spec(_spec)
    sys.modules["make_factorial_display"] = fd
    _spec.loader.exec_module(fd)

CASES = ("clean", "incomplete", "r5_signs", "hybrid", "hybrid_split", "v6_same", "v6_diff", "reduced_cell")
# the mark of each category, written out here by hand from C55 (1)(b) and the spec (12_FIGURE_TABLE_PLAN section 3.2),
# independently of the generator's table
GLYPH = {"R1": r"\blacktriangledown", "R4": r"\triangledown", "R2": r"\blacktriangle", "R3": r"\approx",
         "R5": r"\diamond", "R5+": r"\diamond\!\downarrow", "R5-": r"\diamond\!\uparrow"}
DASH = r"\mbox{--}"
MKEY = {"map": ("map_at_k", "delta_map"), "rare": ("rare_tercile_recall_at_k", "delta_rare")}
KEEP = {"kept": {"w": "W", "w0": "W0"}, "twin": {"w": "N", "w0": "N"}, "undecided": {"w": "?", "w0": "?"}}


@pytest.fixture(scope="module")
def templates(tmp_path_factory):
    return fd.mock_templates(tmp_path_factory.mktemp("fxn_templates"))


def _build(work: Path, case: str, templates) -> dict:
    fd.write_inputs(fd.mock_results(case, work, templates), work / case / "inputs")
    return _render(work / case, work / case / "inputs")


def _render(out: Path, inputs: Path, **kw) -> dict:
    loaded, rec_in = fd.load_results(inputs, {})
    v6, v6_in = fd.load_v6(inputs, {})
    rec = fd.render(loaded, rec_in | v6_in, out, figures=False, v6=v6, **kw)
    return {"dir": out, "inputs": inputs, "loaded": loaded, "v6": v6, "record": rec,
            "json": {p.stem.removesuffix("_factorial"): json.loads(p.read_text(encoding="utf-8")) for p in sorted(inputs.glob("*_factorial.json"))}}


@pytest.fixture(scope="module")
def built(templates, tmp_path_factory):
    # These fixtures exercise the per-cell "(k)" placement (C55 (1)(b)'s letter); the module default is "comparison"
    # since the author's ruling of 2026-09-26, which test_default_k_placement_is_comparison checks.
    saved = fd.K_PLACEMENT
    fd.K_PLACEMENT = "cell"
    try:
        work = tmp_path_factory.mktemp("fxn_cases")
        out = {case: _build(work, case, templates) for case in CASES}
        # PREREG_v5 in force (bookmarks' file) without Instacart's W file: the W slots print as incomplete, never blank
        d = work / "no_w" / "inputs"
        shutil.copytree(out["hybrid_split"]["inputs"], d)
        (d / "instacart_w_factorial.json").unlink()
        out["no_w"] = _render(work / "no_w", d, instacart_w=True)
    finally:
        fd.K_PLACEMENT = saved
    return out


# ---- reading the rendered table back -----------------------------------------------------------------------------


def table_rows(text: str) -> dict[str, list[str]]:
    """{row label: cells} of a generated tabular (the rows ending in \\\\ that are not headers)."""
    return dict(_rows(text))


def _rows(text: str) -> list[tuple[str, list[str]]]:
    """(label, cells) of every body row of a generated tabular: the lines ending in \\\\ that are not header lines
    (which start with " &"); the rules and the environment lines end otherwise."""
    out = []
    for ln in text.splitlines():
        if ln.endswith(r" \\") and not ln.startswith(" &"):
            cells = ln[:-3].split(" & ")
            out.append((cells[0], cells[1:]))
    return out


MARK_AFTER_MEAN = re.compile(r"^\$(\d?\.\d+)\\,\{(\\[a-z]+(?:\\!\\[a-z]+)?)\}\$(\(\d\))?$")
MARK_ALONE = re.compile(r"^\$(\\[a-z]+(?:\\!\\[a-z]+)?)\$(\(\d\))?$")


def parse_slot(cell: str) -> tuple[float | None, str | None]:
    """(mean, mark) of an arm's cell: the mark as `\\glyph(k)`; ("inc.", "inc.") for an incomplete cell; (None, None) for an en dash."""
    if cell == DASH:
        return None, None
    if cell == "inc.":
        return "inc.", "inc."  # type: ignore[return-value]
    m = MARK_AFTER_MEAN.match(cell)
    if m:
        return float(m.group(1)), m.group(2) + (m.group(3) or "")
    m = MARK_ALONE.match(cell)
    if m:
        return None, m.group(1) + (m.group(2) or "")
    m = re.match(r"^\$(\d?\.\d+)\$$", cell)
    assert m, cell
    return float(m.group(1)), None


def parse_pair(cell: str) -> tuple[str, str]:
    """A B60 or S-J cell `X/Y`: each `$\\glyph(k)$` or inc."""
    if cell == DASH:
        return None, None  # type: ignore[return-value]
    out = []
    for x in cell.split("/"):
        if x == "inc.":
            out.append("inc.")
        else:
            m = MARK_ALONE.match(x)
            assert m, cell
            out.append(m.group(1) + (m.group(2) or ""))
    return tuple(out)  # type: ignore[return-value]


def expected_mark(res: dict, budget: str, arm: str, cmp: str, metric: str) -> str | None:
    """The mark a JSON cell must print, from summaries[...].decision.category and the per-draw signs (R5), by hand."""
    mkey, dkey = MKEY[metric]
    sm = res["summaries"].get(budget, {}).get(arm, {}).get(cmp, {}).get(mkey)
    if sm is None:
        return None
    code = sm["decision"]["category"].split(" ", 1)[0]
    if code == "incomplete":
        return "inc."
    pts = [res["per_draw"][d][budget][arm][cmp][dkey]["point"] for d in res["draws"] if res["per_draw"].get(d, {}).get(budget, {}).get(arm, {}).get(cmp, {}).get(dkey) is not None]
    if code == "R5":
        code = "R5+" if all(p > 0 for p in pts) else "R5-" if all(p < 0 for p in pts) else "R5"
    return GLYPH[code] + (f"({len(pts)})" if len(pts) < 5 else "")


def level_mean(res: dict, budget: str, arm: str, metric: str, who: str, draws: list[int] | None = None) -> float:
    mkey, dkey = MKEY[metric]
    vals = {int(d[1:]): res["per_draw"][d][budget][arm]["own"]["arms"][who][mkey] for d in res["draws"]
            if res["per_draw"].get(d, {}).get(budget, {}).get(arm, {}).get("own", {}).get(dkey) is not None}
    return statistics.fmean(vals[d] for d in (sorted(vals) if draws is None else draws))


def row_label(key: str, table: str = "numeric") -> str:
    name = {s.key: s.name for s in fd.KNOWN_SETTINGS}[key]
    return fd.NUMERIC_LABEL.get(key, name) if table == "numeric" else name


def numeric(b: dict) -> dict[str, list[str]]:
    return table_rows((b["dir"] / fd.NUMERIC_TABLE).read_text(encoding="utf-8"))


def sj(b: dict) -> list[tuple[str, list[str]]]:
    return _rows((b["dir"] / fd.SJ_TABLE).read_text(encoding="utf-8"))


# ---- (1) every mark is the category the JSON records --------------------------------------------------------------


def test_glyph_table_is_the_documented_one():
    assert fd.CAT_MARK == GLYPH
    assert all(g in fd.CAT_TABLE_KEY for g in GLYPH.values()) and "(k) after a mark: k draws" in fd.CAT_TABLE_KEY and "inc." in fd.CAT_TABLE_KEY
    fd.check_words(fd.CAT_TABLE_KEY)


def test_every_mark_equals_the_recorded_category(built):
    """Every primary cell (B* in the numeric table's slots, B60 in its B60 columns, Instacart's and N0's fixed cells) and
    every secondary cell (Supp. Table S-J) of every mock, against the JSON files, cell by cell."""
    n_checked = 0
    for case, b in built.items():
        rows = numeric(b)
        all_sj = sj(b)
        sjr = dict(all_sj[: [lab for lab, _ in all_sj].index("Instacart") + 1])  # the main block; the Wh / W0h rows repeat the labels
        for key, res in b["json"].items():
            if key == "instacart_w":
                continue  # merged into instacart's slots (checked through the merged analysis below)
            if key.endswith("_mild"):  # secondary cells in S-J's Wh / W0h block; the primary ones print in the words tables
                mild_rows = dict(sj(b)[-5:])
                cells = mild_rows[row_label(key.removesuffix("_mild"), "sj")]
                for i, (a, bud) in enumerate([(a, bud) for a in ("w", "w0") for bud in ("B60", "Bstar")]):
                    got = parse_pair(cells[i])
                    for j, m in enumerate(("map", "rare")):
                        assert got[j] == expected_mark(res, bud, a, "same_config", m), (case, key, a, bud, m)
                        n_checked += 1
                continue
            if key == "instacart_n0":
                cells = rows[fd.N0_NUMERIC_LABEL]
                for j, m in enumerate(("map", "rare")):
                    _, mark = parse_slot(cells[1 + 3 * j + 2])  # W0's slot of each metric
                    assert mark == expected_mark(res, "fixed", "w0", "own", m), (case, m)
                    n_checked += 1
                continue
            label = row_label(key)
            ic = key == "instacart"
            budget = "fixed" if ic else "Bstar"
            res_m = b["loaded"][key]  # instacart: with the W file merged (load_results)
            cells = rows[label]
            sj_label = row_label(key, "sj")
            if len(cells) > 1 and cells[1].startswith(r"\multicolumn{8}"):
                for a in ("w", "w0"):
                    for m in ("map", "rare"):
                        assert expected_mark(res_m, budget, a, "own", m) in ("inc.", None), (case, key, a, m)
                        n_checked += 1
                continue
            for j, m in enumerate(("map", "rare")):
                for i, a in enumerate(("w", "w0")):
                    _, mark = parse_slot(cells[1 + 3 * j + 1 + i])
                    if case == "no_w" and ic and a == "w":  # PREREG_v5 in force, the W file absent: its slot is incomplete, never blank
                        assert mark == "inc."
                        continue
                    assert mark == expected_mark(res_m, budget, a, "own", m), (case, key, a, m)
                    n_checked += 1
            if not ic:
                for i, a in enumerate(("w", "w0")):
                    got = parse_pair(cells[7 + i])
                    for j, m in enumerate(("map", "rare")):
                        assert got[j] == expected_mark(res_m, "B60", a, "own", m), (case, key, a, m)
                        n_checked += 1
                for i, (a, bud) in enumerate([(a, bud) for a in ("w", "w0") for bud in ("B60", "Bstar")]):
                    got = parse_pair(sjr[sj_label][i])
                    for j, m in enumerate(("map", "rare")):
                        assert got[j] == expected_mark(res_m, bud, a, "same_config", m), (case, key, a, bud, m)
                        n_checked += 1
            else:
                assert cells[7] == cells[8] == DASH and sjr["Instacart"] == [DASH] * 4
    print(f"marks checked against the JSON categories: {n_checked} of {n_checked} exact")
    assert n_checked >= 700


# ---- (2) the W0 vs N0 row (C55 (1)(f)), the means, and the "(k)" / incomplete marks -----------------------------------


def test_n0_row_prints_n0_mean_in_the_twin_column_and_w0_mark_only(built):
    for case in ("v6_same", "v6_diff", "reduced_cell"):
        b = built[case]
        rows = numeric(b)
        n0, ic = b["json"]["instacart_n0"], b["loaded"]["instacart"]
        labels = list(rows)
        assert labels[-2:] == ["Instacart", fd.N0_NUMERIC_LABEL], case
        cells = rows[fd.N0_NUMERIC_LABEL]
        assert cells[0] == DASH and cells[7:] == [DASH] * 4, (case, cells)  # ln w, B60 W, B60 W0, kept, sqrt: en dashes
        for j, (m, nd) in enumerate((("map", 3), ("rare", 2))):
            n_mean, n_mark = parse_slot(cells[1 + 3 * j])
            assert n_mark is None and n_mean == round(level_mean(n0, "fixed", "w0", m, "N_cal"), nd), (case, m)  # N0's mean in the twin's column
            assert cells[1 + 3 * j + 1] == DASH  # W: no such comparison
            w0_mean, w0_mark = parse_slot(cells[1 + 3 * j + 2])
            assert w0_mean is None and w0_mark == expected_mark(n0, "fixed", "w0", "own", m)  # W0: its mark only
            # Instacart's own row prints W0's mean over the W0-vs-N draws; the N0 file's W0 levels are the same booster's
            ic_w0_mean, _ = parse_slot(rows["Instacart"][1 + 3 * j + 2])
            assert ic_w0_mean == round(level_mean(ic, "fixed", "w0", m, "W_cal"), nd)
        rec = b["record"]["category_table"]["rows"][fd.N0_KEY]
        assert rec["kept"] == DASH and rec["mild_kept"] == DASH and rec["map"]["means"]["w"] is None and rec["map"]["marks"] == {"w0": expected_mark(n0, "fixed", "w0", "own", "map")}
    assert fd.N0_NUMERIC_LABEL not in numeric(built["hybrid"])  # no row without the N0 analysis


def test_means_are_over_the_analysed_draws_and_the_twin_over_their_union(built):
    b = built["reduced_cell"]
    rows = numeric(b)
    res = b["loaded"]["santander_lgbm"]
    cells = rows[row_label("santander_lgbm")]
    # W0 at B* analysed in four draws (R3, "(4)" on its mark); W in five; the twin's mean over the union, five draws
    n_mean, _ = parse_slot(cells[1])
    w_mean, w_mark = parse_slot(cells[2])
    w0_mean, w0_mark = parse_slot(cells[3])
    assert w_mark == r"\blacktriangledown" and w0_mark == r"\approx(4)"
    assert n_mean == round(level_mean(res, "Bstar", "w", "map", "N_cal"), 3)  # the twin's five draws, read through W's blocks
    assert w_mean == round(level_mean(res, "Bstar", "w", "map", "W_cal"), 3)
    assert w0_mean == round(level_mean(res, "Bstar", "w0", "map", "W_cal", [0, 1, 2, 3]), 3)
    rec = b["record"]["category_table"]["rows"]["santander_lgbm"]["map"]["draws"]
    assert rec == {"n": [0, 1, 2, 3, 4], "w": [0, 1, 2, 3, 4], "w0": [0, 1, 2, 3]}
    # XGBoost's W at B60 in three draws: "(3)" on both B60 marks, nothing on its B* cells
    xg = rows[row_label("santander_xgb")]
    assert parse_pair(xg[7]) == (r"\blacktriangledown(3)", r"\blacktriangledown(3)") and parse_slot(xg[2])[1] == r"\blacktriangledown"
    # enron's W at B* in two draws: incomplete on both utilities, the rule undecided from the default start, W0 decided
    en = rows["enron"]
    assert en[2] == en[5] == "inc." and en[9] == "?/N" and parse_slot(en[3])[1] == r"\blacktriangledown"
    # W0 vs N0 in four draws: "(4)" on the N0 row's marks
    assert parse_slot(rows[fd.N0_NUMERIC_LABEL][3])[1] == r"\blacktriangledown(4)"


def test_incomplete_settings_and_three_draw_cells(built):
    rows = numeric(built["incomplete"])
    assert rows["corel16k"] == [r"$" + f"{built['incomplete']['record']['category_table']['median_ln_w']['mulan_corel16k']:.2f}" + "$", r"\multicolumn{8}{c}{incomplete}", "?/?"]
    assert rows["enron"] == [DASH, r"\multicolumn{8}{c}{incomplete}", "?/?"]  # no file: no counts either
    bib = rows["bibtex"]
    assert parse_slot(bib[2])[1] == r"\triangledown(4)" and parse_slot(bib[3])[1] == r"\blacktriangledown(4)" and parse_pair(bib[7]) == (r"\blacktriangledown(4)",) * 2
    ic = rows["Instacart"]
    assert ic[2] == DASH and parse_slot(ic[3])[1] == r"\blacktriangledown(3)" and ic[7:] == [DASH, DASH, DASH + "/N"]
    assert len(rows[row_label("santander_lgbm")]) == 10  # no sqrt column without the milder weight's files
    assert fd.N0_NUMERIC_LABEL not in rows


# ---- (3) the kept columns, the milder weight, Instacart's default-start slots ------------------------------------------


def test_kept_columns_follow_the_json_verdicts(built):
    for case, b in built.items():
        rows = numeric(b)
        kept = b["record"]["keep_verdict"]["verdicts"]
        mild = b["record"].get("prereg_v6", {}).get("mild", {}).get("verdicts")
        for key, by in kept.items():
            cells = rows[row_label(key)]
            want = "/".join(KEEP[by[a]][a] if a in by else DASH for a in ("w", "w0"))
            assert cells[-2 if mild is not None else -1] == want, (case, key, cells)
            if mild is not None:
                assert cells[-1] == ("/".join(KEEP[mild[key][a]][a] for a in ("w", "w0")) if key in mild else DASH), (case, key)
        head = (b["dir"] / fd.NUMERIC_TABLE).read_text(encoding="utf-8")
        # P2 (panel round 1, 2026-09-27): the group title names the kept cell's slots (W / W0), the milder column its arms (Wh / W0h)
        assert (" & " + fd.MILD_COLUMN_HEAD + r" \\" in head) == (mild is not None) and ("multicolumn{2}{c@{}}{" + fd.KEPT_GROUP_HEAD + "}" in head) == (mild is not None)
        assert ("multicolumn{1}{c@{}}{" + fd.KEPT_GROUP_HEAD + "}" in head) == (mild is None)
    v6d = numeric(built["v6_diff"])
    assert v6d["corel5k"][-2:] == ["N/N", "N/W0"] and v6d["bibtex"][-2:] == ["N/N", "N/W0"] and v6d[row_label("santander_lgbm")][-2:] == ["N/N", "N/N"]
    assert v6d[row_label("santander_xgb")][-1] == DASH and v6d["bookmarks"][-1] == DASH and v6d["Instacart"][-2:] == ["N/W0", DASH]
    assert numeric(built["v6_same"])["corel5k"][-2:] == ["N/N", "N/N"]


def test_instacart_default_start_slots_with_and_without_the_w_file(built):
    clean, hyb, split, no_w = (numeric(built[c])["Instacart"] for c in ("clean", "hybrid", "hybrid_split", "no_w"))
    assert clean[2] == clean[5] == DASH and clean[-1] == DASH + "/N"  # PREREG_v4: no default-start comparison
    assert hyb == split, (hyb, split)  # the W file merged prints exactly what one analysis holding both arms prints
    assert parse_slot(hyb[2])[1] == r"\blacktriangledown" and parse_slot(hyb[3])[1] == r"\blacktriangle" and hyb[-1] == "N/W0"
    assert no_w[2] == no_w[5] == "inc." and no_w[-1] == "?/W0" and no_w[1] == hyb[1] and no_w[3] == hyb[3]  # W absent: incomplete, never blank
    assert built["no_w"]["record"]["prereg_v5"]["instacart_w"].startswith("absent")


def test_no_bold_and_no_sd_in_the_table(built):
    for case, b in built.items():
        for name in (fd.NUMERIC_TABLE, fd.SJ_TABLE):
            text = (b["dir"] / name).read_text(encoding="utf-8")
            for label, cells in _rows(text):  # the data cells: no bold, no +-, no subscript or superscript (an sd would be one)
                for c in [label, *cells]:
                    assert not re.search(r"\\(mathbf|textbf|bfseries|pm)\b", c) and "_{" not in c and "^{" not in c and "_." not in c, (case, name, c)
        text = (b["dir"] / fd.NUMERIC_TABLE).read_text(encoding="utf-8")
        lay = b["record"]["category_table"]["layout"]
        assert re.search(r"\\setlength\{\\tabcolsep\}\{(4|3|2|1\.5)pt\}(\\scriptsize|\\tiny)\n", text) and lay["fits"], (case, lay)
        assert f"\\setlength{{\\tabcolsep}}{{{lay['tabcolsep_pt']:g}pt}}{lay['size']}" in text and f"% FXLAYOUT size={lay['size_pt']:g} sep={lay['tabcolsep_pt']:g}" in text


# ---- (4) Supp. Table S-J ---------------------------------------------------------------------------------------------


def test_sj_rows_and_blocks(built):
    for case, b in built.items():
        r = sj(b)
        lay = fd.layout_of_cells(fd.collect(b["loaded"]))
        names = [s.name for s in lay.settings]
        assert [lab for lab, _ in r[: len(names)]] == names and r[len(names)][0] == "Instacart"
        mild = fd.MILD_KEY in fd.collect_v6(b["v6"]) if b["v6"] else False
        if mild:
            assert r[len(names) + 1][0].startswith(r"\multicolumn{5}") and [lab for lab, _ in r[len(names) + 2:]] == [s.name for s in fd.MILD_LAYOUT.settings]
        else:
            assert len(r) == len(names) + 1
    assert dict(sj(built["v6_diff"])[-5:])["corel5k"][3] == r"$\blacktriangle$/$\approx$"  # W0h's same-configuration cells


# ---- (5) the median ln w_j, from counts and never from a result -----------------------------------------------------


def test_median_ln_w_from_the_label_counts_and_the_macros(built):
    for case, b in built.items():
        ct = b["record"]["category_table"]
        tex = (b["dir"] / "factorial_numbers.tex").read_text(encoding="utf-8")
        for s in fd.layout_of_cells(fd.collect(b["loaded"])).all:
            res = b["json"].get(s.key)
            if res is None:
                assert ct["median_ln_w"][s.key] is None and f"\\newcommand{{\\nFx{s.tag}MedianLnW}}{{{DASH}}}" in tex
                continue
            lc = res["label_counts"]
            want = statistics.median(math.log((lc["n_train"] - p) / p) for p in lc["n_pos"] if 0 < p < lc["n_train"])
            assert ct["median_ln_w"][s.key] == pytest.approx(want) and f"\\newcommand{{\\nFx{s.tag}MedianLnW}}{{{want:.2f}}}" in tex, (case, s.key)
            assert numeric(b)[row_label(s.key)][0] == f"${want:.2f}$"
        assert "\\newcommand{\\nFxCatTableKey}{" + fd.CAT_TABLE_KEY + "}" in tex and "\\nFxCatTableKeptKey" in tex and "\\nFxCatTableLnWKey" in tex
    # settings differ in their counts (the mocks thin the template's counts per setting)
    assert len({round(v, 2) for v in built["clean"]["record"]["category_table"]["median_ln_w"].values()}) >= 5


def test_prior_meta_file_is_hash_checked(built, tmp_path):
    res = copy.deepcopy(built["clean"]["json"]["santander_lgbm"])
    counts = res.pop("label_counts")
    meta = tmp_path / "run_meta.json"
    meta.write_text(json.dumps({"n_train": counts["n_train"], "per_label": [{"label": f"y{j}", "n_pos": p} for j, p in enumerate(counts["n_pos"])]}), encoding="utf-8")
    assert fd.label_counts(res) is None and fd.median_ln_w(None) is None
    with pytest.raises(SystemExit, match="not the prior meta"):
        fd.label_counts(res, meta)  # the hash the analysis recorded is the synthetic run's, not this file's
    res["inputs"]["prior_meta"]["sha256"] = hashlib.sha256(meta.read_bytes()).hexdigest()
    got = fd.label_counts(res, meta)
    assert got["n_pos"] == counts["n_pos"] and got["n_train"] == counts["n_train"] and fd.median_ln_w(got) == pytest.approx(fd.median_ln_w(counts))
    assert fd.median_ln_w({"n_train": 10, "n_pos": [0, 10, 5]}) == 0.0  # constant labels have no weight
    assert fd.median_ln_w({"n_train": 10, "n_pos": [0, 10]}) is None


# ---- (6) refusals: levels that do not match the differences; one twin per budget; the N0 file's W0 --------------------


def _tampered(built, case: str, tmp_path: Path, edit) -> Path:
    d = tmp_path / case
    shutil.copytree(built[case]["inputs"], d)
    edit(d)
    return d


def test_refuses_levels_that_disagree_with_the_differences(built, tmp_path):
    def bump_w(d: Path):
        p = d / "mulan_bibtex_factorial.json"
        r = json.loads(p.read_text(encoding="utf-8"))
        r["per_draw"]["h1"]["Bstar"]["w0"]["own"]["arms"]["W_cal"]["map_at_k"] += 1e-6
        p.write_text(json.dumps(r), encoding="utf-8")

    def bump_twin(d: Path):
        p = d / "mulan_bibtex_factorial.json"
        r = json.loads(p.read_text(encoding="utf-8"))
        blk = r["per_draw"]["h1"]["Bstar"]["w0"]["own"]
        blk["arms"]["N_cal"]["map_at_k"] += 1e-6  # keeps twin - weighted off by 1e-6 unless W moves too
        blk["arms"]["W_cal"]["map_at_k"] += 1e-6  # now the difference matches, but the twin differs from W's block
        p.write_text(json.dumps(r), encoding="utf-8")

    def bump_n0(d: Path):
        p = d / "instacart_n0_factorial.json"
        r = json.loads(p.read_text(encoding="utf-8"))
        blk = r["per_draw"]["h0"]["fixed"]["w0"]["own"]
        blk["arms"]["W_cal"]["map_at_k"] += 1e-6
        blk["arms"]["N_cal"]["map_at_k"] += 1e-6
        p.write_text(json.dumps(r), encoding="utf-8")

    def drop_arms(d: Path):
        p = d / "mulan_bibtex_factorial.json"
        r = json.loads(p.read_text(encoding="utf-8"))
        del r["per_draw"]["h1"]["Bstar"]["w0"]["own"]["arms"]
        p.write_text(json.dumps(r), encoding="utf-8")

    for name, edit, msg in (("w", bump_w, "but the block's point"), ("twin", bump_twin, "the twin's map level differs"),
                            ("n0", bump_n0, "differs from Instacart's W0 level"), ("arms", drop_arms, "no arm levels")):
        d = _tampered(built, "v6_same", tmp_path / name, edit)
        with pytest.raises(SystemExit, match=msg):
            _render(tmp_path / name / "out", d)


# ---- (7) the --category-table switch, the legacy forms ---------------------------------------------------------------


def test_category_table_switch_and_legacy(built, tmp_path):
    b = built["hybrid"]
    for form in ("numeric", "words"):
        rec = _render(tmp_path / form, b["inputs"], category_table=form)["record"]["category_table"]
        d = tmp_path / form
        assert rec["form"] == form and (d / fd.TABLE2).read_text(encoding="utf-8") == (d / rec["table2_holds"]).read_text(encoding="utf-8")
        assert rec["table2_holds"] == (fd.NUMERIC_TABLE if form == "numeric" else fd.WORDS_TABLE)
        assert (d / fd.NUMERIC_TABLE).is_file() and (d / fd.WORDS_TABLE).is_file() and (d / fd.SJ_TABLE).is_file()
    assert b["record"]["category_table"]["form"] == "numeric"  # the default
    with pytest.raises(SystemExit, match="category-table"):
        _render(tmp_path / "bad", b["inputs"], category_table="numbers")
    loaded, inputs = fd.load_results(b["inputs"], {})
    rec = fd.render(loaded, inputs, tmp_path / "legacy", figures=False, legacy=True)
    assert "category_table" not in rec and not (tmp_path / "legacy" / fd.NUMERIC_TABLE).exists() and not (tmp_path / "legacy" / fd.TABLE2).exists()
    assert "CatTableKey" not in (tmp_path / "legacy" / "factorial_numbers.tex").read_text(encoding="utf-8")


def test_command_line_flags(built, tmp_path, capsys):
    rc = fd.main(["--in", str(built["v6_diff"]["inputs"]), "--out", str(tmp_path / "cli"), "--no-figures", "--no-abstract", "--category-table", "words"])
    assert rc == 0
    out = capsys.readouterr().out
    assert "category table (C55 (1)): tab_factorial_table2_body.tex holds tab_factorial_categories_body.tex" in out and "median ln w: santander_lgbm" in out
    assert (tmp_path / "cli" / fd.TABLE2).read_text(encoding="utf-8") == (tmp_path / "cli" / fd.WORDS_TABLE).read_text(encoding="utf-8")
    assert fd.K_PLACEMENT == "comparison"  # the default since the ruling of 2026-09-26


# ---- (7b) "(k)" once per comparison (--k-placement comparison), and the draws-agree guard behind it ----------------------


def test_k_placement_comparison_prints_one_k_per_comparison(built, tmp_path):
    saved = fd.K_PLACEMENT
    fd.K_PLACEMENT = "comparison"
    try:
        r_inc = _render(tmp_path / "inc", built["incomplete"]["inputs"])
        r_red = _render(tmp_path / "red", built["reduced_cell"]["inputs"])
    finally:
        fd.K_PLACEMENT = saved
    rows = numeric(r_inc)
    bib = rows["bibtex"]
    assert parse_slot(bib[2])[1] == r"\triangledown(4)" and parse_slot(bib[3])[1] == r"\blacktriangledown(4)"  # MAP@7 cells carry the count
    assert parse_slot(bib[5])[1] == r"\triangledown" and parse_slot(bib[6])[1] == r"\blacktriangledown"  # the rare cells of the same comparisons do not
    assert bib[7] == bib[8] == r"$\blacktriangledown$/$\blacktriangledown$(4)"  # one "(k)" after the B60 pair
    assert parse_slot(rows["Instacart"][3])[1] == r"\blacktriangledown(3)" and parse_slot(rows["Instacart"][6])[1] == r"\blacktriangledown"
    lay_cell, lay_cmp = built["incomplete"]["record"]["category_table"]["layout"], r_inc["record"]["category_table"]["layout"]
    # at the same \tabcolsep and size the comparison placement is at least 30 pt narrower (four "(4)" of about 10 pt each on bibtex's row)
    at = {(c["size_pt"], c["tabcolsep_pt"]): c["estimated_width_pt"] for c in lay_cell["candidates"]}
    at_cmp = {(c["size_pt"], c["tabcolsep_pt"]): c["estimated_width_pt"] for c in lay_cmp["candidates"]}
    assert all(at_cmp[k] < at[k] - 30 for k in at), (at, at_cmp)
    assert lay_cmp["fits"] and lay_cmp["size_pt"] == 8 and (lay_cell["size_pt"] < 8 or lay_cell["tabcolsep_pt"] < lay_cmp["tabcolsep_pt"]), (lay_cell, lay_cmp)
    assert r_inc["record"]["category_table"]["k_placement"] == "comparison" and "a B60 pair" in r_inc["record"]["category_table"]["key"]
    assert "(k) after a MAP@7 mark or a B60 pair" in (tmp_path / "inc" / "factorial_numbers.tex").read_text(encoding="utf-8")
    red = numeric(r_red)
    assert parse_slot(red[row_label("santander_lgbm")][3])[1] == r"\approx(4)"
    assert red[fd.N0_NUMERIC_LABEL][3] == r"$\blacktriangledown$(4)" and red[fd.N0_NUMERIC_LABEL][6] == r"$\blacktriangledown$"  # the N0 row likewise
    # the default placement is unchanged, and the key of the default names it
    assert "(k) after a mark: k draws" in built["incomplete"]["record"]["category_table"]["key"]
    # the guard: MAP@7 and rare cells of one comparison analysed in different draws are refused
    cm, cr = fd.Cell("R1 stable twin advantage", 5, [0, 1, 2, 3, 4]), fd.Cell("R1 stable twin advantage (n = 4)", 4, [0, 1, 2, 3])
    with pytest.raises(SystemExit, match="MAP@7 analysed in draws"):
        fd.check_draws_agree(cm, cr, "x")
    fd.check_draws_agree(cm, fd.Cell(), "x")  # an incomplete rare cell (no rare positive at all) is not a disagreement
    assert not fd.shared_k(cm, cr) and not fd.shared_k(cm, cm)  # five draws: no "(k)" at all


def test_width_model_matches_the_probe_measurements():
    """The estimator against \\settowidth values measured in llncs at \\scriptsize (2026-09-26): within 0.5 pt on cells,
    within 3 pt on multi-word labels (kerning and inter-word spacing are not modelled; the margin covers them)."""
    for s, want, tol in ((r"$.604\,{\blacktriangledown}$(4)", 31.34, 0.5), (r"$.612$", 14.33, 0.5), (r"$\blacktriangledown$/$\blacktriangledown$", 14.79, 0.5),
                         ("N/W0", 21.93, 0.5), ("inc.", 12.50, 0.5), (r"\mbox{--}", 3.99, 0.5), ("?/?", 11.50, 0.5),
                         ("Santander LGBM", 61.83, 3.0), ("Santander LightGBM", 75.40, 3.0), (r"\quad W0 vs N0", 42.65, 3.0), ("bookmarks", 38.06, 3.0)):
        assert abs(fd.tex_width(s) - want) < tol, (s, fd.tex_width(s), want)


# ---- (8) pdflatex: the body inside a table* in llncs at \scriptsize, \tabcolsep 4pt, within \textwidth -----------------


def find_pdflatex() -> str | None:
    cands = [os.environ.get("PDFLATEX"), shutil.which("pdflatex"), str(Path.home() / "AppData/Local/Programs/MiKTeX/miktex/bin/x64/pdflatex.exe")]
    return next((c for c in cands if c and Path(c).is_file()), None)


# the caption draft of docs/audits/2026-09-27_stage1/out/12_FIGURE_TABLE_PLAN.md section 3.2, its key taken from the generator's macros
CAPTION = (r"\caption{\textbf{The registered factorial: each weighted arm's category against its twin, and the arm the keep-weight rule keeps.} "
           r"Calibrated means over five 50\% training-row draws at B$^{*}$ (Instacart: its one cell, uncapped, 60 trees), descriptive. "
           r"Marks (Section~6; margins $0.005$ and $0.02$): \nFxCatTableKey. \nFxCatTableLnWKey. B60: the categories at 60 trees, MAP@7/rare. "
           r"\nFxCatTableKeptKey. Per-draw differences and intervals: Supp.\ Fig.~S-x; standard errors: Supp.\ Table~S-I.}")
DOC = r"""\documentclass[runningheads,a4paper]{llncs}
\usepackage[T1]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{booktabs}
\usepackage{array}
\input{factorial_numbers.tex}
\newsavebox\fxbox
\makeatletter
\begin{document}
\typeout{FXWIDTH textwidth=\the\textwidth}
\typeout{FXBASELINE=\the\baselineskip}
\sbox\fxbox{\input{%(numeric)s}}\typeout{FXWIDTH numeric=\the\wd\fxbox}\typeout{FXHEIGHT numeric=\the\dimexpr\ht\fxbox+\dp\fxbox\relax}
\sbox\fxbox{\input{%(sj)s}}\typeout{FXWIDTH sj=\the\wd\fxbox}
\setbox\fxbox\vbox{\hsize\textwidth\def\@captype{table}%(caption)s\centering\input{%(numeric)s}}
\typeout{FXHEIGHT float=\the\dimexpr\ht\fxbox+\dp\fxbox\relax}
\makeatother
Body text before the float.
\begin{table*}[t]
%(caption)s
\label{tab:factorial}
\centering
\input{%(numeric)s}
\end{table*}
\begin{table}[t]\caption{Supp. Table S-J.}\centering\input{%(sj)s}\end{table}
\end{document}
"""


COMPILE_CASES = [  # (mock, "(k)" placement, the size the chooser must land on): the two mocks with a whole row at four draws
    ("clean", "cell", 8), ("v6_diff", "cell", 8), ("reduced_cell", "cell", 7), ("no_w", "cell", 8),  # (bibtex) need 7 pt under the
    ("incomplete", "cell", 7), ("r5_signs", "cell", 7), ("incomplete", "comparison", 8), ("r5_signs", "comparison", 8),  # per-cell placement
    ("reduced_cell", "comparison", 8),  # P2 (2026-09-27): the kept group's wider headers (KEPT_GROUP_HEAD, MILD_COLUMN_HEAD) cost the
    # per-cell placement of reduced_cell its 8 pt fit (about 34 pt more in the milder column); the default placement keeps it
]


@pytest.mark.parametrize("case,placement,size_pt", COMPILE_CASES)
def test_numeric_table_compiles_in_llncs_within_the_text_width(built, case, placement, size_pt, tmp_path):
    exe = find_pdflatex()
    if exe is None:
        pytest.skip("pdflatex not found")
    d = tmp_path / f"{case}_{placement}"
    if placement == "cell":
        shutil.copytree(built[case]["dir"], d, ignore=shutil.ignore_patterns("inputs"))
        rec = built[case]["record"]
    else:
        saved = fd.K_PLACEMENT
        fd.K_PLACEMENT = placement
        try:
            rec = _render(d, built[case]["inputs"])["record"]
        finally:
            fd.K_PLACEMENT = saved
    (d / "doc.tex").write_text(DOC % {"numeric": fd.NUMERIC_TABLE, "sj": fd.SJ_TABLE, "caption": CAPTION}, encoding="utf-8", newline="\n")
    run = subprocess.run([exe, "-interaction=nonstopmode", "-halt-on-error", "doc.tex"], cwd=d, capture_output=True, text=True, timeout=300)
    assert run.returncode == 0, run.stdout[-3000:]
    widths = {k: float(v) for k, v in re.findall(r"FXWIDTH (\w+)=([\d.]+)pt", run.stdout)}
    heights = {k: float(v) for k, v in re.findall(r"FXHEIGHT (\w+)=([\d.]+)pt", run.stdout)}
    base = float(re.search(r"FXBASELINE=([\d.]+)pt", run.stdout).group(1))
    lay = rec["category_table"]["layout"]
    cm = 2.54 / 72.27
    print(f"{case} ({placement}): layout {lay['size']} \\tabcolsep {lay['tabcolsep_pt']:g}pt, estimated {lay['estimated_width_pt']:.1f} pt, compiled "
          f"{widths['numeric']:.1f} pt of {widths['textwidth']:.1f} pt; numeric body {widths['numeric'] * cm:.2f} x {heights['numeric'] * cm:.2f} cm; "
          f"float with the caption {heights['float'] * cm:.2f} cm = {heights['float'] / base:.1f} lines of {base:g} pt; S-J {widths['sj'] * cm:.2f} cm wide; "
          "at 4pt/8pt the model gives " + next(f"{c['estimated_width_pt']:.1f} pt" for c in lay["candidates"] if c["size_pt"] == 8 and c["tabcolsep_pt"] == 4))
    assert abs(lay["textwidth_pt"] - widths["textwidth"]) < 0.01
    assert widths["numeric"] <= widths["textwidth"], (case, widths)
    assert abs(widths["numeric"] - lay["estimated_width_pt"]) <= 6.0, (case, widths["numeric"], lay)  # the width model against pdflatex
    assert widths["sj"] <= widths["textwidth"]
    assert "Overfull" not in run.stdout, [ln for ln in run.stdout.splitlines() if "Overfull" in ln]
    assert (d / "doc.pdf").stat().st_size > 5000
    assert lay["fits"] and lay["size_pt"] == size_pt, (case, placement, lay)
    if case == "clean":  # five draws everywhere, no R5 arrows, no milder-weight column: the table fits at \scriptsize with \tabcolsep 4pt
        assert lay["tabcolsep_pt"] == 4


def test_default_k_placement_is_comparison():
    """The author's ruling of 2026-09-26: "(k)" prints once per comparison unless --k-placement cell is passed."""
    assert fd.K_PLACEMENT == "comparison" and fd.K_PLACEMENTS == ("cell", "comparison")
