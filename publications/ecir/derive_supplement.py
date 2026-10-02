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
# the class writes its own name into the document metadata; another venue's name does not belong in a
# double-anonymous submission, and acmart sets it after the preamble, so override it at \begin{document}
s = s.replace(
    "\\begin{document}",
    "\\AtBeginDocument{\\hypersetup{pdfcreator={LaTeX},pdfproducer={pdfTeX}}}\n\\begin{document}",
    1,
)
# acmart writes the creator from \maketitle, after that hook; set it once more where it sticks
assert s.count("\\maketitle\n") == 1, "maketitle not found"
s = s.replace("\\maketitle\n", "\\maketitle\n\\hypersetup{pdfcreator={LaTeX}}\n", 1)
s = s.replace("% arXiv preprint (non-anonymous). Primary category: cs.IR (cross-list cs.LG)",
              "% ECIR 2027 supplementary material (anonymous), derived from ../arxiv/supplement.tex by derive_supplement.py")

PROOFS = r"""
\clearpage
\section{Proofs}
\label{app:proofs}
\paragraph{Notation.} Here, as in Sections~S1--S7, N and $f^{N}$ denote the unweighted model at the weighted arm's cap and trees, the main text's same-cap reference R and $f^{R}$ (deviation C124); the twins are named as in the glossary of Section~S8.
\paragraph{Proposition~1 (population shift).} The weighted loss is the unweighted loss under the tilted distribution whose posterior odds are $w_j$ times the original; the flip condition is the difference of the shifted logits.

\paragraph{Proposition~1 (a), (b) (common weight; what-if).} (a) With $w_j\equiv w$ Proposition~1 adds the same constant $\ln w$ to every logit of a row, a shared strictly increasing map, so no within-row pair of the population minimizer is reversed (Proposition~2(i)). (b) By Proposition~1 the pair $(j,k)$ with $p_{ij}>p_{ik}$ is reversed iff $\operatorname{logit}p_{ij}-\operatorname{logit}p_{ik}<\ln w_k-\ln w_j$; both sides are functions of the unweighted logits and the intended weights alone, so the set of flipped pairs, and with it the top-$K$ set and loss of the ideal weighted model, is determined before any weighted model is trained.

\paragraph{Theorem~1 (when the textbook inverse restores the ranking).} Write $D_j(x)=f^{W}_j(x)-f^{N}_j(x)$ and $\delta_j(x)=D_j(x)-\ln w_j$, so the corrected score of label $j$ at $x$ is $f^{W}_j(x)-\ln w_j=f^{N}_j(x)+\delta_j(x)$. (a) If $\delta_j(x)=\delta(x)$ for every $j$, the corrected scores of the row are the unweighted scores plus a row constant, which leaves their within-row order unchanged; $\delta\equiv0$ is the special case. (b) The cap clips each leaf value to $[-c,c]$ before the learning rate, so a round moves a score by at most $\eta c$: after $T$ rounds $|f^{N}_j(x)-\kappa_j|\le T\eta c$ and $|f^{W}_j(x)-\kappa_j-a_j|\le T\eta c$, where $a_j$ is the weighted arm's start offset, hence $|D_j(x)-a_j|\le 2T\eta c$. With a shared start ($a_j\equiv0$) this gives $|D_j(x)|\le 2T\eta c$; with the weighted arm started at its own weighted prior ($a_j=\ln w_j$) it gives $|\delta_j(x)|\le 2T\eta c$ instead, so the cap bounds the residual rather than excluding it. Pointwise equality $D_j(x)=\ln w_j$ therefore needs $|\ln w_j|\le 2T\eta c$, and a row-constant residual gives $\ln w_j-\ln w_k=D_j(x)-D_k(x)\in[-4T\eta c,4T\eta c]$ for every pair; the magnitude of the residual stays free, which is why a common weight (Proposition~1(a)) escapes the bound. (c) Let the weighted arm start at $\kappa_j=\operatorname{logit}\hat\pi_j$ with $w_j=(1-\hat\pi_j)/\hat\pi_j=n_{-,j}/n_{+,j}$, so $\kappa_j=-\ln w_j$. By the step count of (b), $f^{W}_j(x)$ lies within $T\eta c$ of $-\ln w_j$ in every row, so the corrected score $f^{W}_j(x)-\ln w_j$ lies in $[-2\ln w_j-T\eta c,\,-2\ln w_j+T\eta c]$; if $\ln w_k-\ln w_j>T\eta c$, the lower end for $j$ exceeds the upper end for $k$, in every row. For a weight $w_j=r_j^{e}$ with $r_j=n_{-,j}/n_{+,j}$ and $e\ge0$ (the milder weight has $e=1/2$) the start is still $-\ln r_j$, so the corrected score $f^{W}_j(x)-e\ln r_j$ lies within $T\eta c$ of $-(1+e)\ln r_j$, and $j$ stands above $k$ in every row whenever $(1+e)(\ln r_k-\ln r_j)>2T\eta c$; $e=1$ is the case above, and $e=0$ (no weight, nothing subtracted) orders the unweighted scores by prevalence once $\ln r_k-\ln r_j>2T\eta c$; in general the prevalence order is fixed for every pair with $\ln r_k-\ln r_j>2T\eta c/(1+e)$. The same step count bounds the prevalence-matching shift $b_j$ of Section~S1, the constant $b$ at which the mean over rows of $\sigma(f^{W}_j(x_i)-b)$ equals $\hat\pi_j$: the mean is decreasing in $b$, at $b=T\eta c$ every argument is at most $\operatorname{logit}\hat\pi_j$, so the mean is at most $\hat\pi_j$, and at $b=-T\eta c$ it is at least $\hat\pi_j$, so $|b_j|\le T\eta c$.

\paragraph{Proposition~2 (limits of separable maps).} Let $g_1,\dots,g_L$ be non-decreasing maps on a common interval $I$. (i) If $g_1=\dots=g_L$, the separable calibrator never creates a strict inversion: $s_{ij}>s_{ik}$ implies $\tilde s_{ij}\ge\tilde s_{ik}$, with equality only when both scores fall in the same plateau of the shared map; this is monotonicity. If the maps are continuous and $g_j(a)<g_k(a)$ for some interior $a\in I$, continuity of $g_j$ gives $b>a$ in $I$ with $g_j(b)<g_k(a)$, and the row with $s_{ij}=b>a=s_{ik}$ has $\tilde s_{ij}<\tilde s_{ik}$; if $a$ is the right endpoint, continuity of $g_k$ gives $b<a$ with $g_k(b)>g_j(a)$ and the row $s_{ik}=b<a=s_{ij}$. (ii) The output of a cell depends only on its label and its stored value: every cell of label $j$ stored at $v$ receives $g_j(v)$, so two such cells stay tied within the label whatever their rows, and across labels the cells stored at $1.0$ are ordered by the constants $g_1(1),\dots,g_L(1)$, the same comparison in every row. In the population limit the isotonic map of label $j$ returns $\Pr(y_{ij}=1\mid s_{ij})$ where that is non-decreasing in $s_{ij}$, which equals $p_{ij}$ when $p_{ij}$ is a function of $s_{ij}$.

\paragraph{Dead-label takeover (stated in Section~S8).} Isotonic outputs are averages of calibration labels over blocks, so every output of $g_j$ is at most the largest block mean $\bar q$. If $s_{id}>\bar q$, label $d$ scores above every calibrated label of row $i$; the argument uses neither $y_{id}$ nor the other scores of the row, and $m$ such labels fill $\min(m,K)$ of the top-$K$ slots. With the prior fallback the score of $d$ is its training prevalence, which no longer depends on the raw score; with exclusion $d$ never enters the list.

\paragraph{Leaf optimum of a single tree (Section~S4).} $-wn_+\ln\rho-n_-\ln(1-\rho)$ is minimized at $\rho=wn_+/(wn_++n_-)$, and $1-\rho=n_-/(wn_++n_-)\le n_-/(wn_+)$: a leaf with $n_+\ge1$ predicts within $\varepsilon$ of one once $w\ge n_-/(\varepsilon n_+)$. For boosting this is not the mechanism: a weighted positive with prediction $p$ contributes gradient $-w(1-p)$ and hessian $wp(1-p)$, so in a leaf whose positives dominate the Newton step $\sum w(1-p)/\sum wp(1-p)$ is close to $1/p$ for small $p$, whatever the weight, and a few rounds can move a margin by orders of magnitude unless \texttt{max\_delta\_step} clips each step (a heuristic; the stored margins are in Section~S8).

\paragraph{Decomposition of slippage (Definition~1).} Write the two arms' logits as $f^{W}_{ij}=\kappa_j+a_j+\sum_{t\le T}\eta h^{W}_t(x_i)$ and $f^{N}_{ij}=\kappa_j+\sum_{t\le T}\eta h^{N}_t(x_i)$, with the same initial constant $\kappa_j$ for the twin and the start offset $a_j$ for the weighted arm. Then $s_{ij}=(f^{N}_{ij}+\ln w_j)-f^{W}_{ij}=(\ln w_j-a_j)-\Delta_{ij}$ with $\Delta_{ij}=\sum_{t\le T}\eta\,(h^{W}_t(x_i)-h^{N}_t(x_i))$, an identity. The first term is the \emph{start term}: $\ln w_j$ from the default start, $0$ from the weighted prior; it is fixed before training. The second is the \emph{training residual}, the difference of the two tree sums, whose trees respond to the weight and to the margins they start from; each leaf value is clipped to $[-c,c]$, so $|\Delta_{ij}|\le 2T\eta c$, which is Theorem~1(b). A cell stored at $1.0$ is censored: $f^{W}_{ij}$ is not observed, so neither is $\Delta_{ij}$; the decomposition applies to the uncensored cells and every summary reports the censored share.

\paragraph{Lemma~S1 (leaf values at a start; Section~4 of the main text).} \emph{Statement.} Under the logistic loss with positive-class weight $w_j=n_{-,j}/n_{+,j}$ and no leaf penalty (as in our LightGBM and XGBoost runs), a leaf's Newton value is the Hessian-weighted mean of its rows' ratios $1/p_i$ (positives) and $-1/(1-p_i)$ (negatives), $p_i=\sigma(f_i)$; at a constant start $p_0$ every first-round value therefore lies in $[-1/(1-p_0),1/p_0]$. Let $\lambda=wn_+/n_-$ be a leaf's positive odds over the label's ($n_+$, $n_-$ the leaf's counts) and $q$ its positive rate. (a) At the default start the first-round value is $(\lambda/\hat\pi_j-1/(1-\hat\pi_j))/(1+\lambda)$ for W and $(\lambda-1)/(1+\hat\pi_j(\lambda-1))$ for N; at the weighted prior (margin $0$) it is $2(\lambda-1)/(\lambda+1)$ for W0 and $4q-2$ for N0. (b) From the default start under a cap $c$, a tree fitted after $t$ others gives every leaf with $\lambda\ge1$ the value $c$ whenever $t\eta c\le\ln w_j-\ln(2(1+c))$. \emph{Proof.} A positive of weight $w$ contributes gradient $-w(1-p)$ and Hessian $wp(1-p)$ in the margin, a negative $p$ and $p(1-p)$, so $-\sum G/\sum H=\sum_i h_i\rho_i/\sum_i h_i$ with $\rho_i=1/p_i$ for a positive and $-1/(1-p_i)$ for a negative. (a) At a constant start $p_0$ the value is $(wn_+(1-p_0)-n_-p_0)/((wn_++n_-)p_0(1-p_0))$; $p_0=\hat\pi_j$ and $w=w_j=(1-\hat\pi_j)/\hat\pi_j$ give the value for W, $w=1$ with $n_+/n_-=\lambda\hat\pi_j/(1-\hat\pi_j)$ the value for N, and $p_0=1/2$ the values for W0 and, with $w=1$, $2(n_+-n_-)/(n_++n_-)=4q-2$ for N0. (b) After $t$ trees every default-start margin is at most $\operatorname{logit}\hat\pi_j+t\eta c$ (the step count of Theorem~1(b)), so every $p_i\le\bar p$ with $\bar p\le e^{t\eta c}/w_j$. Then $w\sum_+(1-p_i)-\sum_-p_i\ge wn_+(1-\bar p)-n_-\bar p$ and $\sum H\le\bar p\,(wn_++n_-)$, so the value is at least $c$ whenever $\lambda(1-\bar p(1+c))\ge\bar p(1+c)$; if $\bar p(1+c)\le1/2$, that is if $t\eta c\le\ln w_j-\ln(2(1+c))$, this holds for every $\lambda\ge1$, and the cap sets the leaf to $c$. With an L2 leaf penalty the values shrink. \emph{Reading.} From the default start every leaf that holds positives at the label's rate or above is clipped to $+c$ while (b) holds, so those trees move a constant rather than order rows within the label; a leaf without positives takes about $-1$. From the weighted prior W0's first leaves take $2(\lambda-1)/(\lambda+1)$, graded in $\lambda$, while the default-start twin N's take $(\lambda-1)/(1+\hat\pi_j(\lambda-1))$: the two arms' trees differ generically, not necessarily, so $\Delta_{ij}=0$ is not implied by a shared start. At the selected Santander cell ($c=2$, 60 trees) (b) holds in every tree for the rarer half of the labels, where the default-start arm's within-label AUC deficit sits (rarest tercile, Table~S-N): consistent with the lemma, not a test of it.

\paragraph{Pre-screen (corollary of Theorem~1(b)).} From start $a_j$ the realized shift $f^{W}_{ij}-f^{N}_{ij}=a_j+\Delta_{ij}$ lies in $[a_j-2T\eta c,\,a_j+2T\eta c]$, so the promise $\ln w_j$ can be reached only if $\ln w_j-a_j\le 2T\eta c$. The set $I(T,\eta,c,a)=\{j:\ln w_j-a_j>2T\eta c\}$ is therefore known before any training; from the default start it is $\{j:\ln w_j>2T\eta c\}$, and it is empty for every label only if $T\eta c\ge\max_j\ln w_j/2$. From the weighted prior $a_j=\ln w_j$ and $I=\emptyset$ for every budget: the start delivers the promise before the first tree, and the training residual is then the whole of slippage. The pre-screen says whether a shift can be delivered; it says nothing about whether delivering it helps the list, which is the audit's question.

\paragraph{The control ladder.} Three references answer three questions. Against the same-configuration twin (N at the weighted arm's cap and budget, from the default start) slippage is measured as defined, and Definition~1 splits it into the start term $\ln w_j-a_j$ and the training residual $\Delta_{ij}$. The same-start twin N0 is unweighted and starts where W0 starts, at the weighted prior; it gives both arms the same start, so the difference of their logits is a difference of tree sums alone, $f^{W0}_{ij}-f^{N0}_{ij}=\sum_{t\le T}\eta\,(h^{W0}_t(x_i)-h^{N0}_t(x_i))$, with no start offset. It does not remove the start term of Definition~1, which is defined against the default-start twin and is $0$ for W0 already; it removes the start as a difference between the two compared arms, so a verdict read at N0 compares the weight's effect through the trees from a shared start, at the compared cell, under the audit's utilities and margins. Against the own-tuned twin the keep question is decided. The ladder does not identify an interaction of weight and start; a crossed design does (registered extension (a) in Section~S8).

\paragraph{Worked example (numbers from the main text).} Santander LightGBM at $T=60$, $\eta=0.05$, $c=2$: $2T\eta c=12$ nat. The rarest label's promise is $\ln w_j=\nlnwMax$ nat, so from the default start $\nlnwMax-0>12$ and the label is in $I$: its promise cannot be delivered whatever the trees do, and at most $12/\nlnwMax$ of it can be realized. From the weighted prior $a_j=\nlnwMax$, the start term is $0$ and the label leaves $I$. To empty $I$ from the default start the budget would have to satisfy $T\eta c\ge\nlnwMax/2$ nat, before any question of utility is asked.

"""
_old = r"A cap only binds where $T\eta c<\ln w_j$;"
assert s.count(_old) == 1, "S7's one-arm threshold sentence not found"
s = s.replace(_old, r"For this one-arm estimator a cap only binds where $T\eta c<\ln w_j$ (two arms can move $2T\eta c$ apart, Theorem~1(b));")
marker = "\\bibliographystyle{ACM-Reference-Format}"
assert s.count(marker) == 1
# ECIR revision: the additional results (other metrics, the repeat-purchase baseline, the raw-margin arm,
# the wide tau grid, the XGBoost pair, the Instacart twins) live in supplement_extra.tex and are inlined
# here, so that verify_numbers.py and the anonymity checks see them in supplement.tex.
# ECIR wording: the tie residue is irrecoverable from the STORED probabilities (the raw-margin arm of S8 shows the
# margin keeps the order); the arXiv source keeps its wording until v2.
s = s.replace("The collapse of the weighted Instacart model is therefore mostly a tie-breaking artefact of Lemma~1: no separable map can undo it, a per-label monotone map recovers what remains ordered, and a cap prevents it at training time.",
              "The tie order therefore sets the depth of the weighted Instacart model's collapse, but it does not cause it: in a retrain that stores margins, which separate \\nIStiedResolvedMarginPct\\% of those ties, ranking by margin leaves the weighted model at $\\nISmarginRawMargin$ (Section~S8). No separable map of the stored probabilities orders the tied cells within a label, a per-label monotone map recovers what remains ordered, and a cap prevents the ties at training time.")
