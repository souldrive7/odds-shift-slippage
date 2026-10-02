"""PREREG_v6 on Santander LightGBM (written before that plan is registered): the milder weight w_j = sqrt(n_neg/n_pos),
arm Wh as scale_pos_weight from the default start and arm W0h as per-row sample weights started at the weighted prior.
Synthetic data only: the initial scores, W0h reproducing PREREG_v4's W0 when w_j = n_neg/n_pos, and a run of the
trainer on a synthetic features cache."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code" / "santander_train"))
lgb = pytest.importorskip("lightgbm")
from train_models import PerLabelScalePosLGBM  # noqa: E402

_spec = importlib.util.spec_from_file_location("santander_train_matched_pair", ROOT / "code" / "santander_train" / "train_matched_pair.py")
tmp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tmp)
TRAINER = ROOT / "code" / "santander_train" / "train_matched_pair.py"
# A trainer records the commit it ran at: code/run_provenance.py calls git before anything is written. A test that runs
# a trainer to completion therefore needs a git checkout and is skipped in a copy of the files without one (a download
# of the review mirror). The tests of the guards stop before the provenance and run everywhere. The other trainer tests
# (PREREG_v9, v11, v12, v15) use this marker too.
needs_git = pytest.mark.skipif(not (ROOT / ".git").exists(),
                               reason="runs a trainer, which records the repository's commit through git; this tree is not a git checkout")


def _data(n: int = 2000, d: int = 6, L: int = 3, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, d)).astype(np.float32)
    logits = X[:, :L] * 1.5 + np.array([-1.0, -2.5, -4.0])[:L]
    return X, (rng.random((n, L)) < 1.0 / (1.0 + np.exp(-logits))).astype(np.int8)


def test_v6_configs() -> None:
    v6 = tmp.FACTORIAL_V6_CONFIGS
    assert len(v6) == 2 * 6 * 6 and set(v6) == {f"fx_{a}_c{c}_{d}" for a in ("wh", "w0h") for c in tmp.FX_CAPS for d in tmp.FX_DRAWS}
    for name, cfg in v6.items():
        arm, cap, draw = name.split("_")[1], name.split("_")[2][1:], name.split("_")[3]
        v4 = tmp.FACTORIAL_CONFIGS[f"fx_w_c{cap}_{draw}"]
        # the same cap and draw as PREREG_v4's weighted arm; the weight's power 0.5; the default start either way
        assert cfg["weighted"] and cfg["weight_power"] == 0.5 and cfg["boost_from_average"] is True
        assert (cfg["max_delta_step"], cfg["train_subsample"], cfg["subsample_seed"]) == (v4["max_delta_step"], v4["train_subsample"], v4["subsample_seed"])
        assert cfg.get("weight_as_sample_weight", False) is (arm == "w0h")
        assert tmp.CONFIGS[name] is cfg
    # the earlier configurations are untouched and carry no new key
    assert len(tmp.FACTORIAL_CONFIGS) == 108 and not set(v6) & set(tmp.FACTORIAL_CONFIGS)
    assert all("weight_as_sample_weight" not in c for n, c in tmp.CONFIGS.items() if n not in v6)
    assert not set(v6) & set(tmp.V3_CONFIGS)


def test_initial_scores_of_the_arms() -> None:
    """Constant features: no split is possible, so with boost_from_average the booster's raw score is its initial
    score. W0h starts at the weighted prior logit(pi) + ln w (w = sqrt(n_neg/n_pos)); Wh at LightGBM's default
    logit(pi), which ignores scale_pos_weight. (PREREG_v4's W0, boost_from_average off, starts at 0: checked by
    code/mulan_factorial.py's self-test with a capped first tree.)"""
    X, Y = _data()
    Xc = np.ones_like(X)
    pi = Y.mean(0)
    logit = np.log(pi / (1 - pi))
    w = np.sqrt((1 - pi) / pi)
    arms = {
        "w0h": (dict(weighted=True, weight_power=0.5, weight_as_sample_weight=True), logit + np.log(w)),
        "wh": (dict(weighted=True, weight_power=0.5), logit),
        "n": (dict(weighted=False), logit),
    }
    for arm, (kw, want) in arms.items():
        m = PerLabelScalePosLGBM(n_estimators=5, **kw).fit(Xc, Y)
        assert all(clf.booster_.current_iteration() == 1 for clf in m.models_), arm
        np.testing.assert_allclose(m.predict_raw_matrix(Xc[:3])[0], want, rtol=0, atol=2e-7, err_msg=arm)  # sample weights are float32
    assert np.all(np.abs(np.log(w)) > 0.3)  # the weighted prior differs from the default start by far more than the tolerance


@pytest.mark.parametrize("mds", [0.0, 2.0])
def test_w0h_with_the_full_weight_reproduces_w0(mds: float) -> None:
    """With w = n_neg/n_pos the weighted prior is 1/2 (margin 0): the sample-weight arm equals PREREG_v4's W0
    (scale_pos_weight, boost_from_average off) up to the float32 rounding of the sample weights."""
    X, Y = _data()
    w0 = PerLabelScalePosLGBM(n_estimators=120, weighted=True, boost_from_average=False, max_delta_step=mds).fit(X, Y)
    w0h = PerLabelScalePosLGBM(n_estimators=120, weighted=True, weight_as_sample_weight=True, max_delta_step=mds).fit(X, Y)
    np.testing.assert_allclose(w0h.predict_proba_matrix(X), w0.predict_proba_matrix(X), rtol=0, atol=1e-6)
    np.testing.assert_allclose(w0h.predict_raw_matrix(X), w0.predict_raw_matrix(X), rtol=0, atol=1e-5)
    assert w0h.scale_pos_ == w0.scale_pos_


def _cache(d: Path, n_tr: int = 800, n_va: int = 300, n_te: int = 300) -> None:
    X, Y = _data(n=n_tr + n_va + n_te)
    d.mkdir(parents=True)
    a, b = n_tr, n_tr + n_va
    for name, arr in (("X_tr", X[:a]), ("X_va", X[a:b]), ("X_te", X[b:]), ("Y_tr", Y[:a]), ("Y_va", Y[a:b]), ("Y_te", Y[b:])):
        np.save(d / f"{name}.npy", arr)
    (d / "meta.json").write_text(json.dumps({"label_names": ["p0", "p1", "p2"], "csv": "synthetic.csv"}), encoding="utf-8")


def _run(cache: Path, out: Path, configs: str, plan: str, *extra: str) -> subprocess.CompletedProcess:
    cmd = [sys.executable, str(TRAINER), "--features-cache", str(cache), "--output-dir", str(out), "--configs", configs,
           "--num-leaves", "7", "--machine-code", "B", "--allow-uncommitted", "--plan", plan, *extra]
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)


