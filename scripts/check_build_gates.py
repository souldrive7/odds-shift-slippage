#!/usr/bin/env python3
"""Build gates of the ECIR submission, run by publications/ecir/make_ecir.sh before the PDF is built (Stage 2 code,
2026-09-26, written before any Santander, bookmarks or Instacart result of the factorial was opened).

Every gate reads sources only: main.tex, fx_text.tex and supplement_extra.tex in the ECIR directory, the generated
factorial_numbers.tex in the shared figures directory, and (optionally) a directory of pre-written Discussion variants.
The LaTeX conditionals that decide what a build prints are resolved the way pdflatex resolves them: \\IfFileExists by
the file's presence, fx_text.tex's \\ifdefined\\nFxThesis by factorial_numbers.tex's presence; the dead branch is
blanked with its line count kept, so every finding carries the source line.

  D1  placeholders: no "[FX" token, no \\fbox (the placeholder box of a missing figure) and no "[FX placeholder" caption
      is live in main.tex, fx_text.tex (macros resolved) or supplement_extra.tex.
  D2  S8 items: in the supplement's block "The registered sentences, verbatim" every \\SuppFxItem has a non-empty first
      sentence once the \\nFx... macros are resolved (the block's macro skips an empty item silently), and no item
      holds "TODO" or a placeholder; the block must be built (factorial_numbers.tex present).
  D3  abstract length: the abstract of main.tex (between \\begin{abstract} and \\end{abstract}, \\keywords excluded,
      the \\Fx... macros resolved) has at most --limit words (250; PREREG_v6 section 6 (d), C47 (4)); the count is
      reported with and without PREREG_v6 6 (d)'s sentence, so that the fallback decision of C54 (2) is mechanical
      (make_factorial_display.py applies it: \\nFxConclMild). C60 (8): over the limit with the unregistered opening at
      or below the shortest opening (make_factorial_display.ABSTRACT_FREE_MIN_WORDS words) is the permitted overflow
      by registered text, reported and accepted; over it with a longer opening fails (shorten the opening).
  D4  banned words, over main.tex and every .tex / .md file of --variants: PREREG_v4 section 6's list ("causes",
      "explains", "is responsible for" applied to the start or the budget; "fails" without "from the default start"
      in the same sentence; "never"; "free"; "harmful" without a margin in the same sentence; "replication" for the
      factorial draws), "odds-shift", "equivalent" about R3 / the margin, "JST" and the other time-zone abbreviations
      (UTC excepted) and a list of country names. An allowlist file (--allowlist; default
      <ecir-dir>/banned_words_allowlist.txt) holds registered wordings quoted verbatim, one phrase per line; a phrase
      is blanked before matching, so the word inside it does not fire while the same word elsewhere does.

Usage (from anywhere):
  python scripts/check_build_gates.py [--ecir-dir publications/ecir] [--figures-dir publications/shared/figures]
                                      [--variants DIR] [--allowlist FILE] [--limit 250] [--gates D1,D2,D3,D4]
                                      [--allow-placeholder] [--warn-only]
--allow-placeholder: D1 and D2 report but do not fail (page-fit builds with ALLOW_PLACEHOLDER=1); --warn-only: no gate
fails. Exit 0 when every gate passes, 1 otherwise, with the listing (gate file:line: what matched) on stderr.
"""

from __future__ import annotations

import argparse
import importlib.util
import re
import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


fd = _load("make_factorial_display")  # tex_words(), count_words(), ABSTRACT_TAIL, ABSTRACT_WORD_LIMIT
crs = _load("check_release_safety")  # TIMEZONE_ABBREVIATIONS

MAIN, FX, SUPP, NUMBERS = "main.tex", "fx_text.tex", "supplement_extra.tex", "factorial_numbers.tex"
DEFAULT_COST = "default_cost_numbers.tex"  # deviation C106: the abstract's default-start MAP@7 lead macros (\nFxDefaultMapLead...)
MARGIN_SUMMARY = "margin_summary_numbers.tex"  # deviation C110 (2): the Limitations' margin-grid macro (\nMsFlipSetting)
FX_DEFINED_WHEN_NUMBERS = "nFxThesis"  # fx_text.tex: \ifdefined\nFxThesis (the macro file was read) ... \else placeholders \fi
GATES = ("D1", "D2", "D3", "D4")


