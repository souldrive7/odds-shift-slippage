"""Tests of code/factorial_analysis.py (FACTORIAL_SPEC 2026-09-24) on synthetic arrays only.

Written before prereg/PREREG_v4_factorial.md was registered. Every array is built in a temporary directory with the
spec's layout and names (fx_{arm}_c{cap}_{draw}/T{t}/predictions.npz, run_meta.json, a customer-id file); no real
prediction array or result file is read.
"""

from __future__ import annotations

import json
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
