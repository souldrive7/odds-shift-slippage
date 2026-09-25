"""The start of a weighted LightGBM booster depends on how the weight is passed (the paper's W and W0; synthetic data).

LightGBM's initial score (boost_from_average) ignores scale_pos_weight, so a weight passed that way starts at the
training prevalence, logit(pi): the paper's default-start arm W. The same weight passed as per-row sample weights (w on
every positive row) enters the initial score, which becomes the weighted prior logit(pi) + ln w; for w = n_neg/n_pos
that is 0, the start of the paper's W0 arm (scale_pos_weight with boost_from_average=False), and the two train the same
booster up to float rounding, capped or not.

PREREG_v6 (the milder weight w = sqrt(n_neg/n_pos) = sqrt((1 - pi)/pi)): the sample-weight arm W0h starts at
logit(pi) + ln w = logit(pi)/2, and it is the booster of scale_pos_weight = w started from that initial score
(Dataset init_score), capped or not.
"""

from __future__ import annotations

import numpy as np
import pytest

lgb = pytest.importorskip("lightgbm")


def _data(n: int = 20000, seed: int = 1) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(n, 6)).astype(np.float32)
    y = (rng.random(n) < 1.0 / (1.0 + np.exp(-(x[:, 0] * 1.5 - 4.0)))).astype(np.float32)
    return x, y


BASE = {"objective": "binary", "num_leaves": 31, "verbose": -1, "num_threads": 1, "seed": 42, "force_row_wise": True}


def _raw(params: dict, x: np.ndarray, y: np.ndarray, weight: np.ndarray | None, rounds: int, init_score: np.ndarray | None = None) -> np.ndarray:
    booster = lgb.train(params, lgb.Dataset(x, label=y, weight=weight, init_score=init_score), num_boost_round=rounds)
    return booster.predict(x, raw_score=True)


def test_initial_score_follows_the_api() -> None:
    x, y = _data()
    pi = float(y.mean())
    w = (1.0 - pi) / pi
    tiny = {**BASE, "learning_rate": 1e-12, "num_leaves": 2, "min_data_in_leaf": 1}
    start_spw = _raw({**tiny, "scale_pos_weight": w}, x, y, None, 1)[0]
    start_sample = _raw(tiny, x, y, np.where(y == 1, w, 1.0), 1)[0]
    assert start_spw == pytest.approx(np.log(pi / (1.0 - pi)), abs=1e-6)  # the default start
    assert start_sample == pytest.approx(0.0, abs=1e-6)  # logit(pi) + ln w with w = n_neg/n_pos


@pytest.mark.parametrize("cap", [0.0, 2.0])
def test_sample_weights_train_the_weighted_prior_arm(cap: float) -> None:
    x, y = _data()
    pi = float(y.mean())
    w = (1.0 - pi) / pi
    params = {**BASE, "learning_rate": 0.05, **({"max_delta_step": cap} if cap else {})}
    w0 = _raw({**params, "scale_pos_weight": w, "boost_from_average": False}, x, y, None, 60)
    sample = _raw(params, x, y, np.where(y == 1, w, 1.0), 60)
    np.testing.assert_allclose(w0, sample, rtol=0, atol=1e-6)


# PREREG_v6: the milder weight ----------------------------------------------------------------------------------------


def test_initial_score_with_the_milder_weight() -> None:
    """w = sqrt((1 - pi)/pi): scale_pos_weight still starts at logit(pi) (Wh); sample weights start at the weighted
    prior logit(pi) + ln w = logit(pi)/2 (W0h)."""
    x, y = _data()
    pi = float(y.mean())
    w = np.sqrt((1.0 - pi) / pi)
    logit = np.log(pi / (1.0 - pi))
    tiny = {**BASE, "learning_rate": 1e-12, "num_leaves": 2, "min_data_in_leaf": 1}
    start_spw = _raw({**tiny, "scale_pos_weight": w}, x, y, None, 1)[0]
    start_sample = _raw(tiny, x, y, np.where(y == 1, w, 1.0), 1)[0]
    assert start_spw == pytest.approx(logit, abs=1e-6)
    assert start_sample == pytest.approx(logit + np.log(w), abs=1e-6) and start_sample == pytest.approx(logit / 2, abs=1e-6)
    assert abs(start_sample - start_spw) > 1.0  # far apart on these data


@pytest.mark.parametrize("cap", [0.0, 2.0])
def test_milder_sample_weights_equal_scale_pos_weight_started_at_the_weighted_prior(cap: float) -> None:
    """The sample-weight booster (W0h) equals the scale_pos_weight = w booster started from the initial score
    logit(pi) + ln w (Dataset init_score, which the raw prediction leaves out), capped and uncapped."""
    x, y = _data()
    pi = float(y.mean())
    w = np.sqrt((1.0 - pi) / pi)
    start = np.log(pi / (1.0 - pi)) + np.log(w)
    params = {**BASE, "learning_rate": 0.05, **({"max_delta_step": cap} if cap else {})}
    sample = _raw(params, x, y, np.where(y == 1, w, 1.0), 60)
    spw = _raw({**params, "scale_pos_weight": w, "boost_from_average": False}, x, y, None, 60, init_score=np.full(len(y), start))
    np.testing.assert_allclose(sample, spw + start, rtol=0, atol=1e-6)
    # and it is not Wh, the same weight from the default start
    wh = _raw({**params, "scale_pos_weight": w}, x, y, None, 60)
    assert np.abs(sample - wh).max() > 0.1