@dataclass(frozen=True)
class Finding:
    gate: str
    file: str
    line: int
    text: str

    def __str__(self) -> str:
        return f"{self.gate} {self.file}:{self.line}: {self.text}"


# ---- LaTeX helpers ----------------------------------------------------------------------------------------------------


def balanced_arg(text: str, i: int) -> tuple[str, int]:
    """text[i] is "{": the content up to its matching brace, and the index after that brace."""
    if i >= len(text) or text[i] != "{":
        raise ValueError(f"expected '{{' at {i}")
    depth, k = 1, i + 1
    while k < len(text) and depth:
        ch = text[k]
        if ch == "\\":  # an escaped brace
            k += 2
            continue
        depth += {"{": 1, "}": -1}.get(ch, 0)
        k += 1
    if depth:
        raise ValueError("unbalanced braces")
    return text[i + 1:k - 1], k


def _skip_space(text: str, i: int) -> int:
    while i < len(text) and text[i] in " \t\r\n":
        i += 1
    return i


def blank(text: str) -> str:
    """The text with every character but the newlines removed (a dead branch that keeps its line count)."""
    return re.sub(r"[^\n]", "", text)


def strip_comments(text: str) -> str:
    """LaTeX comments removed (an escaped \\% is kept); line count unchanged."""
    return re.sub(r"(?<!\\)%[^\n]*", "", text)


def parse_commands(text: str, into: dict[str, str] | None = None) -> dict[str, str]:
    """\\newcommand{\\name}{body} / \\newcommand\\name{body} / \\renewcommand / \\providecommand (which never overrides a
    name already defined), an optional [n] argument count skipped; the bodies as written."""
    out = {} if into is None else into
    for m in re.finditer(r"\\(newcommand|renewcommand|providecommand)\s*\{?\\([A-Za-z]+)\}?\s*(?:\[\d\])?", text):
        i = _skip_space(text, m.end())
        if i >= len(text) or text[i] != "{":
            continue
        body, _ = balanced_arg(text, i)
        name = m.group(2)
        if m.group(1) == "providecommand" and name in out:
            continue
        out[name] = body
    return out


def resolve_ifdefined(text: str, defined: set[str]) -> str:
    """\\ifdefined\\name <yes> [\\else <no>] \\fi, not nested: the dead branch blanked, the line count kept."""
    pat = re.compile(r"\\ifdefined\\([A-Za-z]+)(.*?)(?:\\else(.*?))?\\fi", re.S)

    def rep(m: re.Match) -> str:
        yes, no = m.group(2), m.group(3) or ""
        return yes + blank(no) if m.group(1) in defined else blank(yes) + no

    return pat.sub(rep, text)


def resolve_iffileexists(text: str, base: Path) -> str:
    """\\IfFileExists{path}{yes}{no} with the path relative to `base` (the directory pdflatex runs in): the dead branch
    blanked, the line count kept; nested uses are resolved inside the live branch."""
    key = r"\IfFileExists"
    out: list[str] = []
    i = 0
    while True:
        j = text.find(key + "{", i)
        if j < 0:
            out.append(text[i:])
            return "".join(out)
        out.append(text[i:j])
        path, k = balanced_arg(text, j + len(key))
        k2 = _skip_space(text, k)
        out.append(text[k:k2])
        yes, k3 = balanced_arg(text, k2)
        k4 = _skip_space(text, k3)
        out.append(text[k3:k4])
        no, k5 = balanced_arg(text, k4)
        exists = (base / path).exists()
        live, dead = (yes, no) if exists else (no, yes)
        live = resolve_iffileexists(live, base)
        out.append(live + blank(dead) if exists else blank(dead) + live)
        i = k5


FX_TOKEN = re.compile(r"\\(n?Fx[A-Za-z]+)(\{\})?")
FX_OPT = re.compile(r"\\FxOpt\{((?:[^{}]|\{[^{}]*\})*)\}")


