"""Tests of code/factorial_analysis.py (FACTORIAL_SPEC 2026-09-24) on synthetic arrays only.

Written before prereg/PREREG_v4_factorial.md was registered. Every array is built in a temporary directory with the
spec's layout and names (fx_{arm}_c{cap}_{draw}/T{t}/predictions.npz, run_meta.json, a customer-id file); no real
prediction array or result file is read.
"""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
import capsel_draws  # noqa: E402
import factorial_analysis as fa  # noqa: E402

CKPT = [60, 120, 180, 240, 300]  # the Santander XGBoost checkpoints; --selftest runs the default 60..600


@pytest.fixture(scope="module")
def lead(tmp_path_factory):
    root = tmp_path_factory.mktemp("fx") / "lead"
    ids = fa.write_synthetic(root, "twin_lead", CKPT)
    return root, ids, fa.analyse_synthetic(root, ids, CKPT)


@pytest.fixture(scope="module")
def nulls(tmp_path_factory):
    base = tmp_path_factory.mktemp("fx_null")
    return {
        "null": fa.run_synthetic(base / "null", "null", CKPT, L=6, with_customer_ids=False),
        "noisy_null": fa.run_synthetic(base / "noisy", "noisy_null", CKPT),
    }


def cells():
    return [(b, a, c) for b in fa.BUDGETS for a in fa.WEIGHTED for c in fa.COMPARISONS]


# (a) selection and its tie rule -----------------------------------------------------------------------------------


def test_tie_rule_smaller_checkpoint_first_then_smaller_cap_with_inf_largest():
    pick = lambda v: (fa.select(v)["cap"], fa.select(v)["checkpoint"])  # noqa: E731
    assert pick({("inf", 120): 0.5, ("0.3", 180): 0.5}) == ("inf", 120)  # checkpoint before cap
    assert pick({("0.3", 120): 0.5, ("0.3", 60): 0.5}) == ("0.3", 60)  # numeric, not string, order of checkpoints
    assert pick({("inf", 60): 0.4, ("5", 60): 0.4}) == ("5", 60)  # inf is the largest cap
    assert pick({("1", 60): 0.4, ("0.7", 60): 0.4, ("2", 60): 0.4}) == ("0.7", 60)
    assert pick({("0.3", 60): 0.4, ("inf", 600): 0.41}) == ("inf", 600)  # a strictly larger value always wins
    assert fa.select({("2", 60): 0.4, ("inf", 60): 0.4})["tied_candidates"] == [["2", 60], ["inf", 60]]
    with pytest.raises(SystemExit):
        fa.select({("2", 60): float("nan"), ("inf", 60): 0.4})


def test_selection_picks_the_planted_cells_and_records_every_candidate(lead):
    _, _, res = lead
    for arm in fa.ARMS:
        exp = fa.EXPECTED_SELECTION["twin_lead" if arm == fa.TWIN else "weighted"]
        sel = res["selection"][arm]
        table = sel["validation_raw_map_at_k"]
        assert set(table) == set(fa.CAP_TAGS) and all(set(v) == {str(t) for t in CKPT} for v in table.values())
        for budget in fa.BUDGETS:
            got = (sel[budget]["cap"], sel[budget]["checkpoint"])
            assert got == exp[budget], (arm, budget)
            assert sel[budget]["validation_raw_map_at_k"] == table[got[0]][str(got[1])]
            # the planted exact copies tie with the winner and lose by the tie rule
            assert len(sel[budget]["tied_candidates"]) >= 2 and sel[budget]["tied_candidates"][0] == [got[0], got[1]]
        assert sel["Bstar"]["validation_raw_map_at_k"] == max(x for v in table.values() for x in v.values())
        assert sel["B60"]["validation_raw_map_at_k"] == max(v["60"] for v in table.values())


def test_checkpoints_must_match_the_run(lead):
    root, ids, _ = lead
    with pytest.raises(SystemExit, match="checkpoints"):
        fa.analyse_synthetic(root, ids, [60, 120])


# (b) decisions ----------------------------------------------------------------------------------------------------


def test_planted_twin_lead_gives_R1(lead):
    _, _, res = lead
    for b, a, c in cells():
        cat = res["summaries"][b][a][c]["map_at_k"]["decision"]["category"]
        assert cat.startswith("R1"), (b, a, c, cat)
        for metric in fa.METRICS:
            assert res["summaries"][b][a][c][metric]["decision"]["category"] == fa.recategorize(res, b, a, c, metric)
    assert len(res["decisions"]) == 16
    assert res["compared_cells"]["Bstar"]["w"]["own"] == {"weighted": "fx_w_c2_{draw}/T120", "twin": "fx_n_c1_{draw}/T240"}
    assert res["compared_cells"]["Bstar"]["w"]["same_config"] == {"weighted": "fx_w_c2_{draw}/T120", "twin": "fx_n_c2_{draw}/T120"}


@pytest.mark.parametrize("scenario", ["null", "noisy_null"])
def test_planted_null_gives_R3_or_R5_as_categorize_would(nulls, scenario):
    res = nulls[scenario]
    for b, a, c in cells():
        for metric in fa.METRICS:
            cat = res["summaries"][b][a][c][metric]["decision"]["category"]
            assert cat == fa.recategorize(res, b, a, c, metric)
            if metric == "map_at_k":
                assert cat.startswith(("R3", "R5")), (b, a, c, cat)
        agree = res["sign_agreement"][b][a][c]
        assert agree["n_draws"] == 5 and agree["n_agree"] == sum(v["agree"] for v in agree["per_draw"].values())
    if scenario == "null":
        assert res["k"] == {"requested": 7, "effective": 6, "n_labels": 6}
        assert res["bootstrap"]["unit"] == "row"


# (c) metrics ------------------------------------------------------------------------------------------------------


