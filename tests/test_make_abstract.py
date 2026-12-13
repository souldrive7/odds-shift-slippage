"""Tests of publications/ecir/make_abstract.py (the EasyChair title / abstract / keywords as plain text) on small
fixture sources in tmp_path: a fake main.tex, fx_text.tex, factorial_numbers.tex and numbers.json with invented
sentences. No result file is read.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "publications" / "ecir" / "make_abstract.py"
if not SCRIPT.is_file():
    pytest.skip("publications/ecir/make_abstract.py is not part of this tree", allow_module_level=True)
_spec = importlib.util.spec_from_file_location("make_abstract", SCRIPT)
ma = importlib.util.module_from_spec(_spec)
sys.modules["make_abstract"] = ma
_spec.loader.exec_module(ma)

# the structure of the repository's fx_text.tex: \FxOpt, the \ifdefined branch over the generated macros with
# \providecommand fallbacks, the placeholder branch marked [FX]
FX_TEXT = r"""% the sentences of the factorial
\newcommand{\FxOpt}[1]{\if\relax\detokenize\expandafter{#1}\relax\unskip\else#1\fi}
\ifdefined\nFxThesis
\newcommand{\FxThesis}{\nFxThesis}
\newcommand{\FxAbstractInterp}{\nFxAbstractInterp}
\newcommand{\FxAbstractOverride}{\FxOpt{\nFxAbstractOverride}}
\newcommand{\FxKeepVerdict}{\nFxKeepVerdict}
\providecommand{\nFxAbstractMild}{}
\providecommand{\nFxAbstractPointer}{Every primary factorial comparison is tabulated in the paper.}
\newcommand{\FxAbstractMild}{\FxOpt{\nFxAbstractMild}}
\newcommand{\FxAbstractPointer}{\FxOpt{\nFxAbstractPointer}}
\newcommand{\FxNotYet}{\FxOpt{\nFxNotYet}}
\else
\newcommand{\FxThesis}{[FX] placeholder thesis.}
\newcommand{\FxAbstractInterp}{[FX] placeholder interpretation.}
\newcommand{\FxAbstractOverride}{}
\newcommand{\FxKeepVerdict}{[FX] placeholder verdict.}
\newcommand{\FxAbstractMild}{[FX] The milder weight $\sqrt{n_-/n_+}$ gave the same verdicts.}
\newcommand{\FxAbstractPointer}{\unskip}
\newcommand{\FxNotYet}{\unskip}
\fi
"""

SENTENCES = {  # invented outcomes
    "nFxThesis": "From the default start the weighted arm trailed its twin in every draw.",
    "nFxAbstractInterp": r"On \mapseven{} the default-start weight trailed its twin by more than the margin on \nNsettings{} settings.",
    "nFxAbstractOverride": "",
    "nFxKeepVerdict": "Under the registered rule the weight is kept from the default start in no setting.",
    "nFxAbstractMild": r"The milder weight $\sqrt{n_-/n_+}$, run on five settings, gave the same verdicts there.",
    "nFxAbstractPointer": "",
}

FREE = r"A class weight $w_j$ promises to shift label $j$'s scores by $\ln w_j$, which top-$K$ rankers subtract at B$^{*}$."
MAIN = r"""\documentclass{llncs}
\begin{document}
\title{Does a Class Weight Pay? Top-$K$ Ranking with \nNsettings{} Settings}
\begin{abstract}
%FREE% \FxAbstractInterp{} \FxAbstractOverride{} \FxKeepVerdict{} \FxAbstractMild{} \FxAbstractPointer{}
\keywords{top-$K$ recommendation \and class weights}
\end{abstract}
\end{document}
"""


def make_sources(tmp_path: Path, *, numbers: bool = True, sentences: dict | None = None, free: str = FREE) -> dict[str, Path]:
    ecir, figures = tmp_path / "publications" / "ecir", tmp_path / "publications" / "shared" / "figures"
    ecir.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    (figures / "numbers.json").write_text(json.dumps({"Nsettings": "7", "Nraw": "10"}), encoding="utf-8")
    factorial = figures / "factorial_numbers.tex"
    if numbers:
        s = {**SENTENCES, **(sentences or {})}
        factorial.write_text("% AUTO-GENERATED\n" + "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in s.items()), encoding="utf-8", newline="\n")
    (ecir / "fx_text.tex").write_text(FX_TEXT, encoding="utf-8", newline="\n")
    (ecir / "main.tex").write_text(MAIN.replace("%FREE%", free), encoding="utf-8", newline="\n")
    return {"main": ecir / "main.tex", "fx_text": ecir / "fx_text.tex", "factorial": factorial, "numbers": figures / "numbers.json"}


def build(tmp_path: Path, **kw) -> "ma.Fields":
    p = make_sources(tmp_path, **kw)
    return ma.build(p["main"], p["fx_text"], p["factorial"], p["numbers"])


EXPECTED = ("A class weight w_j promises to shift label j's scores by ln w_j, which top-K rankers subtract at B*. "
            "On MAP@7 the default-start weight trailed its twin by more than the margin on 7 settings. "
            "Under the registered rule the weight is kept from the default start in no setting. "
            "The milder weight sqrt(n−/n+), run on five settings, gave the same verdicts there.")


def test_slots_resolved_and_empty_optional_slot_leaves_no_trace(tmp_path):
    f = build(tmp_path)
    # a non-empty slot, in the order of main.tex; the empty optional slots (\FxOpt) leave a single space, no TeX
    assert f.abstract == EXPECTED
    assert "  " not in f.abstract and "\\" not in f.abstract and "{" not in f.abstract
    assert f.problems() == []
    # the generated (empty) \nFxAbstractPointer wins over fx_text.tex's \providecommand fallback, so the pointer is empty
    assert f.empty_slots == ["FxAbstractOverride", "FxAbstractPointer"]
    assert f.undefined == []
    # the other fields
    assert f.title == "Does a Class Weight Pay? Top-K Ranking with 7 Settings"
    assert f.keywords == ["top-K recommendation", "class weights"]


def test_math_to_plain_text():
    assert ma.plain(r"the weight $\sqrt{n_-/n_+}$ and $\ln(n_-/n_+)$") == "the weight sqrt(n−/n+) and ln(n−/n+)"
    assert ma.plain(r"\mapseven{} at B$^{*}$; $p_{ij}$, $\sqrt{\cdot}$") == "MAP@7 at B*; p_ij, sqrt(·)"
    assert ma.plain(r"$w_j{=}n_-/n_+$ and top-$K$") == "w_j=n−/n+ and top-K"


def test_word_count_is_count_words_of_the_plain_text(tmp_path):
    f = build(tmp_path)
    assert f.words == ma.count_words(EXPECTED) == 63
    assert ma.count_words("(n = 4) MAP@7 — top-K") == 4  # "=" and "—" are not words


def test_pointer_prints_when_mild_is_empty_and_fallback_when_the_generator_omits_it(tmp_path):
    # the generated file defines \nFxAbstractMild empty and no \nFxAbstractPointer: fx_text.tex's \providecommand text prints
    s = {k: v for k, v in SENTENCES.items() if k != "nFxAbstractPointer"}
    s["nFxAbstractMild"] = ""
    p = make_sources(tmp_path, sentences=None)
    p["factorial"].write_text("".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in s.items()), encoding="utf-8", newline="\n")
    f = ma.build(p["main"], p["fx_text"], p["factorial"], p["numbers"])
    assert f.abstract.endswith("in no setting. Every primary factorial comparison is tabulated in the paper.")
    assert f.empty_slots == ["FxAbstractOverride", "FxAbstractMild"]


def test_undefined_nfx_macro_prints_nothing_and_is_reported(tmp_path):
    f = build(tmp_path, free=FREE + r" \FxNotYet{}")
    assert f.abstract == EXPECTED
    assert f.undefined == ["nFxNotYet"]
    assert "FxNotYet" in f.empty_slots


def test_unknown_slot_and_unknown_number_macro_fail(tmp_path):
    with pytest.raises(KeyError, match="FxNoSuchSlot"):
        build(tmp_path, free=r"\FxNoSuchSlot{} " + FREE)
    with pytest.raises(KeyError, match="nNoSuchNumber"):
        build(tmp_path, free=r"\nNoSuchNumber{} " + FREE)


def test_placeholder_branch_without_the_generated_file_is_refused(tmp_path, capsys):
    p = make_sources(tmp_path, numbers=False)
    f = ma.build(p["main"], p["fx_text"], p["factorial"], p["numbers"])
    assert "[FX]" in f.abstract
    assert any("placeholder" in msg for msg in f.problems())
    rc = ma.main(["--main", str(p["main"]), "--fx-text", str(p["fx_text"]), "--factorial", str(p["factorial"]), "--numbers", str(p["numbers"]),
                  "--out", str(tmp_path / "out")])
    assert rc == 1
    assert "FAIL" in capsys.readouterr().err
    assert not (tmp_path / "out").exists()


def test_cli_writes_the_three_files_and_applies_the_word_limit(tmp_path, capsys):
    p = make_sources(tmp_path)
    args = ["--main", str(p["main"]), "--fx-text", str(p["fx_text"]), "--factorial", str(p["factorial"]), "--numbers", str(p["numbers"])]
    out = tmp_path / "out"
    assert ma.main([*args, "--out", str(out)]) == 0
    printed = capsys.readouterr().out
    assert "63 words (limit 250)" in printed
    assert "empty: FxAbstractOverride, FxAbstractPointer" in printed
    assert (out / "abstract.txt").read_text(encoding="utf-8") == EXPECTED + "\n"
    assert (out / "title.txt").read_text(encoding="utf-8") == "Does a Class Weight Pay? Top-K Ranking with 7 Settings\n"
    assert (out / "keywords.txt").read_text(encoding="utf-8") == "top-K recommendation\nclass weights\n"
    # C60 (8): over the limit by registered text alone, with an opening at or below the shortest (69 words): permitted, and said
    assert ma.main([*args, "--out", str(tmp_path / "out2"), "--limit", "50"]) == 0
    assert "permitted by C60 (8)" in capsys.readouterr().out


def test_default_cost_display_macros_resolve_from_their_file(tmp_path):
    # deviation C106: the abstract's default-start lead macros (\nFxDefaultMapLead...) come from default_cost_numbers.tex, not from
    # factorial_numbers.tex; without that file they print nothing and are reported, as any undefined \nFx macro
    free = FREE + r" Its median \mapseven{} lead was \nFxDefaultMapLeadMin{} to \nFxDefaultMapLeadMax, in \nFxDefaultMapLeadNRone{} of the \nFxDefaultMapLeadNSettings."
    p = make_sources(tmp_path, free=free)
    dcost = p["factorial"].parent / "default_cost_numbers.tex"
    dcost.write_text("% AUTO-GENERATED\n" + "\n".join([r"\newcommand{\nFxDefaultMapLeadMin}{0.0102}", r"\newcommand{\nFxDefaultMapLeadMax}{0.0315}",
                                                      r"\newcommand{\nFxDefaultMapLeadNRone}{six}", r"\newcommand{\nFxDefaultMapLeadNSettings}{eight}"]) + "\n",
                     encoding="utf-8", newline="\n")
    f = ma.build(p["main"], p["fx_text"], p["factorial"], p["numbers"], dcost)
    assert "Its median MAP@7 lead was 0.0102 to 0.0315, in six of the eight." in f.abstract and f.undefined == [] and f.problems() == []
    g = ma.build(p["main"], p["fx_text"], p["factorial"], p["numbers"], tmp_path / "absent.tex")
    assert g.undefined == ["nFxDefaultMapLeadMax", "nFxDefaultMapLeadMin", "nFxDefaultMapLeadNRone", "nFxDefaultMapLeadNSettings"]
