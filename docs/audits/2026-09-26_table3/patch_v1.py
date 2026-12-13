"""Table 3 prototype V1, the numeric main table (settings x arms at B*, symbol marks, bold best mean, B60 marks, kept
columns), in place of the draft-13 verdict matrix; Fig. 3's boxes relabelled to the same marks, its verdict column
dropped (Table 3 carries it). Applies to 627d2d7's main.tex; writes the worktree's main.tex (or argv[1])."""
from t3patch_common import (OLD_F3_GRAPHIC, OLD_F3_POINTER, OLD_HEAD_COMMENT, OLD_T3_BODY, OLD_T3_CAPTION, base, rep, table_body,
                            write)

NEW_T3_CAPTION = r"""\caption{\textbf{Calibrated $\mapseven$ and rare-tercile recall@7 at B$^*$, each weighted arm marked with its registered category against the twin.} Mean over five 50\% training-row draws, sd as subscript; bold: the highest mean of its block, not a test. Marks (\cref{sec:decision}; margins $0.005$ and $0.02$), against the twin of the row: $\blacktriangledown$~R1 and $\triangledown$~R4, the twin ahead; $\blacktriangle$~R2, the arm ahead; $\approx$~R3, within the margin; $\diamond$~R5, unresolved; inc., under three draws; (k), k draws. B60: the categories at 60 trees, $\mapseven$/rare. Kept at B$^*$ (Instacart: its one cell), default/weighted-prior start: N the twin, W or W0 the weight, ? undecided, for $n_-/n_+$ and $\sqrt{n_-/n_+}$ (\Supp{Table~S-H}). N0: the twin started where W0 starts. Draws: \cref{fig:factorial}; medians: \Supp{Table~S-F}. On corel5k the calibrated twin, W and W0 recalled no rare positive in any draw.}"""
NEW_F3_GRAPHIC = r"""\includegraphics[width=\textwidth]{figures/fig_t3_map_sym.pdf}"""
NEW_F3_POINTER = r"""Marks as in \cref{tab:factorial} (rare-label draws: \Supp{S8}).}"""
NEW_HEAD_COMMENT = r"""% Table 3 prototype V1 (2026-09-26, scratch): a numeric table (tab_t3_v1_body.tex) replaces the verdict matrix;
% built from HYPOTHETICAL mock values only (table3_2026-09-25/make_t3_prototypes.py)."""

s = base()
s = rep(s, OLD_T3_CAPTION, NEW_T3_CAPTION)
s = rep(s, OLD_T3_BODY, table_body("tab_t3_v1_body.tex"))
s = rep(s, OLD_F3_GRAPHIC, NEW_F3_GRAPHIC)
s = rep(s, OLD_F3_POINTER, NEW_F3_POINTER)
s = rep(s, OLD_HEAD_COMMENT, NEW_HEAD_COMMENT)
print("V1 written to", write(s))
