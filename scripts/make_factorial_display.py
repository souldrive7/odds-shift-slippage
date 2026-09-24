#!/usr/bin/env python3
"""Results display of PREREG_v4_factorial (weight x start x budget), from the analysis JSONs only.

Written on 2026-09-24, before any real result of the factorial exists, and tested on synthetic analysis outputs only
(tests/test_factorial_display.py). It reads one code/factorial_analysis.py output per setting,
<in>/<setting>_factorial.json (or --file setting=path), for the settings of plan section 2:
santander_lgbm, santander_xgb, mulan_corel5k, mulan_bibtex, mulan_corel16k, mulan_enron (selection mode) and
instacart (fixed-cell mode: W0 against the twin, uncapped, 60 trees). A missing file is a missing setting: it is
drawn and written as "incomplete", never an error. Every category is re-derived from the per-draw points with the
registered capsel_draws.categorize and must equal the one in the file.

Writes into --out:
  fig_factorial_ecir.pdf/.png        MAP@7 (top) and rare-tercile recall@7 (bottom), one panel per (start, budget)
  fig_factorial_map_ecir.pdf/.png    the MAP@7 row alone
  fig_factorial_rare_ecir.pdf/.png   the rare-tercile recall@7 row alone
  tab_factorial_body.tex             rows setting x budget; per start the MAP@7 and rare-tercile recall@7 category
                                     with the median difference over the draws; the selected cap/trees of W, W0, N
  tab_factorial_categories_body.tex  one row per setting, the categories only (narrower, two thirds of the height)
  tab_factorial_secondary_body.tex   descriptive secondary metrics (min / median / max, sign agreement); no decision
  (the tables are complete tabulars in \\footnotesize / \\scriptsize, no caption; widths are tested in LNCS)
  factorial_numbers.tex              \\nFx... macros: numbers, categories and the sentences of plan section 6
  factorial_display.json             the inputs (SHA-256), every category and every assembled sentence

Sentences (plan section 6). The per-comparison sentences, the across-settings grouping ("in every setting" only if
all six settings share the category, otherwise each group of settings is named) and the fixed parts of the abstract
templates are the plan's words. Proposed as deviation C45 (awaiting the author's approval) and implemented here:
  - the predicates for the templates' slot ("the weighted arm {p}" / "it {p}"), which the plan does not write;
  - R5 split by the signs of its draws: mixed signs (or a draw at exactly 0) keep the registered "the direction
    depended on the draw"; every draw above zero, or every draw below zero, get their own sentence (an R5 whose draws
    share one sign has its median within the margin, so "the direction depended on the draw" would be false);
  - the grouping key is the printed sentence (R1 and R4 share theirs; the three R5 forms do not), and "in every
    setting" needs one category and one sentence in all six settings;
  - the rare-label abstract sentence "in the same form beside it": ...RareLead = "On rare-tercile recall@7, " + it.

  python scripts/make_factorial_display.py --in <dir with *_factorial.json> --out <dir>
  python scripts/make_factorial_display.py --mock clean --out <dir>     # synthetic, for page-fit measurement
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODE = ROOT / "code"

# ---- the plan (prereg/PREREG_v4_factorial.md) -------------------------------------------------------------------

EPS = {"map": 0.005, "rare": 0.02}  # section 5: margins, the same in every setting
REGISTERED_DRAWS = 5  # section 2: h0..h4
METRIC_KEYS = {"map": ("map_at_k", "delta_map"), "rare": ("rare_tercile_recall_at_k", "delta_rare")}
METRIC_TEX = {"map": r"MAP@7", "rare": r"rare-tercile recall@7"}


@dataclass(frozen=True)
class Setting:
    key: str  # the analysis --setting and the file stem
    name: str  # as the sentences name it
    tag: str  # macro-safe (letters only)
    learner: str  # lgbm / xgb: the colour of Fig. 3


SETTINGS = (  # the six factorial settings, in the plan's order
    Setting("santander_lgbm", "Santander LightGBM", "Slgbm", "lgbm"),
    Setting("santander_xgb", "Santander XGBoost", "Sxgb", "xgb"),
    Setting("mulan_corel5k", "corel5k", "Corelfivek", "lgbm"),
    Setting("mulan_bibtex", "bibtex", "Bibtex", "lgbm"),
    Setting("mulan_corel16k", "corel16k", "Corelsixteenk", "lgbm"),
    Setting("mulan_enron", "enron", "Enron", "lgbm"),
)
INSTACART = Setting("instacart", "Instacart", "Ic", "lgbm")  # the start contrast only (fixed cell)
INSTACART_CELL = ("inf", 60)  # section 2: W0 against N, uncapped, at the fixed 60 trees
ALL_SETTINGS = (*SETTINGS, INSTACART)

ARMS = ("w", "w0")
TWIN = "n"
BUDGETS = ("B60", "Bstar")
FIXED = "fixed"
CMPS = ("own", "same_config")  # primary: each arm at its own selection; secondary: the twin at the weighted cell
PRIMARY = "own"
ARM_TAG = {"w": "W", "w0": "Wzero", "n": "N"}
BUDGET_TAG = {"B60": "Bsixty", "Bstar": "Bstar", FIXED: "Fixed"}
CMP_TAG = {"own": "Own", "same_config": "Same"}
METRIC_TAG = {"map": "Map", "rare": "Rare"}
START_WORDS = {"w": "default start", "w0": "weighted-prior start"}
BUDGET_TEX = {"B60": "B60", "Bstar": r"B$^{*}$", FIXED: "fixed"}

# section 6, per comparison (setting, arm, budget, metric): verbatim; "R5+" / "R5-" (every draw above / below zero)
# are the C45 forms, keyed by wording()
SENTENCE = {
    "R1": "the twin led in every draw",
    "R4": "the twin led in every draw",
    "R3": "the two stayed within the margin in every draw",
    "R2": "the weighted arm led in every draw",
    "R5": "the direction depended on the draw",
    "R5+": "the twin led in every draw, by at most the margin at the median",
    "R5-": "the weighted arm led in every draw, by at most the margin at the median",
    "incomplete": "too few draws were analysed",
}
EVERY_SETTING = "in every setting"
# section 6, the abstract and conclusion: the fixed parts, verbatim; {sentence} takes a PREDICATE
PART_TEMPLATE = {
    ("w", "B60"): "From the default start with a fixed 60-tree budget the weighted arm {sentence}",
    ("w", "Bstar"): "with its cap and budget chosen on validation it {sentence}",
    ("w0", "Bstar"): "Started at its weighted prior it {sentence}",
}
INSTACART_TEMPLATE = "On Instacart, started at its weighted prior, uncapped, with 60 trees, the weighted arm {sentence}"
OVERRIDE = "the weighted arm led its twin when started at its weighted prior"  # if W0 is R2 in any setting
# NOT the plan's words (deviation C45, proposed, awaiting the author's approval): the predicates the templates' slot
# needs (subject: the weighted arm), derived from SENTENCE; R2 follows the plan's own override wording ("led its twin").
PREDICATE = {
    "R1": "trailed its twin in every draw",
    "R4": "trailed its twin in every draw",
    "R3": "stayed within the margin of its twin in every draw",
    "R2": "led its twin in every draw",
    "R5": "trailed or led its twin depending on the draw",
    "R5+": "trailed its twin in every draw, by at most the margin at the median",
    "R5-": "led its twin in every draw, by at most the margin at the median",
    "incomplete": "was analysed in too few draws",
}
RARE_LEAD = "On rare-tercile recall@7, "  # C45: the rare-label abstract sentence "in the same form beside it"
RARE_IC_LEAD = "On rare-tercile recall@7 "  # + "on Instacart, started at ..." (the template, first letter lower-cased)
CLAIM = "Thesis"  # macro stem of the plan's abstract/conclusion sentence (section 6)
FORBIDDEN_WORDS = ("causes", "explains", "is responsible for", "never", "free", "replication", "at least one setting",
                   "significant", "confirmed", "equivalent")  # section 6 and, for R3, section 5

# ---- figure style: publications/shared/make_fig_capsel.py (Fig. 3) ------------------------------------------------
ORANGE, BLUE, GRAY = "#D55E00", "#0072B2", "#7F7F7F"
COLOUR = {"lgbm": ORANGE, "xgb": BLUE}
FS = {"base": 6.5, "note": 6.0, "small": 5.5}
FIG_WIDTH_IN = 4.8  # LNCS text width, 12.2 cm
ROW_PITCH_PT = 7.5  # one setting row
DRAW_OFFSETS = (0.32, 0.16, 0.0, -0.16, -0.32)  # h0 on top, in row units
INSTACART_GAP = 0.5  # extra rows between the six settings and Instacart
PANELS = (("w", "B60"), ("w", "Bstar"), ("w0", "B60"), ("w0", "Bstar"))
INSTACART_PANEL = ("w0", "Bstar")  # its fixed cell is drawn in the weighted-prior B* panel only


# ---- reading the analysis outputs ---------------------------------------------------------------------------------


@dataclass
class Cell:
    """One (setting, arm, budget, comparison, metric) over the draws."""

    category: str = "incomplete"  # the registered category string, e.g. "R1 stable twin advantage (n = 4)"
    n: int = 0
    draws: list[int] = field(default_factory=list)  # draw indices with a value
    points: list[float] = field(default_factory=list)
    ci95: list[list[float]] = field(default_factory=list)
    min: float | None = None
    median: float | None = None
    max: float | None = None
    n_positive: int = 0

    @property
    def code(self) -> str:
        return self.category.split(" ", 1)[0]

    @property
    def reduced(self) -> bool:
        """Fewer than the registered draws but not incomplete: the plan's "(n = k)"."""
        return self.code != "incomplete" and self.n < REGISTERED_DRAWS


