"""ECIR Fig. 3 -- the pre-registered selected-cap replication (PREREG_v2_capsel), from results JSON only.

One row per training-row draw, grouped by setting (Santander LightGBM c=2, Santander XGBoost c=2, Instacart c=5).
x: Delta = calibrated MAP@7 of the unweighted twin minus the identically calibrated weighted arm, deployment
   protocol (primary), with the per-draw cluster-bootstrap 95% interval as a line.
Also on each row: the same contrast when only the weighted arm is calibrated (grey diamond, W_cal - N_raw) and,
where the arm exists, the twin against the weighted arm started at its weighted prior (cross, W0).
The full-data run is drawn as an open marker above its group and labelled as a reference, not a draw.
Shaded band: the registered practical margin eps = 0.005 MAP@7. The registered category is printed at the right.

Output: figures/fig3_capsel_ecir.pdf (+ .png), full LNCS text width.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
RES = HERE.parents[1] / "artifacts" / "results" / "canonical"
OUT = HERE / "figures"
ORANGE, BLUE, GRAY = "#D55E00", "#0072B2", "#7F7F7F"
EPS = 0.005
FS = dict(base=7.8, note=7.2)
SETTINGS = [
    ("santander_capsel_draws.json", "Santander, LightGBM, $c{=}2$", ORANGE),
    ("santander_xgb_capsel_draws.json", "Santander, XGBoost, $c{=}2$", BLUE),
    ("instacart_capsel_draws.json", "Instacart, LightGBM, $c{=}5$", ORANGE),
]


def main() -> None:
    groups = []
    for name, label, colour in SETTINGS:
        path = RES / name
        if not path.exists():
            print(f"skipped (no result file): {name}")
            continue
        r = json.load(open(path, encoding="utf-8"))
        draws = r["draws"]["deployment"]
        rows = []
        for s in sorted(draws, key=int):
            d = draws[s]
            rows.append(
                {
                    "label": f"draw {s}",
                    "point": d["delta"]["point"],
                    "ci": d["delta"]["ci95"],
                    "one_sided": d["one_sided_Wcal_minus_Nraw"]["point"],
                    "w0": (r.get("W0", {}).get("deployment", {}).get(s, {}).get("N_minus_W0", {}).get("delta", {}).get("point")),
                }
            )
        ref = r.get("full_data_reference", {}).get("deployment", {}).get("delta")
        groups.append({"label": label, "colour": colour, "rows": rows, "ref": ref, "category": r["summary_A"]["deployment"]["decision"]["category"]})
    if not groups:
        raise SystemExit("no capsel result files yet")

    n_rows = sum(len(g["rows"]) + (1 if g["ref"] else 0) for g in groups) + len(groups)
    fig, ax = plt.subplots(figsize=(4.8, 0.22 * n_rows + 0.9))
    y = 0.0
    yticks, ylabels = [], []
    for g in groups:
        y -= 0.8
        ax.text(0.0, y, g["label"], transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=FS["base"], fontweight="bold", clip_on=False)
        for row in g["rows"]:
            y -= 1.0
            ax.plot(row["ci"], [y, y], color=g["colour"], lw=1.0, solid_capstyle="butt", zorder=2)
            ax.plot([row["point"]], [y], "o", color=g["colour"], ms=3.4, zorder=3)
            ax.plot([row["one_sided"]], [y], "D", color=GRAY, ms=2.8, mfc="none", zorder=3)
            if row["w0"] is not None:
                ax.plot([row["w0"]], [y], "x", color=g["colour"], ms=3.4, mew=0.9, zorder=3)
            yticks.append(y)
            ylabels.append(row["label"])
        if g["ref"]:
            y -= 1.0
            ax.plot(g["ref"]["ci95"], [y, y], color=g["colour"], lw=0.8, alpha=0.6, zorder=2)
            ax.plot([g["ref"]["point"]], [y], "o", color=g["colour"], ms=3.4, mfc="none", zorder=3)
            yticks.append(y)
            ylabels.append("full data (reference)")
        ax.text(1.005, y + 0.5 * (len(g["rows"]) + 1), g["category"].split(" ", 1)[0], transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=FS["note"], color=g["colour"], clip_on=False)
    ax.axvspan(-EPS, EPS, color=GRAY, alpha=0.12, lw=0)
    ax.axvline(0.0, color="black", lw=0.7)
    ax.set_yticks(yticks)
    ax.set_yticklabels(ylabels, fontsize=FS["note"])
    ax.set_ylim(y - 0.8, 0.2)
    ax.set_xlabel(r"twin $-$ weighted, calibrated MAP@7 (deployment protocol)", fontsize=FS["base"])
    ax.tick_params(axis="x", labelsize=FS["note"])
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    fig.tight_layout(pad=0.4)
    OUT.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        # no creation date in the figure: the embedded timestamp of the other figures carries a local offset
        meta = {"CreationDate": None} if ext == "pdf" else {}
        fig.savefig(OUT / f"fig3_capsel_ecir.{ext}", dpi=300, bbox_inches="tight", metadata=meta)
    print(f"wrote {OUT / 'fig3_capsel_ecir.pdf'} ({len(groups)} settings)")


if __name__ == "__main__":
    main()
