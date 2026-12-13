#!/usr/bin/env python3
"""The body's Table 1 (deviation C115): the registered verdicts of the factorial in words with the MAP@7 median of the two
comparisons against the own-tuned twin, one row per setting, from the analysis JSONs only.

Written on 2026-10-02, after every result of the factorial and of its extensions had been opened and after reader panels,
for the revision B7.9 (deviation C115, filed after the author's ruling of 2026-10-02 on those panels). It began as the
generator of the experimental variant B7.9z: B7.9y's table of words plus the MAP@7 medians that B7.9x printed, with the
"after the extensions" entry set as one phrase across the row's lines. B7.9 adds the fixes of the panel on B7.9z: the
star on R1 words (every draw beyond the margin, 95% interval above zero), so that R1 and R4 differ in the table; bibtex's
extension phrase names the rule's default; the registered column is spelled out. Nothing about any result, category,
rule, margin, arm, draw, selection or verdict changes; the table re-prints the registered categories as words and the
MAP@7 medians of factorial_numbers.tex. The category table of deviations C55 (1) and C68 (the marks, the means, the B60
cells, the milder weight; tab_factorial_table2_body.tex) prints in the supplement as Table S-AB.

Inputs, read through the scripts that already print them:
  scripts/make_factorial_display.py's loaders on <in> (the same files that write tab_factorial_table2_body.tex, the
  category table: <setting>_factorial.json, instacart_factorial.json with instacart_w_factorial.json, instacart_n0_factorial.json
  and the PREREG_v8 / v9 files <setting>_n0_bstar_factorial.json), so every category is re-derived from the per-draw points
  with the registered capsel_draws.categorize() and must equal the file's (read_cell refuses otherwise);
  scripts/make_crossed_display.py's setting_block() / instacart_block() on <in>/crossed (PREREG_v11 to v13: W0 against N0
  tuned like every other arm, and Instacart's W0 against the twin both capped at 5), the extension Section 6 and Supp.
  Table S-Z print; tab_halves_bibtex_supp.tex (PREREG_v13 (a), Supp. Table S-Y) for the bibtex halves clause.

The table (tab_verdict_ladder_body.tex, a complete tabular without caption; the paper supplies the caption):
one row per setting in Figure 1's order, each row two text lines: the upper line MAP@7, the lower line rare-tercile
recall@7 (columns 1-3); columns:
  (1) default start, W vs N: the registered category of twin minus W against the own-tuned twin at B* (Instacart: its
      fixed uncapped 60-tree cell, untuned), as a word: R1 "twin ahead*" (the star: every draw beyond the margin, 95%
      interval above zero), R4 "twin ahead", R2 "weight ahead", R3 "within margin", R5 (R5+, R5- included) "unresolved";
      on the upper line the MAP@7 median over the five draws before the word ("$+.0234$ twin ahead*": the macro's value
      without the leading zero, sign printed);
  (2) weighted prior, W0 vs N: likewise (median and word); the words in bold where the registered keep-weight rule (C49,
      C51 (4), C53) keeps the weight (bibtex, Instacart); everywhere else it keeps the twin;
  (3) same start, W0 vs N0: the untuned same-start twin (an interpretive control outside the rule) at PREREG_v8 / v9's
      B* comparison cell, "c2: " before the upper word where both arms are at cap 2 with W0's trees (PREREG_v8 6 (a)),
      PREREG_v6 (b) at Instacart's cell; "--" where none exists (Santander XGBoost, bookmarks); words only (no medians:
      the width);
  (4) after the extensions (planned after the results): where the registered rule kept the weight, the keep under the
      extension as ONE phrase, set as one top-aligned paragraph of fixed width across the row's lines (EXT_PHRASE; a row
      gets as many text lines as its phrase needs, the extra ones empty elsewhere); "--" where the registered rule already
      kept the twin from both starts (the extension kept the twin there too: checked);
  (5) registered (W, W0): when W and W0 against N were registered, spelled out as one top-aligned paragraph of fixed
      width across the row's two lines: "before its runs", "after related results" (were known), "after its full-data
      result" (Instacart); the source of each flag is in the sidecar.
Layout: 7 pt on 8 pt leading (\\fontsize{7}{8}: ecrm0700 at its design size; nothing is scaled; at a true 7.5 pt the words
and medians do not fit the width: the B7.9z ledger). A tabular* of the text width whose column gaps take the space the
words leave.

Checks (refused on any failure; the outcomes are written to the sidecar):
  (1) every word's category equals the cell's category macro in factorial_numbers.tex (\\nFx<Tag><Arm><Budget>Own<Metric>
      Category, \\nFx<Tag><Vnine|Veight>NzeroBstar<Metric>Category) where one exists, and the mark that
      tab_factorial_table2_body.tex (the category table) prints for the same cell, R5 by its sign pattern; the star is
      printed exactly on the R1 words;
  (2) every kept arm equals the category table's kept column and the keep rule applied to the two printed categories;
  (3) every median equals its macro (string for string; Instacart's W0 vs N0 has none and is checked on its draws), the
      16 printed ones (MAP@7, columns 1-2) included; every cell has the five registered draws and its summary equals its
      per-draw points;
  (4) the extension column: the categories and keep of make_crossed_display's blocks equal crossed_numbers.tex's macros
      (\\nXc<Tag>Keep, \\nXc<Tag>WzeroNzeroBstar<Map|Rare>, \\nXcIcKeep, \\nXcIcMap, \\nXcIcRare) and Supp. Table S-Z's rows
      (tab_crossed_supp.tex); every setting's extension keep is the twin; bibtex's B* categories are both unresolved (R5
      family), so the rule keeps the twin by its default, and Instacart's both R3; on bibtex both training halves put W0
      ahead of the tuned N0 on MAP@7 beyond the margin at B* (descriptive, Supp. Table S-Y);
  (5) the weighted-prior keeps hold at B* only where the body says so: bibtex's W0 against its own-tuned twin at 60 trees
      is unresolved (R5 family) on both utilities (the B60 marks of Supp. Table S-AB), the clause BODY_B60_CLAUSE of
      Section 6;
  (6) where publications/ecir/main.tex exists (not in the anonymous mirror, which ships no LaTeX source) and inputs this
      layout's table, the main text prints the clauses that the table's words restate: SECTION6_CLAUSES and
      BODY_B60_CLAUSE (B8.0.2's Section 6) for the ladder, PLAIN_CLAUSES and PLAIN_B60_CLAUSE (Sections 3 and 3.1 since
      deviation C124) for --layout plain; since C124 the main text inputs the plain table, so the ladder's check is
      skipped there and its other checks stand; the ladder's sidecar does not depend on whether the check ran, the plain
      sidecar records its outcome.

  python scripts/make_verdict_ladder_table.py [--in artifacts/results/factorial] [--out publications/shared/figures]
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "publications" / "shared" / "figures"
MAIN_TEX = ROOT / "publications" / "ecir" / "main.tex"
TABLE = "tab_verdict_ladder_body.tex"
SIDECAR = "tab_verdict_ladder_body.json"
MACROS = "factorial_numbers.tex"
XC_MACROS = "crossed_numbers.tex"
XC_TABLE = "tab_crossed_supp.tex"  # Supp. Table S-Z's body
HALVES_BIBTEX = "tab_halves_bibtex_supp.tex"  # Supp. Table S-Y's bibtex part
OLD_TABLE = "tab_factorial_table2_body.tex"  # the category table (C55 (1), C68), Supp. Table S-AB since deviation C115
HEAD = "% AUTO-GENERATED by scripts/make_verdict_ladder_table.py -- do not edit. The body's verdict table (Table 2) in words with MAP@7 medians (deviations C115, C118)."


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


fd = _load("make_factorial_display")  # the loaders, Cell, wording() and keep_verdicts() the category table is written with
xd = _load("make_crossed_display")  # the extension's blocks, as crossed_numbers.tex and Table S-Z are written

# ---- what the table prints ------------------------------------------------------------------------------------------

METRICS = ("map", "rare")
DECIMALS = fd.MACRO_DECIMALS  # {"map": 4, "rare": 3}
VERDICT = {"R1": "twin ahead", "R4": "twin ahead", "R2": "weight ahead", "R3": "within margin", "R5": "unresolved"}
STAR = "*"  # printed after the word of an R1 cell only (the caption: every draw beyond the margin, 95% interval above zero)
STARRED = ("R1",)
ROW_SETTINGS = ("santander_lgbm", "santander_xgb", "mulan_corel5k", "mulan_bibtex", "mulan_corel16k", "mulan_enron", "mulan_bookmarks", "instacart")
LABEL_LINES = {"santander_lgbm": ("Santander", "LightGBM"), "santander_xgb": ("Santander", "XGBoost"), "mulan_corel5k": ("corel5k", ""),
               "mulan_bibtex": ("bibtex", ""), "mulan_corel16k": ("corel16k", ""), "mulan_enron": ("enron", ""),
               "mulan_bookmarks": ("bookmarks", ""), "instacart": ("Instacart", "cell")}
XC_TAG = {k: tag for k, _, tag in xd.SETTINGS}  # santander_lgbm -> SantLgbm, ...
DASH = r"\mbox{--}"
C2_PREFIX = r"$^{\dagger}$"  # PREREG_v8 6 (a)'s moved comparison cell (both arms at cap 2 with W0's trees); the legend under the table keys the dagger
# (deviation C118; "c2: " until B7.9: three cold readers could not decode it)
EXT_QUALIFIER = {"mulan_bibtex": "tuned~N0", "instacart": "capped alike"}  # Section 6's words
# The column-(4) phrase, one paragraph across the row's lines. bibtex: the extension's B* draws are unresolved on both
# utilities (R5+ / R5, checked below), so the rule keeps the twin (it keeps a weight only if the weight is ahead, as the
# caption says), not because the twin is ahead. The phrase prints the category's word, "unresolved", and no "default":
# B7.9z's "twin kept by default" was read as the default start by two readers, and "rule's default" does not fit the
# width beside the spelled-out registered column (the B7.9 ledger). Instacart: capped alike, R3 / R3.
# C118: the phrases say what the extension compared (the registration column now takes a letter, which frees the width).
EXT_PHRASE = {"mulan_bibtex": r"twin kept (tuned~N0; unresolved)", "instacart": r"twin kept (both capped alike at~5)"}  # C121: order for width
EXT_LINES = {"mulan_bibtex": 2, "instacart": 2}  # the paragraph's lines at EXT_WIDTH (measured in the PDF; the row has max(2, n) lines)
EXT_WIDTH = "75pt"  # two lines each at 7 pt: "twin kept (tuned N0;" / "unresolved)" and "twin kept (both" / "capped alike at 5)" (measured in the PDF; 70 pt gave three)
MARGIN = {"map": 0.005, "rare": 0.02}  # the registered margins (Section 6), for the halves clause only
BEFORE, AFTER, AFTER_FULL = "before", "after", "after, full data"
# The registered column, spelled out (the panel on B7.9z read "before" / "after" as cryptic); one paragraph per row.
# (T1 fonts do not break after an explicit hyphen by themselves: \allowbreak permits "after its full-" / "data result".)
# C118: the status letter of Supp. Table S-E's classes (A: filed before any result of the setting; B: filed before its own results,
# with related results of the same setting known; C: filed with the full-data result of the same contrast known). Until B7.9 the
# column spelled the timing out ("before its runs", "after related results", "after its full-data result").
# C120, C121: words instead of the letters A, B, C of Supp. Table S-E (two readers of the cold read could not map the letters), under
# the head "plan known": none of the plan's runs (A), related results of the setting (B), the same contrast's full-data result (C)
REG_WORDS = {BEFORE: "none", AFTER: "related", AFTER_FULL: "same"}
REG_SPELLED = {BEFORE: "before its runs", AFTER: "after related results", AFTER_FULL: "after its full-data result"}
REG_WIDTH = "12pt"  # one letter

# The registration of W and W0 against N (Section 6's labels; Supp. Table S-E's classes: A before any result of the setting;
# B before its own results with related results of the setting known; C with the full-data result of the same contrast known).
_SANT = (AFTER, "PREREG_v4 (filed 2026-09-24) after PREREG_v2's registered replication of W against N at c = 2 and its start control (W0) on "
                "Santander: 0 (i); the 60-tree cells repeat runs whose scores were known (Section 9 'Registration', 0 (iv) as corrected in "
                "C58); Supp. Table S-E row 1: Santander B")
_BENCH = (BEFORE, "PREREG_v4 (filed 2026-09-24) before any configuration of section 2 was trained: 0 (iv); Supp. Table S-E rows 1-2: A")
REGISTRATION: dict[str, tuple[str, str]] = {
    "santander_lgbm": _SANT, "santander_xgb": _SANT,
    **{k: _BENCH for k in ("mulan_corel5k", "mulan_bibtex", "mulan_corel16k", "mulan_enron")},
    "mulan_bookmarks": (BEFORE, "PREREG_v5 (filed 2026-09-25) before any configuration was trained and before any PREREG_v4 result was read: "
                                "0 (iv); Supp. Table S-E row 1: A"),
    "instacart": (AFTER_FULL, "W: PREREG_v5 (b) with the released full-data weighted arm from the default start known, 0 (v); W0: PREREG_v4 "
                              "with the full-data W0 result known, 0 (i); lock 9; Supp. Table S-E rows 1-2: C"),
}
# The control's registration (every one after related results; main.tex lock 10), recorded in the sidecar and keyed in the caption.
CONTROL_REGISTRATION = {
    "santander_lgbm": "PREREG_v9 (filed 2026-09-27) after W0's draw results and the benchmarks' N0 results: 0 (ii), (iii); lock 10; S-E row 3: B",
    **{k: "PREREG_v8 (filed 2026-09-27) after W0's draw results were known: 0 (ii); lock 10; S-E row 3: B"
       for k in ("mulan_corel5k", "mulan_bibtex", "mulan_corel16k", "mulan_enron")},
    "instacart": "PREREG_v6 (b) with W0's full-data result known: 0 (i)-(iv); lock 10; S-E row 3: B",
}
# Section 6's "Planned after the results" paragraph: the clauses the extension column and the caption restate.
SECTION6_CLAUSES = (
    r"\paragraph{Planned after the results (\Supp{Table~S-Z}).}",
    r"it was kept over the weight in every setting (on bibtex by the rule's default).",  # C122
    r"the draws at the selected cells are unresolved (R5), so the rule keeps the twin by default",
    r"although there, on the two complementary training halves, W0 was ahead on $\mapseven$ beyond the margin",
    r"(descriptive; \Supp{Table~S-Y})",
    "W0 stayed within the margin of N in every draw on both utilities (R3), so the rule keeps the twin",
)
# Section 6's weighted-prior sentence: bibtex's keep is a B* keep; at 60 trees its draws are unresolved on both utilities (check (5)).
BODY_B60_CLAUSE = r"bibtex at B$^{*}$ only: unresolved at 60 trees, \Supp{Table~S-AB}"

# ---- the plain layout (candidate B9, --layout plain) --------------------------------------------------------------------
# The same rows, categories, medians and keeps with fewer symbols: a utility column instead of upright / italic lines, no star
# (R1 and R4 both print "twin ahead": an R1 cell meets R4's condition, so the word is exact; Supp. Table S-AB keeps the marks),
# no dagger (the settings compared at cap 2 print as the macro \nVtCapTwoSettings for the legend), no plan-known column (Supp.
# Table S-E), column heads in words with the symbols beneath. The extension phrase of bibtex names the start-matched control,
# which the extension kept (B9's prose keeps "twin" for the own-tuned twin).
TABLE_PLAIN = "tab_verdict_plain_body.tex"
SIDECAR_PLAIN = "tab_verdict_plain_body.json"
MACROS_PLAIN = "tab_verdict_plain_macros.tex"
UTILITY_WORDS = {"map": r"$\mathrm{MAP}@7$", "rare": "rare recall"}
LABEL_LINES_PLAIN = {**LABEL_LINES, "instacart": ("Instacart", "(untuned)")}
EXT_PHRASE_PLAIN = {"mulan_bibtex": r"control kept (tuned~N0; unresolved)", "instacart": r"twin kept (both capped at~5)"}
EXT_LINES_PLAIN = {"mulan_bibtex": 2, "instacart": 2}
EXT_WIDTH_PLAIN = "56pt"
# Revision of the plain layout (the author on draft 1: Table 2 is hard to read): one line per setting; three groups (default start,
# weighted prior, start-matched control), each MAP@7 | rare | kept; one-word cells; the extension's qualifiers in the legend.
SHORT_WORD = {"R1": "twin", "R4": "twin", "R2": "weight", "R3": "within", "R5": "unres."}
LABEL_ONE_LINE = {"santander_lgbm": "Santander LGBM", "santander_xgb": "Santander XGB", "mulan_corel5k": "corel5k", "mulan_bibtex": "bibtex",
                  "mulan_corel16k": "corel16k", "mulan_enron": "enron", "mulan_bookmarks": "bookmarks", "instacart": "Instacart cell"}
EXT_SHORT = {"mulan_bibtex": "control kept", "instacart": "twin kept"}
GROUP_AFTER = ("santander_xgb", "mulan_bookmarks")  # a little space after the Santander pair and after the MULAN benchmarks
# The B9 body's clauses the plain table's words restate (check (6) in plain mode).
PLAIN_CLAUSES: tuple[str, ...] = (
    r"the draws are unresolved, so the rule keeps the control by default",
    r"on the two complementary halves of the training set the weight was ahead of the tuned control on $\mapseven$ beyond the margin",
    r"the weight stayed within the margin of the twin in every draw on both utilities, so the rule keeps the twin",
)
PLAIN_B60_CLAUSE = r"On bibtex this holds at its tuned cap and trees only; at 60 trees the draws are unresolved."

# ---- the category table, parsed for check (1) -----------------------------------------------------------------------

GLYPH_CODE = [(r"\diamond\!\downarrow", "R5+"), (r"\diamond\!\uparrow", "R5-"), (r"\blacktriangledown", "R1"), (r"\triangledown", "R4"),
              (r"\blacktriangle", "R2"), (r"\approx", "R3"), (r"\diamond", "R5")]  # longest first
OLD_ROW = {v: k for k, v in fd.NUMERIC_LABEL.items()} | {"corel5k": "mulan_corel5k", "bibtex": "mulan_bibtex", "corel16k": "mulan_corel16k",
                                                          "enron": "mulan_enron", "bookmarks": "mulan_bookmarks", "Instacart": "instacart"}


def glyph_codes(cell: str) -> list[str]:
    out, i = [], 0
    while i < len(cell):
        for g, code in GLYPH_CODE:
            if cell.startswith(g, i) and not cell[i + len(g):i + len(g) + 1].isalpha():
                out.append(code)
                i += len(g)
                break
        else:
            i += 1
    return out


def read_old_table(path: Path) -> dict:
    """{(setting, comparison): {"map": code, "rare": code}}, {(setting, start): kept} and {(setting, start): B60 codes} from
    tab_factorial_table2_body.tex (columns: setting, MAP@7 N W W0, rare N W W0, B60 W W0, W0 vs N0 B60 B*, kept, sqrt kept;
    Instacart's W0 vs N0 sub-row)."""
    cats: dict[tuple[str, str], dict[str, str]] = {}
    kept: dict[tuple[str, str], str] = {}
    b60: dict[tuple[str, str], list[str]] = {}
    rows = [ln[: -len(r" \\")].split(" & ") for ln in path.read_text(encoding="utf-8").splitlines() if ln.endswith(r" \\") and not ln.startswith(" &")]
    last = None
    for r in rows:
        label = r[0].strip()
        if label == r"\quad W0 vs N0":
            cats[(last, "n0")] = {"map": glyph_codes(r[3])[0], "rare": glyph_codes(r[6])[0]}
            continue
        key = OLD_ROW[label]
        last = key
        for a, col_map, col_rare in (("w", 2, 5), ("w0", 3, 6)):
            cats[(key, a)] = {"map": glyph_codes(r[col_map])[0], "rare": glyph_codes(r[col_rare])[0]}
        for a, col in (("w", 7), ("w0", 8)):
            b60[(key, a)] = glyph_codes(r[col])
        n0 = glyph_codes(r[10])
        if n0:
            cats[(key, "n0")] = {"map": n0[0], "rare": n0[1]}
        k = re.sub(r"\\textbf\{([^}]*)\}", r"\1", r[11]).split("/")
        kept[(key, "w")], kept[(key, "w0")] = k[0], k[1]
    return {"categories": cats, "kept": kept, "b60": b60}


def read_macros(path: Path, prefix: str) -> dict[str, str]:
    return dict(re.findall(r"\\newcommand\{\\(" + prefix + r"[A-Za-z]+)\}\{(.*)\}", path.read_text(encoding="utf-8")))


# ---- formatting -------------------------------------------------------------------------------------------------------


def drop_zero(s: str) -> str:
    return re.sub(r"^([+-]?)0\.", r"\1.", s)


def median_str(x: float, m: str) -> str:
    return drop_zero(fd.signed(x, DECIMALS[m]))


def base(code: str) -> str:
    return "R5" if code.startswith("R5") else code


def keep_rule(cm: str, cr: str) -> str:
    """C49 on two codes: the weight is kept if it is R2 on one utility and R2 or R3 on the other; otherwise the twin."""
    cm, cr = base(cm), base(cr)
    return "kept" if (cm == "R2" and cr in ("R2", "R3")) or (cr == "R2" and cm in ("R2", "R3")) else "twin"


# ---- the factorial's cells --------------------------------------------------------------------------------------------


def collect_all(in_dir: Path) -> tuple[dict, dict, dict]:
    """The cells of every comparison, the keep verdicts and the inputs (file, SHA-256), through make_factorial_display's loaders."""
    results, inputs = fd.load_results(in_dir, {}, False)
    v6, v6_inputs = fd.load_v6(in_dir, {})
    v8, v8_inputs = fd.load_v8(in_dir, {}, False, False)
    inputs.update(v6_inputs)
    inputs.update(v8_inputs)
    cells = fd.collect(results, fd.BOOKMARKS.key in results)
    lay = fd.layout_of_cells(cells)
    cells.update(fd.collect_v6(v6))
    fd.check_v8_w0_cells(results, list(v8))
    cells.update(fd.collect_v8(v8))
    kept = fd.keep_verdicts(cells, lay)
    return cells, kept, inputs


def cell_of(cells: dict, key: str, comp: str, m: str):
    if comp == "n0":
        if key == fd.INSTACART.key:
            return cells.get(fd.N0_KEY, {}).get(("w0", fd.FIXED, fd.PRIMARY, m)), False
        c = fd.v8_cell(cells, key, "bstar", m)
        return c, (c is not None and fd.v8_moved(key, "bstar"))
    budget = fd.FIXED if key == fd.INSTACART.key else "Bstar"
    return cells[key].get((comp, budget, fd.PRIMARY, m)), False


def macro_stem(key: str, comp: str) -> str | None:
    tag = {s.key: s.tag for s in (*fd.SETTINGS, fd.BOOKMARKS, fd.INSTACART)}[key]
    if comp == "n0":
        if key == fd.INSTACART.key:
            return None  # PREREG_v6 (b) prints as the sentences \nFxIcNzero, \nFxIcNzeroRare; no median or category macro
        return f"{tag}{fd.PLAN_STEM[fd.SAME_START_PLAN[key]]}NzeroBstar"
    budget = "Fixed" if key == fd.INSTACART.key else "Bstar"
    return f"{tag}{fd.ARM_TAG[comp]}{budget}Own"


def comparison(cells: dict, key: str, comp: str, macros: dict[str, str], old: dict, log: list[dict]) -> dict | None:
    """One comparison's two categories (words), MAP@7 median and checks (1), (3); None where it does not exist."""
    cm, moved = cell_of(cells, key, comp, "map")
    if cm is None:
        log.append({"setting": key, "comparison": comp, "exists": False, "reason": "no twin started at the weighted prior (no plan registers one)"})
        return None
    out: dict = {"moved": moved, "metrics": {}}
    stem = macro_stem(key, comp)
    for m in METRICS:
        c, _ = cell_of(cells, key, comp, m)
        code = c.code
        if code not in VERDICT:
            raise SystemExit(f"refused: {key} {comp} {m}: category {c.category!r} has no word")
        if c.n != fd.REGISTERED_DRAWS:
            raise SystemExit(f"refused: {key} {comp} {m}: {c.n} draws, the table prints five-draw cells only")
        pts = list(c.points)
        if (min(pts), statistics.median(pts), max(pts)) != (c.min, c.median, c.max):  # (3)
            raise SystemExit(f"refused: {key} {comp} {m}: the summary's min/median/max differ from the per-draw points")
        word = fd.wording(c)
        printed = VERDICT[code] + (STAR if code in STARRED else "")
        chk: dict = {"setting": key, "comparison": comp, "metric": m, "category": code, "wording": word, "word": printed}
        med = median_str(c.median, m)
        mt = fd.METRIC_TAG[m]
        if stem is not None:
            cname = f"nFx{stem}{mt}Category"
            if macros.get(cname) != code:  # (1) against the macro
                raise SystemExit(f"refused: {key} {comp} {m}: category {code} but \\{cname} is {macros.get(cname)!r}")
            chk["category_macro"] = {cname: macros[cname]}
            mname = f"nFx{stem}{mt}Median"
            want = macros.get(mname)
            if want is None or drop_zero(want) != med:  # (3) the median against its macro
                raise SystemExit(f"refused: {key} {comp} {m}: median {med} but \\{mname} is {want!r}")
            chk["median_macro"] = {mname: want}
        else:
            chk["category_macro"] = "none (Instacart's W0 vs N0 prints as the sentences \\nFxIcNzero, \\nFxIcNzeroRare)"
            chk["median_macro"] = "none; the median of the per-draw points checked"
            if fd.signed(statistics.median(pts), DECIMALS[m]) != fd.signed(c.median, DECIMALS[m]):
                raise SystemExit(f"refused: {key} {comp} {m}: median mismatch")
        old_code = old["categories"].get((key, comp), {}).get(m)  # (1) against the category table's mark
        if old_code != word:
            raise SystemExit(f"refused: {key} {comp} {m}: wording {word} but the category table prints the mark of {old_code}")
        chk["category_table_mark"] = old_code
        log.append(chk)
        out["metrics"][m] = {"category": code, "wording": word, "word": printed, "median": med, "median_value": c.median,
                             "min": c.min, "max": c.max, "points": pts}
    return out


# ---- the extension (PREREG_v11-v13) -----------------------------------------------------------------------------------


def read_xc_table(path: Path) -> dict[str, str]:
    """{setting label: the row's text} of tab_crossed_supp.tex (Supp. Table S-Z's body)."""
    rows = {}
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.endswith(r" \\") and " & " in ln and not ln.startswith("Setting"):
            rows[ln.split(" & ")[0].strip()] = ln
    return rows


def read_halves(path: Path) -> dict[str, list[float]]:
    """{contrast: [MAP@7 half 0, half 1]} of a halves table (weighted-role arm minus twin)."""
    out = {}
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.endswith(r" \\") and " & " in ln and not ln.startswith("contrast"):
            parts = ln[: -len(r" \\")].split(" & ")
            out[parts[0].strip()] = [float(p.split()[0]) for p in parts[1:3]]
    return out


def extension(in_dir: Path, figures: Path, kept: dict, log: list[dict]) -> tuple[dict, dict]:
    """{setting: column-(4) entry} and the extension's record; check (4)."""
    xdir = in_dir / "crossed"
    blocks = {k: xd.setting_block(xdir, k) for k, _, _ in xd.SETTINGS}
    ic = xd.instacart_block(xdir)
    xm = read_macros(figures / XC_MACROS, "nXc")
    s_z = read_xc_table(figures / XC_TABLE)
    labels = {k: lab for k, lab, _ in xd.SETTINGS}
    rec: dict = {"settings": {}, "instacart": {}}
    for k, lab, tag in xd.SETTINGS:
        b = blocks[k]
        if not b["complete"]:
            raise SystemExit(f"refused: the extension is incomplete on {k}")
        cm, cr = b["w0_vs_n0"]["Bstar"]["map"]["code"], b["w0_vs_n0"]["Bstar"]["rare"]["code"]
        if xm.get(f"nXc{tag}Keep") != b["keep_vs_n0"] or xm.get(f"nXc{tag}WzeroNzeroBstarMap") != cm or xm.get(f"nXc{tag}WzeroNzeroBstarRare") != cr:
            raise SystemExit(f"refused: {k}: the extension's block ({cm}, {cr}, {b['keep_vs_n0']}) differs from crossed_numbers.tex")
        if keep_rule(cm, cr) != b["keep_vs_n0"]:
            raise SystemExit(f"refused: {k}: the keep rule on ({cm}, {cr}) is not the block's {b['keep_vs_n0']}")
        row = s_z.get(labels[k], "")
        if not re.search(rf"& {re.escape(cm)} \([^)]*\); {re.escape(cr)} \([^)]*\) & {b['keep_vs_n0']} &", row):
            raise SystemExit(f"refused: {k}: Supp. Table S-Z's row does not print {cm}; {cr} and {b['keep_vs_n0']} at B*: {row!r}")
        if b["keep_vs_n0"] != "twin":
            raise SystemExit(f"refused: {k}: the extension keeps {b['keep_vs_n0']}; the column's words assume the twin everywhere")
        rec["settings"][k] = {"w0_vs_tuned_n0_bstar": {"map": cm, "rare": cr}, "keep": b["keep_vs_n0"], "n0_selection": b["n0_selection"]}
        log.append({"setting": k, "extension": "PREREG_v11-v13 W0 vs tuned N0 at B*", "codes": [cm, cr], "keep": b["keep_vs_n0"],
                    "crossed_macros": {f"nXc{tag}Keep": xm[f"nXc{tag}Keep"], f"nXc{tag}WzeroNzeroBstarMap": cm, f"nXc{tag}WzeroNzeroBstarRare": cr},
                    "table_SZ_row": row})
    im, ir = ic["w0_vs_n"]["map"]["code"], ic["w0_vs_n"]["rare"]["code"]
    if not ic["complete"] or (xm.get("nXcIcKeep"), xm.get("nXcIcMap"), xm.get("nXcIcRare")) != (ic["keep"], im, ir) or keep_rule(im, ir) != ic["keep"]:
        raise SystemExit(f"refused: Instacart's capped cell ({im}, {ir}, {ic['keep']}) differs from crossed_numbers.tex or the rule")
    row = next((v for lab, v in s_z.items() if lab.startswith("Instacart")), "")
    if f"W0 vs N: {im}; {ir}" not in row or f"& {ic['keep']} &" not in row:
        raise SystemExit(f"refused: Supp. Table S-Z's Instacart row does not print {im}; {ir} and {ic['keep']}: {row!r}")
    rec["instacart"] = {"w0_vs_n_capped_c5": {"map": im, "rare": ir}, "keep": ic["keep"]}
    log.append({"setting": "instacart", "extension": "PREREG_v11 (b) W0 vs N both capped at 5, 60 trees", "codes": [im, ir], "keep": ic["keep"],
                "crossed_macros": {"nXcIcKeep": xm["nXcIcKeep"], "nXcIcMap": xm["nXcIcMap"], "nXcIcRare": xm["nXcIcRare"]}, "table_SZ_row": row})
    # the phrases' facts: bibtex unresolved at B* (both utilities R5-family: the rule's default keeps the twin), Instacart R3/R3
    bb = rec["settings"]["mulan_bibtex"]["w0_vs_tuned_n0_bstar"]
    if (base(bb["map"]), base(bb["rare"])) != ("R5", "R5") or (im, ir) != ("R3", "R3"):
        raise SystemExit(f"refused: the extension phrases assume bibtex R5/R5 and Instacart R3/R3, got {bb} and {(im, ir)}")
    halves = read_halves(figures / HALVES_BIBTEX)["W0 - N0 (B*)"]  # weighted-role arm minus twin: positive = W0 ahead
    if not all(h > MARGIN["map"] for h in halves):
        raise SystemExit(f"refused: bibtex's halves do not both put W0 ahead of the tuned N0 beyond the MAP@7 margin: {halves}")
    rec["bibtex_halves_w0_minus_tuned_n0_bstar_map"] = halves
    # the column: the weighted-prior keeps the registered rule made (and only those) get the extension's status
    col: dict[str, dict] = {}
    for k in ROW_SETTINGS:
        reg_keep = kept[k]["w0"]
        if reg_keep == "kept":
            ext_keep = ic["keep"] if k == fd.INSTACART.key else rec["settings"][k]["keep"]
            if ext_keep != "twin" or k not in EXT_QUALIFIER or k not in EXT_PHRASE:
                raise SystemExit(f"refused: {k}: a weighted-prior keep without its extension words")
            phrase = EXT_PHRASE[k]
            if not (phrase.startswith("twin kept") and EXT_QUALIFIER[k].replace(" ", "~") in phrase.replace(" ", "~")):
                raise SystemExit(f"refused: {k}: the phrase {phrase!r} lacks 'twin kept' or {EXT_QUALIFIER[k]!r}")
            if k == "mulan_bibtex" and not ("unresolved" in phrase and "default" not in phrase):
                raise SystemExit("refused: bibtex's phrase must print the extension's category word (unresolved) and no 'default' (read as a start)")
            col[k] = {"phrase": phrase, "phrase_lines": EXT_LINES[k], "registered_keep": "W0", "extension_keep": "twin"}
        else:
            if k in EXT_QUALIFIER or k in EXT_PHRASE:
                raise SystemExit(f"refused: {k}: extension words for a setting whose registered rule kept the twin")
            col[k] = {"phrase": None, "phrase_lines": 1, "registered_keep": "N",
                      "extension_keep": rec["settings"][k]["keep"] if k in rec["settings"] else "n/a (Instacart: its weighted prior keep is W0)"}
    return col, rec


def b60_scope(cells: dict, kept: dict, old: dict, log: list[dict]) -> dict:
    """Check (5): the weighted-prior keeps are B* keeps; on bibtex W0 against its own-tuned twin at 60 trees is unresolved (R5
    family) on both utilities, as the category table's B60 column prints (Supp. Table S-AB) and BODY_B60_CLAUSE says."""
    out = {}
    for k in ROW_SETTINGS:
        if kept[k]["w0"] != "kept" or k == fd.INSTACART.key:  # Instacart's registered cell is its fixed 60-tree cell: no B60 / B* pair
            continue
        codes = []
        for m in METRICS:
            c = cells[k].get(("w0", "B60", fd.PRIMARY, m))
            if c is None or c.n != fd.REGISTERED_DRAWS:
                raise SystemExit(f"refused: {k}: W0's B60 cell is missing or not five draws on {m}")
            codes.append(c.code)
        if [base(x) for x in codes] != ["R5", "R5"]:
            raise SystemExit(f"refused: {k}: the body says W0 is unresolved at 60 trees, the categories are {codes}")
        if [base(x) for x in old["b60"][(k, "w0")]] != ["R5", "R5"]:
            raise SystemExit(f"refused: {k}: the category table's B60 marks are {old['b60'][(k, 'w0')]}, not R5 / R5")
        out[k] = {"w0_vs_own_twin_b60": codes, "category_table_b60_marks": old["b60"][(k, "w0")], "body_clause": BODY_B60_CLAUSE}
        log.append({"setting": k, "check": "weighted-prior keep at B* only", "w0_b60_codes": codes})
    if set(out) != {"mulan_bibtex"}:
        raise SystemExit(f"refused: the B60 clause names bibtex only, the tuned weighted-prior keeps are {sorted(out)}")
    return out


def check_main_tex(main_tex: Path, plain: bool = False) -> str:
    """Check (6): the main text prints the clauses the table's words restate (skipped where the LaTeX source is not shipped, and
    for the layout whose table main.tex does not input: since deviation C124 it inputs the plain table, not the ladder)."""
    if not main_tex.is_file():
        return "skipped: no main.tex (the anonymous mirror ships no LaTeX source)"
    six = main_tex.read_text(encoding="utf-8")
    table = TABLE_PLAIN if plain else TABLE
    if r"\input{../shared/figures/" + table + "}" not in re.sub(r"(?<!\\)%[^\n]*", "", six):
        return f"skipped: main.tex does not input {table}"
    clauses = (*PLAIN_CLAUSES, PLAIN_B60_CLAUSE) if plain else (*SECTION6_CLAUSES, BODY_B60_CLAUSE)
    missing = [c for c in clauses if six.count(c) != 1]
    if missing:
        raise SystemExit(f"refused: the main text lacks (or repeats): {missing}")
    return "ok"


# ---- rows -------------------------------------------------------------------------------------------------------------


def build_rows(cells: dict, kept: dict, macros: dict[str, str], old: dict, ext: dict, log: list[dict]) -> list[dict]:
    rows = []
    for key in ROW_SETTINGS:
        row: dict = {"setting": key, "label": LABEL_LINES[key], "comparisons": {}, "kept": {}}
        for comp in ("w", "w0", "n0"):
            row["comparisons"][comp] = comparison(cells, key, comp, macros, old, log)
        for a in ("w", "w0"):  # (2) the kept arm
            verdict = kept[key][a]
            mets = row["comparisons"][a]["metrics"]
            if keep_rule(mets["map"]["category"], mets["rare"]["category"]) != verdict:
                raise SystemExit(f"refused: {key} {a}: keep_verdicts() says {verdict}, the rule on the printed categories differs")
            arm = {"twin": "N", "kept": fd.KEEP_ARM_MARK[a]}[verdict]
            if old["kept"].get((key, a)) != arm:
                raise SystemExit(f"refused: {key} {a}: kept {arm} but the category table's kept column prints {old['kept'].get((key, a))!r}")
            row["kept"][a] = arm
            log.append({"setting": key, "comparison": a, "kept": arm, "category_table_kept": old["kept"][(key, a)]})
        flag, source = REGISTRATION[key]
        row["registered"] = {"flag": flag, "printed": REG_WORDS[flag], "spelled": REG_SPELLED[flag], "source": source,
                             "control": CONTROL_REGISTRATION.get(key, "no control (no same-start twin)")}
        row["extension"] = ext[key]
        rows.append(row)
    seen = {(r["setting"], c) for r in rows for c, v in r["comparisons"].items() if v is not None}
    if set(old["categories"]) != seen:
        raise SystemExit(f"refused: the category table prints cells {sorted(set(old['categories']) - seen)} that this table lacks, or the reverse {sorted(seen - set(old['categories']))}")
    return rows


def bold(s: str, on: bool) -> str:
    return r"\textbf{" + s + "}" if on else s


def lower(s: str, m: str) -> str:
    """The rare-tercile line in italics (the MAP@7 line upright): the caption names the two."""
    return r"\textit{" + s + "}" if m == "rare" else s


def para(width: str, text: str) -> str:
    """One top-aligned paragraph of fixed width that runs over the row's lines; \\smash keeps the row's line pitch."""
    return r"\smash{\parbox[t]{" + width + r"}{\raggedright " + text + "}}"


def row_lines(r: dict, medians: bool, width: str, reg_width: str) -> list[str]:
    """The row's text lines: setting | W vs N | W0 vs N | W0 vs N0 | after the extensions | registered. Two lines (MAP@7, rare);
    more, empty but for column (4), where the extension's phrase takes more lines (bibtex)."""
    lines = []
    ext = r["extension"]
    n_lines = max(len(METRICS), ext["phrase_lines"])
    for i in range(n_lines):
        m = METRICS[i] if i < len(METRICS) else None
        cols = [r["label"][i] if m else ""]
        for comp in ("w", "w0"):
            if m is None:
                cols.append("")
                continue
            e = r["comparisons"][comp]["metrics"][m]
            word = lower(bold(e["word"], comp == "w0" and r["kept"]["w0"] == "W0"), m)
            if medians and m == "map":  # the macro's value without the leading zero, before the word
                word = r"$" + e["median"] + "$ " + word
            cols.append(word)
        n0 = r["comparisons"]["n0"]
        if m is None:
            cols.append("")
        elif n0 is None:
            cols.append(DASH if i == 0 else "")
        else:
            cols.append((C2_PREFIX if (n0["moved"] and i == 0) else "") + lower(n0["metrics"][m]["word"], m))
        if i == 0:  # one phrase, one paragraph across the row's lines
            cols.append(DASH if ext["phrase"] is None else para(width, ext["phrase"]))
        else:
            cols.append("")
        cols.append(r["registered"]["printed"] if i == 0 else "")
        lines.append(" & ".join(cols) + r" \\")
    return lines


def write_table(path: Path, rows: list[dict], size: str, gap: float, medians: bool, width: str, reg_width: str) -> None:
    L = [
        HEAD,
        "% One row per setting (Figure 1's order), two text lines: MAP@7 above, rare-tercile recall@7 below (columns 1-3). Words: the registered",
        "% category of twin minus weighted, both calibrated, over the five draws (R1 twin ahead*, R4 twin ahead; R2 weight ahead; R3 within",
        "% margin; R5 unresolved); before the upper word of columns 1-2 the MAP@7 median over the draws (factorial_numbers.tex, leading zero",
        "% dropped). W vs N, W0 vs N: each arm at its own B* selection against the own-tuned twin (Instacart: its fixed uncapped 60-tree cell);",
        "% bold: the weight the registered rule keeps. W0 vs N0: the untuned same-start twin (outside the rule), dagger: both at cap 2 with W0's trees.",
        "% After the extensions: PREREG_v11-v13 (planned after the results), one phrase set as one paragraph across the row's lines (bibtex's row",
        "% has extra lines for it). Status (W, W0): when W and W0 against N were registered, as a letter (A, B, C). Sources: tab_verdict_ladder_body.json.",
        r"% A tabular* of the text width: the column gaps take the space the words leave (\tabcolsep 0, \extracolsep{\fill}).",
        r"\begingroup" + size + r"\setlength{\tabcolsep}{0pt}%",
        r"\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}lllllr@{}}",  # the status letter flush right (it touched the phrase)
        r"\toprule",
        r"setting & default start & weighted prior & same start & after the & plan \\",
        r" & W vs N & W0 vs N & W0 vs N0 & extensions & known \\",
        r"\midrule",
    ]
    for i, r in enumerate(rows):
        if i > 0:
            L.append(r"\addlinespace[" + f"{gap:g}pt" + "]")
        L += row_lines(r, medians, width, reg_width)
    L += [r"\bottomrule", r"\end{tabular*}%", r"\endgroup%"]  # no space token after the table: it is exactly the text width
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


def row_lines_plain(r: dict, width: str) -> list[str]:
    """The plain layout's lines: setting | utility | W vs N | W0 vs N | W0 vs N0 | after the results (no star, no dagger)."""
    lines = []
    ext = r["extension"]
    phrase = None if ext["phrase"] is None else EXT_PHRASE_PLAIN[r["setting"]]
    n_lines = max(len(METRICS), EXT_LINES_PLAIN.get(r["setting"], 1) if phrase else 1)
    for i in range(n_lines):
        m = METRICS[i] if i < len(METRICS) else None
        cols = [LABEL_LINES_PLAIN[r["setting"]][i] if m else "", UTILITY_WORDS[m] if m else ""]
        for comp in ("w", "w0"):
            if m is None:
                cols.append("")
                continue
            e = r["comparisons"][comp]["metrics"][m]
            word = bold(VERDICT[e["category"]], comp == "w0" and r["kept"]["w0"] == "W0")
            if m == "map":
                word = r"$" + e["median"] + "$ " + word
            cols.append(word)
        n0 = r["comparisons"]["n0"]
        if m is None:
            cols.append("")
        elif n0 is None:
            cols.append(DASH if i == 0 else "")
        else:  # against the start-matched control the unweighted model is the control, not the twin
            cols.append(VERDICT[n0["metrics"][m]["category"]].replace("twin ahead", "control ahead"))
        cols.append((DASH if phrase is None else para(width, phrase)) if i == 0 else "")
        lines.append(" & ".join(cols) + r" \\")
    return lines


def row_line_one(r: dict) -> str:
    """One line per setting: setting | W vs N: MAP@7 (median, word) rare kept | W0 vs N: likewise | W0 vs N0: MAP@7 rare | after."""
    cols = [LABEL_ONE_LINE[r["setting"]]]
    if r["kept"]["w"] != "N":  # the default-start group has no kept column: the caption says the twin is kept in every setting
        raise SystemExit(f"refused: {r['setting']}: the default-start keep is {r['kept']['w']}, the caption says the twin everywhere")
    for comp in ("w", "w0"):
        mets = r["comparisons"][comp]["metrics"]
        cols.append(r"$" + mets["map"]["median"] + "$ " + SHORT_WORD[mets["map"]["category"]])
        cols.append(SHORT_WORD[mets["rare"]["category"]])
        if comp == "w0":
            cols.append(r"\textbf{weight}" if r["kept"]["w0"] == "W0" else "twin")
    n0 = r["comparisons"]["n0"]
    cols.append(DASH if n0 is None else " / ".join(SHORT_WORD[n0["metrics"][m]["category"]].replace("twin", "control") for m in METRICS))
    # the extensions planned after the results (bibtex: the tuned control kept; Instacart: the twin kept, both capped) print in the
    # caption, not as a column (the column did not fit beside one-line rows at 7 pt)
    return " & ".join(cols) + r" \\"


def write_table_one_line(path: Path, rows: list[dict], size: str) -> None:
    L = [
        "% AUTO-GENERATED by scripts/make_verdict_ladder_table.py --layout plain -- do not edit. Candidate B9: the verdict table, one line per setting.",
        "% Same categories, MAP@7 medians and keeps as tab_verdict_ladder_body.tex; words: twin (R1, R4), weight (R2), within (R3), unres. (R5);",
        "% against the start-matched control the unweighted model's lead prints as 'control'; kept: the arm the registered rule keeps.",
        r"\begingroup" + size + r"\setlength{\tabcolsep}{0pt}\renewcommand{\arraystretch}{1.15}%",
        r"\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}lllllll@{}}",
        r"\toprule",
        r" & \multicolumn{2}{c}{default start (W vs N)} & \multicolumn{3}{c}{weighted prior (W0 vs N)} & control (W0 vs N0) \\",
        r"\cmidrule(lr){2-3}\cmidrule(lr){4-6}\cmidrule(l){7-7}",
        r"setting & $\mathrm{MAP}@7$ & rare & $\mathrm{MAP}@7$ & rare & kept & $\mathrm{MAP}@7$ / rare \\",
        r"\midrule",
    ]
    for r in rows:
        L.append(row_line_one(r))
        if r["setting"] in GROUP_AFTER:
            L.append(r"\addlinespace[3pt]")
    L += [r"\bottomrule", r"\end{tabular*}%", r"\endgroup%"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


UTIL_WORD = {"map": r"$\mathrm{MAP}@7$", "rare": "rare"}


def ahead_on(cm: str, cr: str, kept_side: str) -> str:
    """The utilities on which the kept side ('unweighted': the twin or the control; 'weighted') leads: R1/R4 an unweighted lead,
    R2 a weighted lead, R3 and R5 no lead. Refused when the side not kept leads on a utility (the caption says it leads on none)."""
    side = {m: ("unweighted" if base(c) in ("R1", "R4") else "weighted" if base(c) == "R2" else None) for m, c in (("map", cm), ("rare", cr))}
    if any(s not in (None, kept_side) for s in side.values()):
        raise SystemExit(f"refused: the model not kept leads on a utility ({cm}, {cr}, kept {kept_side})")
    led = [m for m in METRICS if side[m] == kept_side]
    return "both" if len(led) == 2 else UTIL_WORD[led[0]] if led else "neither"


RS_STEMS = {"mulan_corel5k": "CorelFive", "mulan_bibtex": "Bibtex", "mulan_corel16k": "CorelSixteen", "mulan_enron": "Enron"}


def replicate_keeps(rs: dict[str, str], setting: str) -> str | None:
    """Z14 (PREREG_v16): the arms kept over the re-partitioned replicates, "W-kept; W0-kept" in Table 2's words, or None."""
    stem = RS_STEMS.get(setting)
    if stem is None or f"nRsKeep{stem}WN" not in rs:
        return None
    words = {"twin": "twin", "weight": r"\textbf{weight}"}
    return words[rs[f"nRsKeep{stem}WN"]] + "; " + words[rs[f"nRsKeep{stem}WzN"]]


def row_line_decision(r: dict) -> str:
    """Decision table (float review table2.md): setting | per start: kept, ahead on, MAP@7 median | control: ahead on;
    replicates: the arms kept over the re-partitioned replicates (Z14)."""
    cols = [LABEL_ONE_LINE[r["setting"]]]
    for comp in ("w", "w0"):
        mets = r["comparisons"][comp]["metrics"]
        weighted = r["kept"][comp] != "N"
        if weighted and comp != "w0":
            raise SystemExit(f"refused: {r['setting']}: a default-start keep of the weight")
        cols.append(r"\textbf{weight}" if weighted else "twin")
        cols.append(ahead_on(mets["map"]["category"], mets["rare"]["category"], "weighted" if weighted else "unweighted"))
        cols.append(r"$" + mets["map"]["median"] + "$")
    n0 = r["comparisons"]["n0"]
    cols.append(DASH if n0 is None else ahead_on(n0["metrics"]["map"]["category"], n0["metrics"]["rare"]["category"], "unweighted"))
    cols.append(r.get("replicates") or DASH)
    return " & ".join(cols) + r" \\"


def write_table_decision(path: Path, rows: list[dict], size: str, revisits: list[tuple[str, str, str, str]]) -> None:
    L = [
        "% AUTO-GENERATED by scripts/make_verdict_ladder_table.py --layout plain -- do not edit. Candidate B9: the verdict table as a decision table.",
        "% Per start: the arm the registered rule keeps, the utilities on which it (or the control) leads (R1/R4 unweighted, R2 weighted; R3/R5 no",
        "% lead), the MAP@7 median of twin minus weighted; the arms kept over PREREG_v16's re-partitioned replicates (resplit_numbers.tex;",
        "% the four benchmarks; Z14); then the two weighted-prior keeps as revisited after the results (crossed/ files).",
        r"\begingroup" + size + r"\setlength{\tabcolsep}{0pt}\renewcommand{\arraystretch}{1.1}%",
        r"\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}lllllllll@{}}",
        r"\toprule",
        r" & \multicolumn{3}{c}{default start (W vs N)} & \multicolumn{3}{c}{weighted prior (W0 vs N)} & control (N0) & replicates \\",
        r"\cmidrule(lr){2-4}\cmidrule(lr){5-7}\cmidrule(lr){8-8}\cmidrule(l){9-9}",
        r"setting & kept & ahead on & $\mathrm{MAP}@7$ & kept & ahead on & $\mathrm{MAP}@7$ & ahead on & W; W0 \\",
        r"\midrule",
    ]
    for r in rows:
        L.append(row_line_decision(r))
        if r["setting"] in GROUP_AFTER:
            L.append(r"\addlinespace[3pt]")
    L += [r"\midrule", r"\multicolumn{9}{@{}l}{\emph{After the results} (\cref{sec:keeps}): the two keeps of the weight revisited} \\"]
    for label, kept, ahead, med in revisits:
        L.append(r"\multicolumn{4}{@{}l}{\quad " + label + "} & " + kept + " & " + ahead + " & $" + med + r"$ & & \\")
    L += [r"\bottomrule", r"\end{tabular*}%", r"\endgroup%"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


def write_table_plain(path: Path, rows: list[dict], size: str, gap: float, width: str) -> None:
    L = [
        "% AUTO-GENERATED by scripts/make_verdict_ladder_table.py --layout plain -- do not edit. Candidate B9: the verdict table with fewer symbols.",
        "% Same rows, categories, MAP@7 medians and keeps as tab_verdict_ladder_body.tex; a utility column; R1 and R4 both print 'twin ahead'",
        "% (Supp. Table S-AB keeps the marks); the cells compared at cap 2 print as \\nVtCapTwoSettings (tab_verdict_plain_macros.tex).",
        r"\begingroup" + size + r"\setlength{\tabcolsep}{0pt}%",
        r"\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}llllll@{}}",
        r"\toprule",
        r" & & \multicolumn{2}{c}{weight vs twin (decides)} & weight vs & after the \\",
        r"\cmidrule(lr){3-4}",
        r"setting & utility & default start & weighted prior & control & results \\",
        r" & & (W vs N) & (W0 vs N) & (W0 vs N0) & \\",
        r"\midrule",
    ]
    for i, r in enumerate(rows):
        if i > 0:
            L.append(r"\addlinespace[" + f"{gap:g}pt" + "]")
        L += row_lines_plain(r, width)
    L += [r"\bottomrule", r"\end{tabular*}%", r"\endgroup%"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


def words_list(names: list[str]) -> str:
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--layout", choices=("ladder", "plain"), default="ladder", help="plain: candidate B9's table (tab_verdict_plain_body.tex)")
    ap.add_argument("--in", dest="in_dir", type=Path, default=ROOT / "artifacts" / "results" / "factorial")
    ap.add_argument("--out", type=Path, default=FIGURES)
    ap.add_argument("--figures", type=Path, default=FIGURES, help="where factorial_numbers.tex, crossed_numbers.tex and the S-Z / S-Y bodies are read")
    ap.add_argument("--main-tex", type=Path, default=MAIN_TEX)
    ap.add_argument("--size", default=r"\fontsize{7}{8}\selectfont",
                    help="7 pt, ecrm0700 at its design size: at a true 7.5 pt the table does not fit the width (and without fix-cm LaTeX "
                         "substitutes 7 pt for 7.5 pt anyway); the B7.9z ledger has the trials")
    ap.add_argument("--gap", type=float, default=1.5, help="\\addlinespace between settings (pt)")
    ap.add_argument("--no-medians", dest="medians", action="store_false", help="omit the MAP@7 medians of columns 1-2 (width trials only)")
    ap.add_argument("--phrase-width", default=EXT_WIDTH, help="width of column (4)'s phrase paragraph")
    ap.add_argument("--reg-width", default=REG_WIDTH, help="width of column (5)'s paragraph")
    ap.add_argument("--bibtex-phrase", default=None, help="bibtex's column-(4) phrase (width trials only)")
    ap.add_argument("--bibtex-lines", type=int, default=None, help="its line count at --phrase-width (width trials only)")
    a = ap.parse_args(argv)
    if a.bibtex_phrase:
        EXT_PHRASE["mulan_bibtex"] = a.bibtex_phrase
    if a.bibtex_lines:
        EXT_LINES["mulan_bibtex"] = a.bibtex_lines
    cells, kept, inputs = collect_all(a.in_dir)
    macros = read_macros(a.figures / MACROS, "nFx")
    old = read_old_table(a.figures / OLD_TABLE)
    log: list[dict] = []
    ext, ext_rec = extension(a.in_dir, a.figures, kept, log)
    b60 = b60_scope(cells, kept, old, log)
    plain = a.layout == "plain"
    tex_check = check_main_tex(a.main_tex, plain)
    rows = build_rows(cells, kept, macros, old, ext, log)
    if plain:
        for k, ph in EXT_PHRASE_PLAIN.items():  # the phrases' facts, as check (4) does for the ladder's
            if ext[k]["phrase"] is None or ext[k]["extension_keep"] != "twin":
                raise SystemExit(f"refused: {k}: a plain phrase for a setting without a weighted-prior keep revisited")
        if not ("tuned~N0" in EXT_PHRASE_PLAIN["mulan_bibtex"] and "unresolved" in EXT_PHRASE_PLAIN["mulan_bibtex"]
                and "default" not in EXT_PHRASE_PLAIN["mulan_bibtex"] and "capped" in EXT_PHRASE_PLAIN["instacart"]):
            raise SystemExit("refused: the plain phrases must name the tuned N0 and 'unresolved' (bibtex) and the capping (Instacart)")
        moved = [LABEL_LINES[r["setting"]][0] for r in rows if r["comparisons"]["n0"] and r["comparisons"]["n0"]["moved"]]
        a.out.mkdir(parents=True, exist_ok=True)
        # the two revisits after the results (check (8): the printed medians equal their macros, string for string)
        xdir = a.in_dir / "crossed"
        bb, ic = xd.setting_block(xdir, "mulan_bibtex"), xd.instacart_block(xdir)
        kf, xm = read_macros(a.figures / "keep_facts_numbers.tex", "nKf"), read_macros(a.figures / XC_MACROS, "nXc")
        med_b, med_i = bb["w0_vs_n0"]["Bstar"]["map"]["median"], ic["w0_vs_n"]["map"]["median"]  # twin (or control) minus weighted
        if drop_zero(f"{med_b:+.4f}") != "+" + drop_zero(kf["nKfBibtexExtMedian"]) or f"{-med_i:+.3f}" != xm["nXcIcMapMedian"]:
            raise SystemExit(f"refused: the revisit medians ({med_b}, {med_i}) differ from \\nKfBibtexExtMedian / \\nXcIcMapMedian")
        if bb["keep_vs_n0"] != "twin" or ic["keep"] != "twin":
            raise SystemExit("refused: the revisit rows print the unweighted model kept")
        revisits = [("bibtex, against the tuned control", "control",
                     ahead_on(bb["w0_vs_n0"]["Bstar"]["map"]["code"], bb["w0_vs_n0"]["Bstar"]["rare"]["code"], "unweighted"), drop_zero(f"{med_b:+.4f}")),
                    (r"Instacart cell, both models capped at~\nIScapSelected", "twin",
                     ahead_on(ic["w0_vs_n"]["map"]["code"], ic["w0_vs_n"]["rare"]["code"], "unweighted"), drop_zero(f"{med_i:+.3f}"))]
        rs_path = a.figures / "resplit_numbers.tex"
        rs = read_macros(rs_path, "nRs") if rs_path.is_file() else {}
        for r in rows:
            r["replicates"] = replicate_keeps(rs, r["setting"])
        rs_path = a.figures / "resplit_numbers.tex"
        rs = read_macros(rs_path, "nRs") if rs_path.is_file() else {}
        for r in rows:
            r["replicates"] = replicate_keeps(rs, r["setting"])
        rs_path = a.figures / "resplit_numbers.tex"
        rs = read_macros(rs_path, "nRs") if rs_path.is_file() else {}
        for r in rows:
            r["replicates"] = replicate_keeps(rs, r["setting"])
        write_table_decision(a.out / TABLE_PLAIN, rows, r"\fontsize{8}{9.5}\selectfont", revisits)
        (a.out / MACROS_PLAIN).write_text(
            "% AUTO-GENERATED by scripts/make_verdict_ladder_table.py --layout plain -- do not edit.\n"
            "% The settings whose W0 vs N0 cell compares both arms at cap 2 with W0's trees (PREREG_v8 6 (a)), from the factorial's files.\n"
            r"\newcommand{\nVtCapTwoSettings}{" + words_list(moved) + "}\n"
            "% Z14: the caption's note on the replicates column (PREREG_v16's term, printed through a macro like \\nRsBodySentence).\n"
            r"\newcommand{\nVtReplicatesNote}{Replicates: the models kept over the re-partitioned replicates, W vs N and W0 vs N}" + "\n", encoding="utf-8", newline="\n")
        rec = {"script": "scripts/make_verdict_ladder_table.py --layout plain", "candidate": "B9", "inputs": inputs,
               "rows": [{"setting": r["setting"], "kept": r["kept"],
                         "categories": {c: ({m: e["category"] for m, e in v["metrics"].items()} if v else None) for c, v in r["comparisons"].items()},
                         "map_medians": {c: r["comparisons"][c]["metrics"]["map"]["median"] for c in ("w", "w0")},
                         "extension_phrase": EXT_PHRASE_PLAIN.get(r["setting"]) if r["extension"]["phrase"] else None,
                         "replicates": r["replicates"]} for r in rows],
               "cap_two_settings": moved, "main_tex_clauses": tex_check}
        (a.out / SIDECAR_PLAIN).write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(f"wrote {a.out / TABLE_PLAIN} and {MACROS_PLAIN}: {len(rows)} settings; cap-2 settings: {moved}; main.tex clauses: {tex_check}")
        return 0
    stars = [(r["setting"], c, m) for r in rows for c, v in r["comparisons"].items() if v for m, e in v["metrics"].items() if e["word"].endswith(STAR)]
    if sorted(stars) != sorted((r["setting"], c, m) for r in rows for c, v in r["comparisons"].items() if v
                               for m, e in v["metrics"].items() if e["category"] in STARRED):
        raise SystemExit("refused: the star is not printed exactly on the R1 words")
    a.out.mkdir(parents=True, exist_ok=True)
    write_table(a.out / TABLE, rows, a.size, a.gap, a.medians, a.phrase_width, a.reg_width)
    xdir = a.in_dir / "crossed"
    xinputs = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(xdir.glob("*.json"))}
    words = [c for c in log if "word" in c]
    rec = {
        "script": "scripts/make_verdict_ladder_table.py",
        "deviation": "C115",
        "inputs": inputs,
        "extension_inputs": xinputs,
        "checked_against": {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                            for p in (a.figures / MACROS, a.figures / OLD_TABLE, a.figures / XC_MACROS, a.figures / XC_TABLE, a.figures / HALVES_BIBTEX)},
        "section6_clauses_checked_where_main_tex_exists": [*SECTION6_CLAUSES, BODY_B60_CLAUSE],
        "layout": {"size": a.size, "tabular*": "text width, \\extracolsep{\\fill}, \\tabcolsep 0", "addlinespace_pt": a.gap, "medians_printed": a.medians,
                   "medians_printed_where": "MAP@7, upper line, columns 1-2 (W vs N, W0 vs N); none in column 3",
                   "star": f"{STAR!r} after the word of every R1 cell", "extension_phrase_width": a.phrase_width,
                   "extension_phrase_lines": EXT_LINES, "registered_width": a.reg_width},
        "verdict_words": VERDICT,
        "registered_words": REG_WORDS,
        "printed_medians": [{"setting": r["setting"], "comparison": c, "median": r["comparisons"][c]["metrics"]["map"]["median"]}
                            for r in rows for c in ("w", "w0")] if a.medians else [],
        "starred": [f"{s} {c} {m}" for s, c, m in stars],
        "rows": rows,
        "extension": ext_rec,
        "weighted_prior_keeps_at_bstar_only": b60,
        "checks": {
            "words_printed": len(words),
            "words_equal_category_macros": sum(1 for c in words if isinstance(c.get("category_macro"), dict)),
            "words_without_category_macro": [f"{c['setting']} {c['comparison']} {c['metric']}" for c in words if isinstance(c.get("category_macro"), str)],
            "words_equal_category_table_marks": sum(1 for c in words if "category_table_mark" in c),
            "map_medians_equal_macros": sum(1 for c in words if c["metric"] == "map" and isinstance(c.get("median_macro"), dict) and c["comparison"] != "n0"),
            "medians_equal_macros_all": sum(1 for c in words if isinstance(c.get("median_macro"), dict)),
            "kept_equal_category_table": sum(1 for c in log if "category_table_kept" in c),
            "stars_on_r1_words": len(stars),
            "no_comparison": [f"{c['setting']} {c['comparison']}" for c in log if c.get("exists") is False],
            "extension_settings_checked": len(ext_rec["settings"]) + 1,
            "log": log,
        },
    }
    (a.out / SIDECAR).write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    ch = rec["checks"]
    print(f"wrote {a.out / TABLE}: {len(rows)} settings, {ch['words_printed']} words (equal to category macros: {ch['words_equal_category_macros']}, "
          f"+ {len(ch['words_without_category_macro'])} without a macro; equal to the category table's marks: {ch['words_equal_category_table_marks']}); "
          f"medians equal to macros: {ch['medians_equal_macros_all']} (MAP@7 of columns 1-2: {ch['map_medians_equal_macros']}, printed: {a.medians}); "
          f"kept equal: {ch['kept_equal_category_table']}; stars on R1 words: {ch['stars_on_r1_words']}; "
          f"extension settings checked: {ch['extension_settings_checked']}; B60 scope: {sorted(b60)}; main.tex clauses: {tex_check}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