@needs_git
def test_trainer_runs_the_v6_arms_with_checkpoints_and_records_the_plan(tmp_path: Path) -> None:
    cache, out = tmp_path / "cache", tmp_path / "out"
    _cache(cache)
    r = _run(cache, out, "fx_w0h_c2_h1,fx_wh_cinf_full", tmp.PLAN_V6, "--checkpoints", "60,120")
    assert r.returncode == 0, r.stderr[-2000:]
    X_tr, Y_tr, X_te = np.load(cache / "X_tr.npy"), np.load(cache / "Y_tr.npy"), np.load(cache / "X_te.npy")
    mask = np.random.default_rng(11).random(len(X_tr)) < 0.5
    for cname, rows, kw in (("fx_w0h_c2_h1", mask, dict(max_delta_step=2.0, weight_as_sample_weight=True)), ("fx_wh_cinf_full", np.ones(len(X_tr), bool), {})):
        meta = json.loads((out / cname / "T120" / "run_meta.json").read_text(encoding="utf-8"))
        assert meta["provenance"]["plan"] == "prereg/PREREG_v6_factorial.md" and meta["checkpoints"] == [60, 120] and meta["checkpoint"] == 120
        assert meta["weight_power"] == 0.5 and meta["boost_from_average"] is True and meta["arm"] == cname.split("_")[1]
        assert meta["weight_applied_as"] == ("per-row sample weights (positives w_j, negatives 1)" if "w0h" in cname else "scale_pos_weight")
        assert meta["n_train"] == int(rows.sum())
        ref = PerLabelScalePosLGBM(n_estimators=120, num_leaves=7, weighted=True, weight_power=0.5, **kw).fit(X_tr[rows], Y_tr[rows])
        with np.load(out / cname / "T120" / "predictions.npz") as z:
            np.testing.assert_allclose(z["p_te"], ref.predict_proba_matrix(X_te).astype(np.float32), rtol=0, atol=1e-6)
        assert [round(r["scale_pos_weight"], 9) for r in meta["per_label"]] == [round(float(np.sqrt((rows.sum() - p) / p)), 9) for p in Y_tr[rows].sum(0)]


def test_v6_configurations_record_only_their_own_plan(tmp_path: Path) -> None:
    cache, out = tmp_path / "cache", tmp_path / "out"
    _cache(cache)
    cases = [("fx_wh_c2_h0", "prereg/PREREG_v4_factorial.md", ["--checkpoints", "60"]),  # another plan
             ("fx_wh_c2_h0,fx_w_c2_h0", tmp.PLAN_V6, ["--checkpoints", "60"]),  # mixed with PREREG_v4
             ("fx_wh_c2_h0", tmp.PLAN_V6, [])]  # without checkpoints
    for configs, plan, extra in cases:
        r = _run(cache, out, configs, plan, *extra)
        assert r.returncode != 0 and ("PREREG_v6" in r.stderr or "checkpoints" in r.stderr), (configs, plan, r.stderr[-500:])
    assert not out.exists() or not any(out.rglob("predictions.npz"))
