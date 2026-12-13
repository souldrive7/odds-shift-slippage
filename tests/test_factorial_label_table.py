"""Tests of scripts/make_label_diagnostic_table.py (the table and macros of the registered descriptive diagnostic C64) on
the synthetic outputs of code/factorial_label_diagnostic.py only.

The arrays come from code/factorial_analysis.py's synthetic generators ('null': the weighted arm is the twin's logits
plus ln w_j exactly, w0 plus a further 0.5) and are analysed by its analyse(); the diagnostic runs on them as in
tests/test_factorial_label_diagnostic.py; no real array, analysis output or result file is read.
"""

from __future__ import annotations

import copy
import importlib.util
import json
import re
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import factorial_analysis as fa  # noqa: E402
import factorial_label_diagnostic as fld  # noqa: E402

_spec = importlib.util.spec_from_file_location("make_label_diagnostic_table", ROOT / "scripts" / "make_label_diagnostic_table.py")
mlt = importlib.util.module_from_spec(_spec)
sys.modules["make_label_diagnostic_table"] = mlt
_spec.loader.exec_module(mlt)

CKPT = [60, 120, 180, 240, 300]
SMALL = {"n_va": 120, "n_te": 160, "L": 8, "with_customer_ids": False}
SENTENCE = re.compile(
    r"^Label by label, score-level slippage \\nLabDiagVerdict\{\} the recall@7 difference \(Spearman \$\\rho\$ over settings from "
    r"\$\\nLabDiagBstarRhoMin\$ to \$\\nLabDiagBstarRhoMax\$, \\Supp\{S-[A-Z]\}\); the step-budget guarantee of "
    r"\\cref\{thm:correction\}~\(b\) held in \\nLabDiagGuarMet\{\} of \\nLabDiagGuarChecked\{\} label-cells\.$")


def prior_of(root: Path) -> Path:
    return root / "fx_n_cinf_full" / "run_meta.json"


@pytest.fixture(scope="module")
def null_diag(tmp_path_factory):
    root = tmp_path_factory.mktemp("c64") / "null"
    ids = fa.write_synthetic(root, "null", CKPT, **SMALL)
    res = fa.analyse_synthetic(root, ids, CKPT)
    ana = root.parent / "null_factorial.json"
    fa.atomic_write_json(ana, res)
    out = tmp_path_factory.mktemp("c64_out") / "null_label.json"
    fld.main(["--analysis", str(ana), "--arrays", str(root), "--prior-meta", str(prior_of(root)), "--out", str(out)])
    return json.loads(out.read_text(encoding="utf-8")), out


def _as_setting(diag: dict, setting: str, arms: dict[str, str] | None = None) -> dict:
    """The synthetic output relabelled as a real setting name (the macro tags need one); arms renamed when asked."""
    d = copy.deepcopy(diag)
    old = d["_meta"]["setting"]
    body = d.pop(old)
    if arms:
        body = {arms.get(a, a): v for a, v in body.items()}
    d["_meta"]["setting"] = setting
    d[setting] = body
    return d


def _macros(text: str) -> dict[str, str]:
    return dict(re.findall(r"\\newcommand\{\\([A-Za-z]+)\}\{((?:[^{}]|\{[^{}]*\})*)\}", text))


# (a) the table ---------------------------------------------------------------------------------------------------


