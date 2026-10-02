"""Counts and version statements of requirements.txt, DATA.md and REPRODUCE.md, checked against the shipped files.

These documents state how many files of a kind are shipped and under which library versions the result files were
computed. Each statement below is recomputed from the tree, so a document that falls behind the tree fails here.
Nothing is trained and nothing is written.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _text(rel: str) -> str:
    p = ROOT / rel
    if not p.is_file():
        pytest.skip(f"{rel} is not part of this tree")
    return p.read_text(encoding="utf-8")


def _flat(rel: str) -> str:
    return " ".join(_text(rel).split())


def _version_blocks() -> list[tuple[str, str | None, dict]]:
    """(file, machine code, versions) of every provenance block that records library versions."""
    blocks = []
    for f in sorted((ROOT / "artifacts" / "results").rglob("*.json")):
        stack = [json.loads(f.read_text(encoding="utf-8"))]
        while stack:
            o = stack.pop()
            if isinstance(o, dict):
                v = o.get("versions")
                if isinstance(v, dict) and "python" in v:
                    blocks.append((f.relative_to(ROOT).as_posix(), o.get("machine_code"), v))
                stack.extend(o.values())
            elif isinstance(o, list):
                stack.extend(o)
    return blocks


def test_requirements_header_states_the_versions_the_result_files_record():
    header = " ".join(line.lstrip("# ") for line in _text("requirements.txt").splitlines() if line.startswith("#"))
    pins = dict(re.findall(r"^([A-Za-z0-9_-]+)==([0-9.]+)$", _text("requirements.txt"), flags=re.M))
    blocks = _version_blocks()
    if not blocks:
        pytest.skip("no result file with a provenance block in this tree")
    by_machine: dict = {}
    for _f, machine, v in blocks:
        by_machine.setdefault(machine, set()).add(v["python"])
    assert by_machine == {"A": {"3.12.10"}, "B": {"3.13.15"}}
    assert "Python 3.12.10 on workstation A and Python 3.13.15 on workstation B" in header
    # the libraries of every block are the pins, except one R-POP file's numpy
    name = {"numpy": "numpy", "sklearn": "scikit-learn", "lightgbm": "lightgbm", "xgboost": "xgboost"}
    off = [(f, lib, v[lib]) for f, _m, v in blocks for lib in name if lib in v and v[lib] is not None and v[lib] != pins[name[lib]]]
    assert len(off) == 1 and off[0][1:] == ("numpy", "2.5.3") and off[0][0].startswith("artifacts/results/regpop/")
    assert "with the pins below in every block except one R-POP file, which records numpy 2.5.3" in header
    assert "every result file" not in header  # the earlier header claimed one Python version for every result file


def test_data_md_counts_the_shipped_run_meta_files_and_the_array_ledger():
    data = ROOT / "data"
    if not data.is_dir():
        pytest.skip("data/ is not part of this tree")
    metas = sorted(p.relative_to(data).as_posix() for p in data.glob("*/*/*/run_meta.json"))
    by_benchmark = Counter(m.split("/")[0] for m in metas)
    carriers = [m for m in metas if '"label_set"' in (data / m).read_text(encoding="utf-8")]
    doc = _flat("DATA.md")
    assert len(metas) == 70 and by_benchmark == {"santander": 45, "instacart": 25}
    assert len(carriers) == 21 and all(m.startswith("instacart/outputs_matched_pair") for m in carriers)
    assert "70 files (" in doc and "21 of the 70 shipped files" in doc and "the 45 Santander `run_meta.json` files" in doc
    assert "Only the 70 matched-pair, MLP, XGBoost and margin-arm `run_meta.json` files are shipped" in doc
    assert "(70 files; the three legacy" in _flat("REPRODUCE.md")
    # the Instacart matched-pair folder: 23 array configurations in DATA.md, 19 of them with a run_meta.json of their own
    assert sum(1 for m in metas if m.startswith("instacart/outputs_matched_pair/")) == 19 and "| 23: `unweighted`, `weighted`," in doc
    ledger = [line.split() for line in (data / "PRIMARY_ARRAYS.sha256").read_text(encoding="utf-8").splitlines() if line.strip()]
    stems = {entry.split(":", 1)[0] for _digest, entry in ledger}
    assert len(ledger) == 54 and len({digest for digest, _entry in ledger}) == 52 and len(stems) == 12 and all(s.endswith("ladder") or "_ladder_" in s for s in stems)
    assert "`data/PRIMARY_ARRAYS.sha256` — 54 lines" in doc and "the twelve `*_ladder*.json` files" in doc
    assert "lists the 54 array entries recorded by the twelve `*_ladder*.json` files (52 distinct hashes" in doc
    assert "the 46 array hashes" not in doc and "Only the 54" not in doc


def test_reproduce_map_names_every_result_file_of_the_canonical_folder():
    canonical = ROOT / "artifacts" / "results" / "canonical"
    if not canonical.is_dir():
        pytest.skip("the result files are not part of this tree")
    text = _text("REPRODUCE.md")
    named = set(re.findall(r"[A-Za-z0-9_]+\.json", text))
    for m in re.finditer(r"([A-Za-z0-9_]*)\{([^}]*)\}([A-Za-z0-9_]*\.json)", text):  # `santander_xgb_{ladder,whatif}.json`
        named |= {m.group(1) + alt.strip() + m.group(3) for alt in m.group(2).split(",")}
    files = sorted(p.name for p in canonical.glob("*.json"))
    assert len(files) > 80 and [f for f in files if f not in named] == []
    assert "That is every result file in `artifacts/results/canonical/`" in text
    assert "The map covers `artifacts/results/canonical/` only." in " ".join(text.split())