def test_rare_tercile_recall_matches_a_hand_computation():
    y, s, prior, k, map_hand, rec_hand = fa.hand_example()
    rare = fa.rare_tercile_mask(prior)
    assert list(np.flatnonzero(rare)) == [1, 3]
    m = fa.arm_summary(fa.row_metrics_k(y, s, rare, k))
    assert m["rare_tercile_recall_at_k"] == pytest.approx(rec_hand, abs=1e-12)
    assert m["map_at_k"] == pytest.approx(map_hand, abs=1e-12)


def test_row_metrics_at_k7_equal_the_registered_ones():
    rng = np.random.default_rng(3)
    y = (rng.random((400, 20)) < 0.1).astype(np.int8)
    s = rng.random((400, 20)).astype(np.float32)
    s[:, 5] = s[:, 6]  # ties
    rare = fa.rare_tercile_mask(rng.random(20))
    ref = capsel_draws.row_metrics(y, s, rare)
    got = fa._row_metrics_general(y, s, rare, 7)
    for key in ("ap", "rare_hit", "rare_pos"):
        assert np.array_equal(got[key], ref[key]), key
    assert fa.arm_summary(got)["rare_tercile_recall_at_k"] == capsel_draws.summarize(ref)["rare_tercile_recall7"]


def test_map_delta_and_arms_equal_capsel_draws_compare(lead):
    root, ids, res = lead
    blk = res["full_data_reference"]["Bstar"]["w"]["own"]
    w = capsel_draws.load(root / "fx_w_c2_full" / "T120")
    n = capsel_draws.load(root / "fx_n_c1_full" / "T240")
    prior = fa.load_prior(root / "fx_n_cinf_full" / "run_meta.json")
    clusters = np.load(ids)["te_ncodpers"]
    ref = capsel_draws.compare(w, n, prior, "deployment", clusters, fa.rare_tercile_mask(prior), 42, False)
    assert blk["delta_map"] == ref["delta"]
    assert blk["n_rows_with_positives"] == ref["n_rows_with_positives"]
    for arm in ("W_cal", "N_cal", "W_raw", "N_raw"):
        assert blk["arms"][arm]["map_at_k"] == ref["arms"][arm]["map7"]
        assert blk["arms"][arm]["rare_tercile_recall_at_k"] == ref["arms"][arm]["rare_tercile_recall7"]


# (d) determinism --------------------------------------------------------------------------------------------------


def test_bootstrap_and_analysis_are_deterministic(lead):
    root, ids, res = lead
    again = fa.analyse_synthetic(root, ids, CKPT)
    assert json.dumps(again, sort_keys=True) == json.dumps(res, sort_keys=True)
    rng = np.random.default_rng(0)
    y = (rng.random((300, 9)) < 0.2).astype(np.int8)
    rare = fa.rare_tercile_mask(rng.random(9))
    rows = {c: {"cal": fa.row_metrics_k(y, rng.random((300, 9)), rare, 7), "raw": fa.row_metrics_k(y, rng.random((300, 9)), rare, 7), "n_dead": 0} for c in ("a", "b")}
    cl = np.arange(len(rows["a"]["cal"]["ap"])) // 2
    one = fa.compare_pairs(rows, {"p": ("a", "b")}, cl)
    assert one == fa.compare_pairs(rows, {"p": ("a", "b")}, cl)
    assert one != fa.compare_pairs(rows, {"p": ("a", "b")}, cl, seed=7)


# (e) the plan guard -----------------------------------------------------------------------------------------------


def test_guard_refuses_an_absent_or_uncommitted_plan(tmp_path):
    assert dict(fa._guard_cases(tmp_path)) == {
        "absent": True,
        "untracked": True,
        "staged, not committed": True,
        "committed": False,
        "committed, then edited": True,
    }


def test_guard_of_prereg_v5_is_not_met_by_prereg_v4(tmp_path):
    """--plan prereg/PREREG_v5_factorial.md: refused while that file is absent (PREREG_v4 committed beside it),
    untracked, staged or edited; accepted once committed."""
    assert fa.PLAN_V5 == "prereg/PREREG_v5_factorial.md" and fa.PLANS == (fa.PLAN, fa.PLAN_V5, fa.PLAN_V6, fa.PLAN_V8, fa.PLAN_V9, fa.PLAN_V11, fa.PLAN_V12, fa.PLAN_V13, fa.PLAN_V15)
    assert dict(fa._guard_cases(tmp_path, fa.PLAN_V5)) == {
        "absent": True,
        "untracked": True,
        "staged, not committed": True,
        "committed": False,
        "committed, then edited": True,
    }


# (A) descriptive secondary metrics --------------------------------------------------------------------------------


def test_secondary_metrics_match_a_hand_computation_and_tail_utility():
    import tail_utility
    from run_experiment import map_at_k

    y, s, inv_prop, k, exp = fa.hand_example_secondary()
    prim = fa.row_metrics_k(y, s, np.zeros(y.shape[1]), k)
    got = fa.secondary_row_metrics(y, s, inv_prop, k, prim)
    for m in fa.SECONDARY:
        assert float(got[m].mean()) == pytest.approx(exp[m], abs=1e-12), m
    rows = np.flatnonzero(y.sum(1) > 0)
    prec, psp = tail_utility.row_prec_psp(y, s, inv_prop, rows, k)
    assert np.array_equal(got["psp_at_k"], psp) and np.array_equal(got["p_at_k"], prec)
    assert np.allclose(got["p_at_k"], prim["p"], rtol=0, atol=1e-15)
    for kk in fa.SECONDARY_MAP_KS:
        assert float(got[f"map_at_{kk}"].mean()) == pytest.approx(map_at_k(y, s, min(kk, y.shape[1])), abs=1e-15)
    assert fa.secondary_k(k, y.shape[1]) == {"map_at_3": 3, "map_at_5": 5, "map_at_10": 6, "ndcg_at_k": 3, "p_at_k": 3, "psp_at_k": 3}


