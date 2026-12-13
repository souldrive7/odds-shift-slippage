"""Tests of scripts/make_margin_sensitivity_table.py (deviation C55 (7): the margin-sensitivity table, the S-I
additions and PREREG_v2's re-categorization) on synthetic analysis outputs only.

The analysis outputs are code/factorial_analysis.py runs on its own synthetic arrays in a temporary directory, with
the per-draw differences and intervals planted so that the categories at the half and double margins are known by
construction (the registered capsel_draws.categorize() is re-applied by the script and by hand here). The PREREG_v2
branch reads a tiny synthetic file with the schema of the opened canonical draw files. No real array, analysis
output or result file is read.
"""

from __future__ import annotations

import copy
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import capsel_draws as cd  # noqa: E402
import factorial_analysis as fa  # noqa: E402

_spec = importlib.util.spec_from_file_location("make_margin_sensitivity_table", ROOT / "scripts" / "make_margin_sensitivity_table.py")
mm = importlib.util.module_from_spec(_spec)
sys.modules["make_margin_sensitivity_table"] = mm
_spec.loader.exec_module(mm)

CKPT = [60, 120, 180, 240, 300]
SMALL = {"n_va": 120, "n_te": 160, "L": 8, "with_customer_ids": False}
EPS_RARE = 0.02  # the registered margin (the synthetic default of factorial_analysis is 0.01)

# planted per-draw differences (twin minus weighted) with their bootstrap SE, and the categories the registered
# categorize() gives them at each margin, worked by hand from code/capsel_draws.py
PLANTS = {
    "map_r1_r1_r3": ([0.0068, 0.0070, 0.0072, 0.0069, 0.0071], 0.0005, {"0.0025": "R1", "0.005": "R1", "0.01": "R3"}),
    "map_r4_r4_r5": ([0.0068, 0.0070, 0.0072, 0.0069, 0.0071], 0.0050, {"0.0025": "R4", "0.005": "R4", "0.01": "R5"}),
    "map_r5_r5_r3": ([0.002, -0.001, 0.003, -0.002, 0.001], 0.0030, {"0.0025": "R5", "0.005": "R5", "0.01": "R3"}),
    "map_r2": ([-0.0068, -0.0070, -0.0072, -0.0069, -0.0071], 0.0005, {"0.0025": "R2", "0.005": "R2", "0.01": "R3"}),
    "rare_r1_r1_r3": ([0.030, 0.031, 0.029, 0.030, 0.032], 0.0020, {"0.01": "R1", "0.02": "R1", "0.04": "R3"}),
    "rare_r4": ([0.030, 0.031, 0.029, 0.030, 0.032], 0.0200, {"0.01": "R4", "0.02": "R4", "0.04": "R5"}),
}


def interval(p: float, se: float) -> dict:
    return {"point": p, "boot_se": se, "ci95": [p - 1.96 * se, p + 1.96 * se], "ci90": [p - 1.645 * se, p + 1.645 * se]}


def plant(res: dict, budget: str, arm: str, metric: str, points: list[float], se: float) -> None:
    """Plants the per-draw blocks of one primary comparison and recomputes its summary as the analysis does."""
    mkey, dkey = mm.METRIC_KEYS[metric]
    draws = [d for d in res["draws"] if mm.PRIMARY in res["per_draw"][d][budget][arm]]
    assert len(points) == len(draws)
    for d, p in zip(draws, points, strict=True):
        res["per_draw"][d][budget][arm][mm.PRIMARY][dkey] = interval(p, se)
    per = {int(d[1:]): res["per_draw"][d][budget][arm][mm.PRIMARY] for d in draws}
    res["summaries"][budget][arm][mm.PRIMARY][mkey] = cd.summary(per, dkey, res["eps"][mkey])