def expand_fx(text: str, defs: dict[str, str], depth: int = 8) -> str:
    """Every \\Fx...{} / \\nFx... token replaced by its definition, repeatedly (fx_text.tex maps \\FxX to \\nFxY, often
    inside \\FxOpt{...}, which prints its argument or nothing); \\unskip prints nothing. An undefined token stays."""
    for _ in range(depth):
        new = FX_OPT.sub(r"\1", text).replace(r"\unskip", "")
        new = FX_TOKEN.sub(lambda m: m.group(0) if m.group(1) == "FxOpt" or m.group(1) not in defs else defs[m.group(1)], new)
        if new == text:
            return text
        text = new
    return text


def line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


# ---- the sources ------------------------------------------------------------------------------------------------------


@dataclass
class Sources:
    ecir: Path
    figures: Path
    main: str
    fx: str
    supp: str
    numbers: str | None  # factorial_numbers.tex, None when absent
    defs: dict[str, str]  # every macro a build would see: the numbers file, then fx_text.tex (resolved), then the supplement's guards


def load_sources(ecir: Path, figures: Path) -> Sources:
    main = strip_comments((ecir / MAIN).read_text(encoding="utf-8"))
    fx_raw = (ecir / FX).read_text(encoding="utf-8")
    supp_raw = (ecir / SUPP).read_text(encoding="utf-8")
    numbers_path = figures / NUMBERS
    numbers = numbers_path.read_text(encoding="utf-8") if numbers_path.is_file() else None
    fx = strip_comments(resolve_ifdefined(fx_raw, {FX_DEFINED_WHEN_NUMBERS} if numbers is not None else set()))
    main = resolve_iffileexists(main, ecir)
    supp = strip_comments(resolve_iffileexists(supp_raw, ecir))
    defs: dict[str, str] = {}
    if numbers is not None:
        parse_commands(strip_comments(numbers), defs)
    if (figures / DEFAULT_COST).is_file():  # C106: read like factorial_numbers.tex, so D3 resolves the abstract's display macros
        parse_commands(strip_comments((figures / DEFAULT_COST).read_text(encoding="utf-8")), defs)
    if (figures / MARGIN_SUMMARY).is_file():  # C110 (2): read the same way
        parse_commands(strip_comments((figures / MARGIN_SUMMARY).read_text(encoding="utf-8")), defs)
    parse_commands(fx, defs)
    parse_commands(supp, defs)
    return Sources(ecir, figures, main, fx, supp, numbers, defs)


# ---- D1 placeholders ----------------------------------------------------------------------------------------------------

PLACEHOLDER = re.compile(r"\[FX placeholder|\[FX\b|\\fbox\b")


def gate_placeholders(src: Sources) -> list[Finding]:
    out: list[Finding] = []
    for name, text in ((MAIN, src.main), (FX, src.fx), (SUPP, src.supp)):
        for i, line in enumerate(text.split("\n"), start=1):
            for m in PLACEHOLDER.finditer(line):
                snippet = line[m.start():m.start() + 80].strip()
                out.append(Finding("D1", name, i, f"placeholder {snippet!r}"))
    return out


# ---- D2 the S8 items -----------------------------------------------------------------------------------------------------

SUPP_ITEM = r"\SuppFxItem"


def s8_items(supp: str) -> list[tuple[int, str, str, str]]:
    """(line, label, first macro, second macro) of every \\SuppFxItem{label}{m1}{m2} use (its definition is skipped)."""
    out = []
    i = 0
    while True:
        j = supp.find(SUPP_ITEM, i)
        if j < 0:
            return out
        k = _skip_space(supp, j + len(SUPP_ITEM))
        if k >= len(supp) or supp[k] != "{":
            i = j + len(SUPP_ITEM)
            continue
        label, k = balanced_arg(supp, k)
        m1, k = balanced_arg(supp, _skip_space(supp, k))
        m2, k = balanced_arg(supp, _skip_space(supp, k))
        out.append((line_of(supp, j), label, m1, m2))
        i = k


