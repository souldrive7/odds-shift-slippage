"""Tests of code/factorial_slippage_diagnostic.py (the registered descriptive diagnostic C55 (6)) and of
scripts/make_slippage_diagnostic_table.py on synthetic arrays only.

Every array is built by code/factorial_analysis.py's own synthetic generators in a temporary directory and analysed
by its analyse(); no real prediction array, analysis output or result file is read. The 'null' scenario stores the
weighted arm as the twin's logits plus ln w_j exactly (w0: plus a further 0.5), so the realized share is known.
"""

from __future__ import annotations

import importlib.util
import json
import re
import shutil
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import factorial_analysis as fa  # noqa: E402
import factorial_slippage_diagnostic as fsd  # noqa: E402
from twin_shift import _logit32  # noqa: E402

_spec = importlib.util.spec_from_file_location("make_slippage_diagnostic_table", ROOT / "scripts" / "make_slippage_diagnostic_table.py")
mst = importlib.util.module_from_spec(_spec)
sys.modules["make_slippage_diagnostic_table"] = mst
_spec.loader.exec_module(mst)

CKPT = [60, 120, 180, 240, 300]
SMALL = {"n_va": 120, "n_te": 160, "L": 8, "with_customer_ids": False}
TOL = 2e-3  # float32 storage of the probabilities
SELECTED = {"B60": ("5", 60), "Bstar": ("2", 120)}  # the planted validation optimum of every arm in the 'null' scenario


def prior_of(root: Path) -> Path:
    return root / "fx_n_cinf_full" / "run_meta.json"


def ln_w_of(meta: Path) -> np.ndarray:
    return np.log([d["scale_pos_weight"] for d in json.loads(meta.read_text(encoding="utf-8"))["per_label"]])


def write_analysis(root: Path, res: dict, name: str) -> Path:
    p = root.parent / f"{name}_factorial.json"
    fa.atomic_write_json(p, res)
    return p


