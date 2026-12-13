"""Tests of code/factorial_auc_diagnostic.py (the descriptive diagnostic C46 (6): within-label AUC of W, W0 and N
at their B* selections, per prevalence tercile, and of a released pair) on synthetic arrays only.

Every array is built by code/factorial_analysis.py's own synthetic generators in a temporary directory and analysed
by its analyse(); no real prediction array, analysis output or result file is read. The AUC is known by
construction: perfect separation gives 1.0, a reversed score 0.0, an independent score about 0.5, a per-label
monotone shift (the 'null' layout) leaves it unchanged, and the planted twin lead gives the twin the higher AUC.
"""

from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

import numpy as np
import pytest
from sklearn.metrics import roc_auc_score

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import factorial_analysis as fa  # noqa: E402
import factorial_auc_diagnostic as fad  # noqa: E402

CKPT = [60, 120, 180, 240, 300]
SMALL = {"n_va": 120, "n_te": 160, "L": 8, "with_customer_ids": False}
LEAD_SELECTION = {"w": ("2", 120), "w0": ("2", 120), "n": ("1", 240)}  # the planted B* optimum of the 'twin_lead' scenario


def prior_of(root: Path) -> Path:
    return root / "fx_n_cinf_full" / "run_meta.json"


def write(path: Path, res: dict) -> Path:
    fa.atomic_write_json(path, res)
    return path


