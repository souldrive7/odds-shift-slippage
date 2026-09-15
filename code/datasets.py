"""Dataset registry for the released rederivation: where each prediction array lives, which
configuration plays S (weighted), N (unweighted), the caps, the weight doses and the 90% train-row
draws, and how the per-label weights are recovered from ``run_meta.json``.

Every dataset exposes the same API, so the ``part_*`` functions in run_experiment.py are
dataset-generic and write the same JSON schema for Santander and Instacart, LightGBM and MLP.

Arrays are loaded on demand and never cached here (7 Instacart models x 5 GB would not fit
next to their float64 copies); callers hold one or two at a time.
"""

from __future__ import annotations

import hashlib
import json
import os
from dataclasses import dataclass
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


@dataclass(frozen=True)
class ModelSpec:
    """A ladder entry: ``name`` is the key used in the result JSON, ``config`` the directory
    under the arrays dir, ``role`` selects which parts use it."""

    name: str
    config: str
    role: str  # S | N | cap | dose | sub_S | sub_N
    cap: float | None = None
    note: str = ""


def _gbdt_specs(tag: str = "lgbm", caps: tuple[float, ...] = (0.3, 0.7, 1.0, 2.0, 5.0), dose: bool = False, draws: bool = True) -> list[ModelSpec]:
    """Ladder entries of a boosted matched pair. ``tag`` names the library in the result keys
    (``S_lgbm_spw`` / ``N_lgbm_unweighted``, ``S_xgb_spw`` / ``N_xgb_unweighted``); the directory layout
    under the arrays dir is the same for both libraries."""

    def cap_cfg(c: float) -> str:
        return f"weighted_mds{c:g}"

    lib = {"lgbm": "LightGBM", "xgb": "XGBoost (hist, lossguide)"}[tag]
    specs = [
        ModelSpec(f"S_{tag}_spw", "weighted", "S", None, f"{lib} 60 trees, lr 0.05, 31 leaves, no subsampling, seed 42, scale_pos_weight=n_-/n_+"),
        ModelSpec(f"N_{tag}_unweighted", "unweighted", "N", None, f"same as S_{tag}_spw without scale_pos_weight"),
    ]
    specs += [ModelSpec(f"S_{cap_cfg(c)}", cap_cfg(c), "cap", c, f"S with max_delta_step={c:g}") for c in caps]
    # unweighted twins of the capped arms (same cap, no weight): the control for the capped-and-calibrated
    # weighted arm; read by part_capsweep only, and only where the arrays exist
    specs += [ModelSpec(f"N_unweighted_mds{c:g}", f"unweighted_mds{c:g}", "cap_N", c, f"N with max_delta_step={c:g}") for c in caps]
    if dose:
        specs += [
            ModelSpec("S_weighted_sqrt", "weighted_sqrt", "dose", None, "S with scale_pos_weight = sqrt(n_-/n_+)"),
            ModelSpec("S_weighted_10r", "weighted_10r", "dose", None, "S with scale_pos_weight = 10 n_-/n_+"),
        ]
    if draws:
        specs += [ModelSpec(f"S_weighted_sub{s}", f"weighted_sub{s}", "sub_S", None, f"S on a 90% train-row draw, seed {s}") for s in range(3)]
        specs += [ModelSpec(f"N_unweighted_sub{s}", f"unweighted_sub{s}", "sub_N", None, f"N on a 90% train-row draw, seed {s}") for s in range(3)]
    return specs


def _lgbm_specs(caps: tuple[float, ...] = (0.3, 0.7, 1.0, 2.0, 5.0), dose: bool = False) -> list[ModelSpec]:
    return _gbdt_specs("lgbm", caps, dose)


def _tuned_specs(k: int) -> list[ModelSpec]:
    """The tuned Instacart pair at checkpoint ``k`` rounds (ECIR revision, E7): the same result keys as the
    60-round pair, so that every emitter of the ladder applies unchanged."""
    return [
        ModelSpec("S_lgbm_spw", f"weighted_t{k}", "S", None, f"LightGBM {k} rounds (checkpoint of a 600-round run), lr 0.05, 31 leaves, no subsampling, seed 42, scale_pos_weight=n_-/n_+"),
        ModelSpec("N_lgbm_unweighted", f"unweighted_t{k}", "N", None, "same without scale_pos_weight"),
    ]


