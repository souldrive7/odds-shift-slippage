"""Tests of scripts/make_keep_facts_macros.py (deviation C118): the macros of the facts about the two keeps and of the first-tree
counts' denominators are a display of stored values, the committed keep_facts_numbers.tex is what the script writes from the shipped
analysis files, and the main text prints Instacart's calibrated levels from one protocol."""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "make_keep_facts_macros.py"
FACTORIAL = ROOT / "artifacts" / "results" / "factorial"
CANONICAL = ROOT / "artifacts" / "results" / "canonical"
FIGURES = ROOT / "publications" / "shared" / "figures"
if not SCRIPT.is_file():
    pytest.skip("scripts/make_keep_facts_macros.py is not part of this tree", allow_module_level=True)
_spec = importlib.util.spec_from_file_location("make_keep_facts_macros", SCRIPT)
kf = importlib.util.module_from_spec(_spec)
sys.modules["make_keep_facts_macros"] = kf
_spec.loader.exec_module(kf)

needs_inputs = pytest.mark.skipif(not (FACTORIAL / kf.FIRST_TREE).is_file() or not (FIGURES / kf.TEX).is_file(),
                                  reason="the analysis files or the committed macro file are absent")


@needs_inputs
def test_regenerated_files_equal_the_committed_ones(tmp_path):
    assert kf.main(["--in", str(FACTORIAL), "--figures", str(FIGURES), "--out", str(tmp_path)]) == 0
    for name in (kf.TEX, kf.SIDECAR):
        assert (tmp_path / name).read_bytes() == (FIGURES / name).read_bytes(), name


@needs_inputs
def test_values_are_the_stored_ones_and_agree_with_the_printed_macros():
    macros = dict(re.findall(r"\\newcommand\{\\(nKf\w+)\}\{([^}]*)\}", (FIGURES / kf.TEX).read_text(encoding="utf-8")))
    side = json.loads((FIGURES / kf.SIDECAR).read_text(encoding="utf-8"))
    assert side["macros"] == macros
    f = side["facts"]
    # the control: N0 ahead of W0 in every draw at cap 2 (R4), the median the macro factorial_numbers.tex prints
    ctl = f["bibtex_control"]["values"]
    assert len(ctl) == 5 and min(ctl) > 0 and macros["nKfBibtexCtlMedian"] == f"{sorted(ctl)[2]:.4f}"
    assert (macros["nKfBibtexCtlMin"], macros["nKfBibtexCtlMax"]) == (f"{min(ctl):.4f}", f"{max(ctl):.4f}")
    # the extension: the tuned N0 ahead of W0 in every draw, inside the margin at the median (R5), W0 ahead beyond it on both halves
    ext = f["bibtex_extension"]["values"]
    assert len(ext) == 5 and min(ext) > 0 and sorted(ext)[2] < 0.005 and macros["nKfBibtexExtMedian"] == f"{sorted(ext)[2]:.4f}"
    halves = f["bibtex_halves"]["values"]
    assert len(halves) == 2 and max(halves) < -0.005
    assert [macros["nKfBibtexHalfOne"], macros["nKfBibtexHalfTwo"]] == [f"{-h:.4f}" for h in halves]
    assert all(v < 0 for v in f["bibtex_nzero_vs_n"]["values"])
    assert f["bibtex_calsel"]["keep"] == "twin" and all(c.startswith("R5") for c in f["bibtex_calsel"]["categories"])
    # the first-tree counts: fitted = labels with a positive in the full fit rows; the counts crossed_numbers.tex prints use that denominator
    xc = dict(re.findall(r"\\newcommand\{\\(nXc\w+)\}\{([^}]*)\}", (FIGURES / "crossed_numbers.tex").read_text(encoding="utf-8")))
    for setting, (_, xtag, tag) in kf.FIRST_TREE_SETTINGS.items():
        r = f["first_tree"]["settings"][setting]
        assert r["n_fitted"] == r["n_labels"] - r["n_untrained"] == int(macros[f"nKf{tag}Fitted"])
        assert xc[f"nXc{xtag}FirstTreeConstBstar"] == f"{r['n_first_tree_constant']} of {r['n_fitted']}"
    assert (macros["nKfCorelfiveLabels"], macros["nKfCorelfiveUntrained"], macros["nKfBookmarksUntrained"]) == ("374", "11", "0")


