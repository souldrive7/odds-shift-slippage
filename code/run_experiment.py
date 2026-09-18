"""Evidence recomputed from fixed prediction arrays only (no retraining), for every
dataset in datasets.py (Santander / Instacart, LightGBM / MLP) with one JSON schema.

Usage:
    python code/run_experiment.py --dataset santander --part ladder
    python code/run_experiment.py --dataset instacart --part capsweep

Parts (results/<dataset>_<part>.json unless noted):
  ladder      raw / saturation / within-label AUC / per-label iso (identity, prior, exclude) /
              pooled iso / offset, Platt, beta / oracle ceiling / Elkan inversion / label-free
              prevalence-matching shift, for S, N, every cap and weight dose
  whatif      loss decomposition: N raw -> N logit + a ln w -> S actual
  bootstrap   row-bootstrap CIs (B=2000) of the ladder entries on the te split
  deploy      calibrators fitted on the validation period, evaluated on all test rows
  calsize     calibration-split size sweep
  dead_freq   dead-label frequency vs split size (merged into dead_label_frequency.json)
  tie         tie attribution: MAP@7 when the cells at exactly 1.0 are re-ordered by the
              unweighted model / at random / by the labels                                (new)
  capsweep    realized shift b_j vs the step budget T*eta*c and ln w_j for every cap      (new)
  seeds       mean +- SD over the three 90% train-row draws                                (new)
    mulan, mulan_stats, mulan_tau, leaf, synthetic   dataset-independent studies

Every number the manuscript cites must come from the JSON written here. The dead-label policy of
every per-label calibrator is explicit (identity / prior / exclude).
"""

from __future__ import annotations

import argparse
import math
import json
import os
import sys
import time
from datetime import datetime, timezone

UTC = timezone.utc  # datetime.UTC needs 3.11; CI also runs 3.10
from pathlib import Path

import numpy as np
from sklearn.isotonic import IsotonicRegression
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from datasets import Dataset, get_dataset, sha256  # noqa: E402

OUT_DIR = ROOT / "artifacts" / "results" / "canonical"
K = 7
CAL_SEED = 42
CAL_FRAC = 0.3
EPS = 1e-15
N_JOBS = 8


def atomic_write_json(path: Path, obj: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:  # LF only: pre-commit rejects CRLF
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


def _log(msg: str) -> None:
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


# --------------------------------------------------------------------------------------
# metric and calibration helpers (per-label loops threaded)
# --------------------------------------------------------------------------------------


def map_at_k(y: np.ndarray, s: np.ndarray, k: int = K) -> float:
    """Kaggle MAP@K: rows without positives are excluded; stable argsort."""
    keep = y.sum(1) > 0
    y = y[keep]
    s = s[keep]
    idx = np.argsort(-s, axis=1, kind="stable")[:, :k]
    rel = np.take_along_axis(y, idx, 1).astype(np.float64)
    prec = np.cumsum(rel, 1) / np.arange(1, k + 1)
    ap = (prec * rel).sum(1) / np.minimum(y.sum(1), k)
    return float(ap.mean())


def _row_ap(y: np.ndarray, s: np.ndarray, k: int = K) -> np.ndarray:
    """Per-row AP@K on rows with positives (same definition as map_at_k)."""
    keep = y.sum(1) > 0
    y = y[keep]
    s = s[keep]
    idx = np.argsort(-s, axis=1, kind="stable")[:, :k]
    rel = np.take_along_axis(y, idx, 1).astype(np.float64)
    prec = np.cumsum(rel, 1) / np.arange(1, k + 1)
    return (prec * rel).sum(1) / np.minimum(y.sum(1), k)


def logit(p: np.ndarray) -> np.ndarray:
    p = np.clip(p, EPS, 1 - EPS)
    return np.log(p) - np.log1p(-p)


def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-z))


def cal_split(n: int) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(CAL_SEED)
    idx = np.arange(n)
    rng.shuffle(idx)
    n_val = int(n * CAL_FRAC)
    return idx[:n_val], idx[n_val:]


def _columns(fn, L: int) -> list:
    """Apply fn(j) to every column, threaded (each column is independent, so the result does
    not depend on the schedule)."""
    if N_JOBS <= 1 or L <= 64:
        return [fn(j) for j in range(L)]
    from joblib import Parallel, delayed

    return Parallel(n_jobs=N_JOBS, prefer="threads")(delayed(fn)(j) for j in range(L))


def per_label_iso_multi(q: np.ndarray, y: np.ndarray, va: np.ndarray, prior: np.ndarray, policies=("identity", "prior", "exclude")) -> tuple[dict[str, np.ndarray], int, list[int]]:
    """Per-label isotonic fitted on `va` once; the three dead-label policies differ only on dead
    labels. Returns {policy: calibrated (n, L)}, n_dead, dead label indices."""
    L = q.shape[1]
    dead = [j for j in range(L) if y[va, j].sum() in (0, len(va))]
    dead_set = set(dead)

    def fit(j: int) -> np.ndarray | None:
        if j in dead_set:
            return None
        m = IsotonicRegression(out_of_bounds="clip", y_min=1e-9, y_max=1 - 1e-9)
        m.fit(q[va, j].astype(np.float64), y[va, j].astype(np.float64))
        return m.predict(q[:, j].astype(np.float64))

    cols = _columns(fit, L)
    out: dict[str, np.ndarray] = {}
    for pol in policies:
        o = q.copy()
        for j in range(L):
            if cols[j] is not None:
                o[:, j] = cols[j]
            elif pol == "identity":
                continue
            elif pol == "prior":
                o[:, j] = prior[j]
            elif pol == "exclude":
                o[:, j] = -np.inf
            else:
                raise ValueError(pol)
        out[pol] = o
    return out, len(dead), dead


def per_label_iso(q: np.ndarray, y: np.ndarray, va: np.ndarray, prior: np.ndarray, policy: str) -> np.ndarray:
    out, n_dead, _ = per_label_iso_multi(q, y, va, prior, (policy,))
    per_label_iso.n_dead = n_dead  # type: ignore[attr-defined]
    return out[policy]


def per_label_parametric(q: np.ndarray, y: np.ndarray, va: np.ndarray, prior: np.ndarray, kind: str) -> np.ndarray:
    """Per-label intercept-only logit shift ('offset'), Platt or beta calibration; prior fallback on dead labels."""
    from sklearn.linear_model import LogisticRegression

    L = q.shape[1]

    def fit(j: int) -> np.ndarray:
        yv = y[va, j]
        if yv.sum() == 0 or yv.sum() == len(yv):
            return np.full(q.shape[0], prior[j])
        pc = np.clip(q[:, j], 1e-12, 1 - 1e-12)
        if kind == "offset":  # intercept-only logit shift (slope fixed at 1), max likelihood by bisection
            z = logit(pc)
            lo, up = -40.0, 40.0
            for _ in range(60):
                mid = 0.5 * (lo + up)
                if sigmoid(z[va] - mid).mean() > yv.mean():
                    lo = mid
                else:
                    up = mid
            return sigmoid(z - 0.5 * (lo + up))
        X = logit(pc).reshape(-1, 1) if kind == "platt" else np.column_stack([np.log(pc), -np.log1p(-pc)])
        clf = LogisticRegression(C=1e6, max_iter=500).fit(X[va], yv)
        return clf.predict_proba(X)[:, 1]

    cols = _columns(fit, L)
    out = q.copy()
    for j in range(L):
        out[:, j] = cols[j]
    return out


def pooled_iso(q: np.ndarray, y: np.ndarray, va: np.ndarray, max_cells: int = 50_000_000, seed: int = 0) -> np.ndarray:
    """One shared isotonic map on all (cell, label) pairs of the calibration rows. For very large
    label sets the fit uses a seeded subsample of the calibration cells (recorded in _meta)."""
    qv = q[va].ravel().astype(np.float64)
    yv = y[va].ravel().astype(np.float64)
    if len(qv) > max_cells:
        sel = np.random.default_rng(seed).choice(len(qv), max_cells, replace=False)
        qv, yv = qv[sel], yv[sel]
    m = IsotonicRegression(out_of_bounds="clip", y_min=1e-9, y_max=1 - 1e-9)
    m.fit(qv, yv)
    return m.predict(q.ravel().astype(np.float64)).reshape(q.shape)