def test_ndcg_and_p_at_k7_equal_the_registered_ones():
    rng = np.random.default_rng(5)
    y = (rng.random((300, 15)) < 0.15).astype(np.int8)
    s = rng.random((300, 15)).astype(np.float32)
    ref = capsel_draws.row_metrics(y, s, np.zeros(15))
    got = fa._row_metrics_general(y, s, np.zeros(15), 7)
    assert np.allclose(got["ndcg"], ref["ndcg"], rtol=0, atol=1e-15) and np.array_equal(got["p"], ref["p"])


def test_secondary_metrics_are_computed_on_the_calibrated_arms_with_the_prior_meta_propensities(lead):
    import tail_utility
    from run_experiment import map_at_k

    root, _, res = lead
    blk = res["full_data_reference"]["Bstar"]["w"]["own"]["secondary_metrics"]
    meta = json.loads((root / "fx_n_cinf_full" / "run_meta.json").read_text(encoding="utf-8"))
    n_pos = np.array([d["n_pos"] for d in meta["per_label"]], dtype=np.float64)
    inv_prop = 1.0 / tail_utility.propensity(n_pos, meta["n_train"])
    prior = n_pos / meta["n_train"]
    for side, cell in (("weighted", root / "fx_w_c2_full" / "T120"), ("twin", root / "fx_n_c1_full" / "T240")):
        a = capsel_draws.load(cell)
        cal, _ = capsel_draws.calibrate(a["p_va"], a["Y_va"], a["p_te"], prior)
        y = a["Y_te"]
        rows = np.flatnonzero(y.sum(1) > 0)
        prec, psp = tail_utility.row_prec_psp(y, cal, inv_prop, rows, 7)
        reg = capsel_draws.row_metrics(y, cal, np.zeros(y.shape[1]))
        direct = {"map_at_3": map_at_k(y, cal, 3), "map_at_5": map_at_k(y, cal, 5), "map_at_10": map_at_k(y, cal, 10), "ndcg_at_k": float(reg["ndcg"].mean()), "p_at_k": float(prec.mean()), "psp_at_k": float(psp.mean())}
        for m in fa.SECONDARY:
            assert blk[m][side] == pytest.approx(direct[m], abs=1e-15), (side, m)
    for m in fa.SECONDARY:
        assert blk[m]["delta"] == pytest.approx(blk[m]["twin"] - blk[m]["weighted"], abs=1e-12)


def test_secondary_summary_counts_on_constructed_draws():
    map_pts = [0.02, 0.01, -0.03, 0.0, 0.04]
    deltas = [0.5, -0.1, -0.2, 0.3, 0.0]
    blocks = {f"h{i}": {"delta_map": {"point": mp}, "secondary_metrics": {m: {"delta": dv} for m in fa.SECONDARY}} for i, (mp, dv) in enumerate(zip(map_pts, deltas))}
    out = fa.secondary_summary(blocks)["psp_at_k"]
    # signs (MAP, metric): (+,+) agree, (+,-) no, (-,-) agree, (0,+) no, (+,0) no
    assert out["n_sign_agrees_with_map"] == 2
    assert (out["n_positive"], out["n_negative"], out["n_draws"]) == (2, 2, 5)
    assert (out["min"], out["median"], out["max"]) == (-0.2, 0.0, 0.5)
    assert out["per_draw"] == {f"h{i}": v for i, v in enumerate(deltas)}
    assert fa.secondary_summary({})["map_at_3"] == {"per_draw": {}, "n_draws": 0, "min": None, "median": None, "max": None, "n_positive": 0, "n_negative": 0, "n_sign_agrees_with_map": 0}


def test_secondary_block_is_descriptive_and_its_counts_follow_the_draws(lead):
    _, _, res = lead
    sec = res["secondary_metrics"]
    assert sec["label"] == "descriptive; no decision" and res["rules"]["secondary_metrics"].startswith("descriptive; no decision")
    assert sec["k"] == {"map_at_3": 3, "map_at_5": 5, "map_at_10": 10, "ndcg_at_k": 7, "p_at_k": 7, "psp_at_k": 7}
    for b, a, c in cells():
        for m in fa.SECONDARY:
            s = sec["by_comparison"][b][a][c][m]
            assert not {"ci95", "ci90", "boot_se", "decision", "category"} & set(s)
            per = {d: res["per_draw"][d][b][a][c]["secondary_metrics"][m]["delta"] for d in res["draws"]}
            assert s["per_draw"] == per
            signs = [(np.sign(per[d]), np.sign(res["per_draw"][d][b][a][c]["delta_map"]["point"])) for d in per]
            assert s["n_sign_agrees_with_map"] == sum(x == z for x, z in signs)
            assert s["n_positive"] == sum(v > 0 for v in per.values()) and s["n_negative"] == sum(v < 0 for v in per.values())
            assert (s["min"], s["max"]) == (min(per.values()), max(per.values()))


# (B) fixed-cell mode ----------------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def flat(tmp_path_factory):
    root = tmp_path_factory.mktemp("fx_flat") / "flat"
    return root, fa.write_synthetic_flat(root, "twin_lead")


