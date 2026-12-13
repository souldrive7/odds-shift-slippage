"""Flatten a paper source to plain text for review: expand every ``\\n<Name>`` macro from
``figures/numbers.json``, drop the preamble and floats' plumbing, and strip the common TeX markup so that
every reviewer (human or model) reads the same numbers the PDF shows.

Usage:  python publications/shared/tex2txt.py publications/arxiv-audit/main.tex > main_flat.txt
        python publications/shared/tex2txt.py publications/arxiv-audit/supplement.tex
Table bodies (``\\inputbody{figures/...}``) are inlined from figures/, so the flattened text carries them.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NUMS = json.loads((HERE / "figures" / "numbers.json").read_text(encoding="utf-8"))
KEYS = sorted(NUMS, key=len, reverse=True)

SUBS = [
    (r"\\mapseven", "MAP@7"),
    (r"\\mapk", "MAP@K"),
    (r"\\Sm\b", "LGBM-w"),
    (r"\\Nm\b", "LGBM-0"),
    (r"\\Wm\b", "WGB"),
    (r"\\Supp\{([^}]*)\}", r"online supplement, \1"),
    (r"\\[Cc]ref\{([^}]*)\}", r"[\1]"),
    (r"\\ref\{([^}]*)\}", r"[\1]"),
    (r"\\cite\{([^}]*)\}", r"[\1]"),
    (r"\\label\{[^}]*\}", ""),
    (r"\\(?:textbf|emph|texttt|textsf|textit|mathrm|operatorname|text)\{([^}]*)\}", r"\1"),
    (r"\\(?:section|subsection|paragraph)\*?\{([^}]*)\}", r"\n## \1\n"),
    (r"\\caption\{", "CAPTION: "),
    (r"\\begin\{(?:enumerate|itemize)\}(?:\[[^\]]*\])?", ""),
    (r"\\end\{(?:enumerate|itemize)\}", ""),
    (r"\\item\s*", "\n- "),
    (r"\\begin\{(?:figure|table)\}(?:\[[^\]]*\])?", "\n[FLOAT]\n"),
    (r"\\end\{(?:figure|table)\}", "\n[/FLOAT]\n"),
    (r"\\begin\{(?:proposition|lemma|corollary|remark|theorem)\}(?:\[([^\]]*)\])?", r"\n** \1 **\n"),
    (r"\\end\{(?:proposition|lemma|corollary|remark|theorem)\}", "\n"),
    (r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}", r"[figure \1]"),
    (r"\\(?:centering|toprule|midrule|bottomrule|hline|small|scriptsize|footnotesize|maketitle|FloatBarrier|noindent)\b", ""),
    (r"\\cmidrule(?:\([^)]*\))?\{[^}]*\}", ""),
    (r"\\multicolumn\{\d+\}\{[^}]*\}\{([^}]*)\}", r"\1"),
    (r"\\(?:resizebox|setlength)\{[^}]*\}\{[^}]*\}\{?", ""),
    (r"\\begin\{tabular\}\{[^}]*\}", ""),
    (r"\\end\{tabular\}\}?", ""),
    (r"\\(?:begin|end)\{abstract\}", ""),
    (r"\\keywords\{([^}]*)\}", r"Keywords: \1"),
    (r"\\and\b", ";"),
    (r"\\url\{([^}]*)\}", r"\1"),
    (r"\\%", "%"),
    (r"\\_", "_"),
    (r"\\&", "&"),
    (r"\\,", " "),
    (r"\\;", " "),
    (r"\\xspace", ""),
    (r"~", " "),
    (r"---", "—"),
    (r"--", "–"),
    (r"``|''", '"'),
    (r"\\\\", "\n"),
    (r" & ", " | "),
]


def expand(text: str) -> str:
    def sub(m: re.Match) -> str:
        name = m.group(1)
        if name in NUMS:
            return str(NUMS[name])
        raise KeyError(f"undefined macro \\n{name}")

    return re.sub(r"\\n([A-Za-z]+)(?:\{\})?", sub, text)


def flatten(path: Path) -> str:
    s = path.read_text(encoding="utf-8")
    if "\\begin{document}" in s:
        s = s.split("\\begin{document}", 1)[1]
    s = s.split("\\bibliographystyle", 1)[0]
    s = re.sub(r"(?m)^%.*\n", "", s)  # comment lines
    s = re.sub(r"(?<!\\)%.*", "", s)  # trailing comments

    def body(m: re.Match) -> str:
        return (HERE / m.group(1)).read_text(encoding="utf-8")

    s = re.sub(r"\\inputbody\{([^}]*)\}", body, s)
    s = expand(s)
    for pat, rep in SUBS:
        s = re.sub(pat, rep, s)
    s = re.sub(r"\$([^$]*)\$", r"\1", s)  # unwrap inline math
    s = re.sub(r"[{}]", "", s)
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip() + "\n"


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        sys.stdout.reconfigure(encoding="utf-8")
        print(flatten(Path(arg)))
