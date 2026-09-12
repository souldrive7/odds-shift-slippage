"""EasyChair fields for the ECIR submission, from the ECIR main.tex and the generated macros.

Reads the title, the abstract and the keywords of ``publications/ecir/main.tex``, expands every
``\\n<Name>`` macro from ``publications/shared/figures/numbers.json`` (so the plain text carries the
same numbers as the PDF), strips the TeX markup, and writes

    publications/ecir/submission/title.txt
    publications/ecir/submission/abstract.txt
    publications/ecir/submission/keywords.txt      (one keyword per line)

printing the character and word counts. Any macro it cannot expand or any backslash left in the
output is an error, not a warning.

Usage:  python publications/ecir/make_abstract.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = HERE / "main.tex"
NUMBERS = HERE.parent / "shared" / "figures" / "numbers.json"
OUT = HERE / "submission"

# TeX -> plain text, applied in order. Math is unwrapped, not typeset.
SUBS: list[tuple[str, str]] = [
    (r"\\mapseven", "MAP@7"),
    (r"\\mapk", "MAP@K"),
    (r"\\texttt\{([^}]*)\}", r"\1"),
    (r"\\emph\{([^}]*)\}", r"\1"),
    (r"\\textbf\{([^}]*)\}", r"\1"),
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


def expand_macros(text: str, nums: dict[str, str]) -> str:
    keys = sorted(nums, key=len, reverse=True)  # longest first: \nSraw must not eat \nSrawAll

    def sub(m: re.Match) -> str:
        name = m.group(1)
        for k in keys:
            if name == k:
                return str(nums[k])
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


def main() -> int:
    tex = MAIN.read_text(encoding="utf-8")
    nums = json.loads(NUMBERS.read_text(encoding="utf-8"))
    title = re.search(r"^\\title\{(.*)\}\s*$", tex, re.M).group(1)
    abstract = re.search(r"\\begin\{abstract\}\n(.*?)\n\\keywords", tex, re.S).group(1)
    keywords = re.search(r"\\keywords\{(.*?)\}\s*$", tex, re.M | re.S).group(1)
    title_p = plain(expand_macros(title, nums))
    abstract_p = plain(expand_macros(abstract, nums))
    kw = [plain(k) for k in keywords.split("\\and")]
    for name, s in (("title", title_p), ("abstract", abstract_p), *((f"keyword {i}", k) for i, k in enumerate(kw))):
        if "\\" in s or "{" in s or "}" in s:
            sys.stderr.write(f"[make_abstract] FAIL: TeX left in {name}: {s}\n")
            return 1
    OUT.mkdir(exist_ok=True)
    (OUT / "title.txt").write_text(title_p + "\n", encoding="utf-8", newline="\n")
    (OUT / "abstract.txt").write_text(abstract_p + "\n", encoding="utf-8", newline="\n")
    (OUT / "keywords.txt").write_text("\n".join(kw) + "\n", encoding="utf-8", newline="\n")
    print(f"title:    {len(title_p)} chars")
    print(f"abstract: {len(abstract_p)} chars, {len(abstract_p.split())} words")
    print(f"keywords: {len(kw)}: {', '.join(kw)}")
    print(f"wrote {OUT / 'title.txt'}, abstract.txt, keywords.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
