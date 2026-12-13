"""scripts/make_crossed_display.py (PREREG_v11) on synthetic analysis files only: the keep rule with N0 as the twin,
incomplete settings, the Instacart sentence and the fixed-cell difference of differences."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("make_crossed_display", ROOT / "scripts" / "make_crossed_display.py")
xd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(xd)


def test_mock_display_applies_the_registered_keep_rule(tmp_path: Path) -> None:
    r = xd.mock(tmp_path)
    keep = {k: r["settings"][k]["keep_vs_n0"] for k, _, _ in xd.SETTINGS}
    # mock categories at B* (MAP, rare): R3/R5 twin, R2/R3 kept, R1/R3 twin, R5/R3 twin, R3/R1 twin
    assert keep == {"santander_lgbm": "twin", "santander_xgb": "twin", "mulan_corel5k": "kept", "mulan_bibtex": "twin", "mulan_corel16k": "twin",
                    "mulan_enron": "twin", "mulan_bookmarks": "twin"}
    assert r["instacart"]["keep"] == "twin" and r["instacart"]["w0_vs_n"]["map"]["code"] == "R1"
    did = r["fixed_cell"]["did"]["h0"]["map"]
    assert abs(did - (-0.002 - (-0.015))) < 1e-12  # (W0 - N0) - (W - N), weighted-role minus twin
    tex = (tmp_path / "out" / "crossed_numbers.tex").read_text(encoding="utf-8")
    assert r"\newcommand{\nXcCorelfiveKeep}{kept}" in tex and r"\nXcSettingsKept}{one}" in tex
    data = json.loads((tmp_path / "out" / "crossed_display.json").read_text(encoding="utf-8"))
    assert "the rule kept the weight over it on corel5k and kept it on Santander LightGBM, Santander XGBoost, bibtex, corel16k, enron and bookmarks." in data["sentences"]["Keep"]
    assert data["sentences"]["Limit"] == ("an extension planned after the results tunes that twin like every other arm on seven settings, where the rule kept "
                                          "the weight on corel5k only, and caps Instacart's twin at 5, where the rule keeps the twin")
    assert data["sentences"]["ConclusionNzero"].endswith("the rule kept the weight on corel5k only")
    assert data["sentences"]["ConclusionIc"] == " With both arms capped at 5 (planned after the results), the rule keeps the twin on Instacart."


def test_missing_files_print_incomplete(tmp_path: Path) -> None:
    r = xd.build(tmp_path, tmp_path / "out")  # no analysis file at all
    assert all(not r["settings"][k]["complete"] and r["settings"][k]["keep_vs_n0"] == "undecided" for k, _, _ in xd.SETTINGS)
    assert r["instacart"]["keep"] == "undecided"
    tex = (tmp_path / "out" / "crossed_numbers.tex").read_text(encoding="utf-8")
    assert r"\newcommand{\nXcConclusionNzeroSentence}{}" in tex and r"\newcommand{\nXcConclusionIcSentence}{}" in tex
    assert r"\nXcSettingsDone}{none}" in (tmp_path / "out" / "crossed_numbers.tex").read_text(encoding="utf-8")
