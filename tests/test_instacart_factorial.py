"""PREREG_v4 factorial on Instacart (written before the plan was registered): the ten configurations are W0 and the
twin, uncapped, at 60 trees, on the five 50% draws of seeds 10-14; a run of one draw pair on a synthetic processed
directory records the plan, the draw's rows and the start, and fits exactly what a direct lightgbm.train of that
configuration fits. Synthetic data only."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
import scipy.sparse as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code" / "instacart_train"))
sys.path.insert(0, str(ROOT / "code"))
lgb = pytest.importorskip("lightgbm")
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("instacart_train_matched_pair", ROOT / "code" / "instacart_train" / "train_matched_pair.py")
tmp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tmp)
from build_features import save_csr_bundle  # noqa: E402

# The trainer records the commit it ran at (code/run_provenance.py calls git before anything is written): the tests
# that run it to completion need a git checkout and are skipped in a copy of the files without one.
needs_git = pytest.mark.skipif(not (ROOT / ".git").exists(),
                               reason="runs a trainer, which records the repository's commit through git; this tree is not a git checkout")


def test_factorial_configs() -> None:
    fx = tmp.FACTORIAL_CONFIGS
    assert sorted(fx) == sorted(f"fx_{a}_cinf_h{s}" for a in ("w0", "n") for s in range(5))
    for s in range(5):
        w0, n = fx[f"fx_w0_cinf_h{s}"], fx[f"fx_n_cinf_h{s}"]
        assert w0 == {"weighted": True, "max_delta_step": 0.0, "train_subsample": 0.5, "subsample_seed": 10 + s, "boost_from_average": False}
        assert n == {"weighted": False, "max_delta_step": 0.0, "train_subsample": 0.5, "subsample_seed": 10 + s, "boost_from_average": True}
        mask = tmp.row_mask_for(w0, 1000)
        np.testing.assert_array_equal(mask, np.random.default_rng(10 + s).random(1000) < 0.5)
    # the earlier configurations are untouched and none of them is a factorial one
    for name in ("unweighted", "weighted_bfa0", "weighted_mds5_sub0", "unweighted_mds5_sub4"):
        assert name in tmp.CONFIGS and name not in fx
    assert tmp.CONFIGS["weighted_bfa0"] == tmp._cfg(True, bfa=False)
    assert not any(c in tmp.SUBSAMPLE_CONFIGS or c in tmp.TWIN_CONFIGS or c in tmp.TUNED_CONFIGS for c in fx)


def _processed(d: Path, n_tr: int = 600, n_va: int = 200, n_te: int = 200, dim: int = 5, L: int = 6) -> None:
    rng = np.random.default_rng(3)
    X = rng.normal(size=(n_tr + n_va + n_te, dim))
    logits = X[:, [0, 1, 2, 0, 1, 2]][:, :L] * 1.2 + np.array([-1.0, -2.0, -3.0, -4.0, -5.0, -9.0])[:L]
    Y = (rng.random((X.shape[0], L)) < 1.0 / (1.0 + np.exp(-logits))).astype(np.int8)
    Y[:n_tr, L - 1] = 0  # a label without training positives
    a, b = n_tr, n_tr + n_va
    save_csr_bundle(d / "features.npz", X_tr=sp.csr_matrix(X[:a]), X_va=sp.csr_matrix(X[a:b]), X_te=sp.csr_matrix(X[b:]))
    save_csr_bundle(d / "labels_topN.npz", Y_tr=sp.csr_matrix(Y[:a]), Y_va=sp.csr_matrix(Y[a:b]), Y_te=sp.csr_matrix(Y[b:]))
    (d / "label_meta.json").write_text(json.dumps({"top_n": {"product_ids": list(range(101, 101 + L)), "info": "synthetic"}}), encoding="utf-8")
    (d / "split.json").write_text(json.dumps({"basis_rule": "synthetic"}), encoding="utf-8")


@needs_git
def test_draw_pair_fits_what_it_says(tmp_path: Path) -> None:
    proc, out = tmp_path / "processed", tmp_path / "out"
    proc.mkdir()
    _processed(proc)
    cmd = [sys.executable, str(ROOT / "code" / "instacart_train" / "train_matched_pair.py"), "--processed-dir", str(proc), "--output-dir", str(out),
           "--configs", "fx_w0_cinf_h2,fx_n_cinf_h2", "--n-jobs", "1", "--num-threads", "1", "--block-size", "4",
           "--machine-code", "A", "--allow-uncommitted", "--plan", "prereg/PREREG_v4_factorial.md"]
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-2000:]

    from build_features import load_csr_bundle

    f = load_csr_bundle(proc / "features.npz")
    lab = load_csr_bundle(proc / "labels_topN.npz")
    mask = np.random.default_rng(12).random(600) < 0.5
    Xtr, Ytr = f["X_tr"][mask], np.asarray(lab["Y_tr"][mask].todense())
    for cname, weighted, bfa in (("fx_w0_cinf_h2", True, False), ("fx_n_cinf_h2", False, True)):
        meta = json.loads((out / cname / "run_meta.json").read_text(encoding="utf-8"))
        assert meta["provenance"]["plan"] == "prereg/PREREG_v4_factorial.md"
        assert meta["n_train"] == int(mask.sum()) and meta["train_subsample"] == 0.5 and meta["subsample_seed"] == 12
        assert meta["boost_from_average"] is bfa and meta["weighted"] is weighted and meta["max_delta_step"] == 0.0
        assert meta["n_trees"] == 60
        with np.load(out / cname / "predictions.npz") as z:
            p_te = z["p_te"]
        base = {"objective": "binary", "num_leaves": 31, "learning_rate": 0.05, "seed": 42, "verbose": -1, "force_row_wise": True, "num_threads": 1}
        ds = lgb.Dataset(Xtr, label=np.zeros(Xtr.shape[0], np.float32), params=dict(base), free_raw_data=False).construct()
        for j in range(Ytr.shape[1]):
            y = Ytr[:, j].astype(np.float32)
            npos = int(y.sum())
            ds.set_label(y)
            params = tmp.label_params(base, tmp.FACTORIAL_CONFIGS[cname], (len(y) - npos) / max(npos, 1))
            assert ("scale_pos_weight" in params) is weighted and params.get("boost_from_average", True) is bfa
            bst = lgb.train(params, ds, num_boost_round=60)
            np.testing.assert_allclose(p_te[:, j], bst.predict(f["X_te"], num_threads=1).astype(np.float32), rtol=0, atol=1e-6)
    # a second invocation finds both configurations complete and fits nothing
    r2 = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    assert r2.returncode == 0 and r2.stdout.count("already done") + r2.stderr.count("already done") == 2


# PREREG_v5 (written before that plan is registered): the weighted arm from the default start on the same draws ------


def test_factorial_v5_configs() -> None:
    v5 = tmp.FACTORIAL_V5_CONFIGS
    assert sorted(v5) == sorted(f"fx_w_cinf_h{s}" for s in range(5))
    for s in range(5):
        w = v5[f"fx_w_cinf_h{s}"]
        # weighted, default start (boost_from_average), uncapped, the same 50% draw of seed 10 + s as W0 and N
        assert w == {"weighted": True, "max_delta_step": 0.0, "train_subsample": 0.5, "subsample_seed": 10 + s, "boost_from_average": True}
        assert tmp.CONFIGS[f"fx_w_cinf_h{s}"] is w
        for other in (f"fx_w0_cinf_h{s}", f"fx_n_cinf_h{s}"):
            np.testing.assert_array_equal(tmp.row_mask_for(w, 1000), tmp.row_mask_for(tmp.FACTORIAL_CONFIGS[other], 1000))
        params = tmp.label_params({"objective": "binary"}, w, 7.5)
        assert params == {"objective": "binary", "scale_pos_weight": 7.5}  # no cap, no boost_from_average override
    # the PREREG_v4 configurations and the released ones are untouched; the v5 ones are not among them
    assert len(tmp.FACTORIAL_CONFIGS) == 10 and not set(v5) & set(tmp.FACTORIAL_CONFIGS)
    assert tmp.CONFIGS["weighted"] == tmp._cfg(True) and tmp.CONFIGS["weighted_bfa0"] == tmp._cfg(True, bfa=False)
    assert not any(c in tmp.SUBSAMPLE_CONFIGS or c in tmp.TWIN_CONFIGS or c in tmp.TUNED_CONFIGS for c in v5)


def _run(proc: Path, out: Path, configs: str, plan: str, *extra: str) -> subprocess.CompletedProcess:
    cmd = [sys.executable, str(ROOT / "code" / "instacart_train" / "train_matched_pair.py"), "--processed-dir", str(proc), "--output-dir", str(out),
           "--configs", configs, "--n-jobs", "1", "--num-threads", "1", "--block-size", "4", "--machine-code", "A", "--allow-uncommitted", "--plan", plan, *extra]
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)


@needs_git
def test_v5_draw_fits_what_it_says_and_run_meta_is_the_completion_record(tmp_path: Path) -> None:
    proc, out = tmp_path / "processed", tmp_path / "out"
    proc.mkdir()
    _processed(proc)
    r = _run(proc, out, "fx_w_cinf_h2", tmp.PLAN_V5)
    assert r.returncode == 0, r.stderr[-2000:]
    r0 = _run(proc, out, "fx_w0_cinf_h2", "prereg/PREREG_v4_factorial.md")
    assert r0.returncode == 0, r0.stderr[-2000:]

    from build_features import load_csr_bundle

    f = load_csr_bundle(proc / "features.npz")
    lab = load_csr_bundle(proc / "labels_topN.npz")
    mask = np.random.default_rng(12).random(600) < 0.5
    Xtr, Ytr = f["X_tr"][mask], np.asarray(lab["Y_tr"][mask].todense())
    meta = json.loads((out / "fx_w_cinf_h2" / "run_meta.json").read_text(encoding="utf-8"))
    meta0 = json.loads((out / "fx_w0_cinf_h2" / "run_meta.json").read_text(encoding="utf-8"))
    assert meta["provenance"]["plan"] == "prereg/PREREG_v5_factorial.md" and meta0["provenance"]["plan"] == "prereg/PREREG_v4_factorial.md"
    # the same rows as W0 on this draw
    assert meta["provenance"]["train_mask_sha256"] == meta0["provenance"]["train_mask_sha256"] is not None
    assert meta["n_train"] == int(mask.sum()) and meta["train_subsample"] == 0.5 and meta["subsample_seed"] == 12
    assert meta["boost_from_average"] is True and meta["weighted"] is True and meta["max_delta_step"] == 0.0 and meta["n_trees"] == 60
    with np.load(out / "fx_w_cinf_h2" / "predictions.npz") as z:
        p_te = z["p_te"]
    base = {"objective": "binary", "num_leaves": 31, "learning_rate": 0.05, "seed": 42, "verbose": -1, "force_row_wise": True, "num_threads": 1}
    ds = lgb.Dataset(Xtr, label=np.zeros(Xtr.shape[0], np.float32), params=dict(base), free_raw_data=False).construct()
    for j in range(Ytr.shape[1]):
        y = Ytr[:, j].astype(np.float32)
        npos = int(y.sum())
        ds.set_label(y)
        bst = lgb.train({**base, "scale_pos_weight": (len(y) - npos) / max(npos, 1)}, ds, num_boost_round=60)
        np.testing.assert_allclose(p_te[:, j], bst.predict(f["X_te"], num_threads=1).astype(np.float32), rtol=0, atol=1e-6)
    # complete: nothing is fitted again; without run_meta.json (written last) the configuration is not complete
    r2 = _run(proc, out, "fx_w_cinf_h2", tmp.PLAN_V5)
    assert r2.returncode == 0 and (r2.stdout + r2.stderr).count("already done") == 1
    (out / "fx_w_cinf_h2" / "run_meta.json").unlink()
    r3 = _run(proc, out, "fx_w_cinf_h2", tmp.PLAN_V5)
    assert r3.returncode == 0 and "already done, skipping" not in r3.stdout + r3.stderr and "block 0-4 done" in r3.stdout + r3.stderr
    assert (out / "fx_w_cinf_h2" / "run_meta.json").is_file()


def test_v5_configs_record_only_their_own_plan(tmp_path: Path) -> None:
    proc, out = tmp_path / "processed", tmp_path / "out"
    proc.mkdir()
    _processed(proc)
    for configs, plan in (("fx_w_cinf_h0", "prereg/PREREG_v4_factorial.md"), ("fx_w_cinf_h0", "prereg/PREREG_v2_capsel.md"), ("fx_w_cinf_h0,fx_w0_cinf_h0", tmp.PLAN_V5)):
        r = _run(proc, out, configs, plan)
        assert r.returncode != 0 and "PREREG_v5" in r.stderr, (configs, plan)
    assert not out.exists() or not any(out.rglob("predictions.npz"))


# PREREG_v6 (written before that plan is registered): N0, the unweighted twin started at W0's start -------------------


def test_factorial_v6_configs() -> None:
    v6 = tmp.FACTORIAL_V6_CONFIGS
    assert sorted(v6) == sorted(f"fx_n0_cinf_h{s}" for s in range(5)) and tmp.PLAN_V6 == "prereg/PREREG_v6_factorial.md"
    for s in range(5):
        n0 = v6[f"fx_n0_cinf_h{s}"]
        # unweighted, boost_from_average off (W0's start for w = n_neg/n_pos), uncapped, the draw of seed 10 + s
        assert n0 == {"weighted": False, "max_delta_step": 0.0, "train_subsample": 0.5, "subsample_seed": 10 + s, "boost_from_average": False}
        np.testing.assert_array_equal(tmp.row_mask_for(n0, 1000), tmp.row_mask_for(tmp.FACTORIAL_CONFIGS[f"fx_w0_cinf_h{s}"], 1000))
        assert tmp.label_params({"objective": "binary"}, n0, 7.5) == {"objective": "binary", "boost_from_average": False}
        assert tmp.CONFIGS[f"fx_n0_cinf_h{s}"] is n0 and tmp.PLAN_OF[f"fx_n0_cinf_h{s}"] == tmp.PLAN_V6
    assert not set(v6) & (set(tmp.FACTORIAL_CONFIGS) | set(tmp.FACTORIAL_V5_CONFIGS))
    assert tmp.CONFIGS["unweighted"] == tmp._cfg(False) and len(tmp.FACTORIAL_CONFIGS) == 10 and len(tmp.FACTORIAL_V5_CONFIGS) == 5


@needs_git
def test_v6_n0_fits_what_it_says_and_records_its_plan(tmp_path: Path) -> None:
    proc, out = tmp_path / "processed", tmp_path / "out"
    proc.mkdir()
    _processed(proc)
    r = _run(proc, out, "fx_n0_cinf_h2", tmp.PLAN_V6)
    assert r.returncode == 0, r.stderr[-2000:]
    r0 = _run(proc, out, "fx_w0_cinf_h2", "prereg/PREREG_v4_factorial.md")
    assert r0.returncode == 0, r0.stderr[-2000:]

    from build_features import load_csr_bundle

    f = load_csr_bundle(proc / "features.npz")
    lab = load_csr_bundle(proc / "labels_topN.npz")
    mask = np.random.default_rng(12).random(600) < 0.5
    Xtr, Ytr = f["X_tr"][mask], np.asarray(lab["Y_tr"][mask].todense())
    meta = json.loads((out / "fx_n0_cinf_h2" / "run_meta.json").read_text(encoding="utf-8"))
    meta0 = json.loads((out / "fx_w0_cinf_h2" / "run_meta.json").read_text(encoding="utf-8"))
    assert meta["provenance"]["plan"] == "prereg/PREREG_v6_factorial.md" and meta["provenance"]["train_mask_sha256"] == meta0["provenance"]["train_mask_sha256"]
    assert meta["boost_from_average"] is False and meta["weighted"] is False and meta["max_delta_step"] == 0.0 and meta["n_trees"] == 60
    assert all(rec["scale_pos_weight"] == 1.0 for rec in meta["per_label"])
    with np.load(out / "fx_n0_cinf_h2" / "predictions.npz") as z:
        p_te = z["p_te"]
    base = {"objective": "binary", "num_leaves": 31, "learning_rate": 0.05, "seed": 42, "verbose": -1, "force_row_wise": True, "num_threads": 1}
    ds = lgb.Dataset(Xtr, label=np.zeros(Xtr.shape[0], np.float32), params=dict(base), free_raw_data=False).construct()
    for j in range(Ytr.shape[1]):
        ds.set_label(Ytr[:, j].astype(np.float32))
        bst = lgb.train({**base, "boost_from_average": False}, ds, num_boost_round=60)
        np.testing.assert_allclose(p_te[:, j], bst.predict(f["X_te"], num_threads=1).astype(np.float32), rtol=0, atol=1e-6)
    # complete: run_meta.json is the completion record
    r2 = _run(proc, out, "fx_n0_cinf_h2", tmp.PLAN_V6)
    assert r2.returncode == 0 and (r2.stdout + r2.stderr).count("already done") == 1
    for configs, plan in (("fx_n0_cinf_h0", "prereg/PREREG_v4_factorial.md"), ("fx_n0_cinf_h0", tmp.PLAN_V5), ("fx_n0_cinf_h0,fx_w_cinf_h0", tmp.PLAN_V6),
                          ("fx_n0_cinf_h0,fx_w0_cinf_h0", tmp.PLAN_V6)):
        r = _run(proc, out, configs, plan)
        assert r.returncode != 0 and "PREREG_v" in r.stderr, (configs, plan)
    assert not (out / "fx_n0_cinf_h0").exists()


def test_factorial_v11_configs() -> None:
    v11 = tmp.FACTORIAL_V11_CONFIGS
    assert sorted(v11) == sorted(f"fx_{a}_c5_h{s}" for a in ("n", "w0") for s in range(5)) and tmp.PLAN_V11 == "prereg/PREREG_v11_crossed.md"
    for s in range(5):
        n, w0 = v11[f"fx_n_c5_h{s}"], v11[f"fx_w0_c5_h{s}"]
        # the registered cell's arms (same draw) with max_delta_step 5, the cap PREREG_v2 selected for the weighted arm
        assert n == {**tmp.FACTORIAL_CONFIGS[f"fx_n_cinf_h{s}"], "max_delta_step": 5.0}
        assert w0 == {**tmp.FACTORIAL_CONFIGS[f"fx_w0_cinf_h{s}"], "max_delta_step": 5.0}
        np.testing.assert_array_equal(tmp.row_mask_for(n, 1000), tmp.row_mask_for(w0, 1000))
        np.testing.assert_array_equal(tmp.row_mask_for(n, 1000), tmp.row_mask_for(tmp.FACTORIAL_CONFIGS[f"fx_n_cinf_h{s}"], 1000))
        assert tmp.PLAN_OF[f"fx_n_c5_h{s}"] == tmp.PLAN_OF[f"fx_w0_c5_h{s}"] == tmp.PLAN_V11
    assert not set(v11) & (set(tmp.FACTORIAL_CONFIGS) | set(tmp.FACTORIAL_V5_CONFIGS) | set(tmp.FACTORIAL_V6_CONFIGS))


@needs_git
def test_v11_capped_cell_fits_what_it_says_and_records_its_plan(tmp_path: Path) -> None:
    proc, out = tmp_path / "processed", tmp_path / "out"
    proc.mkdir()
    _processed(proc)
    r = _run(proc, out, "fx_n_c5_h1,fx_w0_c5_h1", tmp.PLAN_V11)
    assert r.returncode == 0, r.stderr[-2000:]
    from build_features import load_csr_bundle

    f = load_csr_bundle(proc / "features.npz")
    lab = load_csr_bundle(proc / "labels_topN.npz")
    mask = np.random.default_rng(11).random(600) < 0.5
    Xtr, Ytr = f["X_tr"][mask], np.asarray(lab["Y_tr"][mask].todense())
    metas = {c: json.loads((out / c / "run_meta.json").read_text(encoding="utf-8")) for c in ("fx_n_c5_h1", "fx_w0_c5_h1")}
    assert all(m["provenance"]["plan"] == tmp.PLAN_V11 and m["max_delta_step"] == 5.0 and m["n_trees"] == 60 for m in metas.values())
    assert metas["fx_n_c5_h1"]["provenance"]["train_mask_sha256"] == metas["fx_w0_c5_h1"]["provenance"]["train_mask_sha256"]
    assert metas["fx_n_c5_h1"]["boost_from_average"] is True and metas["fx_w0_c5_h1"]["boost_from_average"] is False
    with np.load(out / "fx_n_c5_h1" / "predictions.npz") as z:
        p_te = z["p_te"]
    base = {"objective": "binary", "num_leaves": 31, "learning_rate": 0.05, "seed": 42, "verbose": -1, "force_row_wise": True, "num_threads": 1}
    ds = lgb.Dataset(Xtr, label=np.zeros(Xtr.shape[0], np.float32), params=dict(base), free_raw_data=False).construct()
    for j in range(Ytr.shape[1]):
        ds.set_label(Ytr[:, j].astype(np.float32))
        bst = lgb.train({**base, "max_delta_step": 5.0}, ds, num_boost_round=60)
        np.testing.assert_allclose(p_te[:, j], bst.predict(f["X_te"], num_threads=1).astype(np.float32), rtol=0, atol=1e-6)
    for configs, plan in (("fx_n_c5_h0", "prereg/PREREG_v4_factorial.md"), ("fx_n_c5_h0", tmp.PLAN_V6), ("fx_n_c5_h0,fx_n_cinf_h0", tmp.PLAN_V11)):
        r = _run(proc, out, configs, plan)
        assert r.returncode != 0 and "PREREG_v" in r.stderr, (configs, plan)
    assert not (out / "fx_n_c5_h0").exists()
