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