def run_cli(analysis: Path, arrays: Path, prior: Path, out: Path, *extra: str) -> dict:
    fsd.main(["--analysis", str(analysis), "--arrays", str(arrays), "--prior-meta", str(prior), "--out", str(out), *extra])
    return json.loads(out.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def null(tmp_path_factory):
    root = tmp_path_factory.mktemp("c55") / "null"
    ids = fa.write_synthetic(root, "null", CKPT, **SMALL)
    res = fa.analyse_synthetic(root, ids, CKPT)
    return root, write_analysis(root, res, "null")


@pytest.fixture(scope="module")
def null_diag(null, tmp_path_factory):
    root, ana = null
    out = tmp_path_factory.mktemp("c55_out") / "null_slippage.json"
    return run_cli(ana, root, prior_of(root), out), out


@pytest.fixture(scope="module")
def flat(tmp_path_factory):
    root = tmp_path_factory.mktemp("c55_flat") / "flat"
    ids = fa.write_synthetic_flat(root, "null", **SMALL)
    res = fa.analyse_synthetic_fixed(root, ids, arms=("w", "w0", "n"), with_reference=False)
    return root, write_analysis(root, res, "flat")


@pytest.fixture(scope="module")
def flat_diag(flat, tmp_path_factory):
    root, ana = flat
    out = tmp_path_factory.mktemp("c55_flat_out") / "flat_slippage.json"
    return run_cli(ana, root, root / "unweighted" / "run_meta.json", out, "--flat-layout"), out


# (a) the null layout: the weighted arm is the twin's logits plus ln w_j exactly -> share 1, slippage 0 -------------


def test_null_layout_realizes_the_whole_shift(null, null_diag):
    root, ana = null
    diag, _ = null_diag
    setting = json.loads(ana.read_text(encoding="utf-8"))["setting"]
    assert diag["_meta"]["label"] == fsd.LABEL == "registered descriptive diagnostic (C55 (6)); enters no rule"
    assert diag["_meta"]["mode"] == "selection" and diag["_meta"]["budgets"] == ["B60", "Bstar"] and list(diag[setting]) == ["w", "w0"]
    ln_w = ln_w_of(prior_of(root))
    for budget, (cap, t) in SELECTED.items():
        for arm in ("w", "w0"):
            blocks = diag[setting][arm][budget]
            assert list(blocks) == list(fa.DRAWS_DEFAULT)
            for draw, b in blocks.items():
                assert b["cells"] == {"weighted": f"fx_{arm}_c{cap}_{draw}/T{t}", "twin": f"fx_n_c{cap}_{draw}/T{t}", "cap": cap, "checkpoint": t}
                rs = b["realized_share"]
                assert rs["n_labels_with_inner_cells"] == rs["n_labels"] == SMALL["L"] and rs["inner_cells_min"] == SMALL["n_te"]
                assert b["share_exact_one_W"] == 0.0 and b["share_exact_one_N"] == 0.0 and b["n_test_rows"] == SMALL["n_te"]
                assert np.allclose(b["ln_w"]["per_label"], ln_w)
                expected = np.ones(SMALL["L"]) if arm == "w" else 1.0 + 0.5 / ln_w  # w0's stored shift is ln w_j + 0.5
                assert np.allclose(rs["per_label"], expected, atol=TOL), (arm, budget, draw)
                assert abs(rs["median"] - np.median(expected)) < TOL and abs(rs["quartiles"][0] - np.percentile(expected, 25)) < TOL
                slip = np.array(b["slippage_nat"]["per_label"])
                assert np.allclose(slip, ln_w * (1.0 - expected), atol=TOL * ln_w.max())
                if arm == "w":
                    assert abs(b["slippage_nat"]["median"]) < TOL * ln_w.max()
    assert set(diag["_meta"]["ln_w_source"].values()) == {f"scale_pos_weight of fx_{a}_c{c}_{{draw}}/run_meta.json" for a in ("w", "w0") for c, _ in SELECTED.values()}
    assert diag[setting]["w"]["B60"]["h2"]["ln_w"]["source"] == "scale_pos_weight of fx_w_c5_h2/run_meta.json"


def test_output_records_the_inputs_it_read_and_matches_the_analysis_hashes(null, null_diag):
    root, ana = null
    diag, out = null_diag
    meta = diag["_meta"]
    res = json.loads(ana.read_text(encoding="utf-8"))
    assert meta["inputs"]["analysis"]["sha256"] == fsd._sha256_file(ana) and meta["inputs"]["analysis"]["setting"] == res["setting"]
    assert meta["inputs"]["prior_meta"]["n_labels"] == SMALL["L"]
    read = meta["inputs"]["arrays_content_sha256"]
    assert read and all(res["inputs"]["arrays_content_sha256"][k] == v for k, v in read.items())
    assert meta["inputs"]["hashes_checked_against_analysis"] == len(read)
    assert str(root) not in out.read_text(encoding="utf-8")  # no machine path in the output
    assert meta["draws_analysed"] == {f"{a}/{b}": list(fa.DRAWS_DEFAULT) for a in ("w", "w0") for b in ("B60", "Bstar")}


# (b) a layout that realizes half the shift -> share 0.5 -----------------------------------------------------------


def test_half_shift_layout_gives_share_one_half(null, tmp_path):
    root, _ = null
    half = tmp_path / "half"
    shutil.copytree(root, half)
    ln_w = ln_w_of(prior_of(half))
    for arm in ("w", "w0"):
        for cap, t in SELECTED.values():
            for draw in fa.DRAWS_DEFAULT:
                with np.load(half / f"fx_n_c{cap}_{draw}" / f"T{t}" / "predictions.npz") as z:
                    p_n = z["p_te"]
                d = half / f"fx_{arm}_c{cap}_{draw}" / f"T{t}"
                with np.load(d / "predictions.npz") as z:
                    kept = {k: z[k] for k in ("p_va", "Y_te", "Y_va")}  # the validation scores stay: the selection does not move
                z_half = _logit32(p_n) + 0.5 * ln_w
                np.savez(d / "predictions.npz", p_te=(1 / (1 + np.exp(-z_half))).astype(np.float32), **kept)
    res = fa.analyse_synthetic(half, None, CKPT)
    for arm in ("w", "w0"):
        for budget, (cap, t) in SELECTED.items():
            assert (res["selection"][arm][budget]["cap"], res["selection"][arm][budget]["checkpoint"]) == (cap, t)
    diag = run_cli(write_analysis(half, res, "half"), half, prior_of(half), tmp_path / "half_slippage.json")
    for arm in ("w", "w0"):
        for budget in SELECTED:
            for draw, b in diag[res["setting"]][arm][budget].items():
                assert np.allclose(b["realized_share"]["per_label"], 0.5, atol=TOL), (arm, budget, draw)
                assert abs(b["realized_share"]["median"] - 0.5) < TOL
                assert np.allclose(b["slippage_nat"]["per_label"], 0.5 * ln_w, atol=TOL * ln_w.max())
                assert abs(b["slippage_nat"]["median"] - np.median(0.5 * ln_w)) < TOL * ln_w.max()


# (c) cells stored at exactly 1.0 are excluded from the ratio and counted in the exact-one shares -------------------


def _cell(root: Path, arm: str, draw: str = "h0") -> tuple[np.ndarray, np.ndarray]:
    with np.load(root / f"fx_{arm}_c5_{draw}" / "T60" / "predictions.npz") as z:
        return z["p_te"].copy(), z["Y_te"]


def test_exact_ones_are_excluded_and_counted(null):
    root, _ = null
    p_w, _ = _cell(root, "w")
    p_n, _ = _cell(root, "n")
    n, L = p_w.shape
    ln_w = ln_w_of(prior_of(root))
    assert (p_w < 1).all() and (p_n < 1).all()
    p_w[:50, 0] = 1.0  # label 0: 50 saturated cells of the weighted arm
    p_w[:, 1] = 1.0  # label 1: every weighted cell saturated -> no inner cell
    p_n[:10, 2] = 1.0  # label 2: 10 saturated cells of the twin
    b = fsd.diagnose_pair(p_w, p_n, ln_w)
    rs = b["realized_share"]
    assert rs["per_label"][1] is None and b["slippage_nat"]["per_label"][1] is None
    assert rs["n_labels_with_inner_cells"] == L - 1 and rs["n_labels"] == L and rs["n_labels_ln_w_positive"] == L
    assert rs["inner_cells_per_label"] == [n - 50, 0, n - 10] + [n] * (L - 3) and rs["inner_cells_min"] == 0
    assert abs(rs["per_label"][0] - 1.0) < TOL and abs(rs["per_label"][2] - 1.0) < TOL
    kept = [v for v in rs["per_label"] if v is not None]
    assert rs["median"] == float(np.median(kept)) and rs["quartiles"] == [float(np.percentile(kept, 25)), float(np.percentile(kept, 75))]
    assert b["share_exact_one_W"] == pytest.approx((50 + n) / (n * L)) and b["share_exact_one_N"] == pytest.approx(10 / (n * L))
    assert b["slippage_nat"]["median"] == float(np.median([v for v in b["slippage_nat"]["per_label"] if v is not None]))


# (d) labels with ln w_j <= 0 or without an inner cell are None and excluded ----------------------------------------


def test_nonpositive_log_weights_and_labels_without_inner_cells_are_none(null):
    root, _ = null
    p_w, _ = _cell(root, "w")
    p_n, _ = _cell(root, "n")
    L = p_w.shape[1]
    ln_w = ln_w_of(prior_of(root))
    ln_w[2], ln_w[3] = 0.0, -0.3
    p_w[:, 4] = 1.0
    b = fsd.diagnose_pair(p_w, p_n, ln_w)
    rs = b["realized_share"]
    assert [rs["per_label"][j] is None for j in range(L)] == [j in (2, 3, 4) for j in range(L)]
    assert [b["slippage_nat"]["per_label"][j] is None for j in range(L)] == [j in (2, 3, 4) for j in range(L)]
    assert rs["n_labels_with_inner_cells"] == L - 3 and rs["n_labels_ln_w_positive"] == L - 2
    kept = [rs["per_label"][j] for j in range(L) if j not in (2, 3, 4)]
    assert rs["median"] == float(np.median(kept)) and len(kept) == L - 3
    assert rs["inner_cells_per_label"][2] == p_w.shape[0]  # the cells exist; the label is excluded by its weight
    # every label excluded -> None summaries, no error
    empty = fsd.diagnose_pair(p_w, p_n, np.zeros(L))
    assert empty["realized_share"]["median"] is None and empty["realized_share"]["quartiles"] is None
    assert empty["slippage_nat"]["median"] is None and empty["realized_share"]["n_labels_with_inner_cells"] == 0
    with pytest.raises(SystemExit, match="shape"):
        fsd.diagnose_pair(p_w[:, :3], p_n, ln_w)


# (e) the command line refuses an analysis without the selection, and other mismatches ------------------------------


def _edited(ana: Path, tmp: Path, edit) -> Path:
    res = json.loads(ana.read_text(encoding="utf-8"))
    edit(res)
    p = tmp / f"edited_{len(list(tmp.iterdir()))}.json"
    p.write_text(json.dumps(res), encoding="utf-8")
    return p


def test_cli_refuses_when_the_selection_or_the_compared_cell_is_missing(null, tmp_path):
    root, ana = null
    prior, out = prior_of(root), tmp_path / "o.json"

    def no_selection(r):
        del r["selection"]["w"]["Bstar"]

    def no_cell(r):
        del r["compared_cells"]["B60"]["w0"]["same_config"]

    def moved_cell(r):
        r["compared_cells"]["Bstar"]["w"]["same_config"]["twin"] = "fx_n_c2_{draw}/T180"

    def no_per_draw(r):
        del r["per_draw"]

    for edit, msg in ((no_selection, "selection"), (no_cell, "compared_cells"), (moved_cell, "not at the selected cap"), (no_per_draw, "per_draw")):
        with pytest.raises(SystemExit, match=f"refused: .*{msg}"):
            run_cli(_edited(ana, tmp_path, edit), root, prior, out)
    assert not out.exists()
    # the arm w alone still runs when only w0's selection is missing
    only_w = run_cli(_edited(ana, tmp_path, lambda r: r["selection"].pop("w0")), root, prior, out, "--arms", "w")
    assert list(only_w[only_w["_meta"]["setting"]]) == ["w"]


def test_cli_refuses_other_mismatches(null, tmp_path):
    root, ana = null
    prior, out = prior_of(root), tmp_path / "o.json"
    with pytest.raises(SystemExit, match="refused: arm wh"):
        run_cli(ana, root, prior, out, "--arms", "wh,w0h")  # a PREREG_v4 analysis has no wh
    with pytest.raises(SystemExit, match="refused: --setting"):
        run_cli(ana, root, prior, out, "--setting", "another")
    with pytest.raises(SystemExit, match="refused: --flat-layout"):
        run_cli(ana, root, prior, out, "--flat-layout")
    with pytest.raises(SystemExit, match="refused: unknown arm"):
        run_cli(ana, root, prior, out, "--arms", "n")
    # arrays that are not the ones the analysis read: a changed weighted cell, then a missing one
    other = tmp_path / "other"
    shutil.copytree(root, other)
    f = other / "fx_w_c5_h1" / "T60" / "predictions.npz"
    with np.load(f) as z:
        arrays = {k: z[k] for k in z.files}
    arrays["p_te"] = np.clip(arrays["p_te"] * 0.9, 0, 1).astype(np.float32)
    np.savez(f, **arrays)
    with pytest.raises(SystemExit, match="refused: fx_w_c5_h1/T60: content hash"):
        run_cli(ana, other, prior, out)
    f.unlink()
    with pytest.raises(SystemExit, match="refused: fx_w_c5_h1/T60/predictions.npz is missing"):
        run_cli(ana, other, prior, out)
    # a prior meta with another label count
    pm = json.loads(prior.read_text(encoding="utf-8"))
    pm["per_label"] = pm["per_label"][:-1]
    short = tmp_path / "short_meta.json"
    short.write_text(json.dumps(pm), encoding="utf-8")
    with pytest.raises(SystemExit, match="refused: the prior meta holds"):
        run_cli(ana, root, short, out)
    assert not out.exists()


# (e') Instacart's fixed cell and PREREG_v6's two roots -------------------------------------------------------------


def test_fixed_cell_in_the_flat_layout(flat, flat_diag):
    root, ana = flat
    diag, _ = flat_diag
    setting = diag["_meta"]["setting"]
    assert diag["_meta"]["mode"] == "fixed" and diag["_meta"]["budgets"] == ["fixed"] and diag["_meta"]["layout"] == "flat"
    ln_w = ln_w_of(root / "unweighted" / "run_meta.json")
    for arm, expected in (("w", np.ones(SMALL["L"])), ("w0", 1.0 + 0.5 / ln_w)):
        blocks = diag[setting][arm]["fixed"]
        assert list(blocks) == list(fa.DRAWS_DEFAULT)
        for draw, b in blocks.items():
            assert b["cells"] == {"weighted": f"fx_{arm}_cinf_{draw}", "twin": f"fx_n_cinf_{draw}", "cap": None, "checkpoint": None}
            assert np.allclose(b["realized_share"]["per_label"], expected, atol=TOL)
    with pytest.raises(SystemExit, match="refused: --fixed-checkpoint"):
        run_cli(ana, root, root / "unweighted" / "run_meta.json", root.parent / "x.json", "--fixed-checkpoint", "60")
    with pytest.raises(SystemExit, match="refused: the fixed-mode analysis holds no weighted arm"):
        w0_only = _edited(ana, root.parent, lambda r: r["arms"].__setitem__("weighted", ["w0"]))
        run_cli(w0_only, root, root / "unweighted" / "run_meta.json", root.parent / "x.json")


def test_v6_arms_from_two_roots_reproduce_the_same_arrays(null, null_diag, tmp_path):
    root, _ = null
    diag_v4, _ = null_diag
    v6 = tmp_path / "v6_root"
    for src in root.iterdir():
        if src.is_dir() and src.name.startswith(("fx_w_", "fx_w0_")):
            arm = src.name.split("_")[1]
            shutil.copytree(src, v6 / src.name.replace(f"fx_{arm}_", "fx_wh_" if arm == "w" else "fx_w0h_", 1))
    res = fa.analyse("null_mild", v6, prior_of(root), None, 7, CKPT, fa.EPS_MAP, 0.01, list(fa.DRAWS_DEFAULT), arm_names={"w": "wh", "w0": "w0h"}, twin_arrays=root)
    ana = write_analysis(v6, res, "null_mild")
    out = tmp_path / "mild_slippage.json"
    with pytest.raises(SystemExit, match="refused: arm w: the analysis records 'fx_wh_"):
        run_cli(ana, v6, prior_of(root), out)
    diag = run_cli(ana, v6, prior_of(root), out, "--arms", "wh,w0h", "--twin-arrays", str(root))
    assert diag["_meta"]["roles"] == {"wh": "w", "w0h": "w0"} and diag["_meta"]["warnings"] == []
    for arm, role in (("wh", "w"), ("w0h", "w0")):
        for budget, (cap, t) in SELECTED.items():
            for draw in fa.DRAWS_DEFAULT:
                b, b4 = diag["null_mild"][arm][budget][draw], diag_v4[diag_v4["_meta"]["setting"]][role][budget][draw]
                assert b["cells"] == {"weighted": f"fx_{arm}_c{cap}_{draw}/T{t}", "twin": f"fx_n_c{cap}_{draw}/T{t}", "cap": cap, "checkpoint": t}
                assert b["realized_share"] == b4["realized_share"] and b["slippage_nat"] == b4["slippage_nat"]
    assert diag["_meta"]["ln_w_source"]["wh/B60"] == "scale_pos_weight of fx_wh_c5_{draw}/run_meta.json"
    # the twin root given wrongly: the twin's cells are not under the v6 root
    with pytest.raises(SystemExit, match="refused: fx_n_c5_h0/T60/predictions.npz is missing"):
        run_cli(ana, v6, prior_of(root), out, "--arms", "wh,w0h")


# (f) the table ----------------------------------------------------------------------------------------------------


def test_table_prints_the_label_and_one_row_per_setting_arm_budget(null_diag, flat_diag, tmp_path):
    diag_n, out_n = null_diag
    diag_f, out_f = flat_diag
    text = mst.render([diag_n, diag_f])
    assert text.startswith(f"% {fsd.LABEL}")
    body = text.split(r"\midrule")[1].split(r"\bottomrule")[0].strip().splitlines()
    assert len(body) == 4 + 2 and all(ln.endswith(r" \\") and ln.count(" & ") == 9 for ln in body)
    sn, sf = diag_n["_meta"]["setting"], diag_f["_meta"]["setting"]
    firsts = [ln.split(" & ")[:3] for ln in body]
    assert firsts == [[mst._tex(sn), "W", "B60"], [mst._tex(sn), "W", "B$^{*}$"], [mst._tex(sn), "W0", "B60"], [mst._tex(sn), "W0", "B$^{*}$"],
                      [mst._tex(sf), "W", "fixed cell"], [mst._tex(sf), "W0", "fixed cell"]]
    # every number comes from the JSON
    v = mst.row_values(diag_n[sn]["w0"]["Bstar"])
    meds = [b["realized_share"]["median"] for b in diag_n[sn]["w0"]["Bstar"].values()]
    assert v["share_median"] == float(np.median(meds)) and v["share_min"] == min(meds) and v["share_max"] == max(meds) and v["n_draws"] == 5
    cells = body[3].split(" & ")
    assert cells[3] == f"{v['share_median']:.3f}" and cells[4] == f"[{v['share_min']:.3f}, {v['share_max']:.3f}]"
    assert cells[5] == f"[{v['q25']:.3f}, {v['q75']:.3f}]" and cells[6] == f"{SMALL['L']} of {SMALL['L']}"
    assert cells[7] == f"{v['share_exact_one_W']:.4f}" and cells[8] == mst._f(v["slippage_median"]) and cells[9] == r"5 \\"
    assert mst._f(-0.0004) == "0.000" and mst._f(-0.0006) == "-0.001" and mst._f(None) == "--"
    # the command line writes the same text; a JSON without the label is refused
    tex = tmp_path / "tab.tex"
    mst.main(["--in", str(out_n), str(out_f), "--out", str(tex)])
    assert tex.read_text(encoding="utf-8") == text
    with pytest.raises(SystemExit, match="refused"):
        mst.render([{"_meta": {"label": "something else"}}])


# (g) the same-start twin's cells of PREREG_v8 (C65 (2)): rows "twin N0" named by the comparison cell -------------------

_spec_m = importlib.util.spec_from_file_location("make_slippage_macros", ROOT / "scripts" / "make_slippage_macros.py")
msm = importlib.util.module_from_spec(_spec_m)
sys.modules["make_slippage_macros"] = msm
_spec_m.loader.exec_module(msm)


def _as_n0(diag: dict, setting: str, cap: str, trees: int) -> dict:
    """The synthetic fixed-cell output relabelled as a PREREG_v8 output: W0 against N0 at one comparison cell."""
    import copy

    d = copy.deepcopy(diag)
    old = d["_meta"]["setting"]
    body = {"w0": d.pop(old)["w0"]}
    for draw, b in body["w0"]["fixed"].items():
        b["cells"] = {"weighted": f"fx_w0_c{cap}_{draw}/T{trees}", "twin": f"ds/fx_n0_c{cap}_{draw}/T{trees}", "cap": None, "checkpoint": trees}
    d["_meta"].update({"setting": setting, "arms": ["w0"], "roles": {"w0": "w0"}, "layout": f"T{trees}"})
    d[setting] = body
    return d


def _selection(tmp: Path, setting: str, caps: dict[str, str]) -> Path:
    p = tmp / f"{setting}_factorial.json"
    p.write_text(json.dumps({"setting": setting, "selection": {"w0": {b: {"cap": c, "checkpoint": 60} for b, c in caps.items()}}}), encoding="utf-8")
    return p


def test_n0_rows_print_the_comparison_cell_and_mark_a_moved_cell(flat_diag, tmp_path):
    diag_f, _ = flat_diag
    rows = [_as_n0(diag_f, "mulan_bibtex_n0_b60", "2", 60), _as_n0(diag_f, "mulan_bibtex_n0_bstar", "2", 180),
            _as_n0(diag_f, "mulan_corel5k_n0_b60", "inf", 60), _as_n0(diag_f, "mulan_corel5k_n0_bstar", "5", 600)]
    sel = mst.read_selections([_selection(tmp_path, "mulan_bibtex", {"B60": "1", "Bstar": "0.7"}), _selection(tmp_path, "mulan_corel5k", {"B60": "inf", "Bstar": "5"})])
    assert sel == {"mulan_bibtex": {"B60": "1", "Bstar": "0.7"}, "mulan_corel5k": {"B60": "inf", "Bstar": "5"}}
    text = mst.render([diag_f] + rows, sel)
    body = text.split(r"\midrule")[1].split(r"\bottomrule")[0].strip().splitlines()
    firsts = [ln.split(" & ")[:3] for ln in body]
    assert firsts[2:] == [["bibtex, twin N0", "W0", "B60 cell (at cap 2)"], ["bibtex, twin N0", "W0", "B$^{*}$ cell (at cap 2)"],
                          ["corel5k, twin N0", "W0", "B60 cell"], ["corel5k, twin N0", "W0", "B$^{*}$ cell"]]
    # the numbers of an N0 row are the fixed cell's, unchanged by the renaming
    v = mst.row_values(rows[0]["mulan_bibtex_n0_b60"]["w0"]["fixed"])
    assert body[2].split(" & ")[3] == f"{v['share_median']:.3f}" and body[2].split(" & ")[9] == r"5 \\"
    assert "twin N0" in text.split(r"\begingroup")[0]  # the header comment explains the rows
    # an N0 output without its setting's selection is refused (no cell is named from memory); a non-N0 table needs none
    with pytest.raises(SystemExit, match="refused: mulan_bibtex_n0_b60: no selection of W0 at B60"):
        mst.render(rows[:1], {})
    assert mst.render([diag_f]) == mst.render([diag_f], {})
    # the command line: --selection files
    tex = tmp_path / "n0.tex"
    outs = []
    for i, r in enumerate(rows):
        p = tmp_path / f"n0_{i}.json"
        p.write_text(json.dumps(r), encoding="utf-8")
        outs.append(str(p))
    mst.main(["--in", *outs, "--selection", str(tmp_path / "mulan_bibtex_factorial.json"), str(tmp_path / "mulan_corel5k_factorial.json"), "--out", str(tex)])
    assert tex.read_text(encoding="utf-8") == mst.render(rows, sel)


def test_n0_macros_take_their_own_tags_and_stay_out_of_the_ranges(null_diag, flat_diag):
    diag_n, _ = null_diag
    diag_f, _ = flat_diag
    base = _as_setting_macros(diag_n, "mulan_bibtex")
    n0 = _as_n0(diag_f, "mulan_bibtex_n0_bstar", "2", 180)
    with_n0, without = msm.render([base, n0]), msm.render([base])
    macros = dict(re.findall(r"\\newcommand\{\\([A-Za-z]+)\}\{([^}]*)\}", with_n0))
    assert msm.setting_tag("mulan_bibtex_n0_bstar") == "BibtexNzeroBstar" and msm.setting_tag("mulan_enron_n0_b60") == "EnronNzeroBsixty"
    assert msm.setting_name("mulan_corel16k_n0_b60") == "corel16k, twin N0 (B60 cell)"
    assert {"nSlipDiagBibtexNzeroBstarWzeroFixedShare", "nSlipDiagBibtexNzeroBstarWzeroFixedOnePct", "nSlipDiagBibtexNzeroBstarWzeroFixedDraws"} <= set(macros)
    assert macros["nSlipDiagBibtexNzeroBstarWzeroFixedDraws"] == "5"
    assert not msm.in_ranges("mulan_bibtex_n0_bstar") and not msm.in_ranges("instacart_n0") and msm.in_ranges("mulan_bibtex") and msm.in_ranges("instacart")
    # every range macro is the same with and without the N0 output
    ranges = re.compile(r"\\newcommand\{\\(nSlipDiag(?:W|Wzero)?(?:Bsixty|Bstar)Share(?:Min|Max)|nSlipDiagWOnePctMax[A-Za-z]*)\}\{([^}]*)\}")
    assert ranges.findall(with_n0) == ranges.findall(without) and len(ranges.findall(without)) == 12  # 4 x (Min, Max), both starts x 2, OnePct x 2
    assert macros["nSlipDiagNSettings"] == "2" and macros["nSlipDiagSettings"].endswith("bibtex, twin N0 (B* cell)")


def _as_setting_macros(diag: dict, setting: str) -> dict:
    import copy

    d = copy.deepcopy(diag)
    old = d["_meta"]["setting"]
    d[setting] = d.pop(old)
    d["_meta"]["setting"] = setting
    return d


# (h) the same-start twin's cells of PREREG_v9 (Santander LightGBM at W0's own cells): rows "Santander LightGBM, twin N0" ------------------

_spec_d = importlib.util.spec_from_file_location("make_diagnostic_displays", ROOT / "scripts" / "make_diagnostic_displays.py")
mdd = importlib.util.module_from_spec(_spec_d)
sys.modules["make_diagnostic_displays"] = mdd
_spec_d.loader.exec_module(mdd)


def test_santander_n0_rows_of_prereg_v9_print_before_the_benchmarks_without_a_cap_mark(flat_diag, tmp_path):
    diag_f, _ = flat_diag
    rows = [_as_n0(diag_f, "santander_lgbm_n0_b60", "5", 60), _as_n0(diag_f, "santander_lgbm_n0_bstar", "inf", 600), _as_n0(diag_f, "mulan_corel5k_n0_b60", "inf", 60)]
    sel = mst.read_selections([_selection(tmp_path, "santander_lgbm", {"B60": "5", "Bstar": "inf"}), _selection(tmp_path, "mulan_corel5k", {"B60": "inf", "Bstar": "5"})])
    text = mst.render(rows, sel)
    body = text.split(r"\midrule")[1].split(r"\bottomrule")[0].strip().splitlines()
    assert [ln.split(" & ")[:3] for ln in body] == [["Santander LightGBM, twin N0", "W0", "B60 cell"], ["Santander LightGBM, twin N0", "W0", "B$^{*}$ cell"],
                                                    ["corel5k, twin N0", "W0", "B60 cell"]]
    assert "PREREG_v9 6 (g)" in text.split(r"\begingroup")[0]
    # the numbers of a Santander N0 row are the fixed cell's; an output without Santander LightGBM's analysis is refused
    v = mst.row_values(rows[1]["santander_lgbm_n0_bstar"]["w0"]["fixed"])
    assert body[1].split(" & ")[3] == f"{v['share_median']:.3f}" and body[1].split(" & ")[9] == r"5 \\"
    with pytest.raises(SystemExit, match="refused: santander_lgbm_n0_bstar: no selection of W0 at Bstar"):
        mst.render(rows[1:2], {"mulan_corel5k": sel["mulan_corel5k"]})
    # the code stays general: a Santander cell that were not W0's own selection would carry the mark (the plan registers none)
    other = tmp_path / "other"
    other.mkdir()
    sel2 = mst.read_selections([_selection(other, "santander_lgbm", {"B60": "2", "Bstar": "inf"})])
    assert mst.rows_of(rows[:2], sel2)[0][2] == "B60 cell (at cap 5)" and mst.rows_of(rows[:2], sel2)[1][2] == "B* cell"
    # the macros: Santander LightGBM's tag with the cell, its name, and no place in the ranges
    assert msm.setting_tag("santander_lgbm_n0_b60") == "SlgbmNzeroBsixty" and msm.setting_tag("santander_lgbm_n0_bstar") == "SlgbmNzeroBstar"
    assert msm.setting_name("santander_lgbm_n0_b60") == "Santander LightGBM, twin N0 (B60 cell)" and not msm.in_ranges("santander_lgbm_n0_bstar") and msm.in_ranges("santander_lgbm")
    macros = dict(re.findall(r"\\newcommand\{\\([A-Za-z]+)\}\{([^}]*)\}", msm.render(rows[:2])))
    assert macros["nSlipDiagSlgbmNzeroBstarWzeroFixedDraws"] == "5" and "nSlipDiagSlgbmNzeroBsixtyWzeroFixedShare" in macros and macros["nSlipDiagNSettings"] == "2"
    # the enumerator of the supplement's diagnostic tables lists the two Santander cells right before the benchmarks' N0 cells, names
    # santander_lgbm among the analyses that give W0's selection, and runs the label-level diagnostic (C64) on no same-start cell
    i = mdd.SLIPPAGE_SETTINGS.index("santander_lgbm_n0_b60")
    assert mdd.SLIPPAGE_SETTINGS[i:i + 3] == ("santander_lgbm_n0_b60", "santander_lgbm_n0_bstar", "mulan_corel5k_n0_b60") and mdd.SLIPPAGE_SETTINGS[i - 1] == "mulan_enron_mild"
    assert "santander_lgbm" in mdd.N0_BASES and not any("_n0_" in s for s in mdd.LABEL_SETTINGS)
    # an absent Santander output is skipped, not an error
    assert mdd.present([(s, tmp_path / f"{s}_slippage_c55_6.json") for s in ("santander_lgbm_n0_b60", "santander_lgbm_n0_bstar")], "C55 (6)") == []
