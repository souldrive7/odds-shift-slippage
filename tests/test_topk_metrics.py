"""Tests for code/topk_metrics.py: the new metrics share MAP@K's rows and tie order."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_ROOT / "code"))
for _cand in (_ROOT / "src", _ROOT / "code"):
    if (_cand / "oddslip").is_dir():
        sys.path.insert(0, str(_cand))
        break

from oddslip import map_at_k, select_calibrator_cv  # noqa: E402
from topk_metrics import metrics_at_k, row_metrics  # noqa: E402


def test_known_values():
    y = np.array([[1, 0, 0, 1], [0, 1, 1, 0], [0, 0, 0, 0]])
    s = np.array([[0.9, 0.5, 0.1, 0.4], [0.2, 0.9, 0.8, 0.1], [0.5, 0.5, 0.5, 0.5]])
    m = metrics_at_k(y, s, k=3)
    # row 1: hits at ranks 1 and 3 (2 positives): AP = (1 + 2/3)/2, P@3 = 2/3, R@3 = 1, NDCG = (1 + 1/log2(4)) / (1 + 1/log2(3))
    # row 2: hits at ranks 1 and 2: AP = 1, P@3 = 2/3, R@3 = 1, NDCG = 1; row 3 has no positive -> excluded
    ap1 = (1 + 2 / 3) / 2
    ndcg1 = (1 + 1 / np.log2(4)) / (1 + 1 / np.log2(3))
    assert m["map3"] == pytest.approx((ap1 + 1) / 2)
    assert m["prec3"] == pytest.approx(2 / 3)
    assert m["rec3"] == pytest.approx(1.0)
    assert m["ndcg3"] == pytest.approx((ndcg1 + 1) / 2)


def test_map_matches_map_at_k_with_ties_and_neg_inf():
    rng = np.random.default_rng(0)
    y = (rng.random((300, 12)) < 0.15).astype(np.int8)
    s = rng.random((300, 12))
    s[:, 3] = 1.0  # a saturated column: ties resolved by column index in both implementations
    s[:, 7] = -np.inf  # an excluded label
    s[:50] = 1.0  # fully tied rows
    for k in (1, 3, 7):
        assert metrics_at_k(y, s, k)[f"map{k}"] == map_at_k(y, s, k)
    r = row_metrics(y, s, 7)
    assert len(r["map"]) == int((y.sum(1) > 0).sum())
    assert np.all((r["prec"] >= 0) & (r["prec"] <= 1)) and np.all((r["rec"] >= 0) & (r["rec"] <= 1))
    assert np.all((r["ndcg"] >= 0) & (r["ndcg"] <= 1 + 1e-12))


def test_perfect_ranking_scores_one_on_every_metric_except_precision():
    y = np.zeros((20, 9), np.int8)
    y[np.arange(20), np.arange(20) % 9] = 1
    s = y + 0.0
    m = metrics_at_k(y, s, k=7)
    assert m["map7"] == 1.0 and m["rec7"] == 1.0 and m["ndcg7"] == 1.0
    assert m["prec7"] == pytest.approx(1 / 7)


def test_select_calibrator_cv_accepts_a_wider_tau_grid():
    rng = np.random.default_rng(1)
    prior = np.array([0.3, 0.15, 0.08, 0.04, 0.02, 0.005])
    z = rng.normal(size=(400, 6)) * 1.5 + np.log(prior / (1 - prior))
    p = 1 / (1 + np.exp(-z))
    y = (rng.random((400, 6)) < p).astype(np.int8)
    taus = (0, 1, 2, 5, 10, 20, 50, 100)
    sel = select_calibrator_cv(p[:200], y[:200], prior, k=3, taus=taus)
    assert set(sel["oof_map"]) == {f"per_label_tau{t}" for t in taus} | {"shared", "raw"}
