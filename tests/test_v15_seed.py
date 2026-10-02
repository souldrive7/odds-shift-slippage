"""PREREG_v15: a second learner seed at the registered cells (code before the plan)."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import mulan_factorial as mf  # noqa: E402

from tests import test_santander_v6 as v6t  # noqa: E402
from tests import test_santander_v11 as v11t  # noqa: E402


def test_seed_reaches_every_label_and_the_record() -> None:
    assert mf.lgbm_params("n", 2.0)["random_state"] == mf.RANDOM_STATE == 42
    assert mf.lgbm_params("w0", 2.0, seed=2)["random_state"] == 2 and mf.lgbm_params("w0", 2.0, seed=2)["boost_from_average"] is False
    assert mf.PLAN_V15 == "prereg/PREREG_v15_seed.md" and mf.PLAN_V15 not in mf.DATASET_PLAN.values()


def test_v15_command_line(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list = []
    monkeypatch.setattr(mf, "run", lambda datasets, configs, *a, **k: calls.append((list(datasets), list(configs), k["plan"], k["seed"])))
    monkeypatch.setattr(mf, "provenance", lambda *a, **k: {"prereg_commit": "0" * 40})
    base = ["--machine-code", "A", "--data-dir", str(tmp_path), "--out-root", str(tmp_path / "out")]
    assert mf.main([*base, "--plan", mf.PLAN_V15, "--seed", "2", "--datasets", "enron", "--configs", "fx_w_c5_full,fx_n0_c2_h0"]) == 0
    assert mf.main([*base, "--plan", mf.PLAN_V15, "--seed", "2", "--datasets", "bookmarks", "--configs", "fx_n_c5_h0"]) == 0
    assert calls == [(["enron"], ["fx_w_c5_full", "fx_n0_c2_h0"], mf.PLAN_V15, 2), (["bookmarks"], ["fx_n_c5_h0"], mf.PLAN_V15, 2)]
    for bad in (["--plan", mf.PLAN_V15, "--datasets", "enron", "--configs", "fx_w_c5_full"],  # the registered seed
                ["--plan", mf.PLAN_V15, "--seed", "2", "--datasets", "enron"],  # no explicit cells
                ["--plan", mf.PLAN_V15, "--seed", "2", "--datasets", "enron", "--configs", "fx_w_c2_k0"],  # a PREREG_v13 half
                ["--seed", "2", "--datasets", "enron", "--configs", "fx_w_c5_full"]):  # another seed under PREREG_v4
        with pytest.raises(SystemExit):
            mf.main([*base, *bad])
    assert len(calls) == 2


def test_v15_default_plan_refuses_a_second_seed_silently_changing_a_registered_run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Under every plan but PREREG_v15 the seed stays the registered one: --seed 2 is refused there (see above); and with no --seed
    the registered value is passed through."""
    calls: list = []
    monkeypatch.setattr(mf, "run", lambda datasets, configs, *a, **k: calls.append(k["seed"]))
    monkeypatch.setattr(mf, "provenance", lambda *a, **k: {"prereg_commit": "0" * 40})
    base = ["--machine-code", "A", "--data-dir", str(tmp_path), "--out-root", str(tmp_path / "out")]
    assert mf.main([*base, "--datasets", "enron", "--configs", "fx_w_c5_full"]) == 0
    assert calls == [42]


@v6t.needs_git
def test_santander_trainer_v15_guards(tmp_path: Path) -> None:
    """PREREG_v15 on the Santander trainer: a PREREG_v4 cell and a PREREG_v9 / v11 cell in one invocation, with --seed 2 and
    --checkpoints; refused with the registered seed, without checkpoints, or with a PREREG_v6 / v12 configuration."""
    import santander_train.train_matched_pair as tmp
    cache, out = tmp_path / "cache", tmp_path / "out"
    v6t._cache(cache)
    for configs, extra in (("fx_n_c1_h0,fx_n0_c5_h0,fx_n0_c1_h0", ["--checkpoints", "60"]),  # the registered seed
                           ("fx_n_c1_h0,fx_n0_c5_h0", ["--seed", "2"]),  # no checkpoints
                           ("fx_n_c1_h0,fx_wh_c1_h0", ["--checkpoints", "60", "--seed", "2"]),  # a PREREG_v6 arm
                           ("fx_n_c1_k0", ["--checkpoints", "60", "--seed", "2"]),  # a PREREG_v12 fold
                           ("fx_n_c1_h0", ["--checkpoints", "60", "--seed", "2", "--plan", "prereg/PREREG_v4_factorial.md"])):  # another seed under PREREG_v4
        r = v6t._run(cache, out, configs, tmp.PLAN_V15, *extra)
        assert r.returncode != 0 and ("PREREG_v" in r.stderr or "checkpoints" in r.stderr), (configs, r.stderr[-400:])
    assert not out.exists() or not any(out.rglob("predictions.npz"))
    r = v6t._run(cache, out, "fx_n_c1_h0,fx_n0_c5_h0,fx_n0_c1_h0", tmp.PLAN_V15, "--checkpoints", "60", "--seed", "2")
    assert r.returncode == 0, r.stderr[-800:]
    import json
    for c in ("fx_n_c1_h0", "fx_n0_c5_h0", "fx_n0_c1_h0"):
        m = json.loads((out / c / "T60" / "run_meta.json").read_text(encoding="utf-8"))
        assert m["random_state"] == 2 and m["provenance"]["plan"] == tmp.PLAN_V15, c
