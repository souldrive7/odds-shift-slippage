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
