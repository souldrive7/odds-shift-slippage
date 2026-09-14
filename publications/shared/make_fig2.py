"""Fig. 2 -- per-label mechanism on Santander: the intended shift ln w_j, the shift the weighted
model actually realized (label-free prevalence-matching shift b_j, capped at the search bound),
and the share of test cells at exactly 1.0 per label. Drawn from results JSON only.

Reads santander_ladder.json: S_lgbm_spw.prior_match_shift_label_free.{shift_b, ln_w} and
S_lgbm_spw.saturation.frac_exact_1_per_label.

--ecir: fig2_shift_vs_lnw_ecir.pdf for Figure S1 of the ECIR supplement, drawn at its printed size
(.85 of the acmart two-column text width, no tight bbox) with 7.5 pt text, Type 42 fonts, and the main
paper's colours: orange is the weighted model, so the realized shifts stay orange and the labels whose
shift is not identifiable are open grey triangles (blue is the unweighted model there). Without the flag the
arXiv figure is drawn exactly as before.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RES = next(
    c
    for c in (
        ROOT / "artifacts" / "results" / "canonical",
        ROOT / "results",
    )
    if (c / "santander_ladder.json").exists()
)
ORANGE, BLUE, GRAY = "#D55E00", "#0072B2", "#7F7F7F"
INK = "#333333"
ECIR = "--ecir" in sys.argv
CAP = 39.9  # bisection bound of the prior-matching shift (hi=40)

lad = json.load(open(RES / "santander_ladder.json", encoding="utf-8"))
S = lad["S_lgbm_spw"]
ln_w = np.array(S["prior_match_shift_label_free"]["ln_w"])
b = np.array(S["prior_match_shift_label_free"]["shift_b"])
sat = np.array(S["saturation"].get("frac_exact_1_per_label", [np.nan] * len(ln_w)))
# b_j is identifiable only where NO cell saturates. A clipped cell contributes a constant whatever
# b is, so the bisection settles near its bound and reports the clipping constant, not the learner;
# filtering on |b| >= CAP alone left four Santander labels plotted at 35-39 nat as if the learner
# had realized 5-6x its intended shift. Same rule as make_tables.py emit_shift_ratio.
capped = (np.abs(b) >= CAP) | (sat > 0)

plt.rcParams.update(
    {"font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6}
)
if ECIR:
    plt.rcParams.update({"font.size": 7.5, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "axes.labelsize": 7.5})
    plt.rcParams["pdf.fonttype"] = 42  # Type 42 (TrueType) instead of Type 3 in the submitted figures
    TEXT_W_IN = 506.295 / 72.27  # acmart sigconf text width in inches (supplement.log)
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(0.85 * TEXT_W_IN, 2.6), gridspec_kw={"width_ratios": [1.1, 1.0]}, layout="constrained"
    )
else:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.7), gridspec_kw={"width_ratios": [1.1, 1.0]})
# ECIR: blue is the unweighted model in the main paper, so the non-identifiable labels are open grey triangles
CAP_KW = dict(marker="^", facecolor="white", edgecolor="#555555", linewidths=1.0) if ECIR else dict(marker="^", color=BLUE)

# ---- left: realized shift vs intended shift
lim = float(max(ln_w.max(), 1.0)) + 1.0
ax1.plot([0, lim], [0, lim], color=(INK if ECIR else GRAY), lw=0.8, ls="--", label="$b_j=\\ln w_j$ (Prop. 1)")
ok = ~capped
ax1.scatter(ln_w[ok], b[ok], s=22, color=ORANGE, zorder=3, label="realized shift $b_j$")
if capped.any():
    ax1.scatter(
        ln_w[capped],
        np.full(capped.sum(), CAP + 0.1),
        s=30,
        **CAP_KW,
        zorder=3,
        label=(
            f"not identifiable, {int(capped.sum())} labels\n(saturated cell or search bound)"
            if ECIR
            else f"not identifiable (saturated cell or search bound), {int(capped.sum())} labels"
        ),
    )
ax1.set_xlabel("intended shift $\\ln w_j$ (nat)")
ax1.set_ylabel("prevalence-matching shift $b_j$ (nat)")
ax1.set_xlim(0, lim)
ax1.set_ylim(0, max(CAP + 2.0, lim))
if ECIR:  # below the row of triangles at the bound, above the dashed line
    ax1.legend(fontsize=7.5, frameon=False, loc="upper left", bbox_to_anchor=(0.0, 0.9), handletextpad=0.4, borderaxespad=0.2)
else:
    ax1.legend(fontsize=6.5, frameon=False, loc="upper left")
ax1.set_title("A. Realized vs. intended shift per label", fontsize=8, loc="left")

# ---- right: saturation share vs ln w
order = np.argsort(ln_w)
ax2.scatter(ln_w[ok], 100 * sat[ok], s=22, color=ORANGE, zorder=3)
if capped.any():
    ax2.scatter(ln_w[capped], 100 * sat[capped], s=30, **CAP_KW, zorder=3)
ax2.set_xlabel("intended shift $\\ln w_j$ (nat)")
ax2.set_ylabel("test cells at exactly 1.0 (%)")
ax2.set_xlim(0, lim)
ax2.set_title("B. Saturation per label", fontsize=8, loc="left")

if ECIR:  # no tight bbox: the page is exactly the printed size, so the text prints at its nominal size
    out = HERE / "figures" / "fig2_shift_vs_lnw_ecir.pdf"
    fig.savefig(out)
    fig.savefig(out.with_suffix(".png"), dpi=200)
else:
    fig.tight_layout()
    out = HERE / "figures" / "fig2_shift_vs_lnw.pdf"
    fig.savefig(out, bbox_inches="tight")
    fig.savefig(out.with_suffix(".png"), dpi=200, bbox_inches="tight")
print("wrote", out, "| capped labels:", int(capped.sum()), "| order of ln w:", order.tolist())
