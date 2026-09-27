"""Tests of code/factorial_label_diagnostic.py (the registered descriptive diagnostic C65) on synthetic arrays only.

The arrays come from code/factorial_analysis.py's synthetic generators ('null': the weighted arm is the twin's logits
plus ln w_j exactly, w0 plus a further 0.5) and are analysed by its analyse(); no real array or result is read.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import factorial_analysis as fa  # noqa: E402
import factorial_label_diagnostic as fld  # noqa: E402

CKPT = [60, 120, 180, 240, 300]
SMALL = {"n_va": 120, "n_te": 160, "L": 8, "with_customer_ids": False}


def prior_of(root: Path) -> Path:
    return root / "fx_n_cinf_full" / "run_meta.json"


def write_analysis(root: Path, res: dict, name: str) -> Path:
    p = root.parent / f"{name}_factorial.json"
    fa.atomic_write_json(p, res)
    return p


@pytest.fixture(scope="module")
def null(tmp_path_factory):
    root = tmp_path_factory.mktemp("c65") / "null"
    ids = fa.write_synthetic(root, "null", CKPT, **SMALL)
    res = fa.analyse_synthetic(root, ids, CKPT)
    return root, write_analysis(root, res, "null")


@pytest.fixture(scope="module")
def null_diag(null, tmp_path_factory):
    root, ana = null
    out = tmp_path_factory.mktemp("c65_out") / "null_label.json"
    fld.main(["--analysis", str(ana), "--arrays", str(root), "--prior-meta", str(prior_of(root)), "--out", str(out)])
    return json.loads(out.read_text(encoding="utf-8")), out


def test_null_layout_has_share_one_slippage_zero_and_the_guarantee_met(null_diag):
    res, _ = null_diag
    setting = res["_meta"]["setting"]
    for arm in ("w", "w0"):
        for budget in ("B60", "Bstar"):
            for draw, b in res[setting][arm][budget].items():
                a = b["all_labels"]
                assert a["n_labels"] >= 3, (arm, budget, draw)
                if arm == "w":  # the twin's logits plus ln w_j exactly: share 1, slippage 0
                    assert abs(a["median_share"] - 1.0) < 5e-3 and abs(a["median_slippage_nat"]) < 5e-2, a
                else:  # w0: plus a further 0.5, so slippage ln w_j (1 - share_j) = -0.5 per label
                    assert abs(a["median_slippage_nat"] + 0.5) < 5e-2, a
                # the guarantee: |realized shift - start offset| <= 2 T eta c holds by construction (0.5 <= 2 T eta c)
                g = a["guarantee"]
                assert g["n_met"] == g["n_checked"], (arm, budget, draw, g)
                assert b["cell"]["trees"] in CKPT and b["cell"]["start"] == ("default" if arm == "w" else "weighted_prior")


def test_per_label_hits_reproduce_the_registered_rare_tercile_recall(null_diag):
    res, _ = null_diag
    setting = res["_meta"]["setting"]
    for arm in ("w", "w0"):
        for budget in ("B60", "Bstar"):
            for b in res[setting][arm][budget].values():
                sc = b["self_check_rare_tercile_recall"]
                assert sc["capsel_draws"][0] is None or abs(sc["weighted"] - sc["capsel_draws"][0]) < 1e-12
                assert sc["capsel_draws"][1] is None or abs(sc["twin"] - sc["capsel_draws"][1]) < 1e-12
                pl = b["per_label"]
                assert pl is not None and len(pl["ln_w"]) == SMALL["L"] and len(pl["recall_W"]) == SMALL["L"]
                for j in range(SMALL["L"]):
                    if pl["positives"][j] == 0:
                        assert pl["recall_W"][j] is None
                    else:
                        assert 0.0 <= pl["recall_W"][j] <= 1.0 and pl["exposure_W"][j] >= 0


def test_bound_binds_where_ln_w_exceeds_the_budget(null_diag):
    res, _ = null_diag
    setting = res["_meta"]["setting"]
    for arm in ("w", "w0"):
        for budget in ("B60", "Bstar"):
            for b in res[setting][arm][budget].values():
                c, pl = b["cell"], b["per_label"]
                if c["two_T_eta_c"] is None:
                    assert not any(pl["bound_binds"])
                else:
                    assert c["two_T_eta_c"] == pytest.approx(2 * c["trees"] * 0.05 * c["cap"])
                    for j, lw in enumerate(pl["ln_w"]):
                        assert pl["bound_binds"][j] == (lw > c["two_T_eta_c"] and lw > 0)


def test_meta_records_inputs_and_label(null_diag):
    res, out = null_diag
    m = res["_meta"]
    assert m["label"].startswith("registered descriptive diagnostic (C65)") and m["eta"] == 0.05 and m["k"] == 7
    assert m["inputs"]["hashes_checked_against_analysis"] == len(m["inputs"]["arrays_content_sha256"]) > 0
    assert "tmp" not in json.dumps(m["inputs"]["analysis"]["file"]) or "/" in m["inputs"]["analysis"]["file"]


def test_consequence_counts_on_a_hand_example():
    y = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 0], [1, 1, 0]], dtype=np.int8)
    s_w = np.array([[0.9, 0.1, 0.5], [0.2, 0.8, 0.1], [0.3, 0.3, 0.3], [0.6, 0.7, 0.1]])
    s_n = np.array([[0.1, 0.9, 0.5], [0.2, 0.8, 0.1], [0.3, 0.3, 0.3], [0.7, 0.6, 0.1]])
    c = fld.per_label_consequence(y, s_w, s_n, k=1)
    assert c["n_rows"] == 3 and c["positives"].tolist() == [2, 2, 0]
    assert c["hits_W"].tolist() == [1, 2, 0] and c["hits_N"].tolist() == [1, 1, 0]
    assert c["exposure_W"].tolist() == [1, 2, 0] and c["exposure_N"].tolist() == [1, 2, 0]


def test_cli_refuses_a_wrong_setting_or_layout(null, tmp_path):
    root, ana = null
    with pytest.raises(SystemExit):
        fld.main(["--analysis", str(ana), "--arrays", str(root), "--prior-meta", str(prior_of(root)), "--setting", "other", "--out", str(tmp_path / "x.json")])
    with pytest.raises(SystemExit):
        fld.main(["--analysis", str(ana), "--arrays", str(root), "--prior-meta", str(prior_of(root)), "--flat-layout", "--out", str(tmp_path / "y.json")])
