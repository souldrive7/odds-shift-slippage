r"""Derive the anonymous ECIR supplement from the arXiv supplement.

Usage:  python derive_supplement.py        (from publications/ecir)
Writes  supplement.tex next to this script (overwriting it). The ECIR supplement is the arXiv supplement
with the author block anonymised, the ECIR-only results (supplement_extra.tex) inlined as S8, a proofs section (S9)
appended -- the ECIR main text keeps its proofs in the supplement -- and no non-anonymous URL. Re-run after editing ../arxiv/supplement.tex.
"""

from __future__ import annotations

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "arxiv" / "supplement.tex"
DST = HERE / "supplement.tex"

s = SRC.read_text(encoding="utf-8")
ANON_BLOCK = "\\author{Anonymous Author(s)}\n\\affiliation{\\institution{Anonymous Institution}\\country{}}\n"
s, n = re.subn(r"\\author\{Akifumi Goto\}.*?\\country\{Japan\}\n\}\n", lambda m: ANON_BLOCK, s, flags=re.S)
assert n == 1, "author block not found"
s = s.replace("\\pdfinfo{ /Author (Akifumi Goto)", "\\pdfinfo{ /Author (Anonymous)")
s = re.sub(r"\\url\{https://github\.com/[^}]*\}", "the anonymous repository", s)
s = s.replace("% arXiv preprint (non-anonymous). Primary category: cs.IR (cross-list cs.LG)",
              "% ECIR 2027 supplementary material (anonymous), derived from ../arxiv/supplement.tex by derive_supplement.py")

PROOFS = r"""
\section{Proofs}
\label{app:proofs}
\paragraph{Shared and distinct separable maps (Remark~1).} Let $g_1,\dots,g_L$ be non-decreasing maps on a common interval $I$. (a) If $g_1=\dots=g_L$, the separable calibrator never creates a strict inversion: $s_{ij}>s_{ik}$ implies $\tilde s_{ij}\ge\tilde s_{ik}$, with equality only when both scores fall in the same plateau of the shared map; this is monotonicity. (b) If the maps are continuous and $g_j(a)<g_k(a)$ for some interior $a\in I$, continuity of $g_j$ gives $b>a$ in $I$ with $g_j(b)<g_k(a)$, and the row with $s_{ij}=b>a=s_{ik}$ has $\tilde s_{ij}<\tilde s_{ik}$. If no such $b$ exists because $a$ is the right endpoint, use continuity of $g_k$ to pick $b<a$ with $g_k(b)>g_j(a)$ and the row $s_{ik}=b<a=s_{ij}$.

\paragraph{Proposition~1 (odds shift).} The weighted loss is the unweighted loss under the tilted distribution whose posterior odds are $w_j$ times the original; the flip condition is the difference of the shifted logits.

\paragraph{Corollary~1 (common weight; what-if).} (a) With $w_j\equiv w$ Proposition~1 adds the same constant $\ln w$ to every logit of a row, a shared strictly increasing map, so no within-row pair is reversed (Remark~1(a)). (b) By Proposition~1 the pair $(j,k)$ with $p_{ij}>p_{ik}$ is reversed iff $\operatorname{logit}p_{ij}-\operatorname{logit}p_{ik}<\ln w_k-\ln w_j$; both sides are functions of the unweighted logits and the intended weights alone, so the set of flipped pairs, and with it the top-$K$ set and loss of the ideal weighted model, is determined before any weighted model is trained.

\paragraph{Lemma~1 (leaf saturation).} $-wn_+\ln\rho-n_-\ln(1-\rho)$ is minimized at $\rho=wn_+/(wn_++n_-)$, and $1-\rho=n_-/(wn_++n_-)\le n_-/(wn_+)$.

\paragraph{Proposition~2 (step budget).} Each round adds at most $\eta c$ in absolute value, so the first two bounds telescope. The mean of $\sigma(F^{w}_j(x_i)-b)$ over $i$ is decreasing in $b$; at $b=T\eta c$ every argument is at most $\operatorname{logit}\hat\pi_j$, so the mean is at most $\hat\pi_j$, and at $b=-T\eta c$ it is at least $\hat\pi_j$; the solution therefore lies in $[-T\eta c,T\eta c]$. The last claim compares the prevalence-matching shift, $|b_j|\le T\eta c$, with the analytic correction $\ln w_j$ of Proposition~1; it bounds their difference, not the pointwise ranking error.

\paragraph{Corollary~2 (when the inversion is exact).} Write $\delta_j(x)=F^{w}_j(x)-\ln w_j-F^{0}_j(x)$ for the residual of Corollary~2, so the inverted score of label $j$ at $x$ is $F^{0}_j(x)+\delta_j(x)$. If $\delta_j(x)$ does not depend on $j$ it shifts every label of the row equally and leaves the within-row order of $F^{0}$ unchanged; $\delta\equiv0$ is the special case. Under a cap, write $D_j(x)=F^{w}_j(x)-F^{0}_j(x)$, so $|D_j|\le 2T\eta c$ by Proposition~2: pointwise equality is $D_j(x)=\ln w_j$, giving $\ln w_j\le 2T\eta c$; a row-constant residual gives $\ln w_j-\ln w_k=D_j(x)-D_k(x)$, which bounds the spread $\max_j\ln w_j-\min_j\ln w_j$ by $4T\eta c$ and leaves the magnitude free, which is why a common weight (Corollary~1(a)) escapes the bound entirely.

"""
marker = "\\bibliographystyle{ACM-Reference-Format}"
assert s.count(marker) == 1
# ECIR revision: the additional results (other metrics, the repeat-purchase baseline, the raw-margin arm,
# the wide tau grid, the XGBoost pair, the Instacart twins) live in supplement_extra.tex and are inlined
# here, so that verify_numbers.py and the anonymity checks see them in supplement.tex.
# ECIR wording: the tie residue is irrecoverable from the STORED probabilities (the raw-margin arm of S8 shows the
# margin keeps the order); the arXiv source keeps its wording until v2.
s = s.replace("no separable map can undo it, a per-label monotone map recovers what remains ordered, and a cap prevents it at training time.",
              "no separable map of the stored probabilities can undo it, a per-label monotone map recovers what remains ordered, and a cap prevents it at training time (the raw margin, where it is kept, restores the order: Section~S8).")
