"""W1-11 display mocks. EVERY VALUE IS SYNTHETIC (seeded random numbers shaped like the paper's scales).

No result file is read. Nothing here is a result; each image carries the stamp "MOCK, synthetic".
Outputs (this folder): mock_fig1_C.{png,pdf} (recommended), mock_fig1_A.png, mock_fig1_B.png, mock_fig1_D.png.
Width 4.8 in = the LNCS text width (12.2 cm); fonts 6.5-7.5 pt at print size.
Palette: the paper's own Okabe-Ito pair (twin blue #0072B2, weighted-prior start orange #D55E00) plus ink (#333333)
for the default start; W vs W0 is also carried by fill (filled vs open), so it survives greyscale print.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

OUT = Path(__file__).resolve().parent
BLUE, ORANGE, INK, GRAY, LIGHT = "#0072B2", "#D55E00", "#333333", "#8C8C8C", "#E6E6E6"
STAMP = "MOCK, synthetic values"
rng = np.random.default_rng(20260926)

plt.rcParams.update({"font.size": 7.0, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
                     "xtick.major.width": 0.5, "ytick.major.width": 0.5, "pdf.fonttype": 42})

# ---------------------------------------------------------------- synthetic per-label data (24 labels)
L = 24
lnw = np.sort(rng.uniform(4.3, 16.0, L))                      # promised shift ln w_j (nat)
T, ETA, C = 60, 0.05, 2.0
budget2 = 2 * T * ETA * C                                     # 2 T eta c = 12 nat (Theorem 1(b), shared start)
share_w = np.clip(0.95 - 0.07 * (lnw - 4.3) + rng.normal(0, 0.12, L), 0.0, 0.95)   # default start: falls with ln w
share_w[lnw > 13.5] = rng.uniform(0.0, 0.05, (lnw > 13.5).sum())
real_w = share_w * lnw                                         # realized shift (nat)
real_w = np.minimum(real_w, budget2)
share_w0 = rng.uniform(0.86, 0.97, L)                          # weighted-prior start
real_w0 = share_w0 * lnw
sat_w = np.clip(rng.gamma(1.2, 0.09, L) * (lnw > 5.5), 0, 0.9) # uncapped, share of a label's test scores at 1.0
sat_w[rng.choice(L, 2, replace=False)] = [0.75, 0.89]
sat_w0 = np.zeros(L)
# synthetic MAP@7 levels (shape only)
twin_c2, w_inv_c2, w0_inv_c2 = 0.82, 0.77, 0.81
twin_unc, w_inv_unc, w0_inv_unc = 0.81, 0.13, 0.81


def stamp(fig, x=0.995, y=0.995):
    fig.text(x, y, STAMP, ha="right", va="top", fontsize=6.5, color="#B00020", fontweight="bold")


def save(fig, stem, pdf=False):
    fig.savefig(OUT / f"{stem}.png", dpi=220, bbox_inches="tight")
    if pdf:
        fig.savefig(OUT / f"{stem}.pdf", bbox_inches="tight")
    plt.close(fig)


# ================================================================ Option C (recommended)
def fig_c():
    fig = plt.figure(figsize=(4.8, 1.55))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.35, 0.85, 1.05], wspace=0.5)
    a, b, c = (fig.add_subplot(gs[0, i]) for i in range(3))
    # (a) promise vs delivery at the selected cap; direct labels in the empty triangle above the line
    lim = 17
    a.plot([0, lim], [0, lim], color=BLUE, lw=0.9, zorder=1)
    a.text(0.4, 16.7, "line: promise kept", color=BLUE, fontsize=6.3, va="top")
    a.text(0.4, 14.6, r"$\circ$ W0: weighted prior", color=ORANGE, fontsize=6.3, va="top")
    a.text(0.4, 12.9, r"$\bullet$ W: default start", color=INK, fontsize=6.3, va="top")
    a.axhline(budget2, color=GRAY, lw=0.7, ls="--", zorder=1)
    a.text(16.9, budget2 + 0.3, r"$2T\eta c$", fontsize=6.3, color=INK, va="bottom", ha="right")
    for x, y in zip(lnw, real_w):
        a.plot([x, x], [y, x], color=INK, lw=0.45, alpha=0.55, zorder=2)
    a.scatter(lnw, real_w, s=9, color=INK, zorder=3)
    a.scatter(lnw, real_w0, s=11, facecolor="white", edgecolor=ORANGE, lw=0.8, zorder=4)
    j = int(np.argmax(lnw - real_w))
    a.annotate("drop to the line\n= slippage", xy=(lnw[j] - 0.15, (lnw[j] + real_w[j]) / 2), xytext=(3.2, 1.2),
               fontsize=6.3, color=INK, va="bottom", arrowprops=dict(arrowstyle="-", lw=0.5, color=GRAY))
    a.set_xlim(0, lim)
    a.set_ylim(-0.5, lim)
    a.set_xticks([0, 5, 10, 15])
    a.set_yticks([0, 5, 10, 15])
    a.set_xlabel(r"promised shift $\ln w_j$ (nat)", labelpad=1)
    a.set_ylabel("realized shift (nat),\nmedian over rows", labelpad=1)
    a.set_title("(a) cap $c{=}2$, 60 trees", fontsize=7, loc="left", pad=2)
    # (b) no cap: saturation
    b.scatter(lnw, 100 * sat_w, s=9, color=INK, zorder=3)
    b.scatter(lnw, 100 * sat_w0, s=11, facecolor="white", edgecolor=ORANGE, lw=0.8, zorder=4)
    b.text(0.5, 97, "W0: no score\nat 1.0", color=ORANGE, fontsize=5.9, ha="left", va="top")
    b.set_xlim(0, lim)
    b.set_ylim(-4, 100)
    b.set_xticks([0, 5, 10, 15])
    b.set_xlabel(r"promised shift $\ln w_j$", labelpad=1)
    b.set_ylabel("test scores stored\nat exactly 1.0 (%)", labelpad=1)
    b.set_title("(b) no cap", fontsize=7, loc="left", pad=2)
    # (c) ranking consequence after the textbook inverse
    rows = [("W, $c{=}2$", twin_c2, w_inv_c2, INK, True), ("W0, $c{=}2$", twin_c2, w0_inv_c2, ORANGE, False),
            ("W, no cap", twin_unc, w_inv_unc, INK, True), ("W0, no cap", twin_unc, w0_inv_unc, ORANGE, False)]
    for i, (name, tw, arm, col, filled) in enumerate(rows):
        y = -i
        c.plot([arm, tw], [y, y], color=LIGHT, lw=2.2, zorder=1, solid_capstyle="butt")
        c.scatter([tw], [y], s=14, color=BLUE, zorder=3)
        c.scatter([arm], [y], s=13, color=(col if filled else "white"), edgecolor=col, lw=0.8, zorder=4)
        c.text(0.02, y + 0.3, f"{name}: twin ahead by {tw - arm:.2f}", fontsize=6.3, color=INK, va="bottom")
    c.set_ylim(-3.5, 0.95)
    c.set_yticks([])
    c.spines["left"].set_visible(False)
    c.set_xlim(0, 0.9)
    c.set_xticks([0, 0.4, 0.8])
    c.set_xlabel("MAP@7, raw scores", labelpad=1)
    c.set_title(r"(c) after subtracting $\ln w_j$", fontsize=7, loc="left", pad=2)
    c.text(0.9, -3.45, r"$\bullet$ twin", color=BLUE, fontsize=6.3, ha="right", va="bottom")
    b.text(16.5, 55, "MOCK,\nsynthetic", color="#B00020", fontsize=6.5, fontweight="bold", ha="right")
    save(fig, "mock_fig1_C", pdf=True)


# ================================================================ Option A: two budget facets, same axes
def fig_a():
    fig, (a, b) = plt.subplots(1, 2, figsize=(4.8, 1.7), sharey=True, gridspec_kw={"wspace": 0.12})
    lim = 17
    # synthetic uncapped: some labels unmeasurable (all cells at 1.0), some moved the wrong way far off scale
    real_unc = np.clip(rng.uniform(0.1, 1.05, L) * lnw, None, None)
    wrong = rng.choice(L, 4, replace=False)
    real_unc[wrong] = -rng.uniform(20, 60, 4)
    unmeas = rng.choice(np.setdiff1d(np.arange(L), wrong), 6, replace=False)
    for ax, title, rw, rw0 in ((a, "(a) selected cap $c{=}2$, 60 trees", real_w, real_w0),
                               (b, "(b) no cap, 60 trees", real_unc, real_w0 * rng.uniform(0.95, 1.1, L))):
        ax.plot([0, lim], [0, lim], color=BLUE, lw=0.9)
        ok = np.ones(L, bool)
        if ax is b:
            ok[unmeas] = False
            ok[wrong] = False
            ax.scatter(lnw[unmeas], np.full(6, lim - 0.3), marker="^", s=12, color=INK, clip_on=False)
            ax.scatter(lnw[wrong], np.full(4, -0.3), marker="v", s=12, color=INK, clip_on=False)
            ax.text(0.3, lim - 1.8, "$\\blacktriangle$ 6 labels: every test score at 1.0, no shift readable",
                    fontsize=5.6)
            ax.text(0.3, 0.6, "$\\blacktriangledown$ 4 labels moved the wrong way (below $-20$ nat)", fontsize=5.6)
        else:
            ax.axhline(budget2, color=GRAY, lw=0.7, ls="--")
            ax.text(0.3, budget2 + 0.3, "$2T\\eta c$ (Thm 1b)", fontsize=5.9)
        for x, y, o in zip(lnw, rw, ok):
            if o:
                ax.plot([x, x], [y, x], color=INK, lw=0.45, alpha=0.5)
        ax.scatter(lnw[ok], rw[ok], s=9, color=INK, label="W: default start")
        ax.scatter(lnw, rw0, s=11, facecolor="white", edgecolor=ORANGE, lw=0.8, label="W0: weighted prior")
        ax.set_xlim(0, lim)
        ax.set_ylim(-0.6, lim)
        ax.set_title(title, fontsize=7, loc="left", pad=2)
        ax.set_xlabel("promised shift $\\ln w_j$ (nat)", labelpad=1)
    a.set_ylabel("realized shift (nat)", labelpad=1)
    a.legend(loc="upper left", fontsize=5.9, frameon=False, handletextpad=0.1, labelspacing=0.15)
    stamp(fig, y=1.06)
    save(fig, "mock_fig1_A")


# ================================================================ Option B: per-label slippage share, per configuration
def fig_b():
    configs = [("LightGBM W, $c{=}0.3$", 0.80, 0.25), ("LightGBM W, $c{=}0.7$", 0.64, 0.25),
               ("LightGBM W, $c{=}1$", 0.52, 0.25), ("LightGBM W, $c{=}2$", 0.31, 0.2), ("LightGBM W, $c{=}5$", 0.26, 0.2),
               ("LightGBM W, no cap", 0.30, 0.9), ("LightGBM W0, $c{=}2$", 0.07, 0.03), ("LightGBM W0, no cap", 0.06, 0.05)]
    fig, ax = plt.subplots(figsize=(4.8, 1.95))
    for i, (name, med, spread) in enumerate(configs):
        y = -i
        vals = med + rng.normal(0, spread / 2.5, L)
        n_sat = 6 if "no cap" in name and "W0" not in name else 0
        vals = vals[: L - n_sat]
        off = vals > 1.45
        ax.scatter(np.clip(vals, -0.2, 1.45), y + rng.uniform(-0.18, 0.18, len(vals)), s=6,
                   color=(ORANGE if "W0" in name else INK), alpha=0.9, zorder=3,
                   facecolor=("white" if "W0" in name else None))
        ax.plot([np.median(vals)] * 2, [y - 0.3, y + 0.3], color=INK, lw=1.0)
        if n_sat:
            ax.text(1.62, y, f"+{n_sat} at 1.0", fontsize=5.8, va="center")
        if off.any():
            ax.text(1.62, y - 0.02, f"{off.sum()} beyond", fontsize=5.8, va="center")
    ax.axvline(0, color=BLUE, lw=0.9)
    ax.axvline(1, color=GRAY, lw=0.6, ls=":")
    ax.set_yticks([-i for i in range(len(configs))], [c[0] for c in configs], fontsize=6.3)
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(-0.25, 1.6)
    ax.set_xlabel("slippage as a share of the promise, $1-$realized/$\\ln w_j$ (0 = promise kept, 1 = no shift)",
                  labelpad=1)
    ax.text(0.01, 0.6, "promise kept", color=BLUE, fontsize=5.9)
    stamp(fig, y=1.04)
    save(fig, "mock_fig1_B")


# ================================================================ Option D: the decomposition relabelled as a one-convention dot ladder
def fig_d():
    fig, ax = plt.subplots(figsize=(4.8, 1.75))
    rows = ["twin (no weight)", "twin $+\\ln w_j$: what the promise predicts", "weighted arm as trained",
            "weighted arm $-\\ln w_j$ (textbook inverse)", "both arms calibrated per label"]
    vals = {"W (default start)": [0.81, 0.65, 0.12, 0.13, 0.78], "W0 (weighted prior)": [0.81, 0.65, 0.66, 0.81, 0.82]}
    twin_cal = 0.82
    for gi, (grp, v) in enumerate(vals.items()):
        dy = -0.17 if gi == 0 else 0.17
        col = INK if gi == 0 else ORANGE
        for i, x in enumerate(v):
            ax.scatter([x], [-i + dy], s=14, color=(col if gi == 0 else "white"), edgecolor=col, lw=0.8, zorder=3,
                       label=grp if i == 0 else None)
            if i == 4:
                ax.scatter([twin_cal], [-i + dy], marker="|", s=40, color=BLUE, zorder=4)
    ax.annotate("", xy=(0.65, -1.3), xytext=(0.81, -1.3), arrowprops=dict(arrowstyle="->", lw=0.6, color=GRAY))
    ax.text(0.73, -1.62, "ranking cost the promise predicts", fontsize=5.8, ha="center")
    ax.annotate("", xy=(0.12, -2.3), xytext=(0.65, -2.3), arrowprops=dict(arrowstyle="->", lw=0.6, color=INK))
    ax.text(0.38, -2.62, "further cost: ranking consequence of slippage (W)", fontsize=5.8, ha="center")
    ax.set_yticks([-i for i in range(5)], rows, fontsize=6.3)
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0, 0.95)
    ax.set_xlabel("MAP@7 (Santander, no cap; one full-data run per arm)", labelpad=1)
    ax.legend(loc="lower left", fontsize=5.9, frameon=False, handletextpad=0.1, ncol=2, bbox_to_anchor=(0.0, -0.02))
    ax.text(0.93, -4.25, "| calibrated twin", color=BLUE, fontsize=5.8, ha="right")
    stamp(fig, y=1.04)
    save(fig, "mock_fig1_D")


if __name__ == "__main__":
    fig_c()
    fig_a()
    fig_b()
    fig_d()
    print("wrote mocks to", OUT)
