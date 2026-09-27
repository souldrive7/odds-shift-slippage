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
  fig_factorial_ecir.pdf/.png        MAP@7 (top) and rare-tercile recall@7 (bottom), one panel per (start, budget):
                                     per draw the difference with its interval, a zero line, the margin as a band,
                                     the category as a glyph right of each panel, the kept verdict at the right margin
  fig_factorial_map_ecir.pdf/.png    the MAP@7 row alone
  fig_factorial_rare_ecir.pdf/.png   the rare-tercile recall@7 row alone
  fig_factorial_verdicts_ecir.pdf/.png  the verdict matrix: rows = settings, Instacart's cell (and W0 against N0);
                                     columns = start x budget, each cell MAP@7 | rare-tercile recall@7 as words on
                                     greyscale-safe fills (GLYPH), then the kept verdict per start (keep / drop / ?)
                                     and the milder weight's; the key inside the figure
  tab_factorial_body.tex             rows setting x budget; per start the MAP@7 and rare-tercile recall@7 category
                                     with the median difference over the draws; the selected cap/trees of W, W0, N
  tab_factorial_categories_body.tex  one row per setting, the categories only (narrower, two thirds of the height)
  tab_factorial_secondary_body.tex   descriptive secondary metrics (min / median / max, sign agreement); no decision
  (the tables are complete tabulars in \\footnotesize / \\scriptsize, no caption; widths are tested in LNCS)
  tab_factorial_numeric_body.tex     C55 (1): the numeric category table (the body's Table 2): per setting the median ln w_j
                                     (from label counts), the calibrated means of N, W, W0 at B* (Instacart: its cell) with
                                     each weighted arm's registered category as a mark, the B60 categories as marks, the kept
                                     columns; the W0 vs N0 row; \\scriptsize with the widest \\tabcolsep that fits (choose_layout)
  tab_factorial_table2_body.tex      the body's Table 2: the numeric table, or the word-coded one with --category-table words
  tab_factorial_secondary_categories_supp.tex  C55 (5), Supp. Table S-J: the secondary comparison's categories as marks
  factorial_numbers.tex              \\nFx... macros: numbers, categories and the sentences of plan section 6; \\nFxCatTableKey,
                                     \\nFxCatTableLnWKey, \\nFxCatTableKeptKey (the caption's key) and \\nFx<Tag>MedianLnW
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
Deviation C46 (recorded 2026-09-25, before any factorial result was read), implemented here:
  (1) group names in every assembled statement (headline parts, across settings, the override, the interpretive
      sentences): "both Santander learners", "the four benchmarks" (five with bookmarks) or "k of the four benchmarks
      (names)" for k >= 2; a lone benchmark, a lone Santander learner and Instacart are named one by one;
  (4) the interpretive sentences \\nFxInterpBudget, \\nFxInterpStart and \\nFxInterpUtility (H = R1/R4, E = R3,
      P = R2, U = R5/incomplete; over the factorial settings; Instacart's W0 cell counts for the start sentence's P);
  (5) the two-utility recipe \\nFxRecipeRule.
Record C47 (proposed 2026-09-25): the composition of the abstract. \\nFxRareShort ("On rare-tercile recall@7 the same
held[, except that ...]." in the headline's own forms and Instacart's sentence), \\nFxOverrideWzeroLead only for
settings where W0 is R2 at B60 while its B* part does not print a sentence beginning "led its twin" (never
Instacart), \\nFxWordsAbstractBlock = the words of \\nFxThesis \\nFxThesisIc \\nFxRareShort \\nFxOverrideWzeroLead
as printed (whitespace-separated tokens holding a letter or a digit), and C47 (5): group names "k of the N
benchmarks" for k >= 2; the budget sentence names settings analysed in too few draws in their own clause, never
among "the others"; "any"/"every setting" in the start sentences mean the factorial settings.
PREREG_v5 (code written 2026-09-25, before that plan is registered), by data presence, so that the outputs of the
six settings and Instacart's W0 cell do not change when neither exists:
  - an optional seventh setting mulan_bookmarks (row "bookmarks", after enron, a benchmark in the group names), read
    when <in>/mulan_bookmarks_factorial.json exists (or with --with-bookmarks, as incomplete when it does not);
  - Instacart's W cell (default start, uncapped, 60 trees) beside W0 when the Instacart analysis holds arm w (or
    with --with-instacart-w): one row with both cells in the tables, drawn in the default-start B60 panel, and
    \\nFxThesisIc becomes PREREG_v5's one sentence "On Instacart, uncapped with 60 trees, from the default start the
    weighted arm {p}; started at its weighted prior it {p}." (the rare-label form likewise).
Deviation C49 (2026-09-25): the registered keep-weight rule of C46 (5) applied to the primary categories, per setting
and start at B* and at Instacart's fixed cell (kept: one utility R2 and the other R2 or R3; undecided: either
utility incomplete; otherwise the twin): a "kept" column (W/W0 marks: W or W0 the weight, N the twin, ? undecided,
an en dash where there is no such comparison) in both category tables, the verdicts in factorial_display.json, and
\\nFxKeepVerdict / \\nFxKeepVerdictShort (the same sentence without the parenthesis stating the rule; the parenthesis
as corrected by C50: "(lead on MAP@7 or rare-label recall, and lead or stay within the margin on the other)").
C50 (proposed 2026-09-25), the abstract: \\nFxAbstractInterp ("On MAP@7, " + the C46 (4) budget sentence, lower-cased,
+ ", and " + the start sentence; its conditional second sentence kept), \\nFxAbstractOverride (PREREG_v4's override
for the settings where W0 is R2 at B60 but not at B*; never Instacart) and \\nFxWordsAbstractCFifty (the words of
those two, \\nFxKeepVerdict and "Every primary factorial comparison is tabulated in the paper."; a LaTeX macro name
holds letters only, hence CFifty).
C51 (2026-09-25): the verdict in two clauses, one per start, with C53's forms for every outcome ("the rule keeps the
twin in every setting", "... the weight in every setting", "... the weight on {K} and the twin elsewhere", "... the
weight on {K} and the twin on {T}, and it is undecided on {U}", "... is undecided in every setting"); the kept marks
W / W0 / N; Instacart's W cell counts as its default-start comparison in the verdict and in C46 (4)'s second start
sentence. Consistency audit of 2026-09-25: Instacart's W0 cell is drawn in the weighted-prior B60 panel (both of its
cells are 60-tree cells); C46 (3)'s mean within-draw bootstrap SEs in tab_factorial_se_supp.tex and the macros
\\nFx<Tag>SeMapBstarMax, \\nFxIcSeMapFixedMax, \\nFxSeMapRange.
PREREG_v6 (draft of 2026-09-25), only when its analysis outputs exist (load_v6): the milder weight on five settings
(<setting>_mild_factorial.json: \\nFxMildKeepVerdict, \\nFxMildLeads, \\nFxMildThesis, \\nFxMildThesisRare,
\\nFxMildThesisRareLead, \\nFxAbstractMild, a "mild" kept column in the category table and
tab_factorial_mild_categories_supp.tex) and Instacart's W0 against N0 (instacart_n0_factorial.json: \\nFxIcNzero,
\\nFxIcNzeroRare, a row in the category table, and section 6 (c)'s clause at the end of the start sentence's first
sentence); \\nFxAbstractPointer is C50 (d)'s fixed sentence, empty when \\nFxAbstractMild prints.
--legacy-c45 prints the forms of 1ce7a66 (settings named one by one; the override lead equals the override; no C49
column or sentence, nothing of PREREG_v6), for comparison only; with it and without PREREG_v5 inputs, every earlier
sentence, macro and table is unchanged (tests pin them); the figure differs in Instacart's panel (the audit's fix).
Stage 2 code (2026-09-26, before any Santander, bookmarks or Instacart result was opened):
  - PREREG_v5 (b): Instacart's W cell is read from <in>/instacart_w_factorial.json (the analysis of --setting
    instacart_w) and merged into Instacart's analysis (merge_instacart_w); when PREREG_v5 is in force (bookmarks' file,
    the W file or the flags) and the W file is absent, the W slots print as incomplete (macros: an en dash) and
    PREREG_v5's two-start sentence prints its incomplete form, with a note on stderr;
  - C55 (8): the budget sentence's clause "so its cost at 60 trees depends on the budget" prints only when W at B60 is
    H on at least one factorial setting, in C46 (4)'s and C47 (5)'s forms alike;
  - PREREG_v6 6 (d) with C54 (2) and C55 (3): \\nFxConclMild carries 6 (d)'s sentence when the abstract would exceed
    250 words with it (the unregistered words counted from --abstract-tex, default publications/ecir/main.tex; then
    \\nFxAbstractMild is empty and \\nFxAbstractPointer prints); \\nFxWordsAbstractFree / Registered / Total.
PREREG_v8 (2026-09-26, after opening 1) and PREREG_v9 (2026-09-27, after the openings of C60 and C65): the twin started
at the weighted prior (N0) at W0's registered cells, on the four benchmarks (v8: mulan_<ds>_n0_{b60,bstar}_factorial.json,
--with-v8) and on Santander LightGBM (v9: santander_lgbm_n0_{b60,bstar}_factorial.json, --with-v9); one same-start table
(SAME_START_CELLS) drives the "W0 vs N0" column group of Table 2, the "twin N0" rows of Supp. Table S-F and its
continuation, the S8 sentences (\\nFxVeightNzero..., \\nFxVnineNzero...), the same-start clauses and the counts by dataset
(\\nFxNSameStartSettings ...). A plan whose files are absent is in force with its flag and prints as pending.

  python scripts/make_factorial_display.py --in <dir with *_factorial.json> --out <dir>
  python scripts/make_factorial_display.py --mock clean --out <dir>     # synthetic, for page-fit measurement
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import re
import statistics
import sys
import tempfile
from collections.abc import Callable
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
# PREREG_v5 (b): Instacart's W cell is analysed on its own (factorial_analysis.py --setting instacart_w, fixed mode, arm w
# against the same twin) and written to <in>/instacart_w_factorial.json; load_results grafts it onto Instacart's
# analysis as arm "w" (merge_instacart_w), so that C51 (2)'s condition and PREREG_v5's two-start sentence can be filled
INSTACART_W = "instacart_w"
ALL_SETTINGS = (*SETTINGS, INSTACART)
# PREREG_v5: the optional seventh factorial setting, after enron; present only when its analysis file is
BOOKMARKS = Setting("mulan_bookmarks", "bookmarks", "Bookmarks", "lgbm")
KNOWN_SETTINGS = (*SETTINGS, BOOKMARKS, INSTACART)  # every file load_results looks for, in the plan's order
PLAN_V5 = "prereg/PREREG_v5_factorial.md"
SANTANDER_KEYS = ("santander_lgbm", "santander_xgb")
# PREREG_v6, read only when their files exist: (a) the milder weight sqrt(n_neg/n_pos), arms Wh / W0h playing W / W0
# against PREREG_v4's twin on five settings (<setting>_mild_factorial.json, factorial_analysis.py --arms wh,w0h), and
# (b) Instacart's W0 against N0, the twin started at the same point (instacart_n0_factorial.json, fixed mode)
PLAN_V6 = "prereg/PREREG_v6_factorial.md"
MILD_SETTINGS = ("santander_lgbm", "mulan_corel5k", "mulan_bibtex", "mulan_corel16k", "mulan_enron")
MILD_SUFFIX = "_mild"
N0_SETTING = "instacart_n0"
MILD_KEY, N0_KEY = "_mild", "_instacart_n0"  # their cells, beside the settings' in collect()'s dict


@dataclass(frozen=True)
class Layout:
    """What an output shows: the factorial settings (the six of PREREG_v4, bookmarks after enron when present) and
    Instacart's fixed-cell arms (W0; W beside it under PREREG_v5)."""

    settings: tuple[Setting, ...] = SETTINGS
    ic_arms: tuple[str, ...] = ("w0",)

    @property
    def all(self) -> tuple[Setting, ...]:
        return (*self.settings, INSTACART)

    @property
    def benchmarks(self) -> tuple[Setting, ...]:
        return tuple(s for s in self.settings if s.key.startswith("mulan_"))

    @property
    def v5(self) -> bool:
        return BOOKMARKS in self.settings or "w" in self.ic_arms


def layout_of(results: dict, instacart_w: bool = False) -> Layout:
    """From the loaded results: bookmarks when its key is there; Instacart's W when its analysis holds arm w."""
    ic = results.get(INSTACART.key)
    has_w = instacart_w or (ic is not None and "w" in ic.get("summaries", {}).get(FIXED, {}))
    return Layout(tuple(s for s in (*SETTINGS, BOOKMARKS) if s.key in results), ("w", "w0") if has_w else ("w0",))


def layout_of_cells(cells: dict) -> Layout:
    ic = cells[INSTACART.key]
    return Layout(tuple(s for s in (*SETTINGS, BOOKMARKS) if s.key in cells), tuple(a for a in ("w", "w0") if (a, FIXED, PRIMARY, "map") in ic))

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
# PREREG_v5 section 6 (draft): with Instacart's W cell, ONE sentence for both starts, the C45 predicates in the slots
INSTACART_V5_TEMPLATE = "On Instacart, uncapped with 60 trees, from the default start the weighted arm {pw}; started at its weighted prior it {pw0}"

# ---- C46 (deviations row, 2026-09-25): group names, interpretive sentences, the recipe ---------------------------------
SANTANDER_GROUP = "both Santander learners"
NUMBER_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight"}
INTERP_BUDGET_ALL_H = "Choosing each arm's cap and training budget on validation did not remove the default-start weight's cost."
INTERP_BUDGET_NONE_H_BASE = ("With its cap and training budget chosen on validation, the default-start weight trailed its twin by more than the "
                             "margin at the median in no setting")
# C55 (8): the clause presupposes a cost at 60 trees, so it prints only when W at B60 is H (R1 or R4 on MAP@7) on at
# least one factorial setting; otherwise the sentence ends at "in no setting" (the C47 (5) form likewise)
INTERP_BUDGET_COST = ", so its cost at 60 trees depends on the budget"
INTERP_BUDGET_NONE_H = INTERP_BUDGET_NONE_H_BASE + INTERP_BUDGET_COST + "."  # C46 (4)'s registered form, with the clause
INTERP_BUDGET_SOME_H = ("With its cap and training budget chosen on validation, the default-start weight still trailed its twin by more "
                        "than the margin at the median on {h}")  # + INTERP_NOT_ON (others) + INTERP_TOO_FEW (incomplete) + "."
INTERP_NOT_ON = ", and not on {others}"
INTERP_TOO_FEW = ", and was analysed in too few draws on {settings}"  # C47 (5): incomplete settings, never among "the others"
INTERP_BUDGET_NONE_ANALYSED_BASE = ("With its cap and training budget chosen on validation, the default-start weight trailed its twin by more than "
                                    "the margin at the median in no analysed setting")  # C47 (5): + INTERP_TOO_FEW + "."
INTERP_BUDGET_NONE_ANALYSED = INTERP_BUDGET_NONE_ANALYSED_BASE + INTERP_TOO_FEW + "."  # C47 (5)'s form without the C55 (8) clause
INTERP_START_P = "From its weighted prior the weight led its twin on {p}."
INTERP_START_DEPENDS = "Whether a class weight pays therefore depends on where the booster starts."
INTERP_START_ALL_E = "From its weighted prior the weight neither led nor trailed its twin by more than the margin in any setting."
INTERP_START_ALL_H = "Even from its weighted prior the weight trailed its twin by more than the margin at the median in every setting."
INTERP_START_OTHER = "From its weighted prior the weight led its twin in no setting, and the outcome varied by setting."
INTERP_UTIL_RARE_ONLY = ("On {s}, from its weighted prior, the weight trailed its twin by more than the margin at the median on "
                         "rare-tercile recall@7 but not on MAP@7.")
INTERP_UTIL_MAP_ONLY = ("On {s}, from its weighted prior, the weight trailed its twin by more than the margin at the median on MAP@7 "
                        "but not on rare-tercile recall@7.")
RECIPE_RULE = ("Keep the weight only if it beats its twin on one utility fixed in advance and is within the margin or ahead "
               "on the other; otherwise keep the twin.")

# ---- C47 (proposed 2026-09-25): the composition of the abstract ---------------------------------------------------------
RARE_SHORT_SAME = "On rare-tercile recall@7 the same held."
RARE_SHORT_EXCEPT = "On rare-tercile recall@7 the same held, except that {parts}."
RARE_SHORT_PART = {  # the headline's parts (PART_TEMPLATE), lower-cased at the start, for the parts whose rare-label sentence differs
    part: tpl[:1].lower() + tpl[1:] for part, tpl in PART_TEMPLATE.items()
}  # "from the default start with a fixed 60-tree budget the weighted arm", "with its cap ...", "started at its weighted prior it"
LED = "led its twin"  # a W0-at-B* predicate that starts with it meets the override (R2, and R5 with every draw below 0)
ABSTRACT_BLOCK = (CLAIM, CLAIM + "Ic", "RareShort", "OverrideWzeroLead")  # C47: the macros the abstract prints

# ---- C49 (2026-09-25): the registered keep-weight rule (C46 (5)) applied to the primary categories ----------------------
# per setting and start at B* (Instacart: its fixed cell, W0, and W under PREREG_v5): "kept" if one utility is R2 and
# the other R2 or R3; "undecided" if either utility is incomplete; otherwise the twin is kept ("twin")
# the parenthesis as corrected by C50 (proposed 2026-09-25; C49's gloss "beat the twin on MAP@7 or rare-label recall,
# stay within the margin on the other" wrongly excluded a lead on the other utility, which the rule keeps)
KEEP_RULE = "(lead on MAP@7 or rare-label recall, and lead or stay within the margin on the other)"
# C51 (4): the sentence in two clauses, one per start; each clause's predicate in C53's forms (keep_clauses), subject
# "the rule" in the first clause and "it" in the second
KEEP_VERDICT = "Under the registered rule {rule}, from the default start the rule {w}; from the weighted prior it {w0}."
KEEP_VERDICT_SHORT = "Under the registered rule, from the default start the rule {w}; from the weighted prior it {w0}."
# C53: K kept, T twin, U undecided, over the settings that have a comparison from that start (Instacart from both)
KEEP_TWIN_ALL = "keeps the twin in every setting"  # U empty, K empty
KEEP_WEIGHT_ALL = "keeps the weight in every setting"  # U empty, T empty
KEEP_SOME = "keeps the weight on {k} and the twin elsewhere"  # U empty, otherwise
KEEP_UNDECIDED_ALL = "is undecided in every setting"  # K and T empty
KEEP_UNDECIDED = ", and it is undecided on {u}"  # U not empty: "keeps the weight on {K} and the twin on {T}" + this
KEEP_BUDGET = "Bstar"  # the budget the recipe prescribes (cap and trees chosen on validation)
# the "kept" column: one cell "a/b", a for the default start and b for the weighted-prior start: the kept arm's name
# (C51 (4): W in the default-start slot, W0 in the weighted-prior slot), N (the twin is kept), ? (undecided) or an en
# dash (no such comparison: Instacart's default start under PREREG_v4); body table: B* rows and Instacart's row only.
# The cell is set in \scriptsize so that both tables keep their width (the body table is within 3% of the LNCS text
# width without it).
KEEP_MARK = {"twin": "N", "undecided": "?"}
KEEP_ARM_MARK = {"w": "W", "w0": "W0"}
MILD_ARM_MARK = KEEP_ARM_MARK  # PREREG_v6 (a): the milder weight's kept column prints C51 (4)'s marks (W, W0, N)
NO_COMPARISON = r"\mbox{--}"

# ---- PREREG_v6 section 6 (draft of 2026-09-25) --------------------------------------------------------------------------
MILD_WEIGHT_TEX = r"$\sqrt{n_-/n_+}$"
_MW = MILD_WEIGHT_TEX.replace("{", "{{").replace("}", "}}")  # inside str.format templates
MILD_KEEP = ("With the milder weight " + _MW + " (Santander LightGBM and the four benchmarks), from the default start "
             "the rule {w}; from the weighted prior it {w0}.")  # (a), Section 6, after the sentence for W and W0; C53's forms
MILD_LEAD_HEAD = "With the milder weight the weighted arm led its twin in every draw "  # (a), printed once before the R2 groups
MILD_LEAD = "on {utility} {start} at {budget} on {s}"  # (a), each R2 group; groups joined by "; "
MILD_UTILITY = {"map": "MAP@7", "rare": "rare-tercile recall@7"}
MILD_START = {"w": "from the default start", "w0": "from its weighted prior"}
ABSTRACT_MILD_SAME = "The milder weight " + MILD_WEIGHT_TEX + ", run on five of these settings, gave the same verdicts there."  # (d)
ABSTRACT_MILD_DIFF = "With the milder weight " + _MW + " (five settings), from the default start the rule {w}; from the weighted prior it {w0}."
IC_N0_TEMPLATE = "On Instacart, with both arms started at the weighted arm's prior, the weighted arm {p}."  # (b)
IC_N0_RARE_TEMPLATE = "On Instacart's rare-tercile recall@7, with both arms started at the weighted arm's prior, the weighted arm {p}."
IC_N0_TWIN = "a twin also started at that prior"  # C54 (1): the twin of the clause, named apart from "its twin"
IC_N0_START = "; on Instacart it {p}"  # PREREG_v6 (c) as worded by C54 (1): ends the start sentence's first sentence
IC_N0_INCOMPLETE = "; on Instacart its comparison with " + IC_N0_TWIN + " was analysed in too few draws"

# ---- PREREG_v8 (registered 2026-09-26 23:38 UTC, after opening 1 and before any Santander XGBoost or Santander milder-weight
# result was read): the twin started at the weighted prior (N0) on the four benchmarks, at W0's registered cells, or at cap 2
# with W0's trees where W0's cap is below 2 (a "moved" cell). Read only when its analysis files exist (or with --with-v8, as
# pending: every cell incomplete), eight files mulan_<ds>_n0_{b60,bstar}_factorial.json (factorial_analysis.py's fixed mode,
# W0 against N0 at one comparison cell each). Implemented on synthetic mocks before any N0 output is opened (plan section 8).
PLAN_V8 = "prereg/PREREG_v8_factorial.md"
# ---- PREREG_v9 (registered 2026-09-27 03:13 UTC, after the openings of C60 and C65 and before any Santander XGBoost or Santander
# milder-weight result was read): the same twin (N0) on Santander LightGBM, the primary setting, at W0's registered cells (cap 5 at
# 60 trees; uncapped at 600 trees; both caps 2 or more, so no cell moves), two files santander_lgbm_n0_{b60,bstar}_factorial.json
# with N0's configurations in their own root (outputs_factorial_lgbm_v9). PREREG_v8 section 6 applies with Santander LightGBM
# added to its settings (plan section 6): the same column group, S8 items labelled "PREREG_v9 6 (b)", the same-start clauses,
# the counts by dataset and Table S-F rows. In force when either file exists or with --with-v9 (pending: incomplete).
# Implemented on synthetic mocks before any output of PREREG_v9 is opened (plan section 8).
PLAN_V9 = "prereg/PREREG_v9_factorial.md"
# The same-start table: one entry per setting with a registered twin started at the weighted prior at fixed cells (PREREG_v8's
# four benchmarks, PREREG_v9's Santander LightGBM), in the plan's order (Santander first); cells[V8_KEY] holds those in force.
V8_KEY = "_v8"  # cells[V8_KEY] = {same-start setting key: {cell tag: {("w0", FIXED, PRIMARY, metric): Cell}}}
V8_BENCHMARKS = ("mulan_corel5k", "mulan_bibtex", "mulan_corel16k", "mulan_enron")  # PREREG_v8 section 2, in the plan's order
V9_SETTINGS = ("santander_lgbm",)  # PREREG_v9 section 2
SAME_START_SETTINGS = (*V9_SETTINGS, *V8_BENCHMARKS)  # the settings with a registered same-start twin at fixed cells, Santander first
SAME_START_PLAN = {**{k: PLAN_V9 for k in V9_SETTINGS}, **{k: PLAN_V8 for k in V8_BENCHMARKS}}  # which plan registers each setting's cells
PLAN_SETTINGS = {PLAN_V8: V8_BENCHMARKS, PLAN_V9: V9_SETTINGS}
PLAN_STEM = {PLAN_V8: "Veight", PLAN_V9: "Vnine"}  # the macro stems: \nFxVeightNzero..., \nFx<Tag>VnineNzero<Cell>...
PLAN_SHORT = {PLAN_V8: "v8", PLAN_V9: "v9"}
V8_LAYOUT = Layout(tuple(s for s in SETTINGS if s.key in V8_BENCHMARKS), ())  # group names over the four ("the four benchmarks")
V8_TAGS = ("b60", "bstar")  # the two comparison cells per setting: the B60 cell first, the B* cell second
V8_TAG_TEX = {"b60": "B60", "bstar": r"B$^{*}$"}
V8_TAG_MACRO = {"b60": "Bsixty", "bstar": "Bstar"}
# The plans' section 2 tables, authoritative for the cells and for the "moved" mark: per setting and budget W0's registered cell
# (cap, trees), which the PREREG_v4 file's selection must show, and the comparison cell, which the analysis file must record;
# the two differ exactly where W0's cap is below 2 (then both arms are compared at cap 2 with W0's trees: "moved"; PREREG_v8
# only). Santander LightGBM (PREREG_v9): B60 = cap 5 at 60 trees, B* = uncapped at 600 trees, W0's own cells, no move.
SAME_START_CELLS: dict[str, dict[str, dict[str, tuple[str, int]]]] = {
    "santander_lgbm": {"b60": {"w0": ("5", 60), "cell": ("5", 60)}, "bstar": {"w0": ("inf", 600), "cell": ("inf", 600)}},
    "mulan_corel5k": {"b60": {"w0": ("inf", 60), "cell": ("inf", 60)}, "bstar": {"w0": ("5", 600), "cell": ("5", 600)}},
    "mulan_bibtex": {"b60": {"w0": ("1", 60), "cell": ("2", 60)}, "bstar": {"w0": ("0.7", 180), "cell": ("2", 180)}},
    "mulan_corel16k": {"b60": {"w0": ("inf", 60), "cell": ("inf", 60)}, "bstar": {"w0": ("1", 600), "cell": ("2", 600)}},
    "mulan_enron": {"b60": {"w0": ("5", 60), "cell": ("5", 60)}, "bstar": {"w0": ("0.7", 300), "cell": ("2", 300)}},
}
V8_CELLS = SAME_START_CELLS  # the name the PREREG_v8 code and its tests use; one table, no parallel copy
# N0's own output root as the analysis records the twin's cell (<root>/fx_n0_c<cap>_{draw}): PREREG_v8 section 2, "<ds>" per
# benchmark (v8_ds); PREREG_v9 section 2, outputs_factorial_lgbm_v9 on Santander LightGBM
N0_ROOT = {"santander_lgbm": "outputs_factorial_lgbm_v9"}
V8_MOVED_NOTE = " (at cap 2)"  # 6 (b), (c): directly after a moved setting's name and before its "(n = k)"
V8_MOVED_GROUP = "{s} at cap 2"  # 6 (b): "({S} at cap 2)" after a group name ("the four benchmarks (bibtex, corel16k and enron at cap 2)")
# 6 (b): Supp. S8, after PREREG_v6 6 (b)'s Instacart sentences, labelled "PREREG_v8 6 (b)"; {p} over the four benchmarks in C45's
# predicate forms, grouped as predicate_statement() prints them; the B* pair first, then the B60 pair
_V8_TAG_FMT = {tag: t.replace("{", "{{").replace("}", "}}") for tag, t in V8_TAG_TEX.items()}  # inside str.format templates
V8_TEMPLATE = {tag: "With both arms started at the weighted arm's prior, at the " + _V8_TAG_FMT[tag] + " comparison cells the weighted arm {p}." for tag in V8_TAGS}
V8_RARE_TEMPLATE = {tag: "On rare-tercile recall@7, with both arms started at the weighted arm's prior, at the " + _V8_TAG_FMT[tag] + " comparison cells the weighted arm {p}."
                    for tag in V8_TAGS}
# PREREG_v9 6 (b): Supp. S8, after PREREG_v6 6 (b)'s Instacart sentences and before PREREG_v8 6 (b)'s, labelled "PREREG_v9 6 (b)":
# the B* pair first, then the B60 pair; {p} C45's predicate of the one setting with its "(n = k)" after it (printed(), as
# PREREG_v6 6 (b)'s Instacart sentences carry theirs; the plan: "(n = k)" after the sentence); {name} the setting as the sentences name it
V9_TEMPLATE = {tag: "With both arms started at the weighted arm's prior, on {name} at the " + _V8_TAG_FMT[tag] + " comparison cell the weighted arm {p}." for tag in V8_TAGS}
V9_RARE_TEMPLATE = {tag: "On rare-tercile recall@7, with both arms started at the weighted arm's prior, on {name} at the " + _V8_TAG_FMT[tag]
                    + " comparison cell the weighted arm {p}." for tag in V8_TAGS}
# 6 (c) as worded by C54 (1), extended from Instacart to the four benchmarks: one clause "; on {S} it {p'}" at the end of the
# start sentence's first sentence, over the settings it names that have a twin started at the weighted arm's prior (the
# benchmarks at their B* comparison cell, Instacart at its cell, Instacart last), grouped as predicate_statement(every=False)
# groups them (one "on {S} it {p'}" per printed predicate, the groups joined as its clauses are); a setting whose comparison is
# incomplete takes C54 (1)'s incomplete form.
SAME_START_CLAUSE = "on {s} it {p}"
SAME_START_INCOMPLETE = "on {s} its comparison with " + IC_N0_TWIN + " was analysed in too few draws"
# C63 (1): in the abstract the same clause is attached to the keep-weight sentence's weighted-prior clause, for the settings on
# which that clause keeps the weight and which have a twin started at the weighted arm's prior, in the form C63 quotes ("; on
# {S}, with both arms started there, the weight {p}"), the predicate as C54 (1) words it (the twin named apart from "its twin")
SAME_START_ABSTRACT_CLAUSE = "on {s}, with both arms started there, the weight {p}"
V8_COLUMN_HEAD = "W0 vs N0"  # 6 (a): the column group's title (C55 (1) (f)'s name), after the weighted-prior-start columns
V8_C2_MARK = r"\textsuperscript{c2}"  # 6 (a): on a moved cell, before its "(k)"
CAT_TABLE_C2_KEY = "c2: both arms at cap 2 with W0's trees (W0's own cap is below 2, where a label's first tree can revert to its prior)"  # 6 (a), verbatim
V8_ROW_LABEL = "{name}, twin N0"  # Supp. Table S-F: one row per comparison cell, after Instacart's
V8_MEANS_TABLE = "tab_factorial_n0_means_supp.tex"  # 6 (a), (g): N0's calibrated means print in the supplement, not in the body
# 6 (e): the counts Section 6's confound paragraph states (by dataset: Santander counts once, as the plan counts "seven settings")
SANTANDER_DATASET = "Santander"