def test_table_prints_the_label_and_one_row_per_setting_arm_budget(null_diag, tmp_path):
    diag, _ = null_diag
    d = _as_setting(diag, "mulan_enron")
    text = mlt.render_table([d])
    assert text.startswith("% registered descriptive diagnostic (C64); enters no rule")
    body = text.split(r"\midrule")[1].split(r"\bottomrule")[0].strip().splitlines()
    assert len(body) == 4 and all(ln.endswith(r" \\") and ln.count(" & ") == 10 for ln in body)
    assert [ln.split(" & ")[:3] for ln in body] == [["enron", "W", "B60"], ["enron", "W", "B$^{*}$"], ["enron", "W0", "B60"], ["enron", "W0", "B$^{*}$"]]
    # every number comes from the JSON: the W0 / B* row against row_values
    v = mlt.row_values(d["mulan_enron"]["w0"]["Bstar"])
    blocks = list(d["mulan_enron"]["w0"]["Bstar"].values())
    rhos = [b["all_labels"]["spearman_slippage_vs_delta_recall"] for b in blocks if b["all_labels"]["spearman_slippage_vs_delta_recall"] is not None]
    assert v["n_draws"] == 5 and v["labels"] == float(np.median([b["all_labels"]["n_labels"] for b in blocks]))
    assert v["guar_met"] == sum(b["all_labels"]["guarantee"]["n_met"] for b in blocks) == v["guar_checked"] > 0
    cells = body[3].split(" & ")
    assert cells[3] == mlt._bound(blocks[0]["cell"]["two_T_eta_c"]) and cells[4] == mlt._count(v["labels"])
    if rhos:
        assert v["rho"] == float(np.median(rhos)) and cells[5] == f"{mlt._num(v['rho'], 2)} [{mlt._num(min(rhos), 2)}, {mlt._num(max(rhos), 2)}]"
    else:
        assert cells[5] == "--"
    assert cells[9] == f"{v['guar_met']}/{v['guar_checked']}"
    assert mlt._num(-0.004, 2) == "0.00" and mlt._num(-0.006, 2) == "-0.01" and mlt._num(None, 2) == "--"
    assert mlt._count(3.0) == "3" and mlt._count(3.5) == "3.5" and mlt._bound(12.0) == "12" and mlt._bound(8.4) == "8.4" and mlt._bound(None) == "--"
    # the command line writes the same table; a JSON without the label is refused
    tab, mac = tmp_path / "tab.tex", tmp_path / "mac.tex"
    p = tmp_path / "enron_label.json"
    p.write_text(json.dumps(d), encoding="utf-8")
    mlt.main(["--in", str(p), "--out-table", str(tab), "--out-macros", str(mac)])
    assert tab.read_text(encoding="utf-8") == text and mac.read_text(encoding="utf-8") == mlt.render_macros([d])
    with pytest.raises(SystemExit, match="refused"):
        mlt.render_table([{"_meta": {"label": "something else"}}])


# (b) the macros and the Discussion sentence ----------------------------------------------------------------------


def _plant(d: dict, setting: str, values: dict[str, list[float | None]], budget: str = "Bstar") -> None:
    """rho(s, d recall) per draw planted into one arm's budget (the null scenario leaves the recall difference constant, so
    the diagnostic records no correlation there and the verdict logic needs values)."""
    for arm, vals in values.items():
        for (draw, b), val in zip(d[setting][arm][budget].items(), vals):
            b["all_labels"]["spearman_slippage_vs_delta_recall"] = val


def test_macros_carry_every_row_and_the_sentence_in_its_fixed_form(null_diag):
    diag, _ = null_diag
    d = _as_setting(diag, "mulan_bibtex")
    _plant(d, "mulan_bibtex", {"w": [0.1, 0.2, 0.3, 0.4, 0.5], "w0": [-0.1, -0.2, -0.3, -0.4, -0.5]})
    m = _macros(mlt.render_macros([d]))
    for arm in ("W", "Wzero"):
        for budget in ("Bsixty", "Bstar"):
            for name in ("Labels", "Bound", "Rho", "RhoMin", "RhoMax", "RhoExp", "RhoExpMin", "RhoExpMax", "BindsN", "BindsDRec",
                         "FreeN", "FreeDRec", "GuarMet", "GuarChecked", "RareN", "RareRho"):
                assert f"nLabDiagBibtex{arm}{budget}{name}" in m, (arm, budget, name)
    v = mlt.row_values(d["mulan_bibtex"]["w"]["B60"])
    assert m["nLabDiagBibtexWBsixtyGuarMet"] == str(v["guar_met"]) and m["nLabDiagBibtexWBsixtyLabels"] == mlt._count(v["labels"])
    assert m["nLabDiagNSettings"] == "1" and m["nLabDiagSettings"] == "bibtex" and m["nLabDiagTable"] == mlt.SUPP_TABLE
    s = mlt.summary([d])
    assert m["nLabDiagBstarNArms"] == str(s["n_arms"]) and m["nLabDiagGuarMet"] == str(s["guar_met"]) and m["nLabDiagGuarChecked"] == str(s["guar_checked"])
    assert s["guar_met"] == sum(b["all_labels"]["guarantee"]["n_met"] for arm in d["mulan_bibtex"].values() for bud in arm.values() for b in bud.values())
    assert m["nLabDiagVerdict"] == s["verdict"] in ("tracked", "did not track")
    assert SENTENCE.match(m["nFxLabelDiagSentence"]), m["nFxLabelDiagSentence"]
    assert f"\\Supp{{{mlt.SUPP_TABLE}}}" in m["nFxLabelDiagSentence"]