def test_fixed_mode_on_a_flat_layout_reproduces_the_planted_twin_lead_as_R1(flat):
    root, ids = flat
    assert (root / "fx_w0_cinf_h3" / "predictions.npz").is_file() and not any((root / "fx_w0_cinf_h3").glob("T*"))
    res = fa.analyse_synthetic_fixed(root, ids)
    assert res["mode"] == "fixed" and "selection" not in res and res["layout"] == "flat"
    assert list(res["summaries"]) == ["fixed"] and list(res["summaries"]["fixed"]) == ["w0"] and list(res["summaries"]["fixed"]["w0"]) == ["own"]
    assert res["compared_cells"] == {"fixed": {"w0": {"own": {"weighted": "fx_w0_cinf_{draw}", "twin": "fx_n_cinf_{draw}"}}}}
    for metric in fa.METRICS:
        assert res["summaries"]["fixed"]["w0"]["own"][metric]["decision"]["category"] == fa.recategorize(res, "fixed", "w0", "own", metric)
    assert res["summaries"]["fixed"]["w0"]["own"]["map_at_k"]["decision"]["category"].startswith("R1")
    assert len(res["decisions"]) == 2 and res["missing_cells"] == []
    ref = res["full_data_reference"]["fixed"]["w0"]["own"]
    assert (ref["weighted"], ref["twin"]) == ("weighted_bfa0", "unweighted") and ref["delta_map"]["point"] > 0
    assert set(res["secondary_metrics"]["by_comparison"]["fixed"]["w0"]["own"]) == set(fa.SECONDARY)
    assert res["bootstrap"]["unit"] == "customer (te_ncodpers)"
    # the reference is skipped without --fixed-reference; the draws do not change
    no_ref = fa.analyse_synthetic_fixed(root, ids, with_reference=False)
    assert no_ref["full_data_reference"] == {"note": "not computed: no full-data reference was given"}
    assert no_ref["per_draw"] == res["per_draw"] and no_ref["summaries"] == res["summaries"]
    # every weighted arm given is compared with the twin
    both = fa.analyse_synthetic_fixed(root, ids, arms=("w", "w0", "n"))
    assert list(both["summaries"]["fixed"]) == ["w", "w0"] and len(both["decisions"]) == 4
    assert all(both["summaries"]["fixed"][a]["own"]["map_at_k"]["decision"]["category"].startswith("R1") for a in ("w", "w0"))
    assert both["per_draw"]["h2"]["fixed"]["w0"]["own"] == res["per_draw"]["h2"]["fixed"]["w0"]["own"]


def test_fixed_mode_equals_the_selection_modes_same_config_comparison(lead):
    root, ids, res = lead
    fixed = fa.analyse_fixed("synthetic_fixed_T", root, root / "fx_n_cinf_full" / "run_meta.json", ids, 7, fa.EPS_MAP, 0.01, list(fa.DRAWS_DEFAULT),
                             {"w": "fx_w_c2_{draw}", "n": "fx_n_c2_{draw}"}, {"w": "fx_w_c2_full", "n": "fx_n_c2_full"}, flat=False, checkpoint=120)
    assert fixed["layout"] == "T120"
    for d in fa.DRAWS_DEFAULT:
        assert fixed["per_draw"][d]["fixed"]["w"]["own"] == res["per_draw"][d]["Bstar"]["w"]["same_config"]
    assert fixed["full_data_reference"]["fixed"]["w"]["own"] == res["full_data_reference"]["Bstar"]["w"]["same_config"]
    assert fixed["summaries"]["fixed"]["w"]["own"] == res["summaries"]["Bstar"]["w"]["same_config"]
    assert fixed["secondary_metrics"]["by_comparison"]["fixed"]["w"]["own"] == res["secondary_metrics"]["by_comparison"]["Bstar"]["w"]["same_config"]


def _reference_elsewhere(root: Path, base: Path) -> tuple[Path, Path]:
    """Copies of the flat reference arms in two other directories, as on the workstation holding Instacart."""
    w0 = base / "outputs_capsel_draws" / "weighted_bfa0"
    n = base / "outputs_matched_pair" / "unweighted"
    for src, dst in ((root / "weighted_bfa0", w0), (root / "unweighted", n)):
        shutil.copytree(src, dst)
    return w0, n


def test_fixed_reference_accepts_config_names_and_directory_paths(flat, tmp_path, monkeypatch):
    root, ids = flat
    by_name = fa.analyse_synthetic_fixed(root, ids)
    w0_dir, n_dir = _reference_elsewhere(root, tmp_path / "I")
    prior = root / "unweighted" / "run_meta.json"
    fixed = {"w0": fa.FLAT_TEMPLATES["w0"], "n": fa.FLAT_TEMPLATES["n"]}
    monkeypatch.chdir(tmp_path / "I")
    forms = {
        "absolute paths": {"w0": str(w0_dir), "n": str(n_dir)},
        "absolute path and a relative path with a separator": {"w0": str(w0_dir), "n": "outputs_matched_pair/unweighted"},
        "absolute path and a config name under --arrays": {"w0": str(w0_dir), "n": "unweighted"},
    }
    for form, ref in forms.items():
        res = fa.analyse_fixed("synthetic_paths", root, prior, ids, 7, fa.EPS_MAP, 0.01, list(fa.DRAWS_DEFAULT), fixed, ref, flat=True)
        got, exp = res["full_data_reference"]["fixed"]["w0"]["own"], by_name["full_data_reference"]["fixed"]["w0"]["own"]
        assert {k: v for k, v in got.items() if k not in ("weighted", "twin")} == {k: v for k, v in exp.items() if k not in ("weighted", "twin")}, form
        assert got["weighted"] == "outputs_capsel_draws/weighted_bfa0", form
        assert got["twin"] == ("unweighted" if ref["n"] == "unweighted" else "outputs_matched_pair/unweighted"), form
        assert res["per_draw"] == by_name["per_draw"] and res["summaries"] == by_name["summaries"], form
        assert str(tmp_path) not in json.dumps(res) and str(tmp_path).replace("\\", "/") not in json.dumps(res), form
    assert fa.is_path_ref(str(w0_dir)) and fa.is_path_ref("a/b") and fa.is_path_ref("a\\b") and not fa.is_path_ref("weighted_bfa0")
    with pytest.raises(SystemExit):  # two references that would be recorded under one name
        fa.check_fixed(fixed, {"w0": str(w0_dir), "n": str(tmp_path / "x" / "outputs_capsel_draws" / "weighted_bfa0")}, True, None)