s = s.replace("and (Section~S7) the cap-sweep tables, tie attribution, all-product Instacart MLP, deployment protocol and train-row draws that the main text summarizes.",
              "(Section~S7) the cap-sweep tables, tie attribution, all-product Instacart MLP, deployment protocol and train-row draws that the main text summarizes, (Section~S8) the four-metric, repeat-purchase, raw-margin, wide-grid, XGBoost, Instacart-twin, MLP-seed, longer-training and Corel16k tables, and (Section~S9) the proofs.")
s = s.replace("are omitted from Figure~3 of the main text", "are omitted from Figure~2 of the main text")  # the ECIR main text has no schematic figure
# R3 (audit round 2): the S7 cap-sweep caption still said "canonical" and "level with"; the title says "Supplementary Material"
for _old, _new in (
    # the starred float carried the float package's [H]: acmart drops such a float silently, so Figure S1
    # was absent from every build of this supplement (and of the arXiv one, which is fixed at v2).
    ("\\begin{figure*}[H]", "\\begin{figure*}[t]"),
    # Figure S1 legibility: the ECIR variant is drawn at .85 of this text width (make_fig2.py --ecir), so it prints
    # at 7.5 pt instead of 5.6-6.9 pt, and its non-identifiable labels are grey, not the main paper's unweighted blue.
    # The frozen v0.4.1 file stays untouched; the caption names shapes and the dashed line only, no colours.
    ("\\includegraphics[width=.85\\textwidth]{figures/fig2_shift_vs_lnw.pdf}",
     "\\includegraphics[width=.85\\textwidth]{figures/fig2_shift_vs_lnw_ecir.pdf}"),
    ("\\title{Supplementary Material for: ", "\\title{Online Supplement for: "),
    ("Odds-Shift Slippage in One-vs-Rest Rankers: Diagnosing and Repairing Reweighting-Induced Top-$K$ Errors", "When Weighted Odds Fail: Diagnosing and Repairing Class-Weight Slippage in One-vs-Rest Top-$K$ Ranking"),  # the ECIR submission title (author decision 2026-09-14)
    ("LightGBM did not reproduce the canonical uncapped pair bit for bit", "LightGBM did not reproduce the uncapped pair of Table~1 of the main text bit for bit"),
    ("raw against the canonical $\\nSraw$", "raw against that pair's $\\nSraw$"),
    ("so every twin comparison uses the canonical weighted values", "so every twin comparison uses that pair's weighted values"),
    ("level with the weighted arm's $\\nSmdsFiveplIsoPrior$", "within $\\nSmdsFiveTwinGapAbs$ of the weighted arm's $\\nSmdsFiveplIsoPrior$"),
    # audit round 10: this version has the Instacart capped twins (Table S27)
    ("no unweighted capped arm was trained on Instacart (``--'').", "the capped unweighted twins are in Table~\\ref{tab:twins_instacart} (``--'' here)."),
    # audit round 10: an AUC below 0.5 is a failed fit, not "nothing learned" (a constant score gives 0.5)
    # audit round 11 (D5): the ECIR main text says the supplement is not an appendix
    ("The tables of this appendix list every MULAN cell", "The tables of this section list every MULAN cell"),
    # audit round 11 (D4): the code-base count in the Table S7 caption is typed, not a macro
    ("Every number is a macro generated by", "Every result number except the code-base count in the Table~S7 caption is a macro generated by"),
    ("learns nothing within a row (AUC $\\nIMANauc$, raw $\\nIMANraw$ at the popularity level,", "fails to learn within a label (AUC $\\nIMANauc$, below the $0.5$ of a constant score; raw $\\nIMANraw$, at the popularity level,"),
):
    assert s.count(_old) == 1, _old
    s = s.replace(_old, _new)
EXTRA = (HERE / "supplement_extra.tex").read_text(encoding="utf-8")
s = s.replace(marker, "\n" + EXTRA + PROOFS + marker)
for tok in ("Goto", "Shiga", "souldrive7", "0009-0004", "Anthropic"):
    assert tok not in s, f"identifying token left: {tok}"
DST.write_text(s, encoding="utf-8", newline="\n")
print("wrote", DST)
