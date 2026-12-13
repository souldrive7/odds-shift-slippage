"""The body's first figure (deviation C68): the registered primary comparisons draw by draw.

Three columns, two rows. Columns: the default-start weight against its own-tuned twin (W vs N), the weighted-prior weight
against its own-tuned twin (W0 vs N), and the weighted-prior weight against the twin started at the weighted arm's prior
(W0 vs N0, PREREG_v6 (b) on Instacart's fixed cell; PREREG_v8 / v9 at the B* comparison cell). Rows: MAP@7 and rare-tercile
recall@7. Each dot is one registered draw's difference twin minus weighted arm (both calibrated, the deployment protocol),
the bar their median, the grey band the registered margin; positive: the twin ahead; hollow dots: both arms at
cap 2 with W0's trees (W0's own cap is below 2, PREREG_v8 section 2; "c2" until deviation C118, a dagger in Table 2); "kept": the weight the
registered rule keeps (the stored categories under the keep rule of C49); "none registered": no such comparison is registered (C121; "not run"
until then, read against the extension that tuned N0 on every setting).
The values are read from the opened analysis files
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
TITLES = ["default start:\nW vs own-tuned N", "weighted prior:\nW0 vs own-tuned N", "same-start control:\nW0 vs N0"]
TITLES_PLAIN = ["default start:\nW vs twin N", "weighted prior:\nW0 vs twin N", "start-matched control:\nW0 vs N0"]  # candidate B9's names
DIRECTION = "\u2190 weight   twin \u2192"  # under each column head; the x axis is twin minus weighted arm
# drawn at its printed size (0.8 of the 12.2 cm text width), so every font prints at the size set here (at least 6.5 pt)
FIG_W_IN, FIG_H_IN = 3.84, 2.5  # eight rows at a pitch of 6.9 pt under 6.5 pt labels (2.4 in gave 5.3 pt: the names overlapped)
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


def code(res: dict | None, arm: str, metric: str) -> str | None:
    """The stored registered category (R1..R5) of the primary comparison at B* (or the fixed cell)."""
    if res is None:
        return None
    s = res["summaries"]
    key = "Bstar" if "Bstar" in s else next(iter(s))
    node = s[key].get(arm, {}).get("own", {}).get(metric)
    return None if node is None else str(node["decision"]["category"]).split()[0]


def weight_kept(res: dict | None, arm: str) -> bool:
    """The registered keep rule (C49) on the two stored categories: R2 on one utility and R2 or R3 on the other."""
    cm, cr = code(res, arm, METRICS[0][0]), code(res, arm, METRICS[1][0])
    return (cm == "R2" and cr in ("R2", "R3")) or (cr == "R2" and cm in ("R2", "R3"))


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
    data["kept"] = {key for key, _lab in SETTINGS if weight_kept(load(folder, f"{key}_factorial.json"), "w0")}  # the weighted-prior keeps
    return data


def draw(data: dict, out: Path, stem: str = "fig_forest_ecir", titles: list[str] = TITLES) -> tuple[float, float]:
    plt.rcParams.update({"font.size": FS, "pdf.fonttype": 42})
    fig, axes = plt.subplots(2, 3, figsize=(FIG_W_IN, FIG_H_IN), gridspec_kw={"wspace": 0.14, "hspace": 0.35})
    moved = {k for k in SAME_START_CELLS if v8_moved(k, "bstar")}
    for mi, (metric, mlabel, margin) in enumerate(METRICS):
        allv = [x for ci in range(3) for key, _ in SETTINGS for x in (data[(mi, ci, key)] or [])]  # (data["kept"] is not a cell)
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
                    ax.text(0.5, y, "none registered", ha="center", va="center", color=GRAY, fontsize=FS - 0.5, zorder=5, transform=ax.get_yaxis_transform(),
                            bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.4})  # the zero line and the band no longer cross the label
                    continue
                col = ORANGE if ci == 0 else BLUE
                if ci == 2 and key in moved:  # both arms at cap 2 with W0's trees, not W0's selected cell: hollow dots
                    ax.plot(v, [y] * len(v), "o", ms=2.4, mfc="white", mec=col, mew=0.6, zorder=3)
                else:
                    ax.plot(v, [y] * len(v), "o", ms=2.4, color=col, alpha=0.7, mew=0, zorder=3)
                m = median(v)
                ax.plot([m, m], [y - 0.34, y + 0.34], color="#000000", lw=1.1, zorder=4)
                if ci == 1 and key in data["kept"]:
                    ax.text(0.98, y, "kept", ha="right", va="center", fontsize=FS - 0.5, color=BLUE, transform=ax.get_yaxis_transform())
            ax.set_xlim(lo - pad, hi + pad)
            ax.set_xticks(XTICKS[mi])
            # lower panels: the leftmost label of the second and third panel ran into the neighbour's rightmost one
            ax.set_xticklabels(XTICKLABELS[mi] if (mi == 0 or ci == 0) else ("",) + XTICKLABELS[mi][1:])
            ax.set_yticks(range(len(SETTINGS)))
            if ci == 0:
                ax.set_yticklabels([lab for _k, lab in SETTINGS][::-1])
            else:
                ax.tick_params(labelleft=False)
            ax.tick_params(length=2, pad=1.2, labelsize=FS)
            ax.set_ylim(-0.7, len(SETTINGS) - 0.3)
            ax.axhline(0.5, color="#9A9A9A", lw=0.4, ls=(0, (2, 2)), zorder=1)  # Instacart: one fixed, untuned cell
            if mi == 0:
                ax.set_title(titles[ci], fontsize=FS, pad=9.5, linespacing=1.1)
                ax.text(0.5, 1.012, DIRECTION, ha="center", va="bottom", fontsize=FS - 1.0, color="#404040", transform=ax.transAxes)
            if ci == 1:
                ax.set_xlabel(f"{mlabel}: twin − weighted (grey band: margin ±{margin})", fontsize=FS, labelpad=2)  # the direction: under the column heads
            for sp in ("top", "right"):
                ax.spines[sp].set_visible(False)
    fig.subplots_adjust(left=0.215, right=0.95, top=0.862, bottom=0.115)
    out.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(out / f"{stem}.{ext}", dpi=300, metadata={"CreationDate": None} if ext == "pdf" else {})
    plt.close(fig)
    return round(FIG_W_IN * 2.54, 2), round(FIG_H_IN * 2.54, 2)


def draw_plain(data: dict, out: Path, stem: str = "fig_forest_plain") -> tuple[float, float]:
    """Candidate B9's figure (float review fig1.md): full text width, grey draws with a white ring, blue only for the rows whose
    weight the rule keeps, a taller median bar, 'kept' and 'cap 2' tags at the right edge (no hollow dots), a half-row gap and a
    solid rule above the untuned Instacart cell, the control column set apart, names of B9 in the heads. Same data as draw()."""
    from matplotlib.gridspec import GridSpec
    w_in, h_in = 4.80, 2.90  # taller than the draft's 2.50 in: the setting names no longer touch
    fs, fs_tag, fs_dir = 7.0, 6.5, 6.0
    grey, blue, tag, ink = "#8D8D8D", BLUE, "#6A6A6A", "#222222"
    titles = ["default start\nW vs twin N", "weighted prior\nW0 vs twin N", "start-matched control\nW0 vs N0, outside the rule"]
    dirs = ["← weight   twin →", "← weight   twin →", "← weight   control →"]
    xticks = [(-0.02, 0.0, 0.02), (0.0, 0.1, 0.2)]
    xtl = [("−.02", "0", ".02"), ("0", ".1", ".2")]
    xlab = ["MAP@7: unweighted − weighted (grey band: margin ±0.005)",
            "rare-tercile recall@7: unweighted − weighted (grey band: margin ±0.02)"]
    ypos = [7.5, 6.5, 5.5, 4.5, 3.5, 2.5, 1.5, 0.0]  # a half-row gap above the untuned Instacart cell
    moved = {k for k in SAME_START_CELLS if v8_moved(k, "bstar")}
    plt.rcParams.update({"font.size": fs, "pdf.fonttype": 42})
    fig = plt.figure(figsize=(w_in, h_in))
    gs = GridSpec(2, 4, figure=fig, width_ratios=[1, 1, 0.10, 1], wspace=0.10, hspace=0.42, left=0.205, right=0.985, top=0.840, bottom=0.110)
    for mi, (metric, _mlabel, margin) in enumerate(METRICS):
        allv = [x for ci in range(3) for key, _ in SETTINGS for x in (data[(mi, ci, key)] or [])]
        lo, hi = min(allv + [-margin]), max(allv + [margin])
        pad = 0.08 * (hi - lo)
        for ci, gcol in enumerate((0, 1, 3)):
            ax = fig.add_subplot(gs[mi, gcol])
            ax.axvspan(-margin, margin, color="#E4E4E4", zorder=0, lw=0)
            ax.axvline(0, color="#000000", lw=0.5, zorder=1)
            ax.axhline(0.75, color="#B0B0B0", lw=0.4, zorder=1)
            for si, (key, _label) in enumerate(SETTINGS):
                y = ypos[si]
                v = data[(mi, ci, key)]
                if not v:
                    ax.text(0.5, y, "none registered", ha="center", va="center", color=tag, fontsize=fs_tag, zorder=5,
                            transform=ax.get_yaxis_transform(), bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.3})
                    continue
                kept = ci == 1 and key in data["kept"]
                ax.plot(v, [y] * len(v), "o", ms=2.9, mfc=blue if kept else grey, mec="white", mew=0.35, zorder=3)
                m = median(v)
                ax.plot([m, m], [y - 0.42, y + 0.42], color="#000000", lw=1.2, zorder=4, solid_capstyle="butt")
                if kept:
                    ax.text(0.985, y, "kept", ha="right", va="center", fontsize=fs_tag, color=ink, fontweight="bold", transform=ax.get_yaxis_transform())
                if ci == 2 and key in moved:
                    ax.text(0.985, y, "cap 2", ha="right", va="center", fontsize=fs_tag, color=tag, transform=ax.get_yaxis_transform())
            ax.set_xlim(lo - pad, hi + pad)
            ax.set_xticks(xticks[mi])
            ax.set_xticklabels(xtl[mi])
            ax.set_yticks(ypos)
            if ci == 0:
                ax.set_yticklabels([lab for _k, lab in SETTINGS])
            else:
                ax.tick_params(labelleft=False)
            ax.tick_params(length=2, pad=1.2, labelsize=fs)
            ax.set_ylim(-0.6, 8.1)
            for sp in ("top", "right"):
                ax.spines[sp].set_visible(False)
            if mi == 0:
                ax.set_title(titles[ci], fontsize=fs, pad=9.0, linespacing=1.05)
                ax.text(0.5, 1.012, dirs[ci], ha="center", va="bottom", fontsize=fs_dir, color="#404040", transform=ax.transAxes)
            if ci == 1:
                ax.set_xlabel(xlab[mi], fontsize=fs, labelpad=2)
    out.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(out / f"{stem}.{ext}", dpi=300, metadata={"CreationDate": None} if ext == "pdf" else {})
    plt.close(fig)
    return round(w_in * 2.54, 2), round(h_in * 2.54, 2)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--in", dest="folder", type=Path, required=True, help="the opened analysis folder")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--plain", action="store_true", help="candidate B9: column heads in its names, written as fig_forest_plain.pdf")
    a = ap.parse_args()
    data = collect(a.folder)
    missing = sorted({k[2] for k, v in data.items() if k != "kept" and v is None and k[1] < 2})
    if missing:
        print("[make_fig_forest] no primary comparison read for:", missing)
    stem = "fig_forest_plain" if a.plain else "fig_forest_ecir"
    size = draw_plain(data, a.out, stem) if a.plain else draw(data, a.out, stem, TITLES)
    n = sum(1 for k, v in data.items() if k != "kept" and v)
    print(f"[make_fig_forest] wrote {a.out / (stem + '.pdf')} ({size[0]} x {size[1]} cm); {n} comparison cells drawn")


if __name__ == "__main__":
    main()