def run_cli(analysis: Path, arrays: Path, prior: Path, out: Path, *extra: str) -> dict:
    fad.main(["--analysis", str(analysis), "--arrays", str(arrays), "--prior-meta", str(prior), "--out", str(out), *extra])
    return json.loads(out.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def lead(tmp_path_factory):
    root = tmp_path_factory.mktemp("c46") / "lead"
    res = fa.run_synthetic(root, "twin_lead", CKPT, **SMALL)
    return root, write(root.parent / "lead_factorial.json", res), res


@pytest.fixture(scope="module")
def lead_diag(lead, tmp_path_factory):
    root, ana, _ = lead
    out = tmp_path_factory.mktemp("c46_out") / "lead_auc.json"
    return run_cli(ana, root, prior_of(root), out, "--tex", str(out.with_suffix(".tex"))), out


@pytest.fixture(scope="module")
def null(tmp_path_factory):
    root = tmp_path_factory.mktemp("c46_null") / "null"
    res = fa.run_synthetic(root, "null", CKPT, **SMALL)
    return root, write(root.parent / "null_factorial.json", res), res


# ---- the statistic, by construction ---------------------------------------------------------------------------------


def test_auc_perfect_reversed_independent_and_ties():
    rng = np.random.default_rng(0)
    y = (rng.random(400) < 0.3).astype(np.int8)
    assert fad.auc_within_label(y.astype(float), y) == 1.0  # perfect separation
    assert fad.auc_within_label(-y.astype(float), y) == 0.0  # reversed
    assert fad.auc_within_label(np.full(400, 0.2), y) == 0.5  # every score tied: the average-rank AUC is exactly one half
    shuffled = rng.permutation(y.astype(float)) + rng.random(400) * 1e-3
    assert abs(fad.auc_within_label(shuffled, y) - 0.5) < 0.08  # an independent score
    assert fad.auc_within_label(rng.random(50), np.zeros(50)) is None and fad.auc_within_label(rng.random(50), np.ones(50)) is None
    # against scikit-learn on scores with ties (float32 rounding), exactly
    for _ in range(5):
        s = rng.random(300).astype(np.float32).round(2)
        yy = (rng.random(300) < 0.2).astype(np.int8)
        assert fad.auc_within_label(s, yy) == pytest.approx(roc_auc_score(yy, s), abs=1e-12)


def test_terciles_follow_the_planted_prevalences():
    rng = np.random.default_rng(3)
    pi = rng.permutation(np.geomspace(0.02, 0.4, 11))
    t = fad.terciles_of(pi)
    order = list(np.argsort(pi, kind="stable"))
    assert t["rare"] == [int(j) for j in order[:3]] and t["middle"] == [int(j) for j in order[3:6]] and t["common"] == [int(j) for j in order[6:]]
    assert sorted(t["rare"] + t["middle"] + t["common"]) == list(range(11))
    assert set(t["rare"]) == set(int(j) for j in np.flatnonzero(fa.rare_tercile_mask(pi)))
    assert max(pi[t["rare"]]) <= min(pi[t["middle"]]) <= max(pi[t["middle"]]) <= min(pi[t["common"]])
    # the per-tercile summary groups the labels as planted
    aucs = [0.9 if j in t["rare"] else (0.6 if j in t["middle"] else 0.7) for j in range(11)]
    aucs[t["common"][0]] = None
    s = fad.summarize(aucs, t)
    assert s["rare"]["mean"] == pytest.approx(0.9) and s["middle"]["mean"] == pytest.approx(0.6) and s["common"]["mean"] == pytest.approx(0.7)
    assert s["common"]["n_defined"] == len(t["common"]) - 1 and s["all"]["n_defined"] == 10 and s["all"]["n_labels"] == 11


# ---- the analysis branch --------------------------------------------------------------------------------------------


def test_reads_the_bstar_cells_of_the_full_data_fits_and_matches_the_analysis_hashes(lead, lead_diag):
    root, ana, res = lead
    diag, out = lead_diag
    assert diag["_meta"]["label"] == fad.LABEL == "descriptive diagnostic (C46 (6)); no decision"
    fx = diag["factorial"]
    assert fx["setting"] == res["setting"] and fx["budget"] == "Bstar" and fx["mode"] == "selection"
    for role, (cap, t) in LEAD_SELECTION.items():
        assert (res["selection"][role]["Bstar"]["cap"], res["selection"][role]["Bstar"]["checkpoint"]) == (cap, t)
        assert fx["cells"][role] == {"config_arm": role, "cap": cap, "checkpoint": t, "cell": f"fx_{role}_c{cap}_full/T{t}", "sha256": res["inputs"]["arrays_content_sha256"][f"fx_{role}_c{cap}_full/T{t}"]}
    inputs = diag["_meta"]["inputs"]["factorial"]
    assert inputs["hashes_checked_against_analysis"] == 3 and set(inputs["arrays_content_sha256"]) == {c["cell"] for c in fx["cells"].values()}
    assert inputs["analysis"]["sha256"] == fad._sha256_file(ana) and inputs["prior_meta"]["n_labels"] == SMALL["L"]
    assert fx["terciles"]["rare"] == res["rare_tercile_labels"] and fx["n_test_rows"] == SMALL["n_te"] and fx["n_labels"] == SMALL["L"]
    assert diag["released_pair"].startswith("not computed")
    text = out.read_text(encoding="utf-8")
    assert str(root) not in text and str(root.parent) not in text  # no machine path
    assert diag["_meta"]["generated_at"].endswith("+00:00")


def test_planted_twin_lead_gives_the_twin_the_higher_auc_in_every_tercile(lead, lead_diag):
    root, _, _ = lead
    diag, _ = lead_diag
    fx = diag["factorial"]
    for t in ("rare", "middle", "common", "all"):
        n = fx["auc"]["n"]["by_tercile"][t]["mean"]
        assert n is not None and n > fx["auc"]["w"]["by_tercile"][t]["mean"] and n > fx["auc"]["w0"]["by_tercile"][t]["mean"], t
        assert fx["differences"]["w_minus_n"][t]["mean"] < 0 and fx["differences"]["w0_minus_n"][t]["mean"] < 0
    # the per-label values are the statistic on the stored full-data arrays themselves
    for role, c in fx["cells"].items():
        with np.load(root / c["cell"] / "predictions.npz") as z:
            p, y = z["p_te"], z["Y_te"]
        expect = [roc_auc_score(y[:, j], p[:, j]) if 0 < y[:, j].sum() < len(y) else None for j in range(p.shape[1])]
        got = fx["auc"][role]["per_label"]
        assert len(got) == SMALL["L"] and all((a is None and b is None) or abs(a - b) < 1e-12 for a, b in zip(got, expect, strict=True)), role


def test_null_layout_keeps_the_within_label_auc_of_the_twin(null, tmp_path):
    """'null': the weighted arms are the twin's logits plus a per-label shift, a monotone map within each label,
    so the within-label AUC equals the twin's up to float32 rounding of the stored probabilities."""
    root, ana, _ = null
    diag = run_cli(ana, root, prior_of(root), tmp_path / "null_auc.json")
    fx = diag["factorial"]
    for role in ("w", "w0"):
        for a, n in zip(fx["auc"][role]["per_label"], fx["auc"]["n"]["per_label"], strict=True):
            assert (a is None) == (n is None) and (a is None or abs(a - n) < 5e-3), role
        for t in ("rare", "middle", "common", "all"):
            assert abs(fx["differences"][f"{role}_minus_n"][t]["mean"]) < 5e-3


def test_refuses_a_fixed_mode_analysis_a_missing_selection_and_changed_arrays(lead, tmp_path):
    root, ana, res = lead
    flat = tmp_path / "flat"
    ids = fa.write_synthetic_flat(flat, "twin_lead", **SMALL)
    fixed = fa.analyse_synthetic_fixed(flat, ids)
    with pytest.raises(SystemExit, match="fixed-mode analysis .* has no selection"):
        run_cli(write(tmp_path / "fixed.json", fixed), flat, flat / "unweighted" / "run_meta.json", tmp_path / "o1.json")
    no_sel = copy.deepcopy(res)
    del no_sel["selection"]
    with pytest.raises(SystemExit, match="full-data selection is missing"):
        run_cli(write(tmp_path / "nosel.json", no_sel), root, prior_of(root), tmp_path / "o2.json")
    partial = copy.deepcopy(res)
    del partial["selection"]["w0"]["Bstar"]
    with pytest.raises(SystemExit, match="selection\\[w0\\]\\[Bstar\\]"):
        run_cli(write(tmp_path / "partial.json", partial), root, prior_of(root), tmp_path / "o3.json")
    tampered = copy.deepcopy(res)
    tampered["inputs"]["arrays_content_sha256"]["fx_n_c1_full/T240"] = "0" * 64
    with pytest.raises(SystemExit, match="content hash .* differs from the analysis"):
        run_cli(write(tmp_path / "tampered.json", tampered), root, prior_of(root), tmp_path / "o4.json")
    renamed = copy.deepcopy(res)
    renamed["full_data_reference"]["Bstar"]["w"]["own"]["weighted"] = "fx_w_c5_full/T60"
    with pytest.raises(SystemExit, match="is not the selected cell"):
        run_cli(write(tmp_path / "renamed.json", renamed), root, prior_of(root), tmp_path / "o5.json")
    # a selection-only output has the selection and no scored draw: the diagnostic reads the full-data fits and runs
    so = fa.analyse(res["setting"], root, prior_of(root), None, 7, CKPT, fa.EPS_MAP, None, list(fa.DRAWS_DEFAULT), selection_only=True)
    d = run_cli(write(tmp_path / "so.json", so), root, prior_of(root), tmp_path / "o6.json")
    assert d["factorial"]["cells"]["n"]["cell"] == "fx_n_c1_full/T240" and d["_meta"]["inputs"]["factorial"]["hashes_checked_against_analysis"] == 0


def test_v6_arm_configs_name_the_configuration_arms(lead, tmp_path):
    """PREREG_v6: the analysis records fx_wh_* playing w and fx_w0h_* playing w0; the cells follow those names."""
    root, _, res = lead
    v6 = copy.deepcopy(res)
    v6["arm_configs"] = {"w": "fx_wh_c{cap}_{draw}", "w0": "fx_w0h_c{cap}_{draw}", "n": "fx_n_c{cap}_{draw}"}
    del v6["full_data_reference"]  # its names are PREREG_v4's; the v6 tree is not built here
    cells = fad.bstar_cells(v6)
    assert cells["w"]["cell"] == "fx_wh_c2_full/T120" and cells["w0"]["cell"] == "fx_w0h_c2_full/T120" and cells["n"]["cell"] == "fx_n_c1_full/T240"
    with pytest.raises(SystemExit, match="fx_wh_c2_full/T120/predictions.npz is missing"):
        run_cli(write(tmp_path / "v6.json", v6), root, prior_of(root), tmp_path / "o.json")


# ---- the released pair ----------------------------------------------------------------------------------------------


def test_released_pair_block(lead, tmp_path):
    root, ana, _ = lead
    flat = tmp_path / "released"
    fa.write_synthetic_flat(flat, "twin_lead", **SMALL)  # weighted/ and unweighted/ hold the full-data fits with run_meta.json
    out = tmp_path / "pair.json"
    diag = run_cli(ana, root, prior_of(root), out, "--released-weighted", str(flat / "weighted"), "--released-twin", str(flat / "unweighted"), "--tex", str(tmp_path / "pair.tex"))
    rp = diag["released_pair"]
    assert rp["cells"]["w"]["cell"] == "released/weighted" and rp["cells"]["n"]["cell"] == "released/unweighted"
    assert set(rp["auc"]) == {"w", "n"} and rp["n_labels"] == SMALL["L"]
    for t in ("rare", "middle", "common", "all"):
        assert rp["auc"]["n"]["by_tercile"][t]["mean"] > rp["auc"]["w"]["by_tercile"][t]["mean"]
    assert diag["_meta"]["inputs"]["released_pair"]["prior_meta"]["file"] == "unweighted/run_meta.json"
    # the released pair alone, without an analysis
    fad.main(["--released-weighted", str(flat / "weighted"), "--released-twin", str(flat / "unweighted"), "--out", str(tmp_path / "pair_only.json")])
    alone = json.loads((tmp_path / "pair_only.json").read_text(encoding="utf-8"))
    assert alone["factorial"].startswith("not computed") and alone["released_pair"]["auc"]["n"] == rp["auc"]["n"]
    tex = (tmp_path / "pair.tex").read_text(encoding="utf-8")
    assert tex.splitlines()[0].startswith("% " + fad.LABEL) and "released pair & W &" in tex and str(tmp_path) not in tex


# ---- the table ------------------------------------------------------------------------------------------------------


def test_tex_writer_prints_every_arm_and_tercile_from_the_json(lead_diag, tmp_path):
    diag, out = lead_diag
    tex = out.with_suffix(".tex").read_text(encoding="utf-8")
    fx = diag["factorial"]
    lines = tex.splitlines()
    assert lines[0] == f"% {fad.LABEL}. Written by code/factorial_auc_diagnostic.py ({fad.CODE_VERSION}); no number is typed by hand."
    assert r"setting & arm & rare & middle & common & all \\" in lines
    for role, name in (("w", "W"), ("w0", "W0"), ("n", "N")):
        row = next(ln for ln in lines if f" & {name} & " in ln)
        for t in ("rare", "middle", "common", "all"):
            assert f"{fx['auc'][role]['by_tercile'][t]['mean']:.3f}" in row
    # --tex-from renders earlier outputs; a JSON without the label is refused
    fad.main(["--tex-from", str(out), str(out), "--tex", str(tmp_path / "two.tex")])
    assert (tmp_path / "two.tex").read_text(encoding="utf-8").count(" & N & ") == 2
    other = tmp_path / "other.json"
    other.write_text(json.dumps({"_meta": {"label": "something else"}}), encoding="utf-8")
    with pytest.raises(SystemExit, match="refused"):
        fad.main(["--tex-from", str(other), "--tex", str(tmp_path / "x.tex")])
