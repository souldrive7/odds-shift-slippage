"""Supplement figure -- the cap sweep against the same-cap twin, drawn from results JSON only.

One panel per matched setting (Santander LightGBM, Santander XGBoost, Instacart LightGBM). x: the
leaf-step cap c on a log scale; y: MAP@7 on the test-split protocol. Three levels per cap, all of them
already tabulated in the supplement's cap-sweep and T4 tables:

  twin raw          the unweighted twin trained at the same cap (the reference the decision uses)
  weighted raw      the trained weighted ranker
  after -ln w_j     the same ranker with the textbook inverse applied

The reading: the inverse moves the weighted ranker towards its twin at the largest cap only; at the
tighter caps it lowers the score, because subtracting the full ln w_j overshoots a shift the step budget
never let the learner realize. Caps where the inverse raised MAP@7 are marked.

No number here is new: every value is read from twin_realized_shift.json (the pre-registered T4 points),
which the supplement already prints as Table~\\ref{tab:twin_shift}.

Output: figures/fig_capsweep_supp_ecir.pdf (+ .png), the full LNCS text width.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
RES = HERE.parents[1] / "artifacts" / "results" / "canonical"
ORANGE, BLUE, GRAY = "#D55E00", "#0072B2", "#7F7F7F"
FS = dict(base=7.8, note=7.0, legend=7.2)

PANELS = [  # dataset key -> panel title, colour of the weighted arm
    ("santander", "Santander, LightGBM", ORANGE),
    ("santander_xgb", "Santander, XGBoost", BLUE),
    ("instacart", "Instacart, LightGBM", ORANGE),
]

points = [p for p in json.load(open(RES / "twin_realized_shift.json", encoding="utf-8"))["points"]
          if p["cap"] is not None]

plt.rcParams.update({"pdf.fonttype": 42, "font.size": FS["base"], "axes.titlesize": FS["base"],
                     "axes.labelsize": FS["base"], "xtick.labelsize": FS["note"],
                     "ytick.labelsize": FS["note"]})
fig, axes = plt.subplots(1, 3, figsize=(4.82, 1.95))
helped = []

for ax, (key, title, colour) in zip(axes, PANELS):
    rows = sorted((p for p in points if p["dataset"] == key), key=lambda p: p["cap"])
    # the caps are categories, not a scale: evenly spaced, so three and five of them read alike
    xs = range(len(rows))
    twin = [p["twin_raw_map7_te"] for p in rows]
    weighted = [p["weighted_raw_map7_te"] for p in rows]
    inverse = [p["inversion_map7_te"] for p in rows]

    ax.plot(xs, twin, ls="--", marker="s", ms=3.4, mfc="none", color=GRAY, lw=0.9, zorder=2)
    ax.plot(xs, weighted, ls="-", marker="o", ms=3.4, color=colour, lw=1.0, zorder=3)
    ax.plot(xs, inverse, ls=":", marker="^", ms=3.6, mfc="none", color=colour, lw=1.0, zorder=3)

    for x, p, w, v in zip(xs, rows, weighted, inverse):
        if v > w:  # the settings where subtracting ln w_j paid
            helped.append(f"{title} c={p['cap']:g}")
            ax.annotate("$+$", (x, v), textcoords="offset points", xytext=(5, -1),
                        fontsize=FS["note"], color=colour, ha="left", va="center")

    ax.set_xticks(list(xs))
    ax.set_xticklabels([f"{p['cap']:g}" for p in rows])
    ax.set_xlim(-0.35, len(rows) - 0.65)
    ax.set_title(title, pad=3, fontsize=FS["note"])
    ax.grid(axis="y", color="#DDDDDD", lw=0.6, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(length=2, pad=1.5)

axes[0].set_ylabel("MAP@7", labelpad=2)
axes[1].set_xlabel("leaf-step cap $c$", labelpad=2)
handles = [
    plt.Line2D([], [], ls="--", marker="s", ms=3.4, mfc="none", color=GRAY, label="same-cap twin, raw"),
    plt.Line2D([], [], ls="-", marker="o", ms=3.4, color=GRAY, label="weighted, raw"),
    plt.Line2D([], [], ls=":", marker="^", ms=3.6, mfc="none", color=GRAY, label=r"weighted, after $-\ln w_j$"),
]
axes[1].legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.36), ncol=3,
               fontsize=FS["legend"], frameon=False, handletextpad=0.4, columnspacing=1.0)
fig.subplots_adjust(left=0.10, right=0.995, top=0.88, bottom=0.30, wspace=0.34)
out = HERE / "figures" / "fig_capsweep_supp_ecir.pdf"
fig.savefig(out, bbox_inches="tight")
fig.savefig(out.with_suffix(".png"), dpi=200, bbox_inches="tight")
print("wrote", out)
print("  the inverse raised MAP@7 at:", "; ".join(helped) or "no cap")
print("  points per panel:", ", ".join(f"{k}={sum(1 for p in points if p['dataset'] == k)}"
                                       for k, _, _ in PANELS))
