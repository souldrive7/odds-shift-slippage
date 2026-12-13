"""Multi-label classification models (one-vs-rest LightGBM and friends)."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any, Literal

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.multioutput import MultiOutputClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler


def _sanitize_feature_names(X: Any) -> Any:
    """Replace column names with JSON special characters, which LightGBM rejects, by safe names.

    Categorical values of the Kaggle Santander data (e.g. '02 - PARTICULARES') make
    OneHotEncoder emit names such as `segmento_02 - PARTICULARES`, and LightGBM
    raises "Do not support special JSON characters in feature name".
    As a safeguard every column is renamed to `f_NNNN` (order preserved).
    """
    try:
        import pandas as pd  # local

        if isinstance(X, pd.DataFrame):
            X = X.copy()
            X.columns = [f"f_{i:04d}" for i in range(X.shape[1])]
            return X
    except ImportError:
        pass
    return X


try:
    from lightgbm import LGBMClassifier
except ImportError:
    LGBMClassifier = None  # type: ignore


WeightMode = Literal["none", "balanced", "scale_pos_weight"]


def build_preprocess(cat_cols: list[str], num_cols: list[str]) -> ColumnTransformer:
    cat_pipe = Pipeline(
        [
            ("impute", SimpleImputer(strategy="constant", fill_value="NA")),
            (
                "oh",
                OneHotEncoder(handle_unknown="ignore", sparse_output=False, max_categories=50),
            ),
        ]
    )
    num_pipe = Pipeline([("impute", SimpleImputer(strategy="median")), ("sc", StandardScaler())])
    ct = ColumnTransformer([("cat", cat_pipe, cat_cols), ("num", num_pipe, num_cols)])
    # LGBM records feature names at fit time, so predict also goes through pandas with the same names
    ct.set_output(transform="pandas")
    # to avoid special characters from categorical values (commas, brackets, newlines),
    # the ColumnTransformer output is renamed to safe names inside the Pipeline.
    sanitizer = FunctionTransformer(_sanitize_feature_names, validate=False)
    sanitizer.set_output(transform="pandas")
    return Pipeline([("ct", ct), ("sanitize", sanitizer)])


def make_lr_pipeline(cat_cols: list[str], num_cols: list[str]) -> Pipeline:
    pre = build_preprocess(cat_cols, num_cols)
    mo = MultiOutputClassifier(
        LogisticRegression(max_iter=300, class_weight="balanced", solver="lbfgs")
    )
    return Pipeline([("prep", pre), ("clf", mo)])


def make_lgbm_pipeline(
    cat_cols: list[str],
    num_cols: list[str],
    *,
    n_estimators: int = 80,
    learning_rate: float = 0.05,
    weight_mode: WeightMode = "balanced",
) -> Pipeline:
    """Build a one-vs-rest multi-label LGBM (``weight_mode`` selects the imbalance handling).

    - "none"        : no weights; probabilities are not distorted, but minority-class AUC tends to drop;
                      used as **the reference for the calibration ceiling**.
    - "balanced"    : sklearn's class_weight='balanced' (previous behaviour);
                      it distorts probabilities, so post-hoc calibration is needed.
    """
    if LGBMClassifier is None:
        raise RuntimeError("lightgbm not installed")
    pre = build_preprocess(cat_cols, num_cols)
    cw: Any = "balanced" if weight_mode == "balanced" else None
    mo = MultiOutputClassifier(
        LGBMClassifier(
            n_estimators=n_estimators,
            learning_rate=learning_rate,
            num_leaves=31,
            class_weight=cw,
            verbose=-1,
            force_row_wise=True,
        )
    )
    return Pipeline([("prep", pre), ("clf", mo)])


class PerLabelScalePosLGBM:
    """Simple wrapper that trains one LGBM per label with ``scale_pos_weight=neg/pos``.

    MultiOutputClassifier reuses one estimator for every label,
    so a per-label weight needs an explicit loop.
    """

    def __init__(
        self,
        *,
        n_estimators: int = 80,
        learning_rate: float = 0.05,
        num_leaves: int = 31,
        random_state: int = 42,
        weighted: bool = True,
        max_delta_step: float = 0.0,
        weight_power: float = 1.0,
        weight_multiplier: float = 1.0,
        weight_fixed: float | None = None,
        boost_from_average: bool = True,
        weight_as_sample_weight: bool = False,
    ) -> None:
        """``weighted=False`` trains the identical configuration without ``scale_pos_weight``
        (the matched unweighted control); ``max_delta_step`` caps the leaf step per round
        (LightGBM default 0.0 = unbounded). ``weight_power`` / ``weight_multiplier`` set
        ``scale_pos_weight = multiplier * (n_neg/n_pos) ** power`` (dose-response: 0.5 -> sqrt(r),
        multiplier 10 -> 10r). ``weight_fixed`` gives every label the same ``scale_pos_weight``
        (the common-weight arm, T5 of the ECIR revision) and overrides power and multiplier.
        ``weight_as_sample_weight`` (PREREG_v6, arm W0h) passes the same weight as per-row sample weights instead
        (positives w, negatives 1): the gradients are those of ``scale_pos_weight``, and with ``boost_from_average``
        LightGBM starts at the weighted prior, logit(pi_j) + ln w_j (its initial score uses sample weights and
        ignores ``scale_pos_weight``). Defaults reproduce the original behaviour.
        """
        if LGBMClassifier is None:
            raise RuntimeError("lightgbm not installed")
        self.n_estimators = int(n_estimators)
        self.learning_rate = float(learning_rate)
        self.num_leaves = int(num_leaves)
        self.random_state = int(random_state)
        self.weighted = bool(weighted)
        self.max_delta_step = float(max_delta_step)
        self.weight_power = float(weight_power)
        self.weight_multiplier = float(weight_multiplier)
        self.weight_fixed = None if weight_fixed is None else float(weight_fixed)
        # False starts every tree sequence at margin 0, i.e. at the weighted prior logit(pi_j) + ln w_j when
        # w_j = n_neg/n_pos (the W0 arm of PREREG_v2_capsel); LightGBM's default ignores scale_pos_weight.
        self.boost_from_average = bool(boost_from_average)
        self.weight_as_sample_weight = bool(weight_as_sample_weight)
        self.models_: list[Any] = []
        self.n_labels_: int = 0
        self.scale_pos_: list[float] = []

    def fit(self, X: Any, Y: np.ndarray) -> PerLabelScalePosLGBM:
        assert LGBMClassifier is not None
        Y = np.asarray(Y).astype(int)
        n, L = Y.shape
        self.n_labels_ = L
        self.models_ = []
        self.scale_pos_ = []
        for j in range(L):
            yj = Y[:, j]
            n_pos = int(yj.sum())
            n_neg = int(n - n_pos)
            if not self.weighted:
                spw = 1.0
            elif self.weight_fixed is not None:
                spw = float(self.weight_fixed)
            else:
                spw = float(self.weight_multiplier * (n_neg / max(n_pos, 1)) ** self.weight_power)
            extra: dict[str, Any] = {}
            as_rows = self.weighted and self.weight_as_sample_weight
            if self.weighted and not as_rows:
                extra["scale_pos_weight"] = spw
            if self.max_delta_step > 0.0:
                extra["max_delta_step"] = self.max_delta_step
            if not self.boost_from_average:
                extra["boost_from_average"] = False
            clf = LGBMClassifier(
                n_estimators=self.n_estimators,
                learning_rate=self.learning_rate,
                num_leaves=self.num_leaves,
                random_state=self.random_state,
                verbose=-1,
                force_row_wise=True,
                **extra,
            )
            if as_rows:
                clf.fit(X, yj, sample_weight=np.where(yj == 1, spw, 1.0))
            else:
                clf.fit(X, yj)
            self.models_.append(clf)
            self.scale_pos_.append(spw)
        return self

    def predict_raw_matrix(self, X: Any) -> np.ndarray:
        """(n, L) raw margins (log-odds before the sigmoid), float64 -- the representation the
        float32 probability arrays lose once a cell rounds to 1.0."""
        return np.stack([clf.predict(X, raw_score=True) for clf in self.models_], axis=1)

    def predict_proba_matrix(self, X: Any) -> np.ndarray:
        """Return the (n, L) positive-class probabilities (a matrix, not a list as in MultiOutputClassifier)."""
        ps = []
        for clf in self.models_:
            p = clf.predict_proba(X)
            ps.append(p[:, 1] if p.shape[1] > 1 else p[:, 0])
        return np.stack(ps, axis=1)

    def predict_proba_checkpoints(self, X: Any, checkpoints: list[int]) -> Iterator[tuple[int, np.ndarray]]:
        """Yield ``(k, P_k)`` for every checkpoint in increasing order: the (n, L) float64 probabilities after the
        first k trees of every label (PREREG_v4 factorial, a budget read off one fit).

        Raw margins are accumulated block by block (``start_iteration``/``num_iteration``), so the cost is that of
        one prediction with all trees, and ``P_k`` equals ``predict_proba(X, num_iteration=k)``. A booster that
        stopped before k trees (no split left) contributes nothing beyond its last tree. LightGBM reads
        ``num_iteration <= 0`` as "all trees", so an empty block is never requested.
        """
        acc = np.zeros((X.shape[0], len(self.models_)), dtype=np.float64)
        prev = 0
        for k in sorted(int(c) for c in checkpoints):
            for j, clf in enumerate(self.models_):
                n_it = int(clf.booster_.current_iteration())
                a, b = min(prev, n_it), min(k, n_it)
                if b > a:
                    acc[:, j] += clf.predict(X, raw_score=True, start_iteration=a, num_iteration=b - a)
            prev = k
            yield k, 1.0 / (1.0 + np.exp(-np.clip(acc, -700.0, 700.0)))


def make_lgbm_per_label_pipeline(
    cat_cols: list[str],
    num_cols: list[str],
    *,
    n_estimators: int = 80,
    learning_rate: float = 0.05,
    random_state: int = 42,
) -> Pipeline:
    """One-vs-rest LGBM Pipeline with a per-label ``scale_pos_weight``.

    The final step ``clf`` holds ``PerLabelScalePosLGBM``;
    ``pipe.named_steps['clf'].predict_proba_matrix(...)`` returns (n, L).
    """
    pre = build_preprocess(cat_cols, num_cols)
    est = PerLabelScalePosLGBM(
        n_estimators=n_estimators,
        learning_rate=learning_rate,
        random_state=random_state,
    )
    return Pipeline([("prep", pre), ("clf", est)])


def make_mlp_pipeline(
    cat_cols: list[str],
    num_cols: list[str],
    *,
    hidden: tuple[int, ...] = (128, 64),
) -> Pipeline:
    pre = build_preprocess(cat_cols, num_cols)
    mo = MultiOutputClassifier(
        MLPClassifier(
            hidden_layer_sizes=hidden,
            max_iter=80,
            early_stopping=True,
            validation_fraction=0.1,
            random_state=42,
        )
    )
    return Pipeline([("prep", pre), ("clf", mo)])


def split_cat_num(feature_names: list[str], prod_cols: list[str]) -> tuple[list[str], list[str]]:
    cat = [
        f
        for f in feature_names
        if f not in prod_cols
        and f not in ("age", "antiguedad", "ind_actividad_cliente", "renta", "cod_prov")
    ]
    num = [
        f
        for f in feature_names
        if f in ("age", "antiguedad", "ind_actividad_cliente", "renta", "cod_prov")
    ]
    num = num + [f for f in prod_cols if f in feature_names]
    cat = [f for f in cat if f in feature_names]
    return cat, num
