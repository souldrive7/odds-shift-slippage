"""Tests of scripts/make_default_cost_macros.py (deviation C106): the default-start MAP@7 lead macros are a display of the
stored medians and categories, equal to the macros factorial_numbers.tex already prints, and the committed
default_cost_numbers.tex is what the script writes from the shipped analysis files."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "make_default_cost_macros.py"
FACTORIAL = ROOT / "artifacts" / "results" / "factorial"
FIGURES = ROOT / "publications" / "shared" / "figures"
if not SCRIPT.is_file():
    pytest.skip("scripts/make_default_cost_macros.py is not part of this tree", allow_module_level=True)
_spec = importlib.util.spec_from_file_location("make_default_cost_macros", SCRIPT)
dc = importlib.util.module_from_spec(_spec)
sys.modules["make_default_cost_macros"] = dc
_spec.loader.exec_module(dc)

STEMS = [s for _, s, _ in dc.TUNED] + [dc.INSTACART[1]]


def _inputs_present() -> bool:
    return all((FACTORIAL / f"{s}_factorial.json").is_file() for s in STEMS) and (FIGURES / "factorial_numbers.tex").is_file()


@pytest.mark.skipif(not _inputs_present(), reason="the factorial analysis files or factorial_numbers.tex are absent")
def test_regenerated_file_equals_the_committed_one(tmp_path):
    assert dc.main(["--in", str(FACTORIAL), "--figures", str(FIGURES), "--out", str(tmp_path)]) == 0
    new = (tmp_path / dc.TEX).read_text(encoding="utf-8")
    assert new == (FIGURES / dc.TEX).read_text(encoding="utf-8")
    side = json.loads((tmp_path / dc.SIDECAR).read_text(encoding="utf-8"))
    assert len(side["rows"]) == 8 and side["macros"]["nFxDefaultMapLeadNSettings"] == "eight"
    # the range is the min and max of the printed medians, the count the R1 categories (no new quantity)
    printed = dc.printed_macros(FIGURES)
    meds = [float(printed[r["printed_macro"]]) for r in side["rows"]]
    assert side["macros"]["nFxDefaultMapLeadMin"] == f"{min(meds):.4f}" and side["macros"]["nFxDefaultMapLeadMax"] == f"{max(meds):.4f}"
    assert dc.NUM[sum(r["category"].startswith("R1") for r in side["rows"])] == side["macros"]["nFxDefaultMapLeadNRone"]
    # C110 (1): the tuned settings alone and Instacart's fixed cell, from the same printed medians
    tuned = [r for r in side["rows"] if r["tag"] != dc.INSTACART[0]]
    tmeds = [float(printed[r["printed_macro"]]) for r in tuned]
    assert len(tuned) == 7 and side["macros"]["nFxDefaultMapLeadTunedMin"] == f"{min(tmeds):.4f}" and side["macros"]["nFxDefaultMapLeadTunedMax"] == f"{max(tmeds):.4f}"
    assert side["macros"]["nFxDefaultMapLeadTunedNRone"] == dc.NUM[sum(r["category"].startswith("R1") for r in tuned)]
    assert side["macros"]["nFxDefaultMapLeadIc"] == f"{float(printed['nFxIcWFixedOwnMapMedian']):.4f}"


def _fixture(tmp_path: Path, medians: dict[str, float], printed_override: dict[str, str] | None = None) -> tuple[Path, Path]:
    fx, fig = tmp_path / "factorial", tmp_path / "figures"
    fx.mkdir(); fig.mkdir()
    lines = []
    for tag, stem, _ in dc.TUNED:
        m = medians[stem]
        doc = {"summaries": {"Bstar": {"w": {"own": {"map_at_k": {"median": m, "decision": {"category": "R1 stable twin advantage" if m > 0.012 else "R5 unresolved"}}}}}}}
        (fx / f"{stem}_factorial.json").write_text(json.dumps(doc), encoding="utf-8")
        lines.append(rf"\newcommand{{\nFx{tag}WBstarOwnMapMedian}}{{{m:+.4f}}}")
    m = medians[dc.INSTACART[1]]
    doc = {"summaries": {"fixed": {"w": {"own": {"map_at_k": {"median": m, "decision": {"category": "R1 stable twin advantage"}}}}}}}
    (fx / f"{dc.INSTACART[1]}_factorial.json").write_text(json.dumps(doc), encoding="utf-8")
    lines.append(rf"\newcommand{{\nFxIcWFixedOwnMapMedian}}{{{m:+.4f}}}")
    text = "\n".join(lines) + "\n"
    for k, v in (printed_override or {}).items():
        text = text.replace(rf"\newcommand{{\{k}}}{{", rf"\newcommand{{\{k}}}{{{v}}}%{{")
    (fig / "factorial_numbers.tex").write_text(text, encoding="utf-8")
    return fx, fig


MEDIANS = {"santander_lgbm": 0.0234, "santander_xgb": 0.0186, "mulan_corel5k": 0.0223, "mulan_bibtex": 0.0116, "mulan_corel16k": 0.0102,
           "mulan_enron": 0.0120, "mulan_bookmarks": 0.0163, "instacart_w": 0.0315}


def test_fixture_range_and_count(tmp_path):
    fx, fig = _fixture(tmp_path, MEDIANS)
    assert dc.main(["--in", str(fx), "--figures", str(fig)]) == 0
    tex = (fig / dc.TEX).read_text(encoding="utf-8")
    assert r"\newcommand{\nFxDefaultMapLeadMin}{0.0102}" in tex and r"\newcommand{\nFxDefaultMapLeadMax}{0.0315}" in tex
    assert r"\newcommand{\nFxDefaultMapLeadNRone}{five}" in tex and r"\newcommand{\nFxDefaultMapLeadNSettings}{eight}" in tex
    assert r"\newcommand{\nFxDefaultMapLeadTunedMin}{0.0102}" in tex and r"\newcommand{\nFxDefaultMapLeadTunedMax}{0.0234}" in tex  # C110 (1)
    assert r"\newcommand{\nFxDefaultMapLeadTunedNRone}{four}" in tex and r"\newcommand{\nFxDefaultMapLeadIc}{0.0315}" in tex


def test_a_median_that_differs_from_its_printed_macro_fails(tmp_path):
    fx, fig = _fixture(tmp_path, MEDIANS, printed_override={"nFxBibtexWBstarOwnMapMedian": "+0.0117"})
    with pytest.raises(SystemExit, match="differs from the printed"):
        dc.main(["--in", str(fx), "--figures", str(fig)])
    assert not (fig / dc.TEX).exists()


def test_a_twin_behind_at_the_median_fails(tmp_path):
    fx, fig = _fixture(tmp_path, {**MEDIANS, "mulan_enron": -0.0010})
    with pytest.raises(SystemExit, match="trailed at the median"):
        dc.main(["--in", str(fx), "--figures", str(fig)])
