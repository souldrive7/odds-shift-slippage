"""Table 3 prototype V4, the accepted-paper orientation: numbered arm rows (N, W, W0, N0 per utility; B60 categories;
kept for both weights) x setting columns, marks against the twin row, cited by row number in Section 6; Fig. 3's boxes
relabelled to the same marks, its verdict column dropped. Row numbers below assume the PREREG_v6 layout (N0 and the
milder weight analysed). Applies to 627d2d7's main.tex; writes the worktree's main.tex (or argv[1])."""
from t3patch_common import (OLD_F3_GRAPHIC, OLD_F3_POINTER, OLD_HEAD_COMMENT, OLD_T3_BODY, OLD_T3_CAPTION, base, rep, table_body,
                            write)

NEW_T3_CAPTION = r"""\caption{\textbf{Calibrated $\mapseven$ and rare-tercile recall@7 of every arm at B$^*$, rows numbered as the text cites them.} Mean over five 50\% training-row draws; bold: the highest mean of its column and block, not a test. N: the twin; W, W0: the weight from the default start, from the weighted prior; N0: the twin started where W0 starts. Marks (\cref{sec:decision}; margins $0.005$ and $0.02$), against row 1 (rare: row 5); a subscript mark, against the row it names: $\blacktriangledown$~R1 and $\triangledown$~R4, the twin ahead; $\blacktriangle$~R2, the arm ahead; $\approx$~R3, within the margin; $\diamond$~R5, unresolved; inc., under three draws; (k), k draws. Rows 9--10: the categories at B60; rows 11--12: the arm kept at B$^*$, default/weighted-prior start (N the twin, W or W0 the weight, ? undecided; $\sqrt{\cdot}$: \Supp{Table~S-H}). $^{\ddagger}$Uncapped, 60 trees. Draws: \cref{fig:factorial}; medians: \Supp{Table~S-F}. On corel5k the calibrated twin, W and W0 recalled no rare positive in any draw.}"""
NEW_F3_GRAPHIC = r"""\includegraphics[width=\textwidth]{figures/fig_t3_map_sym.pdf}"""
NEW_F3_POINTER = r"""Marks as in \cref{tab:factorial} (rare-label draws: \Supp{S8}).}"""
NEW_HEAD_COMMENT = r"""% Table 3 prototype V4 (2026-09-26, scratch): numbered arm rows x setting columns (tab_t3_v4_body.tex) replace the
% verdict matrix; built from HYPOTHETICAL mock values only (table3_2026-09-25/make_t3_prototypes.py)."""
# row citations in Section 6 (pointers only; no registered sentence changes)
OLD_ARMS = r"""\paragraph{The factorial (PREREG\_v4--v6): design.} Arms W, W0 and N;"""
NEW_ARMS = r"""\paragraph{The factorial (PREREG\_v4--v6): design.} Arms W, W0 and N (\cref{tab:factorial}, rows 1--3);"""
OLD_V6 = r"""PREREG\_v6 adds the milder weight $\sqrt{n_{-,j}/n_{+,j}}$ from both starts on Santander LightGBM and the four smaller benchmarks, and on Instacart N0, the twin started where W0 starts."""
NEW_V6 = r"""PREREG\_v6 adds the milder weight $\sqrt{n_{-,j}/n_{+,j}}$ from both starts on Santander LightGBM and the four smaller benchmarks (row 12), and on Instacart N0, the twin started where W0 starts (row 4)."""
OLD_SCOPE = r"""only Instacart has a twin at the weighted prior (N0)."""
NEW_SCOPE = r"""only Instacart has a twin at the weighted prior (N0, row 4)."""

s = base()
s = rep(s, OLD_T3_CAPTION, NEW_T3_CAPTION)
s = rep(s, OLD_T3_BODY, table_body("tab_t3_v4_body.tex"))
s = rep(s, OLD_F3_GRAPHIC, NEW_F3_GRAPHIC)
s = rep(s, OLD_F3_POINTER, NEW_F3_POINTER)
s = rep(s, OLD_HEAD_COMMENT, NEW_HEAD_COMMENT)
s = rep(s, OLD_ARMS, NEW_ARMS)
s = rep(s, OLD_V6, NEW_V6)
s = rep(s, OLD_SCOPE, NEW_SCOPE)
print("V4 written to", write(s))