def _registered_categorize():
    sys.path.insert(0, str(CODE))
    from capsel_draws import categorize  # noqa: PLC0415

    return categorize


def read_cell(res: dict | None, budget: str, arm: str, cmp: str, metric: str) -> Cell:
    """The cell from an analysis output; an absent setting or comparison is incomplete with no draw. The category is
    recomputed from the per-draw blocks with the registered categorize() and must equal the file's."""
    if res is None:
        return Cell()
    mkey, dkey = METRIC_KEYS[metric]
    sm = res.get("summaries", {}).get(budget, {}).get(arm, {}).get(cmp, {}).get(mkey)
    if sm is None:
        return Cell()
    blocks = {}
    for d in res["draws"]:
        blk = res["per_draw"].get(d, {}).get(budget, {}).get(arm, {}).get(cmp)
        if blk is not None and blk.get(dkey) is not None:
            blocks[int(d[1:])] = blk[dkey]
    idx = sorted(blocks)
    pts = [blocks[i]["point"] for i in idx]
    ci95 = [blocks[i]["ci95"] for i in idx]
    ci90 = [blocks[i]["ci90"] for i in idx]
    eps = res["eps"][mkey]
    cat = sm["decision"]["category"]
    if idx != list(sm["draws"]) or pts != list(sm["values"]):
        raise SystemExit(f"refused: {res['setting']} {budget}/{arm}/{cmp}/{mkey}: the summary's draws differ from the per-draw blocks")
    again = _registered_categorize()(pts, ci95, ci90, eps)["category"]
    if again != cat:
        raise SystemExit(f"refused: {res['setting']} {budget}/{arm}/{cmp}/{mkey}: category {cat!r} in the file, categorize() gives {again!r}")
    return Cell(cat, len(pts), idx, pts, ci95, sm.get("min"), sm.get("median"), sm.get("max"), int(sm.get("n_positive", 0)))


def load_results(in_dir: Path | None, files: dict[str, Path]) -> tuple[dict[str, dict | None], dict[str, dict]]:
    """{setting: analysis output or None}, and {setting: {file, sha256}} of the files read."""
    out: dict[str, dict | None] = {}
    inputs: dict[str, dict] = {}
    for s in ALL_SETTINGS:
        p = files.get(s.key) or (in_dir / f"{s.key}_factorial.json" if in_dir else None)
        if p is None or not p.is_file():
            out[s.key] = None
            continue
        raw = p.read_bytes()
        res = json.loads(raw.decode("utf-8"))
        if res.get("setting") != s.key:
            raise SystemExit(f"refused: {p.name} holds setting {res.get('setting')!r}, expected {s.key!r}")
        if "summaries" not in res:
            raise SystemExit(f"refused: {p.name} has no summaries (a --selection-only output?)")
        if (s is INSTACART) != (res.get("mode") == "fixed"):
            raise SystemExit(f"refused: {p.name}: {s.key} must be analysed in {'the fixed' if s is INSTACART else 'the selection'} mode")
        got = {"map": res["eps"]["map_at_k"], "rare": res["eps"]["rare_tercile_recall_at_k"]}
        if got != EPS:
            raise SystemExit(f"refused: {p.name} was analysed with margins {got}, the plan registers {EPS}")
        out[s.key] = res
        inputs[s.key] = {"file": p.name, "sha256": hashlib.sha256(raw).hexdigest()}
    return out, inputs


def comparisons(s: Setting) -> list[tuple[str, str, str]]:
    """(arm, budget, comparison) of a setting."""
    if s is INSTACART:
        return [("w0", FIXED, PRIMARY)]
    return [(a, b, c) for a in ARMS for b in BUDGETS for c in CMPS]


def collect(results: dict[str, dict | None]) -> dict:
    """{setting: {(arm, budget, cmp, metric): Cell}}"""
    return {s.key: {(a, b, c, m): read_cell(results[s.key], b, a, c, m) for a, b, c in comparisons(s) for m in METRIC_KEYS} for s in ALL_SETTINGS}