def test_verdict_follows_the_registered_threshold_over_setting_arm_pairs(null_diag):
    """One value per (setting, arm) at B* (a fixed cell counts as B*); 'tracked' iff the median is at most -0.3."""
    diag, _ = null_diag
    d = _as_setting(diag, "mulan_corel5k")
    setting = "mulan_corel5k"

    def plant(dd: dict, values: dict[str, list[float]], budget: str = "Bstar") -> None:
        _plant(dd, setting, values, budget)

    tracked = copy.deepcopy(d)
    plant(tracked, {"w": [-0.5, -0.4, -0.3, -0.9, -0.1], "w0": [-0.3, -0.3, -0.3, 0.2, -0.8]})  # medians -0.4 and -0.3
    s = mlt.summary([tracked])
    assert [(a, round(v, 6)) for _, a, v in s["per_arm"]] == [("w", -0.4), ("w0", -0.3)] and s["n_arms"] == 2
    assert s["median"] == pytest.approx(-0.35) and s["min"] == pytest.approx(-0.4) and s["max"] == pytest.approx(-0.3) and s["verdict"] == "tracked"
    plant(tracked, {"w": [-0.3, -0.2, -0.3, -0.9, -0.1]})  # medians -0.3 and -0.3: at the threshold, "tracked" (at most -0.3)
    s = mlt.summary([tracked])
    assert s["median"] == pytest.approx(-0.3) and s["verdict"] == "tracked"
    not_tracked = copy.deepcopy(d)
    plant(not_tracked, {"w": [-0.29, -0.2, -0.29, -0.9, -0.1], "w0": [-0.3, -0.3, -0.3, 0.2, -0.8]})  # medians -0.29 and -0.3
    s = mlt.summary([not_tracked])
    assert s["median"] == pytest.approx(-0.295) and s["verdict"] == "did not track"
    plant(not_tracked, {"w": [0.1, 0.2, 0.3, 0.4, 0.5]})  # medians 0.3 and -0.3 -> median 0.0
    s = mlt.summary([not_tracked])
    assert s["median"] == pytest.approx(0.0) and s["verdict"] == "did not track"
    m = _macros(mlt.render_macros([not_tracked]))
    assert m["nLabDiagVerdict"] == "did not track" and m["nLabDiagBstarRhoMedian"] == "0.00" and m["nLabDiagBstarRhoMin"] == "-0.30" and m["nLabDiagBstarRhoMax"] == "0.30"
    # B60 values do not enter the verdict; the guarantee totals count every budget
    plant(not_tracked, {"w": [-0.9] * 5, "w0": [-0.9] * 5}, budget="B60")
    assert mlt.summary([not_tracked])["median"] == pytest.approx(0.0)
    # a fixed cell counts as B*, and two settings' arms pool into one median
    fixed = _as_setting(diag, "instacart", arms={"w0": "w0"})
    fixed_body = {"w0": {"fixed": fixed["instacart"]["w0"]["Bstar"]}}
    fixed["instacart"] = fixed_body
    fixed["_meta"]["arms"], fixed["_meta"]["budgets"] = ["w0"], ["fixed"]
    _plant(fixed, "instacart", {"w0": [-0.8] * 5}, budget="fixed")
    s = mlt.summary([not_tracked, fixed])
    assert [a for _, a, _ in s["per_arm"]] == ["w", "w0", "w0"] and s["median"] == pytest.approx(-0.3) and s["verdict"] == "tracked"
    assert s["guar_met"] == mlt.summary([not_tracked])["guar_met"] + mlt.summary([fixed])["guar_met"]
    m = _macros(mlt.render_macros([not_tracked, fixed]))
    assert "nLabDiagIcWzeroFixedRho" in m and m["nLabDiagBstarNArms"] == "3"


def test_arms_without_a_correlation_are_left_out_of_the_median(null_diag):
    diag, _ = null_diag
    d = _as_setting(diag, "mulan_enron")
    _plant(d, "mulan_enron", {"w": [None] * 5, "w0": [-0.2, None, -0.6, None, None]})  # a draw without a correlation is skipped in the median
    s = mlt.summary([d])
    assert s["n_arms"] == 1 and [a for _, a, _ in s["per_arm"]] == ["w", "w0"] and s["per_arm"][0][2] is None and s["per_arm"][1][2] == pytest.approx(-0.4)
    _plant(d, "mulan_enron", {"w0": [None] * 5})
    s = mlt.summary([d])
    assert s["n_arms"] == 0 and s["verdict"] is None
    m = _macros(mlt.render_macros([d]))
    assert m["nLabDiagVerdict"] == "--" and m["nFxLabelDiagSentence"] == ""  # no sentence without a value
