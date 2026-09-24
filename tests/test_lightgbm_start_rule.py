"""The start of a weighted LightGBM booster depends on how the weight is passed (the paper's W and W0; synthetic data).

LightGBM's initial score (boost_from_average) ignores scale_pos_weight, so a weight passed that way starts at the
training prevalence, logit(pi): the paper's default-start arm W. The same weight passed as per-row sample weights (w on
every positive row) enters the initial score, which becomes the weighted prior logit(pi) + ln w; for w = n_neg/n_pos
that is 0, the start of the paper's W0 arm (scale_pos_weight with boost_from_average=False), and the two train the same
booster up to float rounding, capped or not.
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


def _raw(params: dict, x: np.ndarray, y: np.ndarray, weight: np.ndarray | None, rounds: int) -> np.ndarray:
    booster = lgb.train(params, lgb.Dataset(x, label=y, weight=weight), num_boost_round=rounds)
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