def selection(res: dict | None, s: Setting) -> dict[tuple[str, str], tuple[str, int] | None]:
    """{(arm, budget): (cap tag, trees)} on the full data; Instacart: the plan's fixed cell."""
    if s is INSTACART:
        return {(a, FIXED): (INSTACART_CELL if res is not None else None) for a in ("w0", TWIN)}
    out = {}
    for a in (*ARMS, TWIN):
        for b in BUDGETS:
            sel = (res or {}).get("selection", {}).get(a, {}).get(b)
            out[(a, b)] = (sel["cap"], int(sel["checkpoint"])) if sel else None
    return out


# ---- sentences (plan section 6) ------------------------------------------------------------------------------------


def join_and(items: list[str]) -> str:
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def n_note(c: Cell) -> str:
    return f" (n = {c.n})" if c.reduced else ""


def wording(c: Cell) -> str:
    """The key of the printed words: the category code, and for R5 the signs of its draws (C45): "R5+" every draw
    above zero, "R5-" every draw below zero, "R5" otherwise (mixed signs, a draw at exactly 0, or no draw values)."""
    if c.code != "R5" or not c.points:
        return c.code
    if all(x > 0 for x in c.points):
        return "R5+"
    if all(x < 0 for x in c.points):
        return "R5-"
    return "R5"


def comparison_sentence(c: Cell) -> str:
    """The sentence of one comparison (registered; R5 by sign, C45), with "(n = k)" below five draws."""
    return SENTENCE[wording(c)] + n_note(c)


def grouped(cells: list[tuple[Setting, Cell]], words: dict[str, str]) -> list[tuple[str, list[tuple[Setting, Cell]]]] | None:
    """None when every setting shares the category and its printed sentence; otherwise [(words, members)]: the
    settings grouped by the printed sentence (C45), each group in the plan's setting order and the groups in the order
    of their first setting (the primary setting, Santander LightGBM, leads). R1 and R4 share their registered words and
    print as one clause naming all their settings; the three R5 forms are three groups."""
    if len({wording(c) for _, c in cells}) == 1:
        return None
    clauses: dict[str, list[tuple[Setting, Cell]]] = {}
    for s, c in cells:  # cells come in the plan's setting order
        clauses.setdefault(words[wording(c)], []).append((s, c))
    return list(clauses.items())


def names(members: list[tuple[Setting, Cell]]) -> str:
    return join_and([s.name + n_note(c) for s, c in members])


def every_setting(cells: list[tuple[Setting, Cell]], words: dict[str, str]) -> str:
    key = wording(cells[0][1])
    notes = [f"n = {c.n} on {s.name}" for s, c in cells if c.reduced]
    return f"{words[key]} {EVERY_SETTING}" + (f" ({', '.join(notes)})" if notes else "")


def across_statement(cells: list[tuple[Setting, Cell]]) -> str:
    """Section 6, across settings, from the registered sentences: "in every setting" only if all share the category;
    otherwise each group named ("on <settings>"), clauses joined by semicolons."""
    groups = grouped(cells, SENTENCE)
    if groups is None:
        return every_setting(cells, SENTENCE)
    return "; ".join(f"{w} on {names(m)}" for w, m in groups)


def predicate_statement(cells: list[tuple[Setting, Cell]]) -> str:
    """The same grouping with PREDICATE, for the templates' slot; clauses joined by commas, the last by ", and"; by
    semicolons ("; and" before the last) when a predicate itself holds a comma (the C45 R5 forms "R5+" / "R5-")."""
    groups = grouped(cells, PREDICATE)
    if groups is None:
        return every_setting(cells, PREDICATE)
    parts = [f"{w} on {names(m)}" for w, m in groups]
    if len(parts) == 1:  # one clause naming every setting (R1 and R4 mixed)
        return parts[0]
    sep = "; " if any("," in w for w, _ in groups) else ", "
    return sep.join(parts[:-1]) + sep + "and " + parts[-1]


def lower_first(s: str) -> str:
    return s[:1].lower() + s[1:]


def sentences(cells: dict) -> dict[str, str]:
    """Every assembled sentence, keyed by its macro name (without the \\nFx prefix)."""
    out: dict[str, str] = {}
    for s in ALL_SETTINGS:
        for (a, b, c, m), cell in cells[s.key].items():
            out[f"{s.tag}{ARM_TAG[a]}{BUDGET_TAG[b]}{CMP_TAG[c]}{METRIC_TAG[m]}Sentence"] = comparison_sentence(cell)
    for a in ARMS:
        for b in BUDGETS:
            for c in CMPS:
                for m in METRIC_KEYS:
                    out[f"Across{ARM_TAG[a]}{BUDGET_TAG[b]}{CMP_TAG[c]}{METRIC_TAG[m]}"] = across_statement([(s, cells[s.key][(a, b, c, m)]) for s in SETTINGS])
    for m in METRIC_KEYS:
        mt = "" if m == "map" else "Rare"
        parts = {}
        for (a, b), tpl in PART_TEMPLATE.items():
            parts[(a, b)] = tpl.format(sentence=predicate_statement([(s, cells[s.key][(a, b, PRIMARY, m)]) for s in SETTINGS]))
            out[f"{CLAIM}{mt}{ARM_TAG[a]}{BUDGET_TAG[b]}"] = parts[(a, b)]
        out[f"{CLAIM}{mt}"] = f"{parts[('w', 'B60')]}; {parts[('w', 'Bstar')]}. {parts[('w0', 'Bstar')]}."
        ic = cells[INSTACART.key][("w0", FIXED, PRIMARY, m)]
        out[f"{CLAIM}{mt}Ic"] = INSTACART_TEMPLATE.format(sentence=PREDICATE[wording(ic)] + n_note(ic)) + "."
        if m == "rare":  # C45: "in the same form beside it"
            out[f"{CLAIM}RareLead"] = RARE_LEAD + lower_first(out[f"{CLAIM}Rare"])
            out[f"{CLAIM}RareIcLead"] = RARE_IC_LEAD + lower_first(out[f"{CLAIM}RareIc"])
        # the override: W0's primary comparison is R2 at any budget of the setting (Instacart: its fixed cell)
        hits = []
        for s in ALL_SETTINGS:
            budgets = (FIXED,) if s is INSTACART else BUDGETS
            r2 = [cells[s.key][("w0", b, PRIMARY, m)] for b in budgets if cells[s.key][("w0", b, PRIMARY, m)].code == "R2"]
            if r2:
                hits.append((s, min(r2, key=lambda c: c.n)))
        out[f"Override{mt}Wzero"] = f"On {names(hits)} {OVERRIDE}." if hits else ""
        out[f"Override{mt}WzeroSettings"] = join_and([s.name for s, _ in hits]) if hits else "none"
    out["OverrideWzeroLead"] = out["OverrideWzero"]  # C45: the abstract's lead, the same sentence (or empty)
    return out