s = s.replace("and (Section~S7) the cap-sweep tables, tie attribution, all-product Instacart MLP, deployment protocol and train-row draws that the main text summarizes.",
              "(Section~S7) the cap-sweep tables, tie attribution, all-product Instacart MLP, deployment protocol and train-row draws that the main text summarizes, (Section~S8) the repair ladder of the released pairs (Table~S-L), the four-metric, repeat-purchase, raw-margin, wide-grid, XGBoost, Instacart-twin, MLP-seed, longer-training and Corel16k tables, the pre-registered checks and the register of analysis plans (Table~S-P), and (Section~S9) the proofs. The ``ceiling'' rows of these tables are the in-sample per-label isotonic reference of the main text, a reference rather than a bound.")
s = s.replace("the test-split rungs of Table~1 of the main text", "the test-split rungs of Table~\\ref{tab:ladder_ecir}")
_old = "Retraining both LightGBM pairs on \\nseedN{} independent 90\\% draws of the training rows"
assert s.count(_old) == 1
s = s.replace(_old, "Retraining both LightGBM pairs on \\nseedN{} separately seeded 90\\% draws of the training rows (any two have about \\nDrawPairOverlapPct\\% of the training rows in common)")  # a reviewer read "independent" as statistically independent
s = s.replace("the cap alone also lifts the unweighted model above its uncapped raw score", "capping the unweighted model, with no weight involved, also lifts it above its uncapped raw score")
s = s.replace("within $\\ndepISCeilGap$ and $\\ndepINCeilGap$ of their ceilings ($\\ndepISceil$ and $\\ndepINceil$)", "within $\\ndepISCeilGap$ and $\\ndepINCeilGap$ of their in-sample references ($\\ndepISceil$ and $\\ndepINceil$)")
s = s.replace("The cap $0.7$ lowers the ceiling and the AUC below the uncapped model.", "The cap $0.7$ lowers the in-sample reference and the AUC below the uncapped model.")
s = s.replace("against a ceiling of $\\nseedSceil$", "against an in-sample reference of $\\nseedSceil$")
s = s.replace("within $\\nXSplIsoPriorCeilGapUp$ of the ceiling $\\nXSceil$", "within $\\nXSplIsoPriorCeilGapUp$ of the in-sample reference $\\nXSceil$")
s = s.replace("at \\nIMAnLabels{} labels the weight is what makes the model learn", "at \\nIMAnLabels{} labels the weight is, in this pair, what makes the model learn")
s = s.replace("at $c=0.7$ both the ceiling ($\\nSmdsaceil$)", "at $c=0.7$ both the in-sample reference ($\\nSmdsaceil$)")
s = s.replace("within $\\nSplIsoPriorCeilGap$ of the ceiling $\\nSceil$", "within $\\nSplIsoPriorCeilGap$ of the in-sample reference $\\nSceil$")
s = s.replace("\\documentclass[sigconf,nonacm]{acmart}", "\\documentclass[sigconf,nonacm]{acmart}\n\\pdfinfoomitdate=1 \\pdftrailerid{} \\pdfsuppressptexinfo=-1\n\\raggedbottom", 1)  # the two-column class stretches columns to the foot; ragged columns instead of blank blocks
s = s.replace("are omitted from Figure~3 of the main text", "are not read against it; Figure~\\ref{fig:capsweep} reads each capped arm that has a twin ($c\\in\\{\\nIcapTwinCaps\\}$) against that twin")  # the ECIR main text has no schematic figure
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
    ("Odds-Shift Slippage in One-vs-Rest Rankers: Diagnosing and Repairing Reweighting-Induced Top-$K$ Errors", "Does a Class Weight Pay? A Matched-Twin Audit of Weighted Configurations in Boosted One-vs-Rest Top-$K$ Ranking"),  # the ECIR submission title (TT-04 = main.tex \title; until 2026-09-27 this line still carried the Track W title of 2026-09-25, the panel's one CONTRADICTION)
    # machines named consistently (re-audit 2026-09-17, deviation C30): the Santander twins were trained on the workstation
    # that also trained the weighted arms at c = 0.3, 1 and 5; the uncapped pair and the arms at c = 0.7 and 2 came from the other
    ("The twins were trained after the other arms, on a second machine with the same data, script, configuration and LightGBM version;",
     "The twins were trained after the other arms with the same data, script, configuration and LightGBM version, on workstation B, which also trained the weighted arms at $c\\in\\{0.3,1,5\\}$ (workstation A trained the uncapped pair and the arms at $c\\in\\{0.7,2\\}$);"),
    ("LightGBM did not reproduce the canonical uncapped pair bit for bit", "LightGBM did not reproduce the uncapped pair of Table~\\ref{tab:ladder_ecir} bit for bit"),
    ("raw against the canonical $\\nSraw$", "raw against that pair's $\\nSraw$"),
    ("so every twin comparison uses the canonical weighted values", "so every twin comparison uses that pair's weighted values"),
    ("level with the weighted arm's $\\nSmdsFiveplIsoPrior$", "within $\\nSmdsFiveTwinGapAbs$ of the weighted arm's $\\nSmdsFiveplIsoPrior$"),
    # audit round 10: this version has the Instacart capped twins (Table S27)
    ("no unweighted capped arm was trained on Instacart (``--'').", "the capped unweighted twins are in Table~\\ref{tab:twins_instacart} (``--'' here)."),
    # audit round 10: an AUC below 0.5 is a failed fit, not "nothing learned" (a constant score gives 0.5)
    # audit round 11 (D5): the ECIR main text says the supplement is not an appendix
    ("The tables of this appendix list every MULAN cell", "The tables of this section list every MULAN cell"),
    # ECIR (MULAN audit 2026-09-16): the learner configurations and the split rule were code-only
    ("and saturated share (\\%, $q\\ge1-10^{-9}$).",
     "and saturated share (\\%, $q\\ge1-10^{-9}$). The learners are LightGBM in a default configuration (200 trees, learning rate $0.05$, 31 leaves, at least 20 samples per leaf) and a regularized one (100 trees, 15 leaves, at least 50 samples, $\\ell_2$ penalty $1$), XGBoost (200 trees, learning rate $0.05$, depth 5, histogram splits), $\\ell_2$-regularized logistic regression ($C=1$) on standardized features with the weight carried by the positives, and a shared-trunk MLP (two hidden layers of width 64, Adam at $10^{-3}$, 200 epochs) with per-label \\texttt{pos\\_weight}; a label with a single class in training takes the training mean. The calibration split is 30\\% of the training file with a floor of 50 rows, drawn once per dataset (seed 42) and shared by all cells of that dataset, and the cross-validated rule of Section~S2 breaks ties towards the per-label map, then the shared map, then no calibration."),
    # audit round 11 (D4): the code-base count in the Table S7 caption is typed, not a macro
    ("Every number is a macro generated by", "Every result number except the code-base count in the Table~S7 caption is a macro generated by"),
    ("learns nothing within a row (AUC $\\nIMANauc$, raw $\\nIMANraw$ at the popularity level,", "fails to learn within a label (AUC $\\nIMANauc$, below the $0.5$ of a constant score; raw $\\nIMANraw$, at the popularity level,"),
    # ECIR body rewrite (2026-09-16): the main text renumbered its results (Theorem 1, Propositions 2-3; Lemma 1 is a heuristic)
    ("summarizes the implementation survey behind Remark~2 of the main text", "summarizes the implementation survey behind the dead-label reading of the main text"),
    ("checks that the single-tree implementation matches Lemma~1 of the main text", "checks that the single-tree implementation matches the leaf optimum of Section~S9"),
    ("\\caption{Implementation check of Lemma~1 of the main text with single decision trees", "\\caption{Implementation check of the single-tree leaf optimum (Section~S9) with single decision trees"),
    ("; the text of Section~4 of the main text quotes the $D=3$, $e=1$ rows.", "; the ECIR main text does not quote it."),
    ("the step budget $T\\eta c$ of Proposition~2;", "the step budget $T\\eta c$ of Theorem~1;"),
    ("which Proposition~2 bounds below by", "which Theorem~1(c) bounds below by"),
    ("(Section~3 of the main text)", "(the cap-sweep paragraph of the main text)"),
    ("outscores its uncapped unweighted twin at the two largest caps", "outscores the uncapped unweighted model at the two largest caps"),
    ("--- the takeover of Remark~2 at scale:", "--- the dead-label takeover at scale:"),
    ("This pair also meets the two conditions of Corollary~2 and the analytic inversion pays there too ($\\nIMASraw$ to $\\nIMASelkan$).", "The analytic inversion lifts this weighted model too ($\\nIMASraw$ to $\\nIMASelkan$), against an unweighted arm that failed to learn."),
):
    assert s.count(_old) == 1, _old
    s = s.replace(_old, _new)
