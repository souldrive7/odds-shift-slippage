"""Tests of scripts/make_verdict_ladder_table.py (deviation C115): the verdict table prints the registered categories as words
with the MAP@7 medians, and the committed tab_verdict_ladder_body.tex and .json are what the script writes from the shipped
analysis files. Since revision B9 (deviation C124) the main text's Table 2 is the plain layout (--layout plain,
tab_verdict_plain_body.tex, .json and tab_verdict_plain_macros.tex): the same categories, medians and keeps as a decision table
(the model kept, the utilities on which it was ahead), checked here against the ladder and against the categories; the ladder,
which no document inputs since C124, still regenerates byte for byte with every check but the main-text clauses of check (6),
which follow the table the main text inputs. The script runs in a subprocess (it loads make_factorial_display.py and
make_crossed_display.py itself)."""

from __future__ import annotations

import importlib.util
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
    assert "twin kept (tuned~N0; unresolved)" in body and "twin kept (both capped alike at~5)" in body and "default" not in body.split(r"\midrule", 1)[1]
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


# ---- the plain layout (revision B9, deviation C124): the main text's Table 2 ----------------------------------------------------
TABLE_PLAIN, SIDECAR_PLAIN, MACROS_PLAIN = "tab_verdict_plain_body.tex", "tab_verdict_plain_body.json", "tab_verdict_plain_macros.tex"
MAIN_TEX = ROOT / "publications" / "ecir" / "main.tex"
needs_plain = pytest.mark.skipif(not (INPUTS / "crossed").is_dir() or not (FIGURES / TABLE_PLAIN).is_file(),
                                 reason="the factorial's analysis files or the committed plain table are absent")
# the main text's clauses that the plain table's words restate (the script's PLAIN_CLAUSES and PLAIN_B60_CLAUSE, written out here)
PLAIN_CLAUSES = (r"the draws are unresolved, so the rule keeps the control by default",
                 r"on the two complementary halves of the training set the weight was ahead of the tuned control on $\mapseven$ beyond the margin",
                 r"the weight stayed within the margin of the twin in every draw on both utilities, so the rule keeps the twin",
                 r"On bibtex this holds at its tuned cap and trees only; at 60 trees the draws are unresolved.")


def _run(out: Path, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-W", "error::SyntaxWarning", str(SCRIPT), "--out", str(out), *extra], cwd=ROOT,
                          capture_output=True, text=True, encoding="utf-8")


@pytest.fixture(scope="module")
def regenerated_plain(tmp_path_factory):
    out = tmp_path_factory.mktemp("plain")
    r = _run(out, "--layout", "plain")
    assert r.returncode == 0, r.stdout + r.stderr
    return out


@needs_plain
def test_plain_regenerated_files_equal_the_committed_ones(regenerated_plain):
    for name in (TABLE_PLAIN, MACROS_PLAIN):
        assert (regenerated_plain / name).read_bytes() == (FIGURES / name).read_bytes(), name
    got, want = (regenerated_plain / SIDECAR_PLAIN).read_bytes(), (FIGURES / SIDECAR_PLAIN).read_bytes()
    if MAIN_TEX.is_file():
        assert got == want, SIDECAR_PLAIN
    else:
        # mirror v12: the anonymous mirror ships no LaTeX source, so check (6) is skipped there and the sidecar records that
        # outcome in its one field main_tex_clauses (the committed file records "ok", the check run against main.tex); every
        # other byte of the sidecar is the committed one
        ok, skipped = b'"main_tex_clauses": "ok"', b'"main_tex_clauses": "skipped: no main.tex (the anonymous mirror ships no LaTeX source)"'
        assert want.count(ok) == 1 and got.count(skipped) == 1, SIDECAR_PLAIN
        assert got.replace(skipped, ok) == want, SIDECAR_PLAIN


def _ahead_on(cm: str, cr: str, kept_side: str) -> str:
    """Re-derived from the categories: R1/R4 an unweighted lead, R2 a weighted lead, R3/R5 none; the side not kept leads on none."""
    side = {m: ("unweighted" if c.rstrip("+-") in ("R1", "R4") else "weighted" if c.rstrip("+-") == "R2" else None) for m, c in (("map", cm), ("rare", cr))}
    assert all(s in (None, kept_side) for s in side.values()), (cm, cr, kept_side)
    led = [m for m in ("map", "rare") if side[m] == kept_side]
    return "both" if len(led) == 2 else {"map": r"$\mathrm{MAP}@7$", "rare": "rare"}[led[0]] if led else "neither"