def check_words(text: str) -> None:
    low = text.lower()
    bad = [w for w in FORBIDDEN_WORDS if w in low] + (["fails"] if "fails" in low and "from the default start" not in low else [])
    if bad:
        raise SystemExit(f"refused: a generated sentence uses {bad}: {text}")


# ---- numbers and LaTeX ----------------------------------------------------------------------------------------------


def signed(x: float | None, nd: int) -> str:
    """The paper's convention for signed macros (make_tables.py): +0.0223 / -0.0040; missing: an en dash."""
    return r"\mbox{--}" if x is None else f"{x:+.{nd}f}"


def cap_tex(tag: str) -> str:
    return r"\ensuremath{\infty}" if tag == "inf" else tag


MACRO_DECIMALS = {"map": 4, "rare": 3}


def macros(cells: dict, results: dict, sents: dict[str, str]) -> dict[str, str]:
    num: dict[str, str] = {"EpsMap": f"{EPS['map']:g}", "EpsRare": f"{EPS['rare']:g}", "DrawsRegistered": str(REGISTERED_DRAWS)}
    boots = {r["bootstrap"]["B"] for r in results.values() if r is not None and "bootstrap" in r}
    num["BootB"] = str(boots.pop()) if len(boots) == 1 else r"\mbox{--}"  # one B across the analysed settings
    num["NSettingsAnalysed"] = str(sum(results[s.key] is not None for s in SETTINGS))
    for s in ALL_SETTINGS:
        for (a, b, c, m), cell in cells[s.key].items():
            k = f"{s.tag}{ARM_TAG[a]}{BUDGET_TAG[b]}{CMP_TAG[c]}{METRIC_TAG[m]}"
            nd = MACRO_DECIMALS[m]
            num[k + "Category"] = cell.code
            num[k + "CategoryWords"] = cell.category
            num[k + "Draws"] = str(cell.n)
            num[k + "NPos"] = str(cell.n_positive)
            num[k + "Min"] = signed(cell.min, nd)
            num[k + "Median"] = signed(cell.median, nd)
            num[k + "Max"] = signed(cell.max, nd)
        for (a, b), sel in selection(results[s.key], s).items():
            k = f"{s.tag}Sel{ARM_TAG[a]}{BUDGET_TAG[b]}"
            num[k + "Cap"] = r"\mbox{--}" if sel is None else cap_tex(sel[0])
            num[k + "Trees"] = r"\mbox{--}" if sel is None else str(sel[1])
    num.update(sents)
    return num


def write_macros(path: Path, num: dict[str, str]) -> None:
    bad = sorted(k for k in num if not k.isalpha())
    if bad:
        raise SystemExit(f"non-letter macro names: {bad}")
    head = [
        "% AUTO-GENERATED by scripts/make_factorial_display.py -- do not edit",
        "% PREREG_v4_factorial. Sentence macros: ...Sentence and \\nFxAcross... are the plan's section-6 words; the abstract",
        "% templates \\nFxThesis... put a PREDICATE (the weighted arm as subject) into the plan's slot. Deviation C45",
        "% (proposed, awaiting the author's approval): those predicates, the R5 sentences of draws that share one sign",
        "% (\"..., by at most the margin at the median\"), grouping by the printed sentence, \\nFxThesisRareLead /",
        "% \\nFxThesisRareIcLead and \\nFxOverrideWzeroLead. CategoryWords holds the registered category name, which for",
        "% R3 contains a word section 5 bars from the prose: print Category, not CategoryWords, there.",
        "% Signed numbers follow numbers.tex: +0.0223 / -0.0040 (put them in $...$).",
    ]
    lines = head + [f"\\newcommand{{\\nFx{k}}}{{{v}}}" for k, v in num.items()]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def table_cell(c: Cell, nd: int | None = None) -> str:
    """The category code (subscript k: k draws, below five) and, with nd decimals, the median difference (leading
    zero dropped, as the table is at the text width)."""
    if c.code == "incomplete":
        return "incomplete"
    code = c.code + (f"$_{{{c.n}}}$" if c.reduced else "")
    if nd is None or c.median is None:
        return code
    return f"{code} " + short(c.median, nd)


def sel_cell(sel: tuple[str, int] | None) -> str:
    if sel is None:
        return r"\mbox{--}"
    cap = r"$\infty$" if sel[0] == "inf" else sel[0]
    return f"{cap}/{sel[1]}"


MEDIAN_DECIMALS = {"map": 3, "rare": 2}  # the tables; the macros carry 4 and 3
TABLE_HEAD = "% AUTO-GENERATED by scripts/make_factorial_display.py -- do not edit. PREREG_v4_factorial, the primary comparison"


