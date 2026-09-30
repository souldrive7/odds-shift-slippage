"""code/mulan_factorial.py on synthetic data only (no MULAN file is read, no network, no metric).

The training checks need LightGBM, which the library CI does not install; they are skipped there. The same checks run
from `python code/mulan_factorial.py --selftest`.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import mulan_factorial as mf  # noqa: E402

needs_lgbm = pytest.mark.skipif(importlib.util.find_spec("lightgbm") is None, reason="lightgbm not installed")


@pytest.fixture(scope="module")
def two_runs(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, Path]:
    a, b = tmp_path_factory.mktemp("fx_a"), tmp_path_factory.mktemp("fx_b")
    assert mf.run_synthetic(a) == list(mf.SELFTEST_CONFIGS)
    assert mf.run_synthetic(b) == list(mf.SELFTEST_CONFIGS)
    return a, b


def test_config_names_follow_the_spec() -> None:
    mf.check_config_names()


def test_split_and_draw_masks() -> None:
    mf.selftest_split()


def test_raw_parser_is_the_frozen_parser_before_the_z_score() -> None:
    mf.selftest_parser()


def test_the_four_datasets_are_pinned() -> None:
    mf.check_datasets()


def test_pins_equal_the_earlier_fetch_provenance() -> None:
    """PINNED was copied from the fetch_provenance of the earlier MULAN result files; only that key is read."""
    canon = ROOT / "artifacts" / "results" / "canonical"
    dose = canon / "mulan_dose_response.json"
    sources = {"corel5k": dose, "bibtex": dose, "corel16k": canon / "mulan_dose_response_corel16k.json", "enron": dose}
    assert set(sources) == set(mf.DATASETS)
    if not all(p.exists() for p in sources.values()):
        pytest.skip("result files not present")
    for name, path in sources.items():
        prov = json.loads(path.read_text(encoding="utf-8"))["fetch_provenance"]
        for rel in mf.dataset_files(name):
            assert mf.PINNED[rel] == (prov[rel]["sha256"], prov[rel]["bytes"]), rel


def test_cache_refuses_other_bytes_and_missing_files(tmp_path: Path) -> None:
    with pytest.raises(SystemExit, match="missing"):
        mf.read_cached(tmp_path, "bibtex")
    for rel in mf.dataset_files("bibtex"):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_bytes(b"not the MULAN file")
    with pytest.raises(SystemExit, match="differs from the earlier fetch"):
        mf.read_cached(tmp_path, "bibtex")


@needs_lgbm
def test_checkpoint_probability_equals_the_library() -> None:
    assert mf.selftest_checkpoints() <= 1e-6


@needs_lgbm
def test_w0_starts_at_margin_zero() -> None:
    mf.selftest_w0_start()


@needs_lgbm
def test_layout_and_names(two_runs: tuple[Path, Path]) -> None:
    mf.check_layout(two_runs[0])


@needs_lgbm
def test_two_runs_are_byte_identical(two_runs: tuple[Path, Path]) -> None:
    assert mf.check_identical(*two_runs) == len(mf.SELFTEST_CONFIGS) * len(mf.CHECKPOINTS)


@needs_lgbm
def test_zero_positive_label_is_constant_and_flagged(two_runs: tuple[Path, Path]) -> None:
    mf.check_zero_positive(two_runs[0])


@needs_lgbm
def test_resume_skips_finished_configs(two_runs: tuple[Path, Path]) -> None:
    mf.check_resume(two_runs[1])


@needs_lgbm
@pytest.mark.parametrize("name", sorted(mf.LIKE_SHAPES))
def test_many_labels_some_never_positive_run_end_to_end(tmp_path: Path, name: str) -> None:
    """corel5k-like (374 labels) and enron-like (53): labels without fit positives in a split or a draw are constant."""
    assert mf.run_like(tmp_path, name) == list(mf.LIKE_CONFIGS)
    n_constant = mf.check_like(tmp_path, name)
    shape = mf.LIKE_SHAPES[name]
    assert min(n_constant.values()) >= shape["n_empty"] + shape["n_val_only"]


# PREREG_v5: bookmarks, one file without a train/test split, outside the v4 default ----------------------------------


def test_bookmarks_is_pinned_outside_the_v4_default_under_its_own_plan() -> None:
    assert "bookmarks" not in mf.DATASETS and mf.V5_DATASETS == ("bookmarks",)
    assert mf.DATASET_PLAN["bookmarks"] == "prereg/PREREG_v5_factorial.md" and mf.PLAN == "prereg/PREREG_v4_factorial.md"
    # pinned from the first fetch (no earlier MULAN run fetched bookmarks)
    assert mf.PINNED["bookmarks/bookmarks.xml"] == ("710acecc1aa359f357df8766e9359190e2788c05e4927bc73dc280d3b80c9d97", 7547)
    assert mf.PINNED["bookmarks/bookmarks.arff"] == ("5ce6788f4ed7704bb9b0f474b504c840055c68380f94f2889bc1e2a36bf5efd8", 73273832)


def test_single_file_split_rule() -> None:
    mf.selftest_single_file_split()


def test_fetch_records_the_pin_of_a_one_file_dataset_without_the_network(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    pins, _, _ = mf.synthetic_single_file(tmp_path)
    for rel, pin in pins.items():
        monkeypatch.setitem(mf.PINNED, rel, pin)
    monkeypatch.setattr(mf.urllib.request, "urlopen", lambda *a, **k: pytest.fail("the cache is complete: no download"))
    prov = mf.fetch(tmp_path, ["bookmarks"])
    assert set(prov) == set(mf.dataset_files("bookmarks"))
    for rel, rec in prov.items():
        assert rec["matches_pin"] is True and "no earlier MULAN run" in rec["pin"] and "matches_earlier_fetch" not in rec
        assert (rec["sha256"], rec["bytes"]) == pins[rel]


def test_cache_refuses_other_bytes_and_missing_files_for_bookmarks(tmp_path: Path) -> None:
    with pytest.raises(SystemExit, match="missing"):
        mf.read_cached(tmp_path, "bookmarks")
    for rel in mf.dataset_files("bookmarks"):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_bytes(b"not the MULAN file")
    with pytest.raises(SystemExit, match="differs from the earlier fetch"):
        mf.read_cached(tmp_path, "bookmarks")


def test_command_line_runs_each_dataset_under_its_own_committed_plan(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[tuple[list[str], str]] = []
    monkeypatch.setattr(mf, "run", lambda datasets, *a, **k: calls.append((list(datasets), k["plan"])))
    monkeypatch.setattr(mf, "provenance", lambda *a, **k: {"prereg_commit": "0" * 40})
    base = ["--machine-code", "A", "--data-dir", str(tmp_path), "--out-root", str(tmp_path / "out")]
    assert mf.main(base) == 0  # the default: the four datasets of PREREG_v4, under its plan
    assert mf.main([*base, "--datasets", "bookmarks", "--plan", mf.PLAN_V5]) == 0
    assert calls == [(list(mf.DATASETS), mf.PLAN), (["bookmarks"], mf.PLAN_V5)]
    for bad in (["--datasets", "bookmarks"], ["--datasets", "enron,bookmarks", "--plan", mf.PLAN_V5], ["--datasets", "enron", "--plan", mf.PLAN_V5], ["--datasets", "delicious"]):
        with pytest.raises(SystemExit):
            mf.main([*base, *bad])
    # a plan without a commit: refused, except for smoke runs
    monkeypatch.setattr(mf, "provenance", lambda *a, **k: {"prereg_commit": ""})
    with pytest.raises(SystemExit):
        mf.main([*base, "--datasets", "bookmarks", "--plan", mf.PLAN_V5])
    assert mf.main([*base, "--datasets", "bookmarks", "--plan", mf.PLAN_V5, "--allow-uncommitted"]) == 0
    assert len(calls) == 3


@needs_lgbm
def test_bookmarks_from_a_one_file_cache_end_to_end(tmp_path: Path) -> None:
    """Parsed from one sparse ARFF, split by the fixed rule, trained with the spec's layout; the label never positive
    is constant in every config."""
    n_constant = mf.check_single_file_end_to_end(tmp_path)
    assert set(n_constant) == set(mf.LIKE_CONFIGS) and min(n_constant.values()) >= 1


# PREREG_v6: the milder weight sqrt(n_neg/n_pos), arms wh and w0h, on the four PREREG_v4 datasets -----------------------


def test_v6_config_names_and_the_v4_grid_unchanged() -> None:
    mf.check_v6_config_names()
    mf.check_config_names()  # the PREREG_v4 grid is still exactly 108 configurations
    assert mf.PLAN_V6 == "prereg/PREREG_v6_factorial.md" and mf.V6_ARMS == ("wh", "w0h")
    import numpy as np

    y = np.array([1] * 5 + [0] * 45)
    assert mf.label_weight("wh", y) == mf.label_weight("w0h", y) == 3.0 and mf.label_weight("w", y) == 9.0 and mf.label_weight("n", y) == 1.0


@needs_lgbm
def test_v6_arms_start_where_the_plan_says() -> None:
    r = mf.selftest_v6_start()
    assert abs(r["w0h"] - r["wh"] - r["ln_w"]) < 4e-7


@needs_lgbm
def test_v6_arms_run_end_to_end(tmp_path: Path) -> None:
    assert mf.run_synthetic_v6(tmp_path) == list(mf.V6_SELFTEST_CONFIGS)
    mf.check_v6_run(tmp_path)


def test_command_line_runs_the_v6_arms_alone_under_their_plan(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[tuple[list[str], list[str], str]] = []
    monkeypatch.setattr(mf, "run", lambda datasets, configs, *a, **k: calls.append((list(datasets), list(configs), k["plan"])))
    monkeypatch.setattr(mf, "provenance", lambda *a, **k: {"prereg_commit": "0" * 40})
    base = ["--machine-code", "A", "--data-dir", str(tmp_path), "--out-root", str(tmp_path / "out")]
    assert mf.main([*base, "--plan", mf.PLAN_V6]) == 0  # the four datasets, the 72 PREREG_v6 configurations
    assert mf.main([*base, "--plan", mf.PLAN_V6, "--datasets", "enron", "--configs", "fx_w0h_c2_h1"]) == 0
    assert calls == [(list(mf.DATASETS), list(mf.V6_CONFIGS), mf.PLAN_V6), (["enron"], ["fx_w0h_c2_h1"], mf.PLAN_V6)]
    assert mf.main(base) == 0 and calls[-1] == (list(mf.DATASETS), list(mf.CONFIGS), mf.PLAN)  # PREREG_v4's default unchanged
    for bad in (["--configs", "fx_wh_c2_full"],  # the PREREG_v4 plan
                ["--plan", mf.PLAN_V6, "--configs", "fx_wh_c2_full,fx_w_c2_full"],  # mixed with PREREG_v4
                ["--plan", mf.PLAN_V6, "--datasets", "bookmarks"],  # not registered on bookmarks
                ["--plan", mf.PLAN_V6, "--configs", "fx_w_c2_full"]):  # a PREREG_v4 configuration under PREREG_v6
        with pytest.raises(SystemExit):
            mf.main([*base, *bad])
    assert len(calls) == 3


def test_v11_config_names_cover_n0s_whole_grid() -> None:
    """PREREG_v11: n0 on every cap and draw of the PREREG_v4 grid; the PREREG_v8 cells keep their objects; each
    configuration equals PREREG_v4's n at the same cell except for its name and its start."""
    assert set(mf.V11_CONFIGS) == {mf.config_name("n0", c, d) for c in mf.CAPS for d in mf.DRAWS} and len(mf.V11_CONFIGS) == 36
    assert set(mf.V8_CONFIGS) < set(mf.V11_CONFIGS) and not set(mf.V11_CONFIGS) & (set(mf.CONFIGS) | set(mf.V6_CONFIGS))
    skip = ("arm", "boost_from_average")
    for name, cfg in mf.V11_CONFIGS.items():
        n = mf.CONFIGS[name.replace("fx_n0_", "fx_n_", 1)]
        assert {k: cfg[k] for k in n if k not in skip} == {k: v for k, v in n.items() if k not in skip}, name
        assert cfg["arm"] == "n0" and cfg["boost_from_average"] is False and cfg["weighted"] is False
        assert mf.ALL_CONFIGS[name] is (mf.V8_CONFIGS.get(name) or cfg)