def oracle_ceiling(q: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Best per-label monotone map in squared loss, fitted in-sample on test (unreachable ceiling)."""
    L = q.shape[1]

    def fit(j: int) -> np.ndarray:
        if y[:, j].sum() == 0:
            return np.zeros(q.shape[0])
        m = IsotonicRegression(out_of_bounds="clip").fit(q[:, j].astype(np.float64), y[:, j].astype(np.float64))
        return m.predict(q[:, j].astype(np.float64))

    cols = _columns(fit, L)
    out = np.zeros_like(q, dtype=np.float64)
    for j in range(L):
        out[:, j] = cols[j]
    return out


def prior_match_shift(q: np.ndarray, pi_train: np.ndarray, hi: float = 40.0) -> tuple[np.ndarray, np.ndarray]:
    """Label-free repair: per-label logit shift b_j so that mean sigmoid(logit(q)-b_j) == pi_train_j."""
    z = logit(q)
    L = q.shape[1]

    def solve(j: int) -> float:
        lo, up = -hi, hi
        zj = z[:, j]
        for _ in range(60):
            mid = 0.5 * (lo + up)
            if sigmoid(zj - mid).mean() > pi_train[j]:
                lo = mid
            else:
                up = mid
        return 0.5 * (lo + up)

    b = np.array(_columns(solve, L), dtype=np.float64)
    return sigmoid(z - b), b


def within_label_auc(q: np.ndarray, y: np.ndarray, n_sub: int = 200_000, seed: int = 0) -> float:
    rng = np.random.default_rng(seed)
    sub = rng.choice(len(y), min(n_sub, len(y)), replace=False)
    aucs = []
    for j in range(q.shape[1]):
        ys = y[sub, j]
        if 0 < ys.sum() < len(ys):
            aucs.append(roc_auc_score(ys, q[sub, j]))
    return float(np.mean(aucs))


def elkan_inversion(q: np.ndarray, w: np.ndarray) -> np.ndarray:
    qc = np.clip(q, EPS, 1 - EPS)
    return qc / (qc + w * (1 - qc))


# --------------------------------------------------------------------------------------
# Santander legacy scorers retained as non-reproducible robustness rows: the earlier weighted run,
# WGBoost, and the 100-tree unweighted model.
# --------------------------------------------------------------------------------------


def _santander_legacy(ds: Dataset, y: np.ndarray) -> tuple[dict[str, np.ndarray], dict[str, str], dict[str, str]]:
    if ds.key != "santander":
        return {}, {}, {}
    base = ds.arrays_dir.parent
    uq_p = base / "outputs_uq_regen" / "uq_arrays.npz"
    lg_p = base / "outputs_lgbm_baseline" / "predictions.npz"
    scores: dict[str, np.ndarray] = {}
    notes: dict[str, str] = {}
    inputs: dict[str, str] = {}
    if uq_p.exists():
        uq = np.load(uq_p)
        assert np.array_equal(uq["Y_te"].astype(np.int8), y), "uq_arrays Y_te differs from the matched pair"
        scores["S_orig_lgbm_spw"] = uq["p_te_br"].astype(np.float64)
        scores["W_wgboost"] = uq["p_te_wg"].astype(np.float64)
        notes["S_orig_lgbm_spw"] = "earlier run of the same weighted configuration (uq_arrays.npz p_te_br)"
        notes["W_wgboost"] = "WGBoost (uq_arrays.npz p_te_wg)"
        inputs["uq_arrays.npz"] = sha256(uq_p)
    if lg_p.exists():
        scores["Nh_lgbm_unweighted_100"] = np.load(lg_p)["p_te_lgbm"].astype(np.float64)
        notes["Nh_lgbm_unweighted_100"] = "earlier run: lgb.train 100 trees, feature_fraction 0.9, bagging 0.8/5, seed 42+j"
        inputs["predictions.npz"] = sha256(lg_p)
    return scores, notes, inputs


def _meta(ds: Dataset, t0: float, **extra) -> dict:
    inputs = ds.inputs_meta()
    inputs.update(extra.pop("inputs", {}))
    return {"generated_at": datetime.now(UTC).isoformat(), "dataset": ds.key, "learner": ds.learner, "inputs": inputs, "k": K, "elapsed_sec": round(time.time() - t0, 1), **extra}


# --------------------------------------------------------------------------------------
# parts
# --------------------------------------------------------------------------------------


def ladder_block(name: str, q: np.ndarray, y: np.ndarray, va: np.ndarray, te: np.ndarray, pi_train: np.ndarray, w_used: np.ndarray | None) -> dict:
    """The v2 per-model block, unchanged in keys. ``w_used`` (the weight the model was trained
    with) enables the Elkan inversion and the label-free shift for weighted models."""
    r: dict = {}
    r["raw"] = {"map7_all": map_at_k(y, q), "map7_te": map_at_k(y[te], q[te])}
    r["saturation"] = {
        "frac_ge_1m1e9": float((q >= 1 - 1e-9).mean()),
        "frac_le_1e9": float((q <= 1e-9).mean()),
        "frac_exact_1": float((q >= 1.0).mean()),
        "frac_exact_0": float((q <= 0.0).mean()),
        "frac_exact_1_per_label": (q >= 1.0).mean(0).tolist(),
    }
    r["within_label_auc_mean_sub200k"] = within_label_auc(q, y)
    cal, n_dead, dead = per_label_iso_multi(q, y, va, pi_train)
    for pol in ("identity", "prior", "exclude"):
        p = cal[pol]
        r[f"per_label_iso_{pol}"] = {"map7_te": map_at_k(y[te], p[te]), "n_dead_in_cal": n_dead}
        if pol == "identity" and dead:
            top = np.argsort(-p[te], axis=1, kind="stable")[:, :K]
            in_top = np.isin(top, dead).sum(1)
            alive = [j for j in range(q.shape[1]) if j not in set(dead)]
            r["per_label_iso_identity"]["dead_label_diagnostics"] = {
                "dead_label_idx": dead,
                "mean_dead_labels_in_top7": float(in_top.mean()),
                "frac_rows_all_dead_in_top7": float((in_top == len(dead)).mean()),
                "mean_raw_score_dead_labels": float(q[te][:, dead].mean()),
                "max_mean_calibrated_score_alive_labels": float(p[te][:, alive].mean(0).max()),
            }
    del cal
    r["pooled_iso"] = {"map7_te": map_at_k(y[te], pooled_iso(q, y, va)[te])}
    for kind in ("offset", "platt", "beta"):
        r[f"per_label_{kind}_prior"] = {"map7_te": map_at_k(y[te], per_label_parametric(q, y, va, pi_train, kind)[te])}
    oc = oracle_ceiling(q, y)
    r["oracle_in_sample_per_label_iso"] = {"map7_all": map_at_k(y, oc), "map7_te": map_at_k(y[te], oc[te])}
    del oc
    if w_used is not None:
        inv = elkan_inversion(q, w_used)
        r["elkan_inversion_known_w"] = {"map7_all": map_at_k(y, inv), "map7_te": map_at_k(y[te], inv[te])}
        del inv
        pm, b = prior_match_shift(q, pi_train)
        r["prior_match_shift_label_free"] = {"map7_all": map_at_k(y, pm), "map7_te": map_at_k(y[te], pm[te]), "shift_b": b.tolist(), "ln_w": np.log(w_used).tolist()}
    return r


def part_ladder(ds: Dataset) -> dict:
    t0 = time.time()
    y = ds.y("te")
    n = len(y)
    va, te = cal_split(n)
    pi_train = ds.pi_train
    res: dict = {}
    pop = np.tile(pi_train, (n, 1))
    res["popularity_train_prevalence"] = {"map7_all": map_at_k(y, pop), "map7_te": map_at_k(y[te], pop[te])}
    del pop
    cal_pos = y[va].sum(0).astype(int)
    te_pos = y[te].sum(0).astype(int)
    alive = cal_pos > 0
    res["calibration_split_positives"] = {
        "cal_pos_per_label": cal_pos.tolist(),
        "test_pos_per_label": te_pos.tolist(),
        "dead_in_cal_idx": [int(j) for j in np.flatnonzero(~alive)],
        "dead_in_test_idx": [int(j) for j in np.flatnonzero(te_pos == 0)],
        "cal_pos_min_alive": int(cal_pos[alive].min()),
        "cal_pos_median_alive": float(np.median(cal_pos[alive])),
        "cal_pos_max": int(cal_pos.max()),
    }
    notes: dict[str, str] = {}
    weights: dict[str, list] = {}
    order = ds.ladder_models()
    legacy, legacy_notes, legacy_inputs = _santander_legacy(ds, y)
    for spec in order:
        _log(f"[ladder:{ds.key}] {spec.name} ({spec.config})")
        ds.check_n_pos(spec.config)
        q = ds.scores(spec.config)
        w_used = ds.spw(spec.config) if spec.name.startswith("S_") else None
        res[spec.name] = ladder_block(spec.name, q, y, va, te, pi_train, w_used)
        res[spec.name]["params"] = ds.lgbm_params(spec.config) if ds.learner in ("lightgbm", "xgboost") else {k: ds.meta(spec.config).get(k) for k in ("hidden", "epochs", "batch_size", "lr", "weight_decay", "random_state")}
        notes[spec.name] = spec.note
        if w_used is not None:
            weights[spec.name] = w_used.tolist()
        del q
    for name, q in legacy.items():
        _log(f"[ladder:{ds.key}] legacy {name}")
        res[name] = ladder_block(name, q, y, va, te, pi_train, ds.w_true if name.startswith("S_") else None)
        notes[name] = legacy_notes[name]
    res["_meta"] = _meta(
        ds,
        t0,
        inputs=legacy_inputs,
        n_test=int(n),
        n_train=ds.n_train,
        n_pos_train=ds.n_pos.astype(int).tolist(),
        scale_pos_weight_S=ds.w_true.tolist(),
        weights_used=weights,
        label_names=ds.label_names,
        cal_split={"seed": CAL_SEED, "frac": CAL_FRAC, "n_val": int(len(va))},
        dead_label_policies=["identity", "prior(train prevalence)", "exclude(-inf)"],
        map_definition="Kaggle MAP@7 over the model's label set, rows with no positives excluded, stable argsort",
        models=notes,
    )
    return res


def part_whatif(ds: Dataset) -> dict:
    """Decompose S's loss: N raw -> N logit + a*ln w (ideal odds shift, no saturation) -> actual S."""
    t0 = time.time()
    y = ds.y("te")
    S = ds.scores(ds.S.config)
    N = ds.scores(ds.N.config)
    w = ds.spw(ds.S.config)
    zN = logit(N)
    res: dict = {"N_raw": map_at_k(y, N), "S_actual": map_at_k(y, S)}
    res["whatif_N_plus_a_lnw"] = {str(a): map_at_k(y, sigmoid(zN + a * np.log(w))) for a in (0.25, 0.5, 0.75, 1.0)}
    m = min(500_000, len(y))
    tN = np.argsort(-N[:m], axis=1, kind="stable")[:, :K]
    tI = np.argsort(-(zN[:m] + np.log(w)), axis=1, kind="stable")[:, :K]
    ov = np.array([len(set(a) & set(b)) for a, b in zip(tN, tI, strict=True)])
    res["top7_overlap_N_vs_whatif"] = {"mean": float(ov.mean()), "frac_rows_changed": float((ov < K).mean()), "n_rows": int(m)}
    tS = np.argsort(-S[:m], axis=1, kind="stable")[:, :K]
    ovS = np.array([len(set(a) & set(b)) for a, b in zip(tN, tS, strict=True)])
    res["top7_overlap_N_vs_S_actual"] = {"mean": float(ovS.mean()), "frac_rows_changed": float((ovS < K).mean()), "n_rows": int(m)}
    loss = res["N_raw"] - res["S_actual"]
    res["loss_share"] = {
        "odds_shift_part": float((res["N_raw"] - res["whatif_N_plus_a_lnw"]["1.0"]) / loss) if loss > 0 else None,
        "residual_saturation_part": float((res["whatif_N_plus_a_lnw"]["1.0"] - res["S_actual"]) / loss) if loss > 0 else None,
    }
    res["_meta"] = _meta(ds, t0, weight="scale_pos_weight of the S configuration (run_meta per_label)")
    return res


def part_bootstrap(ds: Dataset, B: int = 2000, seed: int = 42) -> dict:
    """Row-bootstrap CIs on the te split for the ladder entries (per-row AP resampled)."""
    t0 = time.time()
    y = ds.y("te")
    pi_train = ds.pi_train
    va, te = cal_split(len(y))
    entries: dict[str, np.ndarray] = {}
    models: dict[str, str] = {"S": ds.S.config, "N": ds.N.config}
    legacy, _, legacy_inputs = _santander_legacy(ds, y)
    for name, cfg in models.items():
        q = ds.scores(cfg)
        entries[f"{name}_raw"] = _row_ap(y[te], q[te])
        cal, _, _ = per_label_iso_multi(q, y, va, pi_train, ("identity", "prior"))
        for pol in ("identity", "prior"):
            entries[f"{name}_per_label_iso_{pol}"] = _row_ap(y[te], cal[pol][te])
        del cal
        entries[f"{name}_pooled_iso"] = _row_ap(y[te], pooled_iso(q, y, va)[te])
        if name == "S":
            entries["S_prior_match_label_free"] = _row_ap(y[te], prior_match_shift(q, pi_train)[0][te])
            entries["S_elkan_inversion_known_w"] = _row_ap(y[te], elkan_inversion(q, ds.spw(cfg))[te])
        del q
    for name, q in legacy.items():
        short = {"W_wgboost": "W", "Nh_lgbm_unweighted_100": "Nh"}.get(name)
        if short is None:
            continue
        entries[f"{short}_raw"] = _row_ap(y[te], q[te])
        cal, _, _ = per_label_iso_multi(q, y, va, pi_train, ("identity", "prior"))
        for pol in ("identity", "prior"):
            entries[f"{short}_per_label_iso_{pol}"] = _row_ap(y[te], cal[pol][te])
        entries[f"{short}_pooled_iso"] = _row_ap(y[te], pooled_iso(q, y, va)[te])
    entries["popularity"] = _row_ap(y[te], np.tile(pi_train, (len(te), 1)))
    n = len(next(iter(entries.values())))
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, n, size=(B, n))
    boots = {k_: np.array([v[i].mean() for i in idx]) for k_, v in entries.items()}
    res: dict = {k_: {"point": float(v.mean()), "ci95": [float(np.percentile(boots[k_], 2.5)), float(np.percentile(boots[k_], 97.5))]} for k_, v in entries.items()}
    diffs = {
        "S_per_label_iso_prior_minus_popularity": ("S_per_label_iso_prior", "popularity"),
        "S_per_label_iso_identity_minus_popularity": ("S_per_label_iso_identity", "popularity"),
        "N_per_label_iso_prior_minus_N_raw": ("N_per_label_iso_prior", "N_raw"),
        "N_raw_minus_S_per_label_iso_prior": ("N_raw", "S_per_label_iso_prior"),
        "N_raw_minus_S_raw": ("N_raw", "S_raw"),
        "S_per_label_iso_prior_minus_S_elkan_inversion_known_w": ("S_per_label_iso_prior", "S_elkan_inversion_known_w"),
        "W_per_label_iso_prior_minus_W_raw": ("W_per_label_iso_prior", "W_raw"),
    }
    res["differences"] = {k_: {"point": float((entries[a] - entries[b]).mean()), "ci95": [float(np.percentile(boots[a] - boots[b], 2.5)), float(np.percentile(boots[a] - boots[b], 97.5))]} for k_, (a, b) in diffs.items() if a in entries and b in entries}
    res["_meta"] = _meta(ds, t0, inputs=legacy_inputs, B=B, seed=seed, n_rows_with_positives_te=int(n))
    return res


