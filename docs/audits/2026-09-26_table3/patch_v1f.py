"""Reserve measurement only (not a proposal to apply as is): V1 with Fig. 3 (the MAP@7 forest plot) moved out of the
body, its pointers sent to Supp. S8 (which would then have to print that figure beside its rare-label one). Measures
how many lines the cheapest honest saving buys if a later edit makes a prototype spill. Applies to 627d2d7's
main.tex; writes the worktree's main.tex (or argv[1])."""
from t3patch_common import OLD_HEAD_COMMENT, OLD_T3_BODY, OLD_T3_CAPTION, base, rep, table_body, write

from patch_v1 import NEW_T3_CAPTION as V1_CAPTION  # noqa: E402  (importing runs patch_v1 on the worktree first; overwritten below)

OLD_FIG3_BLOCK = r"""\IfFileExists{../shared/figures/fig_factorial_map_ecir.pdf}{%
\begin{figure}[t]
\centering
\includegraphics[width=\textwidth]{figures/fig_factorial_map_ecir.pdf}
\caption{\textbf{Right of the grey band the twin led by more than the margin in that draw; left of it the weighted arm did.} d: twin minus weighted arm, calibrated $\mapseven$, per 50\% draw with its 95\% paired cluster bootstrap interval; band: the margin of $0.005$. Boxes and verdicts as in \cref{tab:factorial} (rare-label draws: \Supp{S8}).}
\label{fig:factorial}
\end{figure}}{%
\begin{figure}[t]
\centering
\includegraphics[width=\textwidth]{figures/fig3_capsel_ecir.pdf}
\caption{\textbf{[FX placeholder: the factorial figure replaces this one.]} PREREG\_v2 draws at the selected caps.}
\label{fig:factorial}
\end{figure}}

"""
OLD_RESULT_POINTER = r"""every $\mapseven$ draw: \cref{fig:factorial})"""
NEW_RESULT_POINTER = r"""every draw: \Supp{S8})"""
OLD_CAPTION_POINTER = r"""Draws: \cref{fig:factorial}; medians"""
NEW_CAPTION_POINTER = r"""Draws: \Supp{S8}; medians"""
NEW_HEAD_COMMENT = r"""% Table 3 prototype V1 + Fig. 3 moved to the supplement (2026-09-26, scratch, a page-fit reserve measurement only);
% built from HYPOTHETICAL mock values only (table3_2026-09-25/make_t3_prototypes.py)."""

s = base()
s = rep(s, OLD_T3_CAPTION, rep(V1_CAPTION, OLD_CAPTION_POINTER, NEW_CAPTION_POINTER))
s = rep(s, OLD_T3_BODY, table_body("tab_t3_v1_body.tex"))
s = rep(s, OLD_FIG3_BLOCK, "")
s = rep(s, OLD_RESULT_POINTER, NEW_RESULT_POINTER)
s = rep(s, OLD_HEAD_COMMENT, NEW_HEAD_COMMENT)
assert "fig:factorial" not in s, "a pointer to the removed figure is left"
print("V1f written to", write(s))
