"""PREREG_v11 on Santander LightGBM (written before that plan is registered): n0 on the full PREREG_v4 grid (every cap,
full fit rows and h0..h4) except the ten cells PREREG_v9 ran. Synthetic data only: the configuration table, the guards
(alone, own plan, checkpoints), and a run on a synthetic features cache reproducing a direct unweighted fit with
boost_from_average=False, with the per-label first-tree record."""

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

_spec = importlib.util.spec_from_file_location("santander_train_matched_pair_v11", ROOT / "code" / "santander_train" / "train_matched_pair.py")
tmp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tmp)

_v6 = importlib.util.spec_from_file_location("santander_v6_tests_v11", ROOT / "tests" / "test_santander_v6.py")
v6t = importlib.util.module_from_spec(_v6)
_v6.loader.exec_module(v6t)


def test_v11_configs() -> None:
    v11 = tmp.FACTORIAL_V11_CONFIGS
    grid = {f"fx_n0_c{c}_{d}" for c in tmp.FX_CAPS for d in tmp.FX_DRAWS}
    assert len(grid) == 36 and set(v11) == grid - tmp.V9_RUN and len(v11) == 26
    assert tmp.V9_RUN <= set(tmp.FACTORIAL_V9_CONFIGS)
    for name, cfg in v11.items():
        cap, draw = name.split("_")[2][1:], name.split("_")[3]
        n = tmp.FACTORIAL_CONFIGS[f"fx_n_c{cap}_{draw}"]
        w0 = tmp.FACTORIAL_CONFIGS[f"fx_w0_c{cap}_{draw}"]
        assert not cfg["weighted"] and cfg["boost_from_average"] is False  # the twin's weight, W0's start (margin 0)
        assert w0["boost_from_average"] is False and w0["weighted"]
        assert {k: v for k, v in cfg.items() if k not in ("weighted", "boost_from_average")} == {k: v for k, v in n.items() if k not in ("weighted", "boost_from_average")}
        assert tmp.CONFIGS[name] is cfg
    for name in (f"fx_n0_c2_h{s}" for s in range(5)):  # defined by PREREG_v9's code, never run under it
        assert v11[name] is tmp.FACTORIAL_V9_CONFIGS[name]
    assert not set(v11) & (set(tmp.FACTORIAL_CONFIGS) | set(tmp.FACTORIAL_V6_CONFIGS) | set(tmp.V3_CONFIGS))


def test_v11_configurations_record_only_their_own_plan(tmp_path: Path) -> None:
    cache, out = tmp_path / "cache", tmp_path / "out"
    v6t._cache(cache)
    cases = [("fx_n0_c1_h0", "prereg/PREREG_v4_factorial.md", ["--checkpoints", "60"]),  # another plan
             ("fx_n0_c1_h0", tmp.PLAN_V9, ["--checkpoints", "60"]),  # PREREG_v9 on a cell it never ran
             ("fx_n0_c1_h0,fx_n_c1_h0", tmp.PLAN_V11, ["--checkpoints", "60"]),  # mixed with PREREG_v4
             ("fx_n0_c5_h0", tmp.PLAN_V11, ["--checkpoints", "60"]),  # a PREREG_v9 cell under PREREG_v11
             ("fx_n0_c1_full", tmp.PLAN_V11, [])]  # without checkpoints
    for configs, plan, extra in cases:
        r = v6t._run(cache, out, configs, plan, *extra)
        assert r.returncode != 0 and ("PREREG_v" in r.stderr or "checkpoints" in r.stderr), (configs, plan, r.stderr[-500:])
    assert not out.exists() or not any(out.rglob("predictions.npz"))


@v6t.needs_git
def test_trainer_runs_v11_n0_with_first_tree_record(tmp_path: Path) -> None:
    cache, out = tmp_path / "cache", tmp_path / "out"
    v6t._cache(cache)
    r = v6t._run(cache, out, "fx_n0_c0.3_full,fx_n0_c2_h1", tmp.PLAN_V11, "--checkpoints", "60,120")
    assert r.returncode == 0, r.stderr[-2000:]
    X_tr, Y_tr, X_te = np.load(cache / "X_tr.npy"), np.load(cache / "Y_tr.npy"), np.load(cache / "X_te.npy")
    for cname, rows, mds in (("fx_n0_c0.3_full", np.ones(len(X_tr), bool), 0.3), ("fx_n0_c2_h1", np.random.default_rng(11).random(len(X_tr)) < 0.5, 2.0)):
        meta = json.loads((out / cname / "T120" / "run_meta.json").read_text(encoding="utf-8"))
        assert meta["provenance"]["plan"] == tmp.PLAN_V11 and meta["checkpoints"] == [60, 120]
        assert meta["weighted"] is False and meta["boost_from_average"] is False and meta["n_train"] == int(rows.sum())
        assert all(isinstance(pl["first_tree_constant"], bool) for pl in meta["per_label"])
        ref = PerLabelScalePosLGBM(n_estimators=120, num_leaves=7, weighted=False, max_delta_step=mds, boost_from_average=False).fit(X_tr[rows], Y_tr[rows])
        with np.load(out / cname / "T120" / "predictions.npz") as z:
            np.testing.assert_allclose(z["p_te"], ref.predict_proba_matrix(X_te).astype(np.float32), rtol=0, atol=1e-6)