def gate_s8(src: Sources) -> list[Finding]:
    out: list[Finding] = []
    if src.numbers is None:
        out.append(Finding("D2", SUPP, 0, f"{NUMBERS} is absent: the block of registered sentences (S8) is not built"))
    items = s8_items(src.supp)
    if not items:
        out.append(Finding("D2", SUPP, 0, f"no {SUPP_ITEM} item is live in the supplement"))
    for line, label, m1, m2 in items:
        first = expand_fx(m1, src.defs)
        if not first.strip():
            out.append(Finding("D2", SUPP, line, f"empty item {label!r} ({m1.strip()} resolves to nothing)"))
        for macro, text in ((m1, first), (m2, expand_fx(m2, src.defs))):
            if FX_TOKEN.search(text):
                out.append(Finding("D2", SUPP, line, f"item {label!r}: {macro.strip()} is not defined"))
            if "TODO" in text or PLACEHOLDER.search(text):
                out.append(Finding("D2", SUPP, line, f"item {label!r}: {macro.strip()} holds a placeholder or TODO"))
    return out


# ---- D3 the abstract -----------------------------------------------------------------------------------------------------


def abstract_report(src: Sources, limit: int) -> tuple[dict, list[Finding]]:
    """The abstract's word count with the macros resolved, and the counts with and without PREREG_v6 6 (d)'s sentence."""
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", src.main, re.S)
    if m is None:
        return {}, [Finding("D3", MAIN, 0, "no abstract environment")]
    line = line_of(src.main, m.start())
    body = fd._drop_balanced(m.group(1), r"\keywords")
    expanded = expand_fx(body, src.defs)
    findings: list[Finding] = []
    for t in FX_TOKEN.finditer(expanded):
        findings.append(Finding("D3", MAIN, line, f"unresolved macro in the abstract: \\{t.group(1)}"))
    words = fd.tex_words(expanded)
    mild = expand_fx(src.defs.get("nFxAbstractMild", ""), src.defs).strip()
    concl = expand_fx(src.defs.get("nFxConclMild", ""), src.defs).strip()
    pointer = expand_fx(src.defs.get("nFxAbstractPointer", ""), src.defs).strip()
    if mild:
        with_6d, without_6d = words, words - fd.tex_words(mild) + fd.count_words(fd.ABSTRACT_TAIL)
    elif concl:
        with_6d, without_6d = words - fd.tex_words(pointer) + fd.tex_words(concl), words
    else:
        with_6d, without_6d = None, words
    # C47 (4): only the unregistered opening is ever shortened; C60 (8): when the registered sentences alone leave no room
    # under the limit, the abstract prints them in full with the shortest free opening (ABSTRACT_FREE_MIN_WORDS unregistered
    # words) and exceeds the limit, which the gate reports and accepts; over the limit with a longer opening it fails
    free = fd.abstract_free_words(src.main)
    permitted = words > limit and free <= fd.ABSTRACT_FREE_MIN_WORDS
    if words > limit and not permitted:
        findings.append(Finding("D3", MAIN, line, f"the abstract has {words} words, more than {limit}, with {free} unregistered words: shorten the opening "
                                                 f"(C60 (8) permits the overflow only at or below {fd.ABSTRACT_FREE_MIN_WORDS} unregistered words)"))
    rep = {"words": words, "limit": limit, "with_6d": with_6d, "without_6d": without_6d, "mild_in_abstract": bool(mild), "mild_in_conclusion": bool(concl),
           "exceeds_with_6d": None if with_6d is None else with_6d > limit, "free_words": free, "free_words_min": fd.ABSTRACT_FREE_MIN_WORDS,
           "overflow_permitted": permitted}
    return rep, findings


# ---- D4 banned words -----------------------------------------------------------------------------------------------------

