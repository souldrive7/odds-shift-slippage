"""Tests of scripts/make_factorial_display.py (the results display of PREREG_v4_factorial) on synthetic analysis
outputs only.

Written before any real result of the factorial exists. The analysis outputs are code/factorial_analysis.py runs on
its own synthetic arrays (in a temporary directory), with the per-draw differences planted so that the registered
categorize() returns the categories each case asks for. No real array or result file is read. The expected
sentences are written out by hand from section 6 of prereg/PREREG_v4_factorial.md.
"""

from __future__ import annotations

import copy
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "make_factorial_display.py"
if not SCRIPT.is_file():
    pytest.skip("scripts/make_factorial_display.py is not part of this tree", allow_module_level=True)
_spec = importlib.util.spec_from_file_location("make_factorial_display", SCRIPT)
fd = importlib.util.module_from_spec(_spec)
sys.modules["make_factorial_display"] = fd
_spec.loader.exec_module(fd)

C = fd.CLAIM  # macro stem of the abstract sentence of plan section 6
EVERY = "the twin led in every draw in every setting"
SIX = "Santander LightGBM, Santander XGBoost, corel5k, bibtex, corel16k and enron"
V4_CASES = ("clean", "mixed", "w0_leads", "incomplete", "r5_signs")  # the cases of 1ce7a66; "hybrid" adds PREREG_v5


def strip_kept(text: str) -> str:
    """A table without the C49 "kept" column: its comment line, header cells, rule, the body's narrower column
    separation and the {\\scriptsize a/b} cells taken out. A table without that column is returned unchanged."""
    if fd.KEPT_COMMENT not in text:
        return text
    out = []
    for ln in text.split("\n"):
        if ln == fd.KEPT_COMMENT:
            continue
        ln = ln.replace(r"\setlength{\tabcolsep}{" + fd.KEPT_BODY_SEP + "}", r"\setlength{\tabcolsep}{2.5pt}")
        ln = re.sub(r"^(\\begin\{tabular\}\{@\{\}l+c+)c(@\{\}\})$", r"\1\2", ln)
        ln = ln.replace(r"\cmidrule(l){10-10}", "")
        ln = re.sub(r" & (?:kept|\{\\scriptsize (?:[^{}]|\{[^{}]*\})*\})? \\\\$", lambda _m: " \\\\", ln)
        out.append(ln)
    return "\n".join(out)


@pytest.fixture(scope="module")
def templates(tmp_path_factory):
    return fd.mock_templates(tmp_path_factory.mktemp("fxd_templates"))


@pytest.fixture(scope="module")
def cases(templates, tmp_path_factory):
    work = tmp_path_factory.mktemp("fxd_cases")
    out = {}
    for case in (*V4_CASES, "hybrid"):
        results = fd.mock_results(case, work, templates)
        fd.write_inputs(results, work / case / "inputs")
        loaded, inputs = fd.load_results(work / case / "inputs", {})
        rec = fd.render(loaded, inputs, work / case, figures=False)
        legacy = fd.render(loaded, inputs, work / f"{case}_legacy", figures=False, legacy=True)
        out[case] = {"dir": work / case, "legacy_dir": work / f"{case}_legacy", "results": loaded, "record": rec, "s": rec["sentences"], "legacy": legacy}
    return out


# (0) the synthetic outputs follow the analysis --------------------------------------------------------------------


def test_recompute_reproduces_an_unmodified_analysis_output(templates):
    for tpl in templates:
        again = copy.deepcopy(tpl)
        for key in ("summaries", "sign_agreement", "decisions"):
            again[key] = None
        again["secondary_metrics"]["by_comparison"] = None
        fd.recompute(again)
        assert json.dumps(again, sort_keys=True) == json.dumps(tpl, sort_keys=True)


def test_planted_categories_are_what_categorize_returns(cases):
    res = cases["mixed"]["results"]
    assert res["santander_lgbm"]["summaries"]["Bstar"]["w0"]["own"]["map_at_k"]["decision"]["category"] == "R2 stable weighted advantage"
    assert res["santander_xgb"]["summaries"]["Bstar"]["w0"]["own"]["map_at_k"]["decision"]["category"] == "R3 practically equivalent"
    inc = cases["incomplete"]["results"]
    assert inc["mulan_enron"] is None
    assert inc["mulan_bibtex"]["summaries"]["B60"]["w"]["own"]["map_at_k"]["decision"]["category"] == "R1 stable twin advantage (n = 4)"
    assert inc["mulan_corel16k"]["summaries"]["B60"]["w"]["own"]["map_at_k"]["decision"]["category"] == "incomplete"
    assert inc["instacart"]["summaries"]["fixed"]["w0"]["own"]["map_at_k"]["decision"]["category"] == "R1 stable twin advantage (n = 3)"


# (a) a clean outcome: R1 everywhere --------------------------------------------------------------------------------


def test_clean_outcome_sentences(cases):
    s = cases["clean"]["s"]
    per = {k: v for k, v in s.items() if k.endswith("Sentence")}
    assert len(per) == 6 * 16 + 2 and set(per.values()) == {"the twin led in every draw"}
    assert {v for k, v in s.items() if k.startswith("Across")} == {EVERY}
    for mt in ("", "Rare"):
        assert s[f"{C}{mt}"] == (
            "From the default start with a fixed 60-tree budget the weighted arm trailed its twin in every draw in every setting; "
            "with its cap and budget chosen on validation it trailed its twin in every draw in every setting. "
            "Started at its weighted prior it trailed its twin in every draw in every setting."
        )
        assert s[f"{C}{mt}Ic"] == "On Instacart, started at its weighted prior, uncapped, with 60 trees, the weighted arm trailed its twin in every draw."
        assert s[f"Override{mt}Wzero"] == "" and s[f"Override{mt}WzeroSettings"] == "none"
    assert s["OverrideWzeroLead"] == ""
    assert s[C + "RareLead"] == "On rare-tercile recall@7, from" + s[C + "Rare"][len("From"):]
    assert s[C + "RareIcLead"] == (
        "On rare-tercile recall@7 on Instacart, started at its weighted prior, uncapped, with 60 trees, the weighted arm trailed its twin in every draw."
    )


# (b) a mixed outcome: W0 R2 on two settings, R3 on the others, W R1 ------------------------------------------------


def test_mixed_outcome_sentences(cases):
    c = cases["mixed"]
    s = c["s"]
    assert s["SlgbmWzeroBstarOwnMapSentence"] == "the weighted arm led in every draw"
    assert s["SxgbWzeroBstarOwnMapSentence"] == "the two stayed within the margin in every draw"
    assert s["SlgbmWBsixtyOwnMapSentence"] == "the twin led in every draw"
    assert s["IcWzeroFixedOwnMapSentence"] == "the two stayed within the margin in every draw"
    assert s["SlgbmWzeroBstarOwnRareSentence"] == "the direction depended on the draw"
    assert s["AcrossWBsixtyOwnMap"] == EVERY and s["AcrossWBstarOwnMap"] == EVERY
    # C46 group names: a lone Santander learner and a lone benchmark by name; three benchmarks as "three of the four"
    three = "Santander XGBoost and three of the four benchmarks (bibtex, corel16k and enron)"
    both = f"the weighted arm led in every draw on Santander LightGBM and corel5k; the two stayed within the margin in every draw on {three}"
    assert s["AcrossWzeroBstarOwnMap"] == both and s["AcrossWzeroBsixtyOwnMap"] == both
    assert s["AcrossWzeroBstarOwnRare"] == f"the direction depended on the draw on Santander LightGBM and corel5k; the two stayed within the margin in every draw on {three}"
    assert s[C] == (
        "From the default start with a fixed 60-tree budget the weighted arm trailed its twin in every draw in every setting; "
        "with its cap and budget chosen on validation it trailed its twin in every draw in every setting. "
        "Started at its weighted prior it led its twin in every draw on Santander LightGBM and corel5k, "
        f"and stayed within the margin of its twin in every draw on {three}."
    )
    assert s[C + "WzeroBstar"] + "." == s[C].split(". ", 1)[1]
    assert s[C + "Ic"] == "On Instacart, started at its weighted prior, uncapped, with 60 trees, the weighted arm stayed within the margin of its twin in every draw."
    assert s["OverrideWzero"] == "On Santander LightGBM and corel5k the weighted arm led its twin when started at its weighted prior."
    assert s["OverrideWzeroSettings"] == "Santander LightGBM and corel5k"
    # C47: W0 is R2 at B* on both settings, so the headline already prints "led its twin": no separate lead
    assert s["OverrideWzeroLead"] == "" and c["legacy"]["sentences"]["OverrideWzeroLead"] == s["OverrideWzero"]
    assert s[C + "RareWzeroBstar"] == (
        "Started at its weighted prior it trailed or led its twin depending on the draw on Santander LightGBM and corel5k, "
        f"and stayed within the margin of its twin in every draw on {three}"
    )
    assert s["OverrideRareWzero"] == ""
    assert s["RareShort"] == "On rare-tercile recall@7 the same held, except that started at its weighted prior it trailed or led its twin depending on the draw on Santander LightGBM and corel5k."
    assert s["InterpStart"] == "From its weighted prior the weight led its twin on Santander LightGBM and corel5k. " + fd.INTERP_START_DEPENDS


def test_w0_leads_outcome_sentences_and_override(cases):
    s = cases["w0_leads"]["s"]
    five = "both Santander learners and three of the four benchmarks (corel5k, bibtex and corel16k)"  # C46 group names
    assert s[C] == (
        "From the default start with a fixed 60-tree budget the weighted arm trailed its twin in every draw in every setting; "
        f"with its cap and budget chosen on validation it trailed its twin in every draw on {five}, "
        "and stayed within the margin of its twin in every draw on enron. "
        f"Started at its weighted prior it led its twin in every draw on {five}, and stayed within the margin of its twin in every draw on enron."
    )
    # R4 (W, B*, five settings) and R3 (enron): not "in every setting"; R4 prints the R1/R4 words
    assert s["AcrossWBstarOwnMap"] == f"the twin led in every draw on {five}; the two stayed within the margin in every draw on enron"
    assert s[C + "Ic"] == "On Instacart, started at its weighted prior, uncapped, with 60 trees, the weighted arm led its twin in every draw."
    # the override names every setting where W0 is R2, Instacart included, whatever the rest shows
    assert s["OverrideWzero"] == (
        "On both Santander learners, three of the four benchmarks (corel5k, bibtex and corel16k) and Instacart the weighted arm led its twin when started at its weighted prior."
    )
    assert s["OverrideRareWzero"] == f"On {five} the weighted arm led its twin when started at its weighted prior."
    assert s["OverrideWzeroLead"] == ""  # C47: every R2 of W0 is also R2 at B*, or Instacart's
    assert s["InterpBudget"] == (
        "With its cap and training budget chosen on validation, the default-start weight still trailed its twin by more than the margin at the median "
        f"on {five}, and not on enron."
    )
    assert s["InterpStart"] == (
        "From its weighted prior the weight led its twin on both Santander learners, three of the four benchmarks (corel5k, bibtex and corel16k) "
        "and Instacart. " + fd.INTERP_START_DEPENDS
    )


# (c) incomplete settings and fewer draws ---------------------------------------------------------------------------


def test_incomplete_settings_and_fewer_draws(cases):
    c = cases["incomplete"]
    s = c["s"]
    # C46 group names; "(n = k)" of a setting inside a group follows the group's names
    four = "both Santander learners and two of the four benchmarks (corel5k and bibtex; n = 4 on bibtex)"
    two = "two of the four benchmarks (corel16k and enron)"
    # bibtex: four draws; corel16k: two draws (incomplete); enron: no file (incomplete)
    assert s["BibtexWBsixtyOwnMapSentence"] == "the twin led in every draw (n = 4)"
    assert s["CorelsixteenkWBsixtyOwnMapSentence"] == "too few draws were analysed"
    assert s["EnronWBsixtyOwnMapSentence"] == "too few draws were analysed"
    assert s["IcWzeroFixedOwnMapSentence"] == "the twin led in every draw (n = 3)"
    tail = f"; too few draws were analysed on {two}"
    assert s["AcrossWBsixtyOwnMap"] == f"the twin led in every draw on {four}{tail}"
    # bibtex is R4 (n = 4) at W, B*: the R1/R4 words are one clause, but not "in every setting"
    assert s["AcrossWBstarOwnMap"] == f"the twin led in every draw on {four}{tail}"
    assert s["AcrossWzeroBstarOwnMap"] == (
        "the twin led in every draw on both Santander learners and bibtex (n = 4); "
        "the two stayed within the margin in every draw on corel5k" + tail
    )
    assert s[C] == (
        f"From the default start with a fixed 60-tree budget the weighted arm trailed its twin in every draw on {four}, "
        f"and was analysed in too few draws on {two}; "
        f"with its cap and budget chosen on validation it trailed its twin in every draw on {four}, "
        f"and was analysed in too few draws on {two}. "
        "Started at its weighted prior it trailed its twin in every draw on both Santander learners and bibtex (n = 4), "
        f"stayed within the margin of its twin in every draw on corel5k, and was analysed in too few draws on {two}."
    )
    # C46 (4) with C47 (5): settings analysed in too few draws have their own clause and are never among "the others"
    assert s["InterpBudget"] == (
        "With its cap and training budget chosen on validation, the default-start weight still trailed its twin by more than the margin at the median "
        f"on {four}, and was analysed in too few draws on {two}."
    )
    assert s["InterpStart"] == fd.INTERP_START_OTHER and s["InterpUtility"] == ""
    assert s[C + "Ic"] == "On Instacart, started at its weighted prior, uncapped, with 60 trees, the weighted arm trailed its twin in every draw (n = 3)."
    assert c["record"]["missing_settings"] == ["mulan_enron"]
    tex = (c["dir"] / "factorial_numbers.tex").read_text(encoding="utf-8")
    for line in (r"\newcommand{\nFxEnronWBsixtyOwnMapCategory}{incomplete}", r"\newcommand{\nFxEnronWBsixtyOwnMapDraws}{0}",
                 r"\newcommand{\nFxEnronWBsixtyOwnMapMin}{\mbox{--}}", r"\newcommand{\nFxEnronSelWBstarCap}{\mbox{--}}",
                 r"\newcommand{\nFxBibtexWBsixtyOwnMapCategoryWords}{R1 stable twin advantage (n = 4)}",
                 r"\newcommand{\nFxCorelsixteenkWBsixtyOwnMapDraws}{2}", r"\newcommand{\nFxNSettingsAnalysed}{5}"):
        assert line in tex, line
    body = (c["dir"] / "tab_factorial_body.tex").read_text(encoding="utf-8")
    assert r"enron & B60 & \multicolumn{4}{c}{incomplete} & \mbox{--} & \mbox{--} & \mbox{--} \\" in body
    assert r"bibtex & B60 & R1$_{4}$ +.027 & R1$_{4}$ +.11 &" in body
    assert r"Instacart & fixed & \mbox{--} & \mbox{--} & R1$_{3}$ " in body
    cat = strip_kept((c["dir"] / "tab_factorial_categories_body.tex").read_text(encoding="utf-8"))  # C49's column taken out
    assert r"corel16k & \multicolumn{4}{c}{incomplete} \\" in cat and r"enron & \multicolumn{4}{c}{incomplete} \\" in cat


# grouping rule on constructed cells --------------------------------------------------------------------------------


def _cells(codes, n=None):
    n = n or [5] * len(codes)
    words = {"R1": "R1 stable twin advantage", "R2": "R2 weighted advantage", "R3": "R3 practically equivalent", "R4": "R4 directional twin advantage", "R5": "R5 unresolved"}
    return [(s, fd.Cell("incomplete" if c == "incomplete" else words[c] + ("" if k == 5 else f" (n = {k})"), k)) for s, c, k in zip(fd.SETTINGS, codes, n)]


def test_grouping_rule_of_section_6():
    assert fd.across_statement(_cells(["R3"] * 6)) == "the two stayed within the margin in every draw in every setting"
    assert fd.across_statement(_cells(["R1"] * 6, [5, 5, 5, 4, 5, 3])) == f"{EVERY} (n = 4 on bibtex, n = 3 on enron)"
    # R1 and R4 are different categories: no "in every setting", one clause for their shared words
    assert fd.across_statement(_cells(["R1", "R4", "R1", "R1", "R4", "R1"])) == f"the twin led in every draw on {SIX}"
    assert fd.predicate_statement(_cells(["R5", "R1", "R1", "R2", "R1", "R5"])) == (
        "trailed or led its twin depending on the draw on Santander LightGBM and enron, "
        "trailed its twin in every draw on Santander XGBoost, corel5k and corel16k, and led its twin in every draw on bibtex"
    )
    for text in (fd.across_statement(_cells(["R2", "R3", "R5", "R1", "R4", "incomplete"])),):
        assert "at least one" not in text and "every setting" not in text


def test_generated_words_are_checked():
    fd.check_words("the twin led in every draw")
    for bad in ("the weighted arm never led", "the two are equivalent", "a free gain", "the replication showed"):
        with pytest.raises(SystemExit):
            fd.check_words(bad)


# refusals ----------------------------------------------------------------------------------------------------------


def test_refuses_a_tampered_category_margin_or_setting(cases, tmp_path):
    src = cases["mixed"]["dir"] / "inputs"
    good = json.loads((src / "santander_lgbm_factorial.json").read_text(encoding="utf-8"))
    tampered = {
        "category": lambda r: r["summaries"]["B60"]["w"]["own"]["map_at_k"]["decision"].update(category="R4 directional twin advantage"),
        "margin": lambda r: r["eps"].update(rare_tercile_recall_at_k=0.01),
        "setting": lambda r: r.update(setting="santander_xgb"),
    }
    for name, edit in tampered.items():
        r = copy.deepcopy(good)
        edit(r)
        p = tmp_path / name / "santander_lgbm_factorial.json"
        p.parent.mkdir()
        p.write_text(json.dumps(r), encoding="utf-8")
        with pytest.raises(SystemExit):
            results, _ = fd.load_results(p.parent, {})
            fd.collect(results)


# figures and LaTeX -------------------------------------------------------------------------------------------------


def test_figures_build_at_text_width(cases, tmp_path):
    pytest.importorskip("matplotlib")
    for case in ("mixed", "incomplete", "hybrid"):
        c = cases[case]
        cells = fd.collect(c["results"])
        extra = 0.62 if case == "hybrid" else 0.0  # PREREG_v5: one more setting row (bookmarks), about 0.3 cm per metric row
        for stem, metrics in (("fig_factorial_ecir", ("map", "rare")), ("fig_factorial_map_ecir", ("map",))):
            w, h = fd.draw_figure(cells, tmp_path / case, stem, metrics)  # 7 pt text (display prototype of 2026-09-25)
            assert abs(w - 12.2) < 0.05 and h <= (7.5 if len(metrics) == 2 else 4.1) + extra, (case, stem, w, h)
            assert (tmp_path / case / f"{stem}.pdf").stat().st_size > 5000 and (tmp_path / case / f"{stem}.png").is_file()


def find_pdflatex() -> str | None:
    cands = [os.environ.get("PDFLATEX"), shutil.which("pdflatex"), str(Path.home() / "AppData/Local/Programs/MiKTeX/miktex/bin/x64/pdflatex.exe")]
    return next((c for c in cands if c and Path(c).is_file()), None)


DOC = r"""\documentclass{llncs}
\usepackage[T1]{fontenc}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{amsmath,amssymb}
\input{factorial_numbers.tex}
\newsavebox\fxbox
\begin{document}
\typeout{FXWIDTH textwidth=\the\textwidth}
\sbox\fxbox{\input{tab_factorial_body.tex}}\typeout{FXWIDTH body=\the\wd\fxbox}\typeout{FXHEIGHT body=\the\ht\fxbox}
\sbox\fxbox{\input{tab_factorial_categories_body.tex}}\typeout{FXWIDTH categories=\the\wd\fxbox}\typeout{FXHEIGHT categories=\the\ht\fxbox}
\sbox\fxbox{\input{tab_factorial_secondary_body.tex}}\typeout{FXWIDTH secondary=\the\wd\fxbox}
\begin{table}[t]\caption{Body.}\centering\input{tab_factorial_body.tex}\end{table}
\begin{table}[t]\caption{Categories.}\centering\input{tab_factorial_categories_body.tex}\end{table}
\begin{figure}[t]\centering\includegraphics[width=\textwidth]{fig_factorial_ecir.pdf}\caption{Figure.}\end{figure}
\nFxThesis{} \nFxThesisIc{} \nFxOverrideWzero{} Selected: $c=\nFxSlgbmSelWBstarCap$, $T=\nFxSlgbmSelWBstarTrees$;
range $\nFxSlgbmWBsixtyOwnMapMin$ to $\nFxSlgbmWBsixtyOwnMapMax$.
\begin{table}\caption{Secondary.}\centering\input{tab_factorial_secondary_body.tex}\end{table}
\clearpage
{\scriptsize %s}
\end{document}
"""


@pytest.mark.parametrize("case", ["mixed", "incomplete", "hybrid"])
def test_tables_and_macros_compile_and_fit_the_text_width(cases, case, tmp_path):
    exe = find_pdflatex()
    if exe is None:
        pytest.skip("pdflatex not found")
    pytest.importorskip("matplotlib")
    d = tmp_path / case
    shutil.copytree(cases[case]["dir"], d, ignore=shutil.ignore_patterns("inputs"))
    fd.draw_figure(fd.collect(cases[case]["results"]), d, "fig_factorial_ecir", ("map", "rare"))
    names = re.findall(r"\\newcommand\{\\(nFx[A-Za-z]+)\}", (d / "factorial_numbers.tex").read_text(encoding="utf-8"))
    assert len(names) == len(set(names)) > 800
    (d / "doc.tex").write_text(DOC % " ".join(f"\\{n}{{}}" for n in names), encoding="utf-8", newline="\n")
    run = subprocess.run([exe, "-interaction=nonstopmode", "-halt-on-error", "doc.tex"], cwd=d, capture_output=True, text=True, timeout=300)
    assert run.returncode == 0, run.stdout[-3000:]
    widths = {k: float(v) for k, v in re.findall(r"FXWIDTH (\w+)=([\d.]+)pt", run.stdout)}
    heights = {k: float(v) for k, v in re.findall(r"FXHEIGHT (\w+)=([\d.]+)pt", run.stdout)}
    print(case, {k: f"{v / 72.27 * 2.54:.2f} cm" for k, v in widths.items()}, {k: f"{v / 72.27 * 2.54:.2f} cm high" for k, v in heights.items()})
    assert widths["body"] <= widths["textwidth"] and widths["secondary"] <= widths["textwidth"], widths
    # the categories-only variant: narrower, and about two thirds of the height
    assert widths["categories"] < 0.9 * widths["body"] and heights["categories"] < 0.75 * heights["body"], (widths, heights)
    assert "Overfull" not in run.stdout


# (C45) R5 by the signs of its draws, and the grouping by the printed sentence ------------------------------------------


def _by_rule(points, eps=0.005, se=0.001):
    """A cell whose category is what the registered categorize() returns for these per-draw points."""
    ci95 = [[x - 1.96 * se, x + 1.96 * se] for x in points]
    ci90 = [[x - 1.645 * se, x + 1.645 * se] for x in points]
    cat = fd._registered_categorize()(points, ci95, ci90, eps)["category"]
    return fd.Cell(cat, len(points), list(range(len(points))), list(points))


R5_UP = [0.001, 0.002, 0.009, 0.003, 0.004]  # every draw above zero, median within the margin
R5_DOWN = [-x for x in R5_UP]
R5_MIXED = [-0.008, 0.003, 0.010, -0.002, 0.006]
R5_ZERO = [0.0, 0.002, 0.009, 0.003, 0.004]  # a draw at exactly 0 counts as mixed
R3_PTS = [0.001, -0.001, 0.0015, 0.0, -0.0015]


def test_r5_sentence_and_predicate_follow_the_signs_of_the_draws():
    expected = {
        "up": (R5_UP, "the twin led in every draw, by at most the margin at the median", "trailed its twin in every draw, by at most the margin at the median"),
        "down": (R5_DOWN, "the weighted arm led in every draw, by at most the margin at the median", "led its twin in every draw, by at most the margin at the median"),
        "mixed": (R5_MIXED, "the direction depended on the draw", "trailed or led its twin depending on the draw"),
        "zero": (R5_ZERO, "the direction depended on the draw", "trailed or led its twin depending on the draw"),
    }
    for name, (pts, sentence, predicate) in expected.items():
        c = _by_rule(pts)
        assert c.code == "R5", (name, c.category)
        assert fd.comparison_sentence(c) == sentence, name
        assert fd.PREDICATE[fd.wording(c)] == predicate, name
    four = _by_rule(R5_UP[:4])
    assert four.code == "R5" and fd.comparison_sentence(four) == "the twin led in every draw, by at most the margin at the median (n = 4)"
    # the categories that are not R5 keep their registered words whatever the signs
    assert fd.comparison_sentence(_by_rule([0.020, 0.022, 0.019, 0.021, 0.023])) == "the twin led in every draw"
    assert fd.comparison_sentence(_by_rule(R3_PTS)) == "the two stayed within the margin in every draw"


def test_grouping_keys_on_the_printed_sentence_so_r5_forms_are_separate_groups():
    cells = list(zip(fd.SETTINGS, [_by_rule(R5_UP), _by_rule(R5_MIXED), _by_rule(R5_UP), _by_rule(R3_PTS), _by_rule(R3_PTS), _by_rule(R5_DOWN)]))
    assert [c.code for _, c in cells] == ["R5", "R5", "R5", "R3", "R3", "R5"]
    assert fd.across_statement(cells) == (
        "the twin led in every draw, by at most the margin at the median on Santander LightGBM and corel5k; "
        "the direction depended on the draw on Santander XGBoost; the two stayed within the margin in every draw on bibtex and corel16k; "
        "the weighted arm led in every draw, by at most the margin at the median on enron"
    )
    # a predicate holding a comma: the clauses are joined by semicolons
    assert fd.predicate_statement(cells) == (
        "trailed its twin in every draw, by at most the margin at the median on Santander LightGBM and corel5k; "
        "trailed or led its twin depending on the draw on Santander XGBoost; stayed within the margin of its twin in every draw on bibtex and corel16k; "
        "and led its twin in every draw, by at most the margin at the median on enron"
    )
    # one category (R5) in every setting but two printed sentences: no "in every setting"
    two = [(s, _by_rule(R5_UP if i % 2 else R5_MIXED)) for i, s in enumerate(fd.SETTINGS)]
    assert fd.across_statement(two) == (
        "the direction depended on the draw on Santander LightGBM, corel5k and corel16k; "
        "the twin led in every draw, by at most the margin at the median on Santander XGBoost, bibtex and enron"
    )
    same = [(s, _by_rule(R5_DOWN)) for s in fd.SETTINGS]
    assert fd.across_statement(same) == "the weighted arm led in every draw, by at most the margin at the median in every setting"
    assert fd.predicate_statement(same) == "led its twin in every draw, by at most the margin at the median in every setting"


def test_r1_and_r4_in_every_setting_print_one_clause_in_the_template_too():
    assert fd.predicate_statement(_cells(["R1", "R4", "R1", "R1", "R4", "R1"])) == f"trailed its twin in every draw on {SIX}"


def test_r5_signs_outcome_end_to_end(cases):
    c = cases["r5_signs"]
    s = c["s"]
    cat = c["results"]["santander_lgbm"]["summaries"]["Bstar"]["w0"]["own"]["map_at_k"]["decision"]["category"]
    assert cat == "R5 unresolved (twin not worse by more than eps)"
    assert s["SlgbmWzeroBstarOwnMapSentence"] == "the twin led in every draw, by at most the margin at the median"
    assert s["SxgbWzeroBstarOwnMapSentence"] == "the weighted arm led in every draw, by at most the margin at the median"
    assert s["CorelfivekWzeroBstarOwnMapSentence"] == "the direction depended on the draw"
    assert s["BibtexWzeroBstarOwnMapSentence"] == "the twin led in every draw, by at most the margin at the median (n = 4)"
    assert s["AcrossWzeroBstarOwnMap"] == (
        "the twin led in every draw, by at most the margin at the median on Santander LightGBM and bibtex (n = 4); "
        "the weighted arm led in every draw, by at most the margin at the median on Santander XGBoost; "
        "the direction depended on the draw on corel5k; the two stayed within the margin in every draw on two of the four benchmarks (corel16k and enron)"
    )
    assert s[C] == (
        "From the default start with a fixed 60-tree budget the weighted arm trailed its twin in every draw in every setting (n = 4 on bibtex); "
        "with its cap and budget chosen on validation it trailed its twin in every draw on both Santander learners and the four benchmarks (n = 4 on bibtex). "
        "Started at its weighted prior it trailed its twin in every draw, by at most the margin at the median on Santander LightGBM and bibtex (n = 4); "
        "led its twin in every draw, by at most the margin at the median on Santander XGBoost; trailed or led its twin depending on the draw on corel5k; "
        "and stayed within the margin of its twin in every draw on two of the four benchmarks (corel16k and enron)."
    )
    assert s[C + "Ic"] == "On Instacart, started at its weighted prior, uncapped, with 60 trees, the weighted arm led its twin in every draw, by at most the margin at the median."
    assert s[C + "RareIcLead"] == (
        "On rare-tercile recall@7 on Instacart, started at its weighted prior, uncapped, with 60 trees, "
        "the weighted arm trailed its twin in every draw, by at most the margin at the median."
    )
    assert s[C + "RareLead"] == (
        "On rare-tercile recall@7, from the default start with a fixed 60-tree budget the weighted arm trailed its twin in every draw in every setting (n = 4 on bibtex); "
        "with its cap and budget chosen on validation it trailed its twin in every draw in every setting (n = 4 on bibtex). "
        "Started at its weighted prior it trailed or led its twin depending on the draw on Santander LightGBM, "
        "and stayed within the margin of its twin in every draw on Santander XGBoost and the four benchmarks (n = 4 on bibtex)."
    )
    assert s["OverrideWzero"] == s["OverrideWzeroLead"] == ""
    tex = (c["dir"] / "factorial_numbers.tex").read_text(encoding="utf-8")
    assert r"\newcommand{\nFxSlgbmWzeroBstarOwnMapCategory}{R5}" in tex and r"\newcommand{\nFxOverrideWzeroLead}{}" in tex


