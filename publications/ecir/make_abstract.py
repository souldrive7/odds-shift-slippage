"""EasyChair fields for the ECIR submission, from the ECIR main.tex and the generated macros.

Reads the title, the abstract and the keywords of ``publications/ecir/main.tex``; resolves the registered fill
slots of the abstract (from C63 until C101: ``\\FxKeepVerdictSameStart{}`` ``\\FxAbstractMild{}`` ``\\FxAbstractPointer{}``; since C101 the abstract holds none) the way the PDF does -- each ``\\Fx<Name>``
through ``fx_text.tex`` to its ``\\nFx<Name>`` macro, whose text comes from
``publications/shared/figures/factorial_numbers.tex`` (empty when the macro is undefined or empty; ``\\FxOpt{...}``
prints its argument or nothing, ``\\unskip`` prints nothing), and every display macro of
``publications/shared/figures/default_cost_numbers.tex`` (deviations C106 and C110: ``\\nFxDefaultMapLead...``, written by
scripts/make_default_cost_macros.py) the same way; expands every other ``\\n<Name>`` macro from
``publications/shared/figures/numbers.json`` (so the plain text carries the same numbers as the PDF); turns the TeX
markup into readable plain text (``$\\sqrt{n_-/n_+}$`` -> ``sqrt(n−/n+)``, ``\\mapseven`` -> ``MAP@7``); normalises the
whitespace; and writes

    publications/ecir/submission/title.txt
    publications/ecir/submission/abstract.txt
    publications/ecir/submission/keywords.txt      (one keyword per line)

printing the character and word counts. The word count is count_words() of scripts/make_factorial_display.py
(whitespace-separated tokens holding a letter or a digit), the number the 250-word rule of PREREG_v6 section 6 (d)
is applied to. Any ``\\n<Name>`` macro it cannot expand, any backslash or brace left in the output, a placeholder
("[FX") in the abstract (fx_text.tex's branch without the generated macros) or an abstract over --limit words is an
error, not a warning -- except the overflow C60 (8) permits: over the limit while the unregistered opening is at or below
the shortest opening (make_factorial_display.ABSTRACT_FREE_MIN_WORDS words), the registered sentences print in full and
the count is reported, not refused (C47 (4): only unregistered text is ever shortened).

Usage:  python publications/ecir/make_abstract.py [--out DIR] [--limit 250]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load_display():
    """scripts/make_factorial_display.py: abstract_free_words() (the unregistered words of the abstract's source) and
    ABSTRACT_FREE_MIN_WORDS (the shortest free opening, C60 (8))."""
    import importlib.util  # noqa: PLC0415

    p = HERE.parent.parent / "scripts" / "make_factorial_display.py"
    spec = importlib.util.spec_from_file_location("make_factorial_display", p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["make_factorial_display"] = mod
    spec.loader.exec_module(mod)
    return mod


fd = _load_display()
MAIN = HERE / "main.tex"
FX_TEXT = HERE / "fx_text.tex"
FIGURES = HERE.parent / "shared" / "figures"
NUMBERS = FIGURES / "numbers.json"
FACTORIAL = FIGURES / "factorial_numbers.tex"
DEFAULT_COST = FIGURES / "default_cost_numbers.tex"  # deviation C106: the default-start MAP@7 lead macros of the abstract
OUT = HERE / "submission"
WORD_LIMIT = 250  # PREREG_v6 section 6 (d), C47 (4)

# TeX -> plain text, applied in order. Math is unwrapped, not typeset.
SUBS: list[tuple[str, str]] = [
    (r"\\mapseven", "MAP@7"),
    (r"\\mapk", "MAP@K"),
    (r"\\texttt\{([^}]*)\}", r"\1"),
    (r"\\emph\{([^}]*)\}", r"\1"),
    (r"\\textbf\{([^}]*)\}", r"\1"),
    (r"\\textit\{([^}]*)\}", r"\1"),
    (r"\\mbox\{([^}]*)\}", r"\1"),
    (r"\\sqrt\{([^{}]*)\}", r"sqrt(\1)"),  # $\sqrt{n_-/n_+}$ -> sqrt(n_-/n_+) (the subscripts below)
    (r"\\cdot\b", "·"),
    (r"\^\{([^{}]*)\}", r"\1"),  # B$^{*}$ -> B*
    (r"_\{([^{}]*)\}", r"_\1"),  # p_{ij} -> p_ij
    (r"\\ln\b", "ln"),
    (r"\\log\b", "log"),
    (r"\\eta\b", "η"),
    (r"\\tau\b", "τ"),
    (r"\\times\b", "×"),
    (r"\\to\b", "→"),
    (r"\\le\b", "≤"),
    (r"\\ge\b", "≥"),
    (r"\\%", "%"),
    (r"\\_", "_"),
    (r"\\&", "&"),
    (r"---", "—"),
    (r"--", "–"),
    (r"~", " "),
    (r"\{=\}", "="),
    (r"\$", ""),
    (r"\{\}", ""),
    (r"\\,", " "),
    (r"\\;", " "),
    (r"\\xspace", ""),
]


# ---- the registered slots: fx_text.tex over factorial_numbers.tex, as a build resolves them ---------------------------

FX_TOKEN = re.compile(r"\\(n?Fx[A-Za-z]+)(\{\})?")
FX_OPT = re.compile(r"\\FxOpt\{((?:[^{}]|\{[^{}]*\})*)\}")
PLACEHOLDER = "[FX"


def strip_comments(text: str) -> str:
    """LaTeX comments removed (an escaped \\% is kept)."""
    return re.sub(r"(?<!\\)%[^\n]*", "", text)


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


def parse_commands(text: str, into: dict[str, str] | None = None) -> dict[str, str]:
    """\\newcommand{\\name}{body} / \\newcommand\\name{body} / \\renewcommand / \\providecommand (which never overrides a
    name already defined), an optional [n] argument count skipped; the bodies as written."""
    out = {} if into is None else into
    for m in re.finditer(r"\\(newcommand|renewcommand|providecommand)\s*\{?\\([A-Za-z]+)\}?\s*(?:\[\d\])?", text):
        i = m.end()
        while i < len(text) and text[i] in " \t\r\n":
            i += 1
        if i >= len(text) or text[i] != "{":
            continue
        body, _ = balanced_arg(text, i)
        name = m.group(2)
        if m.group(1) == "providecommand" and name in out:
            continue
        out[name] = body
    return out


def resolve_ifdefined(text: str, defined: set[str]) -> str:
    """\\ifdefined\\name <yes> [\\else <no>] \\fi, not nested: the dead branch removed."""
    pat = re.compile(r"\\ifdefined\\([A-Za-z]+)(.*?)(?:\\else(.*?))?\\fi", re.S)
    return pat.sub(lambda m: (m.group(2) if m.group(1) in defined else m.group(3) or ""), text)


def load_fx_defs(fx_text: Path, factorial: Path | None, default_cost: Path | None = None) -> dict[str, str]:
    """Every macro the abstract's slots can reach: factorial_numbers.tex (when it exists), default_cost_numbers.tex (when it
    exists; deviation C106), then fx_text.tex with its \\ifdefined branch chosen as pdflatex chooses it (\\providecommand
    yielding to the generated files)."""
    defs = parse_commands(strip_comments(factorial.read_text(encoding="utf-8"))) if factorial is not None and factorial.is_file() else {}
    if default_cost is not None and default_cost.is_file():
        parse_commands(strip_comments(default_cost.read_text(encoding="utf-8")), defs)
    fx = strip_comments(resolve_ifdefined(fx_text.read_text(encoding="utf-8"), set(defs)))
    parse_commands(fx, defs)
    return defs


def expand_fx(text: str, defs: dict[str, str], depth: int = 8) -> tuple[str, list[str]]:
    """Every \\Fx...{} / \\nFx... token replaced by its definition, repeatedly (fx_text.tex maps \\FxX to \\nFxY, often
    inside \\FxOpt{...}, which prints its argument or nothing); \\unskip prints nothing. An undefined \\nFx... macro
    prints nothing (a slot whose outcome file does not exist yet) and is returned by name; an undefined \\Fx... name
    (no entry in fx_text.tex) is an error, as it is for pdflatex."""
    undefined: list[str] = []

    def sub(m: re.Match) -> str:
        name = m.group(1)
        if name == "FxOpt":
            return m.group(0)
        if name in defs:
            return defs[name]
        if name.startswith("nFx"):
            undefined.append(name)
            return ""
        raise KeyError(f"undefined slot \\{name} (not in fx_text.tex)")

    for _ in range(depth):
        new = FX_OPT.sub(r"\1", text).replace(r"\unskip", "")
        new = FX_TOKEN.sub(sub, new)
        if new == text:
            break
        text = new
    left = FX_TOKEN.search(text)
    if left:
        raise KeyError(f"slot not resolved after {depth} passes: {left.group(0)}")
    return text, sorted(set(undefined))


# ---- numbers and plain text ------------------------------------------------------------------------------------------

def expand_macros(text: str, nums: dict[str, str]) -> str:
    """Every \\n<Name> (an optional {} after it) replaced by numbers.json's value; an unknown name is a KeyError."""

    def sub(m: re.Match) -> str:
        name = m.group(1)
        if name in nums:
            return str(nums[name])
        raise KeyError(f"undefined macro \\n{name}")

    return re.sub(r"\\n([A-Za-z]+)(?:\{\})?", sub, text)


