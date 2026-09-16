"""ECIR Fig. 2 -- when the analytic correction works, on the twin-referenced axis (T4), from results JSON only.

One point per weighted model: the capped LightGBM (Santander, Instacart) and XGBoost (Santander) arms of
twin_realized_shift.json (pre-registered T4) and the uncapped LightGBM and MLP pairs of
twin_realized_shift_uncapped.json (descriptive extension).
x: realized share of the intended shift, median over labels of median(logit p^w - logit p^0) / ln w_j over the cells
   strictly inside (0, 1) in both arms, against the unweighted twin with the same cap.
y: share of the twin's lead that the analytic inversion returns, (inversion - weighted raw) / (twin raw - weighted raw).
Open markers: the weighted arm has cells at exactly 1.0 (share at least SAT_EPS). Models that already beat their twin
have no loss to return and are listed on stdout instead of plotted. The arXiv figure (make_fig_regime.py) is untouched.

Output: figures/fig2_inversion_twin_ecir.pdf (+ .png), full LNCS text width.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
RES = HERE.parents[1] / "artifacts" / "results" / "canonical"
ORANGE, BLUE, GREEN, GRAY = "#D55E00", "#0072B2", "#009E73", "#7F7F7F"
SAT_EPS = 1e-4
FS = dict(base=7.8, note=7.2, legend=7.2)
YMIN, YMAX = -110, 110

STYLE = {  # dataset key -> (dataset label, marker, learner label, colour)
    "santander": ("Santander", "o", "LightGBM", ORANGE),
    "santander_xgb": ("Santander", "o", "XGBoost", BLUE),
    "instacart": ("Instacart", "s", "LightGBM", ORANGE),
    "santander_mlp": ("Santander", "o", "MLP", GREEN),
    "instacart_mlp": ("Instacart", "s", "MLP", GREEN),
}


def _points():
    pts = []
    for name in ("twin_realized_shift.json", "twin_realized_shift_uncapped.json"):
        for p in json.load(open(RES / name, encoding="utf-8"))["points"]:
            pts.append(p)
    return pts


points, dropped = [], []
for p in _points():
    ds, marker, learner, colour = STYLE[p["dataset"]]
    cap = "no cap" if p["cap"] is None else f"$c{{=}}{p['cap']:g}$"
    name = f"{ds} {learner} {cap}"
    if p["ratio_median"] is None or p["twin_referenced_inversion_share"] is None or p["twin_raw_map7_te"] <= p["weighted_raw_map7_te"]:
        dropped.append(name)
        continue
    points.append(dict(ds=ds, learner=learner, cap=p["cap"], marker=marker, colour=colour, name=name,
                       x=p["ratio_median"], y=100 * p["twin_referenced_inversion_share"],
                       sat=p["weighted_saturation_frac_exact_1"]))

plt.rcParams.update({"font.size": FS["base"], "axes.spines.top": False, "axes.spines.right": False,
                     "axes.linewidth": 0.6, "pdf.fonttype": 42})
fig, ax = plt.subplots(figsize=(4.8, 1.7))
xs = [p["x"] for p in points]
XMIN, XMAX = min(-0.05, min(xs) - 0.05), max(1.05, max(xs) + 0.05)
ax.axhspan(YMIN, 0, color=GRAY, alpha=0.08, lw=0)
ax.axhline(0, color=GRAY, lw=0.8)
ax.axhline(50, color=GRAY, lw=0.6, ls=(0, (2, 2)))
ax.axvline(1.0, color=GRAY, lw=0.8, ls=(0, (4, 3)))
ax.text(XMIN + 0.03, -80, "correction makes it worse", fontsize=FS["note"], ha="left", va="center", color=GRAY)

LABELLED = {  # (dataset, learner, cap) -> (dx, dy, ha, text or None for the default)
    ("Santander", "LightGBM", 5.0): (-7, 0, "right", "S: $c{=}5$ (LightGBM, XGBoost)"),
    ("Santander", "LightGBM", 2.0): (7, 0, "left", None),
    ("Santander", "LightGBM", None): (0, 9, "center", None),
    ("Instacart", "LightGBM", None): (7, 0, "left", None),
    ("Instacart", "LightGBM", 0.3): (-6, -9, "right", "I: caps"),
    ("Santander", "MLP", None): (7, 0, "left", None),
    ("Instacart", "MLP", None): (-7, 0, "right", None),
}
for p in points:
    y = min(max(p["y"], YMIN + 4), YMAX - 4)
    ax.scatter(p["x"], y, marker=p["marker"], s=40, facecolor="none" if p["sat"] >= SAT_EPS else p["colour"],
               edgecolor=p["colour"], linewidths=1.1, zorder=3)
    off = LABELLED.get((p["ds"], p["learner"], p["cap"]))
    if off is None:
        continue
    dx, dy, ha, text = off
    cap = "no cap" if p["cap"] is None else f"$c{{=}}{p['cap']:g}$"
    label = text or f"{p['ds'][0]}: {'MLP' if p['learner'] == 'MLP' else cap}"
    if y != p["y"]:  # clipped at the axis limit: the true value goes into the label
        label += f" ({p['y']:.0f}%)"
    ax.annotate(label, (p["x"], y), textcoords="offset points", xytext=(dx, dy), ha=ha, va="center",
                fontsize=FS["note"], color="#333333")

ax.set_xlim(XMIN, XMAX)
ax.set_ylim(YMIN, YMAX)
ax.set_yticks([-100, -50, 0, 50, 100])
ax.set_xlabel("realized $/$ intended shift against the same-cap twin (median over labels)")
ax.set_ylabel("twin's lead returned\nby the correction (%)")
handles = [
    plt.Line2D([], [], ls="", marker="o", mfc=ORANGE, mec=ORANGE, ms=5, label="LightGBM"),
    plt.Line2D([], [], ls="", marker="o", mfc=BLUE, mec=BLUE, ms=5, label="XGBoost"),
    plt.Line2D([], [], ls="", marker="o", mfc=GREEN, mec=GREEN, ms=5, label="MLP"),
    plt.Line2D([], [], ls="", marker="o", mfc=GRAY, mec=GRAY, ms=5, label="Santander"),
    plt.Line2D([], [], ls="", marker="s", mfc=GRAY, mec=GRAY, ms=5, label="Instacart"),
    plt.Line2D([], [], ls="", marker="o", mfc="none", mec=GRAY, ms=5, label="cells at 1.0"),
]
ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(1.01, 1.0), fontsize=FS["legend"], frameon=False,
          handletextpad=0.2, borderaxespad=0.0)
fig.tight_layout()
out = HERE / "figures" / "fig2_inversion_twin_ecir.pdf"
fig.savefig(out, bbox_inches="tight")
fig.savefig(out.with_suffix(".png"), dpi=200, bbox_inches="tight")
print("wrote", out, "| omitted (no loss to return):", ", ".join(dropped) or "none")
print("  plotted:", "; ".join(f"{p['name']} x={p['x']:.2f} y={p['y']:.0f} sat={p['sat']:.4f}" for p in points))