def drop_draws(res: dict, budget: str, arm: str, drop: list[str]) -> None:
    for d in drop:
        del res["per_draw"][d][budget][arm][mm.PRIMARY]
    for metric, (mkey, dkey) in mm.METRIC_KEYS.items():
        per = {int(d[1:]): res["per_draw"][d][budget][arm][mm.PRIMARY] for d in res["draws"] if mm.PRIMARY in res["per_draw"][d][budget][arm]}
        res["summaries"][budget][arm][mm.PRIMARY][mkey] = cd.summary(per, dkey, res["eps"][mkey])


def write(path: Path, res: dict) -> Path:
    fa.atomic_write_json(path, res)
    return path


@pytest.fixture(scope="module")
def base(tmp_path_factory):
    root = tmp_path_factory.mktemp("c55_7") / "lead"
    res = fa.run_synthetic(root, "twin_lead", CKPT, eps_rare=EPS_RARE, **SMALL)
    assert res["eps"] == {"map_at_k": 0.005, "rare_tercile_recall_at_k": EPS_RARE}
    return root, res


@pytest.fixture(scope="module")
def planted(base, tmp_path_factory):
    """Santander-LightGBM-named copy with the planted cells: W B60 (R1/R1/R3 map, R1/R1/R3 rare), W Bstar (R4/R4/R5
    map, R4/R4/R5 rare), W0 B60 (R5/R5/R3 map, four draws), W0 Bstar (R2 map, two draws -> incomplete)."""
    _root, res0 = base
    res = copy.deepcopy(res0)
    res["setting"] = "santander_lgbm"
    plant(res, "B60", "w", "map", *PLANTS["map_r1_r1_r3"][:2])
    plant(res, "B60", "w", "rare", *PLANTS["rare_r1_r1_r3"][:2])
    plant(res, "Bstar", "w", "map", *PLANTS["map_r4_r4_r5"][:2])
    plant(res, "Bstar", "w", "rare", *PLANTS["rare_r4"][:2])
    plant(res, "B60", "w0", "map", *PLANTS["map_r5_r5_r3"][:2])
    plant(res, "B60", "w0", "rare", *PLANTS["rare_r1_r1_r3"][:2])
    drop_draws(res, "B60", "w0", ["h4"])
    plant(res, "Bstar", "w0", "map", *PLANTS["map_r2"][:2])
    plant(res, "Bstar", "w0", "rare", *PLANTS["rare_r1_r1_r3"][:2])
    drop_draws(res, "Bstar", "w0", ["h2", "h3", "h4"])
    d = tmp_path_factory.mktemp("c55_7_planted")
    return write(d / "santander_lgbm_factorial.json", res), res


@pytest.fixture(scope="module")
def fixed(tmp_path_factory):
    root = tmp_path_factory.mktemp("c55_7_flat") / "flat"
    ids = fa.write_synthetic_flat(root, "twin_lead", **SMALL)
    res = fa.analyse_synthetic_fixed(root, ids, eps_rare=EPS_RARE)
    res["setting"] = "instacart"
    return write(root.parent / "instacart_factorial.json", res), res