# the forms of 1ce7a66 are reproduced (legacy), and the new forms change only the assembled statements --------------

# per case, from scripts/make_factorial_display.py at 1ce7a66 on these mock cases (2026-09-25): SHA-256 (first 16 hex)
# of the sentences (json, sorted keys), of the three tables concatenated, of factorial_numbers.tex, and its length
PINNED_1CE7A66 = {
    "clean": ("8b9808cfd4bef6b6", "bb3371f1189569b7", "11b9dbf431502ac7", 53816),
    "mixed": ("00fbdbd686f8ecfd", "07d99da211e2c51a", "2066657fe99e0c88", 56509),
    "w0_leads": ("2ec255c0ee29bcea", "cb01155461189152", "ff30e8d1cb3574e8", 57494),
    "incomplete": ("7bf15b4c2a4ab4c2", "fb106a9faabd82f4", "d5840c18ac3f36e1", 58280),
    "r5_signs": ("fa4fe068c8830ca2", "31b019dcf1a904c1", "f19c39e38cd6f5fa", 57263),
}
NEW_KEYS = ("InterpBudget", "InterpStart", "InterpUtility", "RecipeRule", "RareShort")
TABLES = ("tab_factorial_body.tex", "tab_factorial_categories_body.tex", "tab_factorial_secondary_body.tex")


def _h(b: bytes) -> str:
    import hashlib

    return hashlib.sha256(b).hexdigest()[:16]


@pytest.mark.parametrize("case", V4_CASES)
def test_legacy_forms_reproduce_1ce7a66_and_nothing_of_prereg_v5_appears_without_its_files(cases, case):
    c = cases[case]
    legacy = c["legacy"]["sentences"]
    assert list(legacy)[-len(NEW_KEYS):] == list(NEW_KEYS)  # the new macros come after every earlier one
    old = {k: v for k, v in legacy.items() if k not in NEW_KEYS}
    s_hash, t_hash, m_hash, m_len = PINNED_1CE7A66[case]
    assert _h(json.dumps(old, sort_keys=True, ensure_ascii=False).encode()) == s_hash
    # the tables hold no assembled statement: the legacy form is 1ce7a66's, and the default form is the same once the
    # C49 "kept" column is taken out (strip_kept)
    assert _h(b"".join((c["legacy_dir"] / t).read_bytes() for t in TABLES)) == t_hash
    assert _h("".join(strip_kept((c["dir"] / t).read_text(encoding="utf-8")) for t in TABLES).encode()) == t_hash
    tex = (c["legacy_dir"] / "factorial_numbers.tex").read_bytes()
    assert _h(tex[:m_len]) == m_hash  # the earlier file, then the new macros appended
    assert b"\\newcommand" not in tex[:m_len].split(b"\n")[-1] and b"nFxInterpBudget" in tex[m_len:]
    # no PREREG_v5 key without its files
    for rec in (c["record"], c["legacy"]):
        assert "prereg_v5" not in rec and not any("Bookmarks" in k or re.search("IcW(?!zero)", k) for k in rec["sentences"])
        assert "mulan_bookmarks" not in rec["categories"]
    # the per-comparison sentences are the registered words in both forms; the forms differ only where settings are named
    assert {k: v for k, v in c["s"].items() if k.endswith("Sentence")} == {k: v for k, v in legacy.items() if k.endswith("Sentence")}


# C46 (1) group names -----------------------------------------------------------------------------------------------

WORDS = {"R1": "R1 stable twin advantage", "R2": "R2 stable weighted advantage", "R3": "R3 practically equivalent", "R4": "R4 directional twin advantage", "R5": "R5 unresolved"}
PTS = {"R1": [0.02] * 5, "R2": [-0.02] * 5, "R3": [0.001] * 5, "R4": [0.008] * 5, "R5": R5_MIXED, "R5+": R5_UP, "R5-": R5_DOWN}


def _c(code: str, n: int = 5):
    """A cell of the given code (R5+ / R5-: R5 with every draw above / below zero) and n draws."""
    if code == "incomplete":
        return fd.Cell()
    return fd.Cell(WORDS[code.rstrip("+-")] + ("" if n == 5 else f" (n = {n})"), n, list(range(n)), list(PTS[code][:n]))


def _grid(spec: dict | None = None, bookmarks: bool = False, ic_w: bool = False, default: str = "R1") -> dict:
    """A full cells dict: spec maps (setting key, arm, budget, metric) -> code (budget "fixed" for Instacart);
    metric "*" sets both metrics; everything else is `default`."""
    spec = spec or {}

    def code(k, a, b, m):
        return spec.get((k, a, b, m), spec.get((k, a, b, "*"), default))

    settings = (*fd.SETTINGS, fd.BOOKMARKS) if bookmarks else fd.SETTINGS
    cells = {s.key: {(a, b, c, m): _c(code(s.key, a, b, m)) for a in fd.ARMS for b in fd.BUDGETS for c in fd.CMPS for m in fd.METRIC_KEYS} for s in settings}
    cells["instacart"] = {(a, fd.FIXED, fd.PRIMARY, m): _c(code("instacart", a, fd.FIXED, m)) for a in (("w", "w0") if ic_w else ("w0",)) for m in fd.METRIC_KEYS}
    return cells


BENCH4 = ("mulan_corel5k", "mulan_bibtex", "mulan_corel16k", "mulan_enron")


def test_group_names_of_c46():
    v4, v5 = fd.Layout(), fd.Layout((*fd.SETTINGS, fd.BOOKMARKS))
    by_key = {s.key: s for s in (*fd.SETTINGS, fd.BOOKMARKS, fd.INSTACART)}

    def m(*keys, n=None):
        n = n or {}
        return [(by_key[k], _c("R1", n.get(k, 5))) for k in keys]

    g = fd.group_names
    assert g(m("santander_lgbm", "santander_xgb"), v4) == "both Santander learners"
    assert g(m("santander_xgb"), v4) == "Santander XGBoost"
    assert g(m(*BENCH4), v4) == "the four benchmarks"
    assert g(m(*BENCH4, "mulan_bookmarks"), v5) == "the five benchmarks"
    assert g(m(*BENCH4), v5) == "four of the five benchmarks (corel5k, bibtex, corel16k and enron)"
    assert g(m("mulan_bibtex", "mulan_enron"), v4) == "two of the four benchmarks (bibtex and enron)"
    assert g(m("mulan_corel16k"), v4) == "corel16k"  # a lone benchmark by name
    assert g(m("santander_lgbm", "santander_xgb", *BENCH4), v4) == "both Santander learners and the four benchmarks"
    assert g(m("santander_lgbm", "mulan_corel5k", "mulan_enron", "instacart"), v4) == "Santander LightGBM, two of the four benchmarks (corel5k and enron) and Instacart"
    # "(n = k)": after a name, or inside the group's parentheses
    assert g(m("santander_lgbm", "santander_xgb", n={"santander_xgb": 4}), v4) == "both Santander learners (n = 4 on Santander XGBoost)"
    assert g(m(*BENCH4, n={"mulan_bibtex": 3}), v4) == "the four benchmarks (n = 3 on bibtex)"
    assert g(m("mulan_corel5k", "mulan_bibtex", n={"mulan_bibtex": 4}), v4) == "two of the four benchmarks (corel5k and bibtex; n = 4 on bibtex)"
    assert g(m("santander_lgbm", "mulan_enron", n={"mulan_enron": 4}), v4) == "Santander LightGBM and enron (n = 4)"
    # the statements use them; the default (and --legacy-c45) names every setting
    cells = _grid({(k, "w0", "Bstar", "*"): "R3" for k in BENCH4})
    s = fd.sentences(cells)
    assert s["AcrossWzeroBstarOwnMap"] == "the twin led in every draw on both Santander learners; the two stayed within the margin in every draw on the four benchmarks"
    assert fd.sentences(cells, legacy=True)["AcrossWzeroBstarOwnMap"] == (
        "the twin led in every draw on Santander LightGBM and Santander XGBoost; the two stayed within the margin in every draw on corel5k, bibtex, corel16k and enron"
    )


# C46 (4) interpretive sentences and (5) the recipe -----------------------------------------------------------------


def _interp(spec, **kw):
    return fd.sentences(_grid(spec, **kw))


def test_interpretive_budget_sentence_follows_its_three_cases():
    assert _interp({("santander_xgb", "w", "Bstar", "map"): "R4"})["InterpBudget"] == fd.INTERP_BUDGET_ALL_H  # R1 and R4 are H
    none_h = {(s.key, "w", "Bstar", "map"): c for s, c in zip(fd.SETTINGS, ["R3", "R5", "R2", "R3", "R5+", "R3"])}
    assert _interp(none_h)["InterpBudget"] == fd.INTERP_BUDGET_NONE_H
    some = _interp({(k, "w", "Bstar", "map"): "R3" for k in BENCH4})
    assert some["InterpBudget"] == (
        "With its cap and training budget chosen on validation, the default-start weight still trailed its twin by more than the margin "
        "at the median on both Santander learners, and not on the four benchmarks."
    )
    # C47 (5): settings analysed in too few draws have their own clause and are never among "the others"
    lead = "With its cap and training budget chosen on validation, the default-start weight "
    no_h = _interp({**none_h, ("mulan_enron", "w", "Bstar", "map"): "incomplete"})  # W at B60 is H (R1) here, so C55 (8)'s clause prints
    assert no_h["InterpBudget"] == lead + "trailed its twin by more than the margin at the median in no analysed setting, so its cost at 60 trees depends on the budget, and was analysed in too few draws on enron."
    some_inc = _interp({("mulan_corel5k", "w", "Bstar", "map"): "R3", ("mulan_bibtex", "w", "Bstar", "map"): "R5",
                        ("mulan_corel16k", "w", "Bstar", "map"): "incomplete", ("mulan_enron", "w", "Bstar", "map"): "incomplete"})
    assert some_inc["InterpBudget"] == (
        lead + "still trailed its twin by more than the margin at the median on both Santander learners, and not on two of the four benchmarks "
        "(corel5k and bibtex), and was analysed in too few draws on two of the four benchmarks (corel16k and enron)."
    )
    h_and_inc = _interp({("santander_xgb", "w", "Bstar", "map"): "incomplete"})  # no analysed setting besides H: no "not on"
    assert h_and_inc["InterpBudget"] == (
        lead + "still trailed its twin by more than the margin at the median on Santander LightGBM and the four benchmarks, "
        "and was analysed in too few draws on Santander XGBoost."
    )
    all_inc = _interp({(s.key, "w", "Bstar", "map"): "incomplete" for s in fd.SETTINGS})  # W at B60 is H (R1): the clause prints (C55 (8))
    assert all_inc["InterpBudget"].endswith("in no analysed setting, so its cost at 60 trees depends on the budget, and was analysed in too few draws on both Santander learners and the four benchmarks.")
    # only MAP@7 and W at B* decide it
    assert _interp({**{(k, "w", "Bstar", "rare"): "R3" for k in BENCH4}, **{(k, "w", "B60", "map"): "R3" for k in BENCH4}})["InterpBudget"] == fd.INTERP_BUDGET_ALL_H


def test_interpretive_start_sentence_follows_its_cases():
    w0 = lambda codes: {(s.key, "w0", "Bstar", "map"): c for s, c in zip(fd.SETTINGS, codes)}  # noqa: E731
    # P where W at B* is H: the second sentence follows
    assert _interp(w0(["R2", "R1", "R3", "R3", "R3", "R3"]))["InterpStart"] == "From its weighted prior the weight led its twin on Santander LightGBM. " + fd.INTERP_START_DEPENDS
    # P where W at B* is not H: no second sentence
    no_dep = _interp({**w0(["R2", "R1", "R3", "R3", "R3", "R3"]), ("santander_lgbm", "w", "Bstar", "map"): "R3"})
    assert no_dep["InterpStart"] == "From its weighted prior the weight led its twin on Santander LightGBM."
    # Instacart's W0 cell counts for P, but has no W at B*: alone it does not bring the second sentence
    ic = _interp({**w0(["R3"] * 6), ("instacart", "w0", "fixed", "map"): "R2"})
    assert ic["InterpStart"] == "From its weighted prior the weight led its twin on Instacart."
    both = _interp({**w0(["R2", "R2", "R3", "R3", "R3", "R3"]), ("instacart", "w0", "fixed", "map"): "R2"})
    assert both["InterpStart"] == "From its weighted prior the weight led its twin on both Santander learners and Instacart. " + fd.INTERP_START_DEPENDS
    assert _interp(w0(["R3"] * 6))["InterpStart"] == fd.INTERP_START_ALL_E
    assert _interp(w0(["R1", "R4", "R1", "R1", "R1", "R1"]))["InterpStart"] == fd.INTERP_START_ALL_H
    assert _interp(w0(["R3", "R3", "R5", "R3", "R3", "R3"]))["InterpStart"] == fd.INTERP_START_OTHER
    assert _interp(w0(["R3", "R3", "R3", "R3", "R3", "incomplete"]))["InterpStart"] == fd.INTERP_START_OTHER
    # with bookmarks, "all" means all seven
    seven = {**w0(["R3"] * 6), ("mulan_bookmarks", "w0", "Bstar", "map"): "R5"}
    assert _interp(seven, bookmarks=True)["InterpStart"] == fd.INTERP_START_OTHER
    assert _interp({**w0(["R3"] * 6), ("mulan_bookmarks", "w0", "Bstar", "map"): "R3"}, bookmarks=True)["InterpStart"] == fd.INTERP_START_ALL_E


def test_interpretive_utility_sentence_and_the_recipe():
    base = {(s.key, "w0", "Bstar", "*"): "R3" for s in fd.SETTINGS}
    assert _interp(base)["InterpUtility"] == ""
    rare_only = {**base, **{(k, "w0", "Bstar", "rare"): "R1" for k in fd.SANTANDER_KEYS}}
    assert _interp(rare_only)["InterpUtility"] == fd.INTERP_UTIL_RARE_ONLY.format(s="both Santander learners")
    map_only = {**base, ("mulan_bibtex", "w0", "Bstar", "map"): "R4"}
    assert _interp(map_only)["InterpUtility"] == fd.INTERP_UTIL_MAP_ONLY.format(s="bibtex")
    assert _interp({**rare_only, ("mulan_bibtex", "w0", "Bstar", "map"): "R4"})["InterpUtility"] == (
        fd.INTERP_UTIL_RARE_ONLY.format(s="both Santander learners") + " " + fd.INTERP_UTIL_MAP_ONLY.format(s="bibtex")
    )
    assert _interp(base)["RecipeRule"] == (
        "Keep the weight only if it beats its twin on one utility fixed in advance and is within the margin or ahead on the other; otherwise keep the twin."
    )


# C47: the rare-label short form, the override lead, the word count ---------------------------------------------------


def test_rare_short_names_only_the_parts_and_settings_that_differ():
    assert _interp({})["RareShort"] == "On rare-tercile recall@7 the same held."
    # one part, one setting
    one = _interp({("mulan_corel5k", "w", "B60", "rare"): "R3"})
    assert one["RareShort"] == (
        "On rare-tercile recall@7 the same held, except that from the default start with a fixed 60-tree budget the weighted arm "
        "stayed within the margin of its twin in every draw on corel5k."
    )
    # every setting differs, all alike: the headline's own "in every setting"
    every = _interp({(s.key, "w", "Bstar", "rare"): "R3" for s in fd.SETTINGS})
    assert every["RareShort"] == (
        "On rare-tercile recall@7 the same held, except that with its cap and budget chosen on validation it stayed within the margin of its twin in every draw in every setting."
    )
    # several parts, group names, and Instacart's sentence whole (PREREG_v5's one sentence when W is there)
    many = _interp({**{(k, "w0", "Bstar", "rare"): "R5" for k in BENCH4}, ("mulan_bookmarks", "w0", "Bstar", "rare"): "R5",
                    ("santander_lgbm", "w", "B60", "rare"): "R4", ("instacart", "w", "fixed", "rare"): "R5+"},
                   bookmarks=True, ic_w=True)
    assert many["RareShort"] == (
        "On rare-tercile recall@7 the same held, except that started at its weighted prior it trailed or led its twin depending on the draw on the five benchmarks; "
        "and on Instacart, uncapped with 60 trees, from the default start the weighted arm trailed its twin in every draw, by at most the margin at the median; "
        "started at its weighted prior it trailed its twin in every draw."
    )  # R1 and R4 print the same predicate: the Santander B60 cell does not differ
    # PREREG_v4's Instacart sentence (no W)
    v4 = _interp({("instacart", "w0", "fixed", "rare"): "R3"})
    assert v4["RareShort"] == (
        "On rare-tercile recall@7 the same held, except that on Instacart, started at its weighted prior, uncapped, with 60 trees, the weighted arm "
        "stayed within the margin of its twin in every draw."
    )


def test_override_lead_only_where_w0_is_r2_at_b60_and_the_headline_does_not_say_led():
    def lead(spec):
        return _interp(spec)["OverrideWzeroLead"]

    r2_60 = {(k, "w0", "B60", "map"): "R2" for k in fd.SANTANDER_KEYS}
    assert lead({**r2_60, **{(k, "w0", "Bstar", "map"): "R3" for k in fd.SANTANDER_KEYS}}) == "On both Santander learners the weighted arm led its twin when started at its weighted prior."
    assert lead({**r2_60, **{(k, "w0", "Bstar", "map"): "R2" for k in fd.SANTANDER_KEYS}}) == ""  # the headline prints "led its twin"
    assert lead({**r2_60, **{(k, "w0", "Bstar", "map"): "R5-" for k in fd.SANTANDER_KEYS}}) == ""  # so does R5 with every draw below 0
    # R5 with draws of both signs prints "trailed or led its twin depending on the draw": not a lead, so the override is printed
    assert lead({**r2_60, **{(k, "w0", "Bstar", "map"): "R5" for k in fd.SANTANDER_KEYS}}) == "On both Santander learners the weighted arm led its twin when started at its weighted prior."
    mixed = {**r2_60, ("santander_lgbm", "w0", "Bstar", "map"): "R2", ("santander_xgb", "w0", "Bstar", "map"): "R3"}
    assert lead(mixed) == "On Santander XGBoost the weighted arm led its twin when started at its weighted prior."
    assert _interp(mixed)["OverrideWzero"] == "On both Santander learners the weighted arm led its twin when started at its weighted prior."
    # never Instacart (its own sentence prints "led its twin"); the rare-label R2 does not make a lead
    assert lead({("instacart", "w0", "fixed", "map"): "R2"}) == ""
    assert lead({(k, "w0", "B60", "rare"): "R2" for k in fd.SANTANDER_KEYS}) == ""
    # legacy (1ce7a66): the lead is the override
    legacy = fd.sentences(_grid(mixed), legacy=True)
    assert legacy["OverrideWzeroLead"] == legacy["OverrideWzero"] == "On Santander LightGBM and Santander XGBoost the weighted arm led its twin when started at its weighted prior."


def test_words_of_the_abstract_block(cases):
    assert fd.count_words("trailed its twin in every draw (n = 4 on bibtex).") == 10  # "=" is not a word
    assert fd.count_words("On rare-tercile recall@7 the same held.") == 6
    for case, c in cases.items():
        s = c["s"]
        block = " ".join(s[k] for k in (C, C + "Ic", "RareShort", "OverrideWzeroLead") if s[k])
        assert c["record"]["words_abstract_block"] == fd.count_words(block), case
        tex = (c["dir"] / "factorial_numbers.tex").read_text(encoding="utf-8")
        assert f"\\newcommand{{\\nFxWordsAbstractBlock}}{{{fd.count_words(block)}}}" in tex, case
    assert {case: c["record"]["words_abstract_block"] for case, c in cases.items() if case in ("clean", "mixed", "w0_leads", "incomplete", "hybrid")} == {
        "clean": 80, "mixed": 132, "w0_leads": 203, "incomplete": 175, "hybrid": 119}


# PREREG_v5: bookmarks and Instacart's W, present by their files only ------------------------------------------------


def test_hybrid_case_with_bookmarks_and_instacart_w(cases):
    c = cases["hybrid"]
    s, rec = c["s"], c["record"]
    assert rec["prereg_v5"] == {"plan": "prereg/PREREG_v5_factorial.md", "settings": [*(x.key for x in fd.SETTINGS), "mulan_bookmarks"], "instacart_arms": ["w", "w0"],
                                "instacart_w": "instacart_factorial.json"}  # W's cell came with Instacart's own analysis file here
    assert list(rec["categories"]) == [*(x.key for x in fd.SETTINGS), "mulan_bookmarks", "instacart"]
    assert s[C] == (
        "From the default start with a fixed 60-tree budget the weighted arm trailed its twin in every draw in every setting; "
        "with its cap and budget chosen on validation it trailed its twin in every draw in every setting. "
        "Started at its weighted prior it stayed within the margin of its twin in every draw on both Santander learners and bookmarks, "
        "and trailed or led its twin depending on the draw on four of the five benchmarks (corel5k, bibtex, corel16k and enron)."
    )
    # PREREG_v5 section 6: one Instacart sentence for both starts, C45 predicates; the rare-label form likewise
    assert s[C + "Ic"] == ("On Instacart, uncapped with 60 trees, from the default start the weighted arm trailed its twin in every draw; "
                           "started at its weighted prior it led its twin in every draw.")
    assert s[C + "RareIcLead"] == "On rare-tercile recall@7 " + fd.lower_first(s[C + "RareIc"]) and s[C + "RareIc"] == s[C + "Ic"]
    assert not any(k.startswith(C) and k.endswith(("IcW", "IcWLead")) for k in s)  # no separate W sentence
    assert s["IcWFixedOwnMapSentence"] == "the twin led in every draw" and s["BookmarksWzeroBstarOwnMapSentence"] == "the two stayed within the margin in every draw"
    assert s["RareShort"] == "On rare-tercile recall@7 the same held."
    assert s["OverrideWzero"] == "On Instacart the weighted arm led its twin when started at its weighted prior." and s["OverrideWzeroLead"] == ""
    # C51 (2): Instacart's W cell is its default-start comparison, H here, so the second start sentence prints
    assert s["InterpBudget"] == fd.INTERP_BUDGET_ALL_H and s["InterpStart"] == "From its weighted prior the weight led its twin on Instacart. " + fd.INTERP_START_DEPENDS
    tex = (c["dir"] / "factorial_numbers.tex").read_text(encoding="utf-8")
    for line in (r"\newcommand{\nFxNSettingsAnalysed}{7}", r"\newcommand{\nFxBookmarksWzeroBstarOwnMapCategory}{R3}", r"\newcommand{\nFxIcWFixedOwnMapCategory}{R1}",
                 r"\newcommand{\nFxIcSelWFixedCap}{\ensuremath{\infty}}", r"\newcommand{\nFxIcSelWFixedTrees}{60}"):
        assert line in tex, line
    body = (c["dir"] / "tab_factorial_body.tex").read_text(encoding="utf-8")
    assert body.index("enron & B60") < body.index("bookmarks & B60") < body.index("Instacart & fixed")
    ic_row = next(ln for ln in strip_kept(body).splitlines() if ln.startswith("Instacart & fixed"))  # C49's column taken out
    assert ic_row.startswith("Instacart & fixed & R1 +") and ic_row.endswith(r"& $\infty$/60 & $\infty$/60 & $\infty$/60 \\") and ic_row.count("R2 $-$") == 2
    cat = (c["dir"] / "tab_factorial_categories_body.tex").read_text(encoding="utf-8")
    assert r"Instacart & \multicolumn{2}{c}{fixed cell: R1 / R1} & \multicolumn{2}{c}{fixed cell: R2 / R2} \\" in strip_kept(cat)
    assert cat.index("enron &") < cat.index("bookmarks &")
    sec = (c["dir"] / "tab_factorial_secondary_body.tex").read_text(encoding="utf-8")
    assert sec.index(r"\emph{enron}") < sec.index(r"\emph{bookmarks}") < sec.index(r"\emph{Instacart}") and "W, fixed &" in sec and "W0, fixed &" in sec


def test_prereg_v5_parts_can_be_forced_and_then_print_incomplete(cases, tmp_path):
    src = cases["mixed"]["dir"] / "inputs"
    plain, _ = fd.load_results(src, {})
    assert "mulan_bookmarks" not in plain
    forced, inputs = fd.load_results(src, {}, with_bookmarks=True)
    assert forced["mulan_bookmarks"] is None
    rec = fd.render(forced, inputs, tmp_path / "forced", figures=False, instacart_w=True)
    s = rec["sentences"]
    assert s["BookmarksWBsixtyOwnMapSentence"] == "too few draws were analysed" and s["IcWFixedOwnMapSentence"] == "too few draws were analysed"
    assert s[C + "WBsixty"].endswith("and was analysed in too few draws on bookmarks")
    assert s[C + "Ic"] == ("On Instacart, uncapped with 60 trees, from the default start the weighted arm was analysed in too few draws; "
                           "started at its weighted prior it stayed within the margin of its twin in every draw.")
    assert rec["missing_settings"] == ["mulan_bookmarks"]
    tex = (tmp_path / "forced" / "factorial_numbers.tex").read_text(encoding="utf-8")
    assert r"\newcommand{\nFxIcSelWFixedCap}{\mbox{--}}" in tex and r"\newcommand{\nFxNSettingsAnalysed}{6}" in tex
    # the command line reads a bookmarks file given by --file
    out = tmp_path / "cli"
    bm = cases["hybrid"]["dir"] / "inputs" / "mulan_bookmarks_factorial.json"
    assert fd.main(["--in", str(src), "--file", f"mulan_bookmarks={bm}", "--out", str(out), "--no-figures"]) == 0
    assert json.loads((out / "factorial_display.json").read_text(encoding="utf-8"))["prereg_v5"]["settings"][-1] == "mulan_bookmarks"


# C49: the registered keep-weight rule applied to the primary categories ----------------------------------------------

KEEP_HEAD = "Under the registered rule (lead on MAP@7 or rare-label recall, and lead or stay within the margin on the other), "  # C50's gloss
NO_KEEP = "from the default start the rule keeps the twin in every setting; from the weighted prior it keeps the twin in every setting"


def _keep(spec, **kw):
    """The verdict after its gloss: C51 (4)'s two clauses with C53's forms; the short form is the same without it."""
    s = _interp(spec, **kw)
    assert s["KeepVerdict"].startswith(KEEP_HEAD)
    assert s["KeepVerdictShort"] == "Under the registered rule, " + s["KeepVerdict"][len(KEEP_HEAD):]
    return s["KeepVerdict"][len(KEEP_HEAD):]


def test_keep_verdict_is_the_recipe_of_c46_on_the_two_categories():
    kept = [("R2", "R2"), ("R2", "R3"), ("R3", "R2")]
    twin = [("R2", "R1"), ("R2", "R4"), ("R2", "R5"), ("R5", "R2"), ("R1", "R2"), ("R3", "R3"), ("R1", "R1"), ("R4", "R3"), ("R5", "R5"), ("R3", "R5")]
    undecided = [("incomplete", "R2"), ("R2", "incomplete"), ("incomplete", "incomplete"), ("R1", "incomplete")]
    for pairs, want in ((kept, "kept"), (twin, "twin"), (undecided, "undecided")):
        for cm, cr in pairs:
            assert fd.keep_verdict(_c(cm), _c(cr)) == want, (cm, cr)
    # R5 by any sign pattern is not R2/R3; fewer draws than five do not change the rule
    assert fd.keep_verdict(_c("R2"), _c("R5-")) == "twin" and fd.keep_verdict(_c("R2", 4), _c("R3", 4)) == "kept"


DEF, PRI = "from the default start the rule ", "; from the weighted prior it "