COUNTRIES = (
    "Japan", "Japanese", "United States", "USA", "U\\.S\\.A?\\.?", "United Kingdom", "Britain", "British", "England", "Germany", "German",
    "France", "French", "Italy", "Italian", "Spain", "Spanish", "Netherlands", "Dutch", "Switzerland", "Swiss", "Sweden", "Swedish",
    "Norway", "Finland", "Denmark", "Austria", "Belgium", "Poland", "China", "Chinese", "Korea", "Korean", "India", "Indian",
    "Australia", "Canada", "Brazil", "Russia", "Singapore", "Taiwan", "Israel", "Ireland", "Portugal", "Greece", "Turkey", "Mexico",
)
FACTORIAL_MARKERS = re.compile(r"factorial|PREREG\\?_v[456]\b|bookmarks|\bB60\b|B\$?\^\{?\*|50\\?%|five 50", re.I)
Rule = tuple[str, re.Pattern[str], Callable[[str], bool] | None]  # (name, the word, the sentence condition under which it fires)
RULES: tuple[Rule, ...] = (
    ("a causal word applied to the start or the budget", re.compile(r"\b(?:causes|explains|is responsible for)\b", re.I),
     lambda s: re.search(r"\b(?:start|starts|budget|budgets|prior)\b", s, re.I) is not None),
    ('"fails" without "from the default start"', re.compile(r"\bfails\b", re.I), lambda s: "from the default start" not in s.lower()),
    ('"never"', re.compile(r"\bnever\b", re.I), None),
    ('"free"', re.compile(r"\bfree\b", re.I), None),
    ('"harmful" without its margin', re.compile(r"\bharmful\b", re.I), lambda s: re.search(r"\bmargin", s, re.I) is None),
    ('"replication" for the factorial draws', re.compile(r"\breplicat(?:ion|ions|ed|e|es|ing)\b", re.I), lambda s: FACTORIAL_MARKERS.search(s) is not None),
    ('"odds-shift"', re.compile(r"odds-shift", re.I), None),  # the coined phrase (hyphenated); "log-odds shift" is ordinary vocabulary
    ('"library default" for the default start', re.compile(r"\blibrary[- ]defaults?\b", re.I), None),  # C118: XGBoost's default start is a base margin
    ('"equivalent" about R3 or the margin', re.compile(r"\bequivalen(?:t|ce|tly)\b", re.I),
     lambda s: re.search(r"\bR3\b|margin|within|twin|\barms?\b|categor|practically", s, re.I) is not None),
    ("a time-zone abbreviation", re.compile(r"\b(?:" + "|".join(crs.TIMEZONE_ABBREVIATIONS) + r")\b"), None),
    ("a country name", re.compile(r"\b(?:" + "|".join(COUNTRIES) + r")\b"), None),
)
SENTENCE_END = re.compile(r"(?<=[.!?])\s+")


def read_allowlist(path: Path | None) -> list[str]:
    if path is None or not path.is_file():
        return []
    return [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.lstrip().startswith("#")]


def apply_allowlist(text: str, phrases: list[str]) -> str:
    """Every allowlisted phrase blanked (whitespace-tolerant), newlines kept so that line numbers stay."""
    for phrase in phrases:
        pat = re.compile(r"\s+".join(map(re.escape, phrase.split())))
        text = pat.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), text)
    return text


def sentences_with_lines(text: str) -> list[tuple[int, str]]:
    out, pos = [], 0
    for piece in SENTENCE_END.split(text):
        if piece.strip():
            at = text.find(piece, pos)
            out.append((line_of(text, at), piece))
            pos = at + len(piece)
    return out


def gate_banned_words(files: dict[str, str], allowlist: list[str] | None = None) -> list[Finding]:
    """files: {name: text}; every rule over every sentence; a finding names the file, the line the sentence starts on,
    the rule and the matched word with its context."""
    out: list[Finding] = []
    for name, raw in files.items():
        text = apply_allowlist(strip_comments(raw), allowlist or [])
        for line, sent in sentences_with_lines(text):
            flat = " ".join(sent.split())
            for rule, word, cond in RULES:
                for m in word.finditer(flat):
                    if cond is None or cond(flat):
                        lo, hi = max(0, m.start() - 40), min(len(flat), m.end() + 40)
                        out.append(Finding("D4", name, line, f"{rule}: {m.group(0)!r} in \"...{flat[lo:hi]}...\""))
    return out


def variant_files(variants: Path | None) -> dict[str, str]:
    if variants is None:
        return {}
    if not variants.is_dir():
        raise SystemExit(f"--variants {variants} is not a directory")
    return {p.name: p.read_text(encoding="utf-8") for p in sorted(variants.iterdir()) if p.suffix in (".tex", ".md") and p.is_file()}


