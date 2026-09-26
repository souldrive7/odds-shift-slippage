"""Table 3 prototype V3, the minimal change: the draft-13 verdict matrix with the median over the draws of d (twin
minus weighted arm) printed under each word (fig_t3_v3_verdicts.pdf); Fig. 3 unchanged. Applies to 627d2d7's
main.tex; writes the worktree's main.tex (or argv[1])."""
from t3patch_common import OLD_HEAD_COMMENT, OLD_T3_BODY, OLD_T3_CAPTION, base, rep, write

NEW_T3_CAPTION = r"""\caption{The registered factorial: the category (R1--R5, \cref{sec:decision}) of each primary comparison, a weighted arm against its twin, each tuned on its own and calibrated alike, over five 50\% training-row draws; per start and budget a cell gives $\mapseven$ and rare-tercile recall@7, under each word the median over the draws of d, twin minus weighted arm (positive: the twin did better). The last columns give the arm the registered keep-weight rule keeps at B$^*$ (Instacart: its cell), for $n_-/n_+$ and $\sqrt{n_-/n_+}$ (\Supp{Table~S-H}). The key maps every word and fill to its registered code. Other numbers: \Supp{Table~S-F}. On corel5k the calibrated twin, W and W0 recalled no rare positive in any draw.}"""
NEW_T3_BODY = r"""\IfFileExists{../shared/figures/fig_t3_v3_verdicts.pdf}{\includegraphics[width=\textwidth]{figures/fig_t3_v3_verdicts.pdf}}{\fbox{\parbox[c][5.4cm][c]{0.96\textwidth}{\centering [FX placeholder: the verdict matrix, generated from the factorial's analysis files.]}}}"""
NEW_HEAD_COMMENT = r"""% Table 3 prototype V3 (2026-09-26, scratch): the verdict matrix with the median d under each word
% (fig_t3_v3_verdicts.pdf); built from HYPOTHETICAL mock values only (table3_2026-09-25/make_t3_prototypes.py)."""

s = base()
s = rep(s, OLD_T3_CAPTION, NEW_T3_CAPTION)
s = rep(s, OLD_T3_BODY, NEW_T3_BODY)
s = rep(s, OLD_HEAD_COMMENT, NEW_HEAD_COMMENT)
print("V3 written to", write(s))
