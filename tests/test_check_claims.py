"""scripts/check_claims.py with and without the paper's LaTeX source.

Six of the nine claims read publications/ecir/main.tex. A tree that ships the compiled PDFs only cannot evaluate the
sentence part of those six; the script then reports each as skipped, still checks the part that reads result files,
and exits 0 when every other claim holds. The tests build such a tree in a temporary directory from the files the
script reads (result files and generated macros; nothing is trained and nothing is written into the repository).
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "publications" / "ecir" / "main.tex"
# every file the script reads when the source is absent (the popularity claim reads its result file after the source)
INPUTS = (
    "scripts/check_claims.py",
    "artifacts/results/canonical/mulan_twin_decision.json",
    "artifacts/results/canonical/capsel_extra.json",
    "artifacts/results/canonical/santander_margin.json",
    "artifacts/results/canonical/instacart_start_control.json",
    "publications/shared/figures/numbers.json",
    "publications/shared/figures/tab_ladder_ecir_body.tex",
)
SENTENCE_CLAIMS = ("ladder-ceiling-bound", "mulan-cell-denominator", "same-start-direction", "saturation-same-pair",
                   "favours-needs-an-interval", "popularity-bias-confirmed-on-santander")
SKIP_NOTE = "skipped: the paper source is not shipped"


def _tree_without_source(tmp_path: Path) -> Path:
    if not all((ROOT / rel).is_file() for rel in INPUTS):
        pytest.skip("the script or one of its inputs is not part of this tree")
    for rel in INPUTS:
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / rel, tmp_path / rel)
    return tmp_path


def _run(root: Path) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(root / "scripts" / "check_claims.py")], capture_output=True, text=True)


def test_without_the_paper_source_the_sentence_claims_are_skipped_and_the_exit_code_is_zero(tmp_path):
    r = _run(_tree_without_source(tmp_path))
    assert r.returncode == 0, r.stdout + r.stderr
    lines = r.stdout.strip().splitlines()
    assert lines[:-1] == [f"[check_claims] {name}: {SKIP_NOTE}" for name in SENTENCE_CLAIMS]
    assert lines[-1] == f"[check_claims] OK: 3 claims hold; 6 {SKIP_NOTE}"
    assert "FAIL" not in r.stdout


def test_without_the_paper_source_a_claim_the_result_files_contradict_still_fails(tmp_path):
    root = _tree_without_source(tmp_path)
    numbers = root / "publications" / "shared" / "figures" / "numbers.json"
    doc = json.loads(numbers.read_text(encoding="utf-8"))
    doc["nTwinCompare"] = int(doc["nTwinCompare"]) + 1  # a claim that reads no sentence
    doc["LadderMaxCeilGap"] = "9.999"  # the result-file part of a claim that also reads a sentence
    numbers.write_text(json.dumps(doc), encoding="utf-8")
    r = _run(root)
    assert r.returncode == 1
    assert "[check_claims] FAIL registered-counts-sum:" in r.stdout
    assert "[check_claims] FAIL ladder-ceiling-bound: the caption states 9.999" in r.stdout
    assert f"[check_claims] ladder-ceiling-bound: {SKIP_NOTE}" not in r.stdout  # it failed before it could be skipped
    assert r.stdout.strip().splitlines()[-1] == "[check_claims] 2 of 9 claims failed"


def test_in_this_tree_every_claim_holds_or_is_skipped_for_the_stated_reason():
    if not (ROOT / "scripts" / "check_claims.py").is_file():
        pytest.skip("the script is not part of this tree")
    r = _run(ROOT)
    assert r.returncode == 0, r.stdout + r.stderr
    last = r.stdout.strip().splitlines()[-1]
    if SOURCE.is_file():
        assert last == "[check_claims] OK: 9 claims hold" and SKIP_NOTE not in r.stdout
    else:
        assert last == f"[check_claims] OK: 3 claims hold; 6 {SKIP_NOTE}"
