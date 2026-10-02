"""PREREG_v9 on Santander LightGBM (written before that plan is registered): the arm n0, the unweighted twin started
at margin 0 (boost_from_average off), at caps 2, 5 and uncapped on the draws h0..h4 only. Synthetic data only: the
configuration table, the guards (alone, own plan, checkpoints), and a run of the trainer on a synthetic features cache
reproducing a direct unweighted fit with boost_from_average=False."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code" / "santander_train"))
lgb = pytest.importorskip("lightgbm")
from train_models import PerLabelScalePosLGBM  # noqa: E402

_spec = importlib.util.spec_from_file_location("santander_train_matched_pair_v9", ROOT / "code" / "santander_train" / "train_matched_pair.py")
tmp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tmp)

_v6 = importlib.util.spec_from_file_location("santander_v6_tests", ROOT / "tests" / "test_santander_v6.py")
v6t = importlib.util.module_from_spec(_v6)
_v6.loader.exec_module(v6t)  # reuses its synthetic cache writer and trainer runner


def test_v9_configs() -> None:
    v9 = tmp.FACTORIAL_V9_CONFIGS
    assert len(v9) == 3 * 5 and set(v9) == {f"fx_n0_c{c}_h{s}" for c in ("2", "5", "inf") for s in range(5)}
    for name, cfg in v9.items():
        cap, draw = name.split("_")[2][1:], name.split("_")[3]
        n = tmp.FACTORIAL_CONFIGS[f"fx_n_c{cap}_{draw}"]
        w0 = tmp.FACTORIAL_CONFIGS[f"fx_w0_c{cap}_{draw}"]
        assert not cfg["weighted"] and cfg["boost_from_average"] is False  # the twin's weight, W0's start
        assert (cfg["max_delta_step"], cfg["train_subsample"], cfg["subsample_seed"]) == (n["max_delta_step"], n["train_subsample"], n["subsample_seed"])
        assert (cfg["train_subsample"], cfg["subsample_seed"]) == (w0["train_subsample"], w0["subsample_seed"])
        assert tmp.CONFIGS[name] is cfg
    assert not set(v9) & (set(tmp.FACTORIAL_CONFIGS) | set(tmp.FACTORIAL_V6_CONFIGS) | set(tmp.V3_CONFIGS))
    # PREREG_v11 (2026-09-29) adds the rest of n0's grid; none of it belongs to PREREG_v9
    assert "fx_n0_c5_full" not in v9 and "fx_n0_c1_h0" not in v9
    assert "fx_n0_c5_full" in tmp.FACTORIAL_V11_CONFIGS and "fx_n0_c1_h0" in tmp.FACTORIAL_V11_CONFIGS


def test_v9_configurations_record_only_their_own_plan(tmp_path: Path) -> None:
    cache, out = tmp_path / "cache", tmp_path / "out"
    v6t._cache(cache)
    cases = [("fx_n0_c5_h0", "prereg/PREREG_v4_factorial.md", ["--checkpoints", "60"]),  # another plan
             ("fx_n0_c5_h0,fx_n_c5_h0", tmp.PLAN_V9, ["--checkpoints", "60"]),  # mixed with PREREG_v4
             ("fx_n0_c5_h0", tmp.PLAN_V9, []),  # without checkpoints
             ("fx_n_c5_h0", tmp.PLAN_V9, ["--checkpoints", "60"])]  # the plan on another configuration
    for configs, plan, extra in cases:
        r = v6t._run(cache, out, configs, plan, *extra)
        assert r.returncode != 0 and ("PREREG_v9" in r.stderr or "checkpoints" in r.stderr), (configs, plan, r.stderr[-500:])
    assert not out.exists() or not any(out.rglob("predictions.npz"))


@v6t.needs_git
def test_trainer_runs_n0_started_at_margin_zero(tmp_path: Path) -> None:
    cache, out = tmp_path / "cache", tmp_path / "out"
    v6t._cache(cache)
    r = v6t._run(cache, out, "fx_n0_c5_h1,fx_n0_cinf_h0", tmp.PLAN_V9, "--checkpoints", "60,120")
    assert r.returncode == 0, r.stderr[-2000:]
    X_tr, Y_tr, X_te = np.load(cache / "X_tr.npy"), np.load(cache / "Y_tr.npy"), np.load(cache / "X_te.npy")
    for cname, seed, mds in (("fx_n0_c5_h1", 11, 5.0), ("fx_n0_cinf_h0", 10, 0.0)):
        rows = np.random.default_rng(seed).random(len(X_tr)) < 0.5
        meta = json.loads((out / cname / "T120" / "run_meta.json").read_text(encoding="utf-8"))
        assert meta["provenance"]["plan"] == tmp.PLAN_V9 and meta["checkpoints"] == [60, 120] and meta["checkpoint"] == 120
        assert meta["weighted"] is False and meta["boost_from_average"] is False and meta["n_train"] == int(rows.sum())
        ref = PerLabelScalePosLGBM(n_estimators=120, num_leaves=7, weighted=False, max_delta_step=mds, boost_from_average=False).fit(X_tr[rows], Y_tr[rows])
        with np.load(out / cname / "T120" / "predictions.npz") as z:
            np.testing.assert_allclose(z["p_te"], ref.predict_proba_matrix(X_te).astype(np.float32), rtol=0, atol=1e-6)