def v2_file(path: Path, setting: str = "santander_lgbm", with_w0: bool = True) -> tuple[Path, dict]:
    """A tiny file with the keys of the opened canonical *_capsel_draws.json files that the script reads: W vs N
    at the fixed cap planted R1 at every margin; the start control W0 vs N planted so that it is R3 at 0.005 (as
    PREREG_v2 printed it), R1 at 0.0025 and R3 at 0.01."""
    pts_a = [0.0223, 0.0164, 0.0242, 0.0230, 0.0218]
    pts_w0 = [0.0038, 0.0034, 0.0042, 0.0040, 0.0036]
    se_a, se_w0 = 0.0006, 0.0004
    draws = {proto: {str(i): {"n_rows_with_positives": 300, "arms": {}, "delta": interval(p, se_a)} for i, p in enumerate(pts_a)} for proto in ("deployment", "test_split")}
    res = {
        "setting": setting, "fixed_cap_A": 2.0, "grid": [0.3, 0.7, 1.0, 2.0, 5.0], "eps": 0.005,
        "protocols": {"primary": "deployment", "secondary": "test_split"},
        "draws": draws,
        "summary_A": {proto: cd.summary({i: draws[proto][str(i)] for i in range(5)}, "delta", 0.005) for proto in draws},
        "decision": {},
        "_meta": {"generated_at": "2026-09-24T03:57:48+00:00"},
    }
    if with_w0:
        w0 = {"deployment": {str(i): {"N_minus_W0": {"delta": interval(p, se_w0)}, "W0_minus_W": {"delta": interval(0.02, se_a)}} for i, p in enumerate(pts_w0)}}
        res["W0"] = w0
        res["summary_W0"] = {"deployment": {k: cd.summary({i: v[k] for i, v in ((int(s), b) for s, b in w0["deployment"].items())}, "delta", 0.005) for k in ("N_minus_W0", "W0_minus_W")}}
    res["decision"] = {"category_primary": res["summary_A"]["deployment"]["decision"]["category"]}
    path.write_text(json.dumps(res), encoding="utf-8")
    return path, res


# ---- (a) the categories at each margin, by construction ------------------------------------------------------------


def test_registered_categorize_is_the_one_re_applied():
    assert mm.categorize is cd.categorize
    assert mm.MARGINS == {"map": (0.0025, 0.005, 0.01), "rare": (0.01, 0.02, 0.04)} and mm.REGISTERED == {"map": 0.005, "rare": 0.02}
    for pts, se, expect in PLANTS.values():
        ci95 = [[p - 1.96 * se, p + 1.96 * se] for p in pts]
        ci90 = [[p - 1.645 * se, p + 1.645 * se] for p in pts]
        got = {k: cd.categorize(pts, ci95, ci90, float(k))["category"].split(" ")[0] for k in expect}
        assert got == expect, (pts, se, got)


def test_planted_cells_print_the_categories_known_by_construction(planted):
    path, res = planted
    meta, rows = mm.read_analysis(path, None)
    by = {(r["arm"], r["budget"]): r for r in rows}
    assert set(by) == {("w", "B60"), ("w", "Bstar"), ("w0", "B60"), ("w0", "Bstar")} and meta["setting"] == "santander_lgbm"
    codes = lambda r, m: {k: v.split(" ")[0] for k, v in r["metrics"][m]["categories"].items()}  # noqa: E731
    assert codes(by[("w", "B60")], "map") == PLANTS["map_r1_r1_r3"][2] and codes(by[("w", "B60")], "rare") == PLANTS["rare_r1_r1_r3"][2]
    assert codes(by[("w", "Bstar")], "map") == PLANTS["map_r4_r4_r5"][2] and codes(by[("w", "Bstar")], "rare") == PLANTS["rare_r4"][2]
    assert codes(by[("w0", "B60")], "map") == PLANTS["map_r5_r5_r3"][2]
    # the registered margin's category is the file's, exactly as categorize() prints it (qualifiers included)
    for r in rows:
        for metric, (mkey, _) in mm.METRIC_KEYS.items():
            assert r["metrics"][metric]["registered_category"] == res["summaries"][r["budget"]][r["arm"]]["own"][mkey]["decision"]["category"]
            assert r["metrics"][metric]["registered_margin"] == mm.REGISTERED[metric]
    assert by[("w", "Bstar")]["metrics"]["map"]["categories"]["0.01"] == "R5 unresolved (twin not worse by more than eps)"
    assert by[("w0", "Bstar")]["metrics"]["map"]["categories"]["0.005"] == "incomplete"


