"""Tests for the oddslip helpers (src/oddslip)."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

# release layout: src/oddslip
_ROOT = Path(__file__).resolve().parents[1]
for _cand in (_ROOT / "src", _ROOT / "code"):
    if (_cand / "oddslip").is_dir():
        sys.path.insert(0, str(_cand))
        break

from oddslip import (  # noqa: E402
    apply_selection,
    calibrate_per_label,
    elkan_inversion,
    map_at_k,
    odds_shift,
    predict_rank_loss,
    select_calibrator_cv,
)


def _synthetic(n=600, L=6, seed=0):
    rng = np.random.default_rng(seed)
    prior = np.array([0.30, 0.15, 0.08, 0.04, 0.02, 0.005])[:L]
    z = rng.normal(size=(n, L)) * 1.5 + np.log(prior / (1 - prior))
    p = 1 / (1 + np.exp(-z))
    y = (rng.random((n, L)) < p).astype(np.int8)
    return p, y, prior


def test_map_at_k_known_values():
    y = np.array([[1, 0, 0], [0, 1, 1], [0, 0, 0]])
    s = np.array([[0.9, 0.5, 0.1], [0.2, 0.9, 0.8], [0.5, 0.5, 0.5]])
    # row 1: AP = 1; row 2: hits at ranks 1 and 2 -> (1 + 1) / 2 = 1; row 3 has no positive -> excluded
    assert map_at_k(y, s, k=3) == pytest.approx(1.0)
    s2 = np.array([[0.1, 0.9, 0.5], [0.2, 0.9, 0.8], [0.5, 0.5, 0.5]])
    # row 1: the positive is at rank 3 -> AP = 1/3
    assert map_at_k(y, s2, k=3) == pytest.approx((1 / 3 + 1.0) / 2)


def test_odds_shift_inverts_and_common_weight_is_rank_neutral():
    p, y, _ = _synthetic()
    w = np.array([2.0, 10.0, 100.0, 1e3, 1e4, 1e5])
    q = odds_shift(p, w)
    assert np.allclose(elkan_inversion(q, w), p, atol=1e-9)
    common = odds_shift(p, np.full(6, 50.0))
    assert map_at_k(y, common, 3) == pytest.approx(map_at_k(y, p, 3))
    # a label-specific weight changes the ranking, and the what-if device reports that loss
    d = predict_rank_loss(p, w, y=y, k=3, p_weighted=q)
    assert d["predicted_loss"] > 0
    assert d["actual_loss"] == pytest.approx(
        d["predicted_loss"]
    )  # the ideal weighted model IS the what-if
    assert d["odds_shift_share"] == pytest.approx(1.0)


def test_calibrate_per_label_dead_label_policies_and_monotonicity():
    p, y, prior = _synthetic()
    cal, ev = np.arange(300), np.arange(300, 600)
    y_cal = y[cal].copy()
    y_cal[:, 5] = 0  # label 5 has no calibration positives -> dead
    with pytest.raises(ValueError):
        calibrate_per_label(p[cal], y_cal, p[ev], fallback="prior")  # prior must be explicit
    out_prior, info = calibrate_per_label(p[cal], y_cal, p[ev], prior, "prior")
    assert info["dead_labels"] == [5]
    assert np.allclose(out_prior[:, 5], prior[5])
    out_id, _ = calibrate_per_label(p[cal], y_cal, p[ev], prior, "identity")
    assert np.allclose(out_id[:, 5], p[ev, 5])
    out_ex, _ = calibrate_per_label(p[cal], y_cal, p[ev], prior, "exclude")
    assert np.all(np.isneginf(out_ex[:, 5]))
    for j in range(5):  # calibrated columns are monotone in the input
        order = np.argsort(p[ev, j])
        assert np.all(np.diff(out_prior[order, j]) >= -1e-12)
    # tau: a label with few positives is treated as dead when tau is at least that count
    y_cal[:, 4] = 0
    y_cal[:3, 4] = 1
    _, info_tau = calibrate_per_label(p[cal], y_cal, p[ev], prior, "prior", tau=3)
    assert set(info_tau["dead_labels"]) == {4, 5}


def test_select_calibrator_cv_is_deterministic_and_applies():
    p, y, prior = _synthetic(n=400)
    cal, ev = np.arange(200), np.arange(200, 400)
    sel1 = select_calibrator_cv(p[cal], y[cal], prior, k=3)
    sel2 = select_calibrator_cv(p[cal], y[cal], prior, k=3)
    assert sel1 == sel2
    assert set(sel1["oof_map"]) == {
        "per_label_tau0",
        "per_label_tau1",
        "per_label_tau2",
        "per_label_tau5",
        "per_label_tau10",
        "shared",
        "raw",
    }
    assert sel1["choice"] in ("per_label", "shared", "raw")
    out = apply_selection(sel1, p[cal], y[cal], p[ev], prior)
    assert out.shape == p[ev].shape
    assert np.isfinite(map_at_k(y[ev], out, 3))


def test_audit_tiers():
    import numpy as np
    from oddslip import audit

    rng = np.random.default_rng(0)
    n, L = 400, 6
    prev = np.array([0.3, 0.2, 0.1, 0.05, 0.02, 0.01])
    y = (rng.random((n, L)) < prev).astype(np.int8)
    y_cal = (rng.random((n, L)) < prev).astype(np.int8)
    y_cal[:, 5] = 0  # a label without calibration positives
    p_twin = np.clip(prev + 0.2 * y + 0.05 * rng.standard_normal((n, L)), 1e-4, 1 - 1e-4)
    w = (1 - prev) / prev
    p_weighted = np.where(rng.random((n, L)) < 0.1, 1.0, np.clip(p_twin * 3, 0, 0.999))
    r = audit(p_twin, w, y, p_weighted, p_twin, p_weighted, y_cal, prev, k=3, n_trees=60, learning_rate=0.05, cap=1.0, margin=0.005)
    t0, t1, t2 = r["tier0_no_training"], r["tier1_one_unweighted_fit"], r["tier2_matched_twin"]
    assert 0.05 < t0["share_of_weighted_scores_at_exactly_one"] < 0.15
    assert t0["labels_without_calibration_positives"] == 1
    assert t0["step_budget_T_eta_c"] == 3.0 and t0["labels_with_ln_w_beyond_the_budget"] == int((np.log(w) > 3.0).sum())
    assert abs(t1["promised_shift"] + t1["slippage"] - t1["raw_gap_twin_minus_weighted"]) < 1e-12
    assert t2["against_the_margin"] in ("twin ahead by more than the margin", "weighted arm ahead by more than the margin", "inside the margin")
    assert "tier2_matched_twin" not in audit(p_twin, w, y, p_weighted, k=3)  # without calibration inputs the third tier is not reported


def test_audit_pre_screen_and_score_level():
    import numpy as np
    from oddslip import audit

    rng = np.random.default_rng(1)
    n, L = 500, 5
    prev = np.array([0.3, 0.1, 0.03, 0.01, 0.002])
    y = (rng.random((n, L)) < prev).astype(np.int8)
    p_twin = np.clip(prev + 0.1 * y + 0.02 * rng.standard_normal((n, L)), 1e-4, 0.9)
    w = (1 - prev) / prev
    ln_w = np.log(w)
    z = np.log(p_twin) - np.log1p(-p_twin) + 0.5 * ln_w  # the weighted arm realizes half of every promise
    p_weighted = 1 / (1 + np.exp(-z))
    p_weighted[:25, 4] = 1.0  # censored cells of the rarest label
    d = audit(p_twin, w, y, p_weighted, k=3, n_trees=60, learning_rate=0.05, cap=0.7, start="default")
    ps = d["tier0_no_training"]["pre_screen"]
    assert ps["two_T_eta_c"] == 2 * 60 * 0.05 * 0.7
    assert ps["labels_whose_promise_exceeds_the_budget"] == [int(j) for j in np.flatnonzero(ln_w > 4.2)]
    wp = audit(p_twin, w, y, p_weighted, k=3, n_trees=60, learning_rate=0.05, cap=0.7, start="weighted_prior")
    assert wp["tier0_no_training"]["pre_screen"]["n_labels_in_I"] == 0
    sc = d["tier1_one_unweighted_fit"]["score_level"]
    assert all(abs(r - 0.5) < 1e-9 for r in sc["realized_share_by_label"])
    assert abs(sc["censored_share"] - 25 / (n * L)) < 1e-12
    assert sc["start_term_by_label"] == [float(v) for v in ln_w]
    card = audit(p_twin, w, y, p_weighted, k=3, n_trees=60, learning_rate=0.05, cap=0.7, start="default", card={"learner": "LightGBM"})["audit_card"]
    assert card["2_start_offset"] == "0" and card["stated_by_the_caller"] == {"learner": "LightGBM"} and abs(card["8_realized_share_median_over_labels"] - 0.5) < 1e-9
    try:
        audit(p_twin, w, start="prior")
    except ValueError:
        pass
    else:
        raise AssertionError("an unknown start must be refused")