def test_command_line_runs_v11_alone_under_its_plan(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[tuple[list[str], list[str], str]] = []
    monkeypatch.setattr(mf, "run", lambda datasets, configs, *a, **k: calls.append((list(datasets), list(configs), k["plan"])))
    monkeypatch.setattr(mf, "provenance", lambda *a, **k: {"prereg_commit": "0" * 40})
    base = ["--machine-code", "A", "--data-dir", str(tmp_path), "--out-root", str(tmp_path / "out")]
    assert mf.main([*base, "--plan", mf.PLAN_V11]) == 0  # the four datasets, n0's 36 configurations
    assert calls == [(list(mf.DATASETS), list(mf.V11_CONFIGS), mf.PLAN_V11)]
    assert mf.main([*base, "--plan", mf.PLAN_V8, "--configs", "fx_n0_c2_h3"]) == 0 and calls[-1][2] == mf.PLAN_V8  # PREREG_v8 unchanged
    for bad in (["--plan", mf.PLAN_V11, "--configs", "fx_n0_c1_full,fx_n_c1_full"],  # mixed with PREREG_v4
                ["--plan", mf.PLAN_V11, "--datasets", "bookmarks"],  # not in the plan
                ["--plan", mf.PLAN_V8, "--configs", "fx_n0_c1_h0"],  # a PREREG_v11 cell under PREREG_v8
                ["--configs", "fx_n0_c0.3_full"]):  # under PREREG_v4
        with pytest.raises(SystemExit):
            mf.main([*base, *bad])
    assert len(calls) == 2


@needs_lgbm
def test_v11_n0_records_the_first_tree(tmp_path: Path) -> None:
    x_tr, y_tr, x_te, y_te, names = mf.synthetic_dataset()
    cfgs = ("fx_n0_c0.3_full", "fx_n0_c2_h3")
    assert mf.run_prepared(mf.prepare(x_tr, y_tr, x_te, y_te, names), "synthetic", cfgs, tmp_path, files={}, n_jobs=1) == list(cfgs)
    for cname in cfgs:
        meta = json.loads((tmp_path / "synthetic" / cname / "run_meta.json").read_text(encoding="utf-8"))
        fitted = [r for r in meta["per_label"] if not r["constant"]]
        assert fitted and all(isinstance(r["first_tree_constant"], bool) for r in fitted)
