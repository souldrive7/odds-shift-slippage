"""Shared helpers of the Table 3 patch scripts: the draft-13 main.tex (627d2d7) as the base, exact replacements.
usage from a patch script: s = base(); s = rep(s, OLD, NEW); write(s)   (target: the scratch worktree, or argv[1])"""
import subprocess
import sys
from pathlib import Path

WT = Path("C:/dev/capsel_run_2026-09-24/table3_2026-09-25/wt")
BASE_COMMIT = "627d2d7"


def base() -> str:
    """main.tex exactly as committed in draft 13 (never the working copy)."""
    out = subprocess.run(["git", "-C", str(WT), "show", f"{BASE_COMMIT}:publications/ecir/main.tex"], capture_output=True, check=True)
    return out.stdout.decode("utf-8")


def rep(s: str, old: str, new: str) -> str:
    n = s.count(old)
    assert n == 1, f"expected exactly one occurrence, found {n}: {old[:90]!r}"
    return s.replace(old, new)


def write(s: str) -> Path:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else WT / "publications/ecir/main.tex"
    target.write_text(s, encoding="utf-8", newline="\n")
    return target


# ---- the draft-13 text the patches replace (verbatim) ----------------------------------------------------------
OLD_T3_CAPTION = r"""\caption{The registered factorial: the category (R1--R5, \cref{sec:decision}) of each primary comparison, a weighted arm against its twin, each tuned on its own and calibrated alike, over five 50\% training-row draws; per start and budget a cell gives $\mapseven$ and rare-tercile recall@7. The last columns give the arm the registered keep-weight rule keeps at B$^*$ (Instacart: its cell), for $n_-/n_+$ and $\sqrt{n_-/n_+}$ (\Supp{Table~S-H}). The key maps every word and fill to its registered code. Numbers: \Supp{Table~S-F}. On corel5k the calibrated twin, W and W0 recalled no rare positive in any draw.}"""
OLD_T3_BODY = r"""\IfFileExists{../shared/figures/fig_factorial_verdicts_ecir.pdf}{\includegraphics[width=\textwidth]{figures/fig_factorial_verdicts_ecir.pdf}}{\fbox{\parbox[c][5.4cm][c]{0.96\textwidth}{\centering [FX placeholder: the verdict matrix, generated from the factorial's analysis files.]}}}"""
OLD_F3_GRAPHIC = r"""\includegraphics[width=\textwidth]{figures/fig_factorial_map_ecir.pdf}"""
OLD_F3_POINTER = r"""Boxes and verdicts as in \cref{tab:factorial} (rare-label draws: \Supp{S8}).}"""
OLD_HEAD_COMMENT = r"""% Draft 13 (2026-09-25): the verdict matrix fig_factorial_verdicts_ecir is Section 6's category table (Table 3,
% tab:factorial; numbers in Supp. Table S-F)."""


def table_body(name: str) -> str:
    """A generated tabular in place of the matrix, with the draft's placeholder when it does not exist."""
    return (r"\IfFileExists{../shared/figures/" + name + r"}{\inputbody{figures/" + name + r"}}{\fbox{\parbox[c][5.4cm][c]{0.96\textwidth}"
            r"{\centering [FX placeholder: the numeric factorial table, generated from the factorial's analysis files.]}}}")