# ---- C50 (proposed 2026-09-25): the abstract's interpretive sentence, its override, and its word count -----------------
ABSTRACT_INTERP_LEAD = "On MAP@7, "  # + the C46 (4) budget sentence (first letter lower-cased) + ", and " + the start sentence
ABSTRACT_TAIL = "Every primary factorial comparison is tabulated in the paper."  # the fixed sentence C50's word count ends with
ABSTRACT_C50 = ("AbstractInterp", "AbstractOverride", "KeepVerdict")  # + ABSTRACT_TAIL
# PREREG_v6 section 6 (d) with C54 (2) and C55 (3): the abstract stays within 250 words; when it would exceed them with
# 6 (d)'s sentence, that sentence leaves the abstract (C50 (d)'s fixed sentence prints in its place) and prints in the
# Conclusion (\nFxConclMild), not again in Section 6. The abstract's unregistered words are counted from the .tex source
# (abstract_free_words); the registered block is AbstractInterp, AbstractOverride, KeepVerdict and 6 (d)'s sentence.
ABSTRACT_WORD_LIMIT = 250
# C63 (1) (2026-09-27, after opening 1; print locations only): the abstract prints, after its unregistered opening, the
# keep-weight sentence with the same-start clause attached to its weighted-prior clause (KeepVerdictSameStart), then PREREG_v6
# 6 (d)'s sentence or its fallback (AbstractMild / AbstractPointer); the budget and start sentences (AbstractInterp) and the
# override (AbstractOverride) leave the abstract. The 6 (d) fallback and the word counts read this block.
ABSTRACT_C63 = ("KeepVerdictSameStart",)
# C60 (8): when the registered sentences alone leave no room under 250 words, the abstract prints them in full with the
# shortest free opening and exceeds 250; only unregistered text is ever shortened (C47 (4)). The shortest free opening the
# author has used is the 69-word opening of the opening-1 build (2026-09-27); an abstract over 250 words whose free opening is
# longer than that is a gate failure (shorten the opening), one whose free opening is at or below it is the permitted overflow,
# and the Limitations' registration paragraph then prints ABSTRACT_OVERFLOW_NOTE (\nFxAbstractOverflowNote; empty otherwise).
ABSTRACT_FREE_MIN_WORDS = 69
ABSTRACT_OVERFLOW_NOTE = ("The abstract exceeds 250 words because its registered sentences alone leave no room under that limit; "
                          "only its unregistered opening was shortened.")
FORBIDDEN_WORDS = ("causes", "explains", "is responsible for", "never", "free", "replication", "at least one setting",
                   "significant", "confirmed", "equivalent")  # section 6 and, for R3, section 5

# ---- the verdict glyphs (fig_factorial_verdicts_ecir, and the category boxes of fig_factorial_*_ecir) ----------------
# Words instead of the codes R1-R5 (readers of the category table could not decode them), each on a fill that stays
# distinct in greyscale. One glyph per printed wording (wording(): the code, R5 split by the signs of its draws, C45):
# the word says who led in every draw ("twin", "weight"; "≈" within the margin, "mixed" both signs, "few" too few
# draws), the fill says how the registered rule classed it: R1 black and R4 grey ("twin"), R3 light grey, R2 a solid
# outline ("weight"), every R5 a dashed outline (its median within the margin when every draw has one sign), incomplete
# hatched. A glyph never says more than its category. The key prints each code beside its glyph; the definitions are
# Section 6's. Every text of the display figures is FIG_PT or larger (7 pt at the LNCS text width).
FIG_PT = 7.0


@dataclass(frozen=True)
class Glyph:
    label: str  # the printed word
    face: str  # fill colour (greyscale)
    text: str = "#000000"  # colour of the word
    edge: str = "none"  # outline colour
    lw: float = 0.0  # outline width, pt
    ls: str = "solid"  # outline style
    hatch: str | None = None  # hatch pattern (drawn in `edge` colour)
    bold: bool = False
    code: str = ""  # what the key prints beside it


_DASHED = {"face": "#FFFFFF", "edge": "#4D4D4D", "lw": 0.6, "ls": (0, (2.0, 1.2))}
GLYPH = {
    "R1": Glyph("twin", "#1A1A1A", "#FFFFFF", bold=True, code="R1"),
    "R4": Glyph("twin", "#8C8C8C", "#FFFFFF", code="R4"),
    "R3": Glyph("≈", "#D6D6D6", code="R3"),
    "R2": Glyph("weight", "#FFFFFF", edge="#000000", lw=0.9, code="R2"),
    "R5+": Glyph("twin", **_DASHED, code="R5"),
    "R5": Glyph("mixed", **_DASHED, code="R5"),
    "R5-": Glyph("weight", **_DASHED, code="R5"),
    "incomplete": Glyph("few", "#FFFFFF", "#595959", edge="#B3B3B3", hatch="//////", code="< 3 draws"),
}
# the kept verdict (C49 / C51 (4)) as the weight's fate: "keep" where the rule keeps the weight (the marks W / W0),
# "drop" where it keeps the twin (N), "?" undecided; rounded boxes, so that the verdict column does not read as one more
# category column; the fills follow the categories' (outlined: the weight; black: the twin)
KEEP_GLYPH = {
    "kept": Glyph("keep", "#FFFFFF", edge="#000000", lw=0.9, code="weight kept"),
    "twin": Glyph("drop", "#1A1A1A", "#FFFFFF", code="twin kept"),
    "undecided": Glyph("?", "#FFFFFF", "#595959", edge="#B3B3B3", hatch="//////", code="undecided"),
}
NO_COMPARISON_TEXT = "–"  # an en dash: no such comparison
BUDGET_WORDS = {"B60": "60 trees (B60)", "Bstar": "tuned (B*)"}  # B60: cap tuned, 60 trees; B*: cap and trees tuned (no mathtext:
# a sub- or superscript would print below FIG_PT)
START_GROUP = {"w": "default start (W)", "w0": "weighted-prior start (W0)"}
REDUCED_KEY = "fewer than five draws"  # the corner mark of a cell analysed in 3 or 4 draws (the count: Supp. Table S-F)
# row labels: a setting named "<group> <member>" is drawn as a group row and an indented member (keeps the label column
# narrow enough for 7 pt text)
ROW_GROUPS = {"Santander LightGBM": ("Santander", "LightGBM"), "Santander XGBoost": ("Santander", "XGBoost")}


def glyph(c: Cell) -> Glyph:
    """The glyph of a cell: by its printed wording (the category code; R5 by the signs of its draws)."""
    return GLYPH[wording(c)]


def _reduced_mark(ax, x_right: float, y_top: float, g: Glyph, size: float = 3.2) -> None:
    """A small triangle in a box's upper right corner: the cell was analysed in fewer than five draws."""
    from matplotlib.patches import Polygon  # noqa: PLC0415

    col = "#FFFFFF" if g.text == "#FFFFFF" else "#000000"
    ax.add_patch(Polygon([(x_right, y_top), (x_right - size, y_top), (x_right, y_top - size)], closed=True, facecolor=col, edgecolor="none", zorder=6))


# ---- figure style: publications/shared/make_fig_capsel.py (Fig. 3) ------------------------------------------------
ORANGE, BLUE, GRAY = "#D55E00", "#0072B2", "#7F7F7F"
COLOUR = {"lgbm": ORANGE, "xgb": BLUE}
FS = {"base": FIG_PT, "note": FIG_PT, "small": FIG_PT}  # every text of the per-draw figures
FIG_WIDTH_IN = 4.8  # LNCS text width, 12.2 cm
ROW_PITCH_PT = 8.6  # one setting row (7 pt labels)
DRAW_OFFSETS = (0.32, 0.16, 0.0, -0.16, -0.32)  # h0 on top, in row units
INSTACART_GAP = 0.5  # extra rows between the six settings and Instacart
PANELS = (("w", "B60"), ("w", "Bstar"), ("w0", "B60"), ("w0", "Bstar"))
INSTACART_PANEL = ("w0", "B60")  # its fixed cell (60 trees) in the weighted-prior B60 panel (consistency audit 2026-09-25, fix 7)
IC_PANEL = {"w0": INSTACART_PANEL, "w": ("w", "B60")}  # PREREG_v5: W's cell (default start, 60 trees) in the default-start B60 panel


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
    ses: list[float] = field(default_factory=list)  # each draw's bootstrap SE of the difference (C46 (3))

    @property
    def code(self) -> str:
        return self.category.split(" ", 1)[0]

    @property
    def mean_se(self) -> float | None:
        """The mean within-draw bootstrap SE over the analysed draws (C46 (3)); None without a draw."""
        return sum(self.ses) / len(self.ses) if self.ses else None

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
    missing_se = [i for i in idx if blocks[i].get("boot_se") is None]
    if missing_se:
        raise SystemExit(f"refused: {res['setting']} {budget}/{arm}/{cmp}/{dkey}: no boot_se in draws {missing_se}")
    return Cell(cat, len(pts), idx, pts, ci95, sm.get("min"), sm.get("median"), sm.get("max"), int(sm.get("n_positive", 0)), [float(blocks[i]["boot_se"]) for i in idx])


def load_results(in_dir: Path | None, files: dict[str, Path], with_bookmarks: bool = False) -> tuple[dict[str, dict | None], dict[str, dict]]:
    """{setting: analysis output or None}, and {setting: {file, sha256}} of the files read. bookmarks (PREREG_v5) has
    a key only when its file exists, or as None with with_bookmarks."""
    out: dict[str, dict | None] = {}
    inputs: dict[str, dict] = {}
    for s in KNOWN_SETTINGS:
        p = files.get(s.key) or (in_dir / f"{s.key}_factorial.json" if in_dir else None)
        if p is None or not p.is_file():
            if s is not BOOKMARKS or with_bookmarks:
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
    # PREREG_v5 (b): Instacart's W cell, analysed on its own, grafted onto Instacart's analysis as arm "w"
    p = files.get(INSTACART_W) or (in_dir / f"{INSTACART_W}_factorial.json" if in_dir else None)
    if p is not None and p.is_file():
        raw = p.read_bytes()
        w = json.loads(raw.decode("utf-8"))
        if w.get("setting") != INSTACART_W or "summaries" not in w:
            raise SystemExit(f"refused: {p.name} holds setting {w.get('setting')!r} (expected {INSTACART_W!r}) or has no summaries")
        got = {"map": w["eps"]["map_at_k"], "rare": w["eps"]["rare_tercile_recall_at_k"]}
        if got != EPS:
            raise SystemExit(f"refused: {p.name} was analysed with margins {got}, the plan registers {EPS}")
        out[INSTACART.key] = merge_instacart_w(out.get(INSTACART.key), w, p.name)
        inputs[INSTACART_W] = {"file": p.name, "sha256": hashlib.sha256(raw).hexdigest()}
    return out, inputs


def merge_instacart_w(base: dict | None, w: dict, name: str = f"{INSTACART_W}_factorial.json") -> dict:
    """PREREG_v5 (b): the analysis of Instacart's W cell (fixed mode, arm w alone against the twin) grafted onto
    Instacart's W0 analysis (PREREG_v4, fixed mode) as its arm "w", so that the display reads both starts from one
    result: the summaries, per-draw blocks, compared cells, secondary metrics, sign agreement and full-data reference
    of arm w. Checks: the W file is a fixed-mode analysis of arm w alone, against the same twin template, on the same
    draws, and where both files record the twin's array hashes they agree. Without a W0 analysis the W file stands in
    for Instacart's (its W0 slots are then incomplete). The merge is recorded under "merged_from"."""
    cc = w.get("compared_cells", {}).get(FIXED, {})
    if w.get("mode") != "fixed" or list(cc) != ["w"] or "own" not in cc["w"]:
        raise SystemExit(f"refused: {name}: Instacart's W cell is analysed in the fixed mode, arm w alone against the twin")
    if base is None:
        out = copy.deepcopy(w)
        out["setting"] = INSTACART.key
        out["merged_from"] = {INSTACART_W: {"file": name, "note": "no W0 analysis: the W file stands in for Instacart's; its W0 slots are incomplete"}}
        return out
    if base.get("mode") != "fixed" or "w0" not in base.get("compared_cells", {}).get(FIXED, {}):
        raise SystemExit(f"refused: {name}: Instacart's W0 analysis is not a fixed-mode analysis holding arm w0")
    twin_b = base["compared_cells"][FIXED]["w0"]["own"]["twin"]
    twin_w = cc["w"]["own"]["twin"]
    if twin_w != twin_b:
        raise SystemExit(f"refused: {name}: its twin {twin_w!r} differs from Instacart's {twin_b!r}")
    if list(w.get("draws", [])) != list(base.get("draws", [])):
        raise SystemExit(f"refused: {name}: draws {w.get('draws')} differ from Instacart's {base.get('draws')}")
    hb, hw = base.get("inputs", {}).get("arrays_content_sha256", {}), w.get("inputs", {}).get("arrays_content_sha256", {})
    differ = sorted(k for k in hb.keys() & hw.keys() if hb[k] != hw[k])
    if differ:
        raise SystemExit(f"refused: {name}: the twin arrays differ from Instacart's ({', '.join(differ)})")
    out = copy.deepcopy(base)
    out["summaries"].setdefault(FIXED, {})["w"] = copy.deepcopy(w["summaries"][FIXED]["w"])
    for d in out["draws"]:
        blk = w.get("per_draw", {}).get(d, {}).get(FIXED, {}).get("w")
        if blk is not None:
            out.setdefault("per_draw", {}).setdefault(d, {}).setdefault(FIXED, {})["w"] = copy.deepcopy(blk)
    out["compared_cells"][FIXED]["w"] = copy.deepcopy(cc["w"])
    for key in ("fixed_cells", "fixed_reference"):
        if isinstance(w.get(key), dict) and "w" in w[key] and isinstance(out.get(key), dict):
            out[key]["w"] = w[key]["w"]
    for key in ("secondary_metrics", ):
        by = w.get(key, {}).get("by_comparison", {}).get(FIXED, {}).get("w")
        if by is not None:
            out.setdefault(key, {}).setdefault("by_comparison", {}).setdefault(FIXED, {})["w"] = copy.deepcopy(by)
    sa = w.get("sign_agreement", {}).get(FIXED, {}).get("w")
    if sa is not None:
        out.setdefault("sign_agreement", {}).setdefault(FIXED, {})["w"] = copy.deepcopy(sa)
    ref = w.get("full_data_reference", {}).get(FIXED, {}).get("w") if isinstance(w.get("full_data_reference"), dict) else None
    if ref is not None:
        out.setdefault("full_data_reference", {}).setdefault(FIXED, {})["w"] = copy.deepcopy(ref)
    if isinstance(out.get("arms"), dict) and "w" not in out["arms"].get("weighted", []):
        out["arms"]["weighted"] = ["w", *out["arms"].get("weighted", [])]
    out["missing_cells"] = [*out.get("missing_cells", []), *(f"{INSTACART_W}: {m}" for m in w.get("missing_cells", []))]
    out["merged_from"] = {INSTACART_W: {"file": name, "twin": twin_w, "draws": list(w["draws"])}}
    return out


def split_instacart_w(res: dict) -> tuple[dict, dict]:
    """The inverse of merge_instacart_w, for the synthetic mocks: a fixed-mode Instacart analysis holding arms w and
    w0 split into Instacart's W0 analysis and PREREG_v5 (b)'s W analysis (setting instacart_w)."""
    def keep(arm: str, setting: str) -> dict:
        r = copy.deepcopy(res)
        r["setting"] = setting
        other = "w0" if arm == "w" else "w"
        for key in ("summaries", "compared_cells", "sign_agreement"):
            r[key][FIXED].pop(other, None)
        for d in r["draws"]:
            r["per_draw"].get(d, {}).get(FIXED, {}).pop(other, None)
        for key in ("fixed_cells", "fixed_reference"):
            if isinstance(r.get(key), dict):
                r[key].pop(other, None)
        r["secondary_metrics"]["by_comparison"][FIXED].pop(other, None)
        if isinstance(r.get("full_data_reference"), dict) and FIXED in r["full_data_reference"]:
            r["full_data_reference"][FIXED].pop(other, None)
        r["arms"]["weighted"] = [arm]
        r["decisions"] = [x for x in r.get("decisions", []) if x.get("arm", arm) == arm]
        return r

    return keep("w0", INSTACART.key), keep("w", INSTACART_W)


def load_v6(in_dir: Path | None, files: dict[str, Path]) -> tuple[dict, dict[str, dict]]:
    """PREREG_v6's analysis outputs: {"mild": {setting: output or None} (all five when any file exists, else None),
    "n0": output or None}, and {name: {file, sha256}}. Each file is checked: its setting name, its mode, the margins,
    and who played the roles (the milder weight: fx_wh / fx_w0h against fx_n; N0: fx_w0 against fx_n0)."""
    def read(name: str) -> tuple[dict | None, dict | None]:
        p = files.get(name) or (in_dir / f"{name}_factorial.json" if in_dir else None)
        if p is None or not p.is_file():
            return None, None
        raw = p.read_bytes()
        res = json.loads(raw.decode("utf-8"))
        if res.get("setting") != name or "summaries" not in res:
            raise SystemExit(f"refused: {p.name} holds setting {res.get('setting')!r} (expected {name!r}) or has no summaries")
        if {"map": res["eps"]["map_at_k"], "rare": res["eps"]["rare_tercile_recall_at_k"]} != EPS:
            raise SystemExit(f"refused: {p.name} was not analysed with the registered margins {EPS}")
        return res, {"file": p.name, "sha256": hashlib.sha256(raw).hexdigest()}

    inputs: dict[str, dict] = {}
    mild: dict[str, dict | None] = {}
    for key in MILD_SETTINGS:
        res, rec = read(key + MILD_SUFFIX)
        if res is not None:
            roles = res.get("arm_configs", {})
            if res.get("mode") == "fixed" or roles.get("w") != "fx_wh_c{cap}_{draw}" or roles.get("w0") != "fx_w0h_c{cap}_{draw}" or roles.get("n") != "fx_n_c{cap}_{draw}":
                raise SystemExit(f"refused: {rec['file']}: the milder weight is analysed in the selection mode with --arms wh,w0h against fx_n")
            inputs[key + MILD_SUFFIX] = rec
        mild[key] = res
    n0, rec = read(N0_SETTING)
    if n0 is not None:
        cc = n0.get("compared_cells", {}).get(FIXED, {})
        if n0.get("mode") != "fixed" or list(cc) != ["w0"] or cc["w0"]["own"] != {"weighted": "fx_w0_cinf_{draw}", "twin": "fx_n0_cinf_{draw}"}:
            raise SystemExit(f"refused: {rec['file']}: N0 is analysed in the fixed mode, W0 (fx_w0_cinf) against N0 (fx_n0_cinf)")
        inputs[N0_SETTING] = rec
    return {"mild": mild if any(r is not None for r in mild.values()) else None, "n0": n0}, inputs


def v8_setting(key: str, tag: str) -> str:
    """The analysis --setting (and file stem) of one same-start comparison: mulan_<ds>_n0_b60 / _bstar (PREREG_v8),
    santander_lgbm_n0_b60 / _bstar (PREREG_v9)."""
    return f"{key}_n0_{tag}"


def v8_ds(key: str) -> str:
    """N0's own output root as ref_label records the twin's cell (<root>/fx_n0_c<cap>_{draw}): the dataset folder of the
    benchmark (PREREG_v8 section 2), outputs_factorial_lgbm_v9 on Santander LightGBM (PREREG_v9 section 2)."""
    return N0_ROOT.get(key, key.removeprefix("mulan_"))


def v8_moved(key: str, tag: str) -> bool:
    """Plan section 2: a comparison cell that is not W0's own cell (cap 2 with W0's trees, where W0's cap is below 2)."""
    c = SAME_START_CELLS[key][tag]
    return c["cell"] != c["w0"]


def v8_moved_keys(tag: str) -> frozenset[str]:
    return frozenset(k for k in SAME_START_SETTINGS if v8_moved(k, tag))


def v8_compared_cell(key: str, tag: str) -> dict[str, str]:
    """What the analysis file must record under compared_cells.fixed.w0.own (the fixed mode with --fixed-checkpoint)."""
    cap, t = SAME_START_CELLS[key][tag]["cell"]
    return {"weighted": f"fx_w0_c{cap}_{{draw}}/T{t}", "twin": f"{v8_ds(key)}/fx_n0_c{cap}_{{draw}}/T{t}"}


V8_FILES = tuple(v8_setting(k, tag) for k in V8_BENCHMARKS for tag in V8_TAGS)  # PREREG_v8's eight file stems, in the plan's order
V9_FILES = tuple(v8_setting(k, tag) for k in V9_SETTINGS for tag in V8_TAGS)  # PREREG_v9's two
SAME_START_FILES = (*V9_FILES, *V8_FILES)
PLAN_FILES = {PLAN_V8: V8_FILES, PLAN_V9: V9_FILES}


def same_start_keys(cells: dict) -> list[str]:
    """The same-start settings in force, in the plan's order (Santander LightGBM first, then the four benchmarks)."""
    return [k for k in SAME_START_SETTINGS if k in cells.get(V8_KEY, {})]


def same_start_settings(cells: dict) -> list[Setting]:
    return [s for s in SETTINGS if s.key in cells.get(V8_KEY, {})]


def plans_in_force(cells: dict) -> list[str]:
    """The plans whose same-start settings are in force, PREREG_v8 before PREREG_v9."""
    return [p for p in (PLAN_V8, PLAN_V9) if any(k in cells.get(V8_KEY, {}) for k in PLAN_SETTINGS[p])]


def load_v8(in_dir: Path | None, files: dict[str, Path], with_v8: bool = False, with_v9: bool = False) -> tuple[dict | None, dict[str, dict]]:
    """The same-start analysis outputs of PREREG_v8 (the four benchmarks, eight files) and PREREG_v9 (Santander LightGBM, two
    files): {setting key: {tag: output or None}} over the settings of the plans in force, else None; and {setting: {file,
    sha256}} of the files read. A plan is in force when any of its files exists or its flag is given (with_v8 / with_v9:
    every cell pending). Each file is checked: its setting name, the fixed mode with W0 alone against the twin arm, the
    registered margins, and that its compared cell is the plan's comparison cell (cap and trees of section 2's table, both
    arms' names, N0's root, the T<k> layout). An absent file is a pending comparison (its cells incomplete, printed like
    the other pending cells), never an error."""
    inputs: dict[str, dict] = {}
    read: dict[str, dict[str, dict | None]] = {k: {} for k in SAME_START_SETTINGS}
    for key in SAME_START_SETTINGS:
        plan = SAME_START_PLAN[key]
        for tag in V8_TAGS:
            name = v8_setting(key, tag)
            p = files.get(name) or (in_dir / f"{name}_factorial.json" if in_dir else None)
            if p is None or not p.is_file():
                read[key][tag] = None
                continue
            raw = p.read_bytes()
            res = json.loads(raw.decode("utf-8"))
            if res.get("setting") != name or "summaries" not in res:
                raise SystemExit(f"refused: {p.name} holds setting {res.get('setting')!r} (expected {name!r}) or has no summaries")
            if {"map": res["eps"]["map_at_k"], "rare": res["eps"]["rare_tercile_recall_at_k"]} != EPS:
                raise SystemExit(f"refused: {p.name} was not analysed with the registered margins {EPS}")
            cc = res.get("compared_cells", {}).get(FIXED, {})
            want = v8_compared_cell(key, tag)
            cap, t = SAME_START_CELLS[key][tag]["cell"]
            if res.get("mode") != "fixed" or res.get("arms") != {"weighted": ["w0"], "twin": TWIN} or list(cc) != ["w0"] or cc["w0"].get("own") != want \
                    or res.get("layout") != f"T{t}":
                raise SystemExit(f"refused: {p.name}: {plan} analyses W0 against N0 in the fixed mode at the plan's comparison cell "
                                 f"(cap {cap}, {t} trees: {want}, layout T{t}); the file records mode {res.get('mode')!r}, arms {res.get('arms')!r}, "
                                 f"cells {cc!r}, layout {res.get('layout')!r}")
            read[key][tag] = res
            inputs[name] = {"file": p.name, "sha256": hashlib.sha256(raw).hexdigest()}
    forced = {PLAN_V8: with_v8, PLAN_V9: with_v9}
    in_force = {p for p in PLAN_SETTINGS if forced[p] or any(read[k][tag] is not None for k in PLAN_SETTINGS[p] for tag in V8_TAGS)}
    out = {k: read[k] for k in SAME_START_SETTINGS if SAME_START_PLAN[k] in in_force}
    return (out if out else None), inputs


def check_v8_w0_cells(results: dict[str, dict | None], keys: tuple[str, ...] | list[str] = SAME_START_SETTINGS) -> None:
    """The PREREG_v4 files' W0 selections must be the cells the plans' section 2 tables call W0's registered cells (the table
    is authoritative; a different selection means a wrong or foreign file). A setting without a PREREG_v4 file is not
    checked; keys: the same-start settings to check (those in force)."""
    for key in keys:
        res = results.get(key)
        if res is None:
            continue
        for tag in V8_TAGS:
            sel = res.get("selection", {}).get("w0", {}).get({"b60": "B60", "bstar": "Bstar"}[tag])
            got = None if sel is None else (str(sel["cap"]), int(sel["checkpoint"]))
            if got != SAME_START_CELLS[key][tag]["w0"]:
                raise SystemExit(f"refused: {key}: W0's {tag} selection in the PREREG_v4 file is {got}, {SAME_START_PLAN[key]} section 2 registers "
                                 f"{SAME_START_CELLS[key][tag]['w0']}")


def collect_v8(v8: dict | None) -> dict:
    """The cells of the same-start outputs under V8_KEY: {setting key: {tag: {("w0", FIXED, PRIMARY, m): Cell}}} over the
    settings in force, an absent (pending) output giving incomplete cells; empty when neither plan is in force."""
    if v8 is None:
        return {}
    return {V8_KEY: {k: {tag: {("w0", FIXED, PRIMARY, m): read_cell(v8[k].get(tag), FIXED, "w0", PRIMARY, m) for m in METRIC_KEYS} for tag in V8_TAGS}
                     for k in SAME_START_SETTINGS if k in v8}}


def v8_cell(cells: dict, key: str, tag: str, m: str = "map") -> Cell | None:
    """W0 against N0 on a same-start setting at one comparison cell, or None when its plan is not in force."""
    return cells.get(V8_KEY, {}).get(key, {}).get(tag, {}).get(("w0", FIXED, PRIMARY, m))


def collect_v6(v6: dict | None) -> dict:
    """The cells of PREREG_v6's outputs under MILD_KEY ({setting: cells, W / W0 meaning Wh / W0h}) and N0_KEY (W0
    against N0 at the fixed cell), each only when its outputs exist."""
    out: dict = {}
    if v6 and v6.get("mild") is not None:
        out[MILD_KEY] = {k: {(a, b, c, m): read_cell(r, b, a, c, m) for a in ARMS for b in BUDGETS for c in CMPS for m in METRIC_KEYS} for k, r in v6["mild"].items()}
    if v6 and v6.get("n0") is not None:
        out[N0_KEY] = {("w0", FIXED, PRIMARY, m): read_cell(v6["n0"], FIXED, "w0", PRIMARY, m) for m in METRIC_KEYS}
    return out


def comparisons(s: Setting, lay: Layout | None = None) -> list[tuple[str, str, str]]:
    """(arm, budget, comparison) of a setting."""
    if s is INSTACART:
        return [(a, FIXED, PRIMARY) for a in (lay or Layout()).ic_arms]
    return [(a, b, c) for a in ARMS for b in BUDGETS for c in CMPS]


def collect(results: dict[str, dict | None], instacart_w: bool = False) -> dict:
    """{setting: {(arm, budget, cmp, metric): Cell}}"""
    lay = layout_of(results, instacart_w)
    return {s.key: {(a, b, c, m): read_cell(results.get(s.key), b, a, c, m) for a, b, c in comparisons(s, lay) for m in METRIC_KEYS} for s in lay.all}


def selection(res: dict | None, s: Setting, lay: Layout | None = None) -> dict[tuple[str, str], tuple[str, int] | None]:
    """{(arm, budget): (cap tag, trees)} on the full data; Instacart: the plan's fixed cell."""
    if s is INSTACART:
        def ran(a: str) -> bool:  # W (PREREG_v5) only when the analysis holds it
            return res is not None and (a != "w" or "w" in res.get("summaries", {}).get(FIXED, {}))

        return {(a, FIXED): (INSTACART_CELL if ran(a) else None) for a in (*(lay or Layout()).ic_arms, TWIN)}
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


Members = list[tuple[Setting, Cell]]


def names(members: Members) -> str:
    """The settings one by one, in the plan's order, each with its "(n = k)"."""
    return join_and([s.name + n_note(c) for s, c in members])