# the rehearsal review of 2026-09-18: three readings the results do not carry
# the rows themselves live in generated body files; rename them in ECIR copies and input those
FIGS = HERE.parent / "shared" / "figures"
for _body in ("tab_ladder_body", "tab_ladder_earlier_body", "tab_deploy_body", "tab_ladder_xgb_body"):
    _src = FIGS / f"{_body}.tex"
    if not _src.exists():
        continue
    _txt = _src.read_text(encoding="utf-8").replace("oracle per-label ceiling",
                                                    "in-sample per-label isotonic reference")
    (FIGS / f"{_body}_ecir.tex").write_text(_txt, encoding="utf-8", newline="\n")
    s = s.replace(f"\\inputbody{{figures/{_body}.tex}}", f"\\inputbody{{figures/{_body}_ecir.tex}}")

for _a, _b in (
    ("Elkan's shift holds exactly where the learner does not saturate and breaks where it does.",
     "Where the learner does not saturate the estimated shift matches the prediction; where it does, this "
     "estimator cannot identify the shift."),
    ("The decomposition and the ladder are therefore properties of the configuration, not of one draw;",
     "Over these three draws the decomposition and the ladder were stable;"),
    ("oracle per-label ceiling", "in-sample per-label isotonic reference"),
    ("oracle ceiling", "in-sample isotonic reference"),  # the same row named in prose
):
    s = s.replace(_a, _b)

