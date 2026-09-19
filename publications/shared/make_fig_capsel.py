"""ECIR Fig. 3 -- the pre-registered selected-cap replication (PREREG_v2_capsel), from results JSON only.

One panel per setting (Santander LightGBM c=2, Santander XGBoost c=2, Instacart c=5), one row per 90%
training-row draw. x: Delta = calibrated MAP@7 of the unweighted twin minus the identically calibrated weighted
arm under the deployment protocol (the registered primary), with the per-draw cluster-bootstrap 95% interval.
Grey diamond: the raw twin minus the calibrated weighted arm (only the weighted arm calibrated; the JSON stores
W_cal - N_raw, negated here so that every marker reads twin minus weighted). Cross: the twin against a weighted
arm started at its own weighted prior, where that control was trained. The full-data run is an open marker and a
reference, not a draw. Shaded band: the registered practical margin of 0.005 MAP@7. The category the registered
rule returns is printed in each panel.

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
FS = dict(base=7.0, note=6.4)
SETTINGS = [
    ("santander_lgbm_capsel_draws.json", "Santander, LightGBM, $c{=}2$", ORANGE),
    ("santander_xgb_capsel_draws.json", "Santander, XGBoost, $c{=}2$", BLUE),
    ("instacart_capsel_draws.json", "Instacart, LightGBM, $c{=}5$", ORANGE),
]


def _group(path: Path, label: str, colour: str) -> dict | None:
    if not path.exists():
        print(f"skipped (no result file): {path.name}")
        return None
    r = json.load(open(path, encoding="utf-8"))
    draws = r["draws"]["deployment"]
    w0 = r.get("W0", {}).get("deployment", {})
    rows = [
        {
            "label": f"draw {s}",
            "point": draws[s]["delta"]["point"],
            "ci": draws[s]["delta"]["ci95"],
            "one_sided": -draws[s]["one_sided_Wcal_minus_Nraw"]["point"],  # N_raw - W_cal on the twin-minus-weighted axis
            "w0": w0.get(s, {}).get("N_minus_W0", {}).get("delta", {}).get("point"),
        }
        for s in sorted(draws, key=int)
    ]
    ref = r.get("full_data_reference", {}).get("deployment", {}).get("delta")
    return {"label": label, "colour": colour, "rows": rows, "ref": ref, "category": r["summary_A"]["deployment"]["decision"]["category"].split(" ", 1)[0]}


GROUPS = [
    ("santander_lgbm", r"\emph{Santander, LightGBM, $c=\nScapSelected$}"),
    ("santander_xgb", r"\emph{Santander, XGBoost, $c=\nScapSelected$}"),
    ("instacart", r"\emph{Instacart, LightGBM, $c=\nIScapSelected$}"),
]


def merge_table() -> None:
    """One body for Supp. Table S-D: the per-setting rows written by capsel_draws.py, with their group headings
    and rules. The supplement includes this file as soon as it exists."""
    parts = []
    for setting, heading in GROUPS:
        body = OUT / f"tab_capsel_{setting}_body.tex"
        if not body.exists():
            continue
        if parts:
            parts.append(r"\midrule")
        parts.append(r"\multicolumn{6}{@{}l}{" + heading + r"} \\")
        parts.append(body.read_text(encoding="utf-8").rstrip("\n"))
    if parts:
        (OUT / "tab_capsel_body.tex").write_text("\n".join(parts) + "\n", encoding="utf-8", newline="\n")
        print(f"wrote {OUT / 'tab_capsel_body.tex'} ({len(parts)} blocks)")


def main() -> None:
    groups = [g for g in (_group(RES / n, lab, col) for n, lab, col in SETTINGS) if g]
    if not groups:
        raise SystemExit("no capsel result files yet")
    fig, axes = plt.subplots(1, len(groups), figsize=(4.8, 1.75), sharey=True)
    axes = [axes] if len(groups) == 1 else list(axes)
    n_rows = max(len(g["rows"]) + (1 if g["ref"] else 0) for g in groups)

    for ax, g in zip(axes, groups):
        ys, labels = [], []
        for k, row in enumerate(g["rows"]):
            y = -k
            ax.plot(row["ci"], [y, y], color=g["colour"], lw=0.9, solid_capstyle="butt", zorder=2)
            ax.plot([row["point"]], [y], "o", color=g["colour"], ms=2.8, zorder=3)
            ax.plot([row["one_sided"]], [y], "D", color=GRAY, ms=2.2, mfc="none", mew=0.7, zorder=3)
            if row["w0"] is not None:
                ax.plot([row["w0"]], [y], "x", color=g["colour"], ms=3.0, mew=0.8, zorder=3)
            ys.append(y)
            labels.append(row["label"])
        if g["ref"]:
            y = -len(g["rows"])
            ax.plot(g["ref"]["ci95"], [y, y], color=g["colour"], lw=0.8, alpha=0.6, zorder=2)
            ax.plot([g["ref"]["point"]], [y], "o", color=g["colour"], ms=2.8, mfc="none", zorder=3)
            ys.append(y)
            labels.append("full data")
        ax.axvspan(-EPS, EPS, color=GRAY, alpha=0.12, lw=0)
        ax.axvline(0.0, color="black", lw=0.6)
        ax.set_title(g["label"], fontsize=FS["base"], pad=3)
        ax.text(0.98, 0.98, g["category"], transform=ax.transAxes, ha="right", va="top", fontsize=FS["note"], color=g["colour"])
        ax.set_yticks(ys)
        ax.set_yticklabels(labels, fontsize=FS["note"])
        ax.set_ylim(-n_rows + 0.4, 0.6)
        ax.tick_params(axis="x", labelsize=FS["note"], pad=1.5)
        ax.locator_params(axis="x", nbins=4)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
    fig.supxlabel(r"twin $-$ weighted, calibrated MAP@7 (deployment protocol)", fontsize=FS["base"], y=0.02)
    fig.tight_layout(pad=0.3, rect=(0, 0.06, 1, 1))
    OUT.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        # no creation date in the figure: the embedded timestamp of the other figures carries a local offset
        fig.savefig(OUT / f"fig3_capsel_ecir.{ext}", dpi=300, bbox_inches="tight", metadata={"CreationDate": None} if ext == "pdf" else {})
    print(f"wrote {OUT / 'fig3_capsel_ecir.pdf'} ({len(groups)} settings)")
    merge_table()


if __name__ == "__main__":
    main()