def plain(text: str) -> str:
    for pat, rep in SUBS:
        text = re.sub(pat, rep, text)
    text = re.sub(r"\s+", " ", text).strip()
    text = text.replace("Tη c", "Tηc")  # T\eta c: the space came from the token boundary, not the source
    # sub/superscripts that survive without their braces: keep the readable form
    text = text.replace("n_-/n_+", "n−/n+").replace("w_j", "w_j").replace("p_{ij}", "p_ij")
    return text


def count_words(text: str) -> int:
    """Words as printed: whitespace-separated tokens holding a letter or a digit (scripts/make_factorial_display.py's
    count_words, the count the 250-word rule is applied to)."""
    return sum(any(ch.isalnum() for ch in tok) for tok in text.split())


@dataclass
class Fields:
    title: str
    abstract: str
    keywords: list[str]
    empty_slots: list[str] = field(default_factory=list)  # slot names of the abstract that printed nothing
    undefined: list[str] = field(default_factory=list)  # \nFx... names without a definition (printed nothing)

    @property
    def words(self) -> int:
        return count_words(self.abstract)

    def problems(self) -> list[str]:
        bad = []
        for name, s in (("title", self.title), ("abstract", self.abstract), *((f"keyword {i}", k) for i, k in enumerate(self.keywords))):
            if "\\" in s or "{" in s or "}" in s:
                bad.append(f"TeX left in {name}: {s}")
        if PLACEHOLDER in self.abstract:
            bad.append(f"placeholder in the abstract (fx_text.tex's branch without factorial_numbers.tex): {self.abstract}")
        return bad