@needs_plain
def test_plain_layout_prints_the_ladders_categories_medians_and_keeps(regenerated, regenerated_plain):
    lad = {r["setting"]: r for r in json.loads((regenerated / SIDECAR).read_text(encoding="utf-8"))["rows"]}
    plain = json.loads((regenerated_plain / SIDECAR_PLAIN).read_text(encoding="utf-8"))
    assert [r["setting"] for r in plain["rows"]] == list(lad)  # the same eight settings in the same order
    for r in plain["rows"]:
        L = lad[r["setting"]]
        assert r["kept"] == L["kept"], r["setting"]
        for c, cats in r["categories"].items():
            assert (cats is None) == (L["comparisons"][c] is None), (r["setting"], c)
            if cats is not None:
                assert cats == {m: e["category"] for m, e in L["comparisons"][c]["metrics"].items()}, (r["setting"], c)
        assert r["map_medians"] == {c: L["comparisons"][c]["metrics"]["map"]["median"] for c in ("w", "w0")}, r["setting"]
    # the settings compared at cap 2 with W0's trees (the caption's \nVtCapTwoSettings) are the ladder's dagger rows
    moved = [L["label"] for L in lad.values() if L["comparisons"]["n0"] and L["comparisons"]["n0"]["moved"]]
    assert plain["cap_two_settings"] == ["bibtex", "corel16k", "enron"] and len(moved) == 3
    macros_plain = (regenerated_plain / MACROS_PLAIN).read_text(encoding="utf-8")
    assert "\\newcommand{\\nVtCapTwoSettings}{bibtex, corel16k and enron}\n" in macros_plain
    assert macros_plain.endswith(r"\newcommand{\nVtReplicatesNote}{Replicates: the models kept over the re-partitioned replicates, W vs N and W0 vs N}" + "\n")  # Z14
    # one line per setting: kept, ahead on and the MAP@7 median per start, the control's lead; every word re-derived here
    body = (regenerated_plain / TABLE_PLAIN).read_text(encoding="utf-8")
    rows = body.split(r"\midrule")[1].strip().split("\n")
    lines = [ln for ln in rows if ln.endswith(r"\\") and not ln.startswith(r"\addlinespace")]
    assert len(lines) == 8
    for ln, r in zip(lines, plain["rows"], strict=True):
        cats, kept = r["categories"], r["kept"]
        assert kept["w"] == "N"  # from the default start the twin is kept in every setting
        expected = ["twin", _ahead_on(cats["w"]["map"], cats["w"]["rare"], "unweighted"), "$" + r["map_medians"]["w"] + "$",
                    r"\textbf{weight}" if kept["w0"] == "W0" else "twin",
                    _ahead_on(cats["w0"]["map"], cats["w0"]["rare"], "weighted" if kept["w0"] == "W0" else "unweighted"), "$" + r["map_medians"]["w0"] + "$",
                    r"\mbox{--}" if cats["n0"] is None else _ahead_on(cats["n0"]["map"], cats["n0"]["rare"], "unweighted"),
                    r["replicates"] or r"\mbox{--}"]  # Z14: the replicate keeps (resplit_numbers.tex) or a dash
        assert [c.strip() for c in ln[:-2].split(" & ")][1:] == expected, ln
    assert re.findall(r"\\textbf\{([^}]*)\}", body) == ["weight", "weight"]  # the two weighted-prior keeps: bibtex and Instacart (no weight kept in a replicate)
    # Z14: the replicates column prints the arms PREREG_v16 kept (resplit_numbers.tex), the four benchmarks only
    rs = dict(re.findall(r"\\newcommand\{\\(nRs\w+)\}\{([^}]*)\}", (FIGURES / "resplit_numbers.tex").read_text(encoding="utf-8")))
    stems = {"mulan_corel5k": "CorelFive", "mulan_bibtex": "Bibtex", "mulan_corel16k": "CorelSixteen", "mulan_enron": "Enron"}
    for r in plain["rows"]:
        if r["setting"] in stems:
            assert r["replicates"] == rs[f"nRsKeep{stems[r['setting']]}WN"] + "; " + rs[f"nRsKeep{stems[r['setting']]}WzN"], r["setting"]
        else:
            assert r["replicates"] is None, r["setting"]
    assert [r["setting"] for r in plain["rows"] if r["kept"]["w0"] == "W0"] == ["mulan_bibtex", "instacart"]
    # fewer symbols: no star, no dagger, no plan-known column (Supp. Table S-E), no R code
    table = body.split(r"\toprule", 1)[1].split(r"\bottomrule", 1)[0]
    assert "*" not in table and r"\dagger" not in table and "related" not in table and not re.search(r"\bR[1-5]\b", table)
    # the two keeps revisited after the results, with the medians of keep_facts_numbers.tex and crossed_numbers.tex
    kf = dict(re.findall(r"\\newcommand\{\\(nKf\w+)\}\{([^}]*)\}", (FIGURES / "keep_facts_numbers.tex").read_text(encoding="utf-8")))
    xc = dict(re.findall(r"\\newcommand\{\\(nXc\w+)\}\{([^}]*)\}", (FIGURES / "crossed_numbers.tex").read_text(encoding="utf-8")))
    assert (r"\multicolumn{4}{@{}l}{\quad bibtex, against the tuned control} & control & neither & $+" + kf["nKfBibtexExtMedian"].lstrip("0") + r"$ & & \\") in body
    assert xc["nXcIcMapMedian"].startswith("-")  # crossed_numbers.tex: weighted-role arm minus twin; the table prints twin minus weighted
    assert (r"\multicolumn{4}{@{}l}{\quad Instacart cell, both models capped at~\nIScapSelected} & twin & neither & $+"
            + xc["nXcIcMapMedian"].lstrip("-").lstrip("0") + r"$ & & \\") in body