def test_keep_sentence_branches():
    """C51 (4)'s two clauses in C53's forms, U empty: the twin everywhere, the weight everywhere, or the weight on K and
    the twin elsewhere; group names; Instacart named like a setting, from both starts under PREREG_v5 (C51 (2))."""
    w0 = lambda keys, cm="R2", cr="R3": {**{(k, "w0", "Bstar", "map"): cm for k in keys}, **{(k, "w0", "Bstar", "rare"): cr for k in keys}}  # noqa: E731
    allk = [s.key for s in fd.SETTINGS]
    twin_all = "keeps the twin in every setting"
    # none: every comparison the twin keeps
    assert _keep({}) == NO_KEEP + "."
    # some, with group names; only B* decides (an R2 at B60 does not keep the weight)
    assert _keep({**w0(fd.SANTANDER_KEYS), **{(k, "w", "B60", "*"): "R2" for k in allk}}) == (
        DEF + twin_all + PRI + "keeps the weight on both Santander learners and the twin elsewhere.")
    assert _keep(w0(BENCH4[:3], cm="R3", cr="R2")) == DEF + twin_all + PRI + "keeps the weight on three of the four benchmarks (corel5k, bibtex and corel16k) and the twin elsewhere."
    # all: "the weight in every setting" (Instacart's W0 cell counts from the weighted prior)
    ic = {("instacart", "w0", "fixed", "map"): "R2", ("instacart", "w0", "fixed", "rare"): "R2"}
    assert _keep({**w0(allk), **ic}) == DEF + twin_all + PRI + "keeps the weight in every setting."
    assert _keep({**w0(allk)}) == DEF + twin_all + PRI + "keeps the weight on both Santander learners and the four benchmarks and the twin elsewhere."
    # both starts; the default start at B*
    wb = {(k, "w", "Bstar", "map"): "R2" for k in ("santander_xgb", "mulan_enron")} | {(k, "w", "Bstar", "rare"): "R3" for k in ("santander_xgb", "mulan_enron")}
    assert _keep({**wb, **ic}) == DEF + "keeps the weight on Santander XGBoost and enron and the twin elsewhere" + PRI + "keeps the weight on Instacart and the twin elsewhere."
    # Instacart kept or not; with PREREG_v5's W cell, from both starts
    assert _keep({("instacart", "w0", "fixed", "map"): "R2", ("instacart", "w0", "fixed", "rare"): "R5"}) == NO_KEEP + "."
    assert _keep({**ic, ("instacart", "w", "fixed", "map"): "R3", ("instacart", "w", "fixed", "rare"): "R2"}, ic_w=True) == (
        DEF + "keeps the weight on Instacart and the twin elsewhere" + PRI + "keeps the weight on Instacart and the twin elsewhere.")
    # bookmarks is a benchmark: the five benchmarks
    assert _keep(w0([*BENCH4, "mulan_bookmarks"]), bookmarks=True) == DEF + twin_all + PRI + "keeps the weight on the five benchmarks and the twin elsewhere."


def test_keep_sentence_undecided_clause_of_c53():
    """U not empty: "keeps the weight on K and the twin on T, and it is undecided on U" without an empty part; "is
    undecided in every setting" when K and T are empty; each clause about its own start."""
    inc = lambda keys, starts=("w", "w0"), metric="*": {(k, a, "Bstar", metric): "incomplete" for k in keys for a in starts}  # noqa: E731
    rest = "both Santander learners and three of the four benchmarks (corel5k, bibtex and corel16k)"
    rest_ic = "both Santander learners, three of the four benchmarks (corel5k, bibtex and corel16k) and Instacart"  # its W0 cell, from the weighted prior only
    dflt = f"keeps the twin on {rest}, and it is undecided on enron"
    prior = f"keeps the twin on {rest_ic}, and it is undecided on enron"
    assert _keep(inc(["mulan_enron"])) == DEF + dflt + PRI + prior + "."
    assert _keep(inc(["mulan_corel16k", "mulan_enron"])) == (
        DEF + "keeps the twin on both Santander learners and two of the four benchmarks (corel5k and bibtex), and it is undecided on two of the four benchmarks (corel16k and enron)"
        + PRI + "keeps the twin on both Santander learners, two of the four benchmarks (corel5k and bibtex) and Instacart, and it is undecided on two of the four benchmarks (corel16k and enron).")
    # one utility incomplete is enough
    assert _keep(inc(["mulan_enron"], metric="rare")) == DEF + dflt + PRI + prior + "."
    # only one start undecided: only its clause says so
    assert _keep(inc(["mulan_enron"], starts=("w",))) == DEF + dflt + PRI + "keeps the twin in every setting."
    # Instacart's W0 cell from the weighted prior
    assert _keep({**inc(["mulan_enron"]), ("instacart", "w0", "fixed", "map"): "incomplete"}) == (
        DEF + dflt + PRI + f"keeps the twin on {rest}, and it is undecided on enron and Instacart.")
    # kept, twin and undecided in one clause
    kept = {("santander_lgbm", "w0", "Bstar", "map"): "R2", ("santander_lgbm", "w0", "Bstar", "rare"): "R2"}
    assert _keep({**kept, **inc(["mulan_enron"], starts=("w0",))}) == (
        DEF + "keeps the twin in every setting" + PRI + "keeps the weight on Santander LightGBM and the twin on Santander XGBoost, three of the four benchmarks "
        "(corel5k, bibtex and corel16k) and Instacart, and it is undecided on enron.")
    # kept and undecided, no twin
    allk = [s.key for s in fd.SETTINGS]
    w0_all = {**{(k, "w0", "Bstar", "map"): "R2" for k in allk}, **{(k, "w0", "Bstar", "rare"): "R3" for k in allk}, ("mulan_enron", "w0", "Bstar", "rare"): "incomplete"}
    ic = {("instacart", "w0", "fixed", "map"): "R2", ("instacart", "w0", "fixed", "rare"): "R2"}
    assert _keep({**w0_all, **ic}).endswith(PRI + "keeps the weight on both Santander learners, three of the four benchmarks (corel5k, bibtex and corel16k) and Instacart, and it is undecided on enron.")
    # nothing decided from a start: "is undecided in every setting"
    assert _keep(inc(allk, starts=("w",))) == DEF + "is undecided in every setting" + PRI + "keeps the twin in every setting."
    assert _keep({**inc(allk), ("instacart", "w0", "fixed", "rare"): "incomplete"}) == DEF + "is undecided in every setting" + PRI + "is undecided in every setting."


def test_keep_sentence_names_fewer_draws_like_every_assembled_statement():
    cells = _grid({})
    for m, code in (("map", "R2"), ("rare", "R3")):
        cells["mulan_bibtex"][("w0", "Bstar", "own", m)] = _c(code, 4)
    s = fd.sentences(cells)
    assert s["KeepVerdict"] == KEEP_HEAD + DEF + "keeps the twin in every setting" + PRI + "keeps the weight on bibtex (n = 4) and the twin elsewhere."
    assert fd.keep_verdicts(cells, fd.layout_of_cells(cells))["mulan_bibtex"] == {"w": "twin", "w0": "kept"}


def test_keep_verdicts_of_the_mock_cases(cases):
    und = ", and it is undecided on two of the four benchmarks (corel16k and enron)"
    two = "both Santander learners and two of the four benchmarks (corel5k and bibtex; n = 4 on bibtex)"
    want = {
        "clean": NO_KEEP + ".",
        "mixed": NO_KEEP + ".",  # W0 is R2 on MAP@7 but R5 on rare-label recall at B*
        "w0_leads": DEF + "keeps the twin in every setting" + PRI + "keeps the weight on both Santander learners and three of the four benchmarks "
                    "(corel5k, bibtex and corel16k) and the twin elsewhere.",
        "incomplete": DEF + f"keeps the twin on {two}{und}" + PRI + "keeps the twin on both Santander learners, two of the four benchmarks "
                      f"(corel5k and bibtex; n = 4 on bibtex) and Instacart (n = 3){und}.",
        "r5_signs": NO_KEEP + ".",
        "hybrid": DEF + "keeps the twin in every setting" + PRI + "keeps the weight on Instacart and the twin elsewhere.",
    }
    for case, tail in want.items():
        c = cases[case]
        s, rec = c["s"], c["record"]
        assert s["KeepVerdict"] == KEEP_HEAD + tail, case
        assert s["KeepVerdictShort"] == "Under the registered rule, " + tail, case
        kv = rec["keep_verdict"]
        assert kv["sentence"] == s["KeepVerdict"] and kv["sentence_short"] == s["KeepVerdictShort"]
        assert list(kv["verdicts"]) == list(rec["categories"]), case  # every setting, Instacart last
        tex = (c["dir"] / "factorial_numbers.tex").read_text(encoding="utf-8")
        assert f"\\newcommand{{\\nFxKeepVerdict}}{{{s['KeepVerdict']}}}" in tex and "\\newcommand{\\nFxKeepVerdictShort}{" in tex
        # the legacy (1ce7a66) forms carry neither the sentence nor the column
        assert "KeepVerdict" not in c["legacy"]["sentences"] and "keep_verdict" not in c["legacy"]
        assert fd.KEPT_COMMENT not in (c["legacy_dir"] / "tab_factorial_categories_body.tex").read_text(encoding="utf-8")
    assert cases["w0_leads"]["record"]["keep_verdict"]["verdicts"]["mulan_enron"] == {"w": "twin", "w0": "twin"}
    assert cases["hybrid"]["record"]["keep_verdict"]["verdicts"]["instacart"] == {"w": "twin", "w0": "kept"}
    assert cases["clean"]["record"]["keep_verdict"]["verdicts"]["instacart"] == {"w0": "twin"}


def test_kept_column_in_both_tables(cases):
    def rows(case, table):
        return (cases[case]["dir"] / table).read_text(encoding="utf-8").splitlines()

    body, cat = "tab_factorial_body.tex", "tab_factorial_categories_body.tex"
    # w0_leads: the weight kept from its weighted prior on five settings; enron and Instacart keep the twin; C51 (4)'s
    # marks: W in the default-start slot, W0 in the weighted-prior slot
    assert r"corel5k & R1 / R1 & R4 / R5 & R3 / R3 & R2 / R2 & {\scriptsize N/W0} \\" in rows("w0_leads", cat)
    assert r"enron & R1 / R1 & R3 / R3 & R3 / R3 & R3 / R5 & {\scriptsize N/N} \\" in rows("w0_leads", cat)
    assert rows("w0_leads", cat)[-4].endswith(r"& {\scriptsize \mbox{--}/N} \\")  # Instacart: no default-start comparison under PREREG_v4
    # the body table: the mark in the B* rows and Instacart's row only; the B60 rows as before
    b = rows("w0_leads", body)
    assert sum(ln.endswith(r"{\scriptsize N/W0} \\") for ln in b) == 5 and all(r"\scriptsize" not in ln for ln in b if " & B60 & " in ln)
    assert next(ln for ln in b if ln.startswith("Instacart & fixed")).endswith(r"& {\scriptsize \mbox{--}/N} \\")
    # incomplete: undecided; hybrid: Instacart W and W0 (the audit's "N/W0")
    assert r"corel16k & \multicolumn{4}{c}{incomplete} & {\scriptsize ?/?} \\" in rows("incomplete", cat)
    assert r" & B$^{*}$ & \multicolumn{4}{c}{incomplete} & \mbox{--} & \mbox{--} & \mbox{--} & {\scriptsize ?/?} \\" in rows("incomplete", body)
    assert r"Instacart & \multicolumn{2}{c}{fixed cell: R1 / R1} & \multicolumn{2}{c}{fixed cell: R2 / R2} & {\scriptsize N/W0} \\" in rows("hybrid", cat)
    kept_w = fd.keep_cell({"x": {"w": "kept", "w0": "undecided"}}, "x")
    assert kept_w == r"{\scriptsize W/?}"
    assert r"bookmarks & R1 / R1 & R1 / R1 & R3 / R3 & R3 / R3 & {\scriptsize N/N} \\" in rows("hybrid", cat)
    for case in cases:  # header and comment in both tables of every case; taking the column out gives the legacy tables
        for t in (body, cat):
            text = (cases[case]["dir"] / t).read_text(encoding="utf-8")
            assert fd.KEPT_COMMENT in text and " & kept \\\\" in text, (case, t)
            assert strip_kept(text) == (cases[case]["legacy_dir"] / t).read_text(encoding="utf-8"), (case, t)


# C50 (proposed): the abstract's interpretive sentence, its override and its word count ---------------------------------


def test_abstract_interp_joins_the_budget_and_start_sentences():
    # the budget sentence lower-cased after "On MAP@7,", the start sentence joined with ", and"
    assert _interp({})["AbstractInterp"] == (
        "On MAP@7, choosing each arm's cap and training budget on validation did not remove the default-start weight's cost, "
        "and even from its weighted prior the weight trailed its twin by more than the margin at the median in every setting.")
    # the conditional second start sentence stays its own sentence; no utilities sentence
    dep = _interp({("santander_lgbm", "w0", "Bstar", "map"): "R2", ("mulan_bibtex", "w0", "Bstar", "rare"): "R1", ("mulan_bibtex", "w0", "Bstar", "map"): "R3"})
    assert dep["InterpUtility"] != "" and dep["AbstractInterp"] == (
        "On MAP@7, choosing each arm's cap and training budget on validation did not remove the default-start weight's cost, "
        "and from its weighted prior the weight led its twin on Santander LightGBM. Whether a class weight pays therefore depends on where the booster starts.")
    # P where W at B* is not H: one sentence
    one = _interp({("santander_lgbm", "w0", "Bstar", "map"): "R2", ("santander_lgbm", "w", "Bstar", "map"): "R3"})
    assert one["AbstractInterp"] == (
        "On MAP@7, with its cap and training budget chosen on validation, the default-start weight still trailed its twin by more than the margin "
        "at the median on Santander XGBoost and the four benchmarks, and not on Santander LightGBM, and from its weighted prior the weight led its twin on Santander LightGBM.")
    for s in (dep, one):
        assert s["AbstractInterp"].startswith("On MAP@7, ") and "rare-tercile" not in s["AbstractInterp"]


def test_abstract_override_only_where_w0_is_r2_at_b60_but_not_at_bstar():
    def ov(spec):
        return _interp(spec)["AbstractOverride"]

    r2_60 = {(k, "w0", "B60", "map"): "R2" for k in fd.SANTANDER_KEYS}
    assert ov({}) == "" and ov({**r2_60, **{(k, "w0", "Bstar", "map"): "R2" for k in fd.SANTANDER_KEYS}}) == ""
    assert ov({**r2_60, **{(k, "w0", "Bstar", "map"): "R3" for k in fd.SANTANDER_KEYS}}) == (
        "On both Santander learners the weighted arm led its twin when started at its weighted prior.")
    # not R2 at B* is enough, whatever B* prints (unlike C47's lead, an R5 with every draw below 0 counts)
    assert ov({**r2_60, **{(k, "w0", "Bstar", "map"): "R5-" for k in fd.SANTANDER_KEYS}}) == (
        "On both Santander learners the weighted arm led its twin when started at its weighted prior.")
    assert ov({**r2_60, ("santander_lgbm", "w0", "Bstar", "map"): "R2", ("santander_xgb", "w0", "Bstar", "map"): "R1"}) == (
        "On Santander XGBoost the weighted arm led its twin when started at its weighted prior.")
    # never Instacart; the rare-label R2 does not count
    assert ov({("instacart", "w0", "fixed", "map"): "R2"}) == ""
    assert ov({(k, "w0", "B60", "rare"): "R2" for k in fd.SANTANDER_KEYS}) == ""


def test_words_of_the_c50_abstract_block(cases):
    for case, c in cases.items():
        s = c["s"]
        text = " ".join([*(s[k] for k in ("AbstractInterp", "AbstractOverride", "KeepVerdict") if s[k]), "Every primary factorial comparison is tabulated in the paper."])
        n = fd.count_words(text)
        assert c["record"]["words_abstract_c50"] == n, case
        assert f"\\newcommand{{\\nFxWordsAbstractCFifty}}{{{n}}}" in (c["dir"] / "factorial_numbers.tex").read_text(encoding="utf-8"), case
        assert "AbstractInterp" not in c["legacy"]["sentences"] and "words_abstract_c50" not in c["legacy"]
    assert {case: c["record"]["words_abstract_c50"] for case, c in cases.items() if case != "r5_signs"} == {  # C51 (4) / C53's clauses
        "clean": 92, "mixed": 97, "w0_leads": 148, "incomplete": 187, "hybrid": 97}
    assert all(c["s"]["AbstractOverride"] == "" for c in cases.values())
    # C50 (d)'s fixed sentence prints without PREREG_v6
    assert all(c["s"]["AbstractPointer"] == "Every primary factorial comparison is tabulated in the paper." for c in cases.values())


# consistency audit of 2026-09-25: the figure's Instacart W0 cell, C46 (3)'s standard errors ----------------------------


def test_instacart_cells_are_drawn_in_the_b60_panels():
    """Both Instacart cells are 60-tree cells: W0's in the weighted-prior B60 panel, W's (PREREG_v5) in the default-start
    B60 panel; neither in a B* panel."""
    lay = fd.Layout(fd.SETTINGS, ("w", "w0"))
    assert fd.IC_PANEL == {"w0": ("w0", "B60"), "w": ("w", "B60")}
    assert {p: fd.ic_arm_in(p, lay) for p in fd.PANELS} == {("w", "B60"): "w", ("w", "Bstar"): None, ("w0", "B60"): "w0", ("w0", "Bstar"): None}


def test_mean_within_draw_se_table_and_macros(cases, tmp_path):
    """C46 (3): the mean within-draw bootstrap SE per setting, start, budget and utility (the mocks plant a draw SE of
    0.003 for R1, 0.001 for R3, 0.004 for R5 and 0.003 for R2 on MAP@7, four times that on the rare-label utility)."""
    c = cases["hybrid"]
    tab = (c["dir"] / "tab_factorial_se_supp.tex").read_text(encoding="utf-8").splitlines()
    assert r"Santander LightGBM & .0030 / .0120 & .0030 / .0120 & .0010 / .0040 & .0010 / .0040 \\" in tab
    assert r"corel5k & .0030 / .0120 & .0030 / .0120 & .0040 / .0160 & .0040 / .0160 \\" in tab
    assert r"Instacart & \multicolumn{2}{c}{fixed cell: .0030 / .0120} & \multicolumn{2}{c}{fixed cell: .0030 / .0120} \\" in tab
    assert tab.index(r"\midrule") < next(i for i, ln in enumerate(tab) if ln.startswith("bookmarks &"))
    tex = (c["dir"] / "factorial_numbers.tex").read_text(encoding="utf-8")
    for line in (r"\newcommand{\nFxSlgbmSeMapBstarMax}{0.0030}", r"\newcommand{\nFxCorelfivekSeMapBstarMax}{0.0040}",
                 r"\newcommand{\nFxIcSeMapFixedMax}{0.0030}", r"\newcommand{\nFxSeMapRange}{0.0010--0.0040}"):
        assert line in tex, line
    assert c["record"]["mean_within_draw_se"]["santander_lgbm"]["w0/Bstar/map"] == pytest.approx(0.001)
    # a setting without its file: an en dash; without any draw: the range too
    inc = cases["incomplete"]
    assert r"\newcommand{\nFxEnronSeMapBstarMax}{\mbox{--}}" in (inc["dir"] / "factorial_numbers.tex").read_text(encoding="utf-8")
    assert r"enron & \multicolumn{4}{c}{incomplete} \\" in (inc["dir"] / "tab_factorial_se_supp.tex").read_text(encoding="utf-8")
    assert fd.se_macros(_grid({}), fd.Layout())["SeMapRange"] == r"\mbox{--}"
    # an analysis output whose draws lack boot_se is refused
    src = json.loads((c["dir"] / "inputs" / "santander_lgbm_factorial.json").read_text(encoding="utf-8"))
    del src["per_draw"]["h2"]["Bstar"]["w"]["own"]["delta_map"]["boot_se"]
    with pytest.raises(SystemExit, match="boot_se"):
        fd.read_cell(src, "Bstar", "w", "own", "map")


# PREREG_v6 (draft of 2026-09-25, section 6) and C53 -------------------------------------------------------------------


@pytest.fixture(scope="module")
def v6_cases(templates, tmp_path_factory):
    work = tmp_path_factory.mktemp("fxd_v6")
    out = {}
    for case in ("v6_same", "v6_diff"):
        fd.write_inputs(fd.mock_results(case, work, templates), work / case / "inputs")
        loaded, inputs = fd.load_results(work / case / "inputs", {})
        v6, v6_inputs = fd.load_v6(work / case / "inputs", {})
        rec = fd.render(loaded, inputs | v6_inputs, work / case, figures=False, v6=v6)
        legacy = fd.render(loaded, inputs, work / f"{case}_legacy", figures=False, legacy=True, v6=v6)
        plain = fd.render(loaded, inputs, work / f"{case}_plain", figures=False)  # the PREREG_v4/v5 files alone
        out[case] = {"dir": work / case, "plain_dir": work / f"{case}_plain", "record": rec, "s": rec["sentences"], "legacy": legacy, "plain": plain}
    return out


MILD_HEAD = r"With the milder weight $\sqrt{n_-/n_+}$ (Santander LightGBM and the four benchmarks), "


def test_v6_mocks_same_verdicts_and_n0_r2(v6_cases):
    c = v6_cases["v6_same"]
    s, rec = c["s"], c["record"]
    assert s["MildKeepVerdict"] == MILD_HEAD + DEF + "keeps the twin in every setting" + PRI + "keeps the twin in every setting."
    assert s["MildLeads"] == "" and s["AbstractMild"] == r"The milder weight $\sqrt{n_-/n_+}$, run on five of these settings, gave the same verdicts there."
    assert s["AbstractPointer"] == ""  # C50 (d)'s fixed sentence is not printed when (d) prints
    assert s["IcNzero"] == "On Instacart, with both arms started at the weighted arm's prior, the weighted arm led its twin in every draw."
    assert s["IcNzeroRare"] == "On Instacart's rare-tercile recall@7, with both arms started at the weighted arm's prior, the weighted arm led its twin in every draw."
    # (c): the start sentence names Instacart: its first sentence ends with W0 against N0; R2, so the second sentence counts Instacart
    assert s["InterpStart"] == ("From its weighted prior the weight led its twin on Instacart; on Instacart it led a twin also started at that prior "
                                "in every draw. " + fd.INTERP_START_DEPENDS)
    assert s["AbstractInterp"].endswith("and from its weighted prior the weight led its twin on Instacart; on Instacart it led a twin also started at that prior "
                                        "in every draw. " + fd.INTERP_START_DEPENDS)
    assert rec["prereg_v6"]["mild"]["same_verdicts_as_n_neg_over_n_pos"] is True and rec["prereg_v6"]["n0"] == {"w0/fixed/own/map": "R2 stable weighted advantage", "w0/fixed/own/rare": "R2 stable weighted advantage"}
    words = fd.count_words(" ".join(s[k] for k in ("AbstractInterp", "AbstractOverride", "KeepVerdict", "AbstractMild") if s[k]))
    assert rec["words_abstract_c50_mild"] == words and f"\\newcommand{{\\nFxWordsAbstractCFiftyMild}}{{{words}}}" in (c["dir"] / "factorial_numbers.tex").read_text(encoding="utf-8")
    assert rec["inputs"]["instacart_n0"]["file"] == "instacart_n0_factorial.json" and rec["inputs"]["mulan_enron_mild"]["file"] == "mulan_enron_mild_factorial.json"


def test_v6_mocks_differing_verdicts_and_n0_r1(v6_cases):
    c = v6_cases["v6_diff"]
    s = c["s"]
    x = "keeps the twin in every setting"
    y = "keeps the weight on two of the four benchmarks (corel5k and bibtex) and the twin elsewhere"
    assert s["MildKeepVerdict"] == MILD_HEAD + DEF + x + PRI + y + "."
    assert s["AbstractMild"] == r"With the milder weight $\sqrt{n_-/n_+}$ (five settings), " + DEF + x + PRI + y + "."
    assert s["MildLeads"] == "With the milder weight the weighted arm led its twin in every draw on MAP@7 from its weighted prior at B$^{*}$ on two of the four benchmarks (corel5k and bibtex)."
    assert s["IcNzero"].endswith("the weighted arm trailed its twin in every draw.")
    # (c) for every category: the clause prints; R1, so no second sentence (Instacart does not count)
    assert s["InterpStart"] == "From its weighted prior the weight led its twin on Instacart; on Instacart it trailed a twin also started at that prior in every draw."
    cat = (c["dir"] / "tab_factorial_categories_body.tex").read_text(encoding="utf-8")
    assert r"corel5k & R1 / R1 & R1 / R1 & R5 / R5 & R5 / R5 & {\scriptsize N/N} & {\scriptsize N/W0} \\" in cat
    assert r"Santander XGBoost & R1 / R1 & R1 / R1 & R3 / R3 & R3 / R3 & {\scriptsize N/N} & \mbox{--} \\" in cat
    assert r"Instacart, twin N0 & \mbox{--} & \mbox{--} & \multicolumn{2}{c}{fixed cell: R1 / R1} & \mbox{--} & \mbox{--} \\" in cat
    sup = (c["dir"] / "tab_factorial_mild_categories_supp.tex").read_text(encoding="utf-8")
    assert r"corel5k & R1 / R1 & R1 / R1 & R1 / R1 & R2 / R3 & {\scriptsize N/W0} \\" in sup and "Santander XGBoost" not in sup and "Instacart" not in sup
    assert c["record"]["prereg_v6"]["mild"]["verdicts"]["mulan_bibtex"] == {"w": "twin", "w0": "kept"}


def test_v6_parts_print_only_with_their_files(v6_cases):
    for c in v6_cases.values():
        # without the PREREG_v6 files (plain) or in the legacy forms, nothing of PREREG_v6 appears
        for rec in (c["plain"], c["legacy"]):
            assert "prereg_v6" not in rec and not any(k.startswith(("Mild", "IcNzero")) or k == "AbstractMild" for k in rec["sentences"])
        assert "also started at that prior" not in c["plain"]["sentences"]["InterpStart"]
        assert "mild" not in (c["plain_dir"] / "tab_factorial_categories_body.tex").read_text(encoding="utf-8").split("\\midrule")[0]
        assert not (c["plain_dir"] / "tab_factorial_mild_categories_supp.tex").exists()
        assert c["plain"]["sentences"]["AbstractPointer"] == "Every primary factorial comparison is tabulated in the paper."


def _v6_cells(mild: dict | None = None, n0: str | None = None, n0_n: int = 5, **kw) -> dict:
    """_grid's cells plus PREREG_v6's: mild {(setting, arm, budget, metric): code} (default R1) and N0's code."""
    cells = _grid(kw.pop("spec", {}), **kw)
    if mild is not None:
        cells[fd.MILD_KEY] = {k: {(a, b, c, m): _c(mild.get((k, a, b, m), mild.get((k, a, b, "*"), "R1"))) for a in fd.ARMS for b in fd.BUDGETS for c in fd.CMPS for m in fd.METRIC_KEYS}
                              for k in fd.MILD_SETTINGS}
    if n0 is not None:
        cells[fd.N0_KEY] = {("w0", fd.FIXED, fd.PRIMARY, m): _c(n0, n0_n) for m in fd.METRIC_KEYS}
    return cells


def test_start_sentence_with_n0_for_every_category():
    ic = {("instacart", "w0", "fixed", "map"): "R2", ("instacart", "w", "fixed", "map"): "R1"}
    two = {**ic, ("santander_lgbm", "w0", "Bstar", "map"): "R2", ("santander_lgbm", "w", "Bstar", "map"): "R3"}
    lead = "From its weighted prior the weight led its twin on Instacart; on Instacart "
    tw = "a twin also started at that prior"
    for code, pred in (("R2", f"it led {tw} in every draw"), ("R1", f"it trailed {tw} in every draw"), ("R3", f"it stayed within the margin of {tw} in every draw"),
                       ("R4", f"it trailed {tw} in every draw"), ("R5", f"it trailed or led {tw} depending on the draw"),
                       ("incomplete", f"its comparison with {tw} was analysed in too few draws")):
        s = fd.sentences(_v6_cells(spec=ic, ic_w=True, n0=code))
        # the second sentence counts Instacart (its W cell is H) only when W0 against N0 is R2
        assert s["InterpStart"] == lead + pred + "." + (" " + fd.INTERP_START_DEPENDS if code == "R2" else ""), code
        # with a second P setting whose W at B* is not H: the clause after the whole list
        s2 = fd.sentences(_v6_cells(spec=two, ic_w=True, n0=code))
        assert s2["InterpStart"].startswith("From its weighted prior the weight led its twin on Santander LightGBM and Instacart; on Instacart " + pred)
    # "(n = k)" follows the predicate; R2 with fewer draws still counts
    s = fd.sentences(_v6_cells(spec=ic, ic_w=True, n0="R2", n0_n=4))
    assert s["InterpStart"] == lead + "it led " + tw + " in every draw (n = 4). " + fd.INTERP_START_DEPENDS
    # without N0, as before (C51 (2): Instacart's W cell counts); Instacart not in P: no clause
    assert fd.sentences(_v6_cells(spec=ic, ic_w=True))["InterpStart"] == "From its weighted prior the weight led its twin on Instacart. " + fd.INTERP_START_DEPENDS
    assert fd.sentences(_v6_cells(spec={}, n0="R1"))["InterpStart"] == fd.INTERP_START_ALL_H
    # PREREG_v4 (no W cell): Instacart never counts in the condition
    assert fd.sentences(_v6_cells(spec={("instacart", "w0", "fixed", "map"): "R2"}, n0="R2"))["InterpStart"] == lead + "it led " + tw + " in every draw."