def test_fixed_mode_command_line_end_to_end(flat, tmp_path, monkeypatch):
    """The documented fixed-mode command line on the synthetic flat layout, with the reference arms in two other
    directories. The plan guard and provenance are stubbed and the invocation log goes to a temporary file: the
    tracked log is never written by a test."""
    root, ids = flat
    w0_dir, n_dir = _reference_elsewhere(root, tmp_path / "I")
    out = tmp_path / "instacart_factorial.json"
    log = tmp_path / "invocations.log"
    monkeypatch.setattr(fa, "LOG", log)
    guarded, recorded = [], []
    monkeypatch.setattr(fa, "plan_guard", lambda plan=fa.PLAN: guarded.append(plan) or {"path": plan, "commit": "stub", "sha256": "stub"})
    monkeypatch.setattr(fa, "provenance", lambda *a, **k: recorded.append(k["plan"]) or {"stub": True})
    argv = ["factorial_analysis.py", "--setting", "instacart", "--arrays", str(root), "--prior-meta", str(n_dir / "run_meta.json"),
            "--fixed", "w0=fx_w0_cinf_{draw},n=fx_n_cinf_{draw}", "--flat-layout", "--fixed-reference", f"w0={w0_dir},n={n_dir}",
            "--customer-ids", str(ids), "--eps-rare", "0.01", "--machine-code", "A", "--out", str(out)]
    monkeypatch.setattr(sys, "argv", argv)
    fa.main()
    res = json.loads(out.read_text(encoding="utf-8"))
    assert res["summaries"]["fixed"]["w0"]["own"]["map_at_k"]["decision"]["category"].startswith("R1")
    assert res["per_draw"] == json.loads(json.dumps(fa.analyse_synthetic_fixed(root, ids)["per_draw"]))
    assert res["fixed_reference"] == {"w0": "outputs_capsel_draws/weighted_bfa0", "n": "outputs_matched_pair/unweighted"}
    # the default plan is PREREG_v4: guarded, recorded, and the log line exactly as before --plan existed
    assert guarded == recorded == [fa.PLAN] and res["plan"]["path"] == fa.PLAN
    text = log.read_text(encoding="utf-8")
    assert text.splitlines()[-1].split(" ", 1)[1] == (
        "setting=instacart out=instacart_factorial.json eps_map=0.005 eps_rare=0.01 fixed=w0=fx_w0_cinf_{draw},n=fx_n_cinf_{draw} "
        "flat=True checkpoint=None reference=w0=outputs_capsel_draws/weighted_bfa0,n=outputs_matched_pair/unweighted"
    )
    assert str(tmp_path) not in text
    for extra in (["--selection-only"], ["--fixed-checkpoint", "60"]):  # no selection in the fixed mode; flat has no T<k>
        monkeypatch.setattr(sys, "argv", argv + extra)
        with pytest.raises(SystemExit):
            fa.main()
    no_prior = [a for i, a in enumerate(argv) if a != "--prior-meta" and (i == 0 or argv[i - 1] != "--prior-meta")]
    monkeypatch.setattr(sys, "argv", no_prior)
    with pytest.raises(SystemExit):  # the fixed mode needs --prior-meta
        fa.main()