def part_deploy(ds: Dataset) -> dict:
    """Deployment protocol: calibrators fitted on the validation period (Santander: last 15% of the
    training months; Instacart: each user's order n_u-1) and evaluated on ALL test rows."""
    t0 = time.time()
    pi_train = ds.pi_train
    res: dict = {}
    for spec in ds.ladder_models():
        _log(f"[deploy:{ds.key}] {spec.name}")
        q_te, q_va = ds.scores(spec.config, "te"), ds.scores(spec.config, "va")
        y_te, y_va = ds.y("te"), ds.y("va")
        q = np.vstack([q_va, q_te])
        yy = np.vstack([y_va, y_te])
        fit_idx = np.arange(len(q_va))
        ev = slice(len(q_va), None)
        r: dict = {"model": spec.name, "n_val": int(len(q_va)), "n_test": int(len(q_te)), "raw": map_at_k(y_te, q_te)}
        r["val_pos_per_label"] = y_va.sum(0).astype(int).tolist()
        cal, n_dead, _ = per_label_iso_multi(q, yy, fit_idx, pi_train)
        for pol in ("identity", "prior", "exclude"):
            r[f"per_label_iso_{pol}"] = {"map7": map_at_k(y_te, cal[pol][ev]), "n_dead_in_val": n_dead}
        del cal
        r["pooled_iso"] = map_at_k(y_te, pooled_iso(q, yy, fit_idx)[ev])
        for kind in ("offset", "platt", "beta"):
            r[f"per_label_{kind}_prior"] = map_at_k(y_te, per_label_parametric(q, yy, fit_idx, pi_train, kind)[ev])
        r["oracle_in_sample_per_label_iso"] = map_at_k(y_te, oracle_ceiling(q_te, y_te))
        r["popularity"] = map_at_k(y_te, np.tile(pi_train, (len(y_te), 1)))
        if spec.name.startswith("S_"):
            r["elkan_inversion_known_w"] = map_at_k(y_te, elkan_inversion(q_te, ds.spw(spec.config)))
        res[spec.config] = r
        del q, yy, q_te, q_va
    res["_meta"] = _meta(ds, t0, protocol="calibrators fitted on the validation period (p_va, Y_va), evaluated on all test rows")
    return res


def part_calsize(ds: Dataset, fracs=(0.3, 0.1, 0.03, 0.01, 0.003), seeds=(42, 1, 2, 3, 4)) -> dict:
    """Calibration-split size sweep: when does per-label isotonic (prior fallback) stop beating the shared map?"""
    t0 = time.time()
    y = ds.y("te")
    pi_train = ds.pi_train
    res: dict = {"fracs": list(fracs), "seeds": list(seeds), "models": {}}
    legacy, _, legacy_inputs = _santander_legacy(ds, y)
    models = [("S", ds.scores(ds.S.config)), ("N", ds.scores(ds.N.config))]
    if "W_wgboost" in legacy:
        models.append(("W", legacy["W_wgboost"]))
    for name, q in models:
        rows = []
        for fr in fracs:
            for sd in seeds:
                rng = np.random.default_rng(sd)
                idx = np.arange(len(y))
                rng.shuffle(idx)
                nv = int(len(y) * fr)
                va, te = idx[:nv], idx[nv:]
                cal_pos = y[va].sum(0)
                rec = {"frac": fr, "seed": sd, "n_cal": int(nv), "n_dead": int((cal_pos == 0).sum()), "cal_pos_median": float(np.median(cal_pos)), "cal_pos_min": int(cal_pos.min())}
                rec["raw"] = map_at_k(y[te], q[te])
                cal, _, _ = per_label_iso_multi(q, y, va, pi_train, ("prior", "identity"))
                rec["per_label_iso_prior"] = map_at_k(y[te], cal["prior"][te])
                rec["per_label_iso_identity"] = map_at_k(y[te], cal["identity"][te])
                del cal
                rec["pooled_iso"] = map_at_k(y[te], pooled_iso(q, y, va)[te])
                rows.append(rec)
                _log(f"  [calsize:{ds.key}:{name}] frac={fr} seed={sd} dead={rec['n_dead']} pl={rec['per_label_iso_prior']:.4f} pooled={rec['pooled_iso']:.4f}")
        res["models"][name] = rows
    res["_meta"] = _meta(ds, t0, inputs=legacy_inputs)
    return res