def group_names(members: Members, lay: Layout, moved: frozenset[str] = frozenset()) -> str:
    """C46 (1): "both Santander learners" for Santander LightGBM and XGBoost together; "the four benchmarks" (five with
    bookmarks) for all of them, "k of the four benchmarks (names)" for k >= 2 of them; a lone Santander learner, a lone
    benchmark and Instacart one by one. The members come in the plan's order (Santander, benchmarks, Instacart), and
    "(n = k)" follows a name, or the group's name as "(n = k on setting)".
    moved (PREREG_v8 6 (b), (c)): the settings compared at a moved cell: a setting named on its own gets " (at cap 2)"
    directly after its name, before its "(n = k)"; a benchmark group gets "({S} at cap 2)" naming its moved members, in
    the group's parenthesis before the "(n = k on setting)" notes ("the four benchmarks (bibtex, corel16k and enron at
    cap 2; n = 4 on enron)"; "two of the four benchmarks (corel5k and bibtex; bibtex at cap 2)")."""

    def notes(ms: Members) -> list[str]:
        return [f"n = {c.n} on {s.name}" for s, c in ms if c.reduced]

    def one(s: Setting, c: Cell) -> str:
        return s.name + (V8_MOVED_NOTE if s.key in moved else "") + n_note(c)

    def group_paren(ms: Members, names_part: str | None) -> str:
        inside = ([names_part] if names_part else []) + ([V8_MOVED_GROUP.format(s=join_and([s.name for s, _ in ms if s.key in moved]))] if any(s.key in moved for s, _ in ms) else [])
        ns = notes(ms)
        if ns:
            inside.append(", ".join(ns))
        return f" ({'; '.join(inside)})" if inside else ""

    bench_keys = {s.key for s in lay.benchmarks}
    sant = [(s, c) for s, c in members if s.key in SANTANDER_KEYS]
    bench = [(s, c) for s, c in members if s.key in bench_keys]
    rest = [(s, c) for s, c in members if s.key not in SANTANDER_KEYS and s.key not in bench_keys]
    parts: list[str] = []
    if len(sant) == len(SANTANDER_KEYS):
        ns = notes(sant)
        parts.append(SANTANDER_GROUP + (f" ({', '.join(ns)})" if ns else ""))
    else:
        parts += [one(s, c) for s, c in sant]
    nb = len(bench_keys)
    if len(bench) == nb and nb >= 2:
        parts.append(f"the {NUMBER_WORDS[nb]} benchmarks" + group_paren(bench, None))
    elif len(bench) >= 2:
        parts.append(f"{NUMBER_WORDS[len(bench)]} of the {NUMBER_WORDS[nb]} benchmarks" + group_paren(bench, join_and([s.name for s, _ in bench])))
    else:
        parts += [one(s, c) for s, c in bench]
    parts += [one(s, c) for s, c in rest]
    return join_and(parts)


Namer = Callable[[Members], str]


def every_setting(cells: Members, words: dict[str, str]) -> str:
    key = wording(cells[0][1])
    notes = [f"n = {c.n} on {s.name}" for s, c in cells if c.reduced]
    return f"{words[key]} {EVERY_SETTING}" + (f" ({', '.join(notes)})" if notes else "")


def across_statement(cells: Members, namer: Namer = names) -> str:
    """Section 6, across settings, from the registered sentences: "in every setting" only if all share the category;
    otherwise each group named ("on <settings>"), clauses joined by semicolons."""
    groups = grouped(cells, SENTENCE)
    if groups is None:
        return every_setting(cells, SENTENCE)
    return "; ".join(f"{w} on {namer(m)}" for w, m in groups)


def predicate_statement(cells: Members, namer: Namer = names, every: bool = True) -> str:
    """The same grouping with PREDICATE, for the templates' slot; clauses joined by commas, the last by ", and"; by
    semicolons ("; and" before the last) when a predicate itself holds a comma (the C45 R5 forms "R5+" / "R5-").
    every=False: `cells` are some of the settings only, so a shared predicate names them instead of "in every setting"."""
    groups = grouped(cells, PREDICATE)
    if groups is None:
        if every:
            return every_setting(cells, PREDICATE)
        groups = [(PREDICATE[wording(cells[0][1])], list(cells))]
    parts = [f"{w} on {namer(m)}" for w, m in groups]
    if len(parts) == 1:  # one clause naming every setting (R1 and R4 mixed)
        return parts[0]
    sep = "; " if any("," in w for w, _ in groups) else ", "
    return sep.join(parts[:-1]) + sep + "and " + parts[-1]


def lower_first(s: str) -> str:
    return s[:1].lower() + s[1:]


def ic_n0_clause(c: Cell) -> str:
    """PREREG_v6 (c) with C54 (1): W0 against N0 on MAP@7, C45's predicate with "its twin" replaced by IC_N0_TWIN."""
    if wording(c) == "incomplete":
        return IC_N0_INCOMPLETE + n_note(c)
    return IC_N0_START.format(p=PREDICATE[wording(c)].replace("its twin", IC_N0_TWIN) + n_note(c))


def same_start_members(cells: dict, settings: list[Setting]) -> Members:
    """(setting, W0 against N0 on MAP@7) for those of `settings` that have a twin started at the weighted arm's prior: a
    benchmark at its B* comparison cell (PREREG_v8, when in force; pending: incomplete), Instacart at its cell (PREREG_v6
    (b), when analysed); in the plan's order with Instacart last. A setting without such a twin is left out."""
    out: Members = [(s, v8_cell(cells, s.key, "bstar")) for s in settings if s is not INSTACART and v8_cell(cells, s.key, "bstar") is not None]
    if any(s is INSTACART for s in settings) and N0_KEY in cells:
        out.append((INSTACART, cells[N0_KEY][("w0", FIXED, PRIMARY, "map")]))
    return out


def same_start_clause(members: Members, namer: Namer, form: str = SAME_START_CLAUSE) -> str:
    """PREREG_v6 6 (c) as worded by C54 (1), extended by PREREG_v8 6 (c): the clause "; on {S} it {p'}" over the members,
    one "on {S} it {p'}" per printed predicate (the groups and their joining as predicate_statement(every=False) prints
    them), {p'} C45's predicate with "its twin" replaced by IC_N0_TWIN; an incomplete comparison takes C54 (1)'s incomplete
    form. A setting's "(n = k)" follows the group's predicate when the group is one setting (C54 (1)'s form) and its name
    inside a larger group (C45); the namer adds " (at cap 2)" after a moved setting's name (before its "(n = k)").
    form: SAME_START_CLAUSE (the start sentence) or SAME_START_ABSTRACT_CLAUSE (C63: the keep-weight sentence in the
    abstract). Empty without members."""
    if not members:
        return ""
    groups = grouped(members, PREDICATE) or [(PREDICATE[wording(members[0][1])], list(members))]
    parts = []
    for w, ms in groups:
        if len(ms) == 1:
            s, c = ms[0]
            names_str, note = namer([(s, Cell())]), n_note(c)  # Cell(): no note inside the name; it follows the predicate
        else:
            names_str, note = namer(ms), ""
        if wording(ms[0][1]) == "incomplete":
            parts.append(SAME_START_INCOMPLETE.format(s=names_str))
        else:
            parts.append(form.format(s=names_str, p=w.replace("its twin", IC_N0_TWIN)) + note)
    sep = "; " if any("," in w for w, _ in groups) else ", "
    return "; " + (parts[0] if len(parts) == 1 else sep.join(parts[:-1]) + sep + "and " + parts[-1])


def same_start_counts(cells: dict, lay: Layout) -> dict[str, str]:
    """PREREG_v8 6 (e), extended by PREREG_v9 6 (e): the counts Section 6's confound paragraph states, by dataset (Santander
    once, as the plans count "seven settings"): \\nFxNSameStartSettings, the datasets with a twin started at the weighted
    arm's prior (the four benchmarks under PREREG_v8, Santander under PREREG_v9 with LightGBM only, Instacart under PREREG_v6
    (b)); \\nFxNSettingsByDataset, all of them; \\nFxNoSameStartSettings, the settings where start and weight move together,
    named (Santander's other learner when one learner has the twin: "Santander XGBoost and bookmarks"); \\nFxSameStartVerb,
    "exists" once every registered N0 comparison is analysed and "is registered" while any is pending (so the paragraph
    reads correctly in both states)."""
    ss = cells.get(V8_KEY, {})
    datasets: list[tuple[str, bool]] = []  # (name, has a same-start twin)
    without: list[str] = []  # the settings named as moving start and weight together
    sant = [s for s in lay.settings if s.key in SANTANDER_KEYS]
    if sant:
        has = [s for s in sant if s.key in ss]
        datasets.append((SANTANDER_DATASET, bool(has)))
        without += [s.name for s in sant if s.key not in ss] if has else [SANTANDER_DATASET]
    for s in lay.benchmarks:
        datasets.append((s.name, s.key in ss))
        if s.key not in ss:
            without.append(s.name)
    datasets.append((INSTACART.name, N0_KEY in cells))
    if N0_KEY not in cells:
        without.append(INSTACART.name)
    with_twin = [n for n, has in datasets if has]
    pending = any(v8_cell(cells, k, tag).code == "incomplete" for k in ss for tag in V8_TAGS)
    return {"NSameStartSettings": NUMBER_WORDS.get(len(with_twin), str(len(with_twin))) if with_twin else "none",
            "NSettingsByDataset": NUMBER_WORDS.get(len(datasets), str(len(datasets))),
            "NoSameStartSettings": join_and(without) if without else "none",
            "SameStartVerb": "is registered" if pending or not with_twin else "exists"}


def printed(c: Cell) -> str:
    """The predicate a cell prints in the templates' slot, with its "(n = k)"."""
    return PREDICATE[wording(c)] + n_note(c)


def c46_class(c: Cell) -> str:
    """C46 (4): H = R1 or R4, E = R3, P = R2, U = R5 or incomplete."""
    return {"R1": "H", "R4": "H", "R3": "E", "R2": "P"}.get(c.code, "U")


def interpretive(cells: dict, lay: Layout, namer: Namer, ss_namer: Namer | None = None) -> dict[str, str]:
    """C46 (4), on MAP@7, the primary comparison, over the factorial settings (six; seven with bookmarks), with the
    clarifications of C47 (5). Budget: W at B*; settings analysed in too few draws are named in their own clause and
    never among "the others". Start: W0 at B*, and Instacart's W0 cell for P only; "any"/"every setting" mean the
    factorial settings; the second sentence's condition counts Instacart's W cell (PREREG_v5) as its default-start
    comparison (C51 (2)), and, when W0 against N0 was analysed (PREREG_v6), only if that comparison is R2; with that
    analysis the first sentence ends with PREREG_v6 (c)'s clause on W0 against N0 whenever it names Instacart.
    Utilities: W0 at B*, MAP@7 against rare-tercile recall@7."""
    def cell(s: Setting, a: str, b: str, m: str = "map") -> Cell:
        return cells[s.key][(a, b, PRIMARY, m)]

    out: dict[str, str] = {}
    ws = [(s, cell(s, "w", "Bstar")) for s in lay.settings]
    h = [(s, c) for s, c in ws if c46_class(c) == "H"]
    inc = [(s, c) for s, c in ws if c.code == "incomplete"]
    others = [(s, c) for s, c in ws if c46_class(c) != "H" and c.code != "incomplete"]
    # C55 (8): the clause "so its cost at 60 trees depends on the budget" only when W at B60 is H somewhere
    cost = INTERP_BUDGET_COST if any(c46_class(cell(s, "w", "B60")) == "H" for s in lay.settings) else ""
    if len(h) == len(ws):
        out["InterpBudget"] = INTERP_BUDGET_ALL_H
    elif not h and not inc:
        out["InterpBudget"] = INTERP_BUDGET_NONE_H_BASE + cost + "."
    elif not h:
        out["InterpBudget"] = INTERP_BUDGET_NONE_ANALYSED_BASE + cost + INTERP_TOO_FEW.format(settings=namer(inc)) + "."
    else:
        out["InterpBudget"] = (INTERP_BUDGET_SOME_H.format(h=namer(h)) + (INTERP_NOT_ON.format(others=namer(others)) if others else "")
                               + (INTERP_TOO_FEW.format(settings=namer(inc)) if inc else "") + ".")
    w0 = [(s, cell(s, "w0", "Bstar")) for s in lay.settings]
    p = [(s, c) for s, c in [*w0, (INSTACART, cells[INSTACART.key][("w0", FIXED, PRIMARY, "map")])] if c46_class(c) == "P"]
    n0 = cells.get(N0_KEY, {}).get(("w0", FIXED, PRIMARY, "map"))  # PREREG_v6: W0 against N0, when analysed
    if p:
        ic_in_p = any(s is INSTACART for s, _ in p)
        # PREREG_v6 (c) with C54 (1), PREREG_v8 (c): a lead from the weighted prior read beside a twin with the same start,
        # whatever that comparison's category, on the P settings that have one (Instacart's cell; the benchmarks' B*
        # comparison cells), in one clause; ss_namer names a moved setting with " (at cap 2)"
        beside = same_start_clause(same_start_members(cells, [s for s, _ in p]), ss_namer or namer)
        out["InterpStart"] = INTERP_START_P.format(p=namer(p))[:-1] + beside + "."
        # the second sentence: a P setting whose default-start comparison (W at B*; Instacart's W cell under PREREG_v5,
        # C51 (2)) is H; Instacart counts only if W0 against N0 is R2 when that comparison exists (PREREG_v6 (c)), and a
        # benchmark under PREREG_v8 only if W0 against N0 at its B* comparison cell is R2 (with or without "(n = k)")
        ic_w = cells[INSTACART.key].get(("w", FIXED, PRIMARY, "map"))
        ic_counts = ic_in_p and ic_w is not None and c46_class(ic_w) == "H" and (n0 is None or n0.code == "R2")

        def counts(s: Setting) -> bool:
            if c46_class(cell(s, "w", "Bstar")) != "H":
                return False
            ss = v8_cell(cells, s.key, "bstar")
            return ss is None or ss.code == "R2"

        if ic_counts or any(s is not INSTACART and counts(s) for s, _ in p):
            out["InterpStart"] += " " + INTERP_START_DEPENDS
    elif all(c46_class(c) == "E" for _, c in w0):
        out["InterpStart"] = INTERP_START_ALL_E
    elif all(c46_class(c) == "H" for _, c in w0):
        out["InterpStart"] = INTERP_START_ALL_H
    else:
        out["InterpStart"] = INTERP_START_OTHER
    rare_only = [(s, cell(s, "w0", "Bstar")) for s in lay.settings if c46_class(cell(s, "w0", "Bstar")) != "H" and c46_class(cell(s, "w0", "Bstar", "rare")) == "H"]
    map_only = [(s, cell(s, "w0", "Bstar")) for s in lay.settings if c46_class(cell(s, "w0", "Bstar")) == "H" and c46_class(cell(s, "w0", "Bstar", "rare")) != "H"]
    util = [tpl.format(s=namer(ms)) for tpl, ms in ((INTERP_UTIL_RARE_ONLY, rare_only), (INTERP_UTIL_MAP_ONLY, map_only)) if ms]
    out["InterpUtility"] = " ".join(util)
    out["RecipeRule"] = RECIPE_RULE
    return out


def ic_sentence(cells: dict, lay: Layout, m: str) -> str:
    """Instacart's sentence on metric m: PREREG_v4's (W0 only) or, with its W cell, PREREG_v5's one sentence for both
    starts; the C45 predicates, each followed by its "(n = k)"."""
    ic = cells[INSTACART.key]
    w0 = printed(ic[("w0", FIXED, PRIMARY, m)])
    if "w" in lay.ic_arms:
        return INSTACART_V5_TEMPLATE.format(pw=printed(ic[("w", FIXED, PRIMARY, m)]), pw0=w0) + "."
    return INSTACART_TEMPLATE.format(sentence=w0) + "."


def rare_short(cells: dict, lay: Layout, namer: Namer) -> str:
    """C47 (2): "On rare-tercile recall@7 the same held." when, for every part of the headline and for Instacart's
    cell(s), the rare-label printed sentence equals the MAP@7 one in every setting; otherwise "..., except that
    {parts}." with only the differing parts and settings, in the headline's own forms and C46's group names; when an
    Instacart predicate differs, Instacart's rare-label sentence is one part, whole."""
    parts = []
    for (a, b), tpl in RARE_SHORT_PART.items():
        diff = [(s, cells[s.key][(a, b, PRIMARY, "rare")]) for s in lay.settings
                if printed(cells[s.key][(a, b, PRIMARY, "rare")]) != printed(cells[s.key][(a, b, PRIMARY, "map")])]
        if diff:
            parts.append(tpl.format(sentence=predicate_statement(diff, namer, every=len(diff) == len(lay.settings))))
    ic = cells[INSTACART.key]
    if any(printed(ic[(a, FIXED, PRIMARY, "rare")]) != printed(ic[(a, FIXED, PRIMARY, "map")]) for a in lay.ic_arms):
        parts.append(lower_first(ic_sentence(cells, lay, "rare"))[:-1])
    if not parts:
        return RARE_SHORT_SAME
    joined = parts[0] if len(parts) == 1 else "; ".join(parts[:-1]) + "; and " + parts[-1]
    return RARE_SHORT_EXCEPT.format(parts=joined)


def override_lead(cells: dict, lay: Layout, namer: Namer) -> str:
    """C47 (3): the override in C45's form, in the abstract, only for the settings where W0 is R2 at B60 while the
    headline's weighted-prior part (W0 at B*) does not print a sentence beginning "led its twin" (never Instacart, whose
    own sentence prints it)."""
    hits = [(s, cells[s.key][("w0", "B60", PRIMARY, "map")]) for s in lay.settings
            if cells[s.key][("w0", "B60", PRIMARY, "map")].code == "R2" and not PREDICATE[wording(cells[s.key][("w0", "Bstar", PRIMARY, "map")])].startswith(LED)]
    return f"On {namer(hits)} {OVERRIDE}." if hits else ""


def count_words(text: str) -> int:
    """Words as printed: whitespace-separated tokens holding a letter or a digit ("=" in "(n = 4)" is not a word)."""
    return sum(any(ch.isalnum() for ch in tok) for tok in text.split())


def abstract_block(sents: dict[str, str]) -> str:
    return " ".join(sents[k] for k in ABSTRACT_BLOCK if sents[k])


def sentences(cells: dict, legacy: bool = False, abstract_free_words: int | None = None, mild_to_conclusion: bool = False) -> dict[str, str]:
    """Every assembled sentence, keyed by its macro name (without the \\nFx prefix). legacy: the forms of 1ce7a66
    (settings one by one, the override lead = the override); the C46/C47 macros are added either way, after them.
    abstract_free_words: the abstract's unregistered words (abstract_free_words() on the .tex source); with it, PREREG_v6
    6 (d)'s sentence moves to the Conclusion (ConclMild) when the abstract would exceed ABSTRACT_WORD_LIMIT words with
    it (C54 (2), C55 (3)); without it (None) nothing moves and ConclMild is empty. mild_to_conclusion (C69): the same route on
    the author's authorization while the abstract is within the limit."""
    lay = layout_of_cells(cells)
    namer: Namer = names if legacy else (lambda ms: group_names(ms, lay))
    # the same-start clause's namer (PREREG_v8 6 (c)): the benchmarks compared at a moved B* cell carry " (at cap 2)"
    ss_namer: Namer = names if legacy else (lambda ms: group_names(ms, lay, v8_moved_keys("bstar")))
    out: dict[str, str] = {}
    for s in lay.all:
        for (a, b, c, m), cell in cells[s.key].items():
            out[f"{s.tag}{ARM_TAG[a]}{BUDGET_TAG[b]}{CMP_TAG[c]}{METRIC_TAG[m]}Sentence"] = comparison_sentence(cell)
    for a in ARMS:
        for b in BUDGETS:
            for c in CMPS:
                for m in METRIC_KEYS:
                    out[f"Across{ARM_TAG[a]}{BUDGET_TAG[b]}{CMP_TAG[c]}{METRIC_TAG[m]}"] = across_statement([(s, cells[s.key][(a, b, c, m)]) for s in lay.settings], namer)
    for m in METRIC_KEYS:
        mt = "" if m == "map" else "Rare"
        parts = {}
        for (a, b), tpl in PART_TEMPLATE.items():
            parts[(a, b)] = tpl.format(sentence=predicate_statement([(s, cells[s.key][(a, b, PRIMARY, m)]) for s in lay.settings], namer))
            out[f"{CLAIM}{mt}{ARM_TAG[a]}{BUDGET_TAG[b]}"] = parts[(a, b)]
        out[f"{CLAIM}{mt}"] = f"{parts[('w', 'B60')]}; {parts[('w', 'Bstar')]}. {parts[('w0', 'Bstar')]}."
        out[f"{CLAIM}{mt}Ic"] = ic_sentence(cells, lay, m)  # PREREG_v4's, or PREREG_v5's one sentence with W
        if m == "rare":  # C45: "in the same form beside it"
            out[f"{CLAIM}RareLead"] = RARE_LEAD + lower_first(out[f"{CLAIM}Rare"])
            out[f"{CLAIM}RareIcLead"] = RARE_IC_LEAD + lower_first(out[f"{CLAIM}RareIc"])
        # the override: W0's primary comparison is R2 at any budget of the setting (Instacart: its fixed cell)
        hits = []
        for s in lay.all:
            budgets = (FIXED,) if s is INSTACART else BUDGETS
            r2 = [cells[s.key][("w0", b, PRIMARY, m)] for b in budgets if cells[s.key][("w0", b, PRIMARY, m)].code == "R2"]
            if r2:
                hits.append((s, min(r2, key=lambda c: c.n)))
        out[f"Override{mt}Wzero"] = f"On {namer(hits)} {OVERRIDE}." if hits else ""
        out[f"Override{mt}WzeroSettings"] = join_and([s.name for s, _ in hits]) if hits else "none"
    # the abstract's lead: C45 printed the override itself; C47 prints it only where the headline does not say it
    out["OverrideWzeroLead"] = out["OverrideWzero"] if legacy else override_lead(cells, lay, namer)
    out.update(interpretive(cells, lay, namer, ss_namer))  # C46 (4), (5); PREREG_v6 (c) and PREREG_v8 (c) in the start sentence
    out["RareShort"] = rare_short(cells, lay, namer)  # C47 (2)
    if not legacy:  # C49 and C50 (not part of the 1ce7a66 forms)
        out.update(keep_sentences(cells, lay, namer, ss_namer))
        out["AbstractInterp"] = abstract_interp(out["InterpBudget"], out["InterpStart"])
        out["AbstractOverride"] = abstract_override(cells, lay, namer)
        out.update(v6_sentences(cells))  # PREREG_v6, only when its outputs exist
        out.update(v8_sentences(cells))  # PREREG_v8 6 (b), only when in force
        # C50 (d)'s fixed sentence, not printed when PREREG_v6 (d)'s sentence prints
        out["AbstractPointer"] = "" if out.get("AbstractMild") else ABSTRACT_TAIL
        # PREREG_v6 6 (d)'s fallback (C54 (2), C55 (3)): over the limit with 6 (d)'s sentence, it moves to the Conclusion;
        # the abstract's registered block is C63's (the keep-weight sentence with the same-start clause, then 6 (d)'s sentence)
        out["ConclMild"] = ""
        # C69: the same route on the author's authorization while the abstract is within the limit (mild_to_conclusion)
        if out.get("AbstractMild") and (mild_to_conclusion or (abstract_free_words is not None and abstract_free_words + count_words(abstract_c63_mild(out)) > ABSTRACT_WORD_LIMIT)):
            out["ConclMild"], out["AbstractMild"], out["AbstractPointer"] = out["AbstractMild"], "", ABSTRACT_TAIL
        # C60 (8): the registered sentences alone leave no room under the limit: the abstract prints them in full with the
        # shortest free opening and exceeds 250 words; the Limitations say so (the gate accepts it only at that opening)
        over = abstract_free_words is not None and abstract_free_words + count_words(abstract_printed(out)) > ABSTRACT_WORD_LIMIT
        out["AbstractOverflowNote"] = ABSTRACT_OVERFLOW_NOTE if over else ""
    return out


def v8_sentences(cells: dict) -> dict[str, str]:
    """PREREG_v8 6 (b): for the B* comparison cells, then the B60 ones, "With both arms started at the weighted arm's
    prior, at the {cell} comparison cells the weighted arm {p}." and the rare-tercile form, {p} over the four benchmarks
    in C45's predicate forms grouped as predicate_statement() prints them ("on the four benchmarks" when all four share
    one predicate, with "({S} at cap 2)" naming the moved settings; " (at cap 2)" after a moved setting named on its own,
    before its "(n = k)"). Macros VeightNzero{Bstar,Bsixty} and VeightNzeroRare{Bstar,Bsixty}; nothing when PREREG_v8
    is not in force.
    PREREG_v9 6 (b), when in force: "With both arms started at the weighted arm's prior, on Santander LightGBM at the {cell}
    comparison cell the weighted arm {p}." and the rare-tercile form, the B* pair then the B60 pair, {p} C45's predicate with
    its "(n = k)" (printed()); macros VnineNzero{Bstar,Bsixty} and VnineNzeroRare{Bstar,Bsixty}."""
    out: dict[str, str] = {}
    plans = plans_in_force(cells)
    if PLAN_V8 in plans:
        for tag in ("bstar", "b60"):
            moved = v8_moved_keys(tag)

            def namer(ms: Members, moved=moved) -> str:
                return group_names(ms, V8_LAYOUT, moved)

            for m, tpls in (("map", V8_TEMPLATE), ("rare", V8_RARE_TEMPLATE)):
                members = [(s, v8_cell(cells, s.key, tag, m)) for s in V8_LAYOUT.settings]
                out[f"VeightNzero{'Rare' if m == 'rare' else ''}{V8_TAG_MACRO[tag]}"] = tpls[tag].format(p=predicate_statement(members, namer, every=False))
    if PLAN_V9 in plans:
        for s in (x for x in SETTINGS if x.key in V9_SETTINGS and x.key in cells[V8_KEY]):
            for tag in ("bstar", "b60"):
                for m, tpls in (("map", V9_TEMPLATE), ("rare", V9_RARE_TEMPLATE)):
                    out[f"VnineNzero{'Rare' if m == 'rare' else ''}{V8_TAG_MACRO[tag]}"] = tpls[tag].format(name=s.name, p=printed(v8_cell(cells, s.key, tag, m)))
    return out


def abstract_c63(sents: dict[str, str]) -> str:
    """C63 (1): the registered block of the abstract as printed: the keep-weight sentence with the same-start clause,
    then PREREG_v6 6 (d)'s sentence or C50 (d)'s fixed sentence (whichever prints)."""
    return " ".join(sents[k] for k in (*ABSTRACT_C63, "AbstractMild", "AbstractPointer") if sents.get(k))


def abstract_c63_mild(sents: dict[str, str]) -> str:
    """C63's block with PREREG_v6 6 (d)'s sentence (whichever of AbstractMild / ConclMild holds it) in place of C50 (d)'s
    fixed sentence: the text the 6 (d) fallback decision counts."""
    mild = sents.get("AbstractMild") or sents.get("ConclMild") or ""
    return " ".join([*(sents[k] for k in ABSTRACT_C63 if sents.get(k)), mild])


def abstract_c50_mild(sents: dict[str, str]) -> str:
    """The registered block of the abstract with PREREG_v6 6 (d)'s sentence in place of C50 (d)'s fixed sentence
    (whichever of AbstractMild / ConclMild holds it)."""
    mild = sents.get("AbstractMild") or sents.get("ConclMild") or ""
    return " ".join([*(sents[k] for k in ABSTRACT_C50 if sents[k]), mild])


def abstract_printed(sents: dict[str, str]) -> str:
    """The registered block of the abstract as printed. Since C63 (1): KeepVerdictSameStart, then AbstractMild or
    AbstractPointer (main.tex); before it: AbstractInterp, AbstractOverride, KeepVerdict, AbstractMild, AbstractPointer."""
    if "KeepVerdictSameStart" in sents:
        return abstract_c63(sents)
    return " ".join(sents[k] for k in (*ABSTRACT_C50, "AbstractMild", "AbstractPointer") if sents.get(k))


ABSTRACT_SLOT_RE = re.compile(r"\\n?Fx[A-Za-z]+(?:\{\})?")  # the registered block's slots in the .tex source
ABSTRACT_SIMPLE_MACROS = {r"\mapseven": "MAP@7", r"\mapk": "MAP@K", r"\Msh": "Mshift"}


def abstract_body(tex: str) -> str:
    """The abstract of a main.tex source: the text between \\begin{abstract} and \\end{abstract}, comments and the
    \\keywords{...} block removed."""
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, re.S)
    if m is None:
        raise SystemExit("refused: no abstract environment in the .tex source")
    t = re.sub(r"(?<!\\)%[^\n]*", "", m.group(1))  # comments
    return _drop_balanced(t, r"\keywords")


def tex_words(t: str) -> int:
    """The words of a piece of LaTeX prose as count_words() counts them (tokens holding a letter or a digit): the
    paper's text macros and one-argument formatting commands reduced to their words, \\cite / \\label arguments dropped,
    every other command name removed (its braces' words stay), math delimiters and ties removed."""
    for cmd in (r"\cite", r"\label"):
        t = _drop_balanced(t, cmd)
    for k, v in ABSTRACT_SIMPLE_MACROS.items():
        t = t.replace(k + "{}", v).replace(k, v)
    for _ in range(3):  # \texttt{x}, \emph{x}, \textbf{x}, \cref{x}, \url{x}: their words stay
        t = re.sub(r"\\(?:texttt|emph|textbf|textit|textsc|mbox|cref|Cref|url)\{([^{}]*)\}", r"\1", t)
    t = re.sub(r"\\[A-Za-z]+\*?", " ", t)  # every other command name
    t = t.replace("~", " ").replace("$", " ")
    return count_words(t)


def abstract_free_words(tex: str) -> int:
    """The unregistered words of the abstract in a main.tex source: abstract_body() without the \\Fx...{} slots of the
    registered block, counted by tex_words(), so that the sum with the registered block's count is the abstract's
    word count (the number the 250-word rule of PREREG_v6 section 6 (d) and C47 (4) is applied to)."""
    return tex_words(ABSTRACT_SLOT_RE.sub(" ", abstract_body(tex)))


def _drop_balanced(text: str, command: str) -> str:
    """text without every `command{...}` (balanced braces)."""
    out, i = [], 0
    while True:
        j = text.find(command + "{", i)
        if j < 0:
            out.append(text[i:])
            return "".join(out)
        out.append(text[i:j])
        k, depth = j + len(command) + 1, 1
        while k < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[k], 0)
            k += 1
        i = k


MILD_LAYOUT = Layout(tuple(s for s in SETTINGS if s.key in MILD_SETTINGS), ())  # the five settings of the milder weight


def mild_comparisons(mc: dict) -> list[tuple[Setting, str, Cell, Cell]]:
    return [(s, a, mc[s.key][(a, KEEP_BUDGET, PRIMARY, "map")], mc[s.key][(a, KEEP_BUDGET, PRIMARY, "rare")]) for s in MILD_LAYOUT.settings for a in ARMS]


