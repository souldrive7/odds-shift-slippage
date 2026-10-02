"""Tests of scripts/check_build_gates.py (the build gates D1-D4 of the ECIR submission) on small fixture sources.

No result file is read: the fixture's factorial_numbers.tex holds invented sentences, the fixture's fx_text.tex is the
repository's own (so the real macro mapping is what the gates resolve), and main.tex / supplement_extra.tex are
minimal documents with the constructs the gates look at.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check_build_gates.py"
if not SCRIPT.is_file():
    pytest.skip("scripts/check_build_gates.py is not part of this tree", allow_module_level=True)
_spec = importlib.util.spec_from_file_location("check_build_gates", SCRIPT)
bg = importlib.util.module_from_spec(_spec)
sys.modules["check_build_gates"] = bg
_spec.loader.exec_module(bg)

REAL_FX_TEXT = (ROOT / "publications" / "ecir" / "fx_text.tex").read_text(encoding="utf-8")

SENTENCES = {  # the macro file a display run writes (invented outcomes; every S8 item non-empty by default)
    "nFxAbstractInterp": "On MAP@7, choosing each arm's cap and training budget on validation did not remove the default-start weight's cost, and from its weighted prior the weight led its twin on Instacart.",
    "nFxAbstractOverride": "",
    "nFxKeepVerdict": "Under the registered rule (lead on MAP@7 or rare-label recall, and lead or stay within the margin on the other), from the default start the rule keeps the twin in every setting; from the weighted prior it keeps the weight on Instacart and the twin elsewhere.",
    "nFxAbstractMild": r"The milder weight $\sqrt{n_-/n_+}$, run on five of these settings, gave the same verdicts there.",
    "nFxAbstractPointer": "",
    "nFxConclMild": "",
    "nFxInterpBudget": "Choosing each arm's cap and training budget on validation did not remove the default-start weight's cost.",
    "nFxInterpStart": "From its weighted prior the weight led its twin on Instacart.",
    "nFxInterpUtility": "",
    "nFxRecipeRule": "Keep the weight only if it beats its twin on one utility fixed in advance and is within the margin or ahead on the other; otherwise keep the twin.",
    "nFxThesis": "From the default start with a fixed 60-tree budget the weighted arm trailed its twin in every draw in every setting.",
    "nFxThesisRareLead": "On rare-tercile recall@7, from the default start the weighted arm trailed its twin in every draw in every setting.",
    "nFxThesisIc": "On Instacart, uncapped with 60 trees, from the default start the weighted arm trailed its twin in every draw; started at its weighted prior it led its twin in every draw.",
    "nFxThesisRareIcLead": "On rare-tercile recall@7 on Instacart the same held.",
    "nFxIcNzero": "On Instacart, with both arms started at the weighted arm's prior, the weighted arm led its twin in every draw.",
    "nFxIcNzeroRare": "On Instacart's rare-tercile recall@7 the same held.",
    "nFxMildKeepVerdict": "With the milder weight, from the default start the rule keeps the twin in every setting; from the weighted prior it keeps the twin in every setting.",
    "nFxMildLeads": "",
    "nFxMildThesis": "With the milder weight the weighted arm trailed its twin in every draw in every setting.",
    "nFxMildThesisRareLead": "On rare-tercile recall@7 the same held for the milder weight.",
}

SUPP = r"""\providecommand{\SuppFxItem}[3]{\if\relax\detokenize\expandafter{#2}\relax\else\par\noindent\emph{#1.} #2\if\relax\detokenize\expandafter{#3}\relax\else\ #3\fi\fi}%
\IfFileExists{../shared/figures/factorial_numbers.tex}{\input{../shared/figures/factorial_numbers.tex}%
% guards for the outputs that do not exist yet
\providecommand{\nFxThesis}{}\providecommand{\nFxThesisIc}{}\providecommand{\nFxThesisRareLead}{}\providecommand{\nFxThesisRareIcLead}{}%
\providecommand{\nFxIcNzero}{}\providecommand{\nFxIcNzeroRare}{}\providecommand{\nFxMildKeepVerdict}{}\providecommand{\nFxMildLeads}{}%
\providecommand{\nFxMildThesis}{}\providecommand{\nFxMildThesisRareLead}{}%
\paragraph{The registered sentences, verbatim (deviation C55).} Every other registered statement is printed here.
\SuppFxItem{The headline (PREREG\_v4 section 6, C45)}{\nFxThesis}{}
\SuppFxItem{The rare-label statement (C45, C48)}{\nFxThesisRareLead}{}
\SuppFxItem{The Instacart sentences (PREREG\_v5 section 6)}{\nFxThesisIc}{\nFxThesisRareIcLead}
\SuppFxItem{The N0 sentences (PREREG\_v6 section 6 (b))}{\nFxIcNzero}{\nFxIcNzeroRare}
\SuppFxItem{The milder weight's keep-weight sentence and leads (PREREG\_v6 section 6 (a))}{\nFxMildKeepVerdict}{\nFxMildLeads}
\SuppFxItem{The milder weight's statements in the headline's forms (PREREG\_v6 section 6 (a))}{\nFxMildThesis}{\nFxMildThesisRareLead}
\par
}{The factorial's tables are generated from its analysis files once every setting is analysed.}
"""

MAIN = r"""\documentclass{llncs}
\input{../shared/figures/numbers.tex}
\IfFileExists{../shared/figures/factorial_numbers.tex}{\input{../shared/figures/factorial_numbers.tex}}{}
\input{fx_text.tex}
\begin{document}
\begin{abstract}
%ABSTRACT%
\FxAbstractInterp{} \FxAbstractOverride{} \FxKeepVerdict{} \FxAbstractMild{} \FxAbstractPointer{}
\keywords{top-$K$ recommendation \and class weights}
\end{abstract}
\section{Introduction}
A booster realizes the promised shift only as far as its start and step budget allow. \FxInterpBudget{} \FxInterpStart{}
\begin{table}[t]
\caption{The registered categories.}
\IfFileExists{../shared/figures/fig_factorial_verdicts_ecir.pdf}{\includegraphics[width=\textwidth]{figures/fig_factorial_verdicts_ecir.pdf}}{\fbox{\parbox[c][5.4cm][c]{0.96\textwidth}{\centering [FX placeholder: the verdict matrix, generated from the factorial's analysis files.]}}}
\end{table}
%BODY%
\section{Conclusion}
Whether the weight pays is decided per configuration. \FxKeepVerdict{} \FxConclMild{} \FxInterpStart{}
\end{document}
"""

FREE = "Class weights counter label imbalance in one-vs-rest rankers; subtracting the log weight at serving is assumed to undo them."  # 20 words


def make_ecir(tmp_path: Path, *, numbers: bool = True, verdict_fig: bool = True, sentences: dict | None = None, abstract: str = FREE, body: str = "",
              allowlist: str | None = None) -> tuple[Path, Path]:
    ecir, figures = tmp_path / "publications" / "ecir", tmp_path / "publications" / "shared" / "figures"
    ecir.mkdir(parents=True)
    figures.mkdir(parents=True)
    (figures / "numbers.tex").write_text("% numbers\n", encoding="utf-8", newline="\n")
    if numbers:
        s = {**SENTENCES, **(sentences or {})}
        (figures / "factorial_numbers.tex").write_text("% AUTO-GENERATED\n" + "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in s.items()), encoding="utf-8", newline="\n")
    if verdict_fig:
        (figures / "fig_factorial_verdicts_ecir.pdf").write_bytes(b"%PDF-1.4 stub")
    (ecir / "fx_text.tex").write_text(REAL_FX_TEXT, encoding="utf-8", newline="\n")
    (ecir / "supplement_extra.tex").write_text(SUPP, encoding="utf-8", newline="\n")
    (ecir / "main.tex").write_text(MAIN.replace("%ABSTRACT%", abstract).replace("%BODY%", body), encoding="utf-8", newline="\n")
    if allowlist is not None:
        (ecir / "banned_words_allowlist.txt").write_text(allowlist, encoding="utf-8", newline="\n")
    return ecir, figures


def by_gate(findings):
    out = {}
    for f in findings:
        out.setdefault(f.gate, []).append(f)
    return out


# ---- the LaTeX helpers ----------------------------------------------------------------------------------------------------


def test_balanced_args_commands_and_conditionals(tmp_path):
    assert bg.balanced_arg("{a{b}c}d", 0) == ("a{b}c", 7)
    defs = bg.parse_commands(r"\newcommand{\A}{one}\providecommand{\A}{two}\newcommand\B{x{y}}\newcommand{\FxOpt}[1]{body}\providecommand{\C}{c}")
    assert defs == {"A": "one", "B": "x{y}", "FxOpt": "body", "C": "c"}
    # \ifdefined: the dead branch blanked, the line count kept
    text = "a\n\\ifdefined\\nFxThesis yes1\nyes2\\else no1\nno2\\fi\nz"
    live = bg.resolve_ifdefined(text, {"nFxThesis"})
    assert "yes1" in live and "no1" not in live and live.count("\n") == text.count("\n")
    dead = bg.resolve_ifdefined(text, set())
    assert "no2" in dead and "yes2" not in dead and dead.count("\n") == text.count("\n")
    # \IfFileExists relative to the base directory, nested inside the live branch
    (tmp_path / "here.txt").write_text("x", encoding="utf-8")
    text = "p\n\\IfFileExists{here.txt}{%\nA \\IfFileExists{gone.txt}{B}{C}\n}{D\nE}\nq"
    out = bg.resolve_iffileexists(text, tmp_path)
    assert "A" in out and "C" in out and "B" not in out and "D" not in out and "E" not in out and out.count("\n") == text.count("\n")
    assert bg.line_of(out, out.index("q")) == 6
    # the macro expansion follows fx_text.tex's mapping, through \FxOpt and \unskip
    defs = {"FxA": r"\nFxA", "nFxA": "hello", "FxB": r"\FxOpt{\nFxB}", "nFxB": "", "FxC": r"\unskip"}
    assert bg.expand_fx(r"\FxA{} [\FxB{}] \FxC{} \FxZ{}", defs) == r"hello [] " + " " + r"\FxZ{}"
    assert bg.strip_comments(r"a \% b % c") == r"a \% b "


# ---- the gates on a good fixture -------------------------------------------------------------------------------------------


def test_good_fixture_passes_every_gate(tmp_path):
    ecir, figures = make_ecir(tmp_path)
    findings, report = bg.run_gates(ecir, figures)
    assert findings == [] and report["numbers_present"] is True
    a = report["abstract"]
    words = bg.fd.count_words(" ".join([FREE, SENTENCES["nFxAbstractInterp"], SENTENCES["nFxKeepVerdict"]])) + bg.fd.tex_words(SENTENCES["nFxAbstractMild"])
    assert a["words"] == words and a["with_6d"] == words and a["mild_in_abstract"] is True and a["mild_in_conclusion"] is False
    assert a["without_6d"] == words - bg.fd.tex_words(SENTENCES["nFxAbstractMild"]) + bg.fd.count_words(bg.fd.ABSTRACT_TAIL)
    assert bg.main(["--ecir-dir", str(ecir)]) == 0  # the figures directory defaults to <ecir>/../shared/figures


# ---- D1 placeholders ------------------------------------------------------------------------------------------------------


def test_d1_reports_live_placeholders_with_their_lines(tmp_path):
    # the verdict figure missing: main.tex's \fbox branch is live; fx_text.tex's [FX] placeholders when the macro file is absent
    ecir, figures = make_ecir(tmp_path, numbers=False, verdict_fig=False)
    findings, report = bg.run_gates(ecir, figures, gates=("D1",))
    d1 = by_gate(findings).get("D1", [])
    assert report["numbers_present"] is False
    main_hits = [f for f in d1 if f.file == "main.tex"]
    main_line = next(i for i, ln in enumerate(MAIN.split("\n"), 1) if "fbox" in ln)
    assert main_hits and all(f.line == main_line for f in main_hits) and any("fbox" in f.text for f in main_hits) and any("[FX placeholder" in f.text for f in main_hits)
    fx_hits = [f for f in d1 if f.file == "fx_text.tex"]
    assert len(fx_hits) >= 15 and all("[FX]" in f.text for f in fx_hits)
    assert not any(f.file == "fx_text.tex" and f.line <= 5 for f in fx_hits)  # the header comment's "[FX]" is not a finding
    # the figure back, the macro file there: nothing is live
    ecir2, figures2 = make_ecir(tmp_path / "ok")
    assert by_gate(bg.run_gates(ecir2, figures2, gates=("D1",))[0]).get("D1", []) == []
    # a caption placeholder in the body
    ecir3, figures3 = make_ecir(tmp_path / "cap", body=r"\begin{figure}\caption{\textbf{[FX placeholder: the factorial figure replaces this one.]}}\end{figure}")
    d1 = by_gate(bg.run_gates(ecir3, figures3, gates=("D1",))[0])["D1"]
    assert len(d1) == 1 and d1[0].file == "main.tex" and "[FX placeholder" in d1[0].text
    # --allow-placeholder: reported, not failing; without it the build fails
    assert bg.main(["--ecir-dir", str(ecir3), "--gates", "D1"]) == 1
    assert bg.main(["--ecir-dir", str(ecir3), "--gates", "D1", "--allow-placeholder"]) == 0


# ---- D2 the S8 items -------------------------------------------------------------------------------------------------------


def test_d2_flags_an_empty_or_placeholder_s8_item(tmp_path):
    ecir, figures = make_ecir(tmp_path, sentences={"nFxIcNzero": "", "nFxMildThesisRareLead": "TODO fill"})
    d2 = by_gate(bg.run_gates(ecir, figures, gates=("D2",))[0])["D2"]
    assert len(d2) == 2 and all(f.file == "supplement_extra.tex" for f in d2)
    assert any("N0 sentences" in f.text and "empty" in f.text for f in d2) and any("TODO" in f.text and "milder weight's statements" in f.text for f in d2)
    supp_lines = SUPP.split("\n")
    assert {f.line for f in d2} == {next(i for i, ln in enumerate(supp_lines, 1) if "The N0 sentences" in ln), next(i for i, ln in enumerate(supp_lines, 1) if "headline's forms" in ln)}
    # an empty second macro is allowed (the milder weight's leads print nothing when it led nowhere)
    assert by_gate(bg.run_gates(*make_ecir(tmp_path / "ok", sentences={"nFxMildLeads": ""}), gates=("D2",))[0]).get("D2", []) == []
    # without the macro file the block is not built at all
    d2 = by_gate(bg.run_gates(*make_ecir(tmp_path / "none", numbers=False), gates=("D2",))[0])["D2"]
    assert any("absent" in f.text for f in d2) and any("no \\SuppFxItem" in f.text for f in d2)
    # a macro the supplement's guard does not cover and the macro file does not define
    (tmp_path / "publications" / "ecir" / "supplement_extra.tex").write_text(SUPP.replace(r"{\nFxIcNzero}{\nFxIcNzeroRare}", r"{\nFxIcNzero}{\nFxNotDefined}"), encoding="utf-8")
    d2 = by_gate(bg.run_gates(ecir, figures, gates=("D2",))[0])["D2"]
    assert any("nFxNotDefined" in f.text and "not defined" in f.text for f in d2)


# ---- D3 the abstract -------------------------------------------------------------------------------------------------------


def test_d3_counts_the_abstract_with_and_without_6d(tmp_path):
    registered = bg.fd.count_words(" ".join([SENTENCES["nFxAbstractInterp"], SENTENCES["nFxKeepVerdict"]]))
    mild = bg.fd.tex_words(SENTENCES["nFxAbstractMild"])
    tail = bg.fd.count_words(bg.fd.ABSTRACT_TAIL)
    # exactly at the limit with 6 (d) in the abstract: passes, both counts reported
    free = 250 - registered - mild
    ecir, figures = make_ecir(tmp_path / "at", abstract=" ".join(["word"] * free))
    findings, report = bg.run_gates(ecir, figures, gates=("D3",))
    assert findings == [] and report["abstract"]["words"] == 250 and report["abstract"]["with_6d"] == 250 and report["abstract"]["without_6d"] == 250 - mild + tail
    # one word more: fails and reports the count
    ecir, figures = make_ecir(tmp_path / "over", abstract=" ".join(["word"] * (free + 1)))
    findings, report = bg.run_gates(ecir, figures, gates=("D3",))
    assert [f.gate for f in findings] == ["D3"] and "251 words" in findings[0].text and findings[0].file == "main.tex"
    assert findings[0].line == next(i for i, ln in enumerate(MAIN.split("\n"), 1) if r"\begin{abstract}" in ln)
    # the display moved 6 (d) to the Conclusion (ConclMild non-empty, the pointer printed): the abstract passes, and
    # the report says what it would have been with 6 (d)
    moved = {"nFxAbstractMild": "", "nFxAbstractPointer": bg.fd.ABSTRACT_TAIL, "nFxConclMild": SENTENCES["nFxAbstractMild"]}
    ecir, figures = make_ecir(tmp_path / "moved", abstract=" ".join(["word"] * (free + 1)), sentences=moved)
    findings, report = bg.run_gates(ecir, figures, gates=("D3",))
    a = report["abstract"]
    assert findings == [] and a["words"] == free + 1 + registered + tail and a["with_6d"] == 251 and a["exceeds_with_6d"] is True and a["without_6d"] == a["words"]
    assert a["mild_in_abstract"] is False and a["mild_in_conclusion"] is True
    # no PREREG_v6 sentence at all: with_6d is None
    ecir, figures = make_ecir(tmp_path / "v4", sentences={"nFxAbstractMild": "", "nFxAbstractPointer": bg.fd.ABSTRACT_TAIL})
    a = bg.run_gates(ecir, figures, gates=("D3",))[1]["abstract"]
    assert a["with_6d"] is None and a["exceeds_with_6d"] is None
    # --limit and --warn-only
    assert bg.main(["--ecir-dir", str(tmp_path / "over" / "publications" / "ecir"), "--gates", "D3"]) == 1
    assert bg.main(["--ecir-dir", str(tmp_path / "over" / "publications" / "ecir"), "--gates", "D3", "--limit", "260"]) == 0
    assert bg.main(["--ecir-dir", str(tmp_path / "over" / "publications" / "ecir"), "--gates", "D3", "--warn-only"]) == 0


# ---- D4 banned words -------------------------------------------------------------------------------------------------------


def _d4(text: str, allow: list[str] | None = None, name: str = "main.tex"):
    return [(f.line, f.text) for f in bg.gate_banned_words({name: text}, allow)]


def test_d4_rules_fire_as_registered():
    fires = {
        "The start causes the weight's loss.": "causal",
        "The step budget explains the gap.": "causal",
        "The start is responsible for it.": "causal",
        "Uncapped, the weight fails to shift the scores.": '"fails"',
        "The twin never led.": '"never"',
        "A free gain.": '"free"',
        "The weight is harmful on Santander.": '"harmful"',
        "The factorial's replication showed it.": '"replication"',
        r"In the five 50\% draws the replication held.": '"replication"',  # a literal percent is \% in LaTeX (a bare % opens a comment)
        "This is odds-shift slippage.": '"odds-shift"',
        "The arms are practically equivalent within the margin.": '"equivalent"',
        "Filed at 12:00 JST.": "time-zone",
        "Filed at 09:00 PST.": "time-zone",
        "Data from Japan.": "country",
        "The German benchmark.": "country",
    }
    for sent, rule in fires.items():
        hits = _d4(sent)
        assert hits and all(rule in t for _, t in hits), (sent, hits)
    silent = [
        "The prediction explains 40% of the gap.",  # no start or budget in the sentence
        "From the default start the weight fails to shift the scores.",
        "The weight is harmful by more than the margin.",
        "The registered replication (Table S-D) met the bar in every draw.",  # PREREG_v2's own name, no factorial marker
        "Filed at 12:00 UTC.",
        "The fastest test.",  # no whole-word time zone
        "The Santander data.",
        "Two equivalence classes of matrices.",  # not about R3 or the margin
    ]
    for sent in silent:
        assert _d4(sent) == [], sent


def test_d4_reports_file_and_line_and_honours_the_allowlist(tmp_path):
    text = "% never mind this comment\nFirst sentence is fine.\nHence (a) a common weight never changes\nthe within-row order. Then the\nweight fails here."
    hits = _d4(text)
    assert [(ln, t.split(":")[0]) for ln, t in hits] == [(3, '"never"'), (4, '"fails" without "from the default start"')]
    # an allowlisted phrase (whitespace-tolerant, across a line break) is blanked; the same word elsewhere still fires
    allow = ["a common weight never changes the within-row order"]
    assert [(ln, t.split(":")[0]) for ln, t in _d4(text, allow)] == [(4, '"fails" without "from the default start"')]
    assert _d4("The twin never led. " + allow[0] + ".", allow) and len(_d4("The twin never led. " + allow[0] + ".", allow)) == 1
    # the repository's allowlist file: the PREREG_v2 verdict's "replication" does not fire when quoted with the factorial nearby
    phrases = bg.read_allowlist(ROOT / "publications" / "ecir" / "banned_words_allowlist.txt")
    assert any(p.startswith("In our replication the twin met that bar") for p in phrases)
    quoted = "The factorial repeats it: " + next(p for p in phrases if p.startswith("In our replication"))
    assert _d4(quoted, phrases) == [] and _d4(quoted) != []
    # deviation C118 (11): "library default" is not a name of the default start (XGBoost sets it as a base margin)
    assert [t.split(":")[0] for _ln, t in _d4("With the library-default initial score the weight lost.")] == ['"library default" for the default start']
    # the variants directory: every .tex / .md file, reported by name
    variants = tmp_path / "variants"
    variants.mkdir()
    (variants / "V-A.tex").write_text("From its weighted prior the weight never led.\n", encoding="utf-8")
    (variants / "V-B.md").write_text("Fine.\n", encoding="utf-8")
    (variants / "notes.json").write_text('{"never": 1}', encoding="utf-8")
    ecir, figures = make_ecir(tmp_path)
    findings, report = bg.run_gates(ecir, figures, variants=variants, gates=("D4",))
    assert [(f.file, f.line) for f in findings] == [("V-A.tex", 1)] and report["allowlist_phrases"] == 0
    assert bg.main(["--ecir-dir", str(ecir), "--variants", str(variants), "--gates", "D4"]) == 1
    with pytest.raises(SystemExit):
        bg.run_gates(ecir, figures, variants=tmp_path / "missing", gates=("D4",))
    # the body: a banned sentence in main.tex, and the allowlist file next to it
    ecir2, figures2 = make_ecir(tmp_path / "body", body="The twin never led.", allowlist="# comment\nThe twin never led.\n")
    assert bg.run_gates(ecir2, figures2, gates=("D4",))[0] == []
    assert bg.run_gates(ecir2, figures2, allowlist=tmp_path / "no_such_file", gates=("D4",))[0] != []