def _dead_by_frac(y, n: int, fracs=(0.001, 0.003, 0.01, 0.03, 0.1, 0.3), n_seeds: int = 10) -> dict:
    out = {}
    for fr in fracs:
        ncal = int(n * fr)
        dead = []
        for s in range(n_seeds):
            rng = np.random.default_rng(1000 + s)
            ci = rng.permutation(n)[:ncal]
            dead.append(int((np.asarray(y[ci].sum(0)).ravel() == 0).sum()))
        out[str(fr)] = {"n_cal": ncal, "dead_mean": float(np.mean(dead)), "dead_max": int(max(dead)), "dead_min": int(min(dead)), "frac_seeds_any_dead": float(np.mean([x > 0 for x in dead]))}
    return out


def part_dead_freq(ds: Dataset) -> dict:
    """Frequency of dead labels (no positives in the calibration split) as a function of the split
    size. Labels only, no training. MULAN block recomputed; dataset blocks merged into one file."""
    t0 = time.time()
    path = OUT_DIR / "dead_label_frequency.json"
    res: dict = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    if "mulan" not in res:
        import mulan_dose

        res["mulan"] = mulan_dose.dead_label_frequency()
    y = ds.y("te")
    n = len(y)
    res[ds.key] = {"L": int(y.shape[1]), "n_test": int(n), "test_pos_per_label": y.sum(0).astype(int).tolist(), "by_frac": _dead_by_frac(y, n)}
    if ds.key == "instacart":
        all_bundle = ds.labels_bundle.parent / "labels_all.npz" if ds.labels_bundle else None
        if all_bundle is not None and all_bundle.exists():
            import scipy.sparse as sp

            with np.load(all_bundle) as z:
                Y = sp.csr_matrix((z["Y_te_data"], z["Y_te_indices"], z["Y_te_indptr"]), shape=tuple(z["Y_te_shape"]))
            pos = np.asarray(Y.sum(0)).ravel().astype(int)
            res["instacart_all"] = {"L": int(Y.shape[1]), "n_test": int(Y.shape[0]), "n_labels_zero_test_pos": int((pos == 0).sum()), "by_frac": _dead_by_frac(Y, Y.shape[0])}
    res["_meta"] = {"generated_at": datetime.now(UTC).isoformat(), "n_seeds": 10, "last_dataset": ds.key, "elapsed_sec": round(time.time() - t0, 1)}
    return res


def part_tie(ds: Dataset, n_random_seeds: int = 5) -> dict:
    """Tie attribution: cells at exactly 1.0 have lost their order. Re-break those ties with the
    unweighted model's order (what a separable map cannot do), at random, or with the labels
    (oracle), keeping every unsaturated cell where it is; the MAP recovered by the unweighted
    order is the part of the residue that ties, not distortion, explain."""
    t0 = time.time()
    y = ds.y("te")
    va, te = cal_split(len(y))
    N = ds.scores(ds.N.config)
    N_raw = {"map7_all": map_at_k(y, N), "map7_te": map_at_k(y[te], N[te])}
    res: dict = {"N_raw": N_raw, "models": {}}
    for spec in [ds.S] + ds.role("cap"):
        if not ds.available(spec.config):
            continue
        q = ds.scores(spec.config)
        sat = q >= 1.0
        per_row = sat.sum(1)
        r: dict = {
            "cap": spec.cap,
            "saturated_cells_per_row": {"mean": float(per_row.mean()), "p50": float(np.median(per_row)), "p90": float(np.percentile(per_row, 90)), "frac_rows_ge1": float((per_row >= 1).mean()), "frac_rows_ge_k": float((per_row >= K).mean())},
            "frac_cells_exact_1": float(sat.mean()),
        }
        r["column_order"] = {"map7_all": map_at_k(y, q), "map7_te": map_at_k(y[te], q[te])}
        if sat.any():
            rs = []
            for s in range(n_random_seeds):
                s2 = q.copy()
                s2[sat] = 1.0 + np.random.default_rng(s).random(int(sat.sum()))
                rs.append((map_at_k(y, s2), map_at_k(y[te], s2[te])))
            r["random"] = {"map7_all_mean": float(np.mean([a for a, _ in rs])), "map7_all_sd": float(np.std([a for a, _ in rs], ddof=1)) if len(rs) > 1 else 0.0, "map7_te_mean": float(np.mean([b for _, b in rs])), "n_seeds": n_random_seeds}
            s3 = q.copy()
            s3[sat] = 1.0 + N[sat]
            r["unweighted_order"] = {"map7_all": map_at_k(y, s3), "map7_te": map_at_k(y[te], s3[te])}
            s4 = q.copy()
            s4[sat] = 1.0 + y[sat]
            r["oracle"] = {"map7_all": map_at_k(y, s4), "map7_te": map_at_k(y[te], s4[te])}
            del s2, s3, s4
            den = N_raw["map7_all"] - r["column_order"]["map7_all"]
            r["recovered_share_unweighted_order"] = float((r["unweighted_order"]["map7_all"] - r["column_order"]["map7_all"]) / den) if den > 0 else None
            r["recovered_share_oracle"] = float((r["oracle"]["map7_all"] - r["column_order"]["map7_all"]) / den) if den > 0 else None
        else:
            r["note"] = "no cell at exactly 1.0"
        res["models"][spec.name] = r
        del q, sat
    res["_meta"] = _meta(ds, t0, definition="column_order = raw stable argsort (ties resolved by column index, which is arbitrary w.r.t. popularity); other rules re-order only the cells at exactly 1.0")
    return res


def part_capsweep(ds: Dataset) -> dict:
    """Proposition 3 check: with a leaf cap c, the realized per-label shift is bounded by T*eta*c.
    Two estimates of the realized shift per label: the label-free prevalence-matching shift b_j
    (v2 estimator; search bound +-40) and the direct median of logit S - logit N over cells with
    both scores strictly inside (1e-6, 1-1e-6)."""
    t0 = time.time()
    y = ds.y("te")
    va, te = cal_split(len(y))
    pi_train = ds.pi_train
    N = ds.scores(ds.N.config)
    zN = logit(N)
    inner_N = (N > 1e-6) & (N < 1 - 1e-6)
    N_raw = map_at_k(y, N)
    res: dict = {"N_raw": N_raw, "models": {}}
    for spec in [ds.S] + ds.role("cap"):
        if not ds.available(spec.config):
            continue
        _log(f"[capsweep:{ds.key}] {spec.name}")
        q = ds.scores(spec.config)
        params = ds.lgbm_params(spec.config)
        T, eta = params.get("n_trees"), params.get("learning_rate")
        c = spec.cap
        tec = float(T * eta * c) if (c is not None and T and eta) else None
        w = ds.spw(spec.config)
        ln_w = np.log(w)
        pm, b_prior = prior_match_shift(q, pi_train)
        zq = logit(q)
        inner = inner_N & (q > 1e-6) & (q < 1 - 1e-6)
        diff = np.where(inner, zq - zN, np.nan)
        b_direct = np.nanmedian(diff, axis=0)
        n_inner = inner.sum(0)
        del diff, zq
        bound = ln_w if tec is None else np.minimum(ln_w, tec)
        r: dict = {
            "cap": c,
            "T": T,
            "eta": eta,
            "T_eta_c": tec,
            "ln_w": {"min": float(ln_w.min()), "median": float(np.median(ln_w)), "max": float(ln_w.max())},
            "b_prior": {"max_abs": float(np.abs(b_prior).max()), "median": float(np.median(b_prior)), "n_at_search_bound": int((np.abs(b_prior) >= 39.9).sum()), "per_label": b_prior.tolist()},
            "b_direct": {"max_abs": float(np.nanmax(np.abs(b_direct))), "median": float(np.nanmedian(b_direct)), "per_label": [None if np.isnan(v) else float(v) for v in b_direct], "n_inner_cells_per_label": n_inner.astype(int).tolist()},
            "ln_w_per_label": ln_w.tolist(),
            "saturation": {"frac_exact_1": float((q >= 1.0).mean()), "frac_ge_1m1e9": float((q >= 1 - 1e-9).mean()), "frac_exact_0": float((q <= 0.0).mean())},
            "map_raw": {"map7_all": map_at_k(y, q), "map7_te": map_at_k(y[te], q[te])},
            "map_prior_match_label_free": {"map7_all": map_at_k(y, pm), "map7_te": map_at_k(y[te], pm[te])},
            "map_elkan_inversion_known_w": {"map7_te": map_at_k(y[te], elkan_inversion(q, w)[te])},
            "map_whatif_N_plus_bound": {"map7_all": map_at_k(y, sigmoid(zN + bound)), "bound": "min(ln w_j, T eta c)" if tec is not None else "ln w_j"},
        }
        if tec is not None:
            r["bound_check"] = {
                "frac_labels_abs_b_prior_le_T_eta_c": float((np.abs(b_prior) <= tec + 1e-9).mean()),
                "frac_labels_abs_b_prior_le_T_eta_c_plus_0.1": float((np.abs(b_prior) <= tec + 0.1).mean()),
                "max_excess_b_prior": float((np.abs(b_prior) - tec).max()),
                # both boosters move by at most T*eta*c from the common start, so their difference is bounded by 2*T*eta*c
                "frac_labels_abs_b_direct_le_2T_eta_c": float(np.nanmean(np.abs(b_direct) <= 2 * tec + 1e-9)),
                "max_excess_b_direct_vs_2T_eta_c": float(np.nanmax(np.abs(b_direct) - 2 * tec)),
                "frac_labels_ln_w_gt_T_eta_c": float((ln_w > tec).mean()),
            }
        cal, _, _ = per_label_iso_multi(q, y, va, pi_train, ("prior",))
        r["map_per_label_iso_prior"] = {"map7_te": map_at_k(y[te], cal["prior"][te])}
        # The unweighted twin with the same cap (added after the pre-submission audit): the control
        # that says whether a capped-and-calibrated weighted arm gains from the weight or from the cap.
        twin_cfg = f"unweighted_mds{c:g}" if c is not None else None
        if twin_cfg is not None and ds.available(twin_cfg):
            _log(f"[capsweep:{ds.key}]   twin {twin_cfg}")
            qn = ds.scores(twin_cfg)
            twin_params = ds.lgbm_params(twin_cfg)
            assert float(twin_params.get("max_delta_step") or 0.0) == float(c), (twin_cfg, twin_params)
            cal_n, _, _ = per_label_iso_multi(qn, y, va, pi_train, ("prior",))
            ceil_n = oracle_ceiling(qn, y)
            whatif = sigmoid(logit(qn) + ln_w)  # the ideal odds shift applied to the capped unweighted twin
            n_raw_all, n_raw_te = map_at_k(y, qn), map_at_k(y[te], qn[te])
            s_raw_te = r["map_raw"]["map7_te"]
            loss_te = n_raw_te - s_raw_te
            r["unweighted_twin"] = {
                "config": twin_cfg,
                "map_raw": {"map7_all": n_raw_all, "map7_te": n_raw_te},
                "map_per_label_iso_prior": {"map7_te": map_at_k(y[te], cal_n["prior"][te])},
                "oracle_in_sample_per_label_iso": {"map7_all": map_at_k(y, ceil_n)},
                "map_whatif_N_plus_lnw": {"map7_te": map_at_k(y[te], whatif[te])},
                "loss_te": loss_te,
                "odds_shift_share_te": float((n_raw_te - map_at_k(y[te], whatif[te])) / loss_te) if loss_te > 0 else None,
                "saturation": {"frac_exact_1": float((qn >= 1.0).mean())},
                "within_label_auc_mean_sub200k": within_label_auc(qn, y),
            }
            del qn, cal_n, ceil_n, whatif
        del cal, pm, q
        res["models"][spec.name] = r
    res["_meta"] = _meta(ds, t0, note="b_prior: label-free prevalence-matching shift (bisection on [-40, 40]); b_direct: per-label median of logit S - logit N over cells strictly inside (1e-6, 1-1e-6) in both models")
    return res


