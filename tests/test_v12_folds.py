"""PREREG_v12 (written before that plan is registered): Santander's disjoint folds (configuration table, masks, guard,
one synthetic run) and bookmarks' N0 under its own plan (command-line guard). Synthetic data only."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
sys.path.insert(0, str(ROOT / "code" / "santander_train"))
lgb = pytest.importorskip("lightgbm")
import mulan_factorial as mf  # noqa: E402

_spec = importlib.util.spec_from_file_location("santander_train_matched_pair_v12", ROOT / "code" / "santander_train" / "train_matched_pair.py")
tmp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tmp)
_v6 = importlib.util.spec_from_file_location("santander_v6_tests_v12", ROOT / "tests" / "test_santander_v6.py")
v6t = importlib.util.module_from_spec(_v6)
_v6.loader.exec_module(v6t)


def test_fold_configs_and_masks() -> None:
    v12 = tmp.FACTORIAL_V12_CONFIGS
    assert len(v12) == 4 * 6 * 2 and not set(v12) & set(tmp.FACTORIAL_CONFIGS)
    for arm, (weighted, bfa) in {"w": (True, True), "w0": (True, False), "n": (False, True), "n0": (False, False)}.items():
        c = v12[f"fx_{arm}_c2_k1"]
        assert (c["weighted"], c["boost_from_average"], c["max_delta_step"], c["fold"], c["train_subsample"]) == (weighted, bfa, 2.0, 1, None)
    masks = [tmp.fold_mask(1003, k) for k in range(2)]
    assert (np.sum(masks, axis=0) == 1).all() and all(abs(m.sum() - 1003 / 2) < 1 for m in masks)  # a partition, 50% each


def test_fold_guard_and_run(tmp_path: Path) -> None:
    cache, out = tmp_path / "cache", tmp_path / "out"
    v6t._cache(cache)
    for configs, plan, extra in (("fx_w_c2_k0", "prereg/PREREG_v4_factorial.md", ["--checkpoints", "60"]),
                                 ("fx_w_c2_k0,fx_w_c2_h0", tmp.PLAN_V12, ["--checkpoints", "60"]),
                                 ("fx_w_c2_k0", tmp.PLAN_V12, [])):
        r = v6t._run(cache, out, configs, plan, *extra)
        assert r.returncode != 0, (configs, plan)
    r = v6t._run(cache, out, "fx_n0_c2_k1", tmp.PLAN_V12, "--checkpoints", "60")
    assert r.returncode == 0, r.stderr[-2000:]
    meta = json.loads((out / "fx_n0_c2_k1" / "T60" / "run_meta.json").read_text(encoding="utf-8"))
    n_tr = len(np.load(cache / "X_tr.npy"))
    assert meta["fold"]["k"] == 1 and meta["n_train"] == int(tmp.fold_mask(n_tr, 1).sum()) and meta["boost_from_average"] is False


def test_bookmarks_n0_command_line(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list = []
    monkeypatch.setattr(mf, "run", lambda datasets, configs, *a, **k: calls.append((list(datasets), list(configs), k["plan"])))
    monkeypatch.setattr(mf, "provenance", lambda *a, **k: {"prereg_commit": "0" * 40})
    base = ["--machine-code", "B", "--data-dir", str(tmp_path), "--out-root", str(tmp_path / "out")]
    assert mf.main([*base, "--plan", mf.PLAN_V12, "--datasets", "bookmarks"]) == 0
    assert calls == [(["bookmarks"], list(mf.V11_CONFIGS), mf.PLAN_V12)]
    for bad in (["--plan", mf.PLAN_V12, "--datasets", "bibtex"], ["--plan", mf.PLAN_V12, "--datasets", "bookmarks", "--configs", "fx_n_c2_full"]):
        with pytest.raises(SystemExit):
            mf.main([*base, *bad])


def test_v13_benchmark_halves() -> None:
    v13 = mf.V13_CONFIGS
    assert len(v13) == 4 * 6 * 2 and mf.ALL_CONFIGS["fx_n0_c2_k1"]["boost_from_average"] is False and mf.ALL_CONFIGS["fx_w_c2_k1"]["weighted"]
    a, b = mf.draw_mask("k0", 1001), mf.draw_mask("k1", 1001)
    assert not (a & b).any() and (a | b).all() and abs(int(a.sum()) - 500) <= 1


def test_v13_command_line(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list = []
    monkeypatch.setattr(mf, "run", lambda datasets, configs, *a, **k: calls.append((list(datasets), list(configs), k["plan"])))
    monkeypatch.setattr(mf, "provenance", lambda *a, **k: {"prereg_commit": "0" * 40})
    base = ["--machine-code", "A", "--data-dir", str(tmp_path), "--out-root", str(tmp_path / "out")]
    assert mf.main([*base, "--plan", mf.PLAN_V13, "--datasets", "bibtex", "--configs", "fx_w0_c0.7_k0,fx_n0_cinf_k1"]) == 0
    for bad in (["--plan", mf.PLAN_V13, "--datasets", "bookmarks", "--configs", "fx_w_c2_k0"], ["--configs", "fx_w_c2_k0"],
                ["--plan", mf.PLAN_V13, "--datasets", "bibtex", "--configs", "fx_w_c2_k0,fx_w_c2_h0"]):
        with pytest.raises(SystemExit):
            mf.main([*base, *bad])


def test_v13_xgboost_n0_configs() -> None:
    pytest.importorskip("xgboost")
    spec = importlib.util.spec_from_file_location("santander_xgb_v13", ROOT / "code" / "santander_train" / "train_matched_pair_xgb.py")
    x = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(x)
    v13 = x.FACTORIAL_V13_CONFIGS
    assert len(v13) == 36 and not set(v13) & set(x.FACTORIAL_CONFIGS)
    c, n = v13["fx_n0_c2_h3"], x.FACTORIAL_CONFIGS["fx_n_c2_h3"]
    assert c["margin0"] is True and not c["weighted"] and {k: v for k, v in c.items() if k != "margin0"} == n


def test_v13_roles_selection_mode_is_accepted(tmp_path: Path) -> None:
    """PREREG_v13 (b) analyses Santander XGBoost's N0 with --roles; the guard must accept that plan (deviation C82)."""
    import subprocess
    cmd = [sys.executable, str(ROOT / "code" / "factorial_analysis.py"), "--setting", "x", "--arrays", str(tmp_path), "--roles", "w=w,w0=w0,n=n0",
           "--role-arrays", f"n={tmp_path}", "--prior-meta", str(tmp_path / "missing.json"), "--machine-code", "B", "--plan", "prereg/PREREG_v13_halves.md",
           "--selection-only", "--allow-uncommitted", "--out", str(tmp_path / "o.json")]
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    assert "selection mode of" not in r.stderr, r.stderr[-400:]


def test_v14_calsel_roles_equal_plain_when_n0_copies_n(tmp_path: Path) -> None:
    """PREREG_v14 code: E2 with N0 in the twin's role from its own root; with N0 a copy of N every selection and keep
    verdict equals the plain E2."""
    import shutil
    import factorial_calsel as fc
    root = tmp_path / "sel"
    ids = fc.write_selection_synthetic(root, [60, 120, 180])
    n0 = tmp_path / "n0"
    for d in root.glob("fx_n_c*"):
        shutil.copytree(d, n0 / d.name.replace("fx_n_", "fx_n0_", 1))
    pm = root / "fx_n_cinf_full" / "run_meta.json"
    plain = fc.analyse_calsel("s", root, pm, ids, 7, [60, 120, 180], fc.EPS_MAP, 0.01, ["h0", "h1", "h2", "h3", "h4"])
    roles = fc.analyse_calsel("s", root, pm, ids, 7, [60, 120, 180], fc.EPS_MAP, 0.01, ["h0", "h1", "h2", "h3", "h4"], role_names={"n": "n0"}, role_roots={"n": n0})
    assert roles["selection"] == plain["selection"] and roles["keep"] == plain["keep"] and "logit_adjustment" not in roles
