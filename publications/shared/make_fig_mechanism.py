"""ECIR Fig. 2 -- the distance from the default start against the step budget, from result files only.

For each Santander label, ln w_j is the distance from the default start (logit of the training prevalence, the
start of both arms as LightGBM ships it) to the label's own weighted prior, which is where W0 starts; the dashed lines
are the budget T*eta*c that T trees of rate eta can move a score under cap c. ln w_j comes from santander_ladder.json
(the per-label weights of the released weighted arm). The outcomes of the two starts are Table 1 of the main text.

Output: figures/fig2_mechanism_ecir.pdf (+ .png), full LNCS text width.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
RES = HERE.parents[1] / "artifacts" / "results" / "canonical"
OUT = HERE / "figures"
BLUE, ORANGE, GRAY = "#0072B2", "#D55E00", "#7F7F7F"
T, ETA = 60, 0.05
CAPS = (0.3, 0.7, 1.0, 2.0, 5.0)


def main() -> None:
    lad = json.loads((RES / "santander_ladder.json").read_text(encoding="utf-8"))
    lnw = np.sort(np.array(lad["S_lgbm_spw"]["prior_match_shift_label_free"]["ln_w"], dtype=float))
    plt.rcParams.update({"font.size": 7.5, "pdf.fonttype": 42})
    fig, a = plt.subplots(figsize=(4.8, 1.05))
    bins = np.round(lnw / 0.5)
    level = np.zeros_like(lnw)
    for i in range(1, len(lnw)):
        level[i] = level[i - 1] + 1 if bins[i] == bins[i - 1] else 0
    a.scatter(lnw, 0.16 + 0.14 * level, s=12, color=GRAY, zorder=3, label="one dot per label: its weighted prior, $\\ln w_j$ from the default start")
    for c in CAPS:
        xc = T * ETA * c
        a.axvline(xc, ymin=0.30, color=BLUE, lw=0.7, ls="--", zorder=1)
        a.text(xc - 0.12, 1.06, f"$c={c:g}$", ha="right", va="top", rotation=90, fontsize=7.5, color=BLUE)
    a.axvline(0, color="black", lw=0.9)
    med = float(np.median(lnw))
    a.annotate("", xy=(med, -0.16), xytext=(0, -0.16), arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.0))
    a.text(0.15, -0.24, "median $\\ln w_j$, the shift the promise asks for", ha="left", va="top", fontsize=7.5, color=ORANGE)
    a.text((T * ETA * 2.0 + T * ETA * 5.0) / 2, 1.02, "dashed: step budget $T\\eta c$ under cap $c$", ha="center", va="top", fontsize=7.5, color=BLUE)
    a.set_xlim(-0.4, float(lnw.max()) + 1.0)
    a.set_ylim(-0.55, 1.1)
    a.set_yticks([])
    a.tick_params(axis="x", labelsize=7)
    a.set_xlabel("nat from the default start (0): the weighted prior of each of the 24 labels", fontsize=7, labelpad=2)
    for side in ("left", "right", "top"):
        a.spines[side].set_visible(False)
    fig.tight_layout(pad=0.2)
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"fig2_mechanism_ecir.{ext}", dpi=300, bbox_inches="tight", metadata={"CreationDate": None} if ext == "pdf" else {})
    print(f"wrote {OUT / 'fig2_mechanism_ecir.pdf'}; labels beyond the c=2 budget: {int((lnw > T * ETA * 2).sum())} of {len(lnw)}")


if __name__ == "__main__":
    main()