def part_seeds(ds: Dataset) -> dict:
    """Mean +- SD over the three 90% train-row draws of the matched pair (LightGBM's seed is a
    no-op without subsampling on Instacart), for the headline ladder entries."""
    t0 = time.time()
    y = ds.y("te")
    va, te = cal_split(len(y))
    pi_train = ds.pi_train
    draws = []
    for s in range(3):
        sS, sN = ds.spec(f"weighted_sub{s}"), ds.spec(f"unweighted_sub{s}")
        if not (ds.available(sS.config) and ds.available(sN.config)):
            continue
        _log(f"[seeds:{ds.key}] draw {s}")
        S = ds.scores(sS.config)
        N = ds.scores(sN.config)
        w = ds.spw(sS.config)
        rec: dict = {"draw": s, "n_train": int(ds.meta(sS.config)["n_train"])}
        rec["S_raw"] = {"map7_all": map_at_k(y, S), "map7_te": map_at_k(y[te], S[te])}
        rec["N_raw"] = {"map7_all": map_at_k(y, N), "map7_te": map_at_k(y[te], N[te])}
        for name, q in (("S", S), ("N", N)):
            cal, n_dead, _ = per_label_iso_multi(q, y, va, pi_train, ("prior",))
            rec[f"{name}_per_label_iso_prior"] = {"map7_te": map_at_k(y[te], cal["prior"][te]), "n_dead_in_cal": n_dead}
            rec[f"{name}_pooled_iso"] = {"map7_te": map_at_k(y[te], pooled_iso(q, y, va)[te])}
            oc = oracle_ceiling(q, y)
            rec[f"{name}_oracle"] = {"map7_te": map_at_k(y[te], oc[te])}
            rec[f"{name}_saturation_frac_exact_1"] = float((q >= 1.0).mean())
            del cal, oc
        rec["S_elkan_inversion_known_w"] = {"map7_te": map_at_k(y[te], elkan_inversion(S, w)[te])}
        whatif = map_at_k(y, sigmoid(logit(N) + np.log(w)))
        loss = rec["N_raw"]["map7_all"] - rec["S_raw"]["map7_all"]
        rec["whatif_N_plus_lnw"] = {"map7_all": whatif}
        rec["loss_share_odds_shift"] = float((rec["N_raw"]["map7_all"] - whatif) / loss) if loss > 0 else None
        draws.append(rec)
        del S, N
    res: dict = {"draws": draws, "summary": {}}
    if draws:
        def collect(getter):
            vals = np.array([getter(d) for d in draws], dtype=np.float64)
            return {"mean": float(vals.mean()), "sd": float(vals.std(ddof=1)) if len(vals) > 1 else None, "values": vals.tolist()}

        keys = {
            "S_raw_te": lambda d: d["S_raw"]["map7_te"],
            "N_raw_te": lambda d: d["N_raw"]["map7_te"],
            "S_per_label_iso_prior_te": lambda d: d["S_per_label_iso_prior"]["map7_te"],
            "N_per_label_iso_prior_te": lambda d: d["N_per_label_iso_prior"]["map7_te"],
            "S_pooled_iso_te": lambda d: d["S_pooled_iso"]["map7_te"],
            "S_oracle_te": lambda d: d["S_oracle"]["map7_te"],
            "N_oracle_te": lambda d: d["N_oracle"]["map7_te"],
            "S_elkan_inversion_known_w_te": lambda d: d["S_elkan_inversion_known_w"]["map7_te"],
            "S_saturation_frac_exact_1": lambda d: d["S_saturation_frac_exact_1"],
            "loss_share_odds_shift": lambda d: d["loss_share_odds_shift"] if d["loss_share_odds_shift"] is not None else np.nan,
        }
        res["summary"] = {k: collect(g) for k, g in keys.items()}
    res["_meta"] = _meta(ds, t0, protocol="90% train-row draws, seeds 0/1/2, LightGBM configuration unchanged", n_draws=len(draws))
    return res


# --------------------------------------------------------------------------------------
# ECIR revision (2026-09): Precision/Recall/NDCG beside MAP, the personal-frequency baseline and the
# raw-margin arm. New result files only; the canonical parts above are unchanged.
# --------------------------------------------------------------------------------------


def _y_from_bundle(ds: Dataset, split: str = "te") -> np.ndarray:
    """Labels from the N configuration's arrays when present, else from the label bundle (Instacart),
    restricted to the configuration's label columns."""
    if ds.available(ds.N.config):
        return ds.y(split)
    import scipy.sparse as sp

    with np.load(ds.labels_bundle) as z:
        name = f"Y_{split}"
        m = sp.csr_matrix((z[f"{name}_data"], z[f"{name}_indices"], z[f"{name}_indptr"]), shape=tuple(z[f"{name}_shape"]))
    cols = ds.meta(ds.N.config).get("label_cols")
    return np.asarray((m if cols is None else m[:, cols]).todense()).astype(np.int8)


def metrics_block(q: np.ndarray, y: np.ndarray, va: np.ndarray, te: np.ndarray, pi_train: np.ndarray, w_used: np.ndarray | None, rows_out: dict | None = None, rows_tag: str | None = None) -> dict:
    """The ladder rungs of ``ladder_block`` scored with MAP@7, P@7, R@7 and NDCG@7 on one ranking
    (``topk_metrics``). ``rows_out[rows_tag + "_raw"|"_per_label_iso_prior"]`` receives the per-row
    metrics of the te split for the paired bootstrap."""
    from topk_metrics import metrics_at_k, row_metrics

    def both(p):
        return {"te": metrics_at_k(y[te], p[te]), "all": metrics_at_k(y, p)}

    def te_only(p):
        return {"te": metrics_at_k(y[te], p[te])}

    r: dict = {"raw": both(q)}
    if rows_out is not None:
        rows_out[f"{rows_tag}_raw"] = row_metrics(y[te], q[te])
    cal, n_dead, _dead = per_label_iso_multi(q, y, va, pi_train)
    for pol in ("identity", "prior", "exclude"):
        r[f"per_label_iso_{pol}"] = te_only(cal[pol]) | {"n_dead_in_cal": n_dead}
    if rows_out is not None:
        rows_out[f"{rows_tag}_per_label_iso_prior"] = row_metrics(y[te], cal["prior"][te])
    del cal
    r["pooled_iso"] = te_only(pooled_iso(q, y, va))
    for kind in ("offset", "platt", "beta"):
        r[f"per_label_{kind}_prior"] = te_only(per_label_parametric(q, y, va, pi_train, kind))
    oc = oracle_ceiling(q, y)
    r["oracle_in_sample_per_label_iso"] = both(oc)
    del oc
    if w_used is not None:
        inv = elkan_inversion(q, w_used)
        r["elkan_inversion_known_w"] = both(inv)
        del inv
        pm, _b = prior_match_shift(q, pi_train)
        r["prior_match_shift_label_free"] = both(pm)
        del pm
    return r


METRIC_NAMES = ("map7", "prec7", "rec7", "ndcg7")


def _boot_table(rows: dict[str, dict[str, np.ndarray]], diffs: dict[str, tuple[str, str]], B: int, seed: int) -> dict:
    from topk_metrics import bootstrap_ci

    n = len(next(iter(rows.values()))["map"])
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, n, size=(B, n))  # the same draw as part_bootstrap
    ent = {k: {f"{m}7": bootstrap_ci(v[m], None, idx) for m in ("map", "prec", "rec", "ndcg")} for k, v in rows.items()}
    dif = {k: {f"{m}7": bootstrap_ci(rows[a][m], rows[b][m], idx) for m in ("map", "prec", "rec", "ndcg")} for k, (a, b) in diffs.items() if a in rows and b in rows}
    return {"B": B, "seed": seed, "n_rows_with_positives_te": int(n), "entries": ent, "differences": dif}


