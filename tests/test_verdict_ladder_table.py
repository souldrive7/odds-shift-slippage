"""Tests of scripts/make_verdict_ladder_table.py (deviation C115): the body's Table 1 prints the registered categories as words
with the MAP@7 medians, and the committed tab_verdict_ladder_body.tex and .json are what the script writes from the shipped
analysis files. The script runs in a subprocess (it loads make_factorial_display.py and make_crossed_display.py itself)."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "make_verdict_ladder_table.py"
FIGURES = ROOT / "publications" / "shared" / "figures"
TABLE, SIDECAR = "tab_verdict_ladder_body.tex", "tab_verdict_ladder_body.json"
INPUTS = ROOT / "artifacts" / "results" / "factorial"
if not SCRIPT.is_file():
    pytest.skip("scripts/make_verdict_ladder_table.py is not part of this tree", allow_module_level=True)
needs_inputs = pytest.mark.skipif(not (INPUTS / "crossed").is_dir() or not (FIGURES / TABLE).is_file(),
                                  reason="the factorial's analysis files or the committed table are absent")


@pytest.fixture(scope="module")
def regenerated(tmp_path_factory):
    out = tmp_path_factory.mktemp("ladder")
    r = subprocess.run([sys.executable, "-W", "error::SyntaxWarning", str(SCRIPT), "--out", str(out)], cwd=ROOT,
                       capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stdout + r.stderr
    return out


@needs_inputs
def test_regenerated_files_equal_the_committed_ones(regenerated):
    for name in (TABLE, SIDECAR):
        assert (regenerated / name).read_bytes() == (FIGURES / name).read_bytes(), name


@needs_inputs
def test_words_stars_medians_and_bold(regenerated):
    side = json.loads((regenerated / SIDECAR).read_text(encoding="utf-8"))
    ch = side["checks"]
    assert ch["words_printed"] == 44 and ch["words_equal_category_table_marks"] == 44 and ch["words_equal_category_macros"] == 42
    assert ch["map_medians_equal_macros"] == 16 and ch["kept_equal_category_table"] == 16
    # the star marks every R1 word and no other (the caption: every draw beyond the margin, 95% interval above zero)
    words = [c for c in ch["log"] if "word" in c]
    assert sorted(c["word"].endswith("*") for c in words) == sorted(c["category"] == "R1" for c in words)
    assert ch["stars_on_r1_words"] == sum(c["category"] == "R1" for c in words)
    # six R1 words on the default start's MAP@7 line (the abstract's "beyond the margin in every draw in six of the eight" until deviation C118)
    assert sum(1 for c in words if c["comparison"] == "w" and c["metric"] == "map" and c["category"] == "R1") == 6
    body = (regenerated / TABLE).read_text(encoding="utf-8")
    bold = re.findall(r"\\textbf\{([^}]*)\}", body)
    assert bold == ["weight ahead"] * 4  # the two weighted-prior keeps (bibtex, Instacart), MAP@7 and rare lines
    assert side["weighted_prior_keeps_at_bstar_only"]["mulan_bibtex"]["w0_vs_own_twin_b60"] in (["R5", "R5"], ["R5+", "R5"], ["R5", "R5+"],
                                                                                              ["R5+", "R5+"])
    assert "twin kept (unresolved; tuned~N0)" in body and "twin kept (both capped alike at~5)" in body and "default" not in body.split(r"\midrule", 1)[1]
    # deviation C118: the registration prints as Supp. Table S-E's class letter (A before any result of the setting, B with related results
    # known, C with the full-data result of the same contrast known); the sidecar keeps the spelled-out timing
    rows = {r["setting"]: r["registered"] for r in side["rows"]}
    # deviation C120: the letters are spelled as the earlier results known at filing (none / related / same: classes A / B / C of Table S-E)
    assert {k: v["printed"] for k, v in rows.items()} == {"santander_lgbm": "related", "santander_xgb": "related", "mulan_corel5k": "none", "mulan_bibtex": "none",
                                                           "mulan_corel16k": "none", "mulan_enron": "none", "mulan_bookmarks": "none", "instacart": "same"}
    assert {v["printed"]: v["spelled"] for v in rows.values()} == {"none": "before its runs", "related": "after related results", "same": "after its full-data result"}
    assert re.findall(r" & (none|related|same) \\\\$", body, flags=re.M) == ["related", "related", "none", "none", "none", "none", "none", "same"]
    # the cap-2 comparison cells carry a dagger (the legend under the table keys it), on bibtex, corel16k and enron only
    assert body.count(r"$^{\dagger}$") == 3 and "c2:" not in body.split(r"\midrule", 1)[1]
