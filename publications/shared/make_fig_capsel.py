"""ECIR Fig. 3 -- the pre-registered selected-cap replication (PREREG_v2_capsel), from results JSON only.

One panel per setting (Santander LightGBM c=2, Santander XGBoost c=2, Instacart c=5), one row per 90%
training-row draw. x: Delta = calibrated MAP@7 of the unweighted twin minus the identically calibrated weighted
arm under the deployment protocol (the registered primary), with the per-draw cluster-bootstrap 95% interval.
Cross: the twin against a weighted arm started at its own weighted prior (Delta0 = N - W0), drawn only for the
setting where the plan registers that control (Santander LightGBM, plan section 5); any other W0 draw block in a
result file is not drawn. The full-data run is a grey open marker in its own row, a reference and not a draw.
Shaded band: the registered practical margin of 0.005 MAP@7. The category the registered rule returns is printed
in each panel title. The panels share the x axis, so the band has the same width in every panel.

The one-sided contrast of the result files (raw twin minus calibrated weighted arm) is not drawn: it is the
protocol mismatch the body warns against and stays in Supp. Table S-D.

Output: figures/fig3_capsel_ecir.pdf (+ .png), full LNCS text width.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FormatStrFormatter

HERE = Path(__file__).resolve().parent
RES = HERE.parents[1] / "artifacts" / "results" / "canonical"
OUT = HERE / "figures"
ORANGE, BLUE, GRAY = "#D55E00", "#0072B2", "#7F7F7F"
EPS = 0.005
FS = dict(base=7.0, note=6.5)
SETTINGS = [
    ("santander_lgbm_capsel_draws.json", "Santander, LightGBM, $c{=}2$", ORANGE),
    ("santander_xgb_capsel_draws.json", "Santander, XGBoost, $c{=}2$", BLUE),
    ("instacart_capsel_draws.json", "Instacart, LightGBM, $c{=}5$", ORANGE),
]
REGISTERED_W0 = {"santander_lgbm_capsel_draws.json"}  # plan section 5: the W0 draws are registered for S1 only


def _group(path: Path, label: str, colour: str) -> dict | None:
    if not path.exists():
        print(f"skipped (no result file): {path.name}")
        return None
    r = json.load(open(path, encoding="utf-8"))
    draws = r["draws"]["deployment"]
    w0 = r.get("W0", {}).get("deployment", {}) if path.name in REGISTERED_W0 else {}
    if r.get("W0") and path.name not in REGISTERED_W0:
        print(f"note: {path.name} holds a W0 block that the plan does not register; not drawn")
    rows = [
        {
            "label": f"draw {s}",
            "point": draws[s]["delta"]["point"],
            "ci": draws[s]["delta"]["ci95"],
            "w0": w0.get(s, {}).get("N_minus_W0", {}).get("delta", {}).get("point"),
        }
        for s in sorted(draws, key=int)
    ]
    ref = r.get("full_data_reference", {}).get("deployment", {}).get("delta")
    cat = r["summary_A"]["deployment"]["decision"]["category"].split(" ", 1)[0]
    return {"label": label, "colour": colour, "rows": rows, "ref": ref, "category": cat}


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
    plt.rcParams.update({"pdf.fonttype": 42})
    groups = [g for g in (_group(RES / n, lab, col) for n, lab, col in SETTINGS) if g]
    if not groups:
        raise SystemExit("no capsel result files yet")
    fig, axes = plt.subplots(1, len(groups), figsize=(4.8, 1.85), sharey=True, sharex=True)
    axes = [axes] if len(groups) == 1 else list(axes)
    n_rows = max(len(g["rows"]) for g in groups) + 1  # the reference row sits below a gap
    any_w0 = any(row["w0"] is not None for g in groups for row in g["rows"])

    for ax, g in zip(axes, groups):
        ys, labels = [], []
        for k, row in enumerate(g["rows"]):
            y = -k
            ax.plot(row["ci"], [y, y], color=g["colour"], lw=0.9, solid_capstyle="butt", zorder=2)
            ax.plot([row["point"]], [y], "o", color=g["colour"], ms=2.8, zorder=3)
            if row["w0"] is not None:
                ax.plot([row["w0"]], [y], "x", color="black", ms=3.4, mew=0.8, zorder=4)
            ys.append(y)
            labels.append(row["label"])
        if g["ref"]:
            y = -len(g["rows"]) - 0.6
            ax.plot(g["ref"]["ci95"], [y, y], color=GRAY, lw=0.8, zorder=2)
            ax.plot([g["ref"]["point"]], [y], "o", color=GRAY, ms=2.8, mfc="none", zorder=3)
            ys.append(y)
            labels.append("full data (ref.)")
        ax.axvspan(-EPS, EPS, color=GRAY, alpha=0.12, lw=0)
        ax.axvline(0.0, color="black", lw=0.6)
        ax.set_title(f"{g['label']}\n{g['category']}", fontsize=FS["base"], pad=2, color=g["colour"])
        ax.set_yticks(ys)
        ax.set_yticklabels(labels, fontsize=FS["note"])
        ax.set_ylim(-n_rows + 0.2, 0.6)
        ax.tick_params(axis="x", labelsize=FS["note"], pad=1.5)
        ax.xaxis.set_major_formatter(FormatStrFormatter("%.3f"))
        ax.locator_params(axis="x", nbins=4)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
    handles = [
        Line2D([0], [0], marker="o", color="black", lw=0.9, ms=2.8, label="draw: twin $-$ weighted, 95% cluster interval"),
        Line2D([0], [0], marker="o", color=GRAY, lw=0.8, ms=2.8, mfc="none", label="full data: a reference, not a draw"),
    ]
    if any_w0:
        handles.append(Line2D([0], [0], marker="x", color="black", lw=0, ms=3.4, mew=0.8, label="twin $-$ W0 (registered control)"))
    fig.legend(handles=handles, loc="lower center", ncol=len(handles), fontsize=FS["note"], frameon=False, bbox_to_anchor=(0.5, -0.02), handlelength=1.6, columnspacing=1.2)
    fig.supxlabel(r"twin $-$ weighted, calibrated MAP@7 (deployment protocol)", fontsize=FS["base"], y=0.075)
    fig.tight_layout(pad=0.3, rect=(0, 0.12, 1, 1))
    OUT.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        # no creation date in the figure: the embedded timestamp of the other figures carries a local offset
        fig.savefig(OUT / f"fig3_capsel_ecir.{ext}", dpi=300, bbox_inches="tight", metadata={"CreationDate": None} if ext == "pdf" else {})
    print(f"wrote {OUT / 'fig3_capsel_ecir.pdf'} ({len(groups)} settings)")
    merge_table()


if __name__ == "__main__":
    main()