def part_metrics(ds: Dataset, B: int = 2000, seed: int = 42, core_only: bool = False) -> dict:
    """P@7, R@7 and NDCG@7 next to MAP@7 for every ladder rung (test-split protocol), the deployment
    protocol on the S and N arms, and paired row-bootstrap intervals of the headline differences."""
    from topk_metrics import metrics_at_k, row_metrics

    t0 = time.time()
    y = ds.y("te")
    n = len(y)
    va, te = cal_split(n)
    pi_train = ds.pi_train
    res: dict = {}
    pop = np.tile(pi_train, (n, 1))
    res["popularity_train_prevalence"] = {"te": metrics_at_k(y[te], pop[te]), "all": metrics_at_k(y, pop)}
    rows: dict[str, dict[str, np.ndarray]] = {"popularity": row_metrics(y[te], pop[te])}
    del pop
    order = [s for s in ds.ladder_models() if not core_only or s.role in ("S", "N")]
    for spec in order:
        _log(f"[metrics:{ds.key}] {spec.name} ({spec.config})")
        q = ds.scores(spec.config)
        w_used = ds.spw(spec.config) if spec.name.startswith("S_") else None
        tag = spec.role if spec.role in ("S", "N") else None
        res[spec.name] = metrics_block(q, y, va, te, pi_train, w_used, rows if tag else None, tag)
        del q
    # deployment protocol (calibrators fitted on the validation period, evaluated on all test rows), S and N only
    res["deploy"] = {}
    for spec in (ds.S, ds.N):
        if not ds.available(spec.config):
            continue
        _log(f"[metrics:{ds.key}] deploy {spec.name}")
        q_te, q_va = ds.scores(spec.config, "te"), ds.scores(spec.config, "va")
        y_te, y_va = ds.y("te"), ds.y("va")
        q = np.vstack([q_va, q_te])
        yy = np.vstack([y_va, y_te])
        cal, n_dead, _ = per_label_iso_multi(q, yy, np.arange(len(q_va)), pi_train, ("prior",))
        res["deploy"][spec.config] = {"model": spec.name, "n_val": int(len(q_va)), "n_test": int(len(q_te)), "raw": metrics_at_k(y_te, q_te), "per_label_iso_prior": metrics_at_k(y_te, cal["prior"][len(q_va) :]), "n_dead_in_val": n_dead}
        del q, yy, cal, q_te, q_va
    diffs = {
        "N_raw_minus_S_per_label_iso_prior": ("N_raw", "S_per_label_iso_prior"),
        "S_per_label_iso_prior_minus_S_raw": ("S_per_label_iso_prior", "S_raw"),
        "N_raw_minus_S_raw": ("N_raw", "S_raw"),
        "N_per_label_iso_prior_minus_N_raw": ("N_per_label_iso_prior", "N_raw"),
        "S_per_label_iso_prior_minus_popularity": ("S_per_label_iso_prior", "popularity"),
    }
    res["bootstrap"] = _boot_table(rows, diffs, B, seed)
    res["_meta"] = _meta(
        ds,
        t0,
        core_only=core_only,
        cal_split={"seed": CAL_SEED, "frac": CAL_FRAC, "n_val": int(len(va))},
        metric_definitions="one stable argsort per row on the rows with >= 1 positive (as MAP@7): P@7 = hits/7, R@7 = hits/n_pos, NDCG@7 with binary gains and the ideal DCG of min(n_pos, 7) hits",
        deploy_protocol="calibrators fitted on the validation period (p_va, Y_va), evaluated on all test rows; S and N arms only",
    )
    return res


def part_ptopfreq(ds: Dataset, processed_dir: Path, B: int = 2000, seed: int = 42, chunk_rows: int = 16384) -> dict:
    """Personal-frequency baselines on Instacart from the processed feature bundle: each user's own
    purchase counts over the label products (P-TopFreq), with a recency tie-break and with the
    popularity fallback for the products the user never bought (GP-TopFreq-like), beside popularity
    and, where the arrays are present, the LightGBM N raw and S repaired rungs (paired bootstrap)."""
    import scipy.sparse as sp

    from topk_metrics import bootstrap_ci, row_metrics

    sys.path.insert(0, str(HERE / "instacart_train"))
    from build_features import load_csr_bundle  # noqa: PLC0415

    t0 = time.time()
    feats = processed_dir / "features.npz"
    names = json.loads((processed_dir / "feature_names.json").read_text(encoding="utf-8"))
    n_dense, fnames = int(names["n_dense"]), names["names"]
    y = _y_from_bundle(ds, "te")
    n, L = y.shape
    va, te = cal_split(n)
    labels = ds.label_names
    for j in range(L):
        assert fnames[n_dense + j] == f"prod_cnt[{labels[j]}]", (j, fnames[n_dense + j], labels[j])
        assert fnames[n_dense + L + j] == f"prod_since[{labels[j]}]", (j, fnames[n_dense + L + j])
    X_te = load_csr_bundle(feats, ("X_te",))["X_te"]
    assert X_te.shape[0] == n, (X_te.shape, n)
    with np.load(processed_dir / "split.npz") as z:
        split_keys = list(z.files)
    cnt = sp.csr_matrix(X_te[:, n_dense : n_dense + L])
    since = sp.csr_matrix(X_te[:, n_dense + L : n_dense + 2 * L])
    del X_te
    since_max = float(since.max())
    pi_train = ds.pi_train
    variants = ("ptopfreq", "ptopfreq_recency", "ptopfreq_pop", "ptopfreq_recency_pop", "popularity")
    rows_all: dict[str, list] = {v: [] for v in variants}
    n_prior = np.zeros(n, np.int64)
    pos_cells = repeat_cells = 0
    rows_all_repeat = np.zeros(n, bool)
    keep_all = y.sum(1) > 0
    for i0 in range(0, n, chunk_rows):
        i1 = min(i0 + chunk_rows, n)
        c = cnt[i0:i1].toarray().astype(np.float64)
        s_ = since[i0:i1].toarray().astype(np.float64)
        bought = c > 0
        rec = np.where(bought, 1.0 - s_ / (since_max + 1.0), 0.0)  # in (0, 1): more recent = larger, never crosses a count step
        yb = y[i0:i1]
        n_prior[i0:i1] = bought.sum(1)
        pos_cells += int(yb.sum())
        repeat_cells += int((yb.astype(bool) & bought).sum())
        rows_all_repeat[i0:i1] = (yb.sum(1) > 0) & ((yb.astype(bool) & ~bought).sum(1) == 0)
        scores = {
            "ptopfreq": c,
            "ptopfreq_recency": c + rec,
            "ptopfreq_pop": np.where(bought, 1.0 + c, pi_train),
            "ptopfreq_recency_pop": np.where(bought, 1.0 + c + rec, pi_train),
            "popularity": np.tile(pi_train, (i1 - i0, 1)),
        }
        for v in variants:
            rows_all[v].append(row_metrics(yb, scores[v]))
        del c, s_, rec, scores
    kept_idx = np.flatnonzero(keep_all)
    te_on_kept = np.isin(kept_idx, te)
    rows: dict[str, dict[str, np.ndarray]] = {}
    res: dict = {"variants": {}}
    for v in variants:
        r = {m: np.concatenate([b[m] for b in rows_all[v]]) for m in ("map", "prec", "rec", "ndcg")}
        rows[v] = {m: a[te_on_kept] for m, a in r.items()}
        res["variants"][v] = {"te": {f"{m}7": float(a[te_on_kept].mean()) for m, a in r.items()}, "all": {f"{m}7": float(a.mean()) for m, a in r.items()}}
    res["definitions"] = {
        "ptopfreq": "the user's purchase count of the product in the orders before the reference order (prod_cnt block); never bought = 0; ties by column index (stable argsort)",
        "ptopfreq_recency": "ptopfreq + (1 - since/(since_max+1)) on bought products: the same count order, more recent first among equal counts",
        "ptopfreq_pop": "bought products first by count (1 + count), never-bought products by training prevalence (GP-TopFreq-like fallback)",
        "ptopfreq_recency_pop": "both tie-break and fallback",
        "popularity": "training prevalence, the same for every user",
    }
    res["prior_products"] = {"frac_rows_lt_k": float((n_prior < K).mean()), "frac_rows_zero": float((n_prior == 0).mean()), "median": float(np.median(n_prior)), "mean": float(n_prior.mean()), "k": K}
    res["coverage"] = {"frac_pos_rows_all_repeats": float(rows_all_repeat[keep_all].mean()), "frac_pos_cells_repeat": float(repeat_cells / max(pos_cells, 1))}
    best = max((v for v in variants if v != "popularity"), key=lambda v: res["variants"][v]["te"]["map7"])
    res["best_variant_te_map"] = best
    # the model rungs it is compared with (arrays permitting): N raw and S repaired, LightGBM
    diffs = {}
    if ds.available(ds.N.config) and ds.available(ds.S.config):
        for spec, tag in ((ds.N, "N"), (ds.S, "S")):
            _log(f"[ptopfreq:{ds.key}] model rows {spec.name}")
            q = ds.scores(spec.config)
            rows[f"{tag}_raw"] = row_metrics(y[te], q[te])
            if tag == "S":
                cal, _, _ = per_label_iso_multi(q, y, va, pi_train, ("prior",))
                rows["S_per_label_iso_prior"] = row_metrics(y[te], cal["prior"][te])
                del cal
            del q
        diffs = {
            f"N_raw_minus_{best}": ("N_raw", best),
            f"S_per_label_iso_prior_minus_{best}": ("S_per_label_iso_prior", best),
            f"S_raw_minus_{best}": ("S_raw", best),
            f"{best}_minus_popularity": (best, "popularity"),
        }
    else:
        diffs = {f"{best}_minus_popularity": (best, "popularity")}
    res["bootstrap"] = _boot_table(rows, diffs, B, seed)
    res["_meta"] = _meta(
        ds,
        t0,
        inputs={"features.npz": sha256(feats), "labels_topN.npz": sha256(ds.labels_bundle) if ds.labels_bundle else None},
        features={"path": feats.name, "n_dense": n_dense, "cnt_cols": [n_dense, n_dense + L], "since_cols": [n_dense + L, n_dense + 2 * L], "since_max": since_max, "split_npz_keys": split_keys},
        cal_split={"seed": CAL_SEED, "frac": CAL_FRAC, "n_val": int(len(va))},
        row_order_check="X_te rows are the test rows of split.npz in order; predictions.npz Y_te is asserted equal to labels_topN Y_te by Dataset._assert_bundle",
    )
    return res