def test_fixed_mode_with_both_weighted_arms_and_three_reference_paths(flat, tmp_path, monkeypatch):
    """PREREG_v5 on Instacart: W (default start) and W0 against the twin on the same five draws, flat layout, with the
    full-data references given as paths in two directories (W and N the released pair, W0 the capsel draw's
    weighted_bfa0). The command line of the plan, the plan guard and provenance stubbed, the log in a temporary file."""
    root, ids = flat
    base = tmp_path / "I"
    refs = {"w": base / "outputs_matched_pair" / "weighted", "w0": base / "outputs_capsel_draws" / "weighted_bfa0", "n": base / "outputs_matched_pair" / "unweighted"}
    for arm, dst in refs.items():
        shutil.copytree(root / fa.FLAT_REFERENCE[arm], dst)
    out = tmp_path / "instacart_factorial.json"
    log = tmp_path / "invocations.log"
    monkeypatch.setattr(fa, "LOG", log)
    guarded, recorded = [], []
    monkeypatch.setattr(fa, "plan_guard", lambda plan=fa.PLAN: guarded.append(plan) or {"path": plan, "commit": "stub", "sha256": "stub"})
    monkeypatch.setattr(fa, "provenance", lambda *a, **k: recorded.append(k["plan"]) or {"stub": True})
    fixed = "w=fx_w_cinf_{draw},w0=fx_w0_cinf_{draw},n=fx_n_cinf_{draw}"
    argv = ["factorial_analysis.py", "--setting", "instacart", "--arrays", str(root), "--prior-meta", str(refs["n"] / "run_meta.json"),
            "--fixed", fixed, "--flat-layout", "--fixed-reference", ",".join(f"{a}={p}" for a, p in refs.items()),
            "--customer-ids", str(ids), "--eps-rare", "0.02", "--machine-code", "A", "--out", str(out), "--plan", "prereg/PREREG_v5_factorial.md"]
    monkeypatch.setattr(sys, "argv", argv)
    fa.main()
    res = json.loads(out.read_text(encoding="utf-8"))
    # PREREG_v5 is guarded, recorded in the output and the provenance, and logged
    assert guarded == recorded == ["prereg/PREREG_v5_factorial.md"] and res["plan"]["path"] == "prereg/PREREG_v5_factorial.md"
    assert log.read_text(encoding="utf-8").splitlines()[-1].endswith(" plan=prereg/PREREG_v5_factorial.md")
    assert res["mode"] == "fixed" and res["arms"] == {"weighted": ["w", "w0"], "twin": "n"} and res["layout"] == "flat"
    assert res["compared_cells"] == {"fixed": {a: {"own": {"weighted": f"fx_{a}_cinf_{{draw}}", "twin": "fx_n_cinf_{draw}"}} for a in ("w", "w0")}}
    assert res["fixed_reference"] == {"w": "outputs_matched_pair/weighted", "w0": "outputs_capsel_draws/weighted_bfa0", "n": "outputs_matched_pair/unweighted"}
    for a, name in (("w", "outputs_matched_pair/weighted"), ("w0", "outputs_capsel_draws/weighted_bfa0")):
        ref = res["full_data_reference"]["fixed"][a]["own"]
        assert (ref["weighted"], ref["twin"]) == (name, "outputs_matched_pair/unweighted") and ref["delta_map"]["point"] > 0
        for metric in fa.METRICS:
            assert res["summaries"]["fixed"][a]["own"][metric]["decision"]["category"] == fa.recategorize(res, "fixed", a, "own", metric)
        assert res["summaries"]["fixed"][a]["own"]["map_at_k"]["decision"]["category"].startswith("R1")
        assert set(res["secondary_metrics"]["by_comparison"]["fixed"][a]["own"]) == set(fa.SECONDARY)
    assert len(res["decisions"]) == 4 and res["missing_cells"] == []
    # the same numbers as with the references given by config name under --arrays
    by_name = json.loads(json.dumps(fa.analyse_fixed("instacart", root, root / "unweighted" / "run_meta.json", ids, 7, fa.EPS_MAP, 0.02, list(fa.DRAWS_DEFAULT),
                                                     {a: fa.FLAT_TEMPLATES[a] for a in fa.ARMS}, dict(fa.FLAT_REFERENCE), flat=True)))
    assert res["per_draw"] == by_name["per_draw"] and res["summaries"] == by_name["summaries"]
    for a in ("w", "w0"):
        strip = lambda blk: {k: v for k, v in blk.items() if k not in ("weighted", "twin")}  # noqa: E731
        assert strip(res["full_data_reference"]["fixed"][a]["own"]) == strip(by_name["full_data_reference"]["fixed"][a]["own"])
    # W0's comparison is unchanged by adding W
    two = json.loads(json.dumps(fa.analyse_synthetic_fixed(root, ids, eps_rare=0.02)))
    for d in fa.DRAWS_DEFAULT:
        assert res["per_draw"][d]["fixed"]["w0"] == two["per_draw"][d]["fixed"]["w0"]
    assert res["summaries"]["fixed"]["w0"] == two["summaries"]["fixed"]["w0"]
    text = log.read_text(encoding="utf-8")
    assert f"fixed={fixed} flat=True" in text and str(tmp_path) not in text
    assert "reference=w=outputs_matched_pair/weighted,w0=outputs_capsel_draws/weighted_bfa0,n=outputs_matched_pair/unweighted" in text


def test_plan_option_accepts_the_two_registrations_and_bookmarks_needs_prereg_v5(tmp_path, monkeypatch):
    monkeypatch.setattr(fa, "LOG", tmp_path / "invocations.log")
    monkeypatch.setattr(fa, "plan_guard", lambda plan=fa.PLAN: pytest.fail("refused before the guard"))
    base = ["factorial_analysis.py", "--arrays", str(tmp_path), "--eps-rare", "0.02", "--machine-code", "A", "--out", str(tmp_path / "o.json")]
    for extra in (["--setting", "mulan_bookmarks"], ["--setting", "mulan_bookmarks", "--plan", fa.PLAN], ["--setting", "mulan_enron", "--plan", "prereg/PREREG_v6.md"]):
        monkeypatch.setattr(sys, "argv", base + extra)
        with pytest.raises(SystemExit):
            fa.main()
    assert not (tmp_path / "invocations.log").exists()  # refused by the argument checks, before the log


@pytest.mark.parametrize(
    "fixed, reference, flat_layout, checkpoint",
    [
        ({"w0": "fx_w0_cinf_{draw}"}, None, True, None),  # no twin
        ({"n": "fx_n_cinf_{draw}"}, None, True, None),  # no weighted arm
        ({"x": "a_{draw}", "n": "fx_n_cinf_{draw}"}, None, True, None),  # unknown arm
        ({"w0": "fx_w0_cinf_h0", "n": "fx_n_cinf_{draw}"}, None, True, None),  # template without {draw}
        ({"w0": "fx_w0_cinf_{draw}", "n": "fx_n_cinf_{draw}"}, {"n": "unweighted"}, True, None),  # reference arms differ
        ({"w0": "fx_w0_cinf_{draw}", "n": "fx_n_cinf_{draw}"}, None, False, None),  # T layout without a checkpoint
        ({"w0": "fx_w0_cinf_{draw}", "n": "fx_n_cinf_{draw}"}, None, True, 60),  # flat layout with a checkpoint
    ],
)
def test_fixed_mode_refuses_malformed_arguments(fixed, reference, flat_layout, checkpoint):
    with pytest.raises(SystemExit):
        fa.check_fixed(fixed, reference, flat_layout, checkpoint)


# PREREG_v6 (written before that plan is registered) ------------------------------------------------------------------


def _v6_root(lead_root: Path, base: Path) -> Path:
    """A PREREG_v6 output root holding only the weighted arms, named fx_wh_* / fx_w0h_*: synthetic copies of the
    lead fixture's fx_w_* / fx_w0_*, so that the mapped analysis must reproduce PREREG_v4's numbers exactly."""
    v6 = base / "v6_root"
    for src in lead_root.iterdir():
        if src.is_dir() and src.name.startswith(("fx_w_", "fx_w0_")):
            arm = src.name.split("_")[1]
            shutil.copytree(src, v6 / src.name.replace(f"fx_{arm}_", "fx_wh_" if arm == "w" else "fx_w0h_", 1))
    return v6