# B8.0 (audit D part 2, R8): statements of the arXiv-derived part about the main text that the ECIR main text does not bear out
for _old, _new in (
    ("This section collects the results that the main text summarizes in a sentence and refers to as Supplement~S7: ",
     "This section collects the results behind the cap-sweep and tie statements of Section~4 of the main text: "),
    ("deployment protocol and train-row draws that the main text summarizes, (Section~S8)",
     "deployment protocol and train-row draws behind the diagnostics of Section~4 of the main text, (Section~S8)"),
    ("are the in-sample per-label isotonic reference of the main text, a reference rather than a bound.",
     "are an in-sample per-label isotonic reference, not a bound."),
    ("the implementation survey behind the dead-label reading of the main text", "the implementation survey behind the dead-label takeover of Sections~S7 and~S8"),
    ("every $b_j$ the main text quotes therefore comes", "every $b_j$ quoted in this supplement therefore comes"),
):
    assert s.count(_old) == 1, _old
    s = s.replace(_old, _new)
EXTRA = (HERE / "supplement_extra.tex").read_text(encoding="utf-8")
s = s.replace(marker, "\n" + EXTRA + PROOFS + marker)

# the appended sections input the same generated bodies; rename there too
for _body in ("tab_ladder_body", "tab_ladder_earlier_body", "tab_deploy_body", "tab_ladder_xgb_body"):
    s = s.replace("\\inputbody{figures/" + _body + ".tex}",
                  "\\inputbody{figures/" + _body + "_ecir.tex}")
s = s.replace("the oracle per-label fit of the unweighted model",
              "the in-sample per-label fit of the unweighted model")
# ECIR body rewrite: the ladder is Supp. Table S-L (tab:ladder_ecir); Table 1 of the main text is the start table (the questions table was dropped in draft C7);
# the dose-response section is Section 7
for tok in ("Goto", "Shiga", "souldrive7", "0009-0004", "Anthropic"):
    assert tok not in s, f"identifying token left: {tok}"
DST.write_text(s, encoding="utf-8", newline="\n")
print("wrote", DST)