MLP_SPECS = [
    ModelSpec("S_mlp_posweight", "wr", "S", None, "shared-trunk MLP, BCEWithLogits pos_weight=n_-/n_+ per label"),
    ModelSpec("N_mlp_unweighted", "w1", "N", None, "same MLP with pos_weight=1"),
]

# ECIR revision, T1: the MLP pair with the output bias initialized at the logit of the training prevalence
# (configs w1p / wrp); the same result keys, so that every emitter of the ladder applies unchanged
MLP_PRIOR_SPECS = [
    ModelSpec("S_mlp_posweight", "wrp", "S", None, "shared-trunk MLP, BCEWithLogits pos_weight=n_-/n_+ per label, output bias at logit(prior)"),
    ModelSpec("N_mlp_unweighted", "w1p", "N", None, "same MLP with pos_weight=1, output bias at logit(prior)"),
]

# ECIR revision, T5: one scale_pos_weight for all Santander labels against the released unweighted model
COMMON_SPECS = [
    ModelSpec("S_lgbm_common", "weighted_common", "S", None, "LightGBM 60 trees, lr 0.05, 31 leaves, seed 42, scale_pos_weight = exp(median_j ln(n_-/n_+)) for every label"),
    ModelSpec("N_lgbm_unweighted", "unweighted", "N", None, "same without scale_pos_weight"),
]