# ---- all gates ------------------------------------------------------------------------------------------------------------


def run_gates(ecir: Path, figures: Path, variants: Path | None = None, allowlist: Path | None = None, limit: int = fd.ABSTRACT_WORD_LIMIT,
              gates: tuple[str, ...] = GATES) -> tuple[list[Finding], dict]:
    src = load_sources(ecir, figures)
    findings: list[Finding] = []
    report: dict = {"numbers_present": src.numbers is not None}
    if "D1" in gates:
        findings += gate_placeholders(src)
    if "D2" in gates:
        findings += gate_s8(src)
    if "D3" in gates:
        rep, f3 = abstract_report(src, limit)
        report["abstract"] = rep
        findings += f3
    if "D4" in gates:
        phrases = read_allowlist(allowlist if allowlist is not None else ecir / "banned_words_allowlist.txt")
        report["allowlist_phrases"] = len(phrases)
        findings += gate_banned_words({MAIN: (ecir / MAIN).read_text(encoding="utf-8"), **variant_files(variants)}, phrases)
    return findings, report


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ecir-dir", type=Path, default=ROOT / "publications" / "ecir")
    ap.add_argument("--figures-dir", type=Path, default=None, help="default: <ecir-dir>/../shared/figures")
    ap.add_argument("--variants", type=Path, default=None, help="directory of the pre-written Discussion variants (.tex / .md), scanned by D4")
    ap.add_argument("--allowlist", type=Path, default=None, help="registered wordings D4 does not fire on (default: <ecir-dir>/banned_words_allowlist.txt)")
    ap.add_argument("--limit", type=int, default=fd.ABSTRACT_WORD_LIMIT)
    ap.add_argument("--gates", default=",".join(GATES))
    ap.add_argument("--allow-placeholder", action="store_true", help="D1 and D2 report but do not fail (page-fit builds)")
    ap.add_argument("--warn-only", action="store_true", help="report every finding, fail on none")
    args = ap.parse_args(argv)
    ecir = args.ecir_dir.resolve()
    figures = (args.figures_dir or (ecir.parent / "shared" / "figures")).resolve()
    gates = tuple(g.strip().upper() for g in args.gates.split(",") if g.strip())
    unknown = [g for g in gates if g not in GATES]
    if unknown:
        ap.error(f"unknown gates {unknown}; choose from {GATES}")
    findings, report = run_gates(ecir, figures, args.variants, args.allowlist, args.limit, gates)
    soft = {"D1", "D2"} if args.allow_placeholder else set()
    failing = [f for f in findings if f.gate not in soft] if not args.warn_only else []
    print(f"[check_build_gates] {NUMBERS}: {'present' if report['numbers_present'] else 'ABSENT (placeholders in force)'}")
    if "abstract" in report and report["abstract"]:
        a = report["abstract"]
        w6 = "n/a (no PREREG_v6 sentence)" if a["with_6d"] is None else f"{a['with_6d']}{' (over the limit)' if a['exceeds_with_6d'] else ''}"
        print(f"[check_build_gates] abstract: {a['words']} words (limit {a['limit']}; {a['free_words']} unregistered"
              + ("; over the limit by registered text alone, permitted by C60 (8)" if a["overflow_permitted"] else "")
              + f"); with 6 (d)'s sentence {w6}; without it {a['without_6d']};"
              f" 6 (d) printed in the abstract: {a['mild_in_abstract']}, in the Conclusion: {a['mild_in_conclusion']}")
    if "allowlist_phrases" in report:
        print(f"[check_build_gates] D4 allowlist: {report['allowlist_phrases']} phrase(s)")
    for f in findings:
        tag = "FAIL" if f in failing else "warn"
        sys.stderr.write(f"[check_build_gates] {tag}: {f}\n")
    by_gate = {g: sum(f.gate == g for f in findings) for g in gates}
    print(f"[check_build_gates] findings per gate: {by_gate}")
    if failing:
        sys.stderr.write(f"[check_build_gates] FAIL: {len(failing)} finding(s)\n")
        return 1
    print("[check_build_gates] OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
