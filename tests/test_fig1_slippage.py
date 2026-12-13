"""Fig. 1 design C (publications/shared/make_fig1_slippage.py): the figure builds from the released files and the
values sidecar is arithmetic on the stored fields.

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
SCRIPT = ROOT / "publications" / "shared" / "make_fig1_slippage.py"
RES = ROOT / "artifacts" / "results" / "canonical"
pytestmark = pytest.mark.skipif(not (RES / "capsel_extra.json").exists(), reason="released result files not present")


def _run(tmp_path: Path, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), "--out-dir", str(tmp_path), *extra], capture_output=True,
                          text=True)


def _load(name: str) -> dict:
    return json.loads((RES / name).read_text(encoding="utf-8"))


def test_lgbm_figure_and_values(tmp_path):
    r = _run(tmp_path)
    assert r.returncode == 0, r.stderr
    assert (tmp_path / "fig1_slippage_ecir.pdf").exists() and (tmp_path / "fig1_slippage_ecir.png").exists()
    v = json.loads((tmp_path / "fig1_slippage_values.json").read_text(encoding="utf-8"))

    lad = _load("santander_ladder.json")["S_lgbm_spw"]
    blk = _load("capsel_extra.json")["start_control_full"]["lgbm_c2_released_pair"]
    sweep = _load("santander_capsweep.json")["models"]["S_weighted_mds2"]
    lnw = lad["prior_match_shift_label_free"]["ln_w"]
    rW, rW0 = blk["realized_share"]["W"]["ratio_per_label"], blk["realized_share"]["W0"]["ratio_per_label"]

    cfg = v["configuration"]
    assert cfg["cap"] == _load("cap_select_validation.json")["learners"]["santander"]["selected_cap"]
    assert cfg["T"] == sweep["T"] and cfg["eta"] == sweep["eta"]
    assert cfg["reach_2TetaC"] == pytest.approx(2 * sweep["T"] * sweep["eta"] * sweep["cap"])
    assert cfg["n_labels"] == len(lnw) == 24

    rare, common = v["panel_a"]["rarest_label"], v["panel_a"]["commonest_label"]
    assert rare["index"] == lnw.index(max(lnw)) and common["index"] == lnw.index(min(lnw))
    for lab in (rare, common):
        j = lab["index"]
        assert lab["realized_shift_W_nat"] == pytest.approx(rW[j] * lnw[j])
        assert lab["realized_shift_W0_nat"] == pytest.approx(rW0[j] * lnw[j])
        assert lab["slippage_W_nat"] == pytest.approx(lnw[j] - rW[j] * lnw[j])
    assert rare["beyond_reach"] and not common["beyond_reach"]
    assert v["panel_a"]["n_labels_beyond_reach"] == sum(x > cfg["reach_2TetaC"] for x in lnw)
    assert len(v["panel_a"]["per_label"]) == 24
    for row, x, a, b in zip(v["panel_a"]["per_label"], lnw, rW, rW0):
        assert row["ln_w"] == x and row["realized_shift_W_nat"] == pytest.approx(a * x)
        assert row["realized_shift_W0_nat"] == pytest.approx(b * x)

    unc = _load("capsel_extra.json")["start_control_full"]["lgbm_uncapped_released_pair"]
    assert v["panel_b"]["overall_pct_at_1_W"] == pytest.approx(100 * lad["saturation"]["frac_exact_1"])
    assert v["panel_b"]["overall_pct_at_1_W0"] == 0.0
    assert v["panel_b"]["n_labels_no_readable_shift_W"] == sum(
        x is None for x in unc["realized_share"]["W"]["ratio_per_label"])

    rows = {(r["arm"], r["configuration"]): r for r in v["panel_c"]}
    dc, du = blk["decomposition"]["all"], unc["decomposition"]["all"]
    assert rows[("W", "cap")]["twin_minus_arm"] == pytest.approx(dc["N_raw"] - dc["inversion_W"])
    assert rows[("W0", "cap")]["twin_minus_arm"] == pytest.approx(dc["N_raw"] - dc["inversion_W0"])
    assert rows[("W", "no cap")]["twin_minus_arm"] == pytest.approx(du["N_raw"] - du["inversion_W"])
    assert rows[("W0", "no cap")]["twin_minus_arm"] == pytest.approx(du["N_raw"] - du["inversion_W0"])
    for r in v["panel_c"]:
        assert ("twin ahead by" in r["words"]) == (r["twin_minus_arm"] >= 0)

    cv = v["caption_values"]
    assert cv["nFigOneRarestLnw"] == f"{max(lnw):.1f}" and cv["nFigOneReach"] == f"{cfg['reach_2TetaC']:g}"
    assert cv["nFigOneLabelsBeyondReach"] == str(v["panel_a"]["n_labels_beyond_reach"])


def test_xgb_mirror(tmp_path):
    r = _run(tmp_path, "--learner", "xgb")
    assert r.returncode == 0, r.stderr
    assert (tmp_path / "fig1_slippage_xgb_ecir.pdf").exists()
    v = json.loads((tmp_path / "fig1_slippage_xgb_values.json").read_text(encoding="utf-8"))
    blk = _load("capsel_extra.json")["start_control_full"]["xgb_c2"]
    lnw = _load("santander_xgb_ladder.json")["S_xgb_spw"]["prior_match_shift_label_free"]["ln_w"]
    j = v["panel_a"]["rarest_label"]["index"]
    assert j == lnw.index(max(lnw))
    assert v["panel_a"]["rarest_label"]["realized_shift_W_nat"] == pytest.approx(
        blk["realized_share"]["W"]["ratio_per_label"][j] * lnw[j])
    assert v["_meta"]["learner"] == "xgb"