def mild_verdicts(cells: dict) -> dict[str, dict[str, str]]:
    """{setting: {start: verdict}} of the milder weight (C49's rule on Wh / W0h at B*)."""
    out: dict[str, dict[str, str]] = {}
    for s, a, cm, cr in mild_comparisons(cells[MILD_KEY]):
        out.setdefault(s.key, {})[a] = keep_verdict(cm, cr)
    return out


def v6_sentences(cells: dict) -> dict[str, str]:
    """PREREG_v6 section 6 (draft of 2026-09-25). (a) The milder weight over its five settings (C46 group names over
    those five: "the four benchmarks", "in every setting" = the five): the keep-weight sentence in C51 (4)'s clauses
    without the gloss (MildKeepVerdict), the headline and rare-label statements in C45's forms for the supplement
    (MildThesis, MildThesisRare, MildThesisRareLead) and the abstract's sentence (AbstractMild: "... gave the same
    verdicts." when from each start the rule keeps for Wh / W0h what it keeps for W / W0 on the five settings,
    undecided counting as a verdict). (b) W0 against N0 on Instacart (IcNzero, IcNzeroRare), C45's predicates."""
    out: dict[str, str] = {}
    if MILD_KEY in cells:
        mc = cells[MILD_KEY]

        def mnamer(ms: Members) -> str:
            return group_names(ms, MILD_LAYOUT)

        x = keep_clauses(mild_comparisons(mc), mnamer)
        out["MildKeepVerdict"] = MILD_KEEP.format(**x)
        for m in METRIC_KEYS:
            mt = "" if m == "map" else "Rare"
            parts = {(a, b): tpl.format(sentence=predicate_statement([(s, mc[s.key][(a, b, PRIMARY, m)]) for s in MILD_LAYOUT.settings], mnamer))
                     for (a, b), tpl in PART_TEMPLATE.items()}
            out[f"Mild{CLAIM}{mt}"] = f"{parts[('w', 'B60')]}; {parts[('w', 'Bstar')]}. {parts[('w0', 'Bstar')]}."
        out[f"Mild{CLAIM}RareLead"] = RARE_LEAD + lower_first(out[f"Mild{CLAIM}Rare"])
        # every R2 of Wh or W0h (the primary comparison), one clause per (utility, start, budget) group
        leads = []
        for m in METRIC_KEYS:
            for a in ARMS:
                for b in BUDGETS:
                    r2 = [(s, mc[s.key][(a, b, PRIMARY, m)]) for s in MILD_LAYOUT.settings if mc[s.key][(a, b, PRIMARY, m)].code == "R2"]
                    if r2:
                        leads.append(MILD_LEAD.format(s=mnamer(r2), utility=MILD_UTILITY[m], start=MILD_START[a], budget=BUDGET_TEX[b]))
        out["MildLeads"] = MILD_LEAD_HEAD + "; ".join(leads) + "." if leads else ""
        # (d): the same verdicts iff every Wh / W0h verdict is decided and equals W / W0's on the five settings
        v4 = {s.key: {a: keep_verdict(cells[s.key][(a, KEEP_BUDGET, PRIMARY, "map")], cells[s.key][(a, KEEP_BUDGET, PRIMARY, "rare")]) for a in ARMS} for s in MILD_LAYOUT.settings}
        mv = mild_verdicts(cells)
        same = mv == v4 and all(v != "undecided" for by in mv.values() for v in by.values())
        out["AbstractMild"] = ABSTRACT_MILD_SAME if same else ABSTRACT_MILD_DIFF.format(**x)
    if N0_KEY in cells:
        nc = cells[N0_KEY]
        out["IcNzero"] = IC_N0_TEMPLATE.format(p=printed(nc[("w0", FIXED, PRIMARY, "map")]))
        out["IcNzeroRare"] = IC_N0_RARE_TEMPLATE.format(p=printed(nc[("w0", FIXED, PRIMARY, "rare")]))
    return out


def abstract_interp(budget: str, start: str) -> str:
    """C50: the C46 (4) budget and start sentences as one sentence introduced by "On MAP@7," (the budget sentence's
    first letter lower-cased, the start sentence joined with ", and"); the conditional "Whether a class weight pays
    therefore depends on where the booster starts." stays its own sentence; no utilities sentence."""
    depends = start.endswith(" " + INTERP_START_DEPENDS)
    first = start[: -len(INTERP_START_DEPENDS) - 1] if depends else start
    assert budget.endswith(".") and first.endswith("."), (budget, first)
    return ABSTRACT_INTERP_LEAD + lower_first(budget[:-1]) + ", and " + lower_first(first) + (" " + INTERP_START_DEPENDS if depends else "")


def abstract_override(cells: dict, lay: Layout, namer: Namer) -> str:
    """C50: PREREG_v4's override in C45's form only for the settings where W0 is R2 at B60 but not at B* (MAP@7, the
    primary comparison); empty otherwise; never Instacart (its own sentence prints its cell)."""
    hits = [(s, cells[s.key][("w0", "B60", PRIMARY, "map")]) for s in lay.settings
            if cells[s.key][("w0", "B60", PRIMARY, "map")].code == "R2" and cells[s.key][("w0", "Bstar", PRIMARY, "map")].code != "R2"]
    return f"On {namer(hits)} {OVERRIDE}." if hits else ""


def abstract_c50(sents: dict[str, str]) -> str:
    """The text C50's word count is taken of: AbstractInterp, AbstractOverride (when printed), KeepVerdict and the
    fixed closing sentence."""
    return " ".join([*(sents[k] for k in ABSTRACT_C50 if sents[k]), ABSTRACT_TAIL])


def keep_verdict(cm: Cell, cr: Cell) -> str:
    """C49: the recipe of C46 (5) on the two registered utilities of one comparison (MAP@7 cell, rare-label cell)."""
    if "incomplete" in (cm.code, cr.code):
        return "undecided"
    if (cm.code == "R2" and cr.code in ("R2", "R3")) or (cr.code == "R2" and cm.code in ("R2", "R3")):
        return "kept"
    return "twin"


def keep_cells(cells: dict, lay: Layout) -> list[tuple[Setting, str, Cell, Cell]]:
    """(setting, start, MAP@7 cell, rare-label cell) of every comparison the rule decides, in the plan's order: the
    factorial settings at B* (W and W0), then Instacart's fixed cell (W0; W under PREREG_v5)."""
    out = [(s, a, cells[s.key][(a, KEEP_BUDGET, PRIMARY, "map")], cells[s.key][(a, KEEP_BUDGET, PRIMARY, "rare")]) for s in lay.settings for a in ARMS]
    ic = cells[INSTACART.key]
    out += [(INSTACART, a, ic[(a, FIXED, PRIMARY, "map")], ic[(a, FIXED, PRIMARY, "rare")]) for a in ARMS if a in lay.ic_arms]
    return out


def keep_verdicts(cells: dict, lay: Layout) -> dict[str, dict[str, str]]:
    """{setting: {start: "kept" | "twin" | "undecided"}}; Instacart holds only the starts it has."""
    out: dict[str, dict[str, str]] = {}
    for s, a, cm, cr in keep_cells(cells, lay):
        out.setdefault(s.key, {})[a] = keep_verdict(cm, cr)
    return out


def keep_clauses(comparisons: list[tuple[Setting, str, Cell, Cell]], namer: Namer) -> dict[str, str]:
    """{start: the predicate of its clause}, C53's forms over the settings with a comparison from that start (K kept, T
    twin, U undecided). U empty: "keeps the twin in every setting" (K empty), "keeps the weight in every setting" (T
    empty), otherwise "keeps the weight on {K} and the twin elsewhere". U not empty: "keeps the weight on {K} and the
    twin on {T}, and it is undecided on {U}" without an empty part, and "is undecided in every setting" when K and T
    are empty. Group names as C46 (1) and C47 (5); a setting's "(n = k)" follows its name; Instacart is named like a
    setting."""
    out: dict[str, str] = {}
    for a in ARMS:
        comps = [(s, cm, cr) for s, arm, cm, cr in comparisons if arm == a]
        by = {v: [(s, min((cm, cr), key=lambda c: c.n)) for s, cm, cr in comps if keep_verdict(cm, cr) == v] for v in ("kept", "twin", "undecided")}
        k, t, u = by["kept"], by["twin"], [(s, Cell()) for s, _ in by["undecided"]]
        if not u:
            out[a] = KEEP_TWIN_ALL if not k else KEEP_WEIGHT_ALL if not t else KEEP_SOME.format(k=namer(k))
        elif not k and not t:
            out[a] = KEEP_UNDECIDED_ALL
        else:
            parts = [p for p in (f"the weight on {namer(k)}" if k else "", f"the twin on {namer(t)}" if t else "") if p]
            out[a] = "keeps " + " and ".join(parts) + KEEP_UNDECIDED.format(u=namer(u))
    return out


def keep_sentences(cells: dict, lay: Layout, namer: Namer, ss_namer: Namer | None = None) -> dict[str, str]:
    """C49's rule in C51 (4)'s sentence: two clauses, one per start (keep_clauses), the gloss corrected by C50.
    C63 (1): KeepVerdictSameStart, the same sentence with the same-start clause (PREREG_v6 6 (c), PREREG_v8 6 (c), in the
    form C63 quotes) attached to its weighted-prior clause, over the settings on which that clause keeps the weight and
    which have a twin started at the weighted arm's prior; the abstract prints it, Section 6 prints KeepVerdict."""
    comps = keep_cells(cells, lay)
    x = keep_clauses(comps, namer)
    verdict = KEEP_VERDICT.format(rule=KEEP_RULE, **x)
    kept_w0 = [s for s, a, cm, cr in comps if a == "w0" and keep_verdict(cm, cr) == "kept"]
    clause = same_start_clause(same_start_members(cells, kept_w0), ss_namer or namer, SAME_START_ABSTRACT_CLAUSE)
    return {"KeepVerdict": verdict, "KeepVerdictShort": KEEP_VERDICT_SHORT.format(**x), "KeepVerdictSameStart": verdict[:-1] + clause + "."}


def keep_mark(verdicts: dict[str, dict[str, str]], key: str, a: str, arm_mark: dict[str, str] = KEEP_ARM_MARK) -> str:
    v = verdicts.get(key, {}).get(a)
    return NO_COMPARISON if v is None else arm_mark[a] if v == "kept" else KEEP_MARK[v]


def keep_cell(verdicts: dict[str, dict[str, str]], key: str, arm_mark: dict[str, str] = KEEP_ARM_MARK) -> str:
    """The "kept" cell of a table row: the default-start mark / the weighted-prior mark, e.g. {\\scriptsize N/W0}."""
    return r"{\scriptsize " + f"{keep_mark(verdicts, key, 'w', arm_mark)}/{keep_mark(verdicts, key, 'w0', arm_mark)}" + "}"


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


def macros(cells: dict, results: dict, sents: dict[str, str], abstract_free: int | None = None) -> dict[str, str]:
    lay = layout_of_cells(cells)
    num: dict[str, str] = {"EpsMap": f"{EPS['map']:g}", "EpsRare": f"{EPS['rare']:g}", "DrawsRegistered": str(REGISTERED_DRAWS)}
    boots = {r["bootstrap"]["B"] for r in results.values() if r is not None and "bootstrap" in r}
    num["BootB"] = str(boots.pop()) if len(boots) == 1 else r"\mbox{--}"  # one B across the analysed settings
    num["NSettingsAnalysed"] = str(sum(results.get(s.key) is not None for s in lay.settings))
    for s in lay.all:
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
        for (a, b), sel in selection(results.get(s.key), s, lay).items():
            k = f"{s.tag}Sel{ARM_TAG[a]}{BUDGET_TAG[b]}"
            num[k + "Cap"] = r"\mbox{--}" if sel is None else cap_tex(sel[0])
            num[k + "Trees"] = r"\mbox{--}" if sel is None else str(sel[1])
    num.update(sents)
    num["WordsAbstractBlock"] = str(count_words(abstract_block(sents)))  # C47
    if "KeepVerdict" in sents:  # C50 (not in --legacy-c45)
        num["WordsAbstractCFifty"] = str(count_words(abstract_c50(sents)))
        if sents.get("AbstractMild") or sents.get("ConclMild"):  # PREREG_v6 (d): the milder weight's sentence in place of C50 (d)'s
            num["WordsAbstractCFiftyMild"] = str(count_words(abstract_c50_mild(sents)))
            num["WordsAbstractCSixtyThreeMild"] = str(count_words(abstract_c63_mild(sents)))
        num["WordsAbstractCSixtyThree"] = str(count_words(abstract_c63(sents)))  # C63 (1): the block the abstract prints now
        num["WordsAbstractRegistered"] = str(count_words(abstract_printed(sents)))  # the registered block as printed
        # the abstract's unregistered words (abstract_free_words on the .tex source) and its total; an en dash when unknown
        num["WordsAbstractFree"] = r"\mbox{--}" if abstract_free is None else str(abstract_free)
        num["WordsAbstractTotal"] = r"\mbox{--}" if abstract_free is None else str(abstract_free + count_words(abstract_printed(sents)))
    num.update(se_macros(cells, lay))  # C46 (3)
    if V8_KEY in cells:  # PREREG_v8 / v9: per comparison cell the category, its draws and the median (the sentences come with sents)
        for s in same_start_settings(cells):
            for tag in V8_TAGS:
                cap, t = SAME_START_CELLS[s.key][tag]["cell"]
                k = f"{s.tag}{PLAN_STEM[SAME_START_PLAN[s.key]]}Nzero{V8_TAG_MACRO[tag]}"
                num[k + "Cap"], num[k + "Trees"], num[k + "Moved"] = cap_tex(cap), str(t), "1" if v8_moved(s.key, tag) else "0"
                for m in METRIC_KEYS:
                    c = v8_cell(cells, s.key, tag, m)
                    num[k + METRIC_TAG[m] + "Category"] = c.code
                    num[k + METRIC_TAG[m] + "Draws"] = str(c.n)
                    num[k + METRIC_TAG[m] + "Median"] = signed(c.median, MACRO_DECIMALS[m])
    if "KeepVerdict" in sents:  # PREREG_v8 6 (e): the confound paragraph's counts, in every state (not in --legacy-c45)
        num.update(same_start_counts(cells, lay))
    return num


def check_v8_w0_levels(results: dict, v8: dict | None) -> dict:
    """PREREG_v8 / v9 files against PREREG_v4's: at a comparison cell that is W0's own cell (not moved), W0's calibrated level
    per draw in the N0 analysis must equal its level in the PREREG_v4 analysis at that budget (the same arrays, calibrated
    the same way). Reported in factorial_display.json and on stderr, never refused: the registered analyses stand as
    filed, and a difference is a finding about the files, not a reason to print nothing."""
    out: dict = {"compared": 0, "mismatches": []}
    if v8 is None:
        return out
    for key in (k for k in SAME_START_SETTINGS if k in v8):
        base = results.get(key)
        for tag in V8_TAGS:
            res = v8.get(key, {}).get(tag)
            if res is None or base is None or v8_moved(key, tag):
                continue
            lv8 = read_levels(res, FIXED, "w0")
            lv4 = read_levels(base, {"b60": "B60", "bstar": "Bstar"}[tag], "w0")
            for m in METRIC_KEYS:
                for d in sorted(set(lv8[m]) & set(lv4[m])):
                    out["compared"] += 1
                    if abs(lv8[m][d][0] - lv4[m][d][0]) > LEVEL_TOL:
                        out["mismatches"].append({"setting": v8_setting(key, tag), "metric": m, "draw": d, "w0_in_n0_file": lv8[m][d][0], "w0_in_v4_file": lv4[m][d][0]})
    for mm in out["mismatches"]:
        print(f"note: {mm['setting']} h{mm['draw']} {mm['metric']}: W0's level {mm['w0_in_n0_file']} differs from the PREREG_v4 file's {mm['w0_in_v4_file']}", file=sys.stderr)
    return out


SE_DECIMALS = 4


def se_macros(cells: dict, lay: Layout) -> dict[str, str]:
    """C46 (3): the mean within-draw bootstrap SE of the MAP@7 difference, per setting the larger of W and W0 at B*
    ({Tag}SeMapBstarMax; Instacart: its fixed cells, IcSeMapFixedMax), and SeMapRange, the smallest to the largest over
    the factorial settings and both starts at B*. An en dash where no draw was analysed."""
    def fmt(x: float | None) -> str:
        return r"\mbox{--}" if x is None else f"{x:.{SE_DECIMALS}f}"

    out: dict[str, str] = {}
    every: list[float] = []
    for s in lay.all:
        keys = [(a, FIXED) for a in lay.ic_arms] if s is INSTACART else [(a, KEEP_BUDGET) for a in ARMS]
        ses = [cells[s.key][(a, b, PRIMARY, "map")].mean_se for a, b in keys]
        ses = [x for x in ses if x is not None]
        out[f"{s.tag}SeMap{BUDGET_TAG['fixed' if s is INSTACART else KEEP_BUDGET]}Max"] = fmt(max(ses) if ses else None)
        if s is not INSTACART:
            every += ses
    out["SeMapRange"] = r"\mbox{--}" if not every else f"{fmt(min(every))}--{fmt(max(every))}"
    return out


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
    tail = [
        "% C46 (2026-09-25): group names in the assembled statements; \\nFxInterpBudget, \\nFxInterpStart, \\nFxInterpUtility",
        "% (empty when no setting qualifies) and \\nFxRecipeRule. C47 (proposed): \\nFxRareShort, \\nFxOverrideWzeroLead only",
        "% where W0 is R2 at B60 but its B* part does not print a sentence beginning \"led its twin\", and",
        "% \\nFxWordsAbstractBlock (the words of \\nFxThesis \\nFxThesisIc \\nFxRareShort \\nFxOverrideWzeroLead as printed).",
        "% PREREG_v5 (when present): bookmarks (tag Bookmarks); with Instacart's W cell \\nFxThesisIc is one sentence for both starts.",
        "% C49: \\nFxKeepVerdict and \\nFxKeepVerdictShort (without the parenthesis stating the rule; the parenthesis as corrected",
        "% by C50). C50 (proposed): \\nFxAbstractInterp, \\nFxAbstractOverride (W0 R2 at B60 but not at B*; never Instacart) and",
        "% \\nFxWordsAbstractCFifty (the words of \\nFxAbstractInterp \\nFxAbstractOverride \\nFxKeepVerdict and \"Every primary",
        "% factorial comparison is tabulated in the paper.\" as printed). None of these in --legacy-c45.",
        "% C51: \\nFxKeepVerdict in two clauses, one per start. C46 (3): \\nFx<Tag>SeMapBstarMax, \\nFxIcSeMapFixedMax and",
        "% \\nFxSeMapRange (mean within-draw bootstrap SE of the MAP@7 difference, 4 decimals; tab_factorial_se_supp.tex).",
        "% C53: the verdict clauses for every outcome. \\nFxAbstractPointer = C50 (d)'s fixed sentence, empty when \\nFxAbstractMild prints.",
        "% PREREG_v6 (when its outputs exist): \\nFxMildKeepVerdict, \\nFxMildLeads (every R2 of Wh / W0h), \\nFxMildThesis,",
        "% \\nFxMildThesisRare, \\nFxMildThesisRareLead, \\nFxAbstractMild, \\nFxWordsAbstractCFiftyMild, \\nFxIcNzero, \\nFxIcNzeroRare; with",
        "% the N0 analysis \\nFxInterpStart / \\nFxAbstractInterp end their first sentence with PREREG_v6 (c)'s clause when they name Instacart.",
        "% C55 (8): the budget sentence's clause \"so its cost at 60 trees depends on the budget\" only when W at B60 is H somewhere.",
        "% PREREG_v6 6 (d) with C54 (2), C55 (3): \\nFxConclMild carries 6 (d)'s sentence when the abstract would exceed 250 words with it",
        "% (then \\nFxAbstractMild is empty and \\nFxAbstractPointer prints); \\nFxWordsAbstractFree / Registered / Total: the abstract's words.",
        "% PREREG_v5 (b): Instacart's W cell read from instacart_w_factorial.json and merged into Instacart's analysis (merge_instacart_w).",
        "% PREREG_v8 (in force when any mulan_<ds>_n0_{b60,bstar}_factorial.json exists, or with --with-v8): \\nFxVeightNzero{Bstar,Bsixty} and",
        "% \\nFxVeightNzeroRare{Bstar,Bsixty} (6 (b), Supp. S8), \\nFx<Tag>VeightNzero<Cell>{Cap,Trees,Moved,MapCategory,...} per comparison cell,",
        "% \\nFxCatTableCtwoKey (6 (a)), the start sentence's same-start clause over the benchmarks and Instacart (6 (c)), and 6 (e)'s counts",
        "% \\nFxNSameStartSettings, \\nFxNSettingsByDataset, \\nFxNoSameStartSettings, \\nFxSameStartVerb. C63 (1): \\nFxKeepVerdictSameStart (the",
        "% abstract's keep-weight sentence with the same-start clause; Section 6 prints \\nFxKeepVerdict); \\nFxWordsAbstractCSixtyThree[Mild].",
        "% C60 (8): \\nFxAbstractOverflowNote prints in the Limitations when the registered sentences alone push the abstract over 250 words.",
        "% PREREG_v9 (in force when any santander_lgbm_n0_{b60,bstar}_factorial.json exists, or with --with-v9): \\nFxVnineNzero{Bstar,Bsixty} and",
        "% \\nFxVnineNzeroRare{Bstar,Bsixty} (6 (b), Supp. S8), \\nFxSlgbmVnineNzero<Cell>{Cap,Trees,Moved,MapCategory,...} per comparison cell; Santander",
        "% LightGBM joins the same-start clauses (6 (c)) and the counts by dataset (6 (e): Santander counted once, with a twin on LightGBM only).",
    ]
    lines = head + [f"\\newcommand{{\\nFx{k}}}{{{v}}}" for k, v in num.items()] + tail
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


KEPT_BODY_SEP = "1.5pt"  # the body table's \tabcolsep with the C49 "kept" column (2.5pt without it)
KEPT_COMMENT = ("% Kept (C49, C51 (4)): at B* (Instacart: its fixed cell), default start / weighted-prior start: W or W0 the weighted arm "
                "is kept, N the twin, ? undecided, -- no such comparison. The caption must say so.")