def test_v6_milder_weight_reads_the_weighted_arms_and_the_twin_from_two_roots(lead, tmp_path, monkeypatch):
    root, ids, res = lead
    v6 = _v6_root(root, tmp_path)
    assert not any(p.name.startswith("fx_n_") for p in v6.iterdir())  # the twin is only in PREREG_v4's root
    direct = fa.analyse("santander_lgbm_mild", v6, root / "fx_n_cinf_full" / "run_meta.json", ids, 7, CKPT, fa.EPS_MAP, 0.01, list(fa.DRAWS_DEFAULT),
                        arm_names={"w": "wh", "w0": "w0h"}, twin_arrays=root)
    # the roles keep their keys and every number equals PREREG_v4's analysis of the same arrays
    for key in ("selection", "per_draw", "summaries", "sign_agreement", "decisions", "full_data_reference"):
        strip = lambda x: json.loads(json.dumps(x).replace("fx_wh_", "fx_w_").replace("fx_w0h_", "fx_w0_"))  # noqa: E731
        assert strip(direct[key]) == json.loads(json.dumps(res[key])), key
    assert direct["compared_cells"]["Bstar"]["w"]["own"] == {"weighted": "fx_wh_c2_{draw}/T120", "twin": "fx_n_c1_{draw}/T240"}
    assert direct["arm_configs"] == {"w": "fx_wh_c{cap}_{draw}", "w0": "fx_w0h_c{cap}_{draw}", "n": "fx_n_c{cap}_{draw}"}
    assert direct["arrays_roots"] == {"w": f"{tmp_path.name}/v6_root", "w0": f"{tmp_path.name}/v6_root", "n": f"{root.parent.name}/{root.name}"}
    assert all(name.startswith(("fx_wh_", "fx_w0h_", "fx_n_")) for name in direct["inputs"]["arrays_content_sha256"])
    # PREREG_v4's analysis records neither field
    assert "arm_configs" not in res and "arrays_roots" not in res and "run_meta_check" not in res
    # the arms' library versions and thread settings against the twin's (reported, not refused)
    assert direct["run_meta_check"] == {"fields": list(fa.RUN_SETTINGS), "twin_reference": "fx_n_cinf_full", "n_compared": 12, "mismatches": []}
    meta_p = v6 / "fx_w0h_c2_full" / "run_meta.json"
    meta = json.loads(meta_p.read_text(encoding="utf-8"))
    meta_p.write_text(json.dumps({**meta, "provenance": {"versions": {"lightgbm": "9.9"}, "omp_num_threads": "20"}}), encoding="utf-8")
    check = fa.run_meta_check({"w": v6, "w0": v6, "n": root}, {"w": "wh", "w0": "w0h", "n": "n"})
    assert check["mismatches"] == [{"config": "fx_w0h_c2_full", "field": "versions", "weighted": {"lightgbm": "9.9"}, "twin": None},
                                   {"config": "fx_w0h_c2_full", "field": "omp_num_threads", "weighted": "20", "twin": None}]
    meta_p.write_text(json.dumps(meta), encoding="utf-8")
    # the command line: --plan PREREG_v6 --arms wh,w0h --twin-arrays <PREREG_v4 root>
    out, log = tmp_path / "santander_lgbm_mild_factorial.json", tmp_path / "invocations.log"
    guarded, recorded = [], []
    monkeypatch.setattr(fa, "LOG", log)
    monkeypatch.setattr(fa, "plan_guard", lambda plan=fa.PLAN: guarded.append(plan) or {"path": plan, "commit": "stub", "sha256": "stub"})
    monkeypatch.setattr(fa, "provenance", lambda *a, **k: recorded.append(k["plan"]) or {"stub": True})
    argv = ["factorial_analysis.py", "--setting", "santander_lgbm_mild", "--arrays", str(v6), "--twin-arrays", str(root), "--arms", "wh,w0h",
            "--customer-ids", str(ids), "--checkpoints", ",".join(map(str, CKPT)), "--eps-rare", "0.01", "--machine-code", "B", "--out", str(out),
            "--plan", "prereg/PREREG_v6_factorial.md"]
    monkeypatch.setattr(sys, "argv", argv)
    fa.main()
    got = json.loads(out.read_text(encoding="utf-8"))
    assert guarded == recorded == [fa.PLAN_V6] and got["plan"]["path"] == fa.PLAN_V6
    assert got["per_draw"] == json.loads(json.dumps(direct["per_draw"])) and got["arm_configs"] == direct["arm_configs"]
    assert got["inputs"]["prior_meta"]["file"] == "fx_n_cinf_full/run_meta.json"  # from the twin's root by default
    line = log.read_text(encoding="utf-8").splitlines()[-1]
    assert line.endswith(f" plan=prereg/PREREG_v6_factorial.md arms=wh,w0h twin_arrays={root.parent.name}/{root.name}") and str(tmp_path) not in line