@needs_plain
def test_plain_layout_checks_the_main_text_clauses(regenerated_plain, tmp_path):
    """Check (6) in plain mode: the main text prints each clause the table's words restate exactly once (the sidecar records the
    outcome), and a main text without one is refused."""
    if not MAIN_TEX.is_file():
        pytest.skip("the LaTeX sources are not shipped (anonymous mirror)")
    tex = MAIN_TEX.read_text(encoding="utf-8")
    assert json.loads((regenerated_plain / SIDECAR_PLAIN).read_text(encoding="utf-8"))["main_tex_clauses"] == "ok"
    assert r"\input{../shared/figures/tab_verdict_plain_body.tex}" in tex and "tab_verdict_ladder_body" not in re.sub(r"(?<!\\)%[^\n]*", "", tex)
    for clause in PLAIN_CLAUSES:
        assert tex.count(clause) == 1, clause
    broken = tmp_path / "main.tex"
    broken.write_text(tex.replace(PLAIN_CLAUSES[0], "the draws are unresolved"), encoding="utf-8", newline="\n")
    r = _run(tmp_path / "out", "--layout", "plain", "--main-tex", str(broken))
    assert r.returncode != 0 and "refused: the main text lacks (or repeats)" in r.stdout + r.stderr


@needs_inputs
def test_ladder_main_text_check_follows_the_table_the_main_text_inputs(tmp_path):
    """Check (6) for the ladder: skipped for a main text that does not input the ladder table (B9's), still enforced for one that
    does (B8.0.2's Section 6 clauses), refused when such a main text lacks one of them."""
    sc = importlib.util.spec_from_file_location("make_verdict_ladder_table_t", SCRIPT)
    mod = importlib.util.module_from_spec(sc)
    sc.loader.exec_module(mod)
    if MAIN_TEX.is_file():
        assert mod.check_main_tex(MAIN_TEX) == "skipped: main.tex does not input tab_verdict_ladder_body.tex"
    ladder_tex = tmp_path / "main.tex"
    ladder_tex.write_text(r"\input{../shared/figures/tab_verdict_ladder_body.tex}" + "\n" + "\n".join((*mod.SECTION6_CLAUSES, mod.BODY_B60_CLAUSE)) + "\n",
                          encoding="utf-8", newline="\n")
    assert mod.check_main_tex(ladder_tex) == "ok"
    ladder_tex.write_text(r"\input{../shared/figures/tab_verdict_ladder_body.tex}" + "\n" + "\n".join(mod.SECTION6_CLAUSES) + "\n", encoding="utf-8", newline="\n")
    with pytest.raises(SystemExit, match="refused: the main text lacks"):
        mod.check_main_tex(ladder_tex)
