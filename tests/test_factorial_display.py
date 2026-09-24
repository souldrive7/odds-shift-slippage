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


@pytest.fixture(scope="module")
def templates(tmp_path_factory):
    return fd.mock_templates(tmp_path_factory.mktemp("fxd_templates"))


@pytest.fixture(scope="module")
def cases(templates, tmp_path_factory):
    work = tmp_path_factory.mktemp("fxd_cases")
    out = {}
    for case in ("clean", "mixed", "w0_leads", "incomplete"):
        results = fd.mock_results(case, work, templates)
        fd.write_inputs(results, work / case / "inputs")
        loaded, inputs = fd.load_results(work / case / "inputs", {})
        rec = fd.render(loaded, inputs, work / case, figures=False)
        out[case] = {"dir": work / case, "results": loaded, "record": rec, "s": rec["sentences"]}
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


# (b) a mixed outcome: W0 R2 on two settings, R3 on the others, W R1 ------------------------------------------------


def test_mixed_outcome_sentences(cases):
    s = cases["mixed"]["s"]
    assert s["SlgbmWzeroBstarOwnMapSentence"] == "the weighted arm led in every draw"
    assert s["SxgbWzeroBstarOwnMapSentence"] == "the two stayed within the margin in every draw"
    assert s["SlgbmWBsixtyOwnMapSentence"] == "the twin led in every draw"
    assert s["IcWzeroFixedOwnMapSentence"] == "the two stayed within the margin in every draw"
    assert s["SlgbmWzeroBstarOwnRareSentence"] == "the direction depended on the draw"
    assert s["AcrossWBsixtyOwnMap"] == EVERY and s["AcrossWBstarOwnMap"] == EVERY
    both = "the weighted arm led in every draw on Santander LightGBM and corel5k; the two stayed within the margin in every draw on Santander XGBoost, bibtex, corel16k and enron"
    assert s["AcrossWzeroBstarOwnMap"] == both and s["AcrossWzeroBsixtyOwnMap"] == both
    assert s["AcrossWzeroBstarOwnRare"] == (
        "the direction depended on the draw on Santander LightGBM and corel5k; the two stayed within the margin in every draw on Santander XGBoost, bibtex, corel16k and enron"
    )
    assert s[C] == (
        "From the default start with a fixed 60-tree budget the weighted arm trailed its twin in every draw in every setting; "
        "with its cap and budget chosen on validation it trailed its twin in every draw in every setting. "
        "Started at its weighted prior it led its twin in every draw on Santander LightGBM and corel5k, "
        "and stayed within the margin of its twin in every draw on Santander XGBoost, bibtex, corel16k and enron."
    )
    assert s[C + "WzeroBstar"] + "." == s[C].split(". ", 1)[1]
    assert s[C + "Ic"] == "On Instacart, started at its weighted prior, uncapped, with 60 trees, the weighted arm stayed within the margin of its twin in every draw."
    assert s["OverrideWzero"] == "On Santander LightGBM and corel5k the weighted arm led its twin when started at its weighted prior."
    assert s["OverrideWzeroSettings"] == "Santander LightGBM and corel5k"
    assert s[C + "RareWzeroBstar"] == (
        "Started at its weighted prior it trailed or led its twin depending on the draw on Santander LightGBM and corel5k, "
        "and stayed within the margin of its twin in every draw on Santander XGBoost, bibtex, corel16k and enron"
    )
    assert s["OverrideRareWzero"] == ""


def test_w0_leads_outcome_sentences_and_override(cases):
    s = cases["w0_leads"]["s"]
    five = "Santander LightGBM, Santander XGBoost, corel5k, bibtex and corel16k"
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
        "On Santander LightGBM, Santander XGBoost, corel5k, bibtex, corel16k and Instacart the weighted arm led its twin when started at its weighted prior."
    )
    assert s["OverrideRareWzero"] == f"On {five} the weighted arm led its twin when started at its weighted prior."


# (c) incomplete settings and fewer draws ---------------------------------------------------------------------------


def test_incomplete_settings_and_fewer_draws(cases):
    c = cases["incomplete"]
    s = c["s"]
    four = "Santander LightGBM, Santander XGBoost, corel5k and bibtex (n = 4)"
    # bibtex: four draws; corel16k: two draws (incomplete); enron: no file (incomplete)
    assert s["BibtexWBsixtyOwnMapSentence"] == "the twin led in every draw (n = 4)"
    assert s["CorelsixteenkWBsixtyOwnMapSentence"] == "too few draws were analysed"
    assert s["EnronWBsixtyOwnMapSentence"] == "too few draws were analysed"
    assert s["IcWzeroFixedOwnMapSentence"] == "the twin led in every draw (n = 3)"
    tail = "; too few draws were analysed on corel16k and enron"
    assert s["AcrossWBsixtyOwnMap"] == f"the twin led in every draw on {four}{tail}"
    # bibtex is R4 (n = 4) at W, B*: the R1/R4 words are one clause, but not "in every setting"
    assert s["AcrossWBstarOwnMap"] == f"the twin led in every draw on {four}{tail}"
    assert s["AcrossWzeroBstarOwnMap"] == (
        "the twin led in every draw on Santander LightGBM, Santander XGBoost and bibtex (n = 4); "
        "the two stayed within the margin in every draw on corel5k" + tail
    )
    assert s[C] == (
        f"From the default start with a fixed 60-tree budget the weighted arm trailed its twin in every draw on {four}, "
        "and was analysed in too few draws on corel16k and enron; "
        f"with its cap and budget chosen on validation it trailed its twin in every draw on {four}, "
        "and was analysed in too few draws on corel16k and enron. "
        "Started at its weighted prior it trailed its twin in every draw on Santander LightGBM, Santander XGBoost and bibtex (n = 4), "
        "stayed within the margin of its twin in every draw on corel5k, and was analysed in too few draws on corel16k and enron."
    )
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
    cat = (c["dir"] / "tab_factorial_categories_body.tex").read_text(encoding="utf-8")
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
    for case in ("mixed", "incomplete"):
        c = cases[case]
        cells = fd.collect(c["results"])
        for stem, metrics in (("fig_factorial_ecir", ("map", "rare")), ("fig_factorial_map_ecir", ("map",))):
            w, h = fd.draw_figure(cells, tmp_path / case, stem, metrics)
            assert abs(w - 12.2) < 0.05 and h <= (6.0 if len(metrics) == 2 else 3.3), (case, stem, w, h)
            assert (tmp_path / case / f"{stem}.pdf").stat().st_size > 5000 and (tmp_path / case / f"{stem}.png").is_file()


def find_pdflatex() -> str | None:
    cands = [os.environ.get("PDFLATEX"), shutil.which("pdflatex"), str(Path.home() / "AppData/Local/Programs/MiKTeX/miktex/bin/x64/pdflatex.exe")]
    return next((c for c in cands if c and Path(c).is_file()), None)


DOC = r"""\documentclass{llncs}
\usepackage[T1]{fontenc}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{amsmath}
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


@pytest.mark.parametrize("case", ["mixed", "incomplete"])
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