def part_margin(ds: Dataset) -> dict:
    """The raw-margin arm: the same LightGBM pair retrained with its raw margins stored. Four
    representations of one model are ranked: the stored float32 probability (p32, what every other
    part reads), the float64 probability (p64), the float32 margin (m32) and the float64 margin
    (m64). Saturation, the ties that each representation leaves and what the margins recover."""
    from topk_metrics import metrics_at_k

    t0 = time.time()
    y = ds.y("te")
    va, te = cal_split(len(y))
    pi_train = ds.pi_train
    base_key = ds.key.removesuffix("_margin")  # santander_margin -> santander, instacart_margin -> instacart
    with np.load(ds.margins_npz(ds.N.config)) as z:
        # Santander stores float64 margins and probabilities; Instacart (T2) stores float32 margins only
        has64 = "p_te_f64" in z.files
    thr_f = math.log1p(-(2.0**-25)) - math.log(2.0**-25)  # a margin at or above this rounds to 1.0f
    thr_d = math.log1p(-(2.0**-54)) - math.log(2.0**-54)
    res: dict = {"thresholds_nat": {"float32_rounds_to_one": thr_f, "float64_rounds_to_one": thr_d}, "arms": {}}
    raw_te: dict[str, dict[str, float]] = {}
    for spec in (ds.N, ds.S):
        _log(f"[margin:{ds.key}] {spec.name}")
        p32 = ds.scores(spec.config)
        m64 = ds.margins(spec.config, "te", key="m_te")
        m32 = m64.astype(np.float32).astype(np.float64)
        if has64:
            p64 = ds.margins(spec.config, "te", key="p_te_f64")
            reps = {"p32": p32, "p64": p64, "m32": m32, "m64": m64}
        else:
            p64 = None
            reps = {"p32": p32, "m32": m32}
        arm: dict = {"representations": {}, "saturation": {}, "ties": {}}
        for name, s in reps.items():
            cal, n_dead, _ = per_label_iso_multi(s, y, va, pi_train, ("prior",))
            arm["representations"][name] = {"raw": {"te": metrics_at_k(y[te], s[te]), "all": metrics_at_k(y, s)}, "per_label_iso_prior": {"te": metrics_at_k(y[te], cal["prior"][te]), "n_dead_in_cal": n_dead}}
            del cal
        raw_te[spec.role] = {name: arm["representations"][name]["raw"]["te"]["map7"] for name in reps}
        sat32 = p32 >= 1.0
        if has64:
            arm["saturation"] = {
                "frac_p32_exact_1": float(sat32.mean()),
                "frac_p64_exact_1": float((p64 >= 1.0).mean()),
                "frac_m64_ge_float32_threshold": float((m64 >= thr_f).mean()),
                "frac_m64_ge_float64_threshold": float((m64 >= thr_d).mean()),
                "max_margin": float(m64.max()),
                "frac_p32_ne_p64_cast": float((p32 != p64.astype(np.float32).astype(np.float64)).mean()),
            }
        else:
            arm["saturation"] = {
                "frac_p32_exact_1": float(sat32.mean()),
                "frac_m32_ge_float32_threshold": float((m32 >= thr_f).mean()),
                "max_margin": float(m32.max()),
            }
        per_row = sat32.sum(1)
        multi = per_row >= 2
        if multi.any():
            unresolved64 = unresolved32 = unresolved_p64 = 0
            total = 0
            full64 = full32 = 0
            for i in np.flatnonzero(multi):
                cols = np.flatnonzero(sat32[i])
                total += len(cols)
                u32 = len(np.unique(m32[i, cols]))
                unresolved32 += len(cols) - u32
                full32 += u32 == len(cols)
                if has64:
                    u64 = len(np.unique(m64[i, cols]))
                    unresolved64 += len(cols) - u64
                    unresolved_p64 += len(cols) - len(np.unique(p64[i, cols]))
                    full64 += u64 == len(cols)
            if has64:
                arm["ties"] = {
                    "n_rows_with_ge2_saturated_cells": int(multi.sum()),
                    "frac_rows_with_ge2_saturated_cells": float(multi.mean()),
                    "saturated_cells_in_those_rows": int(total),
                    "frac_tied_cells_resolved_by_m64": float(1.0 - unresolved64 / total),
                    "frac_tied_cells_resolved_by_m32": float(1.0 - unresolved32 / total),
                    "frac_tied_cells_resolved_by_p64": float(1.0 - unresolved_p64 / total),
                    "frac_rows_fully_resolved_by_m64": float(full64 / multi.sum()),
                }
            else:
                arm["ties"] = {
                    "n_rows_with_ge2_saturated_cells": int(multi.sum()),
                    "frac_rows_with_ge2_saturated_cells": float(multi.mean()),
                    "saturated_cells_in_those_rows": int(total),
                    "frac_tied_cells_resolved_by_m32": float(1.0 - unresolved32 / total),
                    "frac_rows_fully_resolved_by_m32": float(full32 / multi.sum()),
                }
        else:
            arm["ties"] = {"note": "no row with two or more cells at exactly 1.0"}
        res["arms"][spec.role] = arm | {"model": spec.name, "config": spec.config}
        del p32, p64, m64, m32, reps, sat32
    loss = raw_te["N"]["p32"] - raw_te["S"]["p32"]
    alt = ("p64", "m32", "m64") if has64 else ("m32",)
    res["recovery"] = {
        "loss_te_p32": loss,
        "S_delta_map7_te": {name: raw_te["S"][name] - raw_te["S"]["p32"] for name in alt},
        "S_share_of_pair_loss": {name: (raw_te["S"][name] - raw_te["S"]["p32"]) / loss if loss > 0 else None for name in alt},
        "note": "the loss is this retrained pair's own (N p32 raw - S p32 raw on the te split); every comparison is within the pair",
    }
    # is the retrained pair the canonical one? record the distance (Santander: it is not; Instacart on the
    # machine that trained the released pair: checked here)
    identical = False
    lad_path = OUT_DIR / f"{base_key}_ladder.json"
    if lad_path.exists():
        lad = json.loads(lad_path.read_text(encoding="utf-8"))
        chk = {}
        for spec, key in ((ds.S, "S_lgbm_spw"), (ds.N, "N_lgbm_unweighted")):
            canon_h = lad["_meta"]["inputs"].get(f"{base_key}/{spec.config}/predictions.npz")
            h = sha256(ds.npz(spec.config))
            chk[spec.config] = {"sha256": h, "canonical_sha256": canon_h, "identical_file": h == canon_h, "map7_te_p32": raw_te[spec.role]["p32"], "canonical_map7_te": lad[key]["raw"]["map7_te"]}
        identical = all(c["identical_file"] for c in chk.values())
        note = (
            "retrained with the same data, script, configuration and environment as the released pair; both predictions.npz files are byte-identical to the released arrays, so the stored margins are those of the released pair"
            if identical
            else "retrained on a second machine with the same data, script and configuration; LightGBM does not reproduce the canonical arrays bit for bit"
        )
        res["retrain_check"] = {"note": note, "models": chk}
    representations = (
        "p32 = predictions.npz p_te (float32, the stored array every other part reads); p64 = the same probabilities before the float32 cast; m32/m64 = raw margins (log-odds) in float32/float64"
        if has64
        else "p32 = predictions.npz p_te (float32, the stored array every other part reads); m32 = raw margins (log-odds) stored in float32 by the trainer"
    )
    res["_meta"] = _meta(ds, t0, second_machine_pair=not identical, cal_split={"seed": CAL_SEED, "frac": CAL_FRAC, "n_val": int(len(va))}, representations=representations)
    return res


