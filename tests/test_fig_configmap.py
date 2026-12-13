"""The configuration map (publications/shared/make_fig_configmap.py): its released markers and its extra-marker hook.

Every run writes into pytest's tmp_path, never into publications/shared/figures.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("matplotlib")
ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "publications" / "shared" / "make_fig_configmap.py"
pytestmark = pytest.mark.skipif(not (ROOT / "artifacts" / "results" / "canonical" / "capsel_extra.json").exists(),
                                reason="released result files not present")


def _run(tmp_path: Path, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), "--out-dir", str(tmp_path), *extra], capture_output=True, text=True)


def _extra(tmp_path: Path, **over) -> Path:
    marker = {"setting": "santander_lgbm", "arm": "W0", "start": "weighted_prior", "cap": 1.0, "T": 120, "eta": 0.05,
              "y_median": 0.88, "spread_quantiles": [25, 75], "spread": [0.80, 0.93],
              "source_file": "synthetic/factorial.json", "source_key": "arms.w0"}
    marker.update(over)
    f = tmp_path / "extra.json"
    f.write_text(json.dumps({"markers": [marker]}), encoding="utf-8")
    return f


def test_released_markers(tmp_path):
    r = _run(tmp_path)
    assert r.returncode == 0, r.stderr
    side = json.loads((tmp_path / "fig_configmap_ecir.json").read_text(encoding="utf-8"))
    m = side["markers"]
    assert {x["setting"] for x in m} == {"santander_lgbm", "santander_xgb", "instacart_lgbm"}  # no MLP
    assert (side["printed"]["n_filled"], side["printed"]["n_open"]) == (15, 6)
    assert all(x["origin"] == "released" and x["spread_quantiles"] == [25, 75] for x in m)
    keys = [(x["setting"], x["start"], x["cap"]) for x in m]
    assert len(keys) == len(set(keys))  # one marker per configuration
    assert (tmp_path / "fig_configmap_ecir.pdf").stat().st_size > 0


def test_extra_marker_is_added(tmp_path):
    r = _run(tmp_path, "--extra-markers", str(_extra(tmp_path)))
    assert r.returncode == 0, r.stderr
    m = json.loads((tmp_path / "fig_configmap_ecir.json").read_text(encoding="utf-8"))["markers"]
    ex = [x for x in m if x["origin"].startswith("extra")]
    assert len(ex) == 1 and ex[0]["x"] == pytest.approx(120 * 0.05 * 1.0 / ex[0]["median_ln_w"])


@pytest.mark.parametrize("over", [{"setting": "santander_mlp"}, {"spread_quantiles": [10, 90]}, {"x": 0.5},
                                  {"start": "zero"}])
def test_extra_marker_is_rejected(tmp_path, over):
    r = _run(tmp_path, "--extra-markers", str(_extra(tmp_path, **over)))
    assert r.returncode != 0 and "AssertionError" in r.stderr


# --plain: candidate B9's layout, written as fig_configmap_plain.* (its asserts run inside the script: macros, layout)
@pytest.fixture(scope="module")
def both_layouts(tmp_path_factory):
    out = tmp_path_factory.mktemp("configmap")
    for extra in ((), ("--plain",)):
        r = _run(out, *extra)
        assert r.returncode == 0, r.stderr
    load = lambda stem: json.loads((out / f"{stem}.json").read_text(encoding="utf-8"))  # noqa: E731
    return out, load("fig_configmap_ecir"), load("fig_configmap_plain")


def test_plain_writes_its_own_files(tmp_path):
    r = _run(tmp_path, "--plain")
    assert r.returncode == 0, r.stderr
    assert sorted(p.name for p in tmp_path.iterdir()) == ["fig_configmap_plain.json", "fig_configmap_plain.pdf", "fig_configmap_plain.png"]


def test_plain_draws_the_same_values(both_layouts):
    _, default, plain = both_layouts
    key = lambda x: (x["setting"], x["start"], x["cap"])  # noqa: E731
    d, p = {key(x): x for x in default["markers"]}, {key(x): x for x in plain["markers"]}
    assert d.keys() == p.keys()
    for k, x in p.items():  # the same inputs, no number changed
        for f in ("y_median", "spread", "T", "eta", "median_ln_w", "source_file", "source_key"):
            assert x[f] == d[k][f], (k, f)
        assert x["x_budget"] == d[k]["x"]


def test_plain_censors_the_uncapped_default_start(both_layouts):
    _, _, plain = both_layouts
    m = plain["markers"]
    hidden = {(x["setting"], x["arm"]) for x in m if not x["drawn"]}
    assert hidden == {("santander_lgbm", "W"), ("santander_xgb", "W"), ("instacart_lgbm", "W")}
    assert all(x["cap"] is None and x["start"] == "default" and x["saturation_frac_exact_1"] > 0 and x["x_drawn"] is None
               for x in m if not x["drawn"])
    assert all(x["saturation_frac_exact_1"] == 0.0 for x in m if x["drawn"])  # every drawn ranker stores no score at 1.0
    assert plain["printed"]["n_drawn"] == 18 and len(plain["not_drawn"]) == 3
    checks = plain["macro_checks"]
    for name in ("nSsatOne", "nIStieCellsExactOne", "nXSsatOne"):  # asserted in the script against numbers.tex
        assert checks[name]["printed"] == checks[name]["macro"]


def test_plain_layout(both_layouts):
    out, _, plain = both_layouts
    pr = plain["printed"]
    assert pr["figure_cm"] == [12.19, 2.9] and min(pr["layout"]["fonts_pt"]) >= 6.5
    assert pr["x_ticks"][1:] == ["0.7", "1", "2", "5"] and pr["y_range"] == [-0.05, 1.2]
    for x in plain["markers"]:
        if not x["drawn"]:
            continue
        st = plain["settings"][x["setting"]]
        assert x["panel"] == st["panel"]
        if x["cap"] is None:
            assert x["x_drawn"] == st["x_no_cap"]
        else:
            assert x["x_drawn"] == pytest.approx(x["cap"] * st["dodge"])
            if x["start"] == "default":  # Theorem 1(b) for the median label
                assert x["y_median"] <= st["ceiling_slope"] * x["cap"]
        assert -0.05 <= x["spread"][0] <= x["y_median"] <= x["spread"][1] <= 1.2
    assert all(g["clear_of_marks_and_lines_pt"] > 0 for t, g in pr["layout"].items() if t.startswith(("shape key", "note", "full")))
    assert (out / "fig_configmap_plain.pdf").stat().st_size > 0


def test_plain_rejects_extra_markers(tmp_path):
    r = _run(tmp_path, "--plain", "--extra-markers", str(_extra(tmp_path)))
    assert r.returncode != 0 and "not accepted" in r.stderr