def build(main: Path = MAIN, fx_text: Path = FX_TEXT, factorial: Path | None = FACTORIAL, numbers: Path = NUMBERS,
          default_cost: Path | None = DEFAULT_COST) -> Fields:
    """The three fields as plain text, with the abstract's slots resolved as the PDF prints them."""
    tex = main.read_text(encoding="utf-8")
    nums = json.loads(numbers.read_text(encoding="utf-8"))
    defs = load_fx_defs(fx_text, factorial, default_cost)
    title = re.search(r"^\\title\{(.*)\}\s*$", tex, re.M).group(1)
    abstract = strip_comments(re.search(r"\\begin\{abstract\}\n(.*?)\n\\keywords", tex, re.S).group(1))
    keywords = re.search(r"\\keywords\{(.*?)\}\s*$", tex, re.M | re.S).group(1)
    slots = [m.group(1) for m in FX_TOKEN.finditer(abstract)]
    empty = [s for s in slots if not plain(expand_fx(f"\\{s}{{}}", defs)[0])]
    abstract_fx, undefined = expand_fx(abstract, defs)
    return Fields(
        title=plain(expand_macros(title, nums)),
        abstract=plain(expand_macros(abstract_fx, nums)),
        keywords=[plain(k) for k in keywords.split("\\and")],
        empty_slots=empty,
        undefined=undefined,
    )


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", type=Path, default=OUT, help="directory of title.txt / abstract.txt / keywords.txt (default: publications/ecir/submission)")
    ap.add_argument("--limit", type=int, default=WORD_LIMIT, help="the abstract's word limit (0: no limit)")
    ap.add_argument("--main", type=Path, default=MAIN)
    ap.add_argument("--fx-text", type=Path, default=FX_TEXT)
    ap.add_argument("--factorial", type=Path, default=FACTORIAL, help="the generated macro file (its absence selects fx_text.tex's placeholders, which are refused)")
    ap.add_argument("--numbers", type=Path, default=NUMBERS)
    ap.add_argument("--default-cost", type=Path, default=DEFAULT_COST, help="the C106 display macros (default_cost_numbers.tex)")
    a = ap.parse_args(argv)
    try:
        f = build(a.main, a.fx_text, a.factorial, a.numbers, a.default_cost)
    except KeyError as e:
        sys.stderr.write(f"[make_abstract] FAIL: {e.args[0]}\n")
        return 1
    bad = f.problems()
    free = fd.abstract_free_words(a.main.read_text(encoding="utf-8"))  # the unregistered words (C47 (4): the only ones ever shortened)
    overflow_note = ""
    if a.limit and f.words > a.limit:
        # C60 (8): over the limit with the shortest free opening, the registered sentences print in full and the abstract
        # exceeds the template's limit; over it with a longer opening, the opening must be shortened
        if free <= fd.ABSTRACT_FREE_MIN_WORDS:
            overflow_note = (f" (over the limit by registered text alone: {free} unregistered words, at or below the shortest opening of "
                             f"{fd.ABSTRACT_FREE_MIN_WORDS}; permitted by C60 (8), stated in the Limitations)")
        else:
            bad.append(f"the abstract has {f.words} words, more than {a.limit}, with {free} unregistered words (C47 (4): shorten the opening; "
                       f"C60 (8) permits the overflow only at or below {fd.ABSTRACT_FREE_MIN_WORDS} unregistered words)")
    for msg in bad:
        sys.stderr.write(f"[make_abstract] FAIL: {msg}\n")
    if bad:
        return 1
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "title.txt").write_text(f.title + "\n", encoding="utf-8", newline="\n")
    (a.out / "abstract.txt").write_text(f.abstract + "\n", encoding="utf-8", newline="\n")
    (a.out / "keywords.txt").write_text("\n".join(f.keywords) + "\n", encoding="utf-8", newline="\n")
    print(f"title:    {len(f.title)} chars")
    print(f"abstract: {len(f.abstract)} chars, {f.words} words" + (f" (limit {a.limit})" if a.limit else "") + f"; {free} unregistered" + overflow_note)
    print(f"slots:    empty: {', '.join(f.empty_slots) or 'none'}" + (f"; undefined \\nFx macros (printed nothing): {', '.join(f.undefined)}" if f.undefined else ""))
    print(f"keywords: {len(f.keywords)}: {', '.join(f.keywords)}")
    print(f"wrote {a.out / 'title.txt'}, abstract.txt, keywords.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
