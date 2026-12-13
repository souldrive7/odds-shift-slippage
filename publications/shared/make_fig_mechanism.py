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
    lnw = np.array(lad["S_lgbm_spw"]["prior_match_shift_label_free"]["ln_w"], dtype=float)
    blk = json.loads((RES / "capsel_extra.json").read_text(encoding="utf-8"))["start_control_full"]["lgbm_c2_released_pair"]["realized_share"]
    rw = np.array([np.nan if v is None else v for v in blk["W"]["ratio_per_label"]], dtype=float)
    r0 = np.array([np.nan if v is None else v for v in blk["W0"]["ratio_per_label"]], dtype=float)
    assert len(lnw) == len(rw) == len(r0)
    # the medians of the plotted points are the two realized shares of Table 1 (capped row, Santander)
    assert abs(float(np.nanmedian(rw)) - blk["W"]["ratio_median"]) < 1e-12 and abs(float(np.nanmedian(r0)) - blk["W0"]["ratio_median"]) < 1e-12
    plt.rcParams.update({"font.size": 7.5, "pdf.fonttype": 42})
    fig, a = plt.subplots(figsize=(4.8, 1.05))
    for c in CAPS:
        xc = T * ETA * c
        a.axvline(xc, color=BLUE, lw=0.9 if c == 2.0 else 0.5, ls="--", zorder=1, alpha=1.0 if c == 2.0 else 0.6)
    a.text(T * ETA * 2.0 + 0.1, 1.17, "$c=2$", ha="left", va="top", fontsize=6.5, color=BLUE)
    a.text(T * ETA * 5.0 + 0.1, 1.17, "$c=5$", ha="left", va="top", fontsize=6.5, color=BLUE)
    a.text(T * ETA * 1.0 - 0.1, 1.17, "$c=0.3,\\,0.7,\\,1$", ha="right", va="top", fontsize=6.5, color=BLUE)
    a.axhline(1.0, color="black", lw=0.6, ls=":", zorder=1)
    a.scatter(lnw, rw, s=12, color=GRAY, zorder=3, label="W: default start")
    a.scatter(lnw, r0, s=12, facecolors="none", edgecolors=ORANGE, linewidths=0.9, zorder=4, label="W0: weighted prior")
    a.set_xlim(-0.2, float(lnw.max()) + 1.0)
    a.set_ylim(-0.1, 1.2)
    a.set_yticks([0, 0.5, 1.0])
    a.tick_params(axis="both", labelsize=7)
    a.set_xlabel("$\\ln w_j$: nat from the default start to label $j$'s weighted prior; dashed: step budget $T\\eta c$", fontsize=7, labelpad=1)
    a.set_ylabel("realized share\nat $c=2$", fontsize=7, labelpad=2)
    a.legend(loc="lower left", bbox_to_anchor=(0.0, 0.02), fontsize=6.5, frameon=False, handletextpad=0.2, borderaxespad=0.1, ncol=1, labelspacing=0.2)
    for side in ("right", "top"):
        a.spines[side].set_visible(False)
    fig.tight_layout(pad=0.2)
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"fig2_mechanism_ecir.{ext}", dpi=300, bbox_inches="tight", metadata={"CreationDate": None} if ext == "pdf" else {})
    print(f"wrote {OUT / 'fig2_mechanism_ecir.pdf'}; labels beyond the c=2 budget: {int((lnw > T * ETA * 2).sum())} of {len(lnw)}")


if __name__ == "__main__":
    main()
