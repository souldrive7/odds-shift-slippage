"""The body's first figure (deviation C68): the registered primary comparisons draw by draw.

Three columns, two rows. Columns: the default-start weight against its own-tuned twin (W vs N), the weighted-prior weight
against its own-tuned twin (W0 vs N), and the weighted-prior weight against the twin started at the weighted arm's prior
(W0 vs N0, PREREG_v6 (b) on Instacart's fixed cell; PREREG_v8 / v9 at the B* comparison cell). Rows: MAP@7 and rare-tercile
recall@7. Each dot is one registered draw's difference twin minus weighted arm (both calibrated, the deployment protocol),
the bar their median, the grey band the registered margin; positive: the twin ahead; "c2": both arms at cap 2 with W0's
trees (W0's own cap is below 2, PREREG_v8 section 2). The values are read from the opened analysis files
(<setting>_factorial.json: summaries[Bstar][arm][own][metric][values]; the fixed-cell files for Instacart and the N0 cells);
no number is typed by hand, and nothing is computed beyond the median of five values.

Usage: python scripts/make_fig_forest.py --in <opened folder> --out publications/shared/figures
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_factorial_display import SAME_START_CELLS, v8_moved  # noqa: E402

SETTINGS = [("santander_lgbm", "Santander LGBM"), ("santander_xgb", "Santander XGB"), ("mulan_corel5k", "corel5k"), ("mulan_bibtex", "bibtex"),
            ("mulan_corel16k", "corel16k"), ("mulan_enron", "enron"), ("mulan_bookmarks", "bookmarks"), ("instacart", "Instacart cell")]
METRICS = [("map_at_k", "MAP@7", 0.005), ("rare_tercile_recall_at_k", "rare-tercile recall@7", 0.02)]
N0_FILE = {"instacart": "instacart_n0_factorial.json", **{k: f"{k}_n0_bstar_factorial.json" for k in SAME_START_CELLS}}
BLUE, ORANGE, GRAY = "#0072B2", "#D55E00", "#7F7F7F"
TITLES = ["W (default start)\nvs own-tuned twin", "W0 (weighted prior)\nvs own-tuned twin", "W0 vs same-start\ntwin N0 (control)"]
# drawn at its printed size (0.8 of the 12.2 cm text width), so every font prints at the size set here (at least 6.5 pt)
FIG_W_IN, FIG_H_IN = 3.84, 2.4
FS = 6.5
XTICKS = [(-0.02, 0.0, 0.02), (-0.1, 0.0, 0.1, 0.2)]
XTICKLABELS = [("−.02", "0", ".02"), ("−.1", "0", ".1", ".2")]


def load(folder: Path, name: str) -> dict | None:
    p = folder / name
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def values(res: dict | None, arm: str, metric: str) -> list[float] | None:
    """The per-draw differences twin minus weighted arm of the primary comparison at B* (or the fixed cell)."""
    if res is None:
        return None
    s = res["summaries"]
    key = "Bstar" if "Bstar" in s else next(iter(s))
    node = s[key].get(arm, {}).get("own", {}).get(metric)
    return None if node is None else list(node["values"])


def median(v: list[float]) -> float:
    v = sorted(v)
    n = len(v)
    return v[n // 2] if n % 2 else 0.5 * (v[n // 2 - 1] + v[n // 2])


def collect(folder: Path) -> dict:
    data = {}
    for mi, (metric, _l, _m) in enumerate(METRICS):
        for ci in range(3):
            for key, _lab in SETTINGS:
                if ci == 0:
                    res = load(folder, "instacart_w_factorial.json") if key == "instacart" else load(folder, f"{key}_factorial.json")
                    v = values(res, "w", metric)
                elif ci == 1:
                    v = values(load(folder, f"{key}_factorial.json"), "w0", metric)
                else:
                    v = values(load(folder, N0_FILE[key]), "w0", metric) if key in N0_FILE else None
                data[(mi, ci, key)] = v
    return data


def draw(data: dict, out: Path, stem: str = "fig_forest_ecir") -> tuple[float, float]:
    plt.rcParams.update({"font.size": FS, "pdf.fonttype": 42})
    fig, axes = plt.subplots(2, 3, figsize=(FIG_W_IN, FIG_H_IN), gridspec_kw={"wspace": 0.14, "hspace": 0.66})
    moved = {k for k in SAME_START_CELLS if v8_moved(k, "bstar")}
    for mi, (metric, mlabel, margin) in enumerate(METRICS):
        allv = [x for ci in range(3) for key, _ in SETTINGS for x in (data[(mi, ci, key)] or [])]
        lo, hi = min(allv + [-margin]), max(allv + [margin])
        pad = 0.10 * (hi - lo)
        for ci in range(3):
            ax = axes[mi, ci]
            ax.axvspan(-margin, margin, color="#E4E4E4", zorder=0)
            ax.axvline(0, color="#000000", lw=0.4)
            for si, (key, label) in enumerate(SETTINGS):
                y = len(SETTINGS) - 1 - si
                v = data[(mi, ci, key)]
                if not v:
                    ax.text(0, y, "–", ha="center", va="center", color="#404040", fontsize=FS + 1, zorder=5,
                            bbox={"boxstyle": "square,pad=0.05", "fc": "white", "ec": "none"})
                    continue
                col = ORANGE if ci == 0 else BLUE
                ax.plot(v, [y] * len(v), "o", ms=2.4, color=col, alpha=0.7, mew=0, zorder=3)
                m = median(v)
                ax.plot([m, m], [y - 0.34, y + 0.34], color="#000000", lw=1.1, zorder=4)
                if ci == 2 and key in moved:
                    ax.text(1.02, y, "c2", ha="left", va="center", fontsize=FS, color="#404040", transform=ax.get_yaxis_transform(), clip_on=False)
            ax.set_xlim(lo - pad, hi + pad)
            ax.set_xticks(XTICKS[mi])
            ax.set_xticklabels(XTICKLABELS[mi])
            ax.set_yticks(range(len(SETTINGS)))
            if ci == 0:
                ax.set_yticklabels([lab for _k, lab in SETTINGS][::-1])
            else:
                ax.tick_params(labelleft=False)
            ax.tick_params(length=2, pad=1.2, labelsize=FS)
            ax.set_ylim(-0.7, len(SETTINGS) - 0.3)
            if mi == 0:
                ax.set_title(TITLES[ci], fontsize=FS, pad=3, linespacing=1.1)
            if ci == 1:
                ax.set_xlabel(f"{mlabel}: twin − weighted, calibrated" + chr(10) + f"right of 0: twin ahead; grey band: margin ±{margin}",
                              fontsize=FS, labelpad=2, linespacing=1.1)
            for sp in ("top", "right"):
                ax.spines[sp].set_visible(False)
    fig.subplots_adjust(left=0.215, right=0.95, top=0.885, bottom=0.165)
    out.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(out / f"{stem}.{ext}", dpi=300, metadata={"CreationDate": None} if ext == "pdf" else {})
    plt.close(fig)
    return round(FIG_W_IN * 2.54, 2), round(FIG_H_IN * 2.54, 2)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--in", dest="folder", type=Path, required=True, help="the opened analysis folder")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    data = collect(a.folder)
    missing = sorted({key for (mi, ci, key), v in data.items() if v is None and ci < 2})
    if missing:
        print("[make_fig_forest] no primary comparison read for:", missing)
    size = draw(data, a.out)
    n = sum(1 for v in data.values() if v)
    print(f"[make_fig_forest] wrote {a.out / 'fig_forest_ecir.pdf'} ({size[0]} x {size[1]} cm); {n} comparison cells drawn")


if __name__ == "__main__":
    main()