def test_n_equals_k_and_incomplete_are_carried(planted):
    path, _ = planted
    _, rows = mm.read_analysis(path, None)
    by = {(r["arm"], r["budget"]): r for r in rows}
    four = by[("w0", "B60")]
    assert four["metrics"]["map"]["n_draws"] == 4 and four["metrics"]["map"]["draws"] == ["h0", "h1", "h2", "h3"]
    assert four["metrics"]["map"]["codes"] == {"0.0025": "R5 (n = 4)", "0.005": "R5 (n = 4)", "0.01": "R3 (n = 4)"}
    assert four["metrics"]["rare"]["codes"] == {"0.01": "R1 (n = 4)", "0.02": "R1 (n = 4)", "0.04": "R3 (n = 4)"}
    two = by[("w0", "Bstar")]
    assert two["metrics"]["map"]["n_draws"] == 2 and two["metrics"]["map"]["sd_draws"] is not None
    assert set(two["metrics"]["map"]["codes"].values()) == {"incomplete"} and set(two["metrics"]["rare"]["codes"].values()) == {"incomplete"}
    tex = mm.render_margin_table(rows)
    assert "R5 (n = 4)" in tex and "R3 (n = 4)$^{\\dagger}$" in tex and "incomplete & incomplete & incomplete" in tex


def test_table_marks_the_registered_column_and_carries_the_header(planted):
    path, _ = planted
    _, rows = mm.read_analysis(path, None)
    tex = mm.render_margin_table(rows)
    lines = tex.splitlines()
    assert lines[0] == "% " + mm.HEADER
    assert mm.HEADER == "supplement only; every decision, sentence and body table stays at the registered margins 0.005 and 0.02 (deviation C55 (7))"
    head = next(ln for ln in lines if ln.startswith("setting & arm & budget"))
    assert head == r"setting & arm & budget & .0025 & .005 (reg.) & .01 & .01 & .02 (reg.) & .04 \\"
    assert "(reg.)" not in head.replace(".005 (reg.)", "").replace(".02 (reg.)", "")
    row_w_b60 = next(ln for ln in lines if ln.startswith("Santander LightGBM & W & B60"))
    assert row_w_b60 == r"Santander LightGBM & W & B60 & R1 & R1 & R3$^{\dagger}$ & R1 & R1 & R3$^{\dagger}$ \\"
    row_w_bstar = next(ln for ln in lines if ln.startswith("Santander LightGBM & W & B$^{*}$"))
    assert row_w_bstar.endswith(r"& R4 & R4 & R5$^{\dagger}$ & R4 & R4 & R5$^{\dagger}$ \\")
    assert "no number is typed by hand" in tex


def test_refuses_other_margins_a_tampered_category_and_a_selection_only_file(planted, base, tmp_path):
    path, res = planted
    other = copy.deepcopy(res)
    other["eps"]["rare_tercile_recall_at_k"] = 0.01
    with pytest.raises(SystemExit, match="registered margins"):
        mm.read_analysis(write(tmp_path / "eps.json", other), None)
    bad = copy.deepcopy(res)
    bad["summaries"]["B60"]["w"]["own"]["map_at_k"]["decision"]["category"] = "R3 practically equivalent"
    with pytest.raises(SystemExit, match="categorize\\(\\) at the registered margin gives"):
        mm.read_analysis(write(tmp_path / "bad.json", bad), None)
    shifted = copy.deepcopy(res)
    shifted["per_draw"]["h0"]["B60"]["w"]["own"]["delta_map"]["point"] += 1e-4
    with pytest.raises(SystemExit, match="differ from the per-draw blocks"):
        mm.read_analysis(write(tmp_path / "shifted.json", shifted), None)
    root, _ = base
    so = fa.analyse("synthetic_lead", root, root / fa.config_name(fa.TWIN, "inf", "full") / "run_meta.json", None, 7, CKPT, fa.EPS_MAP, None, list(fa.DRAWS_DEFAULT), selection_only=True)
    with pytest.raises(SystemExit, match="not a scored"):
        mm.read_analysis(write(tmp_path / "so.json", so), None)


# ---- (b) the S-I additions: sd over draws and the rare-tercile positives -------------------------------------------