def test_a_changed_category_is_refused(tmp_path):
    """A stored category that no longer matches the paper's words stops the script (no macro file is written)."""
    if not (FACTORIAL / kf.FIRST_TREE).is_file():
        pytest.skip("the analysis files are absent")
    fx = tmp_path / "factorial"
    for sub in ("", "crossed", "halves", "calsel", "first_tree"):
        (fx / sub).mkdir(parents=True, exist_ok=True)
    for rel in ("mulan_bibtex_n0_bstar_factorial.json", "crossed/mulan_bibtex_v11_n0twin.json", "crossed/mulan_bibtex_v11_n0_vs_n.json",
                "halves/mulan_bibtex_v13_halves_bstar_w0_vs_n0.json", "calsel/calsel_mulan_bibtex.json", "first_tree/first_tree_counts.json"):
        (fx / rel).write_bytes((FACTORIAL / rel).read_bytes())
    doc = json.loads((fx / "crossed" / "mulan_bibtex_v11_n0twin.json").read_text(encoding="utf-8"))
    doc["summaries"]["Bstar"]["w0"]["own"]["map_at_k"]["decision"]["category"] = "R4 directional twin advantage"
    (fx / "crossed" / "mulan_bibtex_v11_n0twin.json").write_text(json.dumps(doc), encoding="utf-8")
    with pytest.raises(SystemExit):
        kf.main(["--in", str(fx), "--figures", str(FIGURES), "--out", str(tmp_path / "out")])
    assert not (tmp_path / "out" / kf.TEX).exists()


def test_instacart_levels_in_section_6_come_from_one_protocol():
    """Section 3.1 (Section 6 until deviation C124) prints the calibrated Instacart levels of the twin and of W0 without a cap and at
    c = 5; all four macros are the deployment-protocol values of the two start-control files (never the test-split ones), and W0's
    two values print as one. The test keeps its name; since C124 the sentence names W0 'the weight from the weighted prior'; since C125 it is
    two sentences."""
    numbers = FIGURES / "numbers.tex"
    files = [CANONICAL / "instacart_start_control.json", CANONICAL / "instacart_start_control_c5.json"]
    if not numbers.is_file() or not all(p.is_file() for p in files):
        pytest.skip("numbers.tex or the start-control files are absent")
    macros = dict(re.findall(r"\\newcommand\{\\(nStart\w+)\}\{([^}]*)\}", numbers.read_text(encoding="utf-8")))
    for path, block, tag in ((files[0], "lgbm_uncapped", "Unc"), (files[1], "lgbm_c5", "Five")):
        cmp_ = json.loads(path.read_text(encoding="utf-8"))["start_control_full"][block]["N_minus_W0"]
        dep, split = cmp_["deployment"]["arms"], cmp_["test_split"]["arms"]
        assert macros[f"nStartTwinCal{tag}Ic"] == f"{dep['N_cal']['map7']:.3f}" and macros[f"nStartWzeroCal{tag}Ic"] == f"{dep['W_cal']['map7']:.3f}"
        assert f"{split['N_cal']['map7']:.3f}" != macros[f"nStartTwinCal{tag}Ic"]  # the two protocols differ; the sentence uses the deployment one
    assert macros["nStartWzeroCalUncIc"] == macros["nStartWzeroCalFiveIc"]  # "W0 ... at both"
    main_tex = ROOT / "publications" / "ecir" / "main.tex"
    if main_tex.is_file():
        tex = main_tex.read_text(encoding="utf-8")
        keeps = tex[tex.index(r"\subsection{After the Results: The Two Keeps Revisited}"):tex.index(r"\subsection{Robustness}")]
        assert (r"In single full-data runs under the deployment protocol, not registered, the twin scores \nStartTwinCalUncIc{} $\mapseven$ without a cap, "
                r"its registered cell, and \nStartTwinCalFiveIc{} at $c=\nIScapSelected$, the earlier stage's cap for the default-start weight. The weight "
                r"from the weighted prior scores \nStartWzeroCalUncIc{} at both.") in keeps  # C125 (5): two sentences, the same content
        # the four levels print once each in the main text, all in this sentence (no test-split level beside them)
        for m in ("nStartTwinCalUncIc", "nStartTwinCalFiveIc", "nStartWzeroCalUncIc"):
            assert len(re.findall(r"\\" + m + r"(?![A-Za-z])", re.sub(r"(?<!\\)%[^\n]*", "", tex[tex.index(r"\begin{document}"):]))) == 1, m
