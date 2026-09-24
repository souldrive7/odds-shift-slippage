"""PREREG_v4 factorial (written before the plan was registered): the probabilities read off one LightGBM fit at a
checkpoint must equal the library's own prediction with that many trees, for every arm of the factorial, a capped
and an uncapped booster, and a label without positives. Synthetic data only."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code" / "santander_train"))
pytest.importorskip("lightgbm")
from train_models import PerLabelScalePosLGBM  # noqa: E402


def _data(n: int = 1500, d: int = 6, L: int = 4, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, d)).astype(np.float32)
    logits = X[:, :L] * 1.5 + np.array([-1.0, -2.5, -4.0, -6.0])[:L]
    Y = (rng.random((n, L)) < 1.0 / (1.0 + np.exp(-logits))).astype(np.int8)
    Y[:, L - 1] = 0  # a label without positives in the fitted rows
    return X, Y


@pytest.mark.parametrize("weighted,bfa,mds", [(True, True, 0.0), (True, False, 0.0), (False, True, 0.0), (True, True, 2.0), (True, False, 0.7)])
def test_checkpoints_equal_library_prediction(weighted: bool, bfa: bool, mds: float) -> None:
    X, Y = _data()
    m = PerLabelScalePosLGBM(n_estimators=120, learning_rate=0.05, num_leaves=7, random_state=42, weighted=weighted,
                             max_delta_step=mds, boost_from_average=bfa).fit(X, Y)
    got = dict(m.predict_proba_checkpoints(X, [30, 60, 120]))
    assert sorted(got) == [30, 60, 120]
    for k, P in got.items():
        ref = np.stack([clf.predict_proba(X, num_iteration=min(k, clf.booster_.current_iteration()))[:, 1] for clf in m.models_], axis=1)
        np.testing.assert_allclose(P, ref, rtol=0, atol=1e-12)
    np.testing.assert_allclose(got[120], m.predict_proba_matrix(X), rtol=0, atol=1e-12)
    assert np.all(got[120][:, -1] < 1e-6)  # the label without positives stays near zero


def test_unsorted_checkpoints_and_stopped_booster() -> None:
    X, Y = _data(n=400, L=2)
    m = PerLabelScalePosLGBM(n_estimators=200, learning_rate=0.5, num_leaves=3, random_state=42, weighted=True).fit(X, Y)
    ks = [k for k, _ in m.predict_proba_checkpoints(X, [200, 50, 100])]
    assert ks == [50, 100, 200]
    last = dict(m.predict_proba_checkpoints(X, [200]))[200]
    np.testing.assert_allclose(last, m.predict_proba_matrix(X), rtol=0, atol=1e-12)