def test_sd_over_draws_and_rare_positives_from_the_analysis(base, planted):
    root, res0 = base
    path, res = planted
    _, rows = mm.read_analysis(path, None)
    for r in rows:
        for metric in ("map", "rare"):
            pts = r["metrics"][metric]["points"]
            assert r["metrics"][metric]["sd_draws"] == pytest.approx(float(np.std(pts, ddof=1)))
    # the count the analysis stored equals the one read from the arrays' Y_te with the analysis's rare labels
    with np.load(root / "fx_n_cinf_full" / "T60" / "predictions.npz") as z:
        y = z["Y_te"]
    keep = y.sum(1) > 0
    expect = int(y[keep][:, res0["rare_tercile_labels"]].sum())
    assert expect > 0 and all(r["n_rare_positives"] == expect for r in rows)
    assert all(r["n_rare_positives_source"].startswith("per_draw") for r in rows)
    tex = mm.render_si_additions(rows)
    assert tex.splitlines()[0] == "% " + mm.HEADER and f"& {expect} " in tex
    w_b60 = rows[[(r["arm"], r["budget"]) for r in rows].index(("w", "B60"))]
    sd = f"{w_b60['metrics']['map']['sd_draws']:.4f}".replace("0.", ".", 1)
    assert f"Santander LightGBM & {sd} / " in tex


def test_rare_positives_not_stored_and_the_arrays_fallback(base, planted, tmp_path):
    root, _ = base
    path, res = planted
    stripped = copy.deepcopy(res)
    for d in stripped["per_draw"]:
        for budget in stripped["per_draw"][d]:
            for arm in stripped["per_draw"][d][budget]:
                for blk in stripped["per_draw"][d][budget][arm].values():
                    blk.pop("n_rare_positives", None)
    p = write(tmp_path / "santander_lgbm_factorial.json", stripped)
    _, rows = mm.read_analysis(p, None)
    assert all(r["n_rare_positives"] == mm.NOT_STORED for r in rows)
    assert "not stored" in mm.render_si_additions(rows)
    _, rows_arrays = mm.read_analysis(p, root)
    _, rows_ref = mm.read_analysis(path, None)
    assert [r["n_rare_positives"] for r in rows_arrays] == [r["n_rare_positives"] for r in rows_ref]
    assert all(r["n_rare_positives_source"].startswith("recomputed") for r in rows_arrays)


def test_fixed_cell_row(fixed):
    path, res = fixed
    meta, rows = mm.read_analysis(path, None)
    assert meta["mode"] == "fixed" and [(r["arm"], r["budget"]) for r in rows] == [("w0", "fixed")]
    r = rows[0]
    assert r["metrics"]["map"]["registered_category"] == res["summaries"]["fixed"]["w0"]["own"]["map_at_k"]["decision"]["category"]
    assert r["metrics"]["map"]["registered_category"].startswith("R1")  # the planted twin lead
    tex = mm.render_margin_table(rows)
    assert "Instacart & W0 & fixed cell & R1" in tex
    si = mm.render_si_additions(rows)
    assert r"Instacart & \mbox{--} & \mbox{--} & \multicolumn{2}{c}{fixed cell: " in si


# ---- (c) PREREG_v2, "chosen after its results" ------------------------------------------------------------------------


