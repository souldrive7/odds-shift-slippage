"""Tests of scripts/make_margin_summary_macros.py (deviation C110): the keep-or-drop reading of the registered margin grid
(C55 (7), Supp. Table S-M) is a display of the stored category codes, and the committed margin_summary_numbers.tex is what the
script writes from the shipped analysis file. The script stops when the sentences it supports would be false."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "make_margin_summary_macros.py"
INPUT = ROOT / "artifacts" / "results" / "factorial" / "margin_sensitivity" / "margin_sensitivity.json"
FIGURES = ROOT / "publications" / "shared" / "figures"
if not SCRIPT.is_file():
    pytest.skip("scripts/make_margin_summary_macros.py is not part of this tree", allow_module_level=True)
_spec = importlib.util.spec_from_file_location("make_margin_summary_macros", SCRIPT)
ms = importlib.util.module_from_spec(_spec)
sys.modules["make_margin_summary_macros"] = ms
_spec.loader.exec_module(ms)

needs_input = pytest.mark.skipif(not INPUT.is_file(), reason="margin_sensitivity.json is absent")


@needs_input
def test_regenerated_files_equal_the_committed_ones(tmp_path):
    assert ms.main(["--in", str(INPUT), "--out", str(tmp_path)]) == 0
    assert (tmp_path / ms.TEX).read_text(encoding="utf-8") == (FIGURES / ms.TEX).read_text(encoding="utf-8")
    assert (tmp_path / ms.SIDECAR).read_text(encoding="utf-8") == (FIGURES / ms.SIDECAR).read_text(encoding="utf-8")
    side = json.loads((tmp_path / ms.SIDECAR).read_text(encoding="utf-8"))
    assert side["n_comparisons"] == 26 and side["flip_setting"] == "mulan_bibtex" and side["flip_arm"] == "W0" and side["flip_rare_margins"] == ["0.04"]
    assert r"\newcommand{\nMsFlipSetting}{bibtex}" in (tmp_path / ms.TEX).read_text(encoding="utf-8")
    assert [tuple(k) for k in side["full_weight_every_draw_favours_weight"]] == [("instacart", "W0"), ("mulan_bibtex", "W0")]


def _mutated(tmp_path: Path, change) -> Path:
    d = json.loads(INPUT.read_text(encoding="utf-8"))
    change(d)
    p = tmp_path / "margin_sensitivity.json"
    p.write_text(json.dumps(d), encoding="utf-8")
    return p


def _row(d: dict, setting: str, arm: str) -> dict:
    return next(r for r in d["factorial"] if r["setting"] == setting and r["arm_name"] == arm and r["comparison"] == "own"
                and r["budget_name"] in ("B*", "fixed cell"))


@needs_input
def test_a_second_comparison_that_changes_verdict_fails(tmp_path):
    def change(d):  # Santander XGBoost W0 becomes R2 on MAP@7 at the halved margin: a second verdict change
        _row(d, "santander_xgb", "W0")["metrics"]["map"]["codes"]["0.0025"] = "R2"
        _row(d, "santander_xgb", "W0")["metrics"]["rare"]["codes"]["0.01"] = "R3"
    with pytest.raises(SystemExit, match="comparisons change verdict"):
        ms.main(["--in", str(_mutated(tmp_path, change)), "--out", str(tmp_path / "out")])
    assert not (tmp_path / "out" / ms.TEX).exists()


@needs_input
def test_a_dropped_full_weight_comparison_with_every_draw_favouring_the_weight_fails(tmp_path):
    def change(d):  # enron W at B*: every rare-tercile draw below zero, codes unchanged (R5)
        m = _row(d, "mulan_enron", "W")["metrics"]["rare"]
        m["points"] = [-abs(p) - 0.001 for p in m["points"]]
    with pytest.raises(SystemExit, match="every draw favouring the weight"):
        ms.main(["--in", str(_mutated(tmp_path, change)), "--out", str(tmp_path / "out")])


@needs_input
def test_the_registered_keeps_must_be_reproduced(tmp_path):
    def change(d):
        _row(d, "instacart", "W0")["metrics"]["rare"]["codes"]["0.02"] = "R5"
    with pytest.raises(SystemExit, match="differ from the registered keeps"):
        ms.main(["--in", str(_mutated(tmp_path, change)), "--out", str(tmp_path / "out")])
