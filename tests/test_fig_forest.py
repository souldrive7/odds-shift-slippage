"""Tests of scripts/make_fig_forest.py (deviation C68): the main text's Figure 1, the registered audit draw by draw. Since revision B9
(deviation C124) the main text prints the plain mode (--plain, fig_forest_plain.pdf): the same per-draw values as the default
figure, grey draws with blue only where the rule keeps the weight, "kept" and "cap 2" tags, B9's names in the column heads. The
tests read the drawn figure itself (its axes, lines and texts), so a value, a tag or a colour that left the stored files fails
here. Every run writes into pytest's tmp_path, never into publications/shared/figures.
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("matplotlib")
ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "make_fig_forest.py"
INPUTS = ROOT / "artifacts" / "results" / "factorial"
if not SCRIPT.is_file():
    pytest.skip("scripts/make_fig_forest.py is not part of this tree", allow_module_level=True)
pytestmark = pytest.mark.skipif(not (INPUTS / "santander_lgbm_factorial.json").is_file() or not (INPUTS / "instacart_n0_factorial.json").is_file(),
                                reason="the factorial's analysis files are absent")


def _module():
    spec = importlib.util.spec_from_file_location("make_fig_forest_t", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _drawn(mod, draw, data, out: Path, *args):
    """Run one of the script's draw functions and keep the figure it would close."""
    kept = []
    close = mod.plt.close
    mod.plt.close = kept.append
    try:
        with mod.plt.rc_context():  # the draw functions set rcParams; keep them out of the other tests of this process
            draw(data, out, *args)
    finally:
        mod.plt.close = close
    return kept[0]


def _dots(ax) -> dict[float, list[float]]:
    """The per-draw dots of one panel, by row position (marker lines only; the median bars and the rules have no marker)."""
    out: dict[float, list[float]] = {}
    for ln in ax.lines:
        if ln.get_marker() == "o":
            ys = set(ln.get_ydata())
            assert len(ys) == 1
            out[ys.pop()] = sorted(float(x) for x in ln.get_xdata())
    return out


@pytest.fixture(scope="module")
def figures(tmp_path_factory):
    mod = _module()
    data = mod.collect(INPUTS)
    out = tmp_path_factory.mktemp("forest")
    plain = _drawn(mod, mod.draw_plain, data, out)
    default = _drawn(mod, mod.draw, data, out, "fig_forest_ecir", mod.TITLES)
    return mod, data, plain, default


def test_plain_draws_the_registered_values_of_every_cell(figures):
    mod, data, plain, default = figures
    ypos = [7.5, 6.5, 5.5, 4.5, 3.5, 2.5, 1.5, 0.0]  # draw_plain's rows: a half-row gap above the untuned Instacart cell
    assert len(plain.axes) == 6 and len(default.axes) == 6
    n = 0
    for mi in range(2):
        for ci in range(3):
            pdots, ddots = _dots(plain.axes[mi * 3 + ci]), _dots(default.axes[mi * 3 + ci])
            for si, (key, _label) in enumerate(mod.SETTINGS):
                v = data[(mi, ci, key)]
                if not v:
                    assert ypos[si] not in pdots and (len(mod.SETTINGS) - 1 - si) not in ddots
                    continue
                assert len(v) == 5, (mi, ci, key)  # the five registered draws
                assert pdots[ypos[si]] == sorted(v) == ddots[len(mod.SETTINGS) - 1 - si], (mi, ci, key)  # the same values as the default figure
                n += 1
            # one median bar per drawn cell, at the median of the five draws
            bars = sorted(float(ln.get_xdata()[0]) for ln in plain.axes[mi * 3 + ci].lines if ln.get_marker() in ("None", "", None)
                          and len(ln.get_xdata()) == 2 and ln.get_xdata()[0] == ln.get_xdata()[1] and ln.get_linewidth() == 1.2)
            assert bars == sorted(mod.median(data[(mi, ci, k)]) for k, _l in mod.SETTINGS if data[(mi, ci, k)]), (mi, ci)
    assert n == 44  # the 44 comparison cells of the default figure and of Table 2's words


def test_plain_colours_and_tags_follow_the_stored_categories(figures):
    mod, data, plain, _default = figures
    ypos = [7.5, 6.5, 5.5, 4.5, 3.5, 2.5, 1.5, 0.0]
    assert data["kept"] == {"mulan_bibtex", "instacart"}  # the registered keep rule on the stored categories (C49)
    moved = {k for k in mod.SAME_START_CELLS if mod.v8_moved(k, "bstar")}
    assert moved == {"mulan_bibtex", "mulan_corel16k", "mulan_enron"}  # Table 2's caption: both models at cap 2 on these settings
    for mi in range(2):
        for ci in range(3):
            ax = plain.axes[mi * 3 + ci]
            blue = {ln.get_ydata()[0] for ln in ax.lines if ln.get_marker() == "o" and ln.get_markerfacecolor() == mod.BLUE}
            want = {ypos[si] for si, (k, _l) in enumerate(mod.SETTINGS) if ci == 1 and k in data["kept"]}
            assert blue == want, (mi, ci)  # blue only for the weight the rule keeps
            tags = {t.get_text(): set() for t in ax.texts}
            for t in ax.texts:
                tags[t.get_text()].add(t.get_position()[1])
            assert tags.get("kept", set()) == want, (mi, ci)
            assert tags.get("cap 2", set()) == ({ypos[si] for si, (k, _l) in enumerate(mod.SETTINGS) if k in moved} if ci == 2 else set()), (mi, ci)
            none = {ypos[si] for si, (k, _l) in enumerate(mod.SETTINGS) if not data[(mi, ci, k)]}
            assert tags.get("none registered", set()) == none, (mi, ci)
    assert {k for (mi, ci, k), v in ((key, val) for key, val in data.items() if key != "kept") if not v} == {"santander_xgb", "mulan_bookmarks"}


def test_plain_heads_use_the_names_of_the_main_text(figures):
    _mod, _data, plain, _default = figures
    titles = [ax.get_title() for ax in plain.axes[:3]]
    assert titles == ["default start\nW vs twin N", "weighted prior\nW0 vs twin N", "start-matched control\nW0 vs N0, outside the rule"]
    assert [ax.get_title() for ax in plain.axes[3:]] == ["", "", ""]
    labels = [ax.get_xlabel() for ax in plain.axes]
    assert labels[1] == "MAP@7: unweighted − weighted (grey band: margin ±0.005)"
    assert labels[4] == "rare-tercile recall@7: unweighted − weighted (grey band: margin ±0.02)"
    assert [t.get_text() for t in plain.axes[0].get_yticklabels()] == [lab for _k, lab in _mod.SETTINGS]


def test_plain_cli_writes_its_own_files_and_is_deterministic(tmp_path):
    for out in (tmp_path / "a", tmp_path / "b"):
        r = subprocess.run([sys.executable, str(SCRIPT), "--in", str(INPUTS), "--out", str(out), "--plain"], cwd=ROOT,
                           capture_output=True, text=True, encoding="utf-8")
        assert r.returncode == 0, r.stdout + r.stderr
        assert sorted(p.name for p in out.iterdir()) == ["fig_forest_plain.pdf", "fig_forest_plain.png"]
        assert "44 comparison cells drawn" in r.stdout and "(12.19 x 7.37 cm)" in r.stdout
    assert (tmp_path / "a" / "fig_forest_plain.pdf").read_bytes() == (tmp_path / "b" / "fig_forest_plain.pdf").read_bytes()