def test_mild_abstract_sentence_same_only_when_every_verdict_is_decided_and_equal():
    same = r"The milder weight $\sqrt{n_-/n_+}$, run on five of these settings, gave the same verdicts there."
    assert fd.sentences(_v6_cells(mild={}))["AbstractMild"] == same
    kept = {(k, "w0", "Bstar", "map"): "R2" for k in ("santander_lgbm", "mulan_enron")} | {(k, "w0", "Bstar", "rare"): "R3" for k in ("santander_lgbm", "mulan_enron")}
    assert fd.sentences(_v6_cells(spec=kept, mild=kept))["AbstractMild"] == same  # the same verdicts, some kept
    diff = fd.sentences(_v6_cells(spec=kept, mild={}))["AbstractMild"]
    assert diff == r"With the milder weight $\sqrt{n_-/n_+}$ (five settings), " + DEF + "keeps the twin in every setting" + PRI + "keeps the twin in every setting."
    # undecided on both sides is equal but not decided: the differing form
    inc = {("mulan_enron", a, "Bstar", "*"): "incomplete" for a in fd.ARMS}
    both = fd.sentences(_v6_cells(spec=inc, mild=inc))["AbstractMild"]
    assert both.startswith(r"With the milder weight $\sqrt{n_-/n_+}$ (five settings), ") and both.endswith(
        "it keeps the twin on Santander LightGBM and three of the four benchmarks (corel5k, bibtex and corel16k), and it is undecided on enron.")
    # the milder weight's kept everywhere: C53's "the weight in every setting" (five settings)
    allw = {(k, "w", "Bstar", "map"): "R2" for k in fd.MILD_SETTINGS} | {(k, "w", "Bstar", "rare"): "R2" for k in fd.MILD_SETTINGS}
    assert fd.sentences(_v6_cells(mild=allw))["MildKeepVerdict"] == MILD_HEAD + DEF + "keeps the weight in every setting" + PRI + "keeps the twin in every setting."


def test_mild_leads_one_clause_per_group():
    mild = {("santander_lgbm", "w", "B60", "rare"): "R2", ("mulan_bibtex", "w", "B60", "rare"): "R2", ("mulan_enron", "w0", "Bstar", "map"): "R2",
            ("mulan_corel5k", "w0", "Bstar", "map"): "R2", ("mulan_corel16k", "w0", "Bstar", "map"): "R2", ("mulan_bibtex", "w0", "Bstar", "map"): "R2"}
    s = fd.sentences(_v6_cells(mild=mild))
    assert s["MildLeads"] == ("With the milder weight the weighted arm led its twin in every draw on MAP@7 from its weighted prior at B$^{*}$ on the four benchmarks; "
                              "on rare-tercile recall@7 from the default start at B60 on Santander LightGBM and bibtex.")
    assert fd.sentences(_v6_cells(mild={}))["MildLeads"] == ""
    # group names over the five settings: never "both Santander learners"; the benchmarks counted as four
    assert fd.group_names([(s, _c("R1")) for s in fd.MILD_LAYOUT.settings], fd.MILD_LAYOUT) == "Santander LightGBM and the four benchmarks"


V6_DOC = r"""\documentclass{llncs}
\usepackage[T1]{fontenc}
\usepackage{booktabs}
\usepackage{amsmath,amssymb}
\input{factorial_numbers.tex}
\newsavebox\fxbox
\begin{document}
\typeout{FXWIDTH textwidth=\the\textwidth}
\sbox\fxbox{\input{tab_factorial_categories_body.tex}}\typeout{FXWIDTH categories=\the\wd\fxbox}
\sbox\fxbox{\input{tab_factorial_mild_categories_supp.tex}}\typeout{FXWIDTH mild=\the\wd\fxbox}
\sbox\fxbox{\input{tab_factorial_se_supp.tex}}\typeout{FXWIDTH se=\the\wd\fxbox}
\sbox\fxbox{\input{tab_factorial_body.tex}}\typeout{FXWIDTH body=\the\wd\fxbox}
\nFxKeepVerdict{} \nFxMildKeepVerdict{} \nFxMildLeads{} \nFxAbstractMild{} \nFxIcNzero{} \nFxIcNzeroRare{} \nFxInterpStart{} \nFxSeMapRange{}
\nFxMildThesis{} \nFxMildThesisRareLead{} \nFxAbstractPointer{}
\end{document}
"""


@pytest.mark.parametrize("case", ["v6_same", "v6_diff"])
def test_v6_tables_and_macros_compile_within_the_text_width(v6_cases, case, tmp_path):
    exe = find_pdflatex()
    if exe is None:
        pytest.skip("pdflatex not found")
    d = tmp_path / case
    shutil.copytree(v6_cases[case]["dir"], d, ignore=shutil.ignore_patterns("inputs"))
    (d / "doc.tex").write_text(V6_DOC, encoding="utf-8", newline="\n")
    run = subprocess.run([exe, "-interaction=nonstopmode", "-halt-on-error", "doc.tex"], cwd=d, capture_output=True, text=True, timeout=300)
    assert run.returncode == 0, run.stdout[-3000:]
    widths = {k: float(v) for k, v in re.findall(r"FXWIDTH (\w+)=([\d.]+)pt", run.stdout)}
    assert all(widths[k] <= widths["textwidth"] for k in ("categories", "mild", "se", "body")), widths
    assert "Overfull" not in run.stdout


def test_load_v6_checks_roles_and_names(v6_cases, tmp_path):
    src = v6_cases["v6_diff"]["dir"] / "inputs"
    good = json.loads((src / "mulan_bibtex_mild_factorial.json").read_text(encoding="utf-8"))
    for name, edit in (("roles", lambda r: r["arm_configs"].update(w="fx_w_c{cap}_{draw}")), ("setting", lambda r: r.update(setting="mulan_bibtex")),
                       ("margin", lambda r: r["eps"].update(map_at_k=0.01))):
        d = tmp_path / name
        d.mkdir()
        r = copy.deepcopy(good)
        edit(r)
        (d / "mulan_bibtex_mild_factorial.json").write_text(json.dumps(r), encoding="utf-8")
        with pytest.raises(SystemExit):
            fd.load_v6(d, {})
    n0 = json.loads((src / "instacart_n0_factorial.json").read_text(encoding="utf-8"))
    n0["compared_cells"]["fixed"]["w0"]["own"]["twin"] = "fx_n_cinf_{draw}"
    d = tmp_path / "n0"
    d.mkdir()
    (d / "instacart_n0_factorial.json").write_text(json.dumps(n0), encoding="utf-8")
    with pytest.raises(SystemExit):
        fd.load_v6(d, {})
    assert fd.load_v6(tmp_path / "nothing", {}) == ({"mild": None, "n0": None}, {})

# the verdict matrix and the per-draw figures' glyphs (display prototype, 2026-09-25) -------------------------------------


def _lum(hex_colour: str) -> float:
    """Relative luminance (Rec. 601) of a #RRGGBB colour, 0 black to 1 white."""
    r, g, b = (int(hex_colour[i:i + 2], 16) for i in (1, 3, 5))
    return (0.299 * r + 0.587 * g + 0.114 * b) / 255


def test_every_category_code_has_its_own_greyscale_safe_glyph():
    """The word says who led in every draw, the fill how the registered rule classed it: R1 and R4 share the word
    "twin" and differ in fill; every R5 form (C45, by the signs of the draws) has the dashed "unresolved" outline, its
    word "twin" / "mixed" / "weight"; R2 is the only "weight" on a solid outline; incomplete is hatched. No glyph says
    more than its category, and the key prints each glyph's code."""
    want = {"R1": "twin", "R4": "twin", "R3": "≈", "R2": "weight", "R5+": "twin", "R5": "mixed", "R5-": "weight", "incomplete": "few"}
    assert set(fd.GLYPH) == set(want) == set(fd.SENTENCE)  # one glyph per printed wording
    for code, word in want.items():
        c = _c(code)
        assert fd.wording(c) == code and fd.glyph(c).label == word, code
    # cells whose category the registered categorize() returns, R5 split by the signs of their draws
    for pts, code in ((R5_UP, "R5+"), (R5_DOWN, "R5-"), (R5_MIXED, "R5"), (R5_ZERO, "R5"), (R3_PTS, "R3"), ([0.020, 0.022, 0.019, 0.021, 0.023], "R1")):
        assert fd.glyph(_by_rule(pts)) is fd.GLYPH[code], pts
    assert fd.glyph(fd.Cell()) is fd.GLYPH["incomplete"]  # an absent setting or comparison
    # every code's (word, fill, outline, hatch) is distinct
    styles = {k: (g.label, g.face, g.edge, g.lw, str(g.ls), g.hatch) for k, g in fd.GLYPH.items()}
    assert len(set(styles.values())) == len(styles)
    # greyscale: the solid fills of R1, R4 and R3 differ by at least 0.15 of the luminance range and from white; R2 has
    # the only solid outline; the R5 forms share one dashed outline on white; only incomplete is hatched
    g = fd.GLYPH
    lum = sorted(_lum(g[k].face) for k in ("R1", "R4", "R3")) + [1.0]
    assert all(b - a >= 0.15 for a, b in zip(lum, lum[1:])), lum
    assert _lum(g["R1"].face) < 0.2 and g["R1"].text == g["R4"].text == "#FFFFFF"
    assert g["R2"].face == "#FFFFFF" and g["R2"].ls == "solid" and g["R2"].lw == max(x.lw for x in g.values()) and g["R2"].edge == "#000000"
    assert [k for k, x in g.items() if x.lw and x.ls == "solid"] == ["R2"]
    assert {(g[k].face, g[k].edge, g[k].lw, str(g[k].ls)) for k in ("R5+", "R5", "R5-")} == {(g["R5"].face, g["R5"].edge, g["R5"].lw, str(g["R5"].ls))}
    assert g["R5"].ls != "solid" and g["R5"].face == "#FFFFFF"
    assert [k for k, x in g.items() if x.hatch] == ["incomplete"]
    # direction words only where every draw has that sign: "twin" for R1, R4 and R5 above zero; "weight" for R2 and R5 below
    assert {k for k, x in g.items() if x.label == "twin"} == {"R1", "R4", "R5+"} and {k for k, x in g.items() if x.label == "weight"} == {"R2", "R5-"}
    assert {k: x.code for k, x in g.items()} == {"R1": "R1", "R4": "R4", "R3": "R3", "R2": "R2", "R5+": "R5", "R5": "R5", "R5-": "R5", "incomplete": "< 3 draws"}
    # the kept verdict (C49): keep where the rule keeps the weight, drop where it keeps the twin, ? undecided; the
    # fills follow the categories (outlined: the weight; black: the twin; hatched: undecided)
    kg = fd.KEEP_GLYPH
    assert {v: x.label for v, x in kg.items()} == {"kept": "keep", "twin": "drop", "undecided": "?"}
    assert (kg["kept"].face, kg["kept"].edge, kg["kept"].lw) == (g["R2"].face, g["R2"].edge, g["R2"].lw)
    assert kg["twin"].face == g["R1"].face and kg["undecided"].hatch == g["incomplete"].hatch
    assert fd.FIG_PT >= 7.0 and all(v >= 7.0 for v in fd.FS.values())


def _pdf_font_sizes(path: Path) -> list[float]:
    """The size of every text span in a PDF (PyMuPDF)."""
    pymupdf = pytest.importorskip("pymupdf")
    with pymupdf.open(path) as doc:
        return [span["size"] for page in doc for block in page.get_text("dict")["blocks"] for line in block.get("lines", []) for span in line["spans"] if span["text"].strip()]


def _all_cells(inputs: Path) -> dict:
    loaded, _ = fd.load_results(inputs, {})
    v6, _ = fd.load_v6(inputs, {})
    cells = fd.collect(loaded)
    cells.update(fd.collect_v6(v6))
    return cells


@pytest.mark.parametrize("case", ["clean", "incomplete", "r5_signs", "hybrid", "v6_same", "v6_diff"])
def test_verdict_matrix_rows_verdicts_and_size(cases, v6_cases, case, tmp_path):
    pytest.importorskip("matplotlib")
    cells = _all_cells((v6_cases if case.startswith("v6") else cases)[case]["dir"] / "inputs")
    lay = fd.layout_of_cells(cells)
    rows = fd.verdict_rows(cells, lay)
    # the factorial settings in the plan's order, then Instacart's fixed cell, then W0 against N0 when analysed
    assert [r[0] for r in rows] == [s.name for s in lay.settings] + [fd.IC_LABEL] + ([fd.N0_LABEL] if case.startswith("v6") else [])
    ic = dict(rows)[fd.IC_LABEL]
    assert set(ic) == {(a, "B60", m) for a in lay.ic_arms for m in fd.METRIC_KEYS}  # a 60-tree cell, as in the per-draw figure
    if case.startswith("v6"):
        assert set(dict(rows)[fd.N0_LABEL]) == {("w0", "B60", m) for m in fd.METRIC_KEYS}
    kept = fd.keep_verdicts(cells, lay)
    mild = fd.mild_verdicts(cells) if fd.MILD_KEY in cells else None
    w, h = fd.draw_verdicts(cells, tmp_path, kept, mild)
    assert abs(w - 12.2) < 0.05 and 4.5 <= h <= 6.0, (case, w, h)
    assert (tmp_path / "fig_factorial_verdicts_ecir.pdf").stat().st_size > 5000 and (tmp_path / "fig_factorial_verdicts_ecir.png").is_file()
    # every text at least 7 pt at the LNCS text width (the figure is drawn at that width)
    sizes = _pdf_font_sizes(tmp_path / "fig_factorial_verdicts_ecir.pdf")
    assert len(sizes) > 50 and min(sizes) >= 6.99, (case, min(sizes))
    fd.draw_figure(cells, tmp_path, "fig_factorial_map_ecir", ("map",))
    sizes = _pdf_font_sizes(tmp_path / "fig_factorial_map_ecir.pdf")
    assert len(sizes) > 20 and min(sizes) >= 6.99, (case, min(sizes))
    # without the kept verdicts (the legacy forms) the matrix still builds, narrower columns, no verdict group
    w2, h2 = fd.draw_verdicts(cells, tmp_path / "legacy", None)
    assert abs(w2 - 12.2) < 0.05 and h2 <= h


def test_render_draws_the_verdict_matrix_for_a_mock(v6_cases, tmp_path):
    pytest.importorskip("matplotlib")
    src = v6_cases["v6_diff"]["dir"] / "inputs"
    loaded, inputs = fd.load_results(src, {})
    v6, v6_inputs = fd.load_v6(src, {})
    rec = fd.render(loaded, inputs | v6_inputs, tmp_path, figures=True, v6=v6)
    assert set(rec["figure_sizes_cm"]) == {"fig_factorial_ecir", "fig_factorial_map_ecir", "fig_factorial_rare_ecir", "fig_factorial_verdicts_ecir"}
    for stem in rec["figure_sizes_cm"]:
        assert (tmp_path / f"{stem}.pdf").is_file() and (tmp_path / f"{stem}.png").is_file()


# Stage 2 code (2026-09-26, before any Santander, bookmarks or Instacart result was opened): PREREG_v5 (b)'s Instacart W
# file merged into the display, C55 (8)'s budget clause, PREREG_v6 6 (d)'s fallback into the Conclusion -------------------


@pytest.fixture(scope="module")
def split_case(templates, tmp_path_factory):
    """The hybrid case as the analysis day writes it: Instacart's W cell in instacart_w_factorial.json."""
    work = tmp_path_factory.mktemp("fxd_split")
    results = fd.mock_results("hybrid_split", work, templates)
    fd.write_inputs(results, work / "inputs")
    loaded, inputs = fd.load_results(work / "inputs", {})
    rec = fd.render(loaded, inputs, work / "out", figures=False)
    return {"inputs": work / "inputs", "dir": work / "out", "results": results, "loaded": loaded, "record": rec, "s": rec["sentences"], "file_inputs": inputs}


def test_instacart_w_file_is_merged_into_instacart(cases, split_case):
    c, h = split_case, cases["hybrid"]
    assert set(c["results"]) == {*(s.key for s in fd.KNOWN_SETTINGS), fd.INSTACART_W}
    assert (c["inputs"] / "instacart_w_factorial.json").is_file() and c["results"][fd.INSTACART_W]["arms"]["weighted"] == ["w"]
    assert list(c["results"]["instacart"]["summaries"]["fixed"]) == ["w0"]  # the split leaves W0 alone in Instacart's file
    # load_results grafts the W file onto Instacart's analysis: no separate setting, one more input recorded
    assert fd.INSTACART_W not in c["loaded"] and c["file_inputs"][fd.INSTACART_W]["file"] == "instacart_w_factorial.json"
    ic = c["loaded"]["instacart"]
    assert set(ic["summaries"]["fixed"]) == {"w0", "w"} and set(ic["per_draw"]["h0"]["fixed"]) == {"w0", "w"}
    assert ic["merged_from"][fd.INSTACART_W] == {"file": "instacart_w_factorial.json", "twin": "fx_n_cinf_{draw}", "draws": ["h0", "h1", "h2", "h3", "h4"]}
    assert ic["compared_cells"]["fixed"]["w"]["own"] == {"weighted": "fx_w_cinf_{draw}", "twin": "fx_n_cinf_{draw}"}
    assert set(ic["secondary_metrics"]["by_comparison"]["fixed"]) == {"w0", "w"} and "w" in ic["arms"]["weighted"]
    # every sentence, category, verdict, table and macro equals the hybrid case's, whose Instacart file held both arms
    rec = c["record"]
    assert rec["sentences"] == h["s"] and rec["categories"] == h["record"]["categories"]
    assert rec["keep_verdict"]["verdicts"] == h["record"]["keep_verdict"]["verdicts"] and rec["prereg_v5"]["instacart_arms"] == ["w", "w0"]
    assert rec["prereg_v5"]["instacart_w"] == "instacart_w_factorial.json"
    for t in (*TABLES, "tab_factorial_se_supp.tex", "factorial_numbers.tex"):
        assert (c["dir"] / t).read_text(encoding="utf-8") == (h["dir"] / t).read_text(encoding="utf-8"), t
    assert rec["sentences"][C + "Ic"] == ("On Instacart, uncapped with 60 trees, from the default start the weighted arm trailed its twin in every draw; "
                                          "started at its weighted prior it led its twin in every draw.")


def test_instacart_w_merge_refusals_and_the_w_file_alone(split_case, tmp_path):
    good = json.loads((split_case["inputs"] / "instacart_w_factorial.json").read_text(encoding="utf-8"))
    base = split_case["inputs"] / "instacart_factorial.json"
    tampered = {
        "twin": (lambda r: r["compared_cells"]["fixed"]["w"]["own"].update(twin="fx_n0_cinf_{draw}"), "twin"),
        "draws": (lambda r: r.update(draws=r["draws"][:4]), "draws"),
        "mode": (lambda r: r.update(mode="selection"), "fixed mode"),
        "setting": (lambda r: r.update(setting="instacart"), "setting"),
        "margin": (lambda r: r["eps"].update(map_at_k=0.01), "margins"),
        "arrays": (lambda r: r["inputs"]["arrays_content_sha256"].update(fx_n_cinf_h0="0" * 64), "twin arrays"),
    }
    for name, (edit, match) in tampered.items():
        r = copy.deepcopy(good)
        edit(r)
        d = tmp_path / name
        d.mkdir()
        shutil.copyfile(base, d / "instacart_factorial.json")
        (d / "instacart_w_factorial.json").write_text(json.dumps(r), encoding="utf-8")
        with pytest.raises(SystemExit, match=match):
            fd.load_results(d, {})
    # the W file alone (no W0 analysis yet): it stands in for Instacart's, its W0 slots incomplete
    d = tmp_path / "alone"
    d.mkdir()
    (d / "instacart_w_factorial.json").write_text(json.dumps(good), encoding="utf-8")
    loaded, inputs = fd.load_results(d, {})
    assert loaded["instacart"]["setting"] == "instacart" and list(inputs) == [fd.INSTACART_W]
    s = fd.render(loaded, inputs, tmp_path / "alone_out", figures=False, instacart_w=True)["sentences"]
    assert s[C + "Ic"] == ("On Instacart, uncapped with 60 trees, from the default start the weighted arm trailed its twin in every draw; "
                           "started at its weighted prior it was analysed in too few draws.")
    # --file names the W file too
    out = tmp_path / "cli"
    w_file = split_case["inputs"] / "instacart_w_factorial.json"
    assert fd.main(["--in", str(split_case["inputs"]), "--file", f"{fd.INSTACART_W}={w_file}", "--out", str(out), "--no-figures", "--no-abstract"]) == 0
    assert json.loads((out / "factorial_display.json").read_text(encoding="utf-8"))["inputs"][fd.INSTACART_W]["file"] == "instacart_w_factorial.json"


def test_instacart_w_absent_under_prereg_v5_prints_incomplete_never_blank(split_case, tmp_path, capsys):
    d = tmp_path / "no_w"
    shutil.copytree(split_case["inputs"], d)
    (d / "instacart_w_factorial.json").unlink()
    loaded, inputs = fd.load_results(d, {})
    assert list(loaded["instacart"]["summaries"]["fixed"]) == ["w0"] and fd.INSTACART_W not in inputs
    # main(): PREREG_v5 is in force through bookmarks' file, so W's slots are shown, incomplete, with a note on stderr
    out = tmp_path / "cli"
    assert fd.main(["--in", str(d), "--out", str(out), "--no-figures", "--no-abstract"]) == 0
    assert "instacart_w_factorial.json is absent" in capsys.readouterr().err
    rec = json.loads((out / "factorial_display.json").read_text(encoding="utf-8"))
    assert rec["prereg_v5"]["instacart_arms"] == ["w", "w0"] and rec["prereg_v5"]["instacart_w"].startswith("absent")
    s = rec["sentences"]
    assert s[C + "Ic"] == ("On Instacart, uncapped with 60 trees, from the default start the weighted arm was analysed in too few draws; "
                           "started at its weighted prior it led its twin in every draw.")
    assert s["IcWFixedOwnMapSentence"] == "too few draws were analysed" and s["IcWzeroFixedOwnMapSentence"] == "the weighted arm led in every draw"
    # C51 (2): without the W cell, Instacart cannot bring the second start sentence; the default-start verdict is undecided
    assert s["InterpStart"] == "From its weighted prior the weight led its twin on Instacart."
    assert rec["keep_verdict"]["verdicts"]["instacart"] == {"w": "undecided", "w0": "kept"}
    tex = (out / "factorial_numbers.tex").read_text(encoding="utf-8")
    for line in (r"\newcommand{\nFxIcWFixedOwnMapCategory}{incomplete}", r"\newcommand{\nFxIcWFixedOwnMapDraws}{0}", r"\newcommand{\nFxIcWFixedOwnMapMedian}{\mbox{--}}",
                 r"\newcommand{\nFxIcWFixedOwnRareMin}{\mbox{--}}", r"\newcommand{\nFxIcSelWFixedCap}{\mbox{--}}", r"\newcommand{\nFxIcSelWFixedTrees}{\mbox{--}}"):
        assert line in tex, line
    body = (out / "tab_factorial_body.tex").read_text(encoding="utf-8")
    assert next(ln for ln in body.splitlines() if ln.startswith("Instacart & fixed")).startswith(r"Instacart & fixed & incomplete & incomplete & R2 ")
    # without bookmarks' file and without the flag (PREREG_v4 alone) nothing of PREREG_v5 prints
    (d / "mulan_bookmarks_factorial.json").unlink()
    assert fd.main(["--in", str(d), "--out", str(tmp_path / "v4"), "--no-figures", "--no-abstract"]) == 0
    rec4 = json.loads((tmp_path / "v4" / "factorial_display.json").read_text(encoding="utf-8"))
    assert "prereg_v5" not in rec4 and rec4["sentences"][C + "Ic"].startswith("On Instacart, started at its weighted prior, uncapped, with 60 trees,")


def test_budget_sentence_cost_clause_only_when_w_is_h_at_b60():
    """C55 (8): "so its cost at 60 trees depends on the budget" only when W at B60 is R1 or R4 on MAP@7 somewhere."""
    none_h = {(s.key, "w", "Bstar", "map"): c for s, c in zip(fd.SETTINGS, ["R3", "R5", "R2", "R3", "R5+", "R3"])}
    b60_not_h = {(s.key, "w", "B60", "map"): "R3" for s in fd.SETTINGS}
    assert fd.INTERP_BUDGET_NONE_H == fd.INTERP_BUDGET_NONE_H_BASE + ", so its cost at 60 trees depends on the budget."
    # W at B60 H (the grid's default R1) on every setting: C46 (4)'s registered form with the clause
    assert _interp(none_h)["InterpBudget"] == fd.INTERP_BUDGET_NONE_H
    # W at B60 not H anywhere: the sentence ends at "in no setting"
    assert _interp({**none_h, **b60_not_h})["InterpBudget"] == fd.INTERP_BUDGET_NONE_H_BASE + "."
    # one H at B60 is enough, R4 counts; the rare-label utility and W0 at B60 do not decide it
    assert _interp({**none_h, **b60_not_h, ("mulan_enron", "w", "B60", "map"): "R4"})["InterpBudget"] == fd.INTERP_BUDGET_NONE_H
    assert _interp({**none_h, **b60_not_h, ("mulan_enron", "w", "B60", "rare"): "R1", ("santander_lgbm", "w0", "B60", "map"): "R1"})["InterpBudget"] == fd.INTERP_BUDGET_NONE_H_BASE + "."
    # C47 (5)'s form likewise: the clause after "in no analysed setting", before the too-few-draws clause
    lead = "With its cap and training budget chosen on validation, the default-start weight trailed its twin by more than the margin at the median in no analysed setting"
    inc = {**none_h, ("mulan_enron", "w", "Bstar", "map"): "incomplete"}
    assert _interp(inc)["InterpBudget"] == lead + ", so its cost at 60 trees depends on the budget, and was analysed in too few draws on enron."
    assert _interp({**inc, **b60_not_h})["InterpBudget"] == lead + ", and was analysed in too few draws on enron."
    assert fd.INTERP_BUDGET_NONE_ANALYSED == lead + ", and was analysed in too few draws on {settings}."
    # the other two forms never carry the clause
    assert "cost at 60 trees" not in _interp({})["InterpBudget"]
    assert "cost at 60 trees" not in _interp({**b60_not_h, ("mulan_enron", "w", "Bstar", "map"): "R3"})["InterpBudget"]


def test_abstract_free_words_counts_the_unregistered_words_only():
    tex = "\n".join([
        r"\documentclass{llncs}", r"\begin{document}", r"\begin{abstract}",
        r"Class weights $w_j$ counter imbalance; subtracting $\ln w_j$ is assumed to undo them. % a comment with words",
        r"A registered factorial on $\mapseven$ compares \texttt{scale\_pos\_weight} arms~\cite{X}. \FxAbstractInterp{} \FxAbstractOverride{} \FxKeepVerdict{} \FxAbstractMild{} \FxAbstractPointer{}",
        r"\keywords{top-$K$ recommendation \and class weights}", r"\end{abstract}", r"\end{document}"])
    # 12 words in the first sentence (w_j twice, \ln dropped), 8 in the second (MAP@7, the \texttt argument; the citation and the slots are not words)
    assert fd.abstract_free_words(tex) == 20
    assert fd.tex_words(r"On $\mapseven$, the twin led~\cite{a,b} in every draw (n = 4).") == 10
    with pytest.raises(SystemExit, match="abstract"):
        fd.abstract_free_words(r"\documentclass{llncs}\begin{document}x\end{document}")
    # the real main.tex has an abstract whose free words are counted (a number, not an error)
    if (ROOT / "publications" / "ecir" / "main.tex").is_file():  # the anonymous mirror ships no LaTeX source
        assert fd.abstract_free_words((ROOT / "publications" / "ecir" / "main.tex").read_text(encoding="utf-8")) > 50


