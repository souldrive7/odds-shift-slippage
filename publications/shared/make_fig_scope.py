"""Figure 4 (ECIR): three ways to ship the documented weight on the public benchmarks.
Eleven public multi-label benchmarks x five learners = 55 cells, documented weight w = n-/n+, uncapped single runs
(exploratory). Three rows = three ways to ship the weighted arm, each compared with the unweighted twin:
as trained; after the analytic inverse; both arms calibrated per label (the comparison the paper prescribes).
x = MAP@K of the twin minus that of the weighted arm; band = the margin of 0.005; counts printed at the right.
Reads artifacts/results/canonical/mulan_dose_response.json only; writes figures/fig4_scope_ecir.{pdf,png}.
Usage: python publications/shared/make_fig_scope.py"""
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "figures"
d = json.loads((ROOT / "artifacts/results/canonical/mulan_dose_response.json").read_text(encoding="utf-8"))
EPS = 0.005
rows = {"as trained": [], "after the analytic inverse": [], "both calibrated per label": []}
boost = []
for ds, x in d["datasets"].items():
    for L in d["learners"]:
        n, w = x["cells"].get(f"{L}|w=1"), x["cells"].get(f"{L}|w=r")
        if not n or not w:
            continue
        rows["as trained"].append(n["map_raw"] - w["map_raw"])
        rows["after the analytic inverse"].append(n["map_raw"] - w["map_elkan_inversion_known_w"])
        rows["both calibrated per label"].append(n["map_per_label_iso_prior"] - w["map_per_label_iso_prior"])
        boost.append(L in ("lgbm_default", "lgbm_strong", "xgb"))
boost = np.array(boost)
plt.rcParams.update({"font.size": 7.5, "pdf.fonttype": 42})
fig = plt.figure(figsize=(4.8, 0.92))
ax = fig.add_axes([0.29, 0.29, 0.36, 0.58])
rng = np.random.default_rng(0)
ax.axvspan(-np.sqrt(EPS), np.sqrt(EPS), ymin=0.0, ymax=0.84, color="0.85", zorder=0)  # stop below the key row
ax.axvline(0, color="0.4", lw=0.6, zorder=1)
for i, (name, v) in enumerate(rows.items()):
    v = np.array(v)
    y = np.full(len(v), -i, dtype=float) + rng.uniform(-0.28, 0.28, len(v))
    xs = np.sign(v) * np.sqrt(np.abs(v))  # square-root axis: the band and the 0.5 losses fit one line
    ax.scatter(xs[boost], y[boost], s=9, color="#D55E00", alpha=0.85, lw=0, zorder=3)
    ax.scatter(xs[~boost], y[~boost], s=9, facecolors="none", edgecolors="#0072B2", lw=0.7, zorder=3)
    t, m, wn = int((v > EPS).sum()), int((np.abs(v) <= EPS).sum()), int((v < -EPS).sum())
    ax.text(0.81, -i, f"twin {t}, within {m}, weighted {wn}", va="center", ha="left", fontsize=6.0)
    ax.text(-0.33, -i, name, va="center", ha="right", fontsize=6.8)
ax.text(0.81, 0.92, "cells ahead by > 0.005:", va="center", ha="left", fontsize=6.0, style="italic")
KY = 0.92  # a key row above the three rows, inside the same strip: no caption line is spent on it
ax.scatter([-0.62], [KY], s=9, color="#D55E00", lw=0, clip_on=False, zorder=4)
ax.text(-0.58, KY, "boosted trees", va="center", ha="left", fontsize=6.0)
ax.scatter([-0.16], [KY], s=9, facecolors="none", edgecolors="#0072B2", lw=0.7, clip_on=False, zorder=4)
ax.text(-0.13, KY, "logistic reg., MLP", va="center", ha="left", fontsize=6.0)
ticks = [-0.05, 0.0, 0.05, 0.2, 0.5]
ax.set_xticks([np.sign(t) * np.sqrt(abs(t)) for t in ticks])
ax.set_xticklabels([("0" if t == 0 else f"{t:+g}") for t in ticks], fontsize=6.2)
ax.set_xlim(-0.30, 0.78)
ax.set_ylim(-2.5, 1.0)
ax.set_yticks([])
for s in ("left", "right", "top"):
    ax.spines[s].set_visible(False)
ax.tick_params(axis="x", pad=1.5)
fig.text(0.505, 0.045, "MAP@K, twin minus weighted arm, so right = twin ahead; signed square-root axis; one run per cell",
         ha="center", va="center", fontsize=6.2)
for ext in ("pdf", "png"):
    fig.savefig(OUT / f"fig4_scope_ecir.{ext}", dpi=300, metadata={"CreationDate": None} if ext == "pdf" else {})
for name, v in rows.items():
    v = np.array(v)
    print(f"{name:28s} mean {v.mean():+.4f} median {np.median(v):+.4f} twin/within/weight = {(v>EPS).sum()}/{(np.abs(v)<=EPS).sum()}/{(v<-EPS).sum()} max {v.max():+.3f} min {v.min():+.3f}")