def part_custsplit(ds: Dataset, ids_path: Path, B: int = 1000, seed: int = 42) -> dict:
    """Customer-grouped calibration split (ECIR revision, T3; docs/ecir_plan.md, pre-registered 2026-09-15).

    The released test-split protocol fits calibrators on a random 30% of the test rows, so one customer can have
    rows on both sides. Here the calibration rows are all test-period rows of a random 30% of the customers
    (default_rng(42) permutation of the sorted unique ncodpers from code/santander_train/customer_ids.py) and the
    evaluation rows are the other customers' rows. For S and N: raw and per-label isotonic (prior fallback) MAP@7
    under both splits, with customer-cluster bootstrap intervals (B draws of customers with replacement)."""
    t0 = time.time()
    y = ds.y("te")
    with np.load(ids_path) as z:
        cust = z["te_ncodpers"]
    if len(cust) != len(y):
        raise SystemExit(f"{ids_path}: {len(cust)} customer ids for {len(y)} test rows")
    uniq, inv = np.unique(cust, return_inverse=True)
    n_cust = len(uniq)
    in_cal = np.zeros(n_cust, dtype=bool)
    in_cal[np.random.default_rng(CAL_SEED).permutation(n_cust)[: int(n_cust * CAL_FRAC)]] = True
    splits = {"customer_grouped": (np.flatnonzero(in_cal[inv]), np.flatnonzero(~in_cal[inv])), "released_row_split": cal_split(len(y))}
    va_r, te_r = splits["released_row_split"]
    has_cal_row = np.zeros(n_cust, dtype=bool)
    has_cal_row[inv[va_r]] = True
    res: dict = {
        "customers": {
            "n_test_rows": int(len(y)),
            "n_customers": int(n_cust),
            "n_calibration_customers": int(in_cal.sum()),
            "released_split_evaluation_rows_whose_customer_has_a_calibration_row": float(has_cal_row[inv[te_r]].mean()),
        },
        "arms": {},
    }
    pi_train = ds.pi_train
    rng = np.random.default_rng(seed)

    def ci(v: list[float]) -> list[float]:
        return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]

    for spec in (ds.S, ds.N):
        _log(f"[custsplit:{ds.key}] {spec.name}")
        q = ds.scores(spec.config)
        arm: dict = {"model": spec.name, "config": spec.config}
        for split_name, (va, te) in splits.items():
            cal, n_dead, _ = per_label_iso_multi(q, y, va, pi_train, ("prior",))
            keep = y[te].sum(1) > 0
            raw = _row_ap(y[te], q[te])
            rep = _row_ap(y[te], cal["prior"][te])
            del cal
            present, c_local = np.unique(inv[te][keep], return_inverse=True)  # customer of every evaluated row
            n_c = len(present)
            s_raw = np.bincount(c_local, weights=raw, minlength=n_c)
            s_rep = np.bincount(c_local, weights=rep, minlength=n_c)
            cnt = np.bincount(c_local, minlength=n_c).astype(np.float64)
            b_raw, b_rep, b_diff = [], [], []
            for _ in range(B):
                w = np.bincount(rng.integers(0, n_c, size=n_c), minlength=n_c).astype(np.float64)
                n_rows = float((w * cnt).sum())
                r_raw, r_rep = float((w * s_raw).sum()) / n_rows, float((w * s_rep).sum()) / n_rows
                b_raw.append(r_raw)
                b_rep.append(r_rep)
                b_diff.append(r_rep - r_raw)
            arm[split_name] = {
                "n_calibration_rows": int(len(va)),
                "n_evaluation_rows": int(len(te)),
                "n_evaluation_rows_with_positives": int(keep.sum()),
                "n_evaluation_customers_with_positives": int(n_c),
                "n_dead_in_cal": int(n_dead),
                "raw_map7": float(raw.mean()),
                "per_label_iso_prior_map7": float(rep.mean()),
                "cluster_bootstrap": {"raw_ci95": ci(b_raw), "per_label_iso_prior_ci95": ci(b_rep), "repair_minus_raw": {"point": float(rep.mean() - raw.mean()), "ci95": ci(b_diff)}},
            }
        arm["grouped_minus_released_repair"] = arm["customer_grouped"]["per_label_iso_prior_map7"] - arm["released_row_split"]["per_label_iso_prior_map7"]
        res["arms"][spec.role] = arm
        del q
    gap = abs(res["arms"]["S"]["grouped_minus_released_repair"])
    res["decision"] = {
        "rule": "S arm: |customer-grouped repair - released repair| <= 0.010 -> one sentence with the number in Limitations; otherwise both values in Sec. 3",
        "abs_difference": gap,
        "outcome": "limitations_sentence" if gap <= 0.010 else "both_values_in_section_3",
    }
    res["_meta"] = _meta(ds, t0, inputs={f"customer_ids/{ids_path.name}": sha256(ids_path)}, B=B, seed=seed, cal_split={"seed": CAL_SEED, "frac": CAL_FRAC, "unit": "customer (default_rng permutation of the sorted unique ncodpers)"})
    return res


# --------------------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------------------

DATASET_PARTS = ("ladder", "santander", "whatif", "bootstrap", "deploy", "calsize", "dead_freq", "tie", "capsweep", "seeds", "metrics", "ptopfreq", "margin", "custsplit")
GLOBAL_PARTS = ("mulan", "mulan_stats", "mulan_tau", "mulan_tau_wide", "mulan_metrics", "leaf", "synthetic")


def main() -> None:
    global N_JOBS
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="santander", help="santander | instacart | santander_mlp | instacart_mlp | santander_xgb | santander_margin")
    ap.add_argument("--part", choices=DATASET_PARTS + GLOBAL_PARTS, default="ladder")
    ap.add_argument("--datasets", nargs="*", default=None, help="MULAN dataset subset (mulan parts only)")
    ap.add_argument("--arrays-dir", type=Path, default=None, help="override the prediction-array directory of --dataset")
    ap.add_argument("--labels-bundle", type=Path, default=None, help="override the label bundle used for the consistency asserts")
    ap.add_argument("--n-jobs", type=int, default=N_JOBS)
    ap.add_argument("--out-dir", type=Path, default=None, help="override results/ (smoke tests)")
    ap.add_argument("--log", type=Path, default=None)
    ap.add_argument("--processed-dir", type=Path, default=None, help="ptopfreq: the Instacart processed bundle (features.npz, feature_names.json, split.npz)")
    ap.add_argument("--core-only", action="store_true", help="metrics: the S and N arms only")
    ap.add_argument("--customer-ids", type=Path, default=None, help="custsplit: te_ncodpers written by code/santander_train/customer_ids.py")
    args = ap.parse_args()
    N_JOBS = int(args.n_jobs)
    global OUT_DIR
    if args.out_dir is not None:
        OUT_DIR = args.out_dir
    if args.log is not None:
        args.log.parent.mkdir(parents=True, exist_ok=True)
        sys.stdout = sys.stderr = open(args.log, "a", encoding="utf-8", buffering=1)  # noqa: SIM115

    part = "ladder" if args.part == "santander" else args.part
    if part in GLOBAL_PARTS:
        import leaf_check
        import mulan_dose
        import synthetic_check

        if part == "mulan":
            res, out = mulan_dose.run(args.datasets), OUT_DIR / "mulan_dose_response.json"
        elif part == "mulan_stats":
            # keep the v2 envelope: make_tables.py reads ["datasets"], and the cal split is
            # what makes these counts meaningful, so it is recorded next to them
            res = {"datasets": mulan_dose.calibration_stats(args.datasets),
                   "_meta": {"generated_at": datetime.now(UTC).isoformat(),
                             "cal_split": {"seed": mulan_dose.CAL_SEED, "frac": mulan_dose.CAL_FRAC}}}
            out = OUT_DIR / "mulan_cal_stats.json"
        elif part == "mulan_tau":
            res, out = mulan_dose.run_tau_selection(args.datasets), OUT_DIR / "mulan_tau_select.json"
        elif part == "mulan_tau_wide":  # ECIR revision: the same rule on the grid that continues past 10
            res, out = mulan_dose.run_tau_selection(args.datasets, taus=mulan_dose.TAUS_WIDE), OUT_DIR / "mulan_tau_select_wide.json"
        elif part == "mulan_metrics":  # ECIR revision: P@K / R@K / NDCG@K on the MULAN cells
            res, out = mulan_dose.run_metrics(args.datasets), OUT_DIR / "mulan_metrics.json"
        elif part == "leaf":
            res, out = leaf_check.run(), OUT_DIR / "leaf_check.json"
        else:
            res, out = synthetic_check.run(), OUT_DIR / "synthetic_check.json"
    else:
        ds = get_dataset(args.dataset, args.arrays_dir)
        if args.labels_bundle is not None:
            ds.labels_bundle = args.labels_bundle
        _log(f"dataset {ds.key}: arrays {ds.arrays_dir}; available models {[s.name for s in ds.specs if ds.available(s.config)]}")
        fn = {"ladder": part_ladder, "whatif": part_whatif, "bootstrap": part_bootstrap, "deploy": part_deploy, "calsize": part_calsize, "dead_freq": part_dead_freq, "tie": part_tie, "capsweep": part_capsweep, "seeds": part_seeds, "metrics": part_metrics, "ptopfreq": part_ptopfreq, "margin": part_margin, "custsplit": part_custsplit}[part]
        if part == "metrics":
            res = part_metrics(ds, core_only=args.core_only)
        elif part == "ptopfreq":
            if args.processed_dir is None:
                raise SystemExit("--part ptopfreq needs --processed-dir")
            res = part_ptopfreq(ds, args.processed_dir)
        elif part == "custsplit":
            if args.customer_ids is None:
                raise SystemExit("--part custsplit needs --customer-ids")
            res = part_custsplit(ds, args.customer_ids)
        else:
            res = fn(ds)
        out = OUT_DIR / ("dead_label_frequency.json" if part == "dead_freq" else (f"{ds.key}.json" if ds.key.endswith(f"_{part}") else f"{ds.key}_{part}.json"))  # santander_margin + margin -> santander_margin.json
    atomic_write_json(out, res)
    _log(f"wrote {out}")


if __name__ == "__main__":
    main()