def write_body_table(path: Path, cells: dict, results: dict, kept: dict[str, dict[str, str]] | None = None) -> None:
    """Two rows per setting (B60, B*): for each start the MAP@7 category with the median of twin minus weighted over
    the draws (3 decimals) and the rare-tercile recall@7 category with its median (2 decimals); then the (cap/trees)
    that each arm selected on the full data for that budget. Instacart: its fixed cell (W0; W beside it under
    PREREG_v5, in the same row). bookmarks (PREREG_v5): two rows after enron.
    kept (C49): a last column "kept at B*, W/W0" in the B* rows and Instacart's row (keep_cell); the B60 rows end as
    before."""
    lay = layout_of_cells(cells)
    k_head = ("", "", "") if kept is None else (r" & ", r" & kept", r" & ")  # the marks stand in the B* rows
    L = [
        TABLE_HEAD + " (each arm at its own",
        "% selection). Category code and median twin - weighted over the draws (leading zero dropped); R1$_4$: four draws.",
        "% Selected c/T: the cap and"
        " trees each arm selected on the validation rows of the full-data fits. No caption here; the paper supplies it.",
    ]
    if kept is not None:
        L.append(KEPT_COMMENT)
    L += [
        r"\begingroup\setlength{\tabcolsep}{" + ("2.5pt" if kept is None else KEPT_BODY_SEP) + r"}\footnotesize",
        r"\begin{tabular}{@{}llccccccc" + ("" if kept is None else "c") + "@{}}",
        r"\toprule",
        r" & & \multicolumn{2}{c}{default} & \multicolumn{2}{c}{weighted-prior} & \multicolumn{3}{c}{selected}" + k_head[0] + r" \\",
        r" & & \multicolumn{2}{c}{start (W)} & \multicolumn{2}{c}{start (W0)} & \multicolumn{3}{c}{$c$/$T$}" + k_head[1] + r" \\",
        r"\cmidrule(lr){3-4}\cmidrule(lr){5-6}\cmidrule(l){7-9}" + ("" if kept is None else r"\cmidrule(l){10-10}"),
        r" & & MAP@7 & rare & MAP@7 & rare & W & W0 & N" + k_head[2] + r" \\",
        r"\midrule",
    ]
    for s in lay.settings:
        cs, sel = cells[s.key], selection(results.get(s.key), s)
        head = (s.name.split(" ", 1) + [""])[:2]  # "Santander" over "LightGBM"
        for i, b in enumerate(BUDGETS):
            row = [head[i], BUDGET_TEX[b]]
            four = [table_cell(cs[(a, b, PRIMARY, m)], MEDIAN_DECIMALS[m]) for a in ARMS for m in ("map", "rare")]
            row += [r"\multicolumn{4}{c}{incomplete}"] if set(four) == {"incomplete"} else four
            row += [sel_cell(sel[(a, b)]) for a in (*ARMS, TWIN)]
            if kept is not None and b == KEEP_BUDGET:
                row.append(keep_cell(kept, s.key))
            L.append(" & ".join(row) + r" \\")
    cs, sel = cells[INSTACART.key], selection(results.get(INSTACART.key), INSTACART, lay)
    ic = {a: [table_cell(cs[(a, FIXED, PRIMARY, m)], MEDIAN_DECIMALS[m]) for m in ("map", "rare")] if a in lay.ic_arms else [r"\mbox{--}", r"\mbox{--}"] for a in ARMS}
    L.append(r"\midrule")
    L.append(" & ".join(["Instacart", "fixed", *ic["w"], *ic["w0"], sel_cell(sel[("w", FIXED)]) if "w" in lay.ic_arms else r"\mbox{--}",
                         sel_cell(sel[("w0", FIXED)]), sel_cell(sel[(TWIN, FIXED)]), *([] if kept is None else [keep_cell(kept, INSTACART.key)])]) + r" \\")
    if V8_KEY in cells:  # PREREG_v8 6 (a), (g) and PREREG_v9 6 (g): W0 against N0, one row per comparison cell, W0's columns only;
        # Santander LightGBM's two rows (PREREG_v9) before the benchmarks' (PREREG_v8), each setting's name split over its two rows
        L.append(r"\midrule")
        L.append(V8_BODY_COMMENT)
        L.append(r"\multicolumn{" + str(9 + (0 if kept is None else 1)) + r"}{@{}l}{" + body_group_label(cells) + r"} \\")
        for s in same_start_settings(cells):
            head = (s.name.split(" ", 1) + [""])[:2]  # "Santander" over "LightGBM", as the settings' rows print it
            for i, tag in enumerate(V8_TAGS):
                cm, cr = v8_cell(cells, s.key, tag, "map"), v8_cell(cells, s.key, tag, "rare")
                budget = V8_TAG_TEX[tag] + (V8_BODY_C2 if v8_moved(s.key, tag) else "")
                two = [table_cell(cm, MEDIAN_DECIMALS["map"]), table_cell(cr, MEDIAN_DECIMALS["rare"])]
                mid = [r"\multicolumn{4}{c}{incomplete}"] if set(two) == {"incomplete"} else [r"\mbox{--}", r"\mbox{--}", *two]
                cell = sel_cell(SAME_START_CELLS[s.key][tag]["cell"])
                L.append(" & ".join([head[i], budget, *mid, r"\mbox{--}", cell, cell, *([] if kept is None else [r"\mbox{--}"])]) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


V8_BODY_COMMENT = ("% PREREG_v8 / PREREG_v9: the rows under \"twin N0\": W0 against the unweighted twin started at the weighted arm's prior, at the B60 and B* "
                   "comparison cells (c2: both arms at cap 2 with W0's trees; Santander LightGBM at W0's own cells), W0's columns only; c/T: the comparison cell of both arms.")
V8_BODY_GROUP = r"twin N0 (PREREG\_v8)"  # the group's label row when PREREG_v8 alone is in force; the caption explains the rows (a long label would widen the table)
V8_BODY_C2 = r"\rlap{" + V8_C2_MARK + "}"  # zero width: the mark hangs into the column gap so the budget column keeps its width


def body_group_label(cells: dict) -> str:
    """Supp. Table S-F's group label over the "twin N0" rows, naming the plans in force: "twin N0 (PREREG\\_v8)", "(PREREG\\_v9)"
    or "(PREREG\\_v8, v9)"."""
    plans = plans_in_force(cells)
    if plans == [PLAN_V8]:
        return V8_BODY_GROUP
    return r"twin N0 (PREREG\_" + ", ".join(PLAN_SHORT[p] for p in plans) + ")"


def write_v8_means_table(path: Path, cells: dict, v8: dict) -> None:
    """PREREG_v8 6 (a), (g) and PREREG_v9 6 (g), for the supplement (Table S-F, continued): per same-start setting (Santander
    LightGBM first, then the benchmarks) and comparison cell the cell (cap/trees; c2 when moved), and per utility W0's and
    N0's calibrated means over the analysed draws (read_levels: W_cal is W0, N_cal is N0), the category and the median
    difference N0 minus W0; incomplete when pending."""
    L = [
        "% AUTO-GENERATED by scripts/make_factorial_display.py -- do not edit. PREREG_v8 6 (a), (g) and PREREG_v9 6 (g): W0 against N0 on",
        "% Santander LightGBM (v9, W0's own cells) and the four benchmarks (v8) at the B60 and B* comparison cells (the plans' section 2; c2: both",
        "% arms at cap 2 with W0's trees): calibrated means of W0 and N0 over the analysed draws (descriptive), the registered category and the",
        "% median N0 minus W0, MAP@7 and rare-tercile recall@7.",
        r"\begingroup\setlength{\tabcolsep}{2pt}\footnotesize",
        r"\begin{tabular}{@{}llccccccccc@{}}",
        r"\toprule",
        r" & & & \multicolumn{4}{c}{MAP@7} & \multicolumn{4}{c}{rare-tercile recall@7} \\",
        r"\cmidrule(lr){4-7}\cmidrule(l){8-11}",
        r" & cell & $c$/$T$ & W0 & N0 & cat. & median & W0 & N0 & cat. & median \\",
        r"\midrule",
    ]
    for s in same_start_settings(cells):
        head = (s.name.split(" ", 1) + [""])[:2]  # "Santander" over "LightGBM"
        for i, tag in enumerate(V8_TAGS):
            res = v8.get(s.key, {}).get(tag)
            lv = read_levels(res, FIXED, "w0")
            row = [head[i], V8_TAG_TEX[tag] + (V8_C2_MARK if v8_moved(s.key, tag) else ""), sel_cell(SAME_START_CELLS[s.key][tag]["cell"])]
            for m in METRIC_KEYS:
                c = v8_cell(cells, s.key, tag, m)
                if c is None or c.code == "incomplete":
                    row += ["incomplete", r"\mbox{--}", r"\mbox{--}", r"\mbox{--}"]
                    continue
                w0 = mean_over({d: w for d, (w, _n) in lv[m].items()}, c.draws)
                n0 = mean_over({d: n for d, (_w, n) in lv[m].items()}, c.draws)
                nd = MEAN_DECIMALS[m]
                row += [mean_tex(w0, nd), mean_tex(n0, nd), table_cell(c), short(c.median, MEDIAN_DECIMALS[m])]
            L.append(" & ".join(row) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


def pair_cell(cm: Cell, cr: Cell) -> str:
    return "incomplete" if cm.code == cr.code == "incomplete" else f"{table_cell(cm)} / {table_cell(cr)}"


def write_categories_table(path: Path, cells: dict, kept: dict[str, dict[str, str]] | None = None, mild_kept: dict[str, dict[str, str]] | None = None,
                           n0: dict | None = None) -> None:
    """One row per setting: for each (start, budget) the MAP@7 / rare-tercile recall@7 categories.
    kept (C49): a last column "kept at B*, W/W0" in every row (keep_cell). PREREG_v6, only when its outputs exist:
    mild_kept, a second kept column for the milder weight (marks Wh / W0h / N / ?) in the rows of its five settings;
    n0 (the cells of W0 against N0), a row after Instacart's with W0's column only."""
    pair = pair_cell
    with_v8 = V8_KEY in cells  # PREREG_v8 6 (a): the column group "W0 vs N0" (B60 / B* comparison cells) after the W0 columns
    k_head = ("", "", "") if kept is None else (r" & ", r" & ", r" & kept")
    m_head = ("", "", "") if mild_kept is None else (r" & ", r" & ", r" & mild")
    v_head = ("", "", "") if not with_v8 else (r" & \multicolumn{2}{c}{" + V8_COLUMN_HEAD + "}", r" & & ", r" & B60 & B$^{*}$")
    L = [
        TABLE_HEAD + " (each arm at its own",
        "% selection). Cell: MAP@7 category / rare-tercile recall@7 category; R1$_4$: four draws. No caption here.",
    ]
    if kept is not None:
        L.append(KEPT_COMMENT)
    if mild_kept is not None or n0 is not None:
        L.append(MILD_COMMENT)
    if with_v8:
        L.append(V8_COMMENT)
    L += [
        # with the two W0 vs N0 columns the word-coded form needs the smaller size and separation to stay inside the LNCS text width
        r"\begingroup\setlength{\tabcolsep}{" + ("1.5pt}\\scriptsize" if with_v8 else "3pt}\\footnotesize"),
        r"\begin{tabular}{@{}lcccc" + ("cc" if with_v8 else "") + ("" if kept is None else "c") + ("" if mild_kept is None else "c") + "@{}}",
        r"\toprule",
        r" & \multicolumn{2}{c}{default} & \multicolumn{2}{c}{weighted-prior}" + v_head[0] + k_head[0] + m_head[0] + r" \\",
        r" & \multicolumn{2}{c}{start (W)} & \multicolumn{2}{c}{start (W0)}" + v_head[1] + k_head[1] + m_head[1] + r" \\",
        r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}" + (r"\cmidrule(lr){6-7}" if with_v8 else ""),
        r" & B60 & B$^{*}$ & B60 & B$^{*}$" + v_head[2] + k_head[2] + m_head[2] + r" \\",
        r"\midrule",
    ]
    lay = layout_of_cells(cells)

    def v8(key: str) -> str:
        if not with_v8:
            return ""
        if key not in cells[V8_KEY]:  # no same-start twin at fixed cells under a plan in force (Santander XGBoost, bookmarks, Instacart's rows)
            return " & " + NO_COMPARISON + " & " + NO_COMPARISON
        return "".join(" & " + pair(v8_cell(cells, key, tag, "map"), v8_cell(cells, key, tag, "rare")).replace(" / ", "/").replace("incomplete", CAT_INCOMPLETE)
                       + (V8_C2_MARK if v8_moved(key, tag) else "") for tag in V8_TAGS)

    def k(key: str) -> str:
        out = v8(key)
        out += "" if kept is None else " & " + keep_cell(kept, key)
        if mild_kept is not None:
            out += " & " + (keep_cell(mild_kept, key, MILD_ARM_MARK) if key in mild_kept else NO_COMPARISON)
        return out

    for s in lay.settings:
        cs = cells[s.key]
        four = [pair(cs[(a, b, PRIMARY, "map")], cs[(a, b, PRIMARY, "rare")]) for a in ARMS for b in BUDGETS]
        L.append(f"{s.name} & " + (r"\multicolumn{4}{c}{incomplete}" if set(four) == {"incomplete"} else " & ".join(four)) + k(s.key) + r" \\")
    cs = cells[INSTACART.key]
    L.append(r"\midrule")
    ic = {a: r"\multicolumn{2}{c}{fixed cell: " + pair(cs[(a, FIXED, PRIMARY, "map")], cs[(a, FIXED, PRIMARY, "rare")]) + "}" for a in lay.ic_arms}
    L.append("Instacart & " + ic.get("w", r"\mbox{--} & \mbox{--}") + " & " + ic["w0"] + k(INSTACART.key) + r" \\")
    if n0 is not None:  # PREREG_v6 (b): W0 against N0, the twin started at the same point; an en dash in both kept columns
        dashes = v8(INSTACART.key) + ("" if kept is None else " & " + NO_COMPARISON) + ("" if mild_kept is None else " & " + NO_COMPARISON)
        L.append(N0_ROW_LABEL + r" & \mbox{--} & \mbox{--} & \multicolumn{2}{c}{fixed cell: " + pair(n0[("w0", FIXED, PRIMARY, "map")], n0[("w0", FIXED, PRIMARY, "rare")]) + "}" + dashes + r" \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


V8_COMMENT = ("% PREREG_v8 6 (a), PREREG_v9 6 (a): \"W0 vs N0\" = W0 against the unweighted twin started at the weighted arm's prior on the four benchmarks (v8) and "
              "Santander LightGBM (v9, W0's own cells), at the B60 and B* comparison cells (MAP@7 / rare); c2: both arms at cap 2 with W0's trees (W0's own cap is "
              "below 2); -- elsewhere. The caption must carry the key.")


N0_ROW_LABEL = r"Instacart, twin N0"
MILD_COMMENT = ("% PREREG_v6: \"mild\" = the kept column of the milder weight sqrt(n_neg/n_pos), Wh / W0h (marks W / W0 / N / ?; -- where it "
                "was not run); \"Instacart, twin N0\" = W0 against the unweighted twin started at the same point.")


def write_mild_table(path: Path, cells: dict, mild_kept: dict[str, dict[str, str]]) -> None:
    """PREREG_v6 (a), for the supplement: every category of the milder weight (Wh from the default start, W0h from the
    weighted prior, against PREREG_v4's twin) over its five settings, laid out as the category table, with its kept
    column."""
    mc = cells[MILD_KEY]
    L = [
        "% AUTO-GENERATED by scripts/make_factorial_display.py -- do not edit. PREREG_v6 (a), the milder weight sqrt(n_neg/n_pos):",
        "% Wh from the default start, W0h from the weighted prior, each at its own selection against PREREG_v4's twin.",
        "% Cell: MAP@7 category / rare-tercile recall@7 category. Kept at B*: default / weighted-prior start (W, W0: the weighted arm Wh, W0h; N: the twin; ?: undecided).",
        r"\begingroup\setlength{\tabcolsep}{3pt}\footnotesize",
        r"\begin{tabular}{@{}lccccc@{}}",
        r"\toprule",
        r" & \multicolumn{2}{c}{default} & \multicolumn{2}{c}{weighted-prior} &  \\",
        r" & \multicolumn{2}{c}{start (Wh)} & \multicolumn{2}{c}{start (W0h)} &  \\",
        r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}",
        r" & B60 & B$^{*}$ & B60 & B$^{*}$ & kept \\",
        r"\midrule",
    ]
    for s in MILD_LAYOUT.settings:
        cs = mc[s.key]
        four = [pair_cell(cs[(a, b, PRIMARY, "map")], cs[(a, b, PRIMARY, "rare")]) for a in ARMS for b in BUDGETS]
        L.append(f"{s.name} & " + (r"\multicolumn{4}{c}{incomplete}" if set(four) == {"incomplete"} else " & ".join(four)) + " & " + keep_cell(mild_kept, s.key, MILD_ARM_MARK) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


def write_se_table(path: Path, cells: dict) -> None:
    """C46 (3), for the supplement: the mean within-draw bootstrap SE of the difference (twin minus weighted), MAP@7 /
    rare-tercile recall@7, 4 decimals (leading zero dropped), laid out as the category table."""
    def se(c: Cell) -> str:
        x = c.mean_se
        return r"\mbox{--}" if x is None else f"{x:.{SE_DECIMALS}f}".replace("0.", ".", 1)

    def pair(cm: Cell, cr: Cell) -> str:
        return "incomplete" if cm.mean_se is None and cr.mean_se is None else f"{se(cm)} / {se(cr)}"

    lay = layout_of_cells(cells)
    L = [
        "% AUTO-GENERATED by scripts/make_factorial_display.py -- do not edit. C46 (3): mean within-draw bootstrap SE of the",
        "% difference twin - weighted over the analysed draws, MAP@7 / rare-tercile recall@7, the primary comparison (each arm at",
        "% its own selection); leading zeros dropped. No caption here.",
        r"\begingroup\setlength{\tabcolsep}{3pt}\footnotesize",
        r"\begin{tabular}{@{}lcccc@{}}",
        r"\toprule",
        r" & \multicolumn{2}{c}{default} & \multicolumn{2}{c}{weighted-prior} \\",
        r" & \multicolumn{2}{c}{start (W)} & \multicolumn{2}{c}{start (W0)} \\",
        r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}",
        r" & B60 & B$^{*}$ & B60 & B$^{*}$ \\",
        r"\midrule",
    ]
    for s in lay.settings:
        cs = cells[s.key]
        four = [pair(cs[(a, b, PRIMARY, "map")], cs[(a, b, PRIMARY, "rare")]) for a in ARMS for b in BUDGETS]
        L.append(f"{s.name} & " + (r"\multicolumn{4}{c}{incomplete}" if set(four) == {"incomplete"} else " & ".join(four)) + r" \\")
    cs = cells[INSTACART.key]
    L.append(r"\midrule")
    ic = {a: r"\multicolumn{2}{c}{fixed cell: " + pair(cs[(a, FIXED, PRIMARY, "map")], cs[(a, FIXED, PRIMARY, "rare")]) + "}" for a in lay.ic_arms}
    L.append("Instacart & " + ic.get("w", r"\mbox{--} & \mbox{--}") + " & " + ic["w0"] + r" \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


SECONDARY = (("map_at_3", "MAP@3"), ("map_at_5", "MAP@5"), ("map_at_10", "MAP@10"), ("ndcg_at_k", "NDCG@7"), ("p_at_k", "P@7"), ("psp_at_k", "PSP@7"))


def short(x: float | None, nd: int = 3) -> str:
    """A signed difference for the tables: +.021 / $-$.004 (leading zero dropped); missing: an en dash."""
    if x is None:
        return r"\mbox{--}"
    v = f"{x:+.{nd}f}".replace("0.", ".", 1)
    return f"$-${v[1:]}" if v.startswith("-") else v


def write_secondary_table(path: Path, results: dict, instacart_w: bool = False) -> None:
    """Descriptive; no decision. Per setting and primary comparison, for each secondary metric: the median of twin
    minus weighted over the draws with (draws whose sign agrees with MAP@7's / draws), and [min, max] below."""
    lay = layout_of(results, instacart_w)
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
    for s in lay.all:
        L.append(r"\midrule")
        L.append(r"\multicolumn{" + str(1 + len(SECONDARY)) + r"}{@{}l}{\emph{" + s.name + r"}} \\")
        res = results.get(s.key)
        for a, b, c in comparisons(s, lay):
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


def ic_arm_in(p: tuple[str, str], lay: Layout) -> str | None:
    """The Instacart arm drawn in panel p: W0 in INSTACART_PANEL; W (PREREG_v5) in the default-start B60 panel."""
    return next((a for a in lay.ic_arms if IC_PANEL[a] == p), None)


def _text_measure(fig):
    """text_w(s, size, bold) in pt for a figure."""
    rend = fig.canvas.get_renderer()

    def text_w(s: str, size: float = FIG_PT, bold: bool = False) -> float:
        t = fig.text(0, 0, s, fontsize=size, fontweight="bold" if bold else "normal")
        w = t.get_window_extent(rend).width * 72 / fig.dpi
        t.remove()
        return w

    return text_w


def display_rows(labels: list[str], groups: dict[str, tuple[str, str]], gap_before: int | None = None, gap: float = 0.5) -> list[tuple[str, str, int | None, float]]:
    """The rows as drawn: ("group", name, None, y) before the first member of a group, ("row", label, index, y) for
    each labels[index] (a grouped label prints its member name). y in row units, 0 at the top, one unit per row;
    `gap` extra units before labels[gap_before]."""
    out: list[tuple[str, str, int | None, float]] = []
    y, seen = 0.0, set()
    for i, lab in enumerate(labels):
        if gap_before is not None and i == gap_before:
            y -= gap
        g = groups.get(lab)
        if g and g[0] not in seen:
            seen.add(g[0])
            out.append(("group", g[0], None, y))
            y -= 1
        out.append(("row", g[1] if g else lab, i, y))
        y -= 1
    return out


FIG_PANEL_WORDS = BUDGET_WORDS  # panel titles: B60 cap tuned, B* cap and trees tuned
FIG_BOX_H = 7.8  # the category and verdict boxes of the per-draw figures, pt (a row is ROW_PITCH_PT)


def draw_figure(cells: dict, out: Path, stem: str, metrics: tuple[str, ...], panels=PANELS, verdicts: bool = True) -> tuple[float, float]:
    """Panels = (start, budget) of the primary comparison, grouped by start under a title in words; rows = the
    settings in the verdict matrix's order (the two Santander learners under one group label; Instacart's fixed cell in
    INSTACART_PANEL only, its W cell under PREREG_v5 in the default-start B60 panel); per draw a marker with its 95%
    cluster interval (h0 on top); a zero line and the registered margin as a shaded band; to the right of each panel
    the category as the verdict matrix's glyph (a corner mark: fewer than five draws); at the right margin, with
    verdicts, the kept verdict per start (C49 at B*, Instacart at its fixed cell) as keep / drop. Every text FIG_PT.
    Returns (width, height) in cm."""
    import matplotlib  # noqa: PLC0415

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt  # noqa: PLC0415
    from matplotlib.ticker import FuncFormatter, MaxNLocator  # noqa: PLC0415

    plt.rcParams.update({"pdf.fonttype": 42, "font.size": FIG_PT, "hatch.linewidth": 0.35})
    pt = 1 / 72
    lay = layout_of_cells(cells)
    rows = [*lay.settings, INSTACART]
    kept = keep_verdicts(cells, lay) if verdicts else None
    drows = display_rows([s.name for s in lay.settings] + [INSTACART.name], ROW_GROUPS, gap_before=len(lay.settings), gap=INSTACART_GAP)
    y_of = {i: y for kind, _, i, y in drows if kind == "row"}
    ylo, yhi = min(y for *_, y in drows) - 0.55, 0.55
    block_h = (yhi - ylo) * ROW_PITCH_PT
    title_h, tick_h, xlabel_h, gap_h = 20.5, 9.5, 9.5, 3.0
    height_pt = title_h + len(metrics) * (block_h + tick_h + xlabel_h) + (len(metrics) - 1) * gap_h + 1.0
    W, H = FIG_WIDTH_IN / pt, height_pt
    fig = plt.figure(figsize=(FIG_WIDTH_IN, H * pt))
    text_w = _text_measure(fig)

    def panel_cell(s: Setting, p: tuple[str, str], m: str) -> Cell | None:
        if s is INSTACART:
            a = ic_arm_in(p, lay)
            return None if a is None else cells[s.key][(a, FIXED, PRIMARY, m)]
        return cells[s.key][(p[0], p[1], PRIMARY, m)]

    label_w = max([text_w(lab) + 3.0 for kind, lab, _, _ in drows if kind == "row"] + [text_w(lab) + 1.0 for kind, lab, _, _ in drows if kind == "group"])
    box_pad, box_gap = 3.0, 1.5
    ann_w = {}
    for p in panels:
        words = [glyph(c) for s in rows for m in metrics if (c := panel_cell(s, p, m)) is not None]
        ann_w[p] = max(text_w(g.label, FIG_PT, g.bold) for g in words) + box_pad + box_gap
    gap_w, group_gap = 3.0, 3.0
    vbox = max(text_w(g.label, FIG_PT, g.bold) for g in KEEP_GLYPH.values()) + box_pad
    verdict_w = (2 * vbox + 1.2 + 4.0) if kept is not None else 0.0
    panel_w = (W - label_w - sum(ann_w.values()) - gap_w * (len(panels) - 1) - group_gap - verdict_w - 1.0) / len(panels)
    if panel_w < 24.0:
        raise SystemExit(f"{stem}: panels of {panel_w:.1f} pt are too narrow for the draws")

    # the x range of each metric row, shared by its panels (the band has the same width in every panel)
    xlim = {}
    for m in metrics:
        lo, hi = -1.25 * EPS[m], 1.25 * EPS[m]
        for p in panels:
            for s in rows:
                c = panel_cell(s, p, m)
                for (a, b), x in zip(c.ci95, c.points) if c is not None else ():
                    lo, hi = min(lo, a, x), max(hi, b, x)
        pad = 0.06 * (hi - lo)
        xlim[m] = (lo - pad, hi + pad)
    # as many ticks as fit: a label is at most about "−0.025" wide
    n_bins = {m: max(1, int(panel_w // (text_w("−0.025") + 5.0)) - 1) for m in metrics}
    ov = fig.add_axes((0, 0, 1, 1), zorder=5)  # boxes and titles, in pt
    ov.set_xlim(0, W)
    ov.set_ylim(0, H)
    ov.axis("off")

    y_top = H - title_h
    for mi, m in enumerate(metrics):
        y0 = y_top - block_h

        def ypt(y: float, y0: float = y0) -> float:  # a row coordinate in pt
            return y0 + (y - ylo) / (yhi - ylo) * block_h

        for kind, lab, _, y in drows:  # group labels, left-aligned in the label column
            if kind == "group":
                ov.text(0.5, ypt(y), lab, ha="left", va="center", fontsize=FIG_PT)
        x0 = label_w
        spans: dict[str, list[float]] = {}
        for pi, p in enumerate(panels):
            if pi and p[0] != panels[pi - 1][0]:
                x0 += group_gap
            ax = fig.add_axes((x0 / W, y0 / H, panel_w / W, block_h / H))
            ax.axvspan(-EPS[m], EPS[m], color=GRAY, alpha=0.2, lw=0)
            ax.axvline(0.0, color="black", lw=0.6)
            for i, s in enumerate(rows):
                c = panel_cell(s, p, m)
                if c is None:
                    continue
                y, col = y_of[i], COLOUR[s.learner]
                for d, x, ci in zip(c.draws, c.points, c.ci95):
                    yy = y + DRAW_OFFSETS[d] if d < len(DRAW_OFFSETS) else y
                    ax.plot(ci, [yy, yy], color=col, lw=0.45, solid_capstyle="butt", zorder=2)
                    ax.plot([x], [yy], "o", color=col, ms=1.5, mew=0, zorder=3)
                g = glyph(c)
                bw, bx = ann_w[p] - box_gap, x0 + panel_w + box_gap
                _box(ov, bx, ypt(y) - FIG_BOX_H / 2, bw, FIG_BOX_H, g)
                _word(ov, bx + bw / 2, ypt(y), g, FIG_PT)
                if c.reduced:
                    _reduced_mark(ov, bx + bw - 0.3, ypt(y) + FIG_BOX_H / 2 - 0.3, g)
            ax.set_xlim(*xlim[m])
            ax.set_ylim(ylo, yhi)
            ax.xaxis.set_major_locator(MaxNLocator(nbins=n_bins[m], steps=[1, 2, 2.5, 5, 10]))
            ax.xaxis.set_major_formatter(FuncFormatter(_tick))
            ax.tick_params(axis="x", labelsize=FIG_PT, pad=1.0, length=2.0, width=0.5)
            ax.spines["bottom"].set_linewidth(0.5)
            for side in ("top", "right", "left"):
                ax.spines[side].set_visible(False)
            ax.set_yticks([y_of[i] for i in range(len(rows))])
            if pi == 0:
                ax.set_yticklabels([lab for kind, lab, _, _ in drows if kind == "row"], fontsize=FIG_PT)
                ax.tick_params(axis="y", length=0, pad=2.0)
            else:
                ax.tick_params(axis="y", left=False, labelleft=False)
            if mi == 0:  # the budget in words, centred over the panel and its category boxes
                ov.text(x0 + (panel_w + ann_w[p]) / 2, y0 + block_h + 1.0, FIG_PANEL_WORDS[p[1]], ha="center", va="bottom", fontsize=FIG_PT)
            spans.setdefault(p[0], [x0, 0.0])[1] = x0 + panel_w + ann_w[p]
            x0 += panel_w + ann_w[p] + gap_w
        if mi == 0:  # the start over its panels, with a rule
            for a, (sx0, sx1) in spans.items():
                ov.text((sx0 + sx1) / 2, H - 5.0, START_GROUP[a], ha="center", va="center", fontsize=FIG_PT)
                ov.plot([sx0 + 1, sx1 - 1], [H - 9.6, H - 9.6], color="#000000", lw=0.4)
        if kept is not None:  # the verdict per start at the right margin
            vx0 = W - verdict_w + 4.0
            if mi == 0:
                ov.text(vx0 + vbox + 0.6, H - 5.0, "verdict", ha="center", va="center", fontsize=FIG_PT)
                ov.plot([vx0 + 1, vx0 + 2 * vbox + 0.2], [H - 9.6, H - 9.6], color="#000000", lw=0.4)
            for k, a in enumerate(ARMS):
                x = vx0 + k * (vbox + 1.2)
                if mi == 0:
                    ov.text(x + vbox / 2, y0 + block_h + 1.0, KEEP_ARM_MARK[a], ha="center", va="bottom", fontsize=FIG_PT)
                for i, s in enumerate(rows):
                    v = kept.get(s.key, {}).get(a)
                    yc = ypt(y_of[i])
                    if v is None:
                        ov.text(x + vbox / 2, yc, NO_COMPARISON_TEXT, ha="center", va="center", fontsize=FIG_PT, color="#9A9A9A")
                        continue
                    _box(ov, x, yc - FIG_BOX_H / 2, vbox, FIG_BOX_H, KEEP_GLYPH[v], rounded=True)
                    _word(ov, x + vbox / 2, yc, KEEP_GLYPH[v], FIG_PT)
        eps = f"{EPS[m]:g}"
        room = W - label_w - verdict_w
        for xl in (f"d = twin − weighted arm, calibrated {METRIC_TEX[m]} (> 0: the twin did better; band: ±{eps})",
                   f"d = twin − weighted arm, calibrated {METRIC_TEX[m]} (band: ±{eps})", f"twin − weighted arm, {METRIC_TEX[m]} (band: ±{eps})"):
            if text_w(xl) <= room:
                break
        ov.text(label_w + room / 2 if text_w(xl) <= room else W / 2, y0 - tick_h - xlabel_h + 1.5, xl, ha="center", va="bottom", fontsize=FIG_PT)
        y_top = y0 - tick_h - xlabel_h - gap_h
    out.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(out / f"{stem}.{ext}", dpi=300, metadata={"CreationDate": None} if ext == "pdf" else {})
    plt.close(fig)
    return round(FIG_WIDTH_IN * 2.54, 2), round(H * pt * 2.54, 2)


# ---- the verdict matrix -------------------------------------------------------------------------------------------

VM_ROW = 9.4  # a row with cells, pt
VM_GROUP_ROW = 8.4  # a group label's row, pt
VM_CELL_H = 8.4  # cell height, pt
VM_HEAD_PITCH = 8.6  # the three header lines, pt
VM_KEY_PITCH = 9.6  # the key's line pitch, pt
N0_LABEL = "Instacart, twin N0"
IC_LABEL = "Instacart, no cap"
VM_GROUPS = {**ROW_GROUPS, IC_LABEL: ("Instacart", "no cap"), N0_LABEL: ("Instacart", "twin N0")}
SS_GROUP = "same-start control: W0 vs twin N0"  # PREREG_v8 / v9: W0 against the twin started at the weighted arm's prior, at the comparison cells
SS_SUFFIX = "::n0"  # row key suffix of the same-start rows (no kept verdict)


def same_start_rows(cells: dict) -> list[tuple[str, str, dict]]:
    """(row key, row label, {("w0", budget, metric): Cell}) per same-start setting in force (PREREG_v9's Santander LightGBM
    first, then PREREG_v8's benchmarks), at the B60 and B* comparison cells; empty when neither plan is in force."""
    if V8_KEY not in cells:
        return []
    tag_of = {"B60": "b60", "Bstar": "bstar"}
    out = []
    for st in same_start_settings(cells):
        row = {("w0", b, m): v8_cell(cells, st.key, tag_of[b], m) for b in BUDGETS for m in METRIC_KEYS}
        out.append((st.key + SS_SUFFIX, st.name + ", twin N0", {k: v for k, v in row.items() if v is not None}))
    return out


def _box(ax, x: float, y: float, w: float, h: float, g: Glyph, rounded: bool = False) -> None:
    """A glyph's box, lower-left (x, y), in the axes' pt coordinates."""
    from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: PLC0415

    kw = {"facecolor": g.face, "edgecolor": g.edge, "linewidth": g.lw, "linestyle": g.ls, "hatch": g.hatch}
    if g.hatch:  # the hatch is drawn in the edge colour; the outline itself is not drawn
        kw["linewidth"] = 0.0
    if rounded:
        pad = 1.2
        ax.add_patch(FancyBboxPatch((x + pad, y + pad), w - 2 * pad, h - 2 * pad, boxstyle=f"round,pad={pad},rounding_size=2.0", **kw))
    else:
        inset = g.lw / 2  # the outline stays inside the cell
        ax.add_patch(Rectangle((x + inset, y + inset), w - 2 * inset, h - 2 * inset, **kw))


def _word(ax, x: float, y: float, g: Glyph, size: float, text: str | None = None) -> None:
    """The glyph's word centred at (x, y); on a hatch it sits on a white patch."""
    bbox = {"boxstyle": "square,pad=0.1", "facecolor": "#FFFFFF", "edgecolor": "none"} if g.hatch else None
    ax.text(x, y, g.label if text is None else text, ha="center", va="center_baseline", fontsize=size, color=g.text,
            fontweight="bold" if g.bold else "normal", bbox=bbox, zorder=7)


def verdict_rows(cells: dict, lay: Layout) -> list[tuple[str, dict]]:
    """The matrix's rows in order: the factorial settings, Instacart's fixed cell, and W0 against N0 when analysed.
    Each row maps (start, budget, metric) to its Cell; a missing key is "no such comparison"."""
    rows: list[tuple[str, dict]] = []
    for s in lay.settings:
        rows.append((s.name, {(a, b, m): cells[s.key][(a, b, PRIMARY, m)] for a in ARMS for b in BUDGETS for m in METRIC_KEYS}))
    ic = cells[INSTACART.key]
    rows.append((IC_LABEL, {(a, "B60", m): ic[(a, FIXED, PRIMARY, m)] for a in lay.ic_arms for m in METRIC_KEYS}))  # a 60-tree cell, as in Fig. 3
    if N0_KEY in cells:
        rows.append((N0_LABEL, {("w0", "B60", m): cells[N0_KEY][("w0", FIXED, PRIMARY, m)] for m in METRIC_KEYS}))
    rows += [(lab, row) for _key, lab, row in same_start_rows(cells)]
    return rows


def draw_verdicts(cells: dict, out: Path, kept: dict[str, dict[str, str]] | None, mild_kept: dict[str, dict[str, str]] | None = None,
                  stem: str = "fig_factorial_verdicts_ecir") -> tuple[float, float]:
    """The verdict matrix: rows = the factorial settings, Instacart's fixed cell (in the 60-tree columns, as in Fig. 3)
    and, when analysed, W0 against N0 (the Santander learners and the Instacart rows under a group label); columns =
    start x budget, each cell split into MAP@7 (left) and rare-tercile recall@7 (right), each half the glyph of its
    primary comparison's category (a corner mark: fewer than five draws); then the arm the registered rule keeps per
    start (C49 at B*, Instacart at its fixed cell) and, with PREREG_v6 (a), the milder weight's. A two-line key prints
    each glyph with its code. Every text FIG_PT. Returns (width, height) in cm."""
    import matplotlib  # noqa: PLC0415

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt  # noqa: PLC0415

    plt.rcParams.update({"pdf.fonttype": 42, "font.size": FIG_PT, "hatch.linewidth": 0.35})
    pt = 1 / 72
    lay = layout_of_cells(cells)
    rows = verdict_rows(cells, lay)
    ss_rows = same_start_rows(cells)
    row_keys = [s.key for s in lay.settings] + [INSTACART.key] + ([N0_KEY] if N0_KEY in cells else []) + [k for k, _l, _r in ss_rows]
    groups = {**VM_GROUPS, **{lab: (SS_GROUP, lab[: -len(", twin N0")].replace("Santander LightGBM", "Santander")) for _k, lab, _r in ss_rows}}  # LightGBM alone has an N0 on Santander (PREREG_v9); the caption says so
    tag_of = {"B60": "b60", "Bstar": "bstar"}
    drows = display_rows([r[0] for r in rows], groups, gap_before=len(lay.settings))
    W = FIG_WIDTH_IN / pt
    fig = plt.figure(figsize=(FIG_WIDTH_IN, 3.0))
    text_w = _text_measure(fig)

    # ---- columns (pt, from the left) ----
    label_w = max([text_w(lab) + 2.0 for kind, lab, _, _ in drows if kind == "row"] + [text_w(lab) + 1.0 for kind, lab, _, _ in drows if kind == "group" and lab != SS_GROUP])  # the same-start group label runs into the empty cell columns of its own row
    g_half, g_budget, g_start, g_verdict, g_mild, g_sub = 0.4, 1.8, 3.0, 3.5, 2.5, 0.8
    vw = max(text_w(g.label, FIG_PT, g.bold) for g in KEEP_GLYPH.values()) + 2.5  # one verdict sub-column
    groups = 1 + (mild_kept is not None) if kept is not None else 0
    fixed = label_w + 2 * g_budget + g_start + 4 * g_half + groups * (2 * vw + g_sub) + (g_verdict if groups else 0) + (g_mild if groups == 2 else 0)
    hw = (W - fixed - 0.5) / 8  # one half-cell
    need = max(text_w(g.label, FIG_PT, g.bold) + 2 * g.lw + 0.6 for g in GLYPH.values())  # the word inside its outline
    if hw < need:
        raise SystemExit(f"verdict matrix: half-cells of {hw:.1f} pt cannot hold the widest word ({need:.1f} pt)")
    cx: dict[tuple[str, str, str], float] = {}  # left edge of each half-cell
    x = label_w
    for ai, a in enumerate(ARMS):
        for bi, b in enumerate(BUDGETS):
            for mi, m in enumerate(METRIC_KEYS):
                cx[(a, b, m)] = x
                x += hw + (g_half if mi == 0 else 0.0)
            x += g_budget if bi == 0 else 0.0
        x += g_start if ai == 0 else 0.0
    x += -g_start + g_verdict
    vx: dict[tuple[str, str], float] = {}  # verdict sub-columns: ("n", start) and ("mild", start)
    for grp in ("n", "mild")[:groups]:
        for si, a in enumerate(ARMS):
            vx[(grp, a)] = x
            x += vw + (g_sub if si == 0 else 0.0)
        x += g_mild

    # ---- rows (pt, from the top): data rows VM_ROW, group rows VM_GROUP_ROW, 3 pt before the Instacart rows ----
    head_h = 3 * VM_HEAD_PITCH + 1.5
    yc_of: list[float] = []  # centre of each drawn row, measured down from the top of the rows
    k_gap = next(k for k, d in enumerate(drows) if d[2] == len(lay.settings))
    k_gap -= 1 if drows[k_gap - 1][0] == "group" else 0  # the gap goes before Instacart's group label
    t = 0.0
    for k, (kind, _, i, _) in enumerate(drows):
        if k == k_gap:
            t += 3.0
        h = VM_ROW if kind == "row" else VM_GROUP_ROW
        yc_of.append(t + h / 2)
        t += h
    rows_h = t
    # ---- the key: two lines ----
    key_lines = _pack_key(_verdict_key_blocks(kept is not None), W, lambda g: max(text_w(g.label, FIG_PT, g.bold) + 3.0, 11.0), text_w)
    key_h = VM_KEY_PITCH * len(key_lines) + 3.0
    H = head_h + rows_h + key_h
    fig.set_size_inches(FIG_WIDTH_IN, H * pt)
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")

    # ---- header ----
    y_a, y_b, y_c = H - 4.6, H - 4.6 - VM_HEAD_PITCH, H - 4.6 - 2 * VM_HEAD_PITCH
    for a in ARMS:
        x0, x1 = cx[(a, "B60", "map")], cx[(a, "Bstar", "rare")] + hw
        ax.text((x0 + x1) / 2, y_a, START_GROUP[a], ha="center", va="center", fontsize=FIG_PT)
        ax.plot([x0 + 1, x1 - 1], [y_a - 4.2, y_a - 4.2], color="#000000", lw=0.4)
        for b in BUDGETS:
            bx0, bx1 = cx[(a, b, "map")], cx[(a, b, "rare")] + hw
            ax.text((bx0 + bx1) / 2, y_b, BUDGET_WORDS[b], ha="center", va="center", fontsize=FIG_PT)
            for m in METRIC_KEYS:
                ax.text(cx[(a, b, m)] + hw / 2, y_c, "MAP@7" if m == "map" else "rare", ha="center", va="center", fontsize=FIG_PT, color="#333333")
    if groups:
        x0, x1 = vx[("n", "w")], vx[("mild" if groups == 2 else "n", "w0")] + vw
        ax.text((x0 + x1) / 2, y_a, "verdict", ha="center", va="center", fontsize=FIG_PT)
        ax.plot([x0 + 1, x1 - 1], [y_a - 4.2, y_a - 4.2], color="#000000", lw=0.4)
        for grp in ("n", "mild")[:groups]:
            gx0, gx1 = vx[(grp, "w")], vx[(grp, "w0")] + vw
            if groups == 2:
                ax.text((gx0 + gx1) / 2, y_b, "n−/n+" if grp == "n" else "√(n−/n+)", ha="center", va="center", fontsize=FIG_PT)
            for a in ARMS:
                ax.text(vx[(grp, a)] + vw / 2, y_c, KEEP_ARM_MARK[a], ha="center", va="center", fontsize=FIG_PT, color="#333333")

    # ---- rows ----
    for (kind, lab, i, _), ycd in zip(drows, yc_of):
        yc = H - head_h - ycd
        if kind == "group":
            ax.text(0.5, yc, lab, ha="left", va="center", fontsize=FIG_PT)
            continue
        row = rows[i][1]
        y0 = yc - VM_CELL_H / 2
        ax.text(label_w - 2.0, yc, lab, ha="right", va="center", fontsize=FIG_PT)
        for a in ARMS:
            for b in BUDGETS:
                for m in METRIC_KEYS:
                    x0 = cx[(a, b, m)]
                    c = row.get((a, b, m))
                    if c is None:
                        ax.text(x0 + hw / 2, yc, NO_COMPARISON_TEXT, ha="center", va="center", fontsize=FIG_PT, color="#9A9A9A")
                        continue
                    g = glyph(c)
                    _box(ax, x0, y0, hw, VM_CELL_H, g)
                    _word(ax, x0 + hw / 2, yc, g, FIG_PT)
                    if c.reduced:
                        _reduced_mark(ax, x0 + hw - 0.3, y0 + VM_CELL_H - 0.3, g)
                    if row_keys[i].endswith(SS_SUFFIX) and v8_moved(row_keys[i][: -len(SS_SUFFIX)], tag_of[b]):
                        ax.text(x0 + 0.7, y0 + VM_CELL_H - 0.5, "c2", ha="left", va="top", fontsize=FIG_PT - 2.5, color="#333333", zorder=8)
        for grp, verdicts in (("n", kept), ("mild", mild_kept))[:groups]:
            for a in ARMS:
                v = (verdicts or {}).get(row_keys[i], {}).get(a)
                x0 = vx[(grp, a)]
                if v is None:
                    ax.text(x0 + vw / 2, yc, NO_COMPARISON_TEXT, ha="center", va="center", fontsize=FIG_PT, color="#9A9A9A")
                    continue
                g = KEEP_GLYPH[v]
                _box(ax, x0, y0, vw, VM_CELL_H, g, rounded=True)
                _word(ax, x0 + vw / 2, yc, g, FIG_PT)

    # ---- key ----
    y = H - head_h - rows_h - 3.0 - VM_KEY_PITCH / 2
    for line in key_lines:
        for x, kind, payload, w in line:
            if kind == "text":
                ax.text(x, y, payload, ha="left", va="center", fontsize=FIG_PT, color="#000000")
            elif kind == "mark":  # the corner mark on a plain box
                plain = Glyph("", "#FFFFFF", edge="#8C8C8C", lw=0.5)
                _box(ax, x, y - VM_CELL_H / 2, w, VM_CELL_H, plain)
                _reduced_mark(ax, x + w - 0.5, y + VM_CELL_H / 2 - 0.5, plain)
            else:  # a swatch: (glyph, rounded)
                g, rounded = payload
                _box(ax, x, y - VM_CELL_H / 2, w, VM_CELL_H, g, rounded=rounded)
                _word(ax, x + w / 2, y, g, FIG_PT)
        y -= VM_KEY_PITCH
    out.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(out / f"{stem}.{ext}", dpi=300, metadata={"CreationDate": None} if ext == "pdf" else {})
    plt.close(fig)
    return round(FIG_WIDTH_IN * 2.54, 2), round(H * pt * 2.54, 2)


KeyItem = tuple[str, object]  # ("text", str), ("swatch", (glyph, rounded)) or ("mark", None)


def _verdict_key_blocks(with_kept: bool) -> list[list[list[KeyItem]]]:
    """The key of the verdict matrix: line 1 each category glyph with its code (the definitions are Section 6's), line 2
    the verdict glyphs and the corner mark. Blocks start a new line; an entry is never split."""
    def sw(g: Glyph, rounded: bool = False) -> KeyItem:
        return ("swatch", (g, rounded))

    g = GLYPH
    cats = [[sw(g["R1"]), ("text", "R1")], [sw(g["R4"]), ("text", "R4")], [sw(g["R3"]), ("text", "R3")], [sw(g["R2"]), ("text", "R2")],
            [sw(g["R5+"]), sw(g["R5"]), sw(g["R5-"]), ("text", "R5")], [sw(g["incomplete"]), ("text", g["incomplete"].code)]]
    second: list[list[KeyItem]] = []
    if with_kept:
        second += [[sw(k, True), ("text", k.code)] for k in KEEP_GLYPH.values()]
        second.append([("text", NO_COMPARISON_TEXT + " none")])
    second.append([("mark", None), ("text", REDUCED_KEY)])
    return [cats, second]


def _pack_key(blocks: list[list[list[KeyItem]]], width: float, swatch_w: Callable[[Glyph], float], text_w: Callable[[str], float]) -> list[list[tuple[float, str, object, float]]]:
    """Lay the key's entries out left to right: each block starts a new line, and an entry that would pass the
    figure's width starts another. Returns the lines as (x, kind, payload, width) items."""
    def w_of(k: str, p: object) -> float:
        return swatch_w(p[0]) if k == "swatch" else 11.0 if k == "mark" else text_w(p)

    lines: list[list[tuple[float, str, object, float]]] = []
    for block in blocks:
        line: list[tuple[float, str, object, float]] = []
        x = 0.0
        for entry in block:
            ws = [w_of(k, p) for k, p in entry]
            w = sum(ws) + 1.2 * (len(ws) - 1)
            if w > width:
                raise SystemExit(f"verdict matrix: a key entry is {w:.0f} pt wide, the figure {width:.0f} pt")
            if line and x + w > width:
                lines.append(line)
                line, x = [], 0.0
            for (k, p), wi in zip(entry, ws):
                line.append((x, k, p, wi))
                x += wi + 1.2
            x += 4.0
        lines.append(line)
    return lines


# ---- C55 (1) and (5): the numeric category table (the body's Table 2) and Supp. Table S-J --------------------------
# Written 2026-09-26 on the synthetic mocks only, before any Santander, bookmarks or Instacart result was opened.
# Marks (ruling D-16: monochrome), keyed in the caption through \nFxCatTableKey. amssymb glyphs (main.tex loads amssymb;
# \diamond, \approx and the arrows are LaTeX's own): R1 and R4 by different marks, R2 and R3 their own, R5 by its sign
# pattern (wording(): mixed, "R5+" every draw above zero = the twin ahead in every draw, "R5-" the arm ahead likewise).
CAT_MARK = {"R1": r"\blacktriangledown", "R4": r"\triangledown", "R2": r"\blacktriangle", "R3": r"\approx",
            "R5": r"\diamond", "R5+": r"\diamond\!\downarrow", "R5-": r"\diamond\!\uparrow"}
CAT_INCOMPLETE = "inc."  # fewer than three draws (PREREG_v4 section 5); no mean is printed for such a cell
CAT_TABLE_MARKS_KEY = (r"$\blacktriangledown$ R1 and $\triangledown$ R4, the twin ahead; $\blacktriangle$ R2, the arm ahead; $\approx$ R3, within the margin; "
                       r"$\diamond$ R5 ($\diamond\!\downarrow$ / $\diamond\!\uparrow$: the twin / the arm ahead in every draw, within the margin at the median); "
                       r"inc.: fewer than three draws; ")
CAT_TABLE_K_KEY = {"cell": "(k) after a mark: k draws", "comparison": "(k) after a MAP@7 mark or a B60 pair: that comparison's draws, both utilities"}
CAT_TABLE_KEY = CAT_TABLE_MARKS_KEY + CAT_TABLE_K_KEY["cell"]  # the key of the default placement; cat_table_key() follows K_PLACEMENT


def cat_table_key() -> str:
    return CAT_TABLE_MARKS_KEY + CAT_TABLE_K_KEY[K_PLACEMENT]
CAT_TABLE_LNW_KEY = r"$\ln w$: the median over labels of $\ln(n_-/n_+)$ on the fitted rows, from the label counts"
CAT_TABLE_KEPT_KEY = (r"Kept at B$^{*}$ (Instacart: its cell), default / weighted-prior start: N the twin, W or W0 the weight, ? undecided, "
                      r"-- no comparison; the $\sqrt{\cdot}$ column: Wh, W0h")
# The kept group's headers (panel round 1, P2, 2026-09-27): the group title names the two slots of a kept cell (default-start
# arm W / weighted-prior arm W0) and the milder weight's column names its arms, so a reader does not take "N/W0" for a
# budget pair; both strings enter the width model (HEAD_GROUPS, estimate_table_width).
KEPT_GROUP_HEAD = "kept W / W0"
MILD_COLUMN_HEAD = r"$\sqrt{\cdot}$ Wh / W0h"
NUMERIC_SEPS = (4.0, 3.0, 2.0, 1.5)  # \tabcolsep candidates, pt, the widest that fits is used (choose_layout)
NUMERIC_SIZES = ((r"\scriptsize", 8.0), (r"\tiny", 7.0))  # llncs: \scriptsize is 8 pt, \tiny 7 pt (measured 2026-09-26); 7 pt is the last resort
NUMERIC_LABEL = {"santander_lgbm": "Santander LGBM", "santander_xgb": "Santander XGB"}  # row labels shorter than Setting.name (the spec's layout)
K_STYLE = "text"  # the "(k)" after a mark: "text" = (4) at the table's size; "super" = \textsuperscript{(4)}
# Where "(k)" prints (--k-placement). "cell": on every mark of a cell analysed in fewer than five draws, C55 (1)(b)'s
# letter. "comparison" (the default since the author's ruling of 2026-09-26, to be recorded in the opening record C60):
# once per comparison, on the MAP@7 mark at B* and after the B60 pair, since the
# two utilities of one comparison are analysed in the same draws (the test rows, hence the rare denominator, are the
# same in every draw; numeric_rows refuses otherwise); it saves about 40 pt on a row analysed in fewer than five draws.
K_PLACEMENTS = ("cell", "comparison")
K_PLACEMENT = "comparison"
MEAN_DECIMALS = {"map": 3, "rare": 2}  # the calibrated means (C55 (1)(c)); leading zero dropped
# Width model of the numeric table, so that the generator picks a \tabcolsep (and, as a last resort, \tiny) that fits the
# LNCS text width whatever the outcome prints (a row with "(k)" on every mark is 80 pt wider than a clean row; the
# adversarial fix F1 asks for page fit on incomplete mocks too). Widths in pt measured with \settowidth in llncs at
# \scriptsize (cmr, T1) on 2026-09-26; kerning is ignored (about 1 pt per cell), a margin covers it. The pdflatex test
# compares the estimate with the compiled width.
TEXTWIDTH_PT = 347.12354  # llncs \textwidth (12.2 cm)
WIDTH_MARGIN_PT = 6.0  # the model is within about 3 pt of pdflatex on the mocks (tests); the margin covers kerning and word spacing
CHAR_W = {**{c: 3.98514 for c in "0123456789ag"}, "b": 4.41559, "c": 3.55469, "d": 4.41559, "e": 3.55469, "f": 2.47856, "h": 4.41559, "i": 2.26334, "j": 2.47856,
          "k": 4.20036, "l": 2.26334, "m": 6.56784, "n": 4.41559, "o": 3.98514, "p": 4.41559, "q": 4.20036, "r": 3.12424, "s": 3.16728, "t": 3.12424, "u": 4.41559,
          "v": 4.20036, "w": 5.70694, "x": 4.20036, "y": 4.20036, "z": 3.55469, "A": 5.90134, "B": 5.58891, "C": 5.70694, "D": 6.01936, "E": 5.37369, "F": 5.15846,
          "G": 6.18599, "H": 5.90134, "I": 2.88818, "J": 4.08234, "K": 6.11656, "L": 4.94324, "M": 7.19269, "N": 5.90134, "O": 6.13739, "P": 5.37369, "Q": 6.13739,
          "R": 5.80414, "S": 4.41559, "T": 5.70694, "U": 5.90134, "V": 5.90134, "W": 8.05359, "X": 5.90134, "Y": 5.90134, "Z": 4.84604, ".": 2.26334, ",": 2.26334,
          "(": 3.12424, ")": 3.12424, "/": 3.98514, "?": 3.76991, "@": 6.13739, "-": 2.69379, " ": 2.69379, ":": 2.26334, "$": 0.0, "{": 0.0, "}": 0.0, "!": 0.0}
TOKEN_W = {r"\blacktriangledown": 5.40279, r"\triangledown": 5.40279, r"\blacktriangle": 5.40279, r"\approx": 6.25002, r"\diamond": 4.09723,
           r"\diamond\!\downarrow": 9.10495, r"\diamond\!\uparrow": 9.10495, r"\,": 1.36574, r"\quad": 7.97028, r"\mbox{--}": 3.98514,
           r"$\ln w$": 14.01973, r"$n_-/n_+$": 25.5396, r"$\sqrt{\cdot}$": 8.94447, r"MAP@7, B$^{*}$": 43.31686, "rare-tercile": 37.9213,
           r"recall@7, B$^{*}$": 43.59457, "B60": 13.55919, "kept": 15.07965, "W0": 12.03873, r"\textsuperscript": 0.0}
HEAD_GROUPS = (((2, 3, 4), (r"MAP@7, B$^{*}$",)), ((5, 6, 7), ("rare-tercile", r"recall@7, B$^{*}$")), ((8, 9), ("B60",)), (None, (KEPT_GROUP_HEAD,)))  # None: the kept columns
V8_HEAD_GROUP = ((10, 11), (V8_COLUMN_HEAD,))  # PREREG_v8 6 (a): the "W0 vs N0" group (B60 / B* comparison cells) before the kept columns


def head_groups(with_v8: bool) -> tuple:
    return (*HEAD_GROUPS[:3], V8_HEAD_GROUP, HEAD_GROUPS[3]) if with_v8 else HEAD_GROUPS
_TOKEN_RE = re.compile("|".join(re.escape(t) for t in sorted(TOKEN_W, key=len, reverse=True)) + "|.")


def tex_width(s: str, scale: float = 1.0) -> float:
    """The estimated width in pt of a generated cell or header string at \\scriptsize (scale 1) from TOKEN_W and CHAR_W."""
    return scale * sum(TOKEN_W.get(t, CHAR_W.get(t, 4.0)) for t in _TOKEN_RE.findall(s))


def numeric_cells(rows: list[dict], with_mild: bool, with_v8: bool = False) -> list[list[str]]:
    """The body rows of the numeric table as cell strings (write_numeric_table joins them with " & "). with_v8 (PREREG_v8
    6 (a)): two cells "W0 vs N0" (the B60 and the B* comparison cell) after the B60 pair, MAP@7 mark / rare mark with the
    "c2" superscript on a moved cell before its "(k)"; an en dash where the setting has no such comparison."""
    out = []
    for r in rows:
        tail = ([_v8_tex(r.get("v8", {}).get(tag) if r.get("v8") else None, r.get("v8_moved", {}).get(tag, False)) for tag in V8_TAGS] if with_v8 else []) \
            + [r["kept"]] + ([r["mild"]] if with_mild else [])
        if r["incomplete"]:
            out.append([r["label"], lnw_tex(r["ln_w"]), r"\multicolumn{8}{c}{incomplete}", *tail])
            continue
        mark_only = r["kind"] == "n0"
        body = []
        for m in ("map", "rare"):
            nd = MEAN_DECIMALS[m]
            body.append(_slot_tex(r[m][TWIN], nd))
            for a in ARMS:  # the rare cell's "(k)" is left out when the MAP@7 cell of the same comparison prints it (K_PLACEMENT "comparison")
                k = not (m == "rare" and r["map"].get(a) is not None and r["rare"].get(a) is not None and shared_k(r["map"][a][1], r["rare"][a][1]))
                body.append(_slot_tex(r[m].get(a), nd, mark_only, k))
        body += [_b60_tex(r["b60"]["w"]), _b60_tex(r["b60"]["w0"])]
        out.append([r["label"], lnw_tex(r["ln_w"]), *body, *tail])
    return out


def estimate_table_width(cells: list[list[str]], with_mild: bool, sep: float, scale: float = 1.0, with_v8: bool = False) -> float:
    """Sum of the columns' widest cell (header cells included), 2 sep per column less the two @{} edges, plus what a
    group header wider than its columns adds. with_v8: the two "W0 vs N0" columns before the kept columns."""
    nv = 2 if with_v8 else 0
    ncol = 11 + nv + (1 if with_mild else 0)
    head2 = [None, r"$\ln w$", "N", "W", "W0", "N", "W", "W0", "W", "W0"] + (["B60", r"B$^{*}$"] if with_v8 else []) + [r"$n_-/n_+$"] + ([MILD_COLUMN_HEAD] if with_mild else [])
    col = [tex_width(h, scale) if h else 0.0 for h in head2]
    for row in cells:
        if len(row) < ncol:  # an "incomplete" row spans the eight middle columns
            row = row[:2] + [""] * 8 + row[3:]
        for i, c in enumerate(row):
            col[i] = max(col[i], tex_width(c, scale))
    total = sum(col) + 2 * sep * ncol - 2 * sep
    for idx, heads in head_groups(with_v8):
        idx = idx or tuple(range(10 + nv, ncol))
        have = sum(col[i] for i in idx) + 2 * sep * (len(idx) - 1)
        total += max(0.0, max(tex_width(h, scale) for h in heads) - have)
    return total


def choose_layout(cells: list[list[str]], with_mild: bool, with_v8: bool = False) -> dict:
    """The first (size, \\tabcolsep) of NUMERIC_SIZES x NUMERIC_SEPS whose estimated width is within TEXTWIDTH_PT less
    WIDTH_MARGIN_PT; the last candidate with a note when none fits."""
    cands = [{"size": size_cmd, "size_pt": size_pt, "tabcolsep_pt": sep, "estimated_width_pt": round(estimate_table_width(cells, with_mild, sep, size_pt / 8.0, with_v8), 2)}
             for size_cmd, size_pt in NUMERIC_SIZES for sep in NUMERIC_SEPS]
    chosen = next((c for c in cands if c["estimated_width_pt"] <= TEXTWIDTH_PT - WIDTH_MARGIN_PT), None)
    if chosen is None:
        chosen = cands[-1]
        print(f"note: the numeric category table's estimated width {chosen['estimated_width_pt']} pt exceeds the text width at every candidate layout", file=sys.stderr)
    return {**chosen, "textwidth_pt": TEXTWIDTH_PT, "fits": chosen["estimated_width_pt"] <= TEXTWIDTH_PT - WIDTH_MARGIN_PT, "candidates": cands}
LNW_DECIMALS = 2
LEVEL_TOL = 1e-9  # |(N_cal - W_cal) - delta.point| per draw: the levels must be the ones the difference was taken from
NUMERIC_TABLE = "tab_factorial_numeric_body.tex"
WORDS_TABLE = "tab_factorial_categories_body.tex"
TABLE2 = "tab_factorial_table2_body.tex"  # the body's Table 2: NUMERIC_TABLE or WORDS_TABLE by --category-table
SJ_TABLE = "tab_factorial_secondary_categories_supp.tex"
CATEGORY_TABLE_FORMS = ("numeric", "words")
N0_NUMERIC_LABEL = r"\quad W0 vs N0"  # C55 (1)(f): N0's mean in the twin's column, W0's mark only, en dashes in both kept columns
NUMERIC_HEAD = "% AUTO-GENERATED by scripts/make_factorial_display.py -- do not edit. C55 (1): the numeric category table (the body's Table 2)."


def cat_mark(c: Cell) -> str:
    """The mark of a cell's registered category, in math (without $): CAT_MARK by wording(), "(k)" appended below
    five draws (F2, per cell); CAT_INCOMPLETE (text) below three."""
    if c.code == "incomplete":
        return CAT_INCOMPLETE
    return CAT_MARK[wording(c)] + (f"({c.n})" if c.reduced else "")


def k_tex(c: Cell) -> str:
    """The "(k)" after a printed mark, in text: (4), or \\textsuperscript{(4)} with K_STYLE "super"."""
    if not c.reduced:
        return ""
    return f"({c.n})" if K_STYLE == "text" else f"\\textsuperscript{{({c.n})}}"


def mark_tex(c: Cell, k: bool = True) -> str:
    """A mark on its own (the B60 columns, S-J, the N0 row): $glyph$ then its "(k)" (unless k is False, K_PLACEMENT
    "comparison" printing it once elsewhere); inc. for an incomplete cell."""
    if c.code == "incomplete":
        return CAT_INCOMPLETE
    return f"${CAT_MARK[wording(c)]}$" + (k_tex(c) if k else "")


def shared_k(cm: Cell, cr: Cell) -> bool:
    """K_PLACEMENT "comparison" and both cells of the comparison analysed, in the same (reduced) draws: one "(k)"."""
    return K_PLACEMENT == "comparison" and cm.code != "incomplete" and cr.code != "incomplete" and cm.reduced and cm.n == cr.n


def fmt_mean(x: float, nd: int) -> str:
    s = f"{x:.{nd}f}"
    return s[1:] if s.startswith("0.") else s


def mean_tex(x: float | None, nd: int, c: Cell | None = None, k: bool = True) -> str:
    """A calibrated mean, .612, with the arm's mark inline after it (.604 followed by the mark, then "(k)" unless k is
    False); the twin (c None) without a mark; an en dash without a value; "inc." for an incomplete cell (no mean is
    printed)."""
    if c is not None and c.code == "incomplete":
        return CAT_INCOMPLETE
    if x is None:
        return NO_COMPARISON
    if c is None:
        return f"${fmt_mean(x, nd)}$"
    # the mark in braces: an ordinary symbol, so that a relation (\approx) gets no thick space after the number
    return f"${fmt_mean(x, nd)}\\,{{{CAT_MARK[wording(c)]}}}$" + (k_tex(c) if k else "")


def read_levels(res: dict | None, budget: str, arm: str, cmp: str = PRIMARY) -> dict[str, dict[int, tuple[float, float]]]:
    """{metric: {draw: (the weighted arm's calibrated level, the twin's)}} from blk["arms"] (W_cal, N_cal; each
    {map_at_k, rare_tercile_recall_at_k}) of the per-draw blocks, over the draws whose difference the category used
    (blk[dkey] not None). Checks per draw: twin minus weighted equals the block's point within LEVEL_TOL, and a rare
    level is None exactly when delta_rare is None. Never reads delta.point as a level."""
    out: dict[str, dict[int, tuple[float, float]]] = {m: {} for m in METRIC_KEYS}
    if res is None:
        return out
    for d in res.get("draws", []):
        blk = res.get("per_draw", {}).get(d, {}).get(budget, {}).get(arm, {}).get(cmp)
        if blk is None:
            continue
        arms = blk.get("arms")
        if not isinstance(arms, dict) or "W_cal" not in arms or "N_cal" not in arms:
            raise SystemExit(f"refused: {res.get('setting')} {d} {budget}/{arm}/{cmp}: no arm levels (arms.W_cal / arms.N_cal) in the per-draw block")
        for m, (mkey, dkey) in METRIC_KEYS.items():
            w, n, delta = arms["W_cal"].get(mkey), arms["N_cal"].get(mkey), blk.get(dkey)
            if delta is None:
                if w is not None or n is not None:
                    raise SystemExit(f"refused: {res.get('setting')} {d} {budget}/{arm}/{cmp}/{mkey}: a level without a difference")
                continue
            if w is None or n is None:
                raise SystemExit(f"refused: {res.get('setting')} {d} {budget}/{arm}/{cmp}/{mkey}: a difference without both levels")
            if abs((float(n) - float(w)) - float(delta["point"])) > LEVEL_TOL:
                raise SystemExit(f"refused: {res.get('setting')} {d} {budget}/{arm}/{cmp}/{mkey}: twin - weighted = {float(n) - float(w):.9f} "
                                 f"but the block's point is {float(delta['point']):.9f}")
            out[m][int(d[1:])] = (float(w), float(n))
    return out


def setting_levels(res: dict | None, budget: str, arms: tuple[str, ...]) -> dict[str, dict[str, dict[int, float]]]:
    """{metric: {TWIN: {draw: level}, arm: {draw: level}}} of the primary comparison at `budget`: each weighted arm over
    its own analysed draws, the twin over the union of them. Refuses if the twin's level of one draw differs between
    the arms' blocks (the primary comparison shares one twin cell per budget)."""
    out: dict[str, dict[str, dict[int, float]]] = {m: {TWIN: {}} for m in METRIC_KEYS}
    for a in arms:
        lv = read_levels(res, budget, a)
        for m in METRIC_KEYS:
            out[m][a] = {d: w for d, (w, _n) in lv[m].items()}
            for d, (_w, n) in lv[m].items():
                have = out[m][TWIN].get(d)
                if have is not None and abs(have - n) > LEVEL_TOL:
                    raise SystemExit(f"refused: {res.get('setting') if res else '?'} {budget} h{d}: the twin's {m} level differs between the arms' comparisons ({have} vs {n})")
                out[m][TWIN][d] = n
    return out


def mean_over(levels: dict[int, float], draws: list[int] | None = None) -> float | None:
    xs = [levels[d] for d in (sorted(levels) if draws is None else draws) if d in levels]
    return statistics.fmean(xs) if xs else None


def label_counts(res: dict | None, prior_meta: Path | None = None) -> dict | None:
    """{"n_train", "n_pos" (per label), "source"} of a setting's fitted rows, never from a result: the analysis output's
    own "label_counts" block when it carries one (the synthetic mocks do; an analysis-day output may), else a prior-meta
    file (the run_meta.json of the twin's full fit: n_train and per_label[].n_pos) whose SHA-256 must equal the one the
    analysis recorded under inputs.prior_meta.sha256. None when neither is there (the column prints an en dash)."""
    if res is None:
        return None
    lc = res.get("label_counts")
    if lc is not None:
        return {"n_train": int(lc["n_train"]), "n_pos": [int(x) for x in lc["n_pos"]], "source": str(lc.get("source", "label_counts of the analysis output"))}
    if prior_meta is None:
        return None
    raw = prior_meta.read_bytes()
    want = (res.get("inputs", {}).get("prior_meta") or {}).get("sha256")
    got = hashlib.sha256(raw).hexdigest()
    if want is None or got != want:
        raise SystemExit(f"refused: {prior_meta.name}: SHA-256 {got[:12]} is not the prior meta the {res.get('setting')} analysis recorded ({str(want)[:12]})")
    pm = json.loads(raw.decode("utf-8"))
    return {"n_train": int(pm["n_train"]), "n_pos": [int(d["n_pos"]) for d in pm["per_label"]], "source": prior_meta.name}


def median_ln_w(counts: dict | None) -> float | None:
    """C55 (1)(d): the median over labels of ln w_j = ln((n_train - n_pos_j) / n_pos_j), the weight n_neg/n_pos on the
    fitted rows, over the labels with a positive and a negative (a constant label has no weight). Not a result."""
    if counts is None:
        return None
    n = counts["n_train"]
    xs = [math.log((n - p) / p) for p in counts["n_pos"] if 0 < p < n]
    return statistics.median(xs) if xs else None


def lnw_tex(x: float | None) -> str:
    return NO_COMPARISON if x is None else f"${x:.{LNW_DECIMALS}f}$"


def keep_pair(verdicts: dict[str, dict[str, str]] | None, key: str, arm_mark: dict[str, str] = KEEP_ARM_MARK) -> str:
    """The kept cell without a size command (the numeric table is \\scriptsize): default-start mark / weighted-prior
    mark, e.g. N/W0; one en dash where the setting has no such comparison at all (PREREG_v6 (a): "an en dash elsewhere")."""
    if verdicts is None or key not in verdicts:
        return NO_COMPARISON
    return f"{keep_mark(verdicts, key, 'w', arm_mark)}/{keep_mark(verdicts, key, 'w0', arm_mark)}"


def numeric_rows(cells: dict, results: dict, v6: dict | None, kept: dict[str, dict[str, str]] | None, mild_kept: dict[str, dict[str, str]] | None,
                 ln_w: dict[str, float | None]) -> list[dict]:
    """The rows of the numeric category table as data (write_numeric_table renders them): for each factorial setting
    at B* and for Instacart's cell, per metric the twin's calibrated mean over the union of the printed arms' analysed
    draws and each weighted arm's mean over its own, with the arm's Cell (its registered category is the mark); the B60
    cells; the kept marks. Then C55 (1)(f)'s "W0 vs N0" row: N0's mean in the twin's column, W0's Cell (mark only) in
    W0's, an en dash in W's and in both kept columns. Every mark is a Cell's category as the analysis recorded it;
    nothing is recategorized here. Checks (adversarial_v1 section 5): the levels match the differences (read_levels),
    one twin per budget (setting_levels), the N0 file's W0 levels equal Instacart's W0 levels in every shared draw."""
    lay = layout_of_cells(cells)
    rows: list[dict] = []
    for key, cs in cells.items():  # the two utilities of one comparison share their draws (check_draws_agree)
        if key in (MILD_KEY, V8_KEY):
            continue
        for k4, c in cs.items():
            if k4[3] == "map":
                check_draws_agree(c, cs[(k4[0], k4[1], k4[2], "rare")], f"{key} {k4[1]}/{k4[0]}/{k4[2]}")
    for key in same_start_keys(cells):
        for tag in V8_TAGS:
            check_draws_agree(v8_cell(cells, key, tag, "map"), v8_cell(cells, key, tag, "rare"), f"{v8_setting(key, tag)} fixed/w0/own")

    def block(key: str, res: dict | None, budget: str, arms: tuple[str, ...]) -> dict:
        cs = cells[key]
        lv = setting_levels(res, budget, tuple(a for a in arms if cs[(a, budget, PRIMARY, "map")].n > 0 or cs[(a, budget, PRIMARY, "rare")].n > 0))
        out: dict = {}
        for m in METRIC_KEYS:
            slots: dict = {}
            union: set[int] = set()
            for a in ARMS:
                if a not in arms:
                    slots[a] = None  # no such comparison (an en dash)
                    continue
                c = cs[(a, budget, PRIMARY, m)]
                if c.code == "incomplete":
                    slots[a] = (None, c)
                    continue
                if sorted(lv[m].get(a, {})) != list(c.draws):
                    raise SystemExit(f"refused: {key} {budget}/{a}/{m}: the levels' draws {sorted(lv[m].get(a, {}))} differ from the category's {c.draws}")
                slots[a] = (mean_over(lv[m][a], c.draws), c)
                union |= set(c.draws)
            slots[TWIN] = (mean_over(lv[m][TWIN], sorted(union)), None)
            slots["draws"] = {TWIN: sorted(union), **{a: list(cs[(a, budget, PRIMARY, m)].draws) for a in ARMS if a in arms}}
            out[m] = slots
        return out

    for s in lay.settings:
        cs = cells[s.key]
        prim = [c for (a, b, cmp, m), c in cs.items() if cmp == PRIMARY]
        row = {"kind": "setting", "key": s.key, "label": NUMERIC_LABEL.get(s.key, s.name), "ln_w": ln_w.get(s.key), "kept": keep_pair(kept, s.key),
               "mild": keep_pair(mild_kept, s.key, MILD_ARM_MARK) if mild_kept is not None else None,
               "incomplete": all(c.code == "incomplete" for c in prim)}
        if not row["incomplete"]:
            row.update(block(s.key, results.get(s.key), KEEP_BUDGET, ARMS))
            row["b60"] = {a: (cs[(a, "B60", PRIMARY, "map")], cs[(a, "B60", PRIMARY, "rare")]) for a in ARMS}
        if s.key in cells.get(V8_KEY, {}):  # PREREG_v8 6 (a), PREREG_v9 6 (a): W0 against N0 at the two comparison cells
            row["v8"] = {tag: (v8_cell(cells, s.key, tag, "map"), v8_cell(cells, s.key, tag, "rare")) for tag in V8_TAGS}
            row["v8_moved"] = {tag: v8_moved(s.key, tag) for tag in V8_TAGS}
        rows.append(row)
    ic_res = results.get(INSTACART.key)
    cs = cells[INSTACART.key]
    prim = [c for (a, b, cmp, m), c in cs.items() if cmp == PRIMARY]
    row = {"kind": "instacart", "key": INSTACART.key, "label": INSTACART.name, "ln_w": ln_w.get(INSTACART.key), "kept": keep_pair(kept, INSTACART.key),
           "mild": NO_COMPARISON if mild_kept is not None else None, "incomplete": all(c.code == "incomplete" for c in prim)}
    if not row["incomplete"]:
        row.update(block(INSTACART.key, ic_res, FIXED, lay.ic_arms))
        row["b60"] = {a: None for a in ARMS}
    rows.append(row)
    n0 = (v6 or {}).get("n0")
    if n0 is not None and N0_KEY in cells:
        n0_cells = cells[N0_KEY]
        lv_n0 = read_levels(n0, FIXED, "w0")
        lv_ic = read_levels(ic_res, FIXED, "w0") if ic_res is not None else {m: {} for m in METRIC_KEYS}
        row = {"kind": "n0", "key": N0_KEY, "label": N0_NUMERIC_LABEL, "ln_w": None, "kept": NO_COMPARISON,
               "mild": NO_COMPARISON if mild_kept is not None else None, "incomplete": False, "b60": {a: None for a in ARMS}}
        for m in METRIC_KEYS:
            c = n0_cells[("w0", FIXED, PRIMARY, m)]
            for d in sorted(set(lv_n0[m]) & set(lv_ic[m])):
                if abs(lv_n0[m][d][0] - lv_ic[m][d][0]) > LEVEL_TOL:
                    raise SystemExit(f"refused: {N0_SETTING} h{d} {m}: W0's level {lv_n0[m][d][0]} differs from Instacart's W0 level {lv_ic[m][d][0]}")
            if c.code != "incomplete" and sorted(lv_n0[m]) != list(c.draws):
                raise SystemExit(f"refused: {N0_SETTING} {m}: the levels' draws differ from the category's")
            n0_mean = None if c.code == "incomplete" else mean_over({d: n for d, (_w, n) in lv_n0[m].items()}, c.draws)
            row[m] = {TWIN: (n0_mean, None), "w": None, "w0": (None, c), "draws": {TWIN: list(c.draws), "w0": list(c.draws)}}
        rows.append(row)
    return rows


def _b60_tex(pair: tuple[Cell, Cell] | None) -> str:
    """MAP@7 mark / rare mark of one comparison at B60; with K_PLACEMENT "comparison" one "(k)" after the pair."""
    if pair is None:
        return NO_COMPARISON
    if shared_k(*pair):
        return "/".join(mark_tex(c, k=False) for c in pair) + k_tex(pair[0])
    return "/".join(mark_tex(c) for c in pair)


def _v8_tex(pair: tuple[Cell, Cell] | None, moved: bool) -> str:
    """PREREG_v8 6 (a): a "W0 vs N0" cell in the B60 columns' form (MAP@7 mark / rare mark, one "(k)" per comparison), the
    superscript "c2" on a moved cell before its "(k)" (with the per-cell "(k)" placement, after the pair); "inc." with its
    "c2" when pending or incomplete; an en dash where the setting has no such comparison."""
    if pair is None:
        return NO_COMPARISON
    sup = V8_C2_MARK if moved else ""
    cm, cr = pair
    if cm.code == "incomplete" and cr.code == "incomplete":
        return CAT_INCOMPLETE + sup
    if shared_k(cm, cr):
        return "/".join(mark_tex(c, k=False) for c in pair) + sup + k_tex(cm)
    return "/".join(mark_tex(c) for c in pair) + sup


def _slot_tex(slot: tuple[float | None, Cell | None] | None, nd: int, mark_only: bool = False, k: bool = True) -> str:
    if slot is None:
        return NO_COMPARISON
    x, c = slot
    if mark_only and c is not None:
        return mark_tex(c, k)
    return mean_tex(x, nd, c, k)


def check_draws_agree(cm: Cell, cr: Cell, where: str) -> None:
    """The two utilities of one comparison are analysed in the same draws when both are analysed (the test rows, and
    with them the rare denominator, are the same in every draw); refused otherwise, so that one "(k)" per comparison
    (K_PLACEMENT "comparison") can never be read for the wrong cell."""
    if cm.code != "incomplete" and cr.code != "incomplete" and cm.draws != cr.draws:
        raise SystemExit(f"refused: {where}: MAP@7 analysed in draws {cm.draws} but rare-tercile recall@7 in {cr.draws}")


def write_numeric_table(path: Path, rows: list[dict], with_mild: bool, with_v8: bool = False) -> dict:
    """C55 (1): one row per factorial setting (B*), Instacart's cell and W0 vs N0. Columns: setting, median ln w_j,
    MAP@7 at B* (N, W, W0), rare-tercile recall@7 at B* (N, W, W0), B60 (W, W0: MAP@7 mark / rare mark), kept
    (n_-/n_+; and sqrt for the milder weight when analysed). No bold, no sd (C55 (1)(c)). \\scriptsize with the widest
    \\tabcolsep of NUMERIC_SEPS whose estimated width fits the text width (choose_layout; \\tiny as a last resort);
    the choice is written as the line "% FXLAYOUT ..." and returned."""
    nv = 2 if with_v8 else 0
    ncol = 11 + nv + (1 if with_mild else 0)
    cols = "@{}lr" + "ccc" + "ccc" + "cc" + ("cc" if with_v8 else "") + "c" + ("c" if with_mild else "") + "@{}"
    body = numeric_cells(rows, with_mild, with_v8)
    lay = choose_layout(body, with_mild, with_v8)
    kept_first = 11 + nv
    L = [
        NUMERIC_HEAD,
        "% Rows: the factorial settings at B* (each arm at its own selection), Instacart's cell (uncapped, 60 trees) and W0 vs N0 (PREREG_v6 (b):",
        "% N0's mean in the twin's column, W0's mark only, en dashes in both kept columns). ln w: the median over labels of ln(n_neg/n_pos) on the",
        "% fitted rows, from the label counts (not a result). N, W, W0: calibrated means over the analysed draws (the twin over the union of the",
        "% arms' draws), descriptive; no sd, no bold. The mark after a mean is the arm's registered category (key: \\nFxCatTableKey); (k): k draws;",
        "% inc.: fewer than three draws. B60: the categories at 60 trees, MAP@7 / rare. Kept (C49, C51 (4), C53): default / weighted-prior start;",
        "% the sqrt column: Wh, W0h (PREREG_v6 (a)); -- no comparison. No caption here; the paper supplies it from the macros.",
        *(["% W0 vs N0 (PREREG_v8 6 (a); PREREG_v9 6 (a)): on the four benchmarks and Santander LightGBM W0 against the twin started at the weighted arm's",
           "% prior, at the B60 and B* comparison cells, MAP@7 mark / rare mark; c2 (before the \"(k)\"): both arms at cap 2 with W0's trees (key:",
           "% \\nFxCatTableCtwoKey); -- elsewhere (Santander XGBoost, bookmarks, Instacart's rows)."] if with_v8 else []),
        f"% FXLAYOUT size={lay['size_pt']:g} sep={lay['tabcolsep_pt']:g} est={lay['estimated_width_pt']:.2f} textwidth={TEXTWIDTH_PT:.2f} fits={int(lay['fits'])}"
        " (the layout the width model chose: pt of the font, \\tabcolsep, the estimated and the LNCS text width)",
        r"\begingroup\setlength{\tabcolsep}{" + f"{lay['tabcolsep_pt']:g}pt" + "}" + lay["size"],
        r"\begin{tabular}{" + cols + "}",
        r"\toprule",
        r" & & & & & \multicolumn{3}{c}{rare-tercile} & & & " + ("& & " if with_v8 else "") + ("& " if with_mild else "") + r"\\",  # the rare group's title on two lines
        r" & & \multicolumn{3}{c}{MAP@7, B$^{*}$} & \multicolumn{3}{c}{recall@7, B$^{*}$} & \multicolumn{2}{c}{B60} & "
        + (r"\multicolumn{2}{c}{" + V8_COLUMN_HEAD + "} & " if with_v8 else "") + r"\multicolumn{"
        + ("2" if with_mild else "1") + r"}{c@{}}{" + KEPT_GROUP_HEAD + r"} \\",  # c@{}: the group ends at the table's right edge; a plain c would add a \tabcolsep the width model does not count
        r"\cmidrule(lr){3-5}\cmidrule(lr){6-8}\cmidrule(lr){9-10}" + (r"\cmidrule(lr){11-12}" if with_v8 else "") + r"\cmidrule(l){" + f"{kept_first}-{ncol}" + "}",
        r" & $\ln w$ & N & W & W0 & N & W & W0 & W & W0 & " + (r"B60 & B$^{*}$ & " if with_v8 else "") + r"$n_-/n_+$" + (" & " + MILD_COLUMN_HEAD if with_mild else "") + r" \\",
        r"\midrule",
    ]
    for r, cells in zip(rows, body):
        if r["kind"] == "instacart":
            L.append(r"\midrule")
        L.append(" & ".join(cells) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    return lay


def write_secondary_categories_table(path: Path, cells: dict) -> None:
    """C55 (5), Supp. Table S-J: the categories of PREREG_v4 section 5's secondary comparison (the twin at the same
    configuration as the weighted arm; compared_cells[...]["same_config"], the analysis's "same_config" blocks) as
    marks only, one row per factorial setting, per start and budget MAP@7 mark / rare-tercile recall@7 mark. Instacart's
    fixed cell has no secondary comparison (its twin is at the same configuration): an en dash. PREREG_v6 (a)'s Wh /
    W0h rows follow, labelled, when analysed."""
    lay = layout_of_cells(cells)
    L = [
        "% AUTO-GENERATED by scripts/make_factorial_display.py -- do not edit. C55 (5), Supp. Table S-J: the secondary comparison of PREREG_v4",
        "% section 5 (the twin at the same cap and checkpoint as the weighted arm), categories as marks (key: \\nFxCatTableKey), MAP@7 / rare.",
        "% Instacart's fixed cell has no secondary comparison (-- ). Wh / W0h rows: PREREG_v6 (a), when analysed. No caption here.",
        r"\begingroup\setlength{\tabcolsep}{3pt}\footnotesize",
        r"\begin{tabular}{@{}lcccc@{}}",
        r"\toprule",
        r" & \multicolumn{2}{c}{default} & \multicolumn{2}{c}{weighted-prior} \\",
        r" & \multicolumn{2}{c}{start (W)} & \multicolumn{2}{c}{start (W0)} \\",
        r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}",
        r" & B60 & B$^{*}$ & B60 & B$^{*}$ \\",
        r"\midrule",
    ]

    def four(cs: dict) -> str:
        pairs = [(cs[(a, b, "same_config", "map")], cs[(a, b, "same_config", "rare")]) for a in ARMS for b in BUDGETS]
        if all(c.code == "incomplete" for p in pairs for c in p):
            return r"\multicolumn{4}{c}{incomplete}"
        return " & ".join(_b60_tex(p) for p in pairs)

    for s in lay.settings:
        L.append(f"{s.name} & {four(cells[s.key])}" + r" \\")
    L.append(r"\midrule")
    L.append("Instacart & " + " & ".join([NO_COMPARISON] * 4) + r" \\")
    if MILD_KEY in cells:
        L.append(r"\midrule")
        L.append(r"\multicolumn{5}{@{}l}{Wh / W0h, the milder weight $\sqrt{n_-/n_+}$ (PREREG\_v6 (a))} \\")
        for s in MILD_LAYOUT.settings:
            L.append(f"{s.name} & {four(cells[MILD_KEY][s.key])}" + r" \\")
    L += [r"\bottomrule", r"\end{tabular}", r"\endgroup"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


def cat_table_macros(lay: Layout, ln_w: dict[str, float | None]) -> dict[str, str]:
    """\\nFxCatTableKey (the mark legend with the "(k) after a mark: k draws" clause), \\nFxCatTableLnWKey,
    \\nFxCatTableKeptKey, and \\nFx<Tag>MedianLnW per setting (Instacart: \\nFxIcMedianLnW); an en dash without counts."""
    out = {"CatTableKey": cat_table_key(), "CatTableLnWKey": CAT_TABLE_LNW_KEY, "CatTableKeptKey": CAT_TABLE_KEPT_KEY}
    for s in lay.all:
        x = ln_w.get(s.key)
        out[f"{s.tag}MedianLnW"] = NO_COMPARISON if x is None else f"{x:.{LNW_DECIMALS}f}"
    return out


def numeric_record(rows: list[dict]) -> dict:
    """The means, the draws they average, the marks and the kept marks, for factorial_display.json."""
    rec: dict = {}
    for r in rows:
        e: dict = {"label": r["label"], "ln_w_median": r["ln_w"], "kept": r["kept"], "mild_kept": r["mild"], "incomplete": r["incomplete"]}
        if not r["incomplete"]:
            for m in METRIC_KEYS:
                e[m] = {"means": {a: (None if r[m].get(a) is None else r[m][a][0]) for a in (TWIN, *ARMS)},
                        "marks": {a: (None if r[m].get(a) is None else cat_mark(r[m][a][1])) for a in ARMS if r[m].get(a) is not None},
                        "draws": r[m]["draws"]}
            e["b60"] = {a: (None if r["b60"][a] is None else [cat_mark(r["b60"][a][0]), cat_mark(r["b60"][a][1])]) for a in ARMS}
        if r.get("v8"):  # PREREG_v8 6 (a)
            e["w0_vs_n0"] = {tag: {"marks": [cat_mark(r["v8"][tag][0]), cat_mark(r["v8"][tag][1])], "moved": r["v8_moved"][tag], "draws": r["v8"][tag][0].n} for tag in V8_TAGS}
        rec[r["key"]] = e
    return rec


# ---- all outputs --------------------------------------------------------------------------------------------------


def render(results: dict, inputs: dict, out: Path, figures: bool = True, legacy: bool = False, instacart_w: bool = False, v6: dict | None = None,
           abstract_free_words: int | None = None, category_table: str = "numeric", prior_meta: dict[str, Path] | None = None,
           v8: dict | None = None, mild_to_conclusion: bool = False) -> dict:
    """Every output. v6: load_v6's outputs of PREREG_v6 (their parts only when their files exist; never in legacy).
    abstract_free_words: the abstract's unregistered words, for PREREG_v6 6 (d)'s fallback (sentences()).
    category_table (C55 (1); not in legacy): which form TABLE2 (the body's Table 2) holds, "numeric" (NUMERIC_TABLE, the
    default) or "words" (WORDS_TABLE); both files are always written. prior_meta: {setting: run_meta.json of the twin's
    full fit} for the median ln w_j when the analysis output carries no label_counts (hash-checked, label_counts()).
    v8: load_v8's outputs of PREREG_v8 (in force when not None: a pending cell prints as incomplete; never in legacy)."""
    if category_table not in CATEGORY_TABLE_FORMS:
        raise SystemExit(f"refused: --category-table {category_table!r}; one of {CATEGORY_TABLE_FORMS}")
    cells = collect(results, instacart_w)
    lay = layout_of_cells(cells)
    if not legacy:
        cells.update(collect_v6(v6))
    w0_levels: dict = {"compared": 0, "mismatches": []}
    if not legacy and v8 is not None:
        check_v8_w0_cells(results, list(v8))
        cells.update(collect_v8(v8))
        w0_levels = check_v8_w0_levels(results, v8)
    sents = sentences(cells, legacy, abstract_free_words, mild_to_conclusion)
    for v in sents.values():
        check_words(v)
    out.mkdir(parents=True, exist_ok=True)
    num = macros(cells, results, sents, None if legacy else abstract_free_words)
    kept = None if legacy else keep_verdicts(cells, lay)  # C49 (not part of the 1ce7a66 forms)
    mild_kept = mild_verdicts(cells) if MILD_KEY in cells else None
    write_body_table(out / "tab_factorial_body.tex", cells, results, kept)
    write_categories_table(out / WORDS_TABLE, cells, kept, mild_kept, cells.get(N0_KEY))
    write_secondary_table(out / "tab_factorial_secondary_body.tex", results, instacart_w)
    write_se_table(out / "tab_factorial_se_supp.tex", cells)  # C46 (3)
    if mild_kept is not None:
        write_mild_table(out / "tab_factorial_mild_categories_supp.tex", cells, mild_kept)
    if V8_KEY in cells:  # PREREG_v8 6 (a), (g): N0's calibrated means in the supplement (Table S-F, continued)
        write_v8_means_table(out / V8_MEANS_TABLE, cells, v8)
    cat_rec: dict | None = None
    if not legacy:  # C55 (1) and (5): the numeric category table, Supp. Table S-J, the caption key and ln w macros
        counts = {s.key: label_counts(results.get(s.key), (prior_meta or {}).get(s.key)) for s in lay.all}
        ln_w = {k: median_ln_w(c) for k, c in counts.items()}
        rows = numeric_rows(cells, results, v6, kept, mild_kept, ln_w)
        layout = write_numeric_table(out / NUMERIC_TABLE, rows, mild_kept is not None, V8_KEY in cells)
        write_secondary_categories_table(out / SJ_TABLE, cells)
        chosen = NUMERIC_TABLE if category_table == "numeric" else WORDS_TABLE
        (out / TABLE2).write_text((out / chosen).read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
        keys = cat_table_macros(lay, ln_w)
        if V8_KEY in cells:
            keys["CatTableCtwoKey"] = CAT_TABLE_C2_KEY  # 6 (a): the caption's key for the moved cells
            keys["CatTableCtwoClause"] = "; " + CAT_TABLE_C2_KEY  # the same key as a clause Table 2's caption appends (empty when not in force)
        for v in keys.values():
            check_words(v)
        num.update(keys)
        cat_rec = {"rule": "C55 (1), (5)", "form": category_table, "table2": TABLE2, "table2_holds": chosen, "numeric": NUMERIC_TABLE, "words": WORDS_TABLE,
                   "secondary_categories": SJ_TABLE, "marks": CAT_MARK, "key": cat_table_key(), "k_placement": K_PLACEMENT, "layout": layout, "median_ln_w": ln_w,
                   "label_counts_source": {k: (None if c is None else c["source"]) for k, c in counts.items()}, "rows": numeric_record(rows)}
    write_macros(out / "factorial_numbers.tex", num)
    sizes = {}
    if figures:
        sizes["fig_factorial_ecir"] = draw_figure(cells, out, "fig_factorial_ecir", ("map", "rare"), verdicts=not legacy)
        sizes["fig_factorial_map_ecir"] = draw_figure(cells, out, "fig_factorial_map_ecir", ("map",), verdicts=not legacy)
        sizes["fig_factorial_rare_ecir"] = draw_figure(cells, out, "fig_factorial_rare_ecir", ("rare",), verdicts=not legacy)
        sizes["fig_factorial_verdicts_ecir"] = draw_verdicts(cells, out, kept, None if V8_KEY in cells else mild_kept)  # with the same-start block the milder weight's verdicts stay in Table 2 (width, load)
    categories = {s.key: {f"{a}/{b}/{c}/{m}": cell.category for (a, b, c, m), cell in cells[s.key].items()} for s in lay.all}
    record = {"plan": "prereg/PREREG_v4_factorial.md", "inputs": inputs, "missing_settings": [k for k, v in results.items() if v is None],
              "categories": categories, "sentences": sents, "figure_sizes_cm": sizes,
              "forms": "C45 (1ce7a66, for comparison)" if legacy else "C45 + C46 + C47 + C49",
              "words_abstract_block": int(num["WordsAbstractBlock"])}
    if lay.v5:
        record["prereg_v5"] = {"plan": PLAN_V5, "settings": [s.key for s in lay.settings], "instacart_arms": list(lay.ic_arms)}
        if "w" in lay.ic_arms:  # PREREG_v5 (b): the file Instacart's W cell came from (its own file, merged; or Instacart's analysis itself)
            ic_res = results.get(INSTACART.key) or {}
            merged = ic_res.get("merged_from", {}).get(INSTACART_W)
            in_file = "w" in ic_res.get("summaries", {}).get(FIXED, {})
            record["prereg_v5"]["instacart_w"] = merged["file"] if merged else inputs.get(INSTACART.key, {}).get("file", "the Instacart analysis") if in_file else \
                "absent: printed as incomplete (its slots an en dash)"
    if not legacy and abstract_free_words is not None:  # PREREG_v6 6 (d)'s fallback, C54 (2); C60 (8)'s overflow
        total = abstract_free_words + count_words(abstract_printed(sents))
        record["abstract"] = {"limit": ABSTRACT_WORD_LIMIT, "free_words": abstract_free_words, "registered_words": count_words(abstract_printed(sents)),
                              "total_words": total, "mild_moved_to_conclusion": bool(sents.get("ConclMild")), "block": "C63 (1)",
                              "overflow_registered": total > ABSTRACT_WORD_LIMIT, "free_words_min": ABSTRACT_FREE_MIN_WORDS,
                              "overflow_permitted": total > ABSTRACT_WORD_LIMIT and abstract_free_words <= ABSTRACT_FREE_MIN_WORDS}
    if kept is not None:  # C49
        record["keep_verdict"] = {"rule": "C49 / C46 (5), primary comparison at B* (Instacart: its fixed cell): kept if one utility is R2 and the "
                                  "other R2 or R3; undecided if either utility is incomplete; otherwise the twin is kept",
                                  "verdicts": kept, "sentence": sents["KeepVerdict"], "sentence_short": sents["KeepVerdictShort"]}
        record["words_abstract_c50"] = int(num["WordsAbstractCFifty"])
        record["mean_within_draw_se"] = {s.key: {f"{a}/{b}/{m}": cell.mean_se for (a, b, _c, m), cell in cells[s.key].items() if _c == PRIMARY} for s in lay.all}  # C46 (3)
    if MILD_KEY in cells or N0_KEY in cells:  # PREREG_v6
        record["prereg_v6"] = {"plan": PLAN_V6}
        if mild_kept is not None:
            record["prereg_v6"]["mild"] = {"verdicts": mild_kept, "categories": {k: {f"{a}/{b}/{c}/{m}": cell.category for (a, b, c, m), cell in v.items()} for k, v in cells[MILD_KEY].items()},
                                           "same_verdicts_as_n_neg_over_n_pos": sents["AbstractMild"] == ABSTRACT_MILD_SAME}
            record["words_abstract_c50_mild"] = int(num["WordsAbstractCFiftyMild"])
        if N0_KEY in cells:
            record["prereg_v6"]["n0"] = {f"w0/fixed/own/{m}": cells[N0_KEY][("w0", FIXED, PRIMARY, m)].category for m in METRIC_KEYS}
    for plan in plans_in_force(cells):  # PREREG_v8 / PREREG_v9: the files read (or pending), the plan's cells, every category, the sentences and counts
        keys = [k for k in PLAN_SETTINGS[plan] if k in cells[V8_KEY]]
        stem = PLAN_STEM[plan]
        record[f"prereg_{PLAN_SHORT[plan]}"] = {
            "plan": plan, "in_force": True,
            "files": {v8_setting(k, tag): (inputs[v8_setting(k, tag)]["file"] if v8_setting(k, tag) in inputs else "absent: pending, printed as incomplete")
                      for k in keys for tag in V8_TAGS},
            "cells": {k: {tag: {"w0": list(SAME_START_CELLS[k][tag]["w0"]), "comparison": list(SAME_START_CELLS[k][tag]["cell"]), "moved": v8_moved(k, tag)} for tag in V8_TAGS}
                      for k in keys},
            "categories": {v8_setting(k, tag): {f"w0/fixed/own/{m}": v8_cell(cells, k, tag, m).category for m in METRIC_KEYS} for k in keys for tag in V8_TAGS},
            "sentences": {k: sents[k] for k in (f"{stem}NzeroBstar", f"{stem}NzeroRareBstar", f"{stem}NzeroBsixty", f"{stem}NzeroRareBsixty", "KeepVerdictSameStart")},
            "counts": same_start_counts(cells, lay), "w0_level_check": w0_levels}
    if cat_rec is not None:  # C55 (1), (5)
        record["category_table"] = cat_rec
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
MOCK_SCALE = {"santander_lgbm": 1.0, "santander_xgb": 1.1, "mulan_corel5k": 1.6, "mulan_bibtex": 1.3, "mulan_corel16k": 1.2, "mulan_enron": 1.4, "instacart": 1.8,
              "mulan_bookmarks": 1.5}
MOCK_SECONDARY = {"map_at_3": 1.15, "map_at_5": 1.05, "map_at_10": 0.95, "ndcg_at_k": 0.8, "p_at_k": 0.35, "psp_at_k": -0.25}
# HYPOTHETICAL twin levels of the mocks (invented for layout only, 2026-09-26; not derived from any result): the twin's
# calibrated MAP@7 / rare-tercile recall@7 per setting, a per-draw jitter (rare: x 6), B60 below B*; each weighted arm's
# level is the twin's minus the planted difference, so that the printed means and the registered categories agree
MOCK_TWIN_LEVEL = {
    "map": {"santander_lgbm": 0.612, "santander_xgb": 0.604, "mulan_corel5k": 0.284, "mulan_bibtex": 0.457, "mulan_corel16k": 0.318, "mulan_enron": 0.561,
            "mulan_bookmarks": 0.347, "instacart": 0.253},
    "rare": {"santander_lgbm": 0.62, "santander_xgb": 0.61, "mulan_corel5k": 0.21, "mulan_bibtex": 0.38, "mulan_corel16k": 0.24, "mulan_enron": 0.33,
             "mulan_bookmarks": 0.27, "instacart": 0.19},
}
MOCK_JITTER = (0.0021, -0.0013, 0.0004, -0.0018, 0.0009)  # per draw h0..h4
MOCK_B60_OFFSET = {"map": -0.012, "rare": -0.03}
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
    # PREREG_v5, both extensions present: Santander as in the capsel runs (W R1 at both budgets, W0 R3), the four
    # benchmarks W R1 and W0 R5 with draws of both signs, bookmarks W0 R3, Instacart W R1 and W0 R2 ("ic_w": the
    # Instacart analysis holds arm w); the same category on both metrics
    "hybrid": {
        **{k: {("w0", b, m): "R3" for b in BUDGETS for m in METRIC_KEYS} for k in ("santander_lgbm", "santander_xgb")},
        **{k: {("w0", b, m): "R5" for b in BUDGETS for m in METRIC_KEYS} for k in ("mulan_corel5k", "mulan_bibtex", "mulan_corel16k", "mulan_enron")},
        "mulan_bookmarks": {("w0", b, m): "R3" for b in BUDGETS for m in METRIC_KEYS},
        "instacart": {"ic_w": True, **{("w", FIXED, m): "R1" for m in METRIC_KEYS}, **{("w0", FIXED, m): "R2" for m in METRIC_KEYS}},
    },
}
# the hybrid case as the analysis day writes it: Instacart's W cell in its own file, instacart_w_factorial.json
# (PREREG_v5 (b), factorial_analysis.py --setting instacart_w), merged by load_results
MOCK_CASES["hybrid_split"] = {**MOCK_CASES["hybrid"], "instacart": {**MOCK_CASES["hybrid"]["instacart"], "ic_w": "split"}}
# PREREG_v6 on top of the hybrid case: MILD_KEY {setting: spec} (Wh / W0h; unlisted cells R1), N0_KEY (W0 against N0)
MOCK_CASES["v6_same"] = {  # the milder weight keeps what n_neg/n_pos keeps (the twin everywhere); W0 leads N0 (R2)
    **MOCK_CASES["hybrid"], MILD_KEY: {k: {} for k in MILD_SETTINGS}, N0_KEY: {("w0", FIXED, m): "R2" for m in METRIC_KEYS},
}
MOCK_CASES["v6_diff"] = {  # W0h kept on corel5k and bibtex (R2 / R3); W0 trails N0 (R1)
    **MOCK_CASES["hybrid"],
    MILD_KEY: {**{k: {} for k in MILD_SETTINGS}, **{k: {("w0", "Bstar", "map"): "R2", ("w0", "Bstar", "rare"): "R3"} for k in ("mulan_corel5k", "mulan_bibtex")}},
    N0_KEY: {("w0", FIXED, m): "R1" for m in METRIC_KEYS},
}
# C55 (1)(b), the per-cell "(k)" and the incomplete mark on single comparisons (adversarial_v1 section 2, "Reduced cell"):
# ("draws", arm, budget): k removes that comparison's blocks from the draws beyond the first k. Santander LightGBM's W0 at
# B* in 4 draws (R3) while W keeps five; XGBoost's W at B60 in 3 draws; enron's W at B* in 2 draws (incomplete) while W0
# keeps five; W0 vs N0 in 4 draws (v6_diff's R1 on both metrics)
# PREREG_v8 on top of v6_diff, with two benchmarks where W0 leads at B* (bibtex R2/R3, enron R2/R3: the start sentence names
# them and the keep-weight rule keeps the weight there) so that every printed form of 6 (a)-(c) is exercised: corel5k a twin
# lead (R1 / R1 at B60, R4 / R3 at B*), bibtex a weighted lead at both moved cells (R2 / R2, R2 / R3), corel16k within the
# margin at B60 (R3 / R3) and mixed at its moved B* cell (R5 / R5-), enron incomplete at B60 (two draws) and within the margin
# in three draws at its moved B* cell ("(n = 3)"). V8_KEY: {setting: {tag: spec or None (pending)}}.
MOCK_CASES["v8"] = {
    **MOCK_CASES["v6_diff"],
    "mulan_bibtex": {**MOCK_CASES["v6_diff"]["mulan_bibtex"], ("w0", "Bstar", "map"): "R2", ("w0", "Bstar", "rare"): "R3"},
    "mulan_enron": {**MOCK_CASES["v6_diff"]["mulan_enron"], ("w0", "Bstar", "map"): "R2", ("w0", "Bstar", "rare"): "R3"},
    V8_KEY: {
        "mulan_corel5k": {"b60": {("w0", FIXED, "map"): "R1", ("w0", FIXED, "rare"): "R1"}, "bstar": {("w0", FIXED, "map"): "R4", ("w0", FIXED, "rare"): "R3"}},
        "mulan_bibtex": {"b60": {("w0", FIXED, "map"): "R2", ("w0", FIXED, "rare"): "R2"}, "bstar": {("w0", FIXED, "map"): "R2", ("w0", FIXED, "rare"): "R3"}},
        "mulan_corel16k": {"b60": {("w0", FIXED, "map"): "R3", ("w0", FIXED, "rare"): "R3"}, "bstar": {("w0", FIXED, "map"): "R5", ("w0", FIXED, "rare"): "R5-"}},
        "mulan_enron": {"b60": {"draws": 2}, "bstar": {"draws": 3, ("w0", FIXED, "map"): "R3", ("w0", FIXED, "rare"): "R3"}},
    },
}
# PREREG_v8 registered but only bibtex's two files present: the other six comparisons pending (printed as incomplete)
MOCK_CASES["v8_partial"] = {**MOCK_CASES["v8"], V8_KEY: {k: (MOCK_CASES["v8"][V8_KEY][k] if k == "mulan_bibtex" else {"b60": None, "bstar": None}) for k in V8_BENCHMARKS}}
# PREREG_v9 on top of the v8 case (synthetic, 2026-09-27, before any output of PREREG_v9 exists): Santander LightGBM's W0 against N0 at
# W0's own cells, within the margin on both utilities at B60 (R3 / R3) and, in four draws at B* ("(n = 4)"), the weighted arm ahead in
# every draw within the margin at the median on MAP@7 (R5-) and within the margin on rare-tercile recall@7 (R3). Santander's W0 stays R3
# against its own-tuned twin (the hybrid case, as opened), so no same-start clause names it (plan 6 (c)); the cells print in Table 2's
# "W0 vs N0" group, the S8 sentences of 6 (b) and Table S-F. Invented categories for the forms only, not a prediction.
MOCK_CASES["v9"] = {
    **MOCK_CASES["v8"],
    V8_KEY: {"santander_lgbm": {"b60": {("w0", FIXED, "map"): "R3", ("w0", FIXED, "rare"): "R3"},
                                "bstar": {"draws": 4, ("w0", FIXED, "map"): "R5-", ("w0", FIXED, "rare"): "R3"}},
             **MOCK_CASES["v8"][V8_KEY]},
}
# PREREG_v9 in force with its B* file only (the B60 comparison pending)
MOCK_CASES["v9_partial"] = {**MOCK_CASES["v9"], V8_KEY: {**MOCK_CASES["v9"][V8_KEY], "santander_lgbm": {"b60": None, "bstar": MOCK_CASES["v9"][V8_KEY]["santander_lgbm"]["bstar"]}}}
MOCK_CASES["reduced_cell"] = {
    **MOCK_CASES["v6_diff"],
    "santander_lgbm": {("draws", "w0", "Bstar"): 4, ("w0", "Bstar", "map"): "R3", ("w0", "Bstar", "rare"): "R3"},
    "santander_xgb": {("draws", "w", "B60"): 3},
    "mulan_enron": {("draws", "w", "Bstar"): 2},
    N0_KEY: {("w0", FIXED, m): "R1" for m in METRIC_KEYS} | {("draws", "w0", FIXED): 4},
}


def mock_templates(work: Path) -> tuple[dict, dict]:
    """A selection-mode and a fixed-mode output of code/factorial_analysis.py on its own synthetic arrays (the
    schema source; every value that the display reads is then planted)."""
    sys.path.insert(0, str(CODE))
    import factorial_analysis as fa  # noqa: PLC0415

    sel = fa.run_synthetic(work / "sel", "twin_lead", [60, 120, 180, 240, 300], eps_rare=EPS["rare"])
    sel["label_counts"] = _counts_of_meta(work / "sel" / fa.config_name(TWIN, "inf", "full") / "run_meta.json")
    ids = fa.write_synthetic_flat(work / "flat", "twin_lead")
    fixed = fa.analyse_synthetic_fixed(work / "flat", ids, eps_rare=EPS["rare"])
    fixed["label_counts"] = _counts_of_meta(work / "flat" / fa.FLAT_REFERENCE[TWIN] / "run_meta.json")
    return sel, fixed


def _counts_of_meta(meta: Path) -> dict:
    """The label counts of a synthetic prior meta (run_meta.json: n_train, per_label[].n_pos) as the mock outputs carry
    them under "label_counts" (C55 (1)(d): the median ln w_j comes from counts, never from a result)."""
    pm = json.loads(meta.read_text(encoding="utf-8"))
    return {"n_train": int(pm["n_train"]), "n_pos": [int(d["n_pos"]) for d in pm["per_label"]], "source": f"synthetic prior meta {meta.parent.name}/{meta.name}"}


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
    if s is not INSTACART and "selection" in res:  # a selection-mode template (PREREG_v8's fixed-mode template has no selection)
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
    if "label_counts" in res:  # C55 (1)(d): per-setting counts (the template's, thinned by the setting's scale; synthetic)
        lc = res["label_counts"]
        res["label_counts"] = {"n_train": lc["n_train"], "n_pos": [max(1, int(round(p / scale))) for p in lc["n_pos"]], "source": "synthetic mock label counts"}
    for di, d in enumerate(res["draws"]):
        if di >= n_draws:
            res["per_draw"][d] = {}
            res["missing_cells"].append(f"{d}: all cells (synthetic)")
            continue
        for b, by_arm in res["per_draw"][d].items():
            for a in list(by_arm):
                if di >= spec.get(("draws", a, b), n_draws):  # a single comparison analysed in fewer draws (per-cell "(k)" / incomplete)
                    by_arm.pop(a)
                    res["missing_cells"].append(f"{d}: {b}/{a} (synthetic)")
                    continue
                by_cmp = by_arm[a]
                for c, blk in by_cmp.items():
                    for m, (mkey, dkey) in METRIC_KEYS.items():
                        cat = spec.get((a, b, m), "R1")
                        f = (scale if cat in ("R1", "R2", "R5") else 1.0) * (4.0 if m == "rare" else 1.0)  # R3/R4/R5+/R5- unscaled
                        p = MOCK_POINTS[cat][di] * f
                        blk[dkey] = {**_interval(p, MOCK_SE[cat] * (4.0 if m == "rare" else 1.0)), **({"n_undefined_replicates": 0} if m == "rare" else {})}
                        # the arm levels the display prints (C55 (1)(c)): the twin's level is MOCK_TWIN_LEVEL's (one per
                        # setting, budget, metric and draw: one twin cell), the weighted arm's is the twin's minus the
                        # planted difference, so that levels and differences agree
                        if "arms" in blk and blk["arms"]["N_cal"].get(mkey) is not None:
                            tw = MOCK_TWIN_LEVEL[m][s.key] + (MOCK_B60_OFFSET[m] if b == "B60" else 0.0) + MOCK_JITTER[di] * (6.0 if m == "rare" else 1.0)
                            blk["arms"]["N_cal"][mkey] = tw
                            blk["arms"]["W_cal"][mkey] = tw - p
                    mp = blk["delta_map"]["point"]
                    for k, g in MOCK_SECONDARY.items():
                        sec = blk["secondary_metrics"][k]
                        sec["delta"] = mp * g + 0.0004 * (di - 2)
                        sec["twin"] = sec["weighted"] + sec["delta"]
                own, same = by_cmp.get(PRIMARY), by_cmp.get("same_config")
                if own is not None and same is not None and "arms" in own and "arms" in same:  # one weighted cell: one level in both comparisons
                    for m, (mkey, dkey) in METRIC_KEYS.items():
                        w = own["arms"]["W_cal"].get(mkey)
                        if w is not None and same.get(dkey) is not None:
                            same["arms"]["W_cal"][mkey] = w
                            same["arms"]["N_cal"][mkey] = w + same[dkey]["point"]
    recompute(res)
    for b, by_arm in res["summaries"].items():
        for a, by_cmp in by_arm.items():
            for m, (mkey, _) in METRIC_KEYS.items():
                want = spec.get((a, b, m), "R1").rstrip("+-") if min(n_draws, spec.get(("draws", a, b), n_draws)) >= 3 else "incomplete"
                got = by_cmp[PRIMARY][mkey]["decision"]["category"].split(" ", 1)[0]
                if got != want:
                    raise SystemExit(f"mock {s.key} {b}/{a}/{m}: planted {want}, categorize gives {got}")
    return res


def align_n0_mock(ic: dict | None, n0: dict) -> None:
    """The synthetic N0 file's arm levels made consistent with Instacart's (adversarial_v1 section 5, check 4): W0's
    level equals Instacart's W0 level in every shared draw; N0's is W0's plus the planted difference (N0 minus W0)."""
    for d in n0["draws"]:
        blk = n0.get("per_draw", {}).get(d, {}).get(FIXED, {}).get("w0", {}).get(PRIMARY)
        src = (ic or {}).get("per_draw", {}).get(d, {}).get(FIXED, {}).get("w0", {}).get(PRIMARY)
        if blk is None or src is None or "arms" not in blk or "arms" not in src:
            continue
        for m, (mkey, dkey) in METRIC_KEYS.items():
            w = src["arms"]["W_cal"].get(mkey)
            if w is None or blk.get(dkey) is None:
                continue
            blk["arms"]["W_cal"][mkey] = w
            blk["arms"]["N_cal"][mkey] = w + blk[dkey]["point"]


def mock_template_ic_w(work: Path) -> dict:
    """A fixed-mode output with both weighted arms, W and W0, against the twin (PREREG_v5's Instacart analysis)."""
    sys.path.insert(0, str(CODE))
    import factorial_analysis as fa  # noqa: PLC0415

    ids = fa.write_synthetic_flat(work / "flat_w", "twin_lead")
    res = fa.analyse_synthetic_fixed(work / "flat_w", ids, arms=("w", "w0", "n"), eps_rare=EPS["rare"])
    res["label_counts"] = _counts_of_meta(work / "flat_w" / fa.FLAT_REFERENCE[TWIN] / "run_meta.json")
    return res


def mock_results(case: str, work: Path, templates: tuple[dict, dict] | None = None) -> dict[str, dict | None]:
    """{setting: planted output or None}; bookmarks only when the case lists it; Instacart's W when it says "ic_w"."""
    sel_tpl, fix_tpl = templates or mock_templates(work)
    spec = MOCK_CASES[case]
    out: dict[str, dict | None] = {}
    for s in KNOWN_SETTINGS:
        if s is BOOKMARKS and s.key not in spec:
            continue
        if spec.get(s.key) is None:
            out[s.key] = None
        elif s is INSTACART:
            out[s.key] = mock_result(mock_template_ic_w(work) if spec[s.key].get("ic_w") else fix_tpl, s, spec[s.key])
            if spec[s.key].get("ic_w") == "split":  # PREREG_v5 (b): W in its own file
                out[s.key], out[INSTACART_W] = split_instacart_w(out[s.key])
        else:
            out[s.key] = mock_result(sel_tpl, s, spec[s.key])
    for key, sp in spec.get(MILD_KEY, {}).items():  # PREREG_v6 (a): factorial_analysis.py --arms wh,w0h
        r = mock_result(sel_tpl, next(s for s in SETTINGS if s.key == key), sp)
        r["setting"] = key + MILD_SUFFIX
        r["arm_configs"] = {"w": "fx_wh_c{cap}_{draw}", "w0": "fx_w0h_c{cap}_{draw}", "n": "fx_n_c{cap}_{draw}"}
        out[key + MILD_SUFFIX] = r
    if N0_KEY in spec:  # PREREG_v6 (b): the fixed mode, W0 against N0
        r = mock_result(fix_tpl, INSTACART, spec[N0_KEY])
        r["setting"] = N0_SETTING
        r["compared_cells"] = {FIXED: {"w0": {"own": {"weighted": "fx_w0_cinf_{draw}", "twin": "fx_n0_cinf_{draw}"}}}}
        align_n0_mock(out.get(INSTACART.key), r)
        out[N0_SETTING] = r
    if V8_KEY in spec:  # PREREG_v8: the fixed mode with --fixed-checkpoint, W0 against N0 in its own root, eight files
        tpl = mock_template_v8(work)
        for key, by_tag in spec[V8_KEY].items():
            s = next(x for x in SETTINGS if x.key == key)
            base = out.get(key)
            if base is not None:  # the PREREG_v4 file's W0 selection must be the plan's (check_v8_w0_cells)
                for tag in V8_TAGS:
                    cap, t = V8_CELLS[key][tag]["w0"]
                    b = V8_BUDGET_OF[tag]
                    base["selection"]["w0"][b].update({"cap": cap, "checkpoint": t, "tied_candidates": [[cap, t]]})
                    nc = base["compared_cells"][b]["w0"]["own"]["twin"]
                    base["compared_cells"][b]["w0"] = {"own": {"weighted": f"fx_w0_c{cap}_{{draw}}/T{t}", "twin": nc},
                                                       "same_config": {"weighted": f"fx_w0_c{cap}_{{draw}}/T{t}", "twin": f"fx_n_c{cap}_{{draw}}/T{t}"}}
            for tag in V8_TAGS:
                sp = by_tag.get(tag)
                if sp is None:  # pending: no file
                    continue
                r = mock_result(tpl, s, sp)
                cap, t = V8_CELLS[key][tag]["cell"]
                r["setting"] = v8_setting(key, tag)
                r["fixed_cells"] = {"w0": f"fx_w0_c{cap}_{{draw}}", TWIN: f"{v8_ds(key)}/fx_n0_c{cap}_{{draw}}"}
                r["layout"] = f"T{t}"
                r["compared_cells"] = {FIXED: {"w0": {"own": v8_compared_cell(key, tag)}}}
                r.pop("selection", None)
                r.pop("checkpoints", None)
                align_v8_mock(base, r, tag)
                out[v8_setting(key, tag)] = r
    return out


V8_BUDGET_OF = {"b60": "B60", "bstar": "Bstar"}


def mock_template_v8(work: Path) -> dict:
    """A fixed-mode output of code/factorial_analysis.py in PREREG_v8's form, on its own synthetic arrays: the T<k> layout
    (write_synthetic), W0's cell under the PREREG_v4-like root and N0's configurations in their own root (the twin's arrays
    copied there under <ds>/fx_n0_c<cap>_<draw>, as the queue lays them out), analysed with --fixed-checkpoint (flat=False),
    so that the schema (run_meta_check, layout "T<k>", the twin recorded as parent/name) is the analysis's own. Every value
    the display reads is planted afterwards (mock_result)."""
    sys.path.insert(0, str(CODE))
    import shutil  # noqa: PLC0415

    import factorial_analysis as fa  # noqa: PLC0415

    root = work / "v8_arrays"
    if not (root / "fx_n_cinf_full" / "run_meta.json").is_file():
        ids = fa.write_synthetic(root, "twin_lead", [60])
        other = work / "v8_n0_root" / "corel5k"
        for d in fa.DRAWS_DEFAULT:
            src = root / fa.config_name(TWIN, "inf", d)
            shutil.copytree(src, other / f"fx_n0_cinf_{d}", dirs_exist_ok=True)
        (work / "v8_ids.txt").write_text(str(ids), encoding="utf-8")
    ids = Path((work / "v8_ids.txt").read_text(encoding="utf-8"))
    fixed = {"w0": "fx_w0_cinf_{draw}", TWIN: str(work / "v8_n0_root" / "corel5k" / "fx_n0_cinf_{draw}")}
    res = fa.analyse_fixed("mulan_corel5k_n0_b60", root, root / "fx_n_cinf_full" / "run_meta.json", ids, 7, fa.EPS_MAP, EPS["rare"], list(fa.DRAWS_DEFAULT), fixed, None,
                           flat=False, checkpoint=60)
    res["label_counts"] = _counts_of_meta(root / "fx_n_cinf_full" / "run_meta.json")
    return res


def align_v8_mock(base: dict | None, r: dict, tag: str) -> None:
    """The synthetic N0 file's W0 levels made equal to the PREREG_v4 mock's W0 levels at that budget (check_v8_w0_levels);
    N0's level is W0's plus the planted difference (N0 minus W0)."""
    if base is None:
        return
    b = V8_BUDGET_OF[tag]
    for d in r["draws"]:
        blk = r.get("per_draw", {}).get(d, {}).get(FIXED, {}).get("w0", {}).get(PRIMARY)
        src = base.get("per_draw", {}).get(d, {}).get(b, {}).get("w0", {}).get(PRIMARY)
        if blk is None or src is None or "arms" not in blk or "arms" not in src:
            continue
        for m, (mkey, dkey) in METRIC_KEYS.items():
            w = src["arms"]["W_cal"].get(mkey)
            if w is None or blk.get(dkey) is None:
                continue
            blk["arms"]["W_cal"][mkey] = w
            blk["arms"]["N_cal"][mkey] = w + blk[dkey]["point"]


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
    ap.add_argument("--with-bookmarks", action="store_true", help="PREREG_v5: show bookmarks even without its analysis file (as incomplete)")
    ap.add_argument("--with-instacart-w", action="store_true", help="PREREG_v5: show Instacart's W cell even when the analysis lacks it (as incomplete)")
    ap.add_argument("--with-v8", action="store_true",
                    help="PREREG_v8 in force without its analysis files: the W0 vs N0 column, rows, sentences and clauses print as pending (incomplete)")
    ap.add_argument("--with-v9", action="store_true",
                    help="PREREG_v9 in force without its analysis files: Santander LightGBM's W0 vs N0 cells, rows, sentences and clauses print as pending (incomplete)")
    ap.add_argument("--legacy-c45", action="store_true", help="the forms of 1ce7a66 (settings one by one; the override lead = the override), for comparison only")
    ap.add_argument("--abstract-tex", type=Path, default=None,
                    help="the main.tex whose abstract's unregistered words decide PREREG_v6 6 (d)'s fallback (default: publications/ecir/main.tex when it exists)")
    ap.add_argument("--abstract-free-words", type=int, default=None, help="the abstract's unregistered words, in place of --abstract-tex")
    ap.add_argument("--no-abstract", action="store_true", help="decide no fallback (PREREG_v6 6 (d)'s sentence stays in the abstract)")
    ap.add_argument("--mild-to-conclusion", action="store_true",
                    help="C69: print PREREG_v6 6 (d)'s sentence in the Conclusion by C54 (2)'s route although the abstract is within the limit")
    ap.add_argument("--category-table", choices=CATEGORY_TABLE_FORMS, default="numeric",
                    help=f"C55 (1): the form of the body's Table 2 ({TABLE2}): numeric (default) or words; both files are written")
    ap.add_argument("--prior-meta", action="append", default=[],
                    help="setting=path of the twin's full-fit run_meta.json (n_train, per_label[].n_pos) for the median ln w_j when the analysis "
                         "output carries no label_counts; its SHA-256 must be the one the analysis recorded")
    ap.add_argument("--k-placement", choices=K_PLACEMENTS, default=K_PLACEMENT,
                    help='where the numeric table prints "(k)": on every reduced cell\'s mark (cell, C55 (1)(b)\'s letter, default) or once per '
                         "comparison (on the MAP@7 mark at B* and after the B60 pair), which is narrower")
    args = ap.parse_args(argv)
    globals()["K_PLACEMENT"] = args.k_placement  # module-level: read by the numeric table's writers
    files = {}
    known = [s.key for s in KNOWN_SETTINGS] + [INSTACART_W] + [k + MILD_SUFFIX for k in MILD_SETTINGS] + [N0_SETTING] + list(SAME_START_FILES)
    for f in args.file:
        k, sep, v = f.partition("=")
        if not sep or k not in known:
            ap.error(f"--file expects setting=path with setting in {known}, got {f!r}")
        files[k] = Path(v)
    prior_meta: dict[str, Path] = {}
    for f in args.prior_meta:
        k, sep, v = f.partition("=")
        if not sep or k not in [s.key for s in KNOWN_SETTINGS]:
            ap.error(f"--prior-meta expects setting=path with setting in {[s.key for s in KNOWN_SETTINGS]}, got {f!r}")
        prior_meta[k] = Path(v)
    if args.mock:
        if args.in_dir or files:
            ap.error("--mock takes no --in / --file")
        with tempfile.TemporaryDirectory() as td:
            write_inputs(mock_results(args.mock, Path(td)), args.out / "inputs")
        args.in_dir = args.out / "inputs"
    elif args.in_dir is None and not files:
        ap.error("give --in, --file or --mock")
    results, inputs = load_results(args.in_dir, files, args.with_bookmarks)
    v6, v6_inputs = load_v6(args.in_dir, files)
    inputs.update(v6_inputs)
    # PREREG_v8 / PREREG_v9: each in force when any of its files exists (eight / two) or with its flag (--with-v8 / --with-v9)
    v8, v8_inputs = load_v8(args.in_dir, files, args.with_v8, args.with_v9)
    inputs.update(v8_inputs)
    for plan, names in PLAN_FILES.items():
        if v8 is not None and any(k in v8 for k in PLAN_SETTINGS[plan]) and sum(n in v8_inputs for n in names) < len(names):
            print(f"note: {plan}: {len(names) - sum(n in v8_inputs for n in names)} of its {len(names)} analysis files are absent: those comparisons print as pending (incomplete)",
                  file=sys.stderr)
    # PREREG_v5 is in force when either of its analyses is there (bookmarks; Instacart's W file) or is asked for: then
    # Instacart's W cell has its slots, incomplete (an en dash in the macros) when its file is absent, never a silent blank
    instacart_w = args.with_instacart_w or BOOKMARKS.key in results
    if instacart_w and INSTACART_W not in inputs:
        print(f"note: {INSTACART_W}_factorial.json is absent: PREREG_v5 (b)'s Instacart W cell prints as incomplete (its slots an en dash)", file=sys.stderr)
    free = None
    if not args.no_abstract:
        if args.abstract_free_words is not None:
            free = args.abstract_free_words
        else:
            tex = args.abstract_tex or (ROOT / "publications" / "ecir" / "main.tex")
            if tex.is_file():
                free = abstract_free_words(tex.read_text(encoding="utf-8"))
            elif args.abstract_tex is not None:
                ap.error(f"--abstract-tex {tex} not found")
    rec = render(results, inputs, args.out, figures=not args.no_figures, legacy=args.legacy_c45, instacart_w=instacart_w, v6=v6, abstract_free_words=free,
                 category_table=args.category_table, prior_meta=prior_meta, v8=v8, mild_to_conclusion=args.mild_to_conclusion)
    print(f"wrote {args.out}: settings analysed {sum(v is not None for v in results.values())} of {len(results)}; figures {rec['figure_sizes_cm']}")
    if "category_table" in rec:
        ct = rec["category_table"]
        print(f"  category table (C55 (1)): {ct['table2']} holds {ct['table2_holds']}; layout {ct['layout']['size']} \\tabcolsep {ct['layout']['tabcolsep_pt']:g}pt "
              f"(estimated {ct['layout']['estimated_width_pt']:.1f} of {TEXTWIDTH_PT:.1f} pt); median ln w: "
              + ", ".join(f"{k} {('--' if v is None else f'{v:.2f}')}" for k, v in ct["median_ln_w"].items()))
    keys = (CLAIM, CLAIM + "Ic", "RareShort", "OverrideWzeroLead", CLAIM + "RareLead", CLAIM + "RareIcLead", "OverrideRareWzero",
            "InterpBudget", "InterpStart", "InterpUtility", "RecipeRule", "KeepVerdict", "KeepVerdictShort", "AbstractInterp", "AbstractOverride",
            "MildKeepVerdict", "AbstractMild", "ConclMild", "IcNzero", "IcNzeroRare", "KeepVerdictSameStart", "VeightNzeroBstar", "VeightNzeroRareBstar",
            "VeightNzeroBsixty", "VeightNzeroRareBsixty", "VnineNzeroBstar", "VnineNzeroRareBstar", "VnineNzeroBsixty", "VnineNzeroRareBsixty", "AbstractOverflowNote")
    for k in keys:
        if k in rec["sentences"]:
            print(f"  {k}: {rec['sentences'][k]}")
    print(f"  words of the abstract block ({' '.join(ABSTRACT_BLOCK)}): {rec['words_abstract_block']}")
    if "abstract" in rec:
        a = rec["abstract"]
        print(f"  abstract: {a['free_words']} unregistered + {a['registered_words']} registered = {a['total_words']} words (limit {a['limit']});"
              f" 6 (d)'s sentence moved to the Conclusion: {a['mild_moved_to_conclusion']}")
    if "words_abstract_c50" in rec:
        print(f"  words of the C50 abstract block ({' '.join(ABSTRACT_C50)} + closing sentence): {rec['words_abstract_c50']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
