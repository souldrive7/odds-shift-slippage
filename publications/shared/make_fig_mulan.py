"""Fig. 3 -- the MULAN dose-response at a glance, drawn from mulan_dose_response.json only.

Small multiples, one panel per learner, one row per dataset (sorted by label count L). In every row:
  * filled blue circle   MAP@K of the unweighted model (w = 1), raw scores
  * filled orange circle MAP@K of the weighted model (w_j = n_-/n_+), raw scores
  * open orange circle   the weighted model after per-label isotonic regression with the prior fallback
  * grey tick            the popularity baseline of the dataset (rank every row by training prevalence)
A thin line joins w=1 to w=r, so its length is what the recommended weight costs (or buys) before any
repair. A row is shaded where the weighted model loses more than half of its unweighted MAP@K -- the
"collapse" definition of the paper (make_tables.py, `nnCollapseCells`: map_raw(w=r) < 0.5 * map_raw(w=1)),
so the shaded cells are exactly the cells the abstract counts.

K = min(7, L) per dataset (the dataset's `k` field). The datasets with L <= 7 rank everything and
select nothing; they anchor the low-dose end of the sweep and are kept for that reason.

Palette: Okabe-Ito blue/orange for the two arms (same roles as in Fig. 1), grey for the reference
baseline; identity is also carried by fill and by the legend, never by hue alone.

--ecir: fig3_mulan_collapse_ecir.pdf at the LNCS text width with 7 pt fonts and two-line panel titles;
the wide figure is not rewritten. For greyscale print the ECIR figure draws the unweighted model as a blue square
above the row and the weighted markers below it, the orange segment joins the weighted raw score to its repaired
score, the popularity legend glyph is a tick only, and the "0" tick label is kept on the first panel only.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RES = next(
    c
    for c in (
        ROOT / "artifacts" / "results" / "canonical",
        ROOT / "results",
    )
    if (c / "mulan_dose_response.json").exists()
)
BLUE, ORANGE, GRAY = "#0072B2", "#D55E00", "#7F7F7F"
INK = "#333333"
COLLAPSE_RATIO = 0.5  # same threshold as make_tables.py (nnCollapseCells)
ECIR = "--ecir" in sys.argv
FS = dict(base=7.5, tick=7.0, title=7.5, legend=7.0, xlabel=7.5) if ECIR else dict(base=8, tick=6.5, title=7, legend=6.5, xlabel=7.5)
ECIR_DY = 0.17  # vertical offset (rows) of the unweighted marker above and the weighted markers below the row
ECIR_TITLES = {
    "lgbm_default": "LightGBM\n(default)",
    "lgbm_strong": "LightGBM\n(regularized)",
    "xgb": "XGBoost\n ",
    "logreg": "Logistic\nregression",
    "mlp_posweight": "MLP\n(pos_weight)",
}

LEARNERS = [  # key in the result file, panel title (matches the paper's naming)
    ("lgbm_default", "LightGBM (default)"),
    ("lgbm_strong", "LightGBM (regularized)"),
    ("xgb", "XGBoost"),
    ("logreg", "Logistic regression"),
    ("mlp_posweight", "MLP (pos_weight)"),
]

d = json.load(open(RES / "mulan_dose_response.json", encoding="utf-8"))
datasets = sorted(d["datasets"].items(), key=lambda kv: (kv[1]["L"], kv[0]))
learners = [(k, t) for k, t in LEARNERS if k in d["learners"]]
assert learners, "no known learner in mulan_dose_response.json"

plt.rcParams.update(
    {"font.size": FS["base"], "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6}
)
if ECIR:
    plt.rcParams["pdf.fonttype"] = 42  # Type 42 (TrueType) instead of Type 3 in the submitted figures
n_rows = len(datasets)
fig, axes = plt.subplots(
    1, len(learners), figsize=(4.75, 0.8 + 0.145 * n_rows) if ECIR else (7.4, 0.6 + 0.235 * n_rows), sharey=True, sharex=True
)
axes = list(axes) if len(learners) > 1 else [axes]

ylabels = [f"{name}  ($L{{=}}{v['L']}$)" for name, v in datasets]
ys = list(range(n_rows))[::-1]  # smallest L on top
n_collapse = 0
for ax, (lk, title) in zip(axes, learners, strict=True):
    for y, (name, v) in zip(ys, datasets, strict=True):
        a = v["cells"].get(f"{lk}|w=1")
        b = v["cells"].get(f"{lk}|w=r")
        if a is None or b is None:
            ax.text(0.5, y, "n/a", fontsize=6, color=GRAY, ha="center", va="center")
            continue
        raw1, rawr, rep = a["map_raw"], b["map_raw"], b["map_per_label_iso_prior"]
        collapsed = rawr < COLLAPSE_RATIO * raw1
        n_collapse += collapsed
        if collapsed:
            ax.axhspan(y - 0.5, y + 0.5, color=ORANGE, alpha=(0.18 if ECIR else 0.10), lw=0, zorder=0)
        pop = v["popularity_map"]
        ax.plot([pop, pop], [y - 0.32, y + 0.32], color=GRAY, lw=1.0, zorder=1)
        if ECIR:  # blue square above, orange dot below: both stay visible when they coincide and differ in greyscale;
            # the orange segment joins the weighted raw score to its repaired score (unlike the grey tick glyph)
            y1, yr = y + ECIR_DY, y - ECIR_DY
            ax.plot([rawr, rep], [yr, yr], color=ORANGE, lw=0.8, zorder=2)
            ax.scatter([raw1], [y1], s=15, marker="s", color=BLUE, zorder=4, linewidths=0)
            ax.scatter([rawr], [yr], s=18, color=ORANGE, zorder=4, linewidths=0)
            ax.scatter([rep], [yr], s=22, facecolor="white", edgecolor=ORANGE, linewidths=1.0, zorder=3)
            continue
        ax.plot([raw1, rawr], [y, y], color=GRAY, lw=0.8, zorder=2)
        ax.scatter([raw1], [y], s=18, color=BLUE, zorder=4, linewidths=0)
        ax.scatter([rawr], [y], s=18, color=ORANGE, zorder=4, linewidths=0)
        ax.scatter(
            [rep], [y], s=22, facecolor="white", edgecolor=ORANGE, linewidths=1.0, zorder=3
        )
    ax.set_title(ECIR_TITLES.get(lk, title) if ECIR else title, fontsize=FS["title"], loc="left", pad=4)
    ax.set_xlim(-0.02, 1.02)
    ax.set_xticks([0, 0.5, 1.0], ["0", "0.5", "1"])
    ax.tick_params(axis="x", labelsize=FS["tick"])
    ax.grid(axis="x", color="#DDDDDD", lw=0.5, zorder=0)
    ax.set_axisbelow(True)
axes[0].set_yticks(ys, ylabels, fontsize=FS["tick"])
if ECIR:  # the datasets where the default learner collapses, in bold
    _coll = {name for name, v in datasets if all(k in v["cells"] for k in ("lgbm_default|w=1", "lgbm_default|w=r")) and v["cells"]["lgbm_default|w=r"]["map_raw"] < COLLAPSE_RATIO * v["cells"]["lgbm_default|w=1"]["map_raw"]}
    for lab, (name, _v) in zip(axes[0].get_yticklabels(), datasets, strict=True):
        if name in _coll:
            lab.set_fontweight("bold")
axes[0].set_ylim(-0.7, n_rows - 0.3)
for ax in axes:
    ax.tick_params(axis="y", length=0)
if ECIR:  # "1" of one panel and "0" of the next would read as "1 0": the "0" label only on the first panel
    for ax in axes[1:]:
        ax.xaxis.get_major_ticks()[0].label1.set_visible(False)
# ECIR: the axis label sits between the tick labels and a two-row legend of one-line entries (the earlier
# three-row legend with two-line entries overlapped the label; re-audit 2026-09-17)
fig.supxlabel("MAP@K on the standard test split,  $K=\\min(7,L)$", fontsize=FS["xlabel"], y=0.2 if ECIR else 0.135)

handles = [
    plt.Line2D([], [], ls="", marker="s" if ECIR else "o", mfc=BLUE, mec=BLUE, ms=4.5 if ECIR else 5, label="unweighted, raw" if ECIR else "unweighted ($w{=}1$), raw"),
    plt.Line2D([], [], ls="", marker="o", mfc=ORANGE, mec=ORANGE, ms=5, label="weighted, raw" if ECIR else "weighted ($w_j{=}n_-/n_+$), raw"),
    plt.Line2D(
        [], [], ls="", marker="o", mfc="white", mec=ORANGE, ms=5.5,
        label="+ per-label isotonic (prior)" if ECIR else "weighted $+$ per-label isotonic (prior fallback)",
    ),
    plt.Line2D([], [], ls="" if ECIR else "-", color=GRAY, lw=1.0, marker="|", ms=7, mew=1.0 if ECIR else None, label="popularity" if ECIR else "popularity baseline"),
    plt.matplotlib.patches.Patch(
        facecolor=ORANGE, alpha=(0.18 if ECIR else 0.10), lw=0,
        label=(f"below half of unweighted ({n_collapse} cells)" if ECIR else f"collapse: weighted raw below half of unweighted ({n_collapse} cells)"),
    ),
]
fig.legend(
    handles=handles,
    loc="lower center",
    bbox_to_anchor=(0.5, 0.0),
    ncol=3,
    fontsize=FS["legend"],
    frameon=False,
    handletextpad=0.4,
    columnspacing=1.4 if not ECIR else 0.9,
)
if ECIR:
    fig.subplots_adjust(left=0.2, right=0.99, top=0.89, bottom=0.33, wspace=0.16)
else:
    fig.subplots_adjust(left=0.13, right=0.99, top=0.92, bottom=0.24, wspace=0.14)
out = HERE / "figures" / ("fig3_mulan_collapse_ecir.pdf" if ECIR else "fig3_mulan_collapse.pdf")
fig.savefig(out, bbox_inches="tight")
fig.savefig(out.with_suffix(".png"), dpi=200, bbox_inches="tight")
print("wrote", out, f"| collapse cells shaded: {n_collapse} of {n_rows * len(learners)}")