def test_mild_sentence_moves_to_the_conclusion_when_the_abstract_would_exceed_the_limit(v6_cases, tmp_path):
    """PREREG_v6 6 (d) with C54 (2) and C55 (3): over 250 words with 6 (d)'s sentence, it prints in the Conclusion
    (ConclMild) and C50 (d)'s fixed sentence takes its place in the abstract."""
    src = v6_cases["v6_same"]["dir"] / "inputs"
    loaded, inputs = fd.load_results(src, {})
    v6, v6i = fd.load_v6(src, {})
    base = v6_cases["v6_same"]["s"]
    assert base["AbstractOverride"] == "" and base["AbstractMild"]
    # C63 (1): the abstract's registered block is the keep-weight sentence with the same-start clause, then 6 (d)'s sentence
    registered = fd.count_words(" ".join([base["KeepVerdictSameStart"], base["AbstractMild"]]))
    short = fd.render(loaded, inputs | v6i, tmp_path / "short", figures=False, v6=v6, abstract_free_words=fd.ABSTRACT_WORD_LIMIT - registered)
    s = short["sentences"]
    assert s["AbstractMild"] == base["AbstractMild"] and s["ConclMild"] == "" and s["AbstractPointer"] == ""
    want = {"limit": 250, "free_words": 250 - registered, "registered_words": registered, "total_words": 250, "mild_moved_to_conclusion": False}
    assert {k: short["abstract"][k] for k in want} == want and short["abstract"]["overflow_registered"] is False
    long = fd.render(loaded, inputs | v6i, tmp_path / "long", figures=False, v6=v6, abstract_free_words=fd.ABSTRACT_WORD_LIMIT + 1 - registered)
    s = long["sentences"]
    assert s["ConclMild"] == base["AbstractMild"] and s["AbstractMild"] == "" and s["AbstractPointer"] == fd.ABSTRACT_TAIL
    printed = fd.count_words(" ".join([base["KeepVerdictSameStart"], fd.ABSTRACT_TAIL]))
    assert long["abstract"]["mild_moved_to_conclusion"] is True and long["abstract"]["registered_words"] == printed
    assert long["abstract"]["total_words"] == 251 - registered + printed <= 250
    tex = (tmp_path / "long" / "factorial_numbers.tex").read_text(encoding="utf-8")
    for line in (f"\\newcommand{{\\nFxConclMild}}{{{base['AbstractMild']}}}", r"\newcommand{\nFxAbstractMild}{}", f"\\newcommand{{\\nFxAbstractPointer}}{{{fd.ABSTRACT_TAIL}}}",
                 f"\\newcommand{{\\nFxWordsAbstractCSixtyThreeMild}}{{{registered}}}", f"\\newcommand{{\\nFxWordsAbstractFree}}{{{251 - registered}}}",
                 f"\\newcommand{{\\nFxWordsAbstractRegistered}}{{{printed}}}", f"\\newcommand{{\\nFxWordsAbstractTotal}}{{{251 - registered + printed}}}"):
        assert line in tex, line
    assert (tmp_path / "short" / "factorial_numbers.tex").read_text(encoding="utf-8").count(r"\newcommand{\nFxConclMild}{}") == 1
    # every other sentence is unchanged by the move
    moved = ("ConclMild", "AbstractMild", "AbstractPointer")
    assert {k: v for k, v in long["sentences"].items() if k not in moved} == {k: v for k, v in base.items() if k not in moved}
    # without the count nothing moves (and an unknown count prints an en dash); without PREREG_v6 there is nothing to move
    none = fd.render(loaded, inputs | v6i, tmp_path / "none", figures=False, v6=v6)
    assert none["sentences"]["ConclMild"] == "" and none["sentences"]["AbstractMild"] == base["AbstractMild"] and "abstract" not in none
    assert r"\newcommand{\nFxWordsAbstractFree}{\mbox{--}}" in (tmp_path / "none" / "factorial_numbers.tex").read_text(encoding="utf-8")
    plain = fd.render(loaded, inputs, tmp_path / "plain", figures=False, abstract_free_words=400)["sentences"]
    assert plain["ConclMild"] == "" and plain["AbstractPointer"] == fd.ABSTRACT_TAIL and "AbstractMild" not in plain
    # the command line counts the words from a main.tex (--abstract-tex) or takes them (--abstract-free-words)
    (tmp_path / "main.tex").write_text(r"\begin{abstract}" + " ".join(["word"] * (251 - registered)) + r" \FxAbstractInterp{} \FxKeepVerdict{} \FxAbstractMild{} \FxAbstractPointer{}"
                                       + r"\keywords{a \and b}\end{abstract}", encoding="utf-8", newline="\n")
    assert fd.main(["--in", str(src), "--out", str(tmp_path / "cli"), "--no-figures", "--abstract-tex", str(tmp_path / "main.tex")]) == 0
    assert json.loads((tmp_path / "cli" / "factorial_display.json").read_text(encoding="utf-8"))["abstract"]["mild_moved_to_conclusion"] is True
    assert fd.main(["--in", str(src), "--out", str(tmp_path / "cli2"), "--no-figures", "--abstract-free-words", str(250 - registered)]) == 0
    assert json.loads((tmp_path / "cli2" / "factorial_display.json").read_text(encoding="utf-8"))["abstract"]["mild_moved_to_conclusion"] is False
    # the legacy forms know nothing of it
    assert "ConclMild" not in v6_cases["v6_same"]["legacy"]["sentences"]


# PREREG_v8 (registered 2026-09-26 23:38 UTC, after opening 1): N0 on the four benchmarks at W0's registered cells; C63 (print
# locations). Synthetic mocks only (MOCK_CASES["v8"], mock_template_v8: factorial_analysis.analyse_fixed on synthetic arrays in
# the T<k> layout with N0 in its own root); no output of PREREG_v8 is read before its opening record. ---------------------------

V8_NAMES = tuple(f"mulan_{ds}_n0_{tag}" for ds in ("corel5k", "bibtex", "corel16k", "enron") for tag in ("b60", "bstar"))
TW = "a twin also started at that prior"


@pytest.fixture(scope="module")
def v8_cases(templates, tmp_path_factory):
    work = tmp_path_factory.mktemp("fxd_v8")
    out = {}
    for case in ("v8", "v8_partial"):
        fd.write_inputs(fd.mock_results(case, work, templates), work / case / "inputs")
        out[case] = _render_v8(work / case, work / case / "inputs")
    # the pending state: the same PREREG_v4-v6 inputs, the eight files absent, PREREG_v8 in force (--with-v8)
    d = work / "pending" / "inputs"
    shutil.copytree(work / "v8" / "inputs", d)
    for name in V8_NAMES:
        (d / f"{name}_factorial.json").unlink()
    out["pending"] = _render_v8(work / "pending", d, with_v8=True)
    # the same inputs without PREREG_v8 in force (no file, no flag): nothing of it prints
    out["without"] = _render_v8(work / "without", d, with_v8=False)
    return out


def _render_v8(out: Path, inputs: Path, with_v8: bool = False, with_v9: bool = False, **kw) -> dict:
    loaded, rec_in = fd.load_results(inputs, {})
    v6, v6_in = fd.load_v6(inputs, {})
    v8, v8_in = fd.load_v8(inputs, {}, with_v8, with_v9)
    rec = fd.render(loaded, rec_in | v6_in | v8_in, out, figures=False, v6=v6, v8=v8, **kw)
    return {"dir": out, "inputs": inputs, "loaded": loaded, "v6": v6, "v8": v8, "record": rec, "s": rec["sentences"],
            "numeric": (out / fd.NUMERIC_TABLE).read_text(encoding="utf-8"), "words": (out / fd.WORDS_TABLE).read_text(encoding="utf-8"),
            "body": (out / "tab_factorial_body.tex").read_text(encoding="utf-8"), "macros": (out / "factorial_numbers.tex").read_text(encoding="utf-8")}


def test_v8_mock_files_have_the_fixed_mode_shape_and_the_plan_cells(v8_cases):
    src = v8_cases["v8"]["inputs"]
    for name in V8_NAMES:
        r = json.loads((src / f"{name}_factorial.json").read_text(encoding="utf-8"))
        key, tag = name.rsplit("_n0_", 1)
        cap, t = fd.V8_CELLS[key][tag]["cell"]
        assert r["setting"] == name and r["mode"] == "fixed" and r["arms"] == {"weighted": ["w0"], "twin": "n"} and r["layout"] == f"T{t}"
        assert r["fixed_cells"] == {"w0": f"fx_w0_c{cap}_{{draw}}", "n": f"{key.removeprefix('mulan_')}/fx_n0_c{cap}_{{draw}}"}
        assert r["compared_cells"] == {"fixed": {"w0": {"own": {"weighted": f"fx_w0_c{cap}_{{draw}}/T{t}", "twin": f"{key.removeprefix('mulan_')}/fx_n0_c{cap}_{{draw}}/T{t}"}}}}
        assert r["synthetic_mock"] is True and "run_meta_check" in r and "selection" not in r and list(r["summaries"]) == ["fixed"]
        assert set(r["per_draw"]["h0"].get("fixed", {}).get("w0", {})) <= {"own"}
    # the moved mark comes from the plan's table, and the four benchmarks' W0 selections agree with it
    assert {k: [fd.v8_moved(k, t) for t in fd.V8_TAGS] for k in fd.V8_BENCHMARKS} == {"mulan_corel5k": [False, False], "mulan_bibtex": [True, True],
                                                                                        "mulan_corel16k": [False, True], "mulan_enron": [False, True]}
    fd.check_v8_w0_cells(v8_cases["v8"]["loaded"], list(fd.V8_BENCHMARKS))  # PREREG_v8's settings (the v8 mock's Santander W0 selection is not PREREG_v9's)
    rec = v8_cases["v8"]["record"]["prereg_v8"]
    assert rec["in_force"] and rec["plan"] == "prereg/PREREG_v8_factorial.md" and set(rec["files"].values()) == {f"{n}_factorial.json" for n in V8_NAMES}
    assert rec["categories"]["mulan_bibtex_n0_b60"] == {"w0/fixed/own/map": "R2 stable weighted advantage", "w0/fixed/own/rare": "R2 stable weighted advantage"}
    assert rec["categories"]["mulan_enron_n0_b60"]["w0/fixed/own/map"].startswith("incomplete") and "(n = 3)" in rec["categories"]["mulan_enron_n0_bstar"]["w0/fixed/own/map"]
    assert rec["w0_level_check"]["compared"] > 0 and rec["w0_level_check"]["mismatches"] == []
    assert {k: v["file"] for k, v in v8_cases["v8"]["record"]["inputs"].items() if k in V8_NAMES} == {n: f"{n}_factorial.json" for n in V8_NAMES}


def test_v8_loader_refuses_a_wrong_cell_setting_or_layout_and_accepts_absence(v8_cases, tmp_path):
    src = v8_cases["v8"]["inputs"]
    good = json.loads((src / "mulan_bibtex_n0_bstar_factorial.json").read_text(encoding="utf-8"))
    edits = {
        "setting": lambda r: r.update(setting="mulan_bibtex_n0_b60"),
        "cell": lambda r: r["compared_cells"]["fixed"]["w0"]["own"].update(weighted="fx_w0_c0.7_{draw}/T180"),  # W0's own cell, not the plan's moved cell
        "twin": lambda r: r["compared_cells"]["fixed"]["w0"]["own"].update(twin="bibtex/fx_n_c2_{draw}/T180"),  # PREREG_v4's twin, not N0
        "layout": lambda r: r.update(layout="flat"),
        "arms": lambda r: r.update(arms={"weighted": ["w", "w0"], "twin": "n"}),
        "margin": lambda r: r["eps"].update(map_at_k=0.01),
    }
    for name, edit in edits.items():
        d = tmp_path / name
        d.mkdir()
        r = copy.deepcopy(good)
        edit(r)
        (d / "mulan_bibtex_n0_bstar_factorial.json").write_text(json.dumps(r), encoding="utf-8")
        with pytest.raises(SystemExit):
            fd.load_v8(d, {})
    assert fd.load_v8(tmp_path / "nothing", {}) == (None, {})
    v8, inputs = fd.load_v8(tmp_path / "nothing", {}, with_v8=True)
    assert inputs == {} and v8 == {k: {"b60": None, "bstar": None} for k in fd.V8_BENCHMARKS}
    # one file present: in force, the other seven pending
    v8, inputs = fd.load_v8(tmp_path / "cell" / "..", {"mulan_bibtex_n0_bstar": src / "mulan_bibtex_n0_bstar_factorial.json"})
    assert list(inputs) == ["mulan_bibtex_n0_bstar"] and v8["mulan_bibtex"]["bstar"] is not None and v8["mulan_bibtex"]["b60"] is None
    # a PREREG_v4 file whose W0 selection is not the plan's cell is refused
    bad = copy.deepcopy(v8_cases["v8"]["loaded"])
    bad["mulan_corel5k"]["selection"]["w0"]["Bstar"]["cap"] = "2"
    with pytest.raises(SystemExit, match="PREREG_v8_factorial.md section 2 registers"):
        fd.check_v8_w0_cells(bad, list(fd.V8_BENCHMARKS))


def test_v8_table_column_marks_and_rows(v8_cases):
    c = v8_cases["v8"]
    num, words, body = c["numeric"], c["words"], c["body"]
    sup = r"\textsuperscript{c2}"
    # the numeric Table 2: the group after B60 and before the kept columns, sub-heads B60 / B*, the kept rule from column 13
    assert r"\multicolumn{2}{c}{B60} & \multicolumn{2}{c}{W0 vs N0} & \multicolumn{2}{c@{}}{kept W / W0} \\" in num
    assert r"\cmidrule(lr){9-10}\cmidrule(lr){11-12}\cmidrule(l){13-14}" in num and r"& W & W0 & B60 & B$^{*}$ & $n_-/n_+$ &" in num
    rows = {ln.split(" & ")[0]: ln[:-3].split(" & ") for ln in num.splitlines() if ln.endswith(r" \\") and not ln.startswith(" &")}
    assert rows["corel5k"][10:12] == [r"$\blacktriangledown$/$\blacktriangledown$", r"$\triangledown$/$\approx$"]  # W0's own cells: no c2
    assert rows["bibtex"][10:12] == [r"$\blacktriangle$/$\blacktriangle$" + sup, r"$\blacktriangle$/$\approx$" + sup]  # both moved
    assert rows["corel16k"][10:12] == [r"$\approx$/$\approx$", r"$\diamond$/$\diamond\!\uparrow$" + sup]
    assert rows["enron"][10:12] == ["inc.", r"$\approx$/$\approx$" + sup + "(3)"]  # incomplete; c2 before the comparison's "(k)"
    for label in ("Santander LGBM", "Santander XGB", "bookmarks", "Instacart", r"\quad W0 vs N0"):
        assert rows[label][10:12] == [r"\mbox{--}", r"\mbox{--}"], label
    assert r"\quad W0 vs N0" in num  # C55 (1)(f)'s Instacart row stays
    # the word-coded form: the same group, cells in the existing forms
    assert r"& \multicolumn{2}{c}{W0 vs N0} &" in words and r"\cmidrule(lr){6-7}" in words
    assert r"bibtex & R1 / R1 & R1 / R1 & R5 / R5 & R2 / R3 & R2/R2" + sup + " & R2/R3" + sup + r" & {\scriptsize N/W0} & {\scriptsize N/W0} \\" in words
    assert r"enron & R1 / R1 & R1 / R1 & R5 / R5 & R2 / R3 & inc. & R3$_{3}$/R3$_{3}$" + sup + r" & {\scriptsize N/W0} & {\scriptsize N/N} \\" in words
    assert r"Instacart, twin N0 & \mbox{--} & \mbox{--} & \multicolumn{2}{c}{fixed cell: R1 / R1} & \mbox{--} & \mbox{--} & \mbox{--} & \mbox{--} \\" in words
    # Supp. Table S-F: under a "twin N0" group row after Instacart's, one row per comparison cell, W0's columns only, the comparison cell as c/T
    assert r"\multicolumn{10}{@{}l}{" + fd.V8_BODY_GROUP + r"} \\" in body
    tail = body[body.index(fd.V8_BODY_GROUP):]
    assert re.search(r"^corel5k & B60 & \\mbox\{--\} & \\mbox\{--\} & R1 \+\.\d{3} & R1 \+\.\d{2} & \\mbox\{--\} & \$\\infty\$/60 & \$\\infty\$/60 & \\mbox\{--\} \\\\$", tail, re.M)
    c2 = re.escape(fd.V8_BODY_C2)
    assert re.search(r"^ & B\$\^\{\*\}\$" + c2 + r" & \\mbox\{--\} & \\mbox\{--\} & R2 \S+ & R3 \S+ & \\mbox\{--\} & 2/180 & 2/180 & \\mbox\{--\} \\\\$", tail, re.M)
    assert r"enron & B60 & \multicolumn{4}{c}{incomplete} & \mbox{--} & 5/60 & 5/60 & \mbox{--} \\" in tail
    assert re.search(r"^ & B\$\^\{\*\}\$" + c2 + r" & \\mbox\{--\} & \\mbox\{--\} & R3\$_\{3\}\$ \S+ & R3\$_\{3\}\$ \S+ & \\mbox\{--\} & 2/300 & 2/300 & \\mbox\{--\} \\\\$", tail, re.M)
    assert tail.count(r" \\") == 9  # the group row and eight cell rows
    # the means table (Table S-F, continued): W0 and N0 levels, category, median; the caption key macro
    means = (c["dir"] / fd.V8_MEANS_TABLE).read_text(encoding="utf-8")
    assert means.count(r" \\") == 10 and "bibtex & B60" + sup in means and "incomplete" in means  # two header lines and the eight cells
    assert r"\newcommand{\nFxCatTableCtwoKey}{" + fd.CAT_TABLE_C2_KEY + "}" in c["macros"]
    assert c["record"]["category_table"]["rows"]["mulan_bibtex"]["w0_vs_n0"]["b60"] == {"marks": [r"\blacktriangle", r"\blacktriangle"], "moved": True, "draws": 5}


def test_v8_sentences_clauses_and_the_moved_marks(v8_cases):
    s = v8_cases["v8"]["s"]
    # 6 (b): the B* pair, then the B60 pair, grouped by predicate over the four benchmarks; " (at cap 2)" before "(n = k)"
    assert s["VeightNzeroBstar"] == ("With both arms started at the weighted arm's prior, at the B$^{*}$ comparison cells the weighted arm trailed its twin in every draw "
                                    "on corel5k, led its twin in every draw on bibtex (at cap 2), trailed or led its twin depending on the draw on corel16k (at cap 2), "
                                    "and stayed within the margin of its twin in every draw on enron (at cap 2) (n = 3).")
    assert s["VeightNzeroRareBstar"] == ("On rare-tercile recall@7, with both arms started at the weighted arm's prior, at the B$^{*}$ comparison cells the weighted arm "
                                        "stayed within the margin of its twin in every draw on three of the four benchmarks (corel5k, bibtex and enron; bibtex and enron at cap 2; "
                                        "n = 3 on enron); and led its twin in every draw, by at most the margin at the median on corel16k (at cap 2).")
    assert s["VeightNzeroBsixty"] == ("With both arms started at the weighted arm's prior, at the B60 comparison cells the weighted arm trailed its twin in every draw on corel5k, "
                                     "led its twin in every draw on bibtex (at cap 2), stayed within the margin of its twin in every draw on corel16k, and was analysed in too few draws on enron.")
    assert s["VeightNzeroRareBsixty"].startswith("On rare-tercile recall@7, with both arms started at the weighted arm's prior, at the B60 comparison cells the weighted arm ")
    # 6 (c): the start sentence names bibtex, enron and Instacart; one clause, the benchmarks at their B* cell, Instacart last; bibtex R2 with
    # W at B* H counts for the second sentence
    assert s["InterpStart"] == ("From its weighted prior the weight led its twin on two of the five benchmarks (bibtex and enron) and Instacart; on bibtex (at cap 2) it led "
                                + TW + " in every draw, on enron (at cap 2) it stayed within the margin of " + TW + " in every draw (n = 3), and on Instacart it trailed "
                                + TW + " in every draw. " + fd.INTERP_START_DEPENDS)
    # C63 (1): the keep-weight sentence with the clause (C63's form) for the settings kept from the weighted prior that have a same-start twin
    assert s["KeepVerdictSameStart"] == (s["KeepVerdict"][:-1] + "; on bibtex (at cap 2), with both arms started there, the weight led " + TW + " in every draw, on enron (at cap 2), "
                                         "with both arms started there, the weight stayed within the margin of " + TW + " in every draw (n = 3), and on Instacart, with both arms "
                                         "started there, the weight trailed " + TW + " in every draw.")
    assert s["KeepVerdict"].endswith("from the weighted prior it keeps the weight on two of the five benchmarks (bibtex and enron) and Instacart and the twin elsewhere.")
    # 6 (e): the counts by dataset
    assert v8_cases["v8"]["record"]["prereg_v8"]["counts"] == {"NSameStartSettings": "five", "NSettingsByDataset": "seven", "NoSameStartSettings": "Santander and bookmarks",
                                                                "SameStartVerb": "is registered"}  # enron's B60 cell has two draws: pending until the cut-off
    assert r"\newcommand{\nFxNSameStartSettings}{five}" in v8_cases["v8"]["macros"]
    # every printed word passes the banned-word check; the cell macros
    m = v8_cases["v8"]["macros"]
    assert r"\newcommand{\nFxBibtexVeightNzeroBstarCap}{2}" in m and r"\newcommand{\nFxBibtexVeightNzeroBstarMoved}{1}" in m and r"\newcommand{\nFxEnronVeightNzeroBstarMapDraws}{3}" in m


def _v8_cells(v8: dict[tuple[str, str], tuple[str, int]] | None, **kw) -> dict:
    """_v6_cells plus PREREG_v8's cells: v8 maps (benchmark key, tag) -> (code, n) for both utilities; every unlisted cell R3."""
    cells = _v6_cells(**kw)
    if v8 is not None:
        cells[fd.V8_KEY] = {k: {tag: {("w0", fd.FIXED, fd.PRIMARY, m): _c(*v8.get((k, tag), ("R3", 5))) for m in fd.METRIC_KEYS} for tag in fd.V8_TAGS} for k in fd.V8_BENCHMARKS}
    return cells


def test_v8_clause_forms_and_the_second_start_sentence():
    ic = {("instacart", "w0", "fixed", "map"): "R2", ("instacart", "w", "fixed", "map"): "R1"}
    lead = "From its weighted prior the weight led its twin on {p}; "
    # bibtex leads at B* (W at B* H by default): the clause names bibtex (moved: "(at cap 2)") and Instacart; every category and the incomplete form
    spec = {**ic, ("mulan_bibtex", "w0", "Bstar", "map"): "R2"}
    for code, pred in (("R2", f"it led {TW} in every draw"), ("R1", f"it trailed {TW} in every draw"), ("R3", f"it stayed within the margin of {TW} in every draw"),
                       ("R5", f"it trailed or led {TW} depending on the draw"), ("incomplete", f"its comparison with {TW} was analysed in too few draws")):
        s = fd.sentences(_v8_cells({("mulan_bibtex", "bstar"): (code, 5)}, spec=spec, ic_w=True, n0="R3"))
        want = lead.format(p="bibtex and Instacart") + f"on bibtex (at cap 2) {pred}, and on Instacart it stayed within the margin of {TW} in every draw."
        if code == "R3":  # one printed predicate: one group, "on {S} it {p'}" once (predicate_statement's grouping)
            want = lead.format(p="bibtex and Instacart") + f"on bibtex (at cap 2) and Instacart it stayed within the margin of {TW} in every draw."
        # the second sentence: bibtex counts only when W0 against N0 at its B* comparison cell is R2 (Instacart's N0 is R3, so it does not count)
        assert s["InterpStart"] == want + (" " + fd.INTERP_START_DEPENDS if code == "R2" else ""), code
    # "(at cap 2)" directly after the name and before "(n = k)"; a shared predicate groups the settings ("on {S} it {p'}" once)
    s = fd.sentences(_v8_cells({("mulan_bibtex", "bstar"): ("R3", 4)}, spec=spec, ic_w=True, n0="R3"))
    assert s["InterpStart"] == lead.format(p="bibtex and Instacart") + f"on bibtex (at cap 2) (n = 4) and Instacart it stayed within the margin of {TW} in every draw."
    # a benchmark at W0's own cell (corel5k) carries no mark; enron's B* cell is moved
    spec2 = {**ic, ("mulan_corel5k", "w0", "Bstar", "map"): "R2", ("mulan_enron", "w0", "Bstar", "map"): "R2"}
    s = fd.sentences(_v8_cells({("mulan_corel5k", "bstar"): ("R2", 5), ("mulan_enron", "bstar"): ("R1", 3)}, spec=spec2, ic_w=True, n0="R2"))
    assert s["InterpStart"] == (lead.format(p="two of the four benchmarks (corel5k and enron) and Instacart") + f"on corel5k and Instacart it led {TW} in every draw, "
                                f"and on enron (at cap 2) it trailed {TW} in every draw (n = 3). " + fd.INTERP_START_DEPENDS)
    # a benchmark without a same-start twin (bookmarks) and the Santander learners take no clause; without PREREG_v8 in force only Instacart's prints
    spec3 = {**ic, ("mulan_bookmarks", "w0", "Bstar", "map"): "R2", ("santander_lgbm", "w0", "Bstar", "map"): "R2"}
    s = fd.sentences(_v8_cells({}, spec=spec3, ic_w=True, bookmarks=True, n0="R3"))
    assert s["InterpStart"] == lead.format(p="Santander LightGBM, bookmarks and Instacart") + f"on Instacart it stayed within the margin of {TW} in every draw. " + fd.INTERP_START_DEPENDS
    assert fd.sentences(_v8_cells(None, spec=spec, ic_w=True, n0="R3"))["InterpStart"] == lead.format(p="bibtex and Instacart") + f"on Instacart it stayed within the margin of {TW} in every draw. " + fd.INTERP_START_DEPENDS
    # C63's abstract clause: the settings kept from the weighted prior (R2 on MAP@7 and R2/R3 on rare) with a same-start twin
    s = fd.sentences(_v8_cells({("mulan_bibtex", "bstar"): ("R5", 5)}, spec={**spec, ("mulan_bibtex", "w0", "Bstar", "rare"): "R3", ("instacart", "w0", "fixed", "rare"): "R3"}, ic_w=True, n0="incomplete"))
    assert s["KeepVerdictSameStart"] == s["KeepVerdict"][:-1] + (f"; on bibtex (at cap 2), with both arms started there, the weight trailed or led {TW} depending on the draw, "
                                                                 f"and on Instacart its comparison with {TW} was analysed in too few draws.")
    assert "keeps the weight on bibtex and Instacart" in s["KeepVerdict"]
    # no kept setting with a same-start twin: the abstract's sentence is the keep-weight sentence itself
    plain = fd.sentences(_v8_cells({}, spec={}, n0="R2"))
    assert plain["KeepVerdictSameStart"] == plain["KeepVerdict"]