class Dataset:
    def __init__(self, key: str, arrays_dir: Path, specs: list[ModelSpec], learner: str, labels_bundle: Path | None = None, all_labels_layout: bool = False) -> None:
        self.key = key
        self.arrays_dir = Path(arrays_dir)
        self.specs = specs
        self.learner = learner
        self.labels_bundle = labels_bundle
        self.all_labels_layout = all_labels_layout
        self._meta: dict[str, dict] = {}
        self._y: dict[str, np.ndarray] = {}

    # ---- files -------------------------------------------------------------------------
    def config_dir(self, cfg: str) -> Path:
        return self.arrays_dir / cfg

    def npz(self, cfg: str) -> Path:
        return self.config_dir(cfg) / "predictions.npz"

    def available(self, cfg: str) -> bool:
        return self.npz(cfg).exists() and (self.config_dir(cfg) / "run_meta.json").exists()

    def spec(self, name_or_cfg: str) -> ModelSpec:
        for s in self.specs:
            if name_or_cfg in (s.name, s.config):
                return s
        raise KeyError(name_or_cfg)

    def role(self, role: str) -> list[ModelSpec]:
        return [s for s in self.specs if s.role == role and self.available(s.config)]

    def ladder_models(self) -> list[ModelSpec]:
        """S, N, caps and doses that exist (the draws are summarised by part_seeds only)."""
        return [s for s in self.specs if s.role in ("S", "N", "cap", "dose") and self.available(s.config)]

    @property
    def S(self) -> ModelSpec:
        return self.spec_by_role("S")

    @property
    def N(self) -> ModelSpec:
        return self.spec_by_role("N")

    def spec_by_role(self, role: str) -> ModelSpec:
        for s in self.specs:
            if s.role == role:
                return s
        raise KeyError(role)

    # ---- metadata --------------------------------------------------------------------
    def meta(self, cfg: str) -> dict:
        if cfg not in self._meta:
            self._meta[cfg] = json.loads((self.config_dir(cfg) / "run_meta.json").read_text(encoding="utf-8"))
        return self._meta[cfg]

    @property
    def n_train(self) -> int:
        """Full training rows (the N configuration; draws record their own n_train)."""
        m = self.meta(self.N.config)
        return int(m.get("n_train_full", m["n_train"]))

    @property
    def n_pos(self) -> np.ndarray:
        return np.array([d["n_pos"] for d in self.meta(self.N.config)["per_label"]], dtype=np.float64)

    @property
    def pi_train(self) -> np.ndarray:
        return self.n_pos / self.n_train

    @property
    def w_true(self) -> np.ndarray:
        """n_-/n_+ on the full training rows: the recommended weight and the analytic inversion's w."""
        return (self.n_train - self.n_pos) / np.maximum(self.n_pos, 1)

    def spw(self, cfg: str) -> np.ndarray:
        """The weight actually used by configuration ``cfg`` (scale_pos_weight or pos_weight per label)."""
        pl = self.meta(cfg)["per_label"]
        key = "scale_pos_weight" if "scale_pos_weight" in pl[0] else "pos_weight"
        return np.array([d[key] for d in pl], dtype=np.float64)

    @property
    def label_names(self) -> list:
        return list(self.meta(self.N.config)["label_names"])

    @property
    def L(self) -> int:
        return len(self.label_names)

    def lgbm_params(self, cfg: str) -> dict:
        m = self.meta(cfg)
        return {k: m.get(k) for k in ("n_trees", "learning_rate", "num_leaves", "max_delta_step", "random_state", "train_subsample", "subsample_seed")}

    # ---- arrays ----------------------------------------------------------------------
    def y(self, split: str = "te") -> np.ndarray:
        """Labels of the test (te) or validation (va) rows, int8, from the N configuration; every
        other configuration and the label bundle (if present) must agree cell for cell."""
        if split not in self._y:
            with np.load(self.npz(self.N.config)) as z:
                self._y[split] = z[f"Y_{split}"].astype(np.int8)
            if self.labels_bundle is not None and self.labels_bundle.exists():
                self._assert_bundle(split)
        return self._y[split]

    def _assert_bundle(self, split: str) -> None:
        import scipy.sparse as sp

        with np.load(self.labels_bundle) as z:
            name = f"Y_{split}"
            m = sp.csr_matrix((z[f"{name}_data"], z[f"{name}_indices"], z[f"{name}_indptr"]), shape=tuple(z[f"{name}_shape"]))
        cols = self.meta(self.N.config).get("label_cols")
        yb = np.asarray((m if cols is None else m[:, cols]).todense()).astype(np.int8)
        assert np.array_equal(yb, self._y[split]), f"{self.key}: Y_{split} in predictions.npz differs from {self.labels_bundle}"

    def scores(self, cfg: str, split: str = "te", check_y: bool = True) -> np.ndarray:
        with np.load(self.npz(cfg)) as z:
            q = z[f"p_{split}"].astype(np.float64)
            if check_y:
                assert np.array_equal(z[f"Y_{split}"].astype(np.int8), self.y(split)), f"{self.key}/{cfg}: Y_{split} differs from the N configuration"
        return q

    def check_n_pos(self, cfg: str) -> None:
        """w_j must be reproducible from the labels: run_meta n_pos equals the column sums of the
        training labels when the label bundle is present (LightGBM datasets)."""
        if self.labels_bundle is None or not self.labels_bundle.exists():
            return
        import scipy.sparse as sp

        m = self.meta(cfg)
        if m.get("train_subsample") is not None:
            return  # draws: n_pos is on the drawn rows, checked by the trainer itself
        with np.load(self.labels_bundle) as z:
            Y = sp.csr_matrix((z["Y_tr_data"], z["Y_tr_indices"], z["Y_tr_indptr"]), shape=tuple(z["Y_tr_shape"]))
        cols = m.get("label_cols")
        n_pos = np.asarray((Y if cols is None else Y[:, cols]).sum(0)).ravel().astype(np.int64)
        assert np.array_equal(n_pos, np.array([d["n_pos"] for d in m["per_label"]], dtype=np.int64)), f"{self.key}/{cfg}: run_meta n_pos differs from the label bundle"

    def inputs_meta(self) -> dict[str, str]:
        out: dict[str, str] = {}
        for s in self.specs:
            if self.available(s.config):
                out[f"{self.key}/{s.config}/predictions.npz"] = sha256(self.npz(s.config))
        return out

    def all_labels_paths(self, cfg: str) -> dict[str, Path]:
        return {split: self.config_dir(cfg) / f"p_{split}_all.npy" for split in ("te", "va")}

    # ---- raw margins (ECIR revision: the margin arm and the XGBoost pair store them) ------------
    def margins_npz(self, cfg: str) -> Path:
        return self.config_dir(cfg) / "margins.npz"

    def margins(self, cfg: str, split: str = "te", key: str | None = None) -> np.ndarray:
        """Raw margins (log-odds) of configuration ``cfg`` as float64. ``key`` overrides the array name
        (``m_te`` / ``m_va`` by default; the LightGBM margin run also stores ``p_te_f64`` / ``p_va_f64``)."""
        with np.load(self.margins_npz(cfg)) as z:
            return z[key or f"m_{split}"].astype(np.float64)


def _santander_dir() -> Path:
    env = os.environ.get("DRC_ARRAYS_DIR")
    return Path(env) if env else EXP / "data" / "santander"