def test_v6_instacart_w0_against_n0_in_the_fixed_mode(flat, tmp_path, monkeypatch):
    """W0 (fx_w0_cinf_{draw}) against N0 (fx_n0_cinf_{draw}, the twin role) in one Instacart root, flat layout, no
    full-data reference (N0 has none): N0's arrays here are copies of the twin's, so the numbers equal PREREG_v4's
    W0-against-N analysis of the same draws."""
    root, ids = flat
    one = tmp_path / "instacart_root"
    shutil.copytree(root, one)
    for d in fa.DRAWS_DEFAULT:
        shutil.copytree(one / f"fx_n_cinf_{d}", one / f"fx_n0_cinf_{d}")
        shutil.rmtree(one / f"fx_n_cinf_{d}")
    out, log = tmp_path / "instacart_n0_factorial.json", tmp_path / "invocations.log"
    guarded = []
    monkeypatch.setattr(fa, "LOG", log)
    monkeypatch.setattr(fa, "plan_guard", lambda plan=fa.PLAN: guarded.append(plan) or {"path": plan, "commit": "stub", "sha256": "stub"})
    monkeypatch.setattr(fa, "provenance", lambda *a, **k: {"stub": True})
    argv = ["factorial_analysis.py", "--setting", "instacart_n0", "--arrays", str(one), "--prior-meta", str(one / "unweighted" / "run_meta.json"),
            "--fixed", "w0=fx_w0_cinf_{draw},n=fx_n0_cinf_{draw}", "--flat-layout", "--customer-ids", str(ids), "--eps-rare", "0.02",
            "--machine-code", "A", "--out", str(out), "--plan", "prereg/PREREG_v6_factorial.md"]
    monkeypatch.setattr(sys, "argv", argv)
    fa.main()
    res = json.loads(out.read_text(encoding="utf-8"))
    assert guarded == [fa.PLAN_V6] and res["plan"]["path"] == fa.PLAN_V6 and res["mode"] == "fixed"
    assert res["compared_cells"] == {"fixed": {"w0": {"own": {"weighted": "fx_w0_cinf_{draw}", "twin": "fx_n0_cinf_{draw}"}}}}
    assert res["full_data_reference"] == {"note": "not computed: no full-data reference was given"}
    v4 = json.loads(json.dumps(fa.analyse_synthetic_fixed(root, ids, eps_rare=0.02, with_reference=False)))
    assert json.loads(json.dumps(res["per_draw"]).replace("fx_n0_", "fx_n_")) == v4["per_draw"] and res["summaries"] == v4["summaries"]
    assert log.read_text(encoding="utf-8").splitlines()[-1].endswith(" plan=prereg/PREREG_v6_factorial.md")


def test_v6_arguments_are_refused_outside_their_plan(tmp_path, monkeypatch):
    monkeypatch.setattr(fa, "LOG", tmp_path / "invocations.log")
    monkeypatch.setattr(fa, "plan_guard", lambda plan=fa.PLAN: pytest.fail("refused before the guard"))
    base = ["factorial_analysis.py", "--setting", "mulan_enron_mild", "--arrays", str(tmp_path), "--eps-rare", "0.02", "--machine-code", "A", "--out", str(tmp_path / "o.json")]
    v6 = ["--plan", fa.PLAN_V6]
    for extra in (["--arms", "wh,w0h"],  # the PREREG_v4 plan
                  [*v6],  # PREREG_v6 in the selection mode without --arms
                  [*v6, "--arms", "w0h,wh"], [*v6, "--arms", "wh"], [*v6, "--arms", "w,w0"],  # not the registered mapping
                  [*v6, "--twin-arrays", str(tmp_path)],  # --twin-arrays without --arms
                  [*v6, "--arms", "wh,w0h", "--fixed", "w0=a_{draw},n=b_{draw}", "--flat-layout", "--prior-meta", str(tmp_path / "m.json")]):  # --arms in the fixed mode
        monkeypatch.setattr(sys, "argv", base + extra)
        with pytest.raises(SystemExit):
            fa.main()
    assert not (tmp_path / "invocations.log").exists()


# PREREG_v11: a role played by another arm from its own root -----------------------------------------------------------


def _copy_as(src_root: Path, dst_root: Path, arm: str, new_arm: str) -> None:
    for d in src_root.glob(f"fx_{arm}_c*"):
        shutil.copytree(d, dst_root / d.name.replace(f"fx_{arm}_", f"fx_{new_arm}_", 1))


def test_v11_roles_read_n0_from_its_own_root_and_select_it_like_the_twin(lead, tmp_path):
    root, ids, res = lead
    n0_root = tmp_path / "n0"
    _copy_as(root, n0_root, "n", "n0")  # an N0 identical to N: every number must equal the plain analysis
    prior = root / "fx_n_cinf_full" / "run_meta.json"
    got = fa.analyse(res["setting"], root, prior, ids, 7, CKPT, fa.EPS_MAP, res["eps"]["rare_tercile_recall_at_k"], list(res["draws"]),
                     arm_names={"n": "n0"}, role_arrays={"n": n0_root})
    assert got["selection"] == res["selection"]
    assert got["arm_configs"]["n"] == "fx_n0_c{cap}_{draw}" and got["arrays_roots"]["n"].endswith("n0")
    assert got["compared_cells"]["Bstar"]["w"]["own"]["twin"] == res["compared_cells"]["Bstar"]["w"]["own"]["twin"].replace("fx_n_", "fx_n0_")
    for b, a, c in cells():
        for metric in fa.METRICS:
            assert got["summaries"][b][a][c][metric]["decision"] == res["summaries"][b][a][c][metric]["decision"], (b, a, c, metric)


def test_v11_roles_let_n0_play_a_weighted_role_against_n(lead, tmp_path):
    root, ids, res = lead
    n0_root = tmp_path / "n0w"
    _copy_as(root, n0_root, "w0", "n0")  # N0 := a copy of W0 playing the role w0: equal to the plain analysis
    prior = root / "fx_n_cinf_full" / "run_meta.json"
    got = fa.analyse(res["setting"], root, prior, ids, 7, CKPT, fa.EPS_MAP, res["eps"]["rare_tercile_recall_at_k"], list(res["draws"]),
                     arm_names={"w0": "n0"}, role_arrays={"w0": n0_root})
    assert got["selection"] == res["selection"]
    for b, a, c in cells():
        assert got["summaries"][b][a][c]["map_at_k"]["decision"] == res["summaries"][b][a][c]["map_at_k"]["decision"]