def test_c63_print_locations_and_unchanged_registered_text(v8_cases):
    c, without = v8_cases["v8"], v8_cases["without"]
    s, s0 = c["s"], without["s"]
    # the abstract's registered block (C63 (1)): the keep-weight sentence with the clause, then 6 (d)'s sentence or the pointer;
    # the budget and start sentences and the override are not in it
    block = fd.abstract_printed(s)
    assert block == " ".join(x for x in (s["KeepVerdictSameStart"], s["AbstractMild"], s["AbstractPointer"]) if x)
    assert s["AbstractInterp"] not in block and s["InterpBudget"] not in block and int(re.search(r"\\nFxWordsAbstractCSixtyThree\}\{(\d+)\}", c["macros"]).group(1)) == fd.count_words(block)
    # the registered sentences' text is not changed by PREREG_v8 being in force: the same inputs without it give the same keep-weight, budget,
    # utilities and milder-weight sentences and the same S8 statements; only the same-start clause is added to the start sentence
    same = ("KeepVerdict", "KeepVerdictShort", "InterpBudget", "InterpUtility", "RecipeRule", "MildKeepVerdict", "AbstractMild", "IcNzero", "IcNzeroRare",
            "Thesis", "ThesisIc", "ThesisRareLead", "ThesisRareIcLead", "RareShort", "OverrideWzeroLead")
    for k in same:
        assert s[k] == s0[k], k
    # without PREREG_v8 a benchmark counts for the second sentence when W at B* is H (bibtex, enron); with it, only when its N0 comparison is R2 (bibtex)
    assert s0["InterpStart"] == ("From its weighted prior the weight led its twin on two of the five benchmarks (bibtex and enron) and Instacart; on Instacart it trailed "
                                 + TW + " in every draw. " + fd.INTERP_START_DEPENDS)
    assert s["InterpStart"].startswith(s0["InterpStart"][:s0["InterpStart"].index("; on Instacart")])
    assert "KeepVerdictSameStart" in s0 and s0["KeepVerdictSameStart"].endswith("; on Instacart, with both arms started there, the weight trailed " + TW + " in every draw.")
    # main.tex prints the C63 locations as C71 and C100 move them: the abstract KeepVerdictSameStart + mild/pointer (C63 (1), unchanged); Section 6's
    # result paragraph gives the keep-weight, milder-weight, utilities, budget and start sentences in plain words and Supp. S8 prints each verbatim
    # once (C100 (3)); the Introduction and the Conclusion print no registered factorial sentence (C71); 6 (d)'s sentence prints in Supp. S8 (C71 (2))
    # C100: locations moved, not loosened
    # C101-C108: locations moved, not loosened. The abstract gives the keep-weight sentence with its same-start clauses in plain words and no
    # longer prints C50 (d)'s pointer or the empty 6 (d) slot (C101); both registered sentences print verbatim once in Supp. S8. The Conclusion
    # scopes the popularity clause to its registered direction (C102; the clause verbatim once in S8). The Introduction gives PREREG_v10 6 (a)'s
    # E2 clause in plain words (C103; verbatim once in S8's PREREG_v10 paragraph). Section 6 points to S8 for C46 (4)'s utilities sentence (C104).
    # C109-C113 (B7.8.1): locations and wording moved, not loosened. The abstract names the eight settings and prints the tuned range with
    # Instacart's value apart (C110 (1)); bibtex's extension facts are scoped to the selected cells (B*) in the abstract, the Introduction,
    # Section 6 and the Conclusion (C109 (2)); R5 prints as "unresolved" (C109 (3)); the E2 clause keeps its label (C109 (5)).
    # C124 (revision B9, the author's rulings of 2026-10-02 night): locations and wording moved, not loosened. Sections renumbered (B8.0.2's 6 is 3,
    # with 3.1 the extensions after the results and 3.2 the robustness checks; 3-5 are 4; 7 is 5; 9 is 7; 10 is 8). Every registered sentence of
    # the B8.0.2 release that B9 rewords or moves prints verbatim once in Supp. S8 (moved_verbatim below), and B9's plain words keep each one's
    # content and scope (the scope words of C101, C109 and audit D: "only", "at the compared cap and trees (bibtex: cap 2)", "at the tuned
    # configurations"; the verification audit VERIFY_rev1's V1-V4 and R1-R11; the final audit VERIFY_final's V1 and R1-R6).
    # C125 (revision ZERO, the author's directive and rulings of 2026-10-03): locations and wording moved, not loosened, with one relaxation ruled by
    # the author: the abstract's same-start sentence drops its scope words and the bibtex extension facts (C125 (2)); every scope word prints in the
    # Introduction, Section 3, Section 3.1 and the Conclusion. Section numbers as B9. Audits VERIFY_Z1 and REVERIFY_Z3 (records folder 2026-10-03_zero).
    if not (ROOT / "publications" / "ecir" / "main.tex").is_file():
        pytest.skip("the LaTeX sources are not shipped (anonymous mirror)")
    tex = (ROOT / "publications" / "ecir" / "main.tex").read_text(encoding="utf-8")
    supp = (ROOT / "publications" / "ecir" / "supplement_extra.tex").read_text(encoding="utf-8")
    s8 = supp.index(r"\paragraph{The registered sentences, verbatim")
    tex_body_for_ranges = re.sub(r"(?<!\\)%[^\n]*", "", tex[tex.index(r"\begin{abstract}"):tex.index(r"\label{end:body}")])

    def moved_verbatim(text: str) -> None:  # C124: printed verbatim once in Supp. S8's block, after its head, and not in the main text
        assert supp.count(text) == 1 and supp.index(text) > s8 and text not in tex, text

    abstract = re.search(r"\\begin\{abstract\}(.*?)\\keywords", tex, re.S).group(1)
    assert re.findall(r"\\Fx[A-Za-z]+", abstract) == []  # C101 (was: \FxKeepVerdictSameStart, \FxAbstractMild, \FxAbstractPointer)
    assert re.findall(r"\\nFx[A-Za-z]+", abstract) == [r"\nFxDefaultMapLeadNSettings", r"\nFxDefaultMapLeadTunedMin", r"\nFxDefaultMapLeadTunedMax",
                                                       r"\nFxDefaultMapLeadIc"]  # C106, C110 (1); C118 (was: ... NRone, NSettings too)
    for m in ("FxKeepVerdictSameStart", "FxAbstractMild", "FxAbstractPointer"):
        assert re.search(r"\\" + m + r"(?![A-Za-z])", tex) is None, m
    # C124 (ruling 1): the abstract in plain words; each registered clause keeps its content (the rule with both utilities and "within the margin or
    # ahead", VERIFY_rev1 R1; the twin's median lead, R2; "only", V1). C125 (2) (the author's ruling of 2026-10-03): the abstract's same-start
    # sentence is relaxed to "given the same start" and the bibtex extension facts leave the abstract; the scope words ("at the compared cap and
    # trees (bibtex: cap 2)", "at the tuned configurations", both halves) print in the Introduction, Section 3, Section 3.1 and the Conclusion
    # (asserted below); the rule's timing reads "registered before any result of the audit" (Section 3 states when the "either utility" reading
    # was settled).
    for phrase in (r"A rule registered before any result of the audit kept the weight only where it was ahead on one utility ($\mapseven$ or rare-tercile "
                   r"recall@7) and within the margin or ahead on the other.",
                   r"From the default start the weight was dropped in all \nFxDefaultMapLeadNSettings{} settings; the twin's median $\mapseven$ lead was "
                   r"\nFxDefaultMapLeadTunedMin{} to \nFxDefaultMapLeadTunedMax{} (Instacart: \nFxDefaultMapLeadIc).",
                   "From the weighted prior the weight was kept only on bibtex and Instacart.",
                   "Yet in neither did it lead an unweighted control given the same start, and analyses filed after the results kept an unweighted model in both.",
                   "one untuned Instacart cell", "A self-registered audit", "on five overlapping subsamples of one training set",
                   "show stability, not significance; none shows that a class weight cannot help."):  # C109 (1), (4), C114 (2); C118; C124; C125 (2)
        assert phrase in abstract, phrase
    assert "unresolved" not in abstract and "halves" not in abstract and "cap 2" not in abstract  # C125 (2): the scope words print in the body
    # the abstract's registered sentences as C101, C109, C110, C114 and C118-C120 worded them (locks 16-18 of the B8.0.2 release)
    moved_verbatim(r"Under the registered two-utility rule ($\mapseven$, rare-tercile recall@7), from the default start (each label's prior log-odds) the twin "
                   r"was kept in all \nFxDefaultMapLeadNSettings{} settings (median $\mapseven$ lead \nFxDefaultMapLeadTunedMin{} to \nFxDefaultMapLeadTunedMax; "
                   r"Instacart: \nFxDefaultMapLeadIc).")
    moved_verbatim("From the weighted prior the rule kept the weight only on bibtex and Instacart. Against a twin given the same start the weight led in neither, "
                   "at the compared cells: on bibtex (at cap 2) the weight trailed it in every draw; on Instacart it stayed within the margin in every draw.")
    moved_verbatim("In extensions planned after the results the rule kept the twin in both: on Instacart its default-start twin, capped alike; on bibtex a tuned "
                   r"same-start twin. On bibtex, at the selected cells, the draws were unresolved and the weight was ahead on $\mapseven$ on both training halves.")
    assert "moved the Instacart lead to it" not in abstract and "Calibrating only the weighted ranker reversed which model led on Instacart (one unregistered run)" in tex  # contribution (2)
    conclusion = tex[tex.index(r"\section{Conclusion}"):tex.index(r"\label{end:body}")]
    assert re.findall(r"\\Fx[A-Za-z]+", conclusion) == []
    # C109 (2), (3); C114 (2); C124 (VERIFY_rev1 V1, V2): the Conclusion's weighted-prior and extension clauses with their scope words
    assert ("From the weighted prior the weight was kept only on bibtex and Instacart. At the compared cap and trees (bibtex: cap 2) it led the "
            "start-matched control in neither. Extensions filed after the results kept an unweighted model in both; on bibtex, at the tuned cap and trees, "
            r"the draws were unresolved and the rule kept the control by default, although the weight was ahead on $\mapseven$ on both halves.") in conclusion
    assert r"\mbox{\url{\anonurl}}" in conclusion  # C114 (9)
    # C44 / C59 (8): the popularity clause as C44 fixed it (C71 (5) removed the inserted "small") prints verbatim once in Supp. S8; the Conclusion
    # scopes it to its registered direction (C102); PREREG_v3 section 8's sentence with the two Santander quantities prints in Section 4 (VERIFY_rev1 R10)
    registered_pop = "a popularity bias that a registered check confirms on Santander"
    assert r"a popularity bias~\cite{Abdollahpouri2017PopBias} whose direction a registered check confirms on Santander" in conclusion  # C112 (8)
    assert registered_pop not in tex
    assert supp.count(registered_pop) == 1 and supp.index(registered_pop) > s8
    four = tex[tex.index(r"\section{Why the Promised Shift Slips}"):tex.index(r"\section{Recipe}")]
    assert (r"A registered check measured the mean training prevalence of the inverse's listed labels \nRpopSArpGainPct\% above the same-cap reference's on "
            r"Santander at $c=\nScapSelected$, with no slot for the rarest third, a small effect") in four
    intro = tex[tex.index(r"\section{Introduction}"):tex.index(r"\textbf{Contributions.}")]
    assert re.findall(r"\\Fx[A-Za-z]+", intro) == []
    # C103: PREREG_v10 6 (a)'s clause leaves main.tex (its \providecommand fallback stays) and prints verbatim once in Supp. S8
    assert re.findall(r"(?<!\\providecommand\{)\\nCalselKeepClause(?![A-Za-z])", tex) == []
    calsel_hits = re.findall(r"(?<!\\providecommand\{)\\nCalselKeepClause(?![A-Za-z])", supp)
    assert len(calsel_hits) == 1
    three = tex[tex.index(r"\section{The Audit and Its Answer}"):tex.index(r"\section{Why the Promised Shift Slips}")]
    setup = tex[tex.index(r"\section{Setup: Data, Starts and the Twin}"):tex.index(r"\section{The Audit and Its Answer}")]
    keeps = tex[tex.index(r"\subsection{After the Results: The Two Keeps Revisited}"):tex.index(r"\subsection{Robustness}")]
    robust = tex[tex.index(r"\subsection{Robustness}"):tex.index(r"\section{Why the Promised Shift Slips}")]
    # C118: the E2 clause with its label (C109 (5)); C124: Section 3.1 under the subsection's label (after the results), the C118 form verbatim in S8;
    # the Introduction names the selection metric as a choice that can move a verdict and points to Section 3.1
    assert (r"Re-selected on calibrated validation $\mapseven$, the rule keeps the twin from both starts in the six tuned settings with draws, bibtex "
            r"included (Santander XGBoost lacks draws at some re-selected configurations).") in keeps and "re-selected" not in intro  # C125: shorter sentences
    moved_verbatim(r"Re-selected on calibrated validation $\mapseven$ (registered after the results), the rule keeps the twin from both starts in the six tuned "
                   "settings with draws, bibtex included; Santander XGBoost lacks draws at some re-selected cells (this section).")
    assert (r"Two design choices can move a keep verdict (\cref{sec:keeps}). One is the twin's tuning: on Instacart no model is tuned; in a "  # Z14 (page fit)
            r"single run, not registered, capping the registered twin at $c=\nIScapSelected$ raises its full-data $\mapseven$ by $\nStartTwinCapGapIc$. The "
            r"other is the selection metric: caps and trees are chosen on raw validation $\mapseven$, which the weight distorts.") in three  # C125 (3)
    assert "selection metric" not in intro and r"\nStartTwinCapGapIc" not in intro
    # C119, C121; C124 (VERIFY_rev1 V1): the Introduction's answer, the same-start comparison with its scope
    assert (r"From the weighted prior, the rule kept the weight only on bibtex and Instacart. Yet in neither setting did that weight lead a "
            r"\emph{start-matched control}, an unweighted model given the same start, at the compared cap and trees (bibtex: cap 2, below which the "
            r"control's first tree can be constant). Analyses filed after the results, a tuned control on bibtex and both models capped on Instacart, "
            r"kept an unweighted model in both settings; the registered verdicts stand (\cref{sec:keeps}).") in intro  # C125 (3); the Introduction line table
    assert "unresolved" not in intro and "halves" not in intro  # C109 (2): no bibtex extension fact in the Introduction without its scope
    assert "fail" not in intro  # VERIFY_rev1 V4: PREREG_v4 section 6 ("fails" without "from the default start")
    assert re.findall(r"\\Fx[A-Za-z]+", three[three.index(r"\paragraph{From the default start: the twin is kept.}"):]) == []  # C100 (3): plain words, verbatim in S8
    # C104 / C115: the utilities sentence in plain words; since C124 Table 2's columns "ahead on" carry its content (tests/test_verdict_ladder_table.py)
    # and the registered sentence prints verbatim in S8 (\nFxInterpUtility, below)
    assert "Its twin led by more than the margin at the median (R1 or R4)" not in tex and "Per-utility splits" not in tex
    assert "Table~2's columns ``ahead on'' give the utilities sentence's content" in supp
    # C59 (5), second clause (C71 (2); C100 (4); C120 (2)): since C124 Section 3.1 in plain words, the C120 sentence verbatim in S8 (locks 7, 35)
    assert "So at that cap the twin still leads on the full data." in keeps  # Z14 (page fit)
    moved_verbatim("So with both arms at that cap, on the full data the Instacart twin still leads (single runs).")
    # C109 (2), (4); C114 (1); C118-C121: the bibtex extension's facts with their sizes (keep_facts_numbers.tex); C124 (VERIFY_rev1 V2, R4): steps
    # (ii)-(iv) of Section 3.1, each with its label and scope; the B8.0.2 sentence verbatim in S8 (lock 25)
    assert r"(i)~Registered: the weight is kept over the twin. (ii)~Registered: the untuned control, both at cap 2, was ahead of the weight in every draw." in keeps  # Z14
    assert (r"(iii)~After the results, at the tuned caps and trees: the tuned control (\nKfBibtexExtNzeroCap, \nKfBibtexExtNzeroTrees{} trees) was ahead of "
            r"the weight by a median of only \nKfBibtexExtMedian{} $\mapseven$ (\nKfBibtexExtMin{} to \nKfBibtexExtMax), inside the margin; "  # Z14 (page fit)
            r"the draws are unresolved, so the rule keeps the control by default. (iv)~After the results, descriptive, same caps and trees: on the "
            r"two complementary halves of the training set the weight was ahead of the tuned control on $\mapseven$ beyond the margin, by \nKfBibtexHalfOne{} and "
            r"\nKfBibtexHalfTwo.") in keeps  # C125 (5)
    moved_verbatim(r"On bibtex the tuned N0 (\nKfBibtexExtNzeroCap, \nKfBibtexExtNzeroTrees{} trees) was ahead of W0 by a median of only \nKfBibtexExtMedian{} "
                   r"$\mapseven$ (\nKfBibtexExtMin{} to \nKfBibtexExtMax{} over the five draws), inside the margin: the draws at the selected cells are unresolved "
                   r"(R5), so the rule keeps the twin by default, although there, on the two complementary training halves, W0 was ahead on $\mapseven$ beyond the "
                   r"margin, by \nKfBibtexHalfOne{} and \nKfBibtexHalfTwo{} (descriptive; Table~S-Y).")
    assert (r"An extension repeated this on the five draws, both capped at \nIScapSelected: the weight stayed within the margin of the twin in every draw on "
            r"both utilities, so the rule keeps the twin (median $\mapseven$ lead of the twin $\Unsigned{\nXcIcMapMedian}$).") in keeps  # C125 (5); the control's
    # uncapped cell: S8's C58 (4) item and Table 2 (the Section 3 line table removed the clause)
    # C114 (1)'s parenthesis is replaced by the two levels themselves (C120): the uncapped level is the registered cell, the other the earlier stage's cap
    assert (r"without a cap, its registered cell, and \nStartTwinCalFiveIc{} at $c=\nIScapSelected$, the earlier stage's cap for the default-start "
            r"weight. The weight from the weighted prior scores \nStartWzeroCalUncIc{} at both. So at that cap the twin still leads") in keeps  # C125 (5); Z14
    assert "In single full-data runs under the deployment protocol, not registered, the twin scores" in keeps  # C118: one protocol in the sentence
    # PREREG_v11 section 3 (a selected cap below 2: every sentence reporting that cell states the count); C100 (6) (fulfilment); C118 (the counts'
    # denominator: labels with a training positive); C121 (3) ("one tree behind", PREREG_v8 0 (vii)); C124 (VERIFY_final R2): Section 3.1 states both
    # counts with both caps; the totals print in S8's PREREG_v11 paragraph, which says that the main text states the counts
    assert (r"On corel5k and bookmarks the tuned control's caps, \nXcCorelfiveNzeroCapBstar{} and \nXcBookmarksNzeroCapBstar, leave the first tree constant for "
            r"\nXcCorelfiveFirstTreeConstBstar{} and \nXcBookmarksFirstTreeConstBstar{} labels with a training positive; those labels continue as an unweighted "
            r"model from the default start, one tree behind.") in keeps  # C125 (5)
    assert "differs little" not in tex and "most labels" not in tex
    assert r"the main text's Section~3.1 states both counts with the caps (PREREG\_v11 section 3;" in supp
    assert r"(corel5k: \nKfCorelfiveFitted{} of \nKfCorelfiveLabels{}, the other \nKfCorelfiveUntrained{} have none and get a constant prediction" in supp
    # C115 (fix iv): bibtex's weighted-prior keep is a B* keep (unresolved at 60 trees, Supp. Table S-AB's B60 marks); C124: at its tuned cap and trees
    assert (r"\paragraph{From the weighted prior: two keeps.} The rule keeps the weight on bibtex and Instacart, where it was ahead of the twin on both utilities. On bibtex this "  # Z14-1
            r"holds at its tuned cap and trees only; at 60 trees the draws are unresolved.") in three  # C125 (5)
    # C119: the plan's "margin 0" is the weighted prior; C124: the comparison against the start-matched control at cap 2, with its size
    assert (r"On bibtex the comparison runs at cap \nKfBibtexCtlCap{} with the weighted ranker's trees: the weight's own cap is below 2, and below 2 the "
            r"control's first tree can be constant. There the weight trailed the control in every draw, by a median of \nKfBibtexCtlMedian{} $\mapseven$ "
            r"(\nKfBibtexCtlMin{} to \nKfBibtexCtlMax). On Instacart it stayed within the margin of the control in every draw.") in three  # C125 (5)
    for m in ("FxKeepVerdict", "FxMild", "FxInterpUtility", "FxInterpBudget", "FxInterpStart"):
        assert re.search(r"\\" + m + r"(?![A-Za-z])", tex) is None, m
    assert r"\FxAbstractInterp" not in tex and r"\FxAbstractOverride" not in tex
    # C100 (3): each of the five registered result sentences prints verbatim exactly once, in Supp. S8's "The registered sentences, verbatim"
    for m in ("nFxKeepVerdict", "nFxInterpUtility", "nFxInterpBudget", "nFxInterpStart", "nFxMildKeepVerdict",
              "nFxKeepVerdictSameStart", "nFxAbstractPointer"):  # the last two: C101 (they left the abstract)
        hits = [h.start() for h in re.finditer(r"(?<!\\providecommand\{)\\" + m + r"(?![A-Za-z])", supp)]
        assert len(hits) == 1 and hits[0] > s8, (m, hits)
    # C124: the block's head names the registered sentences the main text prints verbatim, with their sections, and the main text prints them
    opener = supp[s8:supp.index(r"\SuppFxItem", s8)]
    for where in (r"the rule of C46 (5) (Section~3", r"C46 (7)'s name of the Instacart cell with its note (Section~3",
                  "so the weight and its initial score have to be reported together'' (Section~3", r"PREREG\_v10 I1's sentence (Section~3.2)",
                  r"C64 (3)'s sentence (Section~4", r"PREREG\_v1 section 6's four registration sentences (Section~7)"):
        assert where in opener, where
    assert r"\FxRecipeRule{}" in three and r"\FxLabelDiagSentence{}" in four and r"\nCalselLaSentence{}" in robust
    assert (r"the one registered cell on the \nInLabels-label data (Instacart): both weighted rankers against the twin, all uncapped at 60 trees, untuned, "
            "whose full-data result was known at filing, so its draws check stability") in three  # C46 (7), C121 (1)(b)
    # PREREG_v8 6 (d)'s sentence as PREREG_v9 6 (d) rewrites it (lock 15), verbatim: in Supp. S8, no longer in the main text (C100 (8))
    lock15 = ("In the factorial Instacart, Santander LightGBM and the four benchmarks have a twin started at the weighted arm's prior (on the benchmarks at W0's cell, or at "
              "cap 2 where W0's cap is smaller and a label's first tree can revert to its prior); on Santander XGBoost and bookmarks a lead from the weighted prior does not "
              "separate the weight from the start.")
    assert supp.count(lock15) == 1 and lock15 not in tex
    # the timing statement (PREREG_v8 6 (d), PREREG_v9 6 (d)): both plans' filing points, what was known at each, in one sentence; C71 (3)
    # moved it from the Limitations to the supplement paragraph before Table S-P, completed with PREREG_v10 and C71
    assert ("PREREG\\_v8 was filed after opening 1 (an opening: a first reading of sealed results), and C63 at the same point; PREREG\\_v9 after the openings of C60 and C65; both plans "
            "before any Santander XGBoost or Santander milder-weight result was read, with W0's categories and its side at its own cells known, and PREREG\\_v9 with the "
            "default-start twin's draw scores at both cells known too") in supp and "known too" not in tex
    # C124 is the deviation that records this revision (drafted in the records folder; appended to prereg/deviations.md with the author's
    # approval, with row P106 of Table S-P, whose assertion joins the P98-P105 ones below then)
    assert ("PREREG\\_v4--v6, v8, v9 and v10 and deviations C45--C60, C63--C65, C69, C71 and C99--C130 (C59, C63, C69, C71, C102, C103, C104, "
            "C108, C109, C112, C127, C128 and C129 move print locations or wording only, C130 wording and one column of Table~2; C99--C130 were filed after every result and after internal reader panels; "
            "C126 opened the results of PREREG\\_v16)" in supp)
    # C113 (7); C114 (10): C99 adds displays; C116 (3); C117; C118: C100 adds displays too and C102 moves wording (the B7.9 release audit's note)
    # C116 (2), (3): Table S-P's caption names the shipped OpenTimestamps proofs; row P98 lists deviations.md as committed with C115-C116;
    # C117 (3): "the plan's first results" (was "its"); row P99 lists deviations.md as committed with C117
    assert ("OpenTimestamps proofs anchored in Bitcoin blocks of 2026-09-21 (UTC) date P29's plan file and the two draw-diagnostic scripts of "
            "deviation C42 (j)--(k) before the plan's first results (P39); they are in \\texttt{prereg/timestamps/} of the review mirror and of the repository.") in supp
    assert re.search(r"^P98 & 2026-10-02 & prereg/deviations\.md & [0-9a-f]{16} & deviations C115--C116: ", supp, flags=re.M)
    assert re.search(r"^P99 & 2026-10-02 & prereg/deviations\.md & [0-9a-f]{16} & deviation C117: ", supp, flags=re.M)
    assert re.search(r"^P100 & 2026-10-02 & prereg/deviations\.md & [0-9a-f]{16} & deviation C118: ", supp, flags=re.M)  # C118
    assert re.search(r"^P101 & 2026-10-02 & prereg/deviations\.md & [0-9a-f]{16} & deviation C119: ", supp, flags=re.M)  # C119
    assert re.search(r"^P102 & 2026-10-02 & prereg/deviations\.md & [0-9a-f]{16} & deviation C120: ", supp, flags=re.M)  # C120
    assert re.search(r"^P103 & 2026-10-02 & prereg/deviations\.md & [0-9a-f]{16} & deviation C121: ", supp, flags=re.M)  # C121
    assert re.search(r"^P104 & 2026-10-02 & prereg/deviations\.md & [0-9a-f]{16} & deviation C122: ", supp, flags=re.M)  # C122
    assert re.search(r"^P105 & 2026-10-02 & prereg/deviations\.md & [0-9a-f]{16} & deviation C123: ", supp, flags=re.M)  # C123
    assert re.search(r"^P106 & 2026-10-0\d & prereg/deviations\.md & [0-9a-f]{16} & deviation C124: ", supp, flags=re.M)  # C124
    assert re.search(r"^P107 & 2026-10-0\d & prereg/deviations\.md & [0-9a-f]{16} & deviation C125: ", supp, flags=re.M)  # C125
    assert re.search(r"^P108 & 2026-10-0\d & prereg/deviations\.md & [0-9a-f]{16} & deviation C126: ", supp, flags=re.M)  # C126
    assert re.search(r"^P109 & 2026-10-0\d & prereg/deviations\.md & [0-9a-f]{16} & deviation C127: ", supp, flags=re.M)  # C127
    assert re.search(r"^P110 & 2026-10-0\d & prereg/deviations\.md & [0-9a-f]{16} & deviation C128: ", supp, flags=re.M)  # C128
    assert re.search(r"^P111 & 2026-10-0\d & prereg/deviations\.md & [0-9a-f]{16} & deviation C129: ", supp, flags=re.M)  # C129
    assert re.search(r"^P112 & 2026-10-0\d & prereg/deviations\.md & [0-9a-f]{16} & deviation C130: ", supp, flags=re.M)  # C130
    # C123: the co-primary disclosure's values are those of the earlier stage, not those of Table 2; since C124 the sentence says so itself; the
    # registered sentence (C59, C71; lock 22) verbatim but for its pointers in S8's list of the exceptions
    assert (r"One exception touches a headline utility: rare-tercile recall@7 was made co-primary after the values of the earlier registered stage "
            r"(\cref{sec:decision}) had been seen, where the same-cap reference led both weighted rankers on it in every draw (\Supp{S8}); on $\mapseven$ alone "
            r"every keep verdict is the same (\cref{tab:factorial}).") in tex
    assert supp.count("rare-tercile recall@7 was made co-primary after PREREG\\_v2's values had been seen (the twin led both W0 and W on it in every draw); "
                      "on $\\mapseven$ alone every keep verdict is the same.") == 1
    # C122: the tuned control's keep on bibtex is the rule's default; C124: Section 3.1 in plain words, the C118/C122 form verbatim in S8 (lock 30)
    assert (r"the rule kept it over the weight in all \nXcSettingsDone{} tuned settings, the two without a registered control included. On bibtex it did so "
            "only by default, the draws being unresolved.") in keeps  # C125 (5)
    moved_verbatim(r"The registered same-start twin N0 was untuned. Tuned like every other arm in an extension planned after the results (all \nXcSettingsDone{} "
                   r"tuned settings, the two without a registered N0 too), it was kept over the weight in every setting (on bibtex by the rule's default).")
    # C121: C59 (6)'s T4 statement prints verbatim in Supp. S8 (since C124 only there; lock 3)
    assert supp.count(r"a threshold (the inverse helped in \nnInvHelped{} of \nnTwinPoints{}).") == 1 and "A registered third reading" not in tex
    # C119: C59 (1)'s start-control sentences (locks 36, 4); C124: Section 3 in plain words (the weighted-prior arm against the same-cap reference),
    # their last clause verbatim; the registered form and C113 (7)'s two sentences of the full-data contrast (locks 1, 2) verbatim in S8
    assert (r"This stage's registered weighted-prior check (not the later start-matched control) ran the weight from the weighted prior in the same Santander LightGBM draws, "  # Z14 L2 (C130)
            r"at that cap, chosen for the default-start weight: it was within $0.005$ $\mapseven$ of the reference (\nCapselSlgbmWzeroMin{} to "
            r"\nCapselSlgbmWzeroMax), so the weight and its initial score have to be reported together.") in three  # C125 (5); the Section 3 line table
    moved_verbatim(r"A registered start control ran W0 in the same Santander LightGBM draws. Started at its own weighted prior the weighted arm was within $0.005$ "
                   r"$\mapseven$ of the twin (\nCapselSlgbmWzeroMin{} to \nCapselSlgbmWzeroMax), so the weight and its initial score have to be reported together.")
    moved_verbatim(r"On Santander LightGBM at $c=2$, calibrated, the twin leads W0 by $\SuppUnsigned{\nStartWzeroDeltaZeroTwoLgbmPoint}$ on the full data, inside "
                   r"the margin. The two also stayed inside the registered margin in every draw of the start control (the main text's Section~3), so the initial "
                   r"score is part of what the comparison measures.")
    assert supp.count("The full-data runs are a reference, not draws.") == 1 and supp.count("The cap was chosen for W, not W0.") == 1  # the second: quoted in the item's label only
    # C117 (2): S8's label of PREREG_v9 6 (d)'s sentence names Table S-AB's c2 key, where the reason for cap 2 prints; C124: and B9's control displays
    assert ("since deviation C124 Section~3's paragraph on the start-matched control, Table~1, Table~2's control column and caption, and Table~S-AB's c2 key "
            "(why cap 2) carry its content") in supp
    # C100 (1)'s merge, split in two by C108 (6) (C113 (7) relabelled S8 only; VERIFY_final R7 (k))
    assert "(the main text's first diagnostic section, Section~3 until deviation C124, gave them in two sentences scoped to PREREG\\_v2's control" in supp
    assert ("in the two sentences scoped to PREREG\\_v2's control into which deviation C108 (6) split deviation C100 (1)'s merge" in supp
            and "control that deviation C113 (7) fixed" not in supp)
    assert "The dated order of every plan and deviation" in tex  # the Limitations point to it
    # C71 (4), (5): I1's sentence; T3's number; C64 (3)'s naming of the label-level diagnostic; the T5 note. C124: I1's sentence verbatim in Section 3.2
    # under "filed after the results" and the Limitations' form verbatim in S8 (lock 10); C64 (3)'s naming beside its fixed sentence in Section 4 and
    # the Limitations' form in S8 (lock 11; VERIFY_rev1 R5); the T5 note stays in Recipe (1) (lock 8; T5's registered consequence)
    limitations = tex[tex.index(r"\section{Limitations}"):tex.index(r"\section{Conclusion}")]
    assert r"\nScustDiff" in limitations and r"\nCalselLaSentence" not in limitations
    assert "; the other checks were filed after the results." in robust
    assert (r"One competing remedy was run as a sensitivity analysis filed after the results, post-hoc logit adjustment~\cite{Menon2021LogitAdjust} of the "
            r"twin at serving: \nCalselLaSentence{} In the six other settings the rule keeps the twin.") in robust  # C125 (5)
    moved_verbatim(r"One competing remedy, post-hoc logit adjustment~\cite{Menon2021LogitAdjust} of the twin at serving, was run as a sensitivity analysis "
                   r"registered after the results: \nCalselLaSentence{}")
    assert (r"A second diagnostic, descriptive and fixed after the first results were opened, pairs slippage with the recall@7 difference: "
            r"\FxLabelDiagSentence{}") in four
    moved_verbatim(r"A label-level diagnostic, descriptive and fixed after the first opening of sealed results, pairs slippage with the recall@7 difference "
                   r"(Table~S-O).")
    assert "and in our runs a weight shared by every label saturated a booster too (a share of its scores sat at exactly $1.0$; \\Supp{S8}, T5)" in tex  # T5's consequence
    assert "Recipe (1) of the main text prints the note (deviation C59 (7); deviation C124 keeps it there)." in supp
    # C58 (4): the start handicap of the control in plain words (Section 3), the two sentences verbatim in S8 (lock 9)
    assert (r"The control has a handicap of its own: started at the weighted prior, it begins $\ln w_j$ away from the best constant of its own loss, as the "
            r"weighted ranker does from the default start, so the comparison exchanges one start handicap for the other.") in three
    moved_verbatim(r"A twin started at the weighted prior begins $\ln w_j$ away from the best constant of its own loss, as the weighted arm does at the default "
                   r"start; W0 against N0 therefore exchanges one start handicap for the other. On Instacart the registered cell is uncapped, where the unweighted "
                   r"arm scores $\nStartTwinCapGapIc$ $\mapseven$ below its capped self while W0 does not move (this section), so an N0 lead or trail there is "
                   r"read with both facts.")
    # C46 (5): the rule verbatim, its reading's timing in plain words beside it (VERIFY_rev1 R1); the B8.0.2 frame verbatim in S8 (lock 13)
    assert (r"The rule, registered before any result of the audit: \FxRecipeRule{} No verdict depends on which utility counts as the one fixed in advance: "
            r"both weighted-prior keeps win on both utilities. The plan did not say which; that either may serve was settled after the four smaller "
            r"benchmarks' results and before any other result of the audit was opened.") in three  # C125 (5); the Section 3 line table (C49's timing)
    moved_verbatim(r"The rule, fixed before any factorial result: \nFxRecipeRule{} Its reading that either utility can serve was fixed after the four "
                   r"benchmarks' results; both weight keeps below are R2 on both utilities, so either reading keeps them.")
    # C118: PREREG_v2 section 11's verdict (the analysis day's hand wording) and T6's rule print verbatim once in Supp. S8; C124: Recipe (2) applies the
    # rule of Section 3 and Section 3 states the earlier stage's draws; the registered word of those draws does not print in the main text.
    # PREREG_v2 section 11 ("Mapping to the recommendation (Recipe step 2)"), C59 (2), C118 (8): Recipe (2) gives the verdict with its W0 qualifier in
    # plain words; since C124 with the same-cap reference named where C118's words name the twin (lock 28 reworded; VERIFY_final R5)
    recipe = tex[tex.index(r"\section{Recipe}"):tex.index(r"\section{Related Work}")]
    assert (r"(2)~\textbf{Tune each model's cap and trees on validation and calibrate both alike} (\cref{tab:protocol}); keep the weight only under the "
            r"registered rule of \cref{sec:decision}. In the earlier registered stage (Santander LightGBM and XGBoost, Instacart; \cref{sec:decision}) the "
            r"same-cap reference was ahead in every draw on all three settings; started at its weighted prior the weight was within the margin "
            r"(Santander LightGBM). (3)~") in recipe
    assert "The main text's Recipe (2) gives it in plain words (deviation C118;" in supp and "gave it in plain words from deviation C118 until" not in supp
    assert "(Recipe (2) gives it in plain words, deviations C118 and C124;" in supp and "Recipe (2) did from deviation C118 until deviation C124" not in supp
    assert (r"The reference, calibrated alike, led by more than $0.005$ $\mapseven$ in every draw on Santander LightGBM, Santander XGBoost and Instacart "
            r"(ranges: \Supp{S8}).") in three  # C125 (5): the three ranges print in S8's PREREG_v2 section 12 item only
    for m in ("nCapselSlgbmMin", "nCapselSxgbMin", "nCapselIcMin", "nCapselSlgbmMax", "nCapselSxgbMax", "nCapselIcMax"):
        assert re.search(r"(?<!\\providecommand\{)\\" + m + r"(?![A-Za-z])", tex_body_for_ranges) is None, m
        assert re.search(r"(?<!\\providecommand\{)\\" + m + r"(?![A-Za-z])", supp[s8:]), m
    recipe_verdict = ("In our replication the twin met that bar in every draw of every setting, so we would not keep the weight for this utility, for the weight as "
                      "LightGBM applies it by default; started at its weighted prior the weight was not worse.")
    assert supp.count(recipe_verdict) == 1 and supp.index(recipe_verdict) > s8 and recipe_verdict not in tex
    assert "the cap is the one with the best validation-period raw $\\mapseven$ of the weighted arm" in supp and "best validation-period raw" not in tex
    assert "replication" not in re.sub(r"(?<!\\)%[^\n]*", "", tex[tex.index(r"\begin{abstract}"):tex.index(r"\label{end:body}")])
    assert r"\FxAbstractOverflowNote{}" in tex and r"\FxNSameStartSettings{}" in tex and re.search(r"\\FxNoSameStartSettings(?![A-Za-z])", tex)
    # C115: locations moved, not loosened. The category table, with PREREG_v8 6 (a)'s verbatim c2 key (\nFxCatTableCtwoClause), the mark key
    # (\nFxCatTableKey), the kept key (\nFxCatTableKeptKey) and the SE range (\nFxSeMapRange), prints in the supplement as Table S-AB; the
    # body's Table 2 is since C124 the plain decision table (tab_verdict_plain_body.tex; tests/test_verdict_ladder_table.py)
    sab = supp[supp.index(r"\renewcommand{\thetable}{S-AB}"):]
    sab = sab[:sab.index(r"\end{table*}")]
    for m in (r"\nFxCatTableCtwoClause; c2 cells are not the kept cell", r"\nFxCatTableKeptKey{}", r"\nFxCatTableKey.", r"\nFxSeMapRange{}",
              r"\inputbody{figures/tab_factorial_table2_body.tex}", r"\label{tab:fx_categories}"):
        assert sab.count(m) == 1, m
    tex_code = re.sub(r"(?<!\\)%[^\n]*", "", tex)
    for m in ("FxCatTableCtwoClause", "FxCatTableKeptKey", "FxCatTableKey"):
        assert re.search(r"\\n?" + m + r"(?![A-Za-z])", tex_code) is None, m
    assert "tab_factorial_table2_body.tex" not in tex_code
    t2 = tex[tex.index(r"\caption{\textbf{The registered verdicts: which model the rule keeps.}"):tex.index(r"\label{tab:factorial}")]
    assert r"Five draws, both models calibrated, each at its own tuned cap and trees (Instacart: the fixed, untuned cell)." in t2  # VERIFY_rev1 R11
    assert "(categories per utility: " not in t2 and "every comparison's category per utility (Tables~S-AB, S-Z)" in setup  # C125 (4): the Labels paragraph
    assert (r"Control: start-matched, untuned, outside the rule; on \nVtCapTwoSettings{} both models at cap 2 with W0's "
            r"trees. \nVtReplicatesNote{} (\cref{sec:robust}, whose twelve verdicts add W0 vs N0). \mbox{--}: none.") in t2  # Z14 L4: the replicates column (C130)  # C124 (page fit): "registered once related results were known" prints in Section 3's paragraph
    assert r"\input{../shared/figures/tab_verdict_plain_body.tex}" in tex and "tab_verdict_ladder_body" not in tex_code
    # C118-C121's legend under the table: since C124 the category words are defined where the rule is (Section 3), the column "plan known" is
    # Supp. Table S-E's classes (the author's ruling 3), the dagger is the caption's list of the cap-2 settings
    for phrase in (r"\emph{twin ahead} (all five differences above zero, the median beyond the margin)",
                   r"\emph{weight ahead} (the mirror image)",
                   r"\emph{within margin} (every draw and its interval inside the margin)", r"\emph{unresolved} (anything else)"):  # C125 (5)
        assert phrase in three, phrase
    assert "with a 90\\% bootstrap interval" in three  # the interval's level, stated once in the sentence before the categories
    # C46 (2): the paper states once, where the categories are defined, what "led (trailed) in every draw" means; C118 (4)(a) put it in Table 2's legend,
    # C124 (VERIFY_final R6) after the category definitions, before the rule
    led = r"\emph{unresolved} (anything else). In the text, ``led (trailed) in every draw'' names \emph{weight ahead} (\emph{twin ahead}). The rule, registered"
    assert led in three and tex.count("led (trailed) in every draw") == 1
    assert "states after them that ``led (trailed) in every draw'' names" in supp and "defines its category words instead" not in supp
    assert "plan known" not in tex_code and "Table~S-E's classes A, B and C" in supp and r"\dagger" not in tex_code
    assert supp.count("name R1 or R4 only (an R5 median can lie beyond it), and ``led its twin'' names R2.") == 1 and "an R5 median can lie beyond it" not in tex
    # C63 (5); C124 (ruling 3): no plan or deviation code in the body's running text (the plan names are in Supp. Tables S-E and S-P)
    body = re.sub(r"(?<!\\)%[^\n]*", "", tex[tex.index(r"\begin{abstract}"):tex.index(r"\label{end:body}")])
    assert [ln for ln in body.split("\n") if re.search(r"PREREG\\_v|\bC\d\d\b", ln)] == []
    # VERIFY_rev1 R6: the labels, defined once (Section 2)
    assert r"\emph{Single run}: one full-data run per model, not registered unless marked." in setup and r"\emph{After the results}: its plan (or, for a count, its choice) was filed after" in setup
    # PREREG_v9 6 (e): where the control exists and that each was registered once related results were known (Section 3); the literal list with the
    # filing points prints verbatim once in Supp. S8
    start = tex.index(r"\paragraph{The start-matched control.}")
    confound = tex[start:tex.index("\n\n", start)]
    assert (r"It exists on \FxNSameStartSettings{} settings, Instacart's cell counted as one; \FxNoSameStartSettings{} have none. Each was registered once "
            r"related results were known, and the control is untuned and outside the rule.") in confound  # C125 (5)
    literal = ("the one Instacart cell, uncapped at 60 trees and registered after its full-data result was known, the four smaller benchmarks, at cells registered after W0's "
               "draw results were known, and Santander LightGBM, at W0's own cells registered after W0's draw results and the benchmarks' N0 results were known; on "
               r"\nFxNoSameStartSettings{} start and weight move together")
    assert supp.count(literal) == 1 and supp.index(literal) > s8 and "at W0's own cells registered after" not in tex
    # C124 (VERIFY_rev1 R12): the supplement's statements about the main text follow B9's sections, names and tables
    for stmt in ("in one sentence of its Section~4 and one clause", "The main text's Table~3 gives the same released runs under the deployment protocol",
                 "From the default start the rule keeps the twin in every setting (abstract; Sections 1, 3, 8)", r"\emph{The same-cap reference}, R:",
                 r"\emph{The start-matched control}, N0:", r"\emph{The twin}, N:", "the main text's ``earlier registered stage''",
                 r"\paragraph{The exactness map (Section~4 of the main text).}", "The main text's Section~4 prints its one fixed sentence",
                 "Rows filed before deviation C124 name the main text's sections as numbered then"):
        assert stmt in supp, stmt
    for stale in ("Table~2's last column (``plan known'')", "main text's Table~3, row (4), recurs", "the statement stands in Section~5 of the main text",
                  "The main text's Discussion prints its one fixed sentence", "which the main text's Limitations give with the label",
                  "Section~5 of the main text reports the sign", "The main text (Section~3) quotes"):
        assert stale not in supp, stale
    # C124 (VERIFY_final): the remaining scope words, labels and registered places of B9's final text
    # R1: Section 3.1's summary keeps the halves' scope (C108 (1), C119 (1)(d): on MAP@7; rare-tercile halves are inside the margin)
    assert (r"On bibtex, at the tuned configurations, the draws are unresolved and the rule keeps the unweighted model by default, although on $\mapseven$ "
            "both training halves favour the weight beyond the margin.") in keeps
    # R3: contribution (2) reads the public pairs with their label; "halved" is about the count of pairs with the unweighted model ahead
    assert ("on public pairs outside the audit (single runs) calibrating both alike halved the number of pairs the unweighted model led.") in tex
    assert tex.count("halved the number of pairs") == 1  # C125 (3), (6): the Section 4 sentence that repeated the counts is removed; Table 3 holds them
    assert "halved the unweighted model's leads" not in tex
    nums = (ROOT / "publications" / "shared" / "figures" / "numbers.tex").read_text(encoding="utf-8")
    raw, cal = (int(re.search(r"\\newcommand\{\\" + m + r"\}\{(\d+)\}", nums).group(1)) for m in ("nnMulanShipRawTwinAhead", "nnMulanShipCalTwinAhead"))
    assert raw == 2 * cal, (raw, cal)
    # R4: what was known at filing is named claim by claim in Table S-E, and for Santander in the design paragraph
    assert (r"\emph{Registered}: its plan was filed before its runs; where related results of the setting were already known, "  # Z14 (page fit)
            r"\Supp{Table~\mbox{S-E}} says so, claim by claim.") in setup
    assert r"Registered before its runs (on Santander the earlier stage's results were known)" in three and "plans and dates (Table~S-P)" in setup  # C125 (4)
    assert "names the reading of the rule's utility clause" not in supp and "in its design paragraph, that on Santander the earlier stage's results were known" in supp
    # S9: the labels' scope
    assert r"\paragraph{Labels, and where the detail is.} Every result of Sections 3 and 4 carries at least one of four labels" in setup  # C125 (4)
    assert ("The supplement holds the plans and dates (Table~S-P), every comparison's category per utility (Tables~S-AB, S-Z), the per-draw intervals, "
            "secondary metrics, halves, seed and margins (Figs.~S6--S7, Tables~S-G to S-AA) and, in S8, a glossary, the library starts and the verbatim "
            "registered sentences the body rewords.") in setup
    # Figure 1's caption: the control column at W0's cap and trees, or both at cap 2 where marked (the lever study; VERIFY_rev1 R11); since Z12
    # (2026-10-03, the figure at full text width) the caption names the cap rule and the first-tree reason stays in the Introduction and Section 3
    f1 = tex[tex.index(r"\caption{\textbf{The registered audit, draw by draw.}"):tex.index(r"\label{fig:one}")]
    assert ("W and W0 are compared with the twin at their own tuned cap and trees. W0 is also compared with the control; both run at W0's cap and trees, "
            "except where ``cap~2'' marks both at cap~2 with W0's trees (W0's own cap is below 2 there). Below the line: the fixed, untuned Instacart cell.") in f1
    assert "below which the control's first tree can be constant" in tex  # the reason, in the Introduction
    # Section 4: the opener's label, the exceptions of the guarantee (C108 (7)'s free wording, shortened; no "fails", PREREG_v4 section 6), Table 3's public
    # pairs' calibration split (Supp. S6)
    assert ("The bound and diagnostics pre-screen a weight and locate its shortfall; none predicts a keep verdict. "
            "Unless marked, the numbers are single full-data runs of the released LightGBM and XGBoost pairs") in four  # Z14 L1
    assert (r"The two exceptions lack a training positive, so the premise of \cref{thm:correction}(b) is unmet; the count checks the implementation.") in four
    assert re.search(r"\bfails?\b", re.sub(r"(?<!\\)%[^\n]*", "", four)) is None
    assert r"$\mathrm{MAP}@\min(7,L)$, calibrated on 30\% of each training file; not registered; \Supp{S6, S8})" in four
    # Section 3.2: the registered secondaries' label; the seed sentence (PREREG_v15 section 3: in the Limitations until C124, in Section 3.2 since)
    assert r"Registered descriptive secondary metrics (MAP@3/5/10, NDCG@7~\cite{Jarvelin2002NDCG}, P@7, PSP@7~\cite{Jain2016XMLLoss})" in robust  # Z13: NDCG and PSP cited at the point of use
    assert (r"A second learner seed~\cite{Rodriguez2026Seeds} alters only LightGBM's bin-boundary sample on Santander (the other boosted fits do not use the seed); "  # Z13
            r"there it left \nSeedCatSame{} of the \nSeedCategories{} categories (\nSeedContrasts{} comparisons by two utilities) and \nSeedKeepSame{} of "
            r"\nSeedKeeps{} keep verdicts unchanged.") in robust
    assert "seed" not in limitations.replace("one learner seed (a second only on Santander", "")
    # V1, S2, S8 in the supplement: the abstract's same-start label, Table S-P's section map, the S8 opener lists T5's note
    assert ("the Introduction and the Conclusion give them in plain words, scoped to the compared cap and trees (bibtex: cap 2); since deviation C125 the "
            "abstract gives the same-start sentence without the scope words") in supp  # C125 (2), (8)
    assert "and Section~7's Table~3 and label-level sentence, the Recipe (in Section~7) is Section~5" in supp
    assert "T5's note (Section~5, Recipe (1)); PREREG\\_v1 section 6's four registration sentences (Section~7)." in opener