REGISTRY: dict[str, dict] = {
    "santander": {"arrays": lambda: _santander_dir() / "outputs_matched_pair", "specs": _lgbm_specs(dose=True), "learner": "lightgbm", "labels": None},
    "instacart": {"arrays": lambda: EXP / "data" / "instacart" / "outputs_matched_pair", "specs": _lgbm_specs(), "learner": "lightgbm", "labels": EXP / "data" / "instacart" / "data" / "processed" / "labels_topN.npz"},
    "santander_mlp": {"arrays": lambda: _santander_dir() / "outputs_mlp", "specs": MLP_SPECS, "learner": "mlp", "labels": None},
    "instacart_mlp": {"arrays": lambda: EXP / "data" / "instacart" / "outputs_mlp", "specs": MLP_SPECS, "learner": "mlp", "labels": None},
    # ECIR revision, T1: the prior-initialized MLP pairs (pass --arrays-dir: one directory per learning rate)
    "santander_mlp_prior": {"arrays": lambda: _santander_dir() / "outputs_mlp_prior", "specs": MLP_PRIOR_SPECS, "learner": "mlp", "labels": None},
    "instacart_mlp_prior": {"arrays": lambda: EXP / "data" / "instacart" / "outputs_mlp_prior", "specs": MLP_PRIOR_SPECS, "learner": "mlp", "labels": None},
    # ECIR revision, T5: the Santander common-weight arm beside the released unweighted model
    "santander_common": {"arrays": lambda: _santander_dir() / "outputs_matched_pair", "specs": COMMON_SPECS, "learner": "lightgbm", "labels": None},
    # ECIR revision: a second boosting library on the same Santander rows (code/santander_train/train_matched_pair_xgb.py)
    "santander_xgb": {"arrays": lambda: _santander_dir() / "outputs_matched_pair_xgb", "specs": _gbdt_specs("xgb", draws=False), "learner": "xgboost", "labels": None},
    # PREREG_v1 XGB-default: the same XGBoost pair with the library defaults reg_lambda=1, min_child_weight=1
    "santander_xgb_default": {"arrays": lambda: _santander_dir() / "outputs_matched_pair_xgb_default", "specs": _gbdt_specs("xgb", caps=(), draws=False), "learner": "xgboost", "labels": None},
    # ECIR revision: the Santander LightGBM pair retrained with raw margins stored (--save-margins); a second-machine pair
    "santander_margin": {"arrays": lambda: _santander_dir() / "outputs_matched_pair_margin", "specs": _gbdt_specs("lgbm", caps=(), draws=False), "learner": "lightgbm", "labels": None},
    # ECIR revision, T2: the Instacart LightGBM pair retrained with float32 raw margins stored (--save-margins), on
    # the machine that trained the released pair
    "instacart_margin": {"arrays": lambda: EXP / "data" / "instacart" / "outputs_matched_pair_margin", "specs": _gbdt_specs("lgbm", caps=(), draws=False), "learner": "lightgbm", "labels": EXP / "data" / "instacart" / "data" / "processed" / "labels_topN.npz"},
    # ECIR revision, T5b: the Instacart common-weight arm beside the released unweighted model
    "instacart_common": {"arrays": lambda: EXP / "data" / "instacart" / "outputs_matched_pair", "specs": COMMON_SPECS, "learner": "lightgbm", "labels": EXP / "data" / "instacart" / "data" / "processed" / "labels_topN.npz"},
    # ECIR revision (E7): the Instacart pair trained to 600 rounds, read at three checkpoints of the same run
    **{f"instacart_t{k}": {"arrays": lambda: EXP / "data" / "instacart" / "outputs_matched_pair", "specs": _tuned_specs(k), "learner": "lightgbm", "labels": EXP / "data" / "instacart" / "data" / "processed" / "labels_topN.npz"} for k in (200, 400, 600)},
}


def get_dataset(key: str, arrays_dir: Path | None = None) -> Dataset:
    if key not in REGISTRY:
        raise KeyError(f"unknown dataset {key}; choose from {list(REGISTRY)}")
    r = REGISTRY[key]
    return Dataset(key, arrays_dir or r["arrays"](), r["specs"], r["learner"], r["labels"], all_labels_layout=key.endswith("_mlp") or key.endswith("_mlp_prior"))