def write_body_table(path: Path, cells: dict, results: dict) -> None:
    """Two rows per setting (B60, B*): for each start the MAP@7 category with the median of twin minus weighted over
    the draws (3 decimals) and the rare-tercile recall@7 category with its median (2 decimals); then the (cap/trees)
    that each arm selected on the full data for that budget. Instacart: its fixed cell."""
    L = [
        TABLE_HEAD + " (each arm at its own",
        "% selection). Category code and median twin - weighted over the draws (leading zero dropped); R1$_4$: four draws.",
        "% Selected c/T: the cap and"
        " trees each arm selected on the validation rows of the full-data fits. No caption here; the paper supplies it.",
        r"\begingroup\setlength{\tabcolsep}{2.5pt}\footnotesize",
        r"\begin{tabular}{@{}llccccccc@{}}",
        r"\toprule",
        r" & & \multicolumn{2}{c}{default} & \multicolumn{2}{c}{weighted-prior} & \multicolumn{3}{c}{selected} \\",
        r" & & \multicolumn{2}{c}{start (W)} & \multicolumn{2}{c}{start (W0)} & \multicolumn{3}{c}{$c$/$T$} \\",
        r"\cmidrule(lr){3-4}\cmidrule(lr){5-6}\cmidrule(l){7-9}",
        r" & & MAP@7 & rare & MAP@7 & rare & W & W0 & N \\",
        r"\midrule",
    ]
    for s in SETTINGS:
        cs, sel = cells[s.key], selection(results[s.key], s)
        head = (s.name.split(" ", 1) + [""])[:2]  # "Santander" over "LightGBM"
        for i, b in enumerate(BUDGETS):
            row = [head[i], BUDGET_TEX[b]]
            four = [table_cell(cs[(a, b, PRIMARY, m)], MEDIAN_DECIMALS[m]) for a in ARMS for m in ("map", "rare")]
            row += [r"\multicolumn{4}{c}{incomplete}"] if set(four) == {"incomplete"} else four
            row += [sel_cell(sel[(a, b)]) for a in (*ARMS, TWIN)]
            L.append(" & ".join(row) + r" \\")
    cs, sel = cells[INSTACART.key], selection(results[INSTACART.key], INSTACART)
    L.append(r"\midrule")
    L.append(" & ".join(["Instacart", "fixed", r"\mbox{--}", r"\mbox{--}", table_cell(cs[("w0", FIXED, PRIMARY, "map")], MEDIAN_DECIMALS["map"]),
                         table_cell(cs[("w0", FIXED, PRIMARY, "rare")], MEDIAN_DECIMALS["rare"]), r"\mbox{--}", sel_cell(sel[("w0", FIXED)]),
                         sel_cell(sel[(TWIN, FIXED)])]) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


def write_categories_table(path: Path, cells: dict) -> None:
    """One row per setting: for each (start, budget) the MAP@7 / rare-tercile recall@7 categories."""

    def pair(cm: Cell, cr: Cell) -> str:
        return "incomplete" if cm.code == cr.code == "incomplete" else f"{table_cell(cm)} / {table_cell(cr)}"

    L = [
        TABLE_HEAD + " (each arm at its own",
        "% selection). Cell: MAP@7 category / rare-tercile recall@7 category; R1$_4$: four draws. No caption here.",
        r"\begingroup\setlength{\tabcolsep}{3pt}\footnotesize",
        r"\begin{tabular}{@{}lcccc@{}}",
        r"\toprule",
        r" & \multicolumn{2}{c}{default} & \multicolumn{2}{c}{weighted-prior} \\",
        r" & \multicolumn{2}{c}{start (W)} & \multicolumn{2}{c}{start (W0)} \\",
        r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}",
        r" & B60 & B$^{*}$ & B60 & B$^{*}$ \\",
        r"\midrule",
    ]
    for s in SETTINGS:
        cs = cells[s.key]
        four = [pair(cs[(a, b, PRIMARY, "map")], cs[(a, b, PRIMARY, "rare")]) for a in ARMS for b in BUDGETS]
        L.append(f"{s.name} & " + (r"\multicolumn{4}{c}{incomplete}" if set(four) == {"incomplete"} else " & ".join(four)) + r" \\")
    cs = cells[INSTACART.key]
    L.append(r"\midrule")
    L.append(r"Instacart & \mbox{--} & \mbox{--} & \multicolumn{2}{c}{fixed cell: " + pair(cs[("w0", FIXED, PRIMARY, "map")], cs[("w0", FIXED, PRIMARY, "rare")]) + r"} \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


SECONDARY = (("map_at_3", "MAP@3"), ("map_at_5", "MAP@5"), ("map_at_10", "MAP@10"), ("ndcg_at_k", "NDCG@7"), ("p_at_k", "P@7"), ("psp_at_k", "PSP@7"))


def short(x: float | None, nd: int = 3) -> str:
    """A signed difference for the tables: +.021 / $-$.004 (leading zero dropped); missing: an en dash."""
    if x is None:
        return r"\mbox{--}"
    v = f"{x:+.{nd}f}".replace("0.", ".", 1)
    return f"$-${v[1:]}" if v.startswith("-") else v


def write_secondary_table(path: Path, results: dict) -> None:
    """Descriptive; no decision. Per setting and primary comparison, for each secondary metric: the median of twin
    minus weighted over the draws with (draws whose sign agrees with MAP@7's / draws), and [min, max] below."""
    L = [
        "% AUTO-GENERATED by scripts/make_factorial_display.py -- do not edit. PREREG_v4_factorial section 4:",
        "% descriptive secondary metrics, no interval, category, margin or decision. Twin minus weighted over the draws:",
        "% median (draws whose sign agrees with the MAP@7 difference / draws), [min, max] below; leading zeros dropped.",
        r"\begingroup\setlength{\tabcolsep}{1.5pt}\scriptsize",
        r"\begin{tabular}{@{}l" + "c" * len(SECONDARY) + "@{}}",
        r"\toprule",
        r"\multicolumn{" + str(1 + len(SECONDARY)) + r"}{@{}l}{\emph{descriptive; no decision}} \\",
        " & " + " & ".join(t for _, t in SECONDARY) + r" \\",
    ]
    for s in ALL_SETTINGS:
        L.append(r"\midrule")
        L.append(r"\multicolumn{" + str(1 + len(SECONDARY)) + r"}{@{}l}{\emph{" + s.name + r"}} \\")
        res = results[s.key]
        for a, b, c in comparisons(s):
            if c != PRIMARY:
                continue
            label = f"{'W0' if a == 'w0' else 'W'}, {BUDGET_TEX[b]}"
            blk = None if res is None else res.get("secondary_metrics", {}).get("by_comparison", {}).get(b, {}).get(a, {}).get(c)
            if not blk or all(blk[m]["n_draws"] == 0 for m, _ in SECONDARY):
                L.append(f"{label} & " + r"\multicolumn{" + str(len(SECONDARY)) + r"}{c}{incomplete} \\")
                continue
            top = [f"{short(blk[m]['median'])} ({blk[m]['n_sign_agrees_with_map']}/{blk[m]['n_draws']})" for m, _ in SECONDARY]
            bot = [f"[{short(blk[m]['min'])},{short(blk[m]['max'])}]" for m, _ in SECONDARY]
            L.append(f"{label} & " + " & ".join(top) + r" \\")
            L.append(" & " + " & ".join(bot) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


# ---- figure -------------------------------------------------------------------------------------------------------


def _tick(x: float, _pos: int | None = None) -> str:
    if abs(x) < 1e-12:
        return "0"
    s = f"{abs(x):.3f}".rstrip("0").rstrip(".")
    return ("−" if x < 0 else "") + s


def annotation(c: Cell) -> str:
    return "incomplete" if c.code == "incomplete" else c.code + (f" (n = {c.n})" if c.reduced else "")


def row_y(i: int) -> float:
    return -i if i < len(SETTINGS) else -(len(SETTINGS) + INSTACART_GAP)


def draw_figure(cells: dict, out: Path, stem: str, metrics: tuple[str, ...], panels=PANELS) -> tuple[float, float]:
    """Panels = (start, budget) of the primary comparison; rows = settings (Instacart's fixed cell in
    INSTACART_PANEL only); per draw a marker with its 95% cluster interval (h0 on top); band: the registered margin;
    to the right of each panel the category the registered rule returns. Returns (width, height) in cm."""
    import matplotlib  # noqa: PLC0415

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt  # noqa: PLC0415
    from matplotlib.ticker import FuncFormatter, MaxNLocator  # noqa: PLC0415

    plt.rcParams.update({"pdf.fonttype": 42, "font.size": FS["base"]})
    pt = 1 / 72
    rows = [*SETTINGS, INSTACART]
    ylo, yhi = row_y(len(rows) - 1) - 0.55, 0.55
    block_h = (yhi - ylo) * ROW_PITCH_PT
    title_h, tick_h, xlabel_h, gap_h = 17.0, 8.0, 8.5, 3.0
    height_pt = title_h + len(metrics) * (block_h + tick_h + xlabel_h) + (len(metrics) - 1) * gap_h + 1.0
    W, H = FIG_WIDTH_IN / pt, height_pt
    fig = plt.figure(figsize=(FIG_WIDTH_IN, H * pt))
    rend = fig.canvas.get_renderer()

    def text_w(s: str, size: float) -> float:
        t = fig.text(0, 0, s, fontsize=size)
        w = t.get_window_extent(rend).width * 72 / fig.dpi
        t.remove()
        return w

    labels = [s.name if s is not INSTACART else "Instacart (fixed)" for s in rows]
    label_w = max(text_w(x, FS["note"]) for x in labels) + 3.0
    ann_w = {}
    for p in panels:
        texts = [annotation(cells[s.key][(p[0], p[1], PRIMARY, m)]) for s in SETTINGS for m in metrics]
        if p == INSTACART_PANEL:
            texts += [annotation(cells[INSTACART.key][("w0", FIXED, PRIMARY, m)]) for m in metrics]
        ann_w[p] = max(text_w(x, FS["small"]) for x in texts) + 3.0
    gap_w = 3.0
    panel_w = (W - label_w - sum(ann_w.values()) - gap_w * (len(panels) - 1) - 1.0) / len(panels)

    # the x range of each metric row, shared by its panels (the band has the same width in every panel)
    xlim = {}
    for m in metrics:
        lo, hi = -1.25 * EPS[m], 1.25 * EPS[m]
        for p in panels:
            cs = [cells[s.key][(p[0], p[1], PRIMARY, m)] for s in SETTINGS]
            if p == INSTACART_PANEL:
                cs.append(cells[INSTACART.key][("w0", FIXED, PRIMARY, m)])
            for c in cs:
                for (a, b), x in zip(c.ci95, c.points):
                    lo, hi = min(lo, a, x), max(hi, b, x)
        pad = 0.06 * (hi - lo)
        xlim[m] = (lo - pad, hi + pad)
    # as many ticks as fit: a label is at most about "−0.025" wide
    n_bins = {m: max(1, int(panel_w // (text_w("−0.025", FS["small"]) + 5.0)) - 1) for m in metrics}

    y_top = H - title_h
    for mi, m in enumerate(metrics):
        y0 = y_top - block_h
        x0 = label_w
        for pi, p in enumerate(panels):
            ax = fig.add_axes((x0 / W, y0 / H, panel_w / W, block_h / H))
            ax.axvspan(-EPS[m], EPS[m], color=GRAY, alpha=0.12, lw=0)
            ax.axvline(0.0, color="black", lw=0.5)
            for i, s in enumerate(rows):
                if s is INSTACART:
                    if p != INSTACART_PANEL:
                        continue
                    c = cells[s.key][("w0", FIXED, PRIMARY, m)]
                else:
                    c = cells[s.key][(p[0], p[1], PRIMARY, m)]
                y, col = row_y(i), COLOUR[s.learner]
                for d, x, ci in zip(c.draws, c.points, c.ci95):
                    yy = y + DRAW_OFFSETS[d] if d < len(DRAW_OFFSETS) else y
                    ax.plot(ci, [yy, yy], color=col, lw=0.45, solid_capstyle="butt", zorder=2)
                    ax.plot([x], [yy], "o", color=col, ms=1.5, mew=0, zorder=3)
                ax.text(1.0, y, " " + annotation(c), transform=ax.get_yaxis_transform(), ha="left", va="center",
                        fontsize=FS["small"], color=GRAY if c.code == "incomplete" else col, clip_on=False)
            ax.set_xlim(*xlim[m])
            ax.set_ylim(ylo, yhi)
            ax.xaxis.set_major_locator(MaxNLocator(nbins=n_bins[m], steps=[1, 2, 2.5, 5, 10]))
            ax.xaxis.set_major_formatter(FuncFormatter(_tick))
            ax.tick_params(axis="x", labelsize=FS["small"], pad=1.0, length=2.0, width=0.5)
            ax.spines["bottom"].set_linewidth(0.5)
            for side in ("top", "right", "left"):
                ax.spines[side].set_visible(False)
            ax.set_yticks([row_y(i) for i in range(len(rows))])
            if pi == 0:
                ax.set_yticklabels(labels, fontsize=FS["note"])
                ax.tick_params(axis="y", length=0, pad=2.0)
            else:
                ax.tick_params(axis="y", left=False, labelleft=False)
            if mi == 0:  # centred over the panel and its category column
                fig.text((x0 + (panel_w + ann_w[p]) / 2) / W, (y0 + block_h + 1.5) / H, f"{START_WORDS[p[0]]}\n{BUDGET_TEX[p[1]]}",
                         ha="center", va="bottom", fontsize=FS["note"], linespacing=1.05)
            x0 += panel_w + ann_w[p] + gap_w
        fig.text((label_w + (W - label_w) / 2) / W, (y0 - tick_h - xlabel_h + 1.5) / H,
                 f"twin − weighted, calibrated {METRIC_TEX[m]} (band: registered margin {EPS[m]:g})",
                 ha="center", va="bottom", fontsize=FS["note"])
        y_top = y0 - tick_h - xlabel_h - gap_h
    out.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(out / f"{stem}.{ext}", dpi=300, metadata={"CreationDate": None} if ext == "pdf" else {})
    plt.close(fig)
    return round(FIG_WIDTH_IN * 2.54, 2), round(H * pt * 2.54, 2)


# ---- all outputs --------------------------------------------------------------------------------------------------


def render(results: dict, inputs: dict, out: Path, figures: bool = True) -> dict:
    cells = collect(results)
    sents = sentences(cells)
    for v in sents.values():
        check_words(v)
    out.mkdir(parents=True, exist_ok=True)
    num = macros(cells, results, sents)
    write_macros(out / "factorial_numbers.tex", num)
    write_body_table(out / "tab_factorial_body.tex", cells, results)
    write_categories_table(out / "tab_factorial_categories_body.tex", cells)
    write_secondary_table(out / "tab_factorial_secondary_body.tex", results)
    sizes = {}
    if figures:
        sizes["fig_factorial_ecir"] = draw_figure(cells, out, "fig_factorial_ecir", ("map", "rare"))
        sizes["fig_factorial_map_ecir"] = draw_figure(cells, out, "fig_factorial_map_ecir", ("map",))
        sizes["fig_factorial_rare_ecir"] = draw_figure(cells, out, "fig_factorial_rare_ecir", ("rare",))
    categories = {s.key: {f"{a}/{b}/{c}/{m}": cell.category for (a, b, c, m), cell in cells[s.key].items()} for s in ALL_SETTINGS}
    record = {"plan": "prereg/PREREG_v4_factorial.md", "inputs": inputs, "missing_settings": [k for k, v in results.items() if v is None],
              "categories": categories, "sentences": sents, "figure_sizes_cm": sizes}
    (out / "factorial_display.json").write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return record


# ---- synthetic outputs (tests and page-fit measurement only) ------------------------------------------------------

# per-draw differences on the MAP@7 scale that the registered categorize() puts into each category (rare: x 4)
MOCK_POINTS = {
    "R1": (0.020, 0.022, 0.019, 0.021, 0.023),
    "R4": (0.004, 0.006, 0.007, 0.009, 0.012),
    "R3": (0.001, -0.001, 0.0015, 0.0, -0.0015),
    "R2": (-0.012, -0.010, -0.013, -0.011, -0.014),
    "R5": (-0.008, 0.003, 0.010, -0.002, 0.006),
    "R5+": (0.001, 0.002, 0.009, 0.003, 0.004),  # every draw above zero, median within the margin
    "R5-": (-0.001, -0.002, -0.009, -0.003, -0.004),  # every draw below zero, median within the margin
}
MOCK_SE = {"R1": 0.003, "R4": 0.002, "R3": 0.001, "R2": 0.003, "R5": 0.004, "R5+": 0.002, "R5-": 0.002}
MOCK_SCALE = {"santander_lgbm": 1.0, "santander_xgb": 1.1, "mulan_corel5k": 1.6, "mulan_bibtex": 1.3, "mulan_corel16k": 1.2, "mulan_enron": 1.4, "instacart": 1.8}
MOCK_SECONDARY = {"map_at_3": 1.15, "map_at_5": 1.05, "map_at_10": 0.95, "ndcg_at_k": 0.8, "p_at_k": 0.35, "psp_at_k": -0.25}
MOCK_SELECTION = {  # (cap, trees) per arm and budget
    "w": {"B60": ("2", 60), "Bstar": ("2", 240)},
    "w0": {"B60": ("inf", 60), "Bstar": ("1", 360)},
    "n": {"B60": ("5", 60), "Bstar": ("inf", 300)},
}
# case -> setting -> None (no file) or {"draws": k, (arm, budget, metric): category}; unlisted cells are R1
MOCK_CASES: dict[str, dict] = {
    "clean": {s.key: {} for s in ALL_SETTINGS},
    "mixed": {
        **{s.key: {("w0", b, m): "R3" for b in BUDGETS for m in METRIC_KEYS} for s in SETTINGS},
        **{k: {("w0", b, "map"): "R2" for b in BUDGETS} | {("w0", b, "rare"): "R5" for b in BUDGETS} for k in ("santander_lgbm", "mulan_corel5k")},
        "instacart": {("w0", FIXED, "map"): "R3", ("w0", FIXED, "rare"): "R3"},
    },
    "w0_leads": {
        **{s.key: {("w", "Bstar", "map"): "R4", ("w", "Bstar", "rare"): "R5", ("w0", "B60", "map"): "R3", ("w0", "B60", "rare"): "R3",
                   ("w0", "Bstar", "map"): "R2", ("w0", "Bstar", "rare"): "R2"} for s in SETTINGS},
        "mulan_enron": {("w", "Bstar", "map"): "R3", ("w", "Bstar", "rare"): "R3", ("w0", "B60", "map"): "R3", ("w0", "B60", "rare"): "R3",
                        ("w0", "Bstar", "map"): "R3", ("w0", "Bstar", "rare"): "R5"},
        "instacart": {("w0", FIXED, "map"): "R2", ("w0", FIXED, "rare"): "R5"},
    },
    "r5_signs": {  # the three R5 forms side by side (C45); W at B*: R1 with one R4
        "santander_lgbm": {("w", "Bstar", "map"): "R4", ("w0", "Bstar", "map"): "R5+", ("w0", "Bstar", "rare"): "R5"},
        "santander_xgb": {("w0", "Bstar", "map"): "R5-", ("w0", "Bstar", "rare"): "R3"},
        "mulan_corel5k": {("w0", "Bstar", "map"): "R5", ("w0", "Bstar", "rare"): "R3"},
        "mulan_bibtex": {"draws": 4, ("w0", "Bstar", "map"): "R5+", ("w0", "Bstar", "rare"): "R3"},
        "mulan_corel16k": {("w0", "Bstar", "map"): "R3", ("w0", "Bstar", "rare"): "R3"},
        "mulan_enron": {("w0", "Bstar", "map"): "R3", ("w0", "Bstar", "rare"): "R3"},
        "instacart": {("w0", FIXED, "map"): "R5-", ("w0", FIXED, "rare"): "R5+"},
    },
    "incomplete": {
        "santander_lgbm": {},
        "santander_xgb": {},
        "mulan_corel5k": {("w0", b, m): "R3" for b in BUDGETS for m in METRIC_KEYS},
        "mulan_bibtex": {"draws": 4, **{("w", "Bstar", m): "R4" for m in METRIC_KEYS}},
        "mulan_corel16k": {"draws": 2},
        "mulan_enron": None,
        "instacart": {"draws": 3},
    },
}


def mock_templates(work: Path) -> tuple[dict, dict]:
    """A selection-mode and a fixed-mode output of code/factorial_analysis.py on its own synthetic arrays (the
    schema source; every value that the display reads is then planted)."""
    sys.path.insert(0, str(CODE))
    import factorial_analysis as fa  # noqa: PLC0415

    sel = fa.run_synthetic(work / "sel", "twin_lead", [60, 120, 180, 240, 300], eps_rare=EPS["rare"])
    ids = fa.write_synthetic_flat(work / "flat", "twin_lead")
    fixed = fa.analyse_synthetic_fixed(work / "flat", ids, eps_rare=EPS["rare"])
    return sel, fixed


def recompute(res: dict) -> None:
    """The decision block of factorial_analysis._score (summaries, sign agreement, decisions, secondary summaries)
    recomputed from res["per_draw"] with the registered functions; the test checks it reproduces an unmodified
    analysis output exactly."""
    sys.path.insert(0, str(CODE))
    import numpy as np  # noqa: PLC0415
    from capsel_draws import summary  # noqa: PLC0415
    from factorial_analysis import METRICS, secondary_summary  # noqa: PLC0415

    eps = {"map_at_k": res["eps"]["map_at_k"], "rare_tercile_recall_at_k": res["eps"]["rare_tercile_recall_at_k"]}
    summaries: dict = {}
    agreement: dict = {}
    decisions: list[dict] = []
    secondary: dict = {}
    for budget, by_arm in res["compared_cells"].items():
        for arm, by_cmp in by_arm.items():
            for cmp in by_cmp:
                blocks = {d: res["per_draw"][d][budget][arm][cmp] for d in res["draws"] if cmp in res["per_draw"].get(d, {}).get(budget, {}).get(arm, {})}
                secondary.setdefault(budget, {}).setdefault(arm, {})[cmp] = secondary_summary(blocks)
                sm: dict = {}
                for metric, key in METRICS.items():
                    pd = {int(d[1:]): blk for d, blk in blocks.items() if blk[key] is not None}
                    sm[metric] = summary(pd, key, eps[metric])
                    decisions.append({"budget": budget, "arm": arm, "comparison": cmp, "metric": metric, "eps": eps[metric], "n_draws": len(pd), "category": sm[metric]["decision"]["category"]})
                summaries.setdefault(budget, {}).setdefault(arm, {})[cmp] = sm
                sa: dict = {}
                for d, blk in blocks.items():
                    if blk["delta_rare"] is None:
                        continue
                    s_m, s_r = int(np.sign(blk["delta_map"]["point"])), int(np.sign(blk["delta_rare"]["point"]))
                    sa[d] = {"sign_map": s_m, "sign_rare": s_r, "agree": s_m == s_r}
                agreement.setdefault(budget, {}).setdefault(arm, {})[cmp] = {"per_draw": sa, "n_agree": sum(v["agree"] for v in sa.values()), "n_draws": len(sa)}
    res["summaries"], res["sign_agreement"], res["decisions"] = summaries, agreement, decisions
    res["secondary_metrics"]["by_comparison"] = secondary


def _interval(point: float, se: float) -> dict:
    return {"point": point, "boot_se": se, "ci95": [point - 1.96 * se, point + 1.96 * se], "ci90": [point - 1.645 * se, point + 1.645 * se]}


def mock_result(template: dict, s: Setting, spec: dict) -> dict:
    """The template with planted per-draw differences (MOCK_POINTS by the category spec asks for), secondary
    deltas, selections and draw counts; then the decisions recomputed. Refuses if a planted category is missed."""
    res = copy.deepcopy(template)
    res["setting"], res["synthetic_mock"] = s.key, True
    n_draws = spec.get("draws", REGISTERED_DRAWS)
    scale = MOCK_SCALE[s.key]
    if s is not INSTACART:
        res["checkpoints"] = list(range(60, (301 if s.learner == "xgb" else 601), 60))
        for arm, by_b in MOCK_SELECTION.items():
            for b, (cap, t) in by_b.items():
                t = min(t, res["checkpoints"][-1])
                res["selection"][arm][b].update({"cap": cap, "checkpoint": t, "tied_candidates": [[cap, t]]})
        for b in BUDGETS:
            for a in ARMS:
                wc = (a, *[res["selection"][a][b][k] for k in ("cap", "checkpoint")])
                nc = (TWIN, *[res["selection"][TWIN][b][k] for k in ("cap", "checkpoint")])
                res["compared_cells"][b][a] = {"own": {"weighted": f"fx_{a}_c{wc[1]}_{{draw}}/T{wc[2]}", "twin": f"fx_n_c{nc[1]}_{{draw}}/T{nc[2]}"},
                                               "same_config": {"weighted": f"fx_{a}_c{wc[1]}_{{draw}}/T{wc[2]}", "twin": f"fx_n_c{wc[1]}_{{draw}}/T{wc[2]}"}}
    for di, d in enumerate(res["draws"]):
        if di >= n_draws:
            res["per_draw"][d] = {}
            res["missing_cells"].append(f"{d}: all cells (synthetic)")
            continue
        for b, by_arm in res["per_draw"][d].items():
            for a, by_cmp in by_arm.items():
                for c, blk in by_cmp.items():
                    for m, (_, dkey) in METRIC_KEYS.items():
                        cat = spec.get((a, b, m), "R1")
                        f = (scale if cat in ("R1", "R2", "R5") else 1.0) * (4.0 if m == "rare" else 1.0)  # R3/R4/R5+/R5- unscaled
                        p = MOCK_POINTS[cat][di] * f
                        blk[dkey] = {**_interval(p, MOCK_SE[cat] * (4.0 if m == "rare" else 1.0)), **({"n_undefined_replicates": 0} if m == "rare" else {})}
                    mp = blk["delta_map"]["point"]
                    for k, g in MOCK_SECONDARY.items():
                        sec = blk["secondary_metrics"][k]
                        sec["delta"] = mp * g + 0.0004 * (di - 2)
                        sec["twin"] = sec["weighted"] + sec["delta"]
    recompute(res)
    for b, by_arm in res["summaries"].items():
        for a, by_cmp in by_arm.items():
            for m, (mkey, _) in METRIC_KEYS.items():
                want = spec.get((a, b, m), "R1").rstrip("+-") if n_draws >= 3 else "incomplete"
                got = by_cmp[PRIMARY][mkey]["decision"]["category"].split(" ", 1)[0]
                if got != want:
                    raise SystemExit(f"mock {s.key} {b}/{a}/{m}: planted {want}, categorize gives {got}")
    return res


def mock_results(case: str, work: Path, templates: tuple[dict, dict] | None = None) -> dict[str, dict | None]:
    sel_tpl, fix_tpl = templates or mock_templates(work)
    return {s.key: (None if MOCK_CASES[case].get(s.key) is None else mock_result(fix_tpl if s is INSTACART else sel_tpl, s, MOCK_CASES[case][s.key])) for s in ALL_SETTINGS}


def write_inputs(results: dict[str, dict | None], d: Path) -> None:
    d.mkdir(parents=True, exist_ok=True)
    for k, r in results.items():
        if r is not None:
            (d / f"{k}_factorial.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8", newline="\n")


# ---- command line -------------------------------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="in_dir", type=Path, default=None, help="directory holding <setting>_factorial.json")
    ap.add_argument("--file", action="append", default=[], help="setting=path, overrides --in for that setting")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--mock", choices=sorted(MOCK_CASES), default=None, help="synthetic inputs (written to <out>/inputs) instead of --in")
    ap.add_argument("--no-figures", action="store_true")
    args = ap.parse_args(argv)
    files = {}
    for f in args.file:
        k, sep, v = f.partition("=")
        if not sep or k not in {s.key for s in ALL_SETTINGS}:
            ap.error(f"--file expects setting=path with setting in {[s.key for s in ALL_SETTINGS]}, got {f!r}")
        files[k] = Path(v)
    if args.mock:
        if args.in_dir or files:
            ap.error("--mock takes no --in / --file")
        with tempfile.TemporaryDirectory() as td:
            write_inputs(mock_results(args.mock, Path(td)), args.out / "inputs")
        args.in_dir = args.out / "inputs"
    elif args.in_dir is None and not files:
        ap.error("give --in, --file or --mock")
    results, inputs = load_results(args.in_dir, files)
    rec = render(results, inputs, args.out, figures=not args.no_figures)
    print(f"wrote {args.out}: settings analysed {sum(v is not None for v in results.values())} of {len(results)}; figures {rec['figure_sizes_cm']}")
    for k in (CLAIM, CLAIM + "Ic", "OverrideWzeroLead", CLAIM + "RareLead", CLAIM + "RareIcLead", "OverrideRareWzero"):
        print(f"  {k}: {rec['sentences'][k]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