def test_v8_pending_and_partial_states_print_as_incomplete_never_blank(v8_cases):
    p, s = v8_cases["pending"], v8_cases["pending"]["s"]
    assert p["v8"] == {k: {"b60": None, "bstar": None} for k in fd.V8_BENCHMARKS} and p["record"]["prereg_v8"]["files"]["mulan_corel5k_n0_b60"].startswith("absent: pending")
    assert all(v.startswith("incomplete") for by in p["record"]["prereg_v8"]["categories"].values() for v in by.values())
    # the table: the column group present, every benchmark cell "inc." (with its c2), en dashes elsewhere
    rows = {ln.split(" & ")[0]: ln[:-3].split(" & ") for ln in p["numeric"].splitlines() if ln.endswith(r" \\") and not ln.startswith(" &")}
    assert rows["corel5k"][10:12] == ["inc.", "inc."] and rows["bibtex"][10:12] == [r"inc.\textsuperscript{c2}"] * 2 and rows["enron"][10:12] == ["inc.", r"inc.\textsuperscript{c2}"]
    assert r"bibtex & R1 / R1 & R1 / R1 & R5 / R5 & R2 / R3 & inc.\textsuperscript{c2} & inc.\textsuperscript{c2} &" in p["words"]
    assert rows["Instacart"][10:12] == [r"\mbox{--}", r"\mbox{--}"] and r"\multicolumn{2}{c}{W0 vs N0}" in p["numeric"]
    assert r"corel5k & B60 & \multicolumn{4}{c}{incomplete} & \mbox{--} & $\infty$/60 & $\infty$/60 & \mbox{--} \\" in p["body"].split(fd.V8_BODY_GROUP)[1]
    # the sentences: the incomplete predicate over the four benchmarks, the moved settings named; the clauses in C54 (1)'s incomplete form
    assert s["VeightNzeroBstar"] == ("With both arms started at the weighted arm's prior, at the B$^{*}$ comparison cells the weighted arm was analysed in too few draws "
                                    "on the four benchmarks (bibtex, corel16k and enron at cap 2).")
    assert s["VeightNzeroBsixty"] == "With both arms started at the weighted arm's prior, at the B60 comparison cells the weighted arm was analysed in too few draws on the four benchmarks (bibtex at cap 2)."
    # two moved benchmarks in one group take C46 (1)'s group name with the moved members named in its parenthesis
    grp = "two of the five benchmarks (bibtex and enron; bibtex and enron at cap 2)"
    assert s["InterpStart"] == ("From its weighted prior the weight led its twin on two of the five benchmarks (bibtex and enron) and Instacart; on " + grp
                                + " its comparison with " + TW + " was analysed in too few draws, and on Instacart it trailed " + TW + " in every draw.")
    assert s["KeepVerdictSameStart"] == s["KeepVerdict"][:-1] + ("; on " + grp + " its comparison with " + TW + " was analysed in too few draws, and on Instacart, "
                                                                 "with both arms started there, the weight trailed " + TW + " in every draw.")
    assert p["record"]["prereg_v8"]["counts"]["SameStartVerb"] == "is registered" and p["record"]["prereg_v8"]["counts"]["NSameStartSettings"] == "five"
    assert (p["dir"] / fd.V8_MEANS_TABLE).is_file() and p["record"]["prereg_v8"]["w0_level_check"] == {"compared": 0, "mismatches": []}
    # partial: bibtex's two files present, the rest pending
    q = v8_cases["v8_partial"]
    assert sorted(k for k in q["record"]["inputs"] if k in V8_NAMES) == ["mulan_bibtex_n0_b60", "mulan_bibtex_n0_bstar"]
    assert q["s"]["VeightNzeroBstar"] == ("With both arms started at the weighted arm's prior, at the B$^{*}$ comparison cells the weighted arm was analysed in too few draws on three of "
                                          "the four benchmarks (corel5k, corel16k and enron; corel16k and enron at cap 2), and led its twin in every draw on bibtex (at cap 2).")
    # without PREREG_v8 in force nothing of it prints
    w = v8_cases["without"]
    assert "prereg_v8" not in w["record"] and r"\multicolumn{2}{c}{W0 vs N0}" not in w["numeric"] and not any(k.startswith("Veight") for k in w["s"])
    assert fd.V8_BODY_GROUP not in w["body"] and not (w["dir"] / fd.V8_MEANS_TABLE).exists()
    assert r"\newcommand{\nFxNSameStartSettings}{one}" in w["macros"] and r"\newcommand{\nFxNoSameStartSettings}{Santander, corel5k, bibtex, corel16k, enron and bookmarks}" in w["macros"]


def test_abstract_overflow_rule_of_c60_8(v8_cases):
    """C60 (8): over 250 words by registered text alone the abstract prints in full and the Limitations say so; the record
    names whether the overflow is at the shortest opening (permitted) or not (the opening must be shortened)."""
    c = v8_cases["v8"]
    registered = fd.count_words(fd.abstract_c63_mild(c["s"]))
    fits = _render_v8(c["dir"].parent / "fits", c["inputs"], abstract_free_words=250 - registered)
    assert fits["s"]["AbstractOverflowNote"] == "" and fits["record"]["abstract"]["overflow_registered"] is False and fits["s"]["AbstractMild"]
    # one word more: 6 (d)'s sentence moves to the Conclusion first (C54 (2)); still within the limit with the pointer
    moved = _render_v8(c["dir"].parent / "moved", c["inputs"], abstract_free_words=251 - registered)
    assert moved["s"]["ConclMild"] and moved["s"]["AbstractOverflowNote"] == "" and moved["record"]["abstract"]["total_words"] <= 250
    # the registered block with the pointer alone over the limit: the note prints; permitted only at or below the shortest opening
    tail = fd.count_words(" ".join([c["s"]["KeepVerdictSameStart"], fd.ABSTRACT_TAIL]))
    over = _render_v8(c["dir"].parent / "over", c["inputs"], abstract_free_words=251 - tail)
    assert over["s"]["AbstractOverflowNote"] == fd.ABSTRACT_OVERFLOW_NOTE and over["record"]["abstract"]["overflow_registered"] is True
    assert over["record"]["abstract"]["overflow_permitted"] == (251 - tail <= fd.ABSTRACT_FREE_MIN_WORDS)
    assert r"\newcommand{\nFxAbstractOverflowNote}{" + fd.ABSTRACT_OVERFLOW_NOTE + "}" in over["macros"]


V8_DOC = r"""\documentclass{llncs}
\usepackage[T1]{fontenc}
\usepackage{booktabs}
\usepackage{amsmath,amssymb}
\input{factorial_numbers.tex}
\newsavebox\fxbox
\begin{document}
\typeout{FXWIDTH textwidth=\the\textwidth}
\sbox\fxbox{\input{tab_factorial_numeric_body.tex}}\typeout{FXWIDTH numeric=\the\wd\fxbox}
\sbox\fxbox{\input{tab_factorial_categories_body.tex}}\typeout{FXWIDTH categories=\the\wd\fxbox}
\sbox\fxbox{\input{tab_factorial_body.tex}}\typeout{FXWIDTH body=\the\wd\fxbox}
\sbox\fxbox{\input{tab_factorial_n0_means_supp.tex}}\typeout{FXWIDTH means=\the\wd\fxbox}
\nFxKeepVerdictSameStart{} \nFxVeightNzeroBstar{} \nFxVeightNzeroRareBstar{} \nFxVeightNzeroBsixty{} \nFxVeightNzeroRareBsixty{} \nFxInterpStart{}
\nFxCatTableCtwoKey{} \nFxNSameStartSettings{} of \nFxNSettingsByDataset{} (\nFxNoSameStartSettings{}) \nFxSameStartVerb{} \nFxAbstractOverflowNote{}
\end{document}
"""


@pytest.mark.parametrize("case", ["v8", "pending", "v8_partial"])
def test_v8_tables_and_macros_compile_within_the_text_width(v8_cases, case, tmp_path):
    exe = find_pdflatex()
    if exe is None:
        pytest.skip("pdflatex not found")
    d = tmp_path / case
    shutil.copytree(v8_cases[case]["dir"], d, ignore=shutil.ignore_patterns("inputs"))
    (d / "doc.tex").write_text(V8_DOC, encoding="utf-8", newline="\n")
    run = subprocess.run([exe, "-interaction=nonstopmode", "-halt-on-error", "doc.tex"], cwd=d, capture_output=True, text=True, timeout=300)
    assert run.returncode == 0, run.stdout[-3000:]
    widths = {k: float(v) for k, v in re.findall(r"FXWIDTH (\w+)=([\d.]+)pt", run.stdout)}
    lay = v8_cases[case]["record"]["category_table"]["layout"]
    print(case, {k: f"{v:.1f} pt" for k, v in widths.items()}, "layout", lay["size"], lay["tabcolsep_pt"], lay["estimated_width_pt"])
    assert all(widths[k] <= widths["textwidth"] for k in ("numeric", "categories", "means")), widths
    assert widths["body"] <= 506.0, widths  # Supp. Table S-F is a table* of the acmart supplement (7 in); its N0 rows may exceed the LNCS width by a few pt
    assert lay["fits"] and abs(widths["numeric"] - lay["estimated_width_pt"]) <= 6.0, (widths["numeric"], lay)  # the width model against pdflatex
    assert "Overfull" not in run.stdout


# PREREG_v9 (registered 2026-09-27 03:13 UTC, after the openings of C60 and C65): N0 on Santander LightGBM at W0's registered cells (cap 5 at
# 60 trees; uncapped at 600 trees), PREREG_v8 section 6 applied with Santander LightGBM added. Synthetic mocks only (MOCK_CASES["v9"]); no
# output of PREREG_v9 is read before its opening record. ------------------------------------------------------------------------------------

V9_NAMES = ("santander_lgbm_n0_b60", "santander_lgbm_n0_bstar")
SL = "Santander LightGBM"
V9_ROOT = "outputs_factorial_lgbm_v9"
OPEN_DIR = Path(os.environ.get("FX_OPEN_DIR", ROOT / "artifacts" / "results" / "factorial"))  # the opened analyses (shipped copies of C60 / C65's folder)


@pytest.fixture(scope="module")
def v9_cases(templates, tmp_path_factory):
    work = tmp_path_factory.mktemp("fxd_v9")
    out = {}
    for case in ("v9", "v9_partial"):
        fd.write_inputs(fd.mock_results(case, work, templates), work / case / "inputs")
        out[case] = _render_v8(work / case, work / case / "inputs")
    # the pending state of the analysis day: PREREG_v8's eight files present, PREREG_v9's two absent (sealed), PREREG_v9 in force (--with-v9)
    d = work / "pending" / "inputs"
    shutil.copytree(work / "v9" / "inputs", d)
    for name in V9_NAMES:
        (d / f"{name}_factorial.json").unlink()
    out["pending"] = _render_v8(work / "pending", d, with_v9=True)
    # the same inputs without the flag: PREREG_v8 alone in force, nothing of PREREG_v9 prints
    out["without"] = _render_v8(work / "without", d)
    return out