def test_prereg_v2_re_categorization_on_a_file_with_the_canonical_schema(tmp_path):
    path, res = v2_file(tmp_path / "santander_lgbm_capsel_draws.json")
    meta, rows = mm.read_prereg_v2(path)
    assert meta["label"] == mm.LABEL_V2 == "chosen after its results" and meta["protocol"] == "deployment"
    by = {r["comparison"]: r for r in rows}
    assert set(by) == {"W vs N", "W0 vs N"}
    assert by["W vs N"]["codes"] == {"0.0025": "R1", "0.005": "R1", "0.01": "R1"}
    assert by["W0 vs N"]["codes"] == {"0.0025": "R1", "0.005": "R3", "0.01": "R3"}
    assert by["W0 vs N"]["registered_category"] == res["summary_W0"]["deployment"]["N_minus_W0"]["decision"]["category"] == "R3 practically equivalent"
    assert by["W vs N"]["sd_draws"] == pytest.approx(float(np.std(by["W vs N"]["points"], ddof=1)))
    assert all(r["label"] == mm.LABEL_V2 and r["n_rare_positives"] == mm.NOT_STORED and "rare" not in r["codes"] for r in rows)
    tex = mm.render_prereg_v2(rows)
    assert "chosen after its results" in tex.splitlines()[1] and tex.splitlines()[0] == "% " + mm.HEADER
    assert r"Santander LightGBM (chosen after its results) & W0 vs N & R1$^{\dagger}$ & R3 & R3 & " in tex
    # a file without the start control has one row; a tampered decision or margin is refused
    p2, _ = v2_file(tmp_path / "santander_xgb_capsel_draws.json", "santander_xgb", with_w0=False)
    assert [r["comparison"] for r in mm.read_prereg_v2(p2)[1]] == ["W vs N"]
    bad = json.loads(path.read_text(encoding="utf-8"))
    bad["summary_A"]["deployment"]["decision"]["category"] = "R4 directional twin advantage"
    (tmp_path / "bad.json").write_text(json.dumps(bad), encoding="utf-8")
    with pytest.raises(SystemExit, match="refused"):
        mm.read_prereg_v2(tmp_path / "bad.json")
    bad["eps"] = 0.004
    (tmp_path / "bad2.json").write_text(json.dumps(bad), encoding="utf-8")
    with pytest.raises(SystemExit, match="registered margin"):
        mm.read_prereg_v2(tmp_path / "bad2.json")


# ---- the command line, end to end ---------------------------------------------------------------------------------


def test_cli_writes_the_three_tables_and_the_json(planted, fixed, tmp_path):
    p_fx, _ = planted
    p_ic, _ = fixed
    p_v2, _ = v2_file(tmp_path / "santander_lgbm_capsel_draws.json")
    out = tmp_path / "out"
    mm.main(["--in", str(p_fx), str(p_ic), "--prereg-v2", str(p_v2), "--out-dir", str(out)])
    names = {p.name for p in out.iterdir()}
    assert names == {"tab_margin_sensitivity_supp.tex", "tab_si_additions_supp.tex", "tab_margin_sensitivity_prereg_v2_supp.tex", "margin_sensitivity.json"}
    js = json.loads((out / "margin_sensitivity.json").read_text(encoding="utf-8"))
    assert js["_meta"]["header"] == mm.HEADER and js["_meta"]["registered_margins"] == {"map": 0.005, "rare": 0.02}
    assert [r["setting"] for r in js["factorial"]] == ["santander_lgbm"] * 4 + ["instacart"]
    assert js["prereg_v2"]["label"] == "chosen after its results" and len(js["prereg_v2"]["rows"]) == 2
    assert {m["setting"] for m in js["_meta"]["inputs"]["analyses"]} == {"santander_lgbm", "instacart"}
    assert js["_meta"]["generated_at"].endswith("+00:00")
    for f in out.iterdir():
        text = f.read_text(encoding="utf-8")
        assert str(tmp_path) not in text and str(p_fx.parent) not in text  # no machine path
    tex = (out / "tab_margin_sensitivity_supp.tex").read_text(encoding="utf-8")
    assert tex.count(r" \\") == 4 + 1 + 2  # four factorial rows, the fixed cell, two header lines
    # every number in the JSON is what the tables print: a category string of the JSON appears in the table
    for r in js["factorial"]:
        for metric in ("map", "rare"):
            for code in r["metrics"][metric]["codes"].values():
                assert code.replace("_", r"\_") in tex