def test_v9_mock_files_have_the_fixed_mode_shape_and_the_plan_cells(v9_cases):
    src = v9_cases["v9"]["inputs"]
    for name, (cap, t) in zip(V9_NAMES, (("5", 60), ("inf", 600))):
        r = json.loads((src / f"{name}_factorial.json").read_text(encoding="utf-8"))
        assert r["setting"] == name and r["mode"] == "fixed" and r["arms"] == {"weighted": ["w0"], "twin": "n"} and r["layout"] == f"T{t}"
        assert r["fixed_cells"] == {"w0": f"fx_w0_c{cap}_{{draw}}", "n": f"{V9_ROOT}/fx_n0_c{cap}_{{draw}}"}
        assert r["compared_cells"] == {"fixed": {"w0": {"own": {"weighted": f"fx_w0_c{cap}_{{draw}}/T{t}", "twin": f"{V9_ROOT}/fx_n0_c{cap}_{{draw}}/T{t}"}}}}
        assert r["synthetic_mock"] is True and "run_meta_check" in r and "selection" not in r and list(r["summaries"]) == ["fixed"]
    # one same-start table for both plans, Santander first; the plan's cells are W0's own (no move, no c2 mark)
    assert fd.SAME_START_SETTINGS == ("santander_lgbm", *fd.V8_BENCHMARKS) and fd.SAME_START_PLAN["santander_lgbm"] == fd.PLAN_V9 and fd.V8_CELLS is fd.SAME_START_CELLS
    assert fd.SAME_START_CELLS["santander_lgbm"] == {"b60": {"w0": ("5", 60), "cell": ("5", 60)}, "bstar": {"w0": ("inf", 600), "cell": ("inf", 600)}}
    assert not fd.v8_moved("santander_lgbm", "b60") and not fd.v8_moved("santander_lgbm", "bstar") and "santander_lgbm" not in fd.v8_moved_keys("bstar")
    assert fd.v8_moved_keys("bstar") == frozenset({"mulan_bibtex", "mulan_corel16k", "mulan_enron"}) and fd.v8_ds("santander_lgbm") == V9_ROOT and fd.v8_ds("mulan_enron") == "enron"
    assert fd.V9_FILES == V9_NAMES and fd.SAME_START_FILES == (*V9_NAMES, *V8_NAMES)
    # the PREREG_v4 mock's W0 selection is the plan's; a different one is refused naming PREREG_v9
    loaded = v9_cases["v9"]["loaded"]
    sel = loaded["santander_lgbm"]["selection"]["w0"]
    assert (sel["B60"]["cap"], sel["B60"]["checkpoint"], sel["Bstar"]["cap"], sel["Bstar"]["checkpoint"]) == ("5", 60, "inf", 600)
    fd.check_v8_w0_cells(loaded)
    bad = copy.deepcopy(loaded)
    bad["santander_lgbm"]["selection"]["w0"]["Bstar"]["checkpoint"] = 540
    with pytest.raises(SystemExit, match="PREREG_v9_factorial.md section 2 registers"):
        fd.check_v8_w0_cells(bad, ["santander_lgbm"])
    fd.check_v8_w0_cells(bad, list(fd.V8_BENCHMARKS))  # a setting not in force is not checked
    # the record: both plans, their files, the plan's cells, the categories; W0's levels agree with the PREREG_v4 file's at both cells
    rec = v9_cases["v9"]["record"]
    assert rec["prereg_v9"]["plan"] == fd.PLAN_V9 and rec["prereg_v9"]["in_force"] and rec["prereg_v9"]["files"] == {n: f"{n}_factorial.json" for n in V9_NAMES}
    assert rec["prereg_v9"]["cells"] == {"santander_lgbm": {"b60": {"w0": ["5", 60], "comparison": ["5", 60], "moved": False},
                                                            "bstar": {"w0": ["inf", 600], "comparison": ["inf", 600], "moved": False}}}
    cats = rec["prereg_v9"]["categories"]
    assert list(cats) == list(V9_NAMES) and cats["santander_lgbm_n0_b60"]["w0/fixed/own/map"].startswith("R3") and cats["santander_lgbm_n0_b60"]["w0/fixed/own/rare"].startswith("R3")
    assert cats["santander_lgbm_n0_bstar"]["w0/fixed/own/map"].startswith("R5") and cats["santander_lgbm_n0_bstar"]["w0/fixed/own/map"].endswith("(n = 4)")
    assert rec["prereg_v8"]["files"] == {n: f"{n}_factorial.json" for n in V8_NAMES} and set(rec["prereg_v8"]["cells"]) == set(fd.V8_BENCHMARKS)
    assert rec["prereg_v9"]["w0_level_check"]["mismatches"] == [] and rec["prereg_v9"]["w0_level_check"]["compared"] > 0
    assert rec["prereg_v9"]["w0_level_check"] == rec["prereg_v8"]["w0_level_check"]  # one check over every same-start cell in force
    assert {k: v["file"] for k, v in rec["inputs"].items() if k in V9_NAMES} == {n: f"{n}_factorial.json" for n in V9_NAMES}


def test_v9_loader_checks_the_root_cell_and_layout_and_the_plans_are_in_force_apart(v9_cases, tmp_path):
    src = v9_cases["v9"]["inputs"]
    good = json.loads((src / "santander_lgbm_n0_bstar_factorial.json").read_text(encoding="utf-8"))
    edits = {
        "root": lambda r: r["compared_cells"]["fixed"]["w0"]["own"].update(twin="santander_lgbm/fx_n0_cinf_{draw}/T600"),  # N0 not in its own root
        "twin": lambda r: r["compared_cells"]["fixed"]["w0"]["own"].update(twin=f"{V9_ROOT}/fx_n_cinf_{{draw}}/T600"),  # PREREG_v4's twin, not N0
        "cell": lambda r: r["compared_cells"]["fixed"]["w0"]["own"].update(weighted="fx_w0_c5_{draw}/T600"),  # not W0's B* cell
        "layout": lambda r: r.update(layout="T540"),
        "setting": lambda r: r.update(setting="santander_lgbm_n0_b60"),
        "arms": lambda r: r.update(arms={"weighted": ["w", "w0"], "twin": "n"}),
    }
    for name, edit in edits.items():
        d = tmp_path / name
        d.mkdir()
        r = copy.deepcopy(good)
        edit(r)
        (d / "santander_lgbm_n0_bstar_factorial.json").write_text(json.dumps(r), encoding="utf-8")
        with pytest.raises(SystemExit, match="PREREG_v9_factorial.md analyses|holds setting"):
            fd.load_v8(d, {})
    # absence: nothing in force without a flag; with --with-v9 alone Santander LightGBM's two cells pending and no benchmark key; both flags: all five
    assert fd.load_v8(tmp_path / "nothing", {}) == (None, {})
    v8, inputs = fd.load_v8(tmp_path / "nothing", {}, with_v9=True)
    assert inputs == {} and v8 == {"santander_lgbm": {"b60": None, "bstar": None}}
    v8, _ = fd.load_v8(tmp_path / "nothing", {}, with_v8=True, with_v9=True)
    assert list(v8) == list(fd.SAME_START_SETTINGS) and all(v8[k] == {"b60": None, "bstar": None} for k in v8)
    # one PREREG_v9 file alone puts PREREG_v9 in force and not PREREG_v8; the eight benchmark files alone the reverse (the fixture's "without" case)
    v8, inputs = fd.load_v8(None, {"santander_lgbm_n0_bstar": src / "santander_lgbm_n0_bstar_factorial.json"})
    assert list(inputs) == ["santander_lgbm_n0_bstar"] and list(v8) == ["santander_lgbm"] and v8["santander_lgbm"]["b60"] is None and v8["santander_lgbm"]["bstar"] is not None
    assert list(v9_cases["without"]["v8"]) == list(fd.V8_BENCHMARKS)
    cells = fd.collect_v8(v8)
    assert list(cells[fd.V8_KEY]) == ["santander_lgbm"] and fd.plans_in_force(cells) == [fd.PLAN_V9] and fd.same_start_keys(cells) == ["santander_lgbm"]
    assert fd.plans_in_force(fd.collect_v8(v9_cases["v9"]["v8"])) == [fd.PLAN_V8, fd.PLAN_V9]


def test_v9_table_2_row_and_the_supplement_rows(v9_cases):
    c = v9_cases["v9"]
    num, words, body = c["numeric"], c["words"], c["body"]
    # Table 2 (numeric): Santander LightGBM's two cells in the "W0 vs N0" group, MAP@7 mark / rare mark, "(k)" as for the others, no c2;
    # Santander XGBoost, bookmarks and Instacart's rows keep the en dash
    rows = {ln.split(" & ")[0]: ln[:-3].split(" & ") for ln in num.splitlines() if ln.endswith(r" \\") and not ln.startswith(" &")}
    assert rows["Santander LGBM"][10:12] == [r"$\approx$/$\approx$", r"$\diamond\!\uparrow$/$\approx$(4)"]
    for label in ("Santander XGB", "bookmarks", "Instacart", r"\quad W0 vs N0"):
        assert rows[label][10:12] == [r"\mbox{--}", r"\mbox{--}"], label
    assert rows["corel5k"][10:12] == [r"$\blacktriangledown$/$\blacktriangledown$", r"$\triangledown$/$\approx$"]  # the v8 cells as before
    assert "c2" not in rows["Santander LGBM"][10] + rows["Santander LGBM"][11] and c["record"]["category_table"]["layout"]["fits"]
    assert c["record"]["category_table"]["rows"]["santander_lgbm"]["w0_vs_n0"] == {"b60": {"marks": [r"\approx", r"\approx"], "moved": False, "draws": 5},
                                                                                     "bstar": {"marks": [r"\diamond\!\uparrow(4)", r"\approx(4)"], "moved": False, "draws": 4}}
    # the word-coded form
    assert r"Santander LightGBM & R1 / R1 & R1 / R1 & R3 / R3 & R3 / R3 & R3/R3 & R5$_{4}$/R3$_{4}$ & {\scriptsize N/N} & {\scriptsize N/N} \\" in words
    assert r"Santander XGBoost & R1 / R1 & R1 / R1 & R3 / R3 & R3 / R3 & \mbox{--} & \mbox{--} & {\scriptsize N/N} & \mbox{--} \\" in words
    # Supp. Table S-F: the group row names both plans; Santander LightGBM's two rows (its name split as the settings' rows split it) before
    # the benchmarks' N0 rows; W0's own cells as c/T; no c2 on them
    group = r"twin N0 (PREREG\_v8, v9)"
    assert fd.body_group_label(fd.collect_v8(c["v8"])) == group and r"\multicolumn{10}{@{}l}{" + group + r"} \\" in body and fd.V8_BODY_GROUP not in body
    tail = body[body.index(group):]
    assert re.search(r"^Santander & B60 & \\mbox\{--\} & \\mbox\{--\} & R3 [+$-]\S* & R3 [+$-]\S* & \\mbox\{--\} & 5/60 & 5/60 & \\mbox\{--\} \\\\$", tail, re.M)
    assert re.search(r"^LightGBM & B\$\^\{\*\}\$ & \\mbox\{--\} & \\mbox\{--\} & R5\$_\{4\}\$ \S+ & R3\$_\{4\}\$ \S+ & \\mbox\{--\} & \$\\infty\$/600 & \$\\infty\$/600 & \\mbox\{--\} \\\\$", tail, re.M)
    assert tail.index("Santander & B60") < tail.index("corel5k & B60") and tail.count(r" \\") == 11  # the group row, two Santander rows, eight benchmark rows
    # Table S-F, continued: the means of W0 and N0 at both Santander cells first
    means = (c["dir"] / fd.V8_MEANS_TABLE).read_text(encoding="utf-8")
    assert means.count(r" \\") == 12 and "Santander & B60 & 5/60 &" in means and r"LightGBM & B$^{*}$ & $\infty$/600 &" in means
    assert means.index("Santander & B60") < means.index("corel5k & B60") and "PREREG_v9 6 (g)" in means.split(r"\begingroup")[0]
    # the per-cell macros take the plan's stem
    m = c["macros"]
    for want in (r"\newcommand{\nFxSlgbmVnineNzeroBsixtyCap}{5}", r"\newcommand{\nFxSlgbmVnineNzeroBsixtyTrees}{60}", r"\newcommand{\nFxSlgbmVnineNzeroBstarCap}{\ensuremath{\infty}}",
                 r"\newcommand{\nFxSlgbmVnineNzeroBstarTrees}{600}", r"\newcommand{\nFxSlgbmVnineNzeroBstarMoved}{0}", r"\newcommand{\nFxSlgbmVnineNzeroBstarMapDraws}{4}",
                 r"\newcommand{\nFxSlgbmVnineNzeroBstarMapCategory}{R5}", r"\newcommand{\nFxBibtexVeightNzeroBstarCap}{2}"):
        assert want in m, want
    assert "SlgbmVeightNzero" not in m and "BibtexVnineNzero" not in m


def test_v9_sentences_clauses_and_counts(v9_cases, v8_cases):
    s, rec = v9_cases["v9"]["s"], v9_cases["v9"]["record"]
    # 6 (b): the B* pair, then the B60 pair; C45's predicate with "(n = k)" after it
    assert s["VnineNzeroBstar"] == ("With both arms started at the weighted arm's prior, on Santander LightGBM at the B$^{*}$ comparison cell the weighted arm led its twin "
                                   "in every draw, by at most the margin at the median (n = 4).")
    assert s["VnineNzeroRareBstar"] == ("On rare-tercile recall@7, with both arms started at the weighted arm's prior, on Santander LightGBM at the B$^{*}$ comparison cell "
                                       "the weighted arm stayed within the margin of its twin in every draw (n = 4).")
    assert s["VnineNzeroBsixty"] == "With both arms started at the weighted arm's prior, on Santander LightGBM at the B60 comparison cell the weighted arm stayed within the margin of its twin in every draw."
    assert s["VnineNzeroRareBsixty"] == ("On rare-tercile recall@7, with both arms started at the weighted arm's prior, on Santander LightGBM at the B60 comparison cell the "
                                        "weighted arm stayed within the margin of its twin in every draw.")
    assert rec["prereg_v9"]["sentences"] == {k: s[k] for k in ("VnineNzeroBstar", "VnineNzeroRareBstar", "VnineNzeroBsixty", "VnineNzeroRareBsixty", "KeepVerdictSameStart")}
    # 6 (c): Santander LightGBM's W0 is R3 against its own-tuned twin (as opened), so no same-start clause names it, and every other registered
    # sentence is the v8 case's (PREREG_v9 changes no sentence but adds its own)
    v8s = v8_cases["v8"]["s"]
    for k in ("InterpStart", "KeepVerdictSameStart", "KeepVerdict", "KeepVerdictShort", "InterpBudget", "InterpUtility", "AbstractMild", "IcNzero", "Thesis",
              "VeightNzeroBstar", "VeightNzeroRareBstar", "VeightNzeroBsixty", "VeightNzeroRareBsixty"):
        assert s[k] == v8s[k], k
    assert "on " + SL not in s["InterpStart"] and "on " + SL not in s["KeepVerdictSameStart"]
    # 6 (e): the counts by dataset, Santander once and with a twin (LightGBM only); Santander XGBoost and bookmarks move start and weight together;
    # enron's B60 cell has two draws, so the verb stays "is registered"
    counts = {"NSameStartSettings": "six", "NSettingsByDataset": "seven", "NoSameStartSettings": "Santander XGBoost and bookmarks", "SameStartVerb": "is registered"}
    assert rec["prereg_v9"]["counts"] == counts and rec["prereg_v8"]["counts"] == counts
    m = v9_cases["v9"]["macros"]
    assert r"\newcommand{\nFxNSameStartSettings}{six}" in m and r"\newcommand{\nFxNoSameStartSettings}{Santander XGBoost and bookmarks}" in m
    for v in s.values():
        fd.check_words(v)


def _v9_cells(ss: dict[tuple[str, str], tuple[str, int]] | None, keys: tuple[str, ...] = fd.SAME_START_SETTINGS, **kw) -> dict:
    """_v6_cells plus the same-start cells of every setting in `keys` (both plans in force by default): ss maps (setting key, tag) ->
    (code, n) for both utilities; every unlisted cell R3."""
    cells = _v6_cells(**kw)
    if ss is not None:
        cells[fd.V8_KEY] = {k: {tag: {("w0", fd.FIXED, fd.PRIMARY, m): _c(*ss.get((k, tag), ("R3", 5))) for m in fd.METRIC_KEYS} for tag in fd.V8_TAGS} for k in keys}
    return cells


def test_v9_clause_prints_whenever_the_categories_say_so_and_the_counts_in_every_state():
    """PREREG_v9 6 (c): the code is general. Were Santander LightGBM's W0 to lead its own-tuned twin at B* (it does not, by the opened
    categories), the start sentence and C63's abstract clause would name it with its same-start predicate at the B* cell, and the second
    start sentence would count it only when W0 against N0 is R2 there."""
    ic = {("instacart", "w0", "fixed", "map"): "R2", ("instacart", "w", "fixed", "map"): "R1"}
    spec = {**ic, ("santander_lgbm", "w0", "Bstar", "map"): "R2"}  # invented: not the opened outcome
    lead = "From its weighted prior the weight led its twin on {p}; "
    for code, pred in (("R2", f"it led {TW} in every draw"), ("R1", f"it trailed {TW} in every draw"), ("R3", f"it stayed within the margin of {TW} in every draw"),
                       ("R5-", f"it led {TW} in every draw, by at most the margin at the median"), ("incomplete", f"its comparison with {TW} was analysed in too few draws")):
        s = fd.sentences(_v9_cells({("santander_lgbm", "bstar"): (code, 5)}, spec=spec, ic_w=True, n0="R3"))
        sep = "; and" if "," in pred else ", and"  # predicate_statement's joining: semicolons when a predicate itself holds a comma (the R5 sign forms)
        want = lead.format(p=f"{SL} and Instacart") + f"on {SL} {pred}{sep} on Instacart it stayed within the margin of {TW} in every draw."
        if code == "R3":
            want = lead.format(p=f"{SL} and Instacart") + f"on {SL} and Instacart it stayed within the margin of {TW} in every draw."
        assert s["InterpStart"] == want + (" " + fd.INTERP_START_DEPENDS if code == "R2" else ""), code
    # "(n = k)" after the predicate; no " (at cap 2)" ever (W0's own cells)
    s = fd.sentences(_v9_cells({("santander_lgbm", "bstar"): ("R1", 4)}, spec=spec, ic_w=True, n0="R3"))
    assert s["InterpStart"] == lead.format(p=f"{SL} and Instacart") + f"on {SL} it trailed {TW} in every draw (n = 4), and on Instacart it stayed within the margin of {TW} in every draw."
    assert "at cap 2" not in s["InterpStart"]
    # C63's abstract clause when the rule keeps the weight on Santander LightGBM from the weighted prior (R2 on MAP@7, R3 on rare)
    s = fd.sentences(_v9_cells({("santander_lgbm", "bstar"): ("R5", 5)}, spec={**spec, ("santander_lgbm", "w0", "Bstar", "rare"): "R3", ("instacart", "w0", "fixed", "rare"): "R3"},
                               ic_w=True, n0="R2"))
    assert s["KeepVerdictSameStart"] == s["KeepVerdict"][:-1] + (f"; on {SL}, with both arms started there, the weight trailed or led {TW} depending on the draw, and on Instacart, "
                                                                 f"with both arms started there, the weight led {TW} in every draw.")
    assert f"keeps the weight on {SL} and Instacart" in s["KeepVerdict"]
    # with PREREG_v8 alone in force Santander takes no clause even when W0 leads there (no same-start twin on it)
    s = fd.sentences(_v9_cells({}, keys=fd.V8_BENCHMARKS, spec=spec, ic_w=True, n0="R3"))
    assert s["InterpStart"] == lead.format(p=f"{SL} and Instacart") + f"on Instacart it stayed within the margin of {TW} in every draw. " + fd.INTERP_START_DEPENDS
    # 6 (e) in every state: both plans complete -> "exists"; PREREG_v8 alone -> five, "Santander and bookmarks"; PREREG_v9 alone -> two datasets
    # (Santander and Instacart) with a twin, the benchmarks named among those without
    both = _v9_cells({}, spec=ic, ic_w=True, bookmarks=True, n0="R3")
    assert fd.same_start_counts(both, fd.layout_of_cells(both)) == {"NSameStartSettings": "six", "NSettingsByDataset": "seven", "NoSameStartSettings": "Santander XGBoost and bookmarks",
                                                                     "SameStartVerb": "exists"}
    pend = _v9_cells({("santander_lgbm", "b60"): ("incomplete", 0)}, spec=ic, ic_w=True, bookmarks=True, n0="R3")
    assert fd.same_start_counts(pend, fd.layout_of_cells(pend))["SameStartVerb"] == "is registered"
    v8only = _v9_cells({}, keys=fd.V8_BENCHMARKS, spec=ic, ic_w=True, bookmarks=True, n0="R3")
    assert fd.same_start_counts(v8only, fd.layout_of_cells(v8only)) == {"NSameStartSettings": "five", "NSettingsByDataset": "seven", "NoSameStartSettings": "Santander and bookmarks",
                                                                         "SameStartVerb": "exists"}
    v9only = _v9_cells({}, keys=fd.V9_SETTINGS, spec=ic, ic_w=True, bookmarks=True, n0="R3")
    assert fd.same_start_counts(v9only, fd.layout_of_cells(v9only)) == {"NSameStartSettings": "two", "NSettingsByDataset": "seven",
                                                                         "NoSameStartSettings": "Santander XGBoost, corel5k, bibtex, corel16k, enron and bookmarks", "SameStartVerb": "exists"}
    none = _v9_cells(None, spec=ic, ic_w=True, bookmarks=True)
    assert fd.same_start_counts(none, fd.layout_of_cells(none)) == {"NSameStartSettings": "none", "NSettingsByDataset": "seven",
                                                                     "NoSameStartSettings": "Santander, corel5k, bibtex, corel16k, enron, bookmarks and Instacart", "SameStartVerb": "is registered"}


def test_v9_pending_partial_and_without_states(v9_cases, v8_cases):
    p, s = v9_cases["pending"], v9_cases["pending"]["s"]
    assert p["v8"]["santander_lgbm"] == {"b60": None, "bstar": None} and all(p["v8"][k][tag] is not None for k in fd.V8_BENCHMARKS for tag in fd.V8_TAGS)
    assert p["record"]["prereg_v9"]["files"] == {n: "absent: pending, printed as incomplete" for n in V9_NAMES}
    assert all(v.startswith("incomplete") for v in p["record"]["prereg_v9"]["categories"]["santander_lgbm_n0_bstar"].values())
    # the tables: Santander LightGBM's cells "inc." (no c2), the rows "incomplete" at W0's own cells
    rows = {ln.split(" & ")[0]: ln[:-3].split(" & ") for ln in p["numeric"].splitlines() if ln.endswith(r" \\") and not ln.startswith(" &")}
    assert rows["Santander LGBM"][10:12] == ["inc.", "inc."] and rows["Santander XGB"][10:12] == [r"\mbox{--}", r"\mbox{--}"]
    assert r"Santander LightGBM & R1 / R1 & R1 / R1 & R3 / R3 & R3 / R3 & inc. & inc. &" in p["words"]
    tail = p["body"].split(r"twin N0 (PREREG\_v8, v9)")[1]
    assert r"Santander & B60 & \multicolumn{4}{c}{incomplete} & \mbox{--} & 5/60 & 5/60 & \mbox{--} \\" in tail
    assert r"LightGBM & B$^{*}$ & \multicolumn{4}{c}{incomplete} & \mbox{--} & $\infty$/600 & $\infty$/600 & \mbox{--} \\" in tail
    assert "Santander & B60 & 5/60 & incomplete &" in (p["dir"] / fd.V8_MEANS_TABLE).read_text(encoding="utf-8")
    # the sentences in their incomplete forms; the confound paragraph's counts and verb; no clause names Santander LightGBM
    assert s["VnineNzeroBstar"] == "With both arms started at the weighted arm's prior, on Santander LightGBM at the B$^{*}$ comparison cell the weighted arm was analysed in too few draws."
    assert s["VnineNzeroRareBsixty"] == ("On rare-tercile recall@7, with both arms started at the weighted arm's prior, on Santander LightGBM at the B60 comparison cell the weighted "
                                        "arm was analysed in too few draws.")
    assert p["record"]["prereg_v9"]["counts"] == {"NSameStartSettings": "six", "NSettingsByDataset": "seven", "NoSameStartSettings": "Santander XGBoost and bookmarks", "SameStartVerb": "is registered"}
    assert s["InterpStart"] == v8_cases["v8"]["s"]["InterpStart"] and s["KeepVerdictSameStart"] == v8_cases["v8"]["s"]["KeepVerdictSameStart"]
    # partial: the B* file present, the B60 comparison pending
    q = v9_cases["v9_partial"]
    assert sorted(k for k in q["record"]["inputs"] if k in V9_NAMES) == ["santander_lgbm_n0_bstar"]
    assert q["s"]["VnineNzeroBstar"] == v9_cases["v9"]["s"]["VnineNzeroBstar"] and q["s"]["VnineNzeroBsixty"].endswith("at the B60 comparison cell the weighted arm was analysed in too few draws.")
    # without the flag and without its files PREREG_v9 is not in force: the v8 outputs exactly
    w = v9_cases["without"]
    assert "prereg_v9" not in w["record"] and not any(k.startswith("Vnine") for k in w["s"]) and r"\newcommand{\nFxVnine" not in w["macros"] and r"\newcommand{\nFxSlgbmVnine" not in w["macros"]
    rows = {ln.split(" & ")[0]: ln[:-3].split(" & ") for ln in w["numeric"].splitlines() if ln.endswith(r" \\") and not ln.startswith(" &")}
    assert rows["Santander LGBM"][10:12] == [r"\mbox{--}", r"\mbox{--}"] and fd.V8_BODY_GROUP in w["body"] and "Santander & B60" not in w["body"].split(fd.V8_BODY_GROUP)[1]
    assert w["record"]["prereg_v8"]["counts"] == {"NSameStartSettings": "five", "NSettingsByDataset": "seven", "NoSameStartSettings": "Santander and bookmarks", "SameStartVerb": "is registered"}
    assert w["s"] == v8_cases["v8"]["s"]


def test_v9_clause_does_not_print_on_the_opened_inputs(tmp_path):
    """PREREG_v9 0 (ii) and 6 (c): by the opened categories (Santander LightGBM's W0 within the margin of its own-tuned twin at B*; the twin
    kept from the weighted prior) no same-start clause names Santander LightGBM, whatever its N0 shows. Checked on the opened folder of
    C60 / C65 when it is at hand (FX_OPEN_DIR), with PREREG_v9 in force (its files pending or, once opened, present)."""
    if not (OPEN_DIR / "santander_lgbm_factorial.json").is_file():
        pytest.skip(f"the opened folder {OPEN_DIR} is not at hand")
    files = {"instacart_w": OPEN_DIR / "instacart_w_factorial.json"} if (OPEN_DIR / "instacart_w_factorial.json").is_file() else {}
    loaded, rec_in = fd.load_results(OPEN_DIR, files)
    v6, v6_in = fd.load_v6(OPEN_DIR, files)
    v8, v8_in = fd.load_v8(OPEN_DIR, files, with_v9=True)
    assert "santander_lgbm" in v8
    rec = fd.render(loaded, rec_in | v6_in | v8_in, tmp_path, figures=False, v6=v6, v8=v8)
    s = rec["sentences"]
    assert rec["categories"]["santander_lgbm"]["w0/Bstar/own/map"].startswith("R3") and rec["keep_verdict"]["verdicts"]["santander_lgbm"]["w0"] == "twin"
    # the same-start clauses: the start sentence's first sentence after its "; on" (PREREG_v6 6 (c), v8 6 (c), v9 6 (c)) and C63's clause after the
    # keep-weight sentence; the keep-weight sentence itself may name Santander LightGBM among the settings where the twin is kept
    start_clause = s["InterpStart"].split(". ")[0].partition("; on ")[2]
    keep_clause = s["KeepVerdictSameStart"][len(s["KeepVerdict"]) - 1:]
    assert SL not in start_clause and SL not in keep_clause and f"on {SL} it" not in s["InterpStart"] and f"on {SL}, with both arms" not in s["KeepVerdictSameStart"]
    counts = rec["prereg_v9"]["counts"]
    assert (counts["NSameStartSettings"], counts["NSettingsByDataset"], counts["NoSameStartSettings"]) == ("six", "seven", "Santander XGBoost and bookmarks")
    assert set(rec["prereg_v9"]["sentences"]) == {"VnineNzeroBstar", "VnineNzeroRareBstar", "VnineNzeroBsixty", "VnineNzeroRareBsixty", "KeepVerdictSameStart"}


V9_DOC = V8_DOC.replace(r"\nFxInterpStart{}", r"\nFxInterpStart{} \nFxVnineNzeroBstar{} \nFxVnineNzeroRareBstar{} \nFxVnineNzeroBsixty{} \nFxVnineNzeroRareBsixty{}")


@pytest.mark.parametrize("case", ["v9", "pending"])
def test_v9_tables_and_macros_compile_within_the_text_width(v9_cases, case, tmp_path):
    exe = find_pdflatex()
    if exe is None:
        pytest.skip("pdflatex not found")
    d = tmp_path / case
    shutil.copytree(v9_cases[case]["dir"], d, ignore=shutil.ignore_patterns("inputs"))
    (d / "doc.tex").write_text(V9_DOC, encoding="utf-8", newline="\n")
    run = subprocess.run([exe, "-interaction=nonstopmode", "-halt-on-error", "doc.tex"], cwd=d, capture_output=True, text=True, timeout=300)
    assert run.returncode == 0, run.stdout[-3000:]
    widths = {k: float(v) for k, v in re.findall(r"FXWIDTH (\w+)=([\d.]+)pt", run.stdout)}
    lay = v9_cases[case]["record"]["category_table"]["layout"]
    print(case, {k: f"{v:.1f} pt" for k, v in widths.items()}, "layout", lay["size"], lay["tabcolsep_pt"], lay["estimated_width_pt"])
    assert all(widths[k] <= widths["textwidth"] for k in ("numeric", "categories", "means")), widths
    assert widths["body"] <= 506.0, widths
    assert lay["fits"] and abs(widths["numeric"] - lay["estimated_width_pt"]) <= 6.0, (widths["numeric"], lay)
    assert "Overfull" not in run.stdout
