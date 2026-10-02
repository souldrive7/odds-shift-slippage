"""ECIR figure -- the configuration map: where does a weighted booster realize the shift its weight promises?

One marker per released boosted configuration (LightGBM and XGBoost; the MLP pairs have no leaf step, so they have no
place on the x axis and are not drawn). Every plotted value is read from a released result file under
artifacts/results/canonical/; nothing is trained or re-estimated here, x is arithmetic on T, eta, c and ln w_j.

  y    realized share of ln w_j: the median over labels of r_j, where r_j is the median over the test cells strictly
       inside (0, 1) in both arms of logit p(arm) - logit p(twin), divided by ln w_j; the twin is the unweighted model
       with the same cap (code/twin_shift.py, pair_ratio). 1 = the promised shift realized in full, 0 = no shift,
       below 0 = the arm moved the other way.
  bar  the spread of r_j over the same labels: its 25th and 75th percentiles (numpy.percentile, linear
       interpolation), as the result files store them in "ratio_quartiles". A spread over labels, not an uncertainty:
       every marker is one trained run.
  x    the step budget T*eta*c of the capped arm as a multiple of the median ln w_j of its setting, log scale.
       Uncapped configurations have no budget and sit in the separate "no cap" band at the right edge.
  fill filled = W, started at the default (logit of the training prevalence); open = W0, started at its weighted
       prior (boost_from_average=False, otherwise the same configuration).
  shape/colour  the setting: Santander LightGBM (orange circle), Santander XGBoost (blue square), Instacart LightGBM
       (grey diamond). Markers of one budget are offset sideways by a fixed factor per setting (the last field of
       SETTINGS; an extra marker that lands on an earlier one of its setting and start moves one more step) so that
       they do not overlap; the sidecar holds the exact x and the drawn x_drawn.

Theorem 1(b) (shared start): |D_j| <= 2 T eta c, so from the default start a label's realized share is at most
2 T eta c / ln w_j; the dashed curve is y = 2x, that ceiling for the label with the median ln w_j (the median over labels
of the per-label ceilings is 2x times kappa = median(ln w_j) median(1/ln w_j), which the script asserts below 1 + 1e-4 and
records per setting). From the weighted prior the bound is |y - 1| <= 2x, wider than the axis at the plotted budgets; not drawn.
Band: the promise kept, 1 +/- BAND.

Sources (released result files only):
  twin_realized_shift.json            default-start capped arms with a same-cap twin (the cap sweeps)
  twin_realized_shift_uncapped.json   default-start uncapped LightGBM arms (the MLP points of this file are skipped)
  capsel_extra.json                   start_control_full: W0 of Santander LightGBM (released pairs) and XGBoost at
                                      c = 2 and uncapped, and the XGBoost W at c = 2 and uncapped
  instacart_start_control.json, instacart_start_control_c5.json   W0 of Instacart LightGBM, uncapped and c = 5
  {santander,santander_xgb,instacart}_capsweep.json               T, eta and ln w_j per setting

Extra markers (--extra-markers PATH, default none): a JSON file {"markers": [...]} in the schema of the sidecar's
"markers" list, e.g. W0 arms of a registered factorial at validation-selected caps and budgets. Required per marker:
setting (one of SETTINGS), arm, start ("default" or "weighted_prior"), cap (null = uncapped), T, eta, y_median,
source_file, source_key; optional: spread with spread_quantiles (must be [25, 75]), x and median_ln_w (checked against
the recomputed values), n_labels, n_labels_with_ratio. They are drawn like the released markers (open for a
weighted-prior start) and listed in the sidecar with their origin. If source_file exists under the repository and
source_key names a block with "ratio_median", the values are checked against it.

Outputs: <out-dir>/fig_configmap_ecir.pdf (+ .png preview, + .json sidecar listing every plotted marker), full LNCS text
width, 3.6 cm high. Prints every number the figure prints.
Usage:  python publications/shared/make_fig_configmap.py [--extra-markers PATH] [--out-dir DIR]
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RES = ROOT / "artifacts" / "results" / "canonical"
OUT = HERE / "figures"
STEM = "fig_configmap_ecir"
BLUE, ORANGE, GRAY = "#0072B2", "#D55E00", "#7F7F7F"
INK = "#333333"
FS = 7.0  # every text in the figure, in pt at print size (the figure is placed at its own width)
BAND = 0.1  # half-width of the "promise kept" band around 1
CEILING_SLOPE = 2.0  # Theorem 1(b) from the default start: y <= 2 T eta c / ln w_j = 2x for the median label
SPREAD_Q = [25, 75]  # the percentiles over labels drawn as the bar (the stored "ratio_quartiles")
YLO_DEFAULT, YHI_DEFAULT, YLO_FLOOR = -1.35, 1.25, -3.0

# setting key -> label, marker, colour, capsweep file, capsweep weighted model used for ln w_j, x dodge factor
SETTINGS = {
    "santander_lgbm": ("Santander, LightGBM", "o", ORANGE, "santander_capsweep.json", "S_lgbm_spw", 0.93),
    "santander_xgb": ("Santander, XGBoost", "s", BLUE, "santander_xgb_capsweep.json", "S_xgb_spw", 1.07),
    "instacart_lgbm": ("Instacart, LightGBM", "D", GRAY, "instacart_capsweep.json", "S_lgbm_spw", 1.06),
}
# dataset keys of the twin files -> setting keys (the MLP keys are absent on purpose)
TWIN_DATASET = {"santander": "santander_lgbm", "santander_xgb": "santander_xgb", "instacart": "instacart_lgbm"}
REQUIRED = ("setting", "arm", "start", "cap", "T", "eta", "y_median", "source_file", "source_key")


def _load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _at(obj, key: str):
    """Resolve a dotted key ("points.3.ratio_median", "start_control_full.xgb_c2.realized_share.W")."""
    for part in key.split("."):
        obj = obj[int(part)] if isinstance(obj, list) else obj[part]
    return obj


def _rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def setting_constants() -> dict:
    """T, eta and the median ln w_j of each setting, from its cap sweep (one value per setting, asserted)."""
    out = {}
    for key, (_, _, _, fname, model, _) in SETTINGS.items():
        models = _load(RES / fname)["models"]
        ts = {m["T"] for m in models.values()}
        etas = {m["eta"] for m in models.values()}
        lnws = {tuple(m["ln_w_per_label"]) for m in models.values()}
        assert len(ts) == len(etas) == len(lnws) == 1, f"{fname}: T, eta or ln w_j differ between models"
        lnw = np.asarray(models[model]["ln_w_per_label"], dtype=float)
        assert (lnw > 0).all(), f"{fname}: a label with ln w_j <= 0"
        # the median over labels of the per-label ceilings 2 T eta c / ln w_j is 2x times kappa = median(ln w) median(1/ln w)
        # (1 for an odd label count; with an even count the two middle values make it slightly above 1): drawn as 2x
        kappa = float(np.median(1.0 / lnw)) * float(np.median(lnw))
        assert 1.0 <= kappa < 1.0 + 1e-4, f"{fname}: kappa = {kappa}; the curve 2x would misstate the median label's ceiling"
        out[key] = {"T": ts.pop(), "eta": etas.pop(), "median_ln_w": float(np.median(lnw)), "kappa": kappa,
                    "ln_w_min": float(lnw.min()), "ln_w_max": float(lnw.max()), "n_labels": int(lnw.size),
                    "source": f"{_rel(RES / fname)}#models.{model}.ln_w_per_label"}
    return out


def _x(T, eta, cap, median_ln_w):
    return None if cap is None else T * eta * cap / median_ln_w


def _marker_from_block(block: dict, setting: str, arm: str, start: str, cap, const: dict, src: Path, key: str) -> dict:
    """One marker from a realized-share block (ratio_median, ratio_quartiles, ratio_per_label, n_labels...)."""
    y, q = block["ratio_median"], block["ratio_quartiles"]
    per = block.get("ratio_per_label")
    if per is not None:  # recompute from the per-label ratios where the file keeps them (not for 4000 labels)
        vals = np.array([v for v in per if v is not None], dtype=float)
        assert math.isclose(float(np.median(vals)), y, rel_tol=0, abs_tol=1e-12), f"{key}: median"
        qq = [float(np.percentile(vals, p)) for p in SPREAD_Q]
        assert all(math.isclose(a, b, rel_tol=0, abs_tol=1e-12) for a, b in zip(qq, q, strict=True)), f"{key}: quartiles"
    c = const[setting]
    return {
        "setting": setting, "arm": arm, "start": start, "cap": cap, "T": c["T"], "eta": c["eta"],
        "median_ln_w": c["median_ln_w"], "x": _x(c["T"], c["eta"], cap, c["median_ln_w"]),
        "y_median": y, "spread_quantiles": SPREAD_Q, "spread": list(q),
        "n_labels_with_ratio": block["n_labels_with_inner_cells"], "n_labels": block["n_labels"],
        "source_file": _rel(src), "source_key": key, "origin": "released",
    }


def released_markers(const: dict) -> tuple[list[dict], list[dict]]:
    markers, skipped = [], []
    f = RES / "twin_realized_shift.json"
    for i, p in enumerate(_load(f)["points"]):
        markers.append(_marker_from_block(p, TWIN_DATASET[p["dataset"]], "W", "default", p["cap"], const, f, f"points.{i}"))
    f = RES / "twin_realized_shift_uncapped.json"
    for i, p in enumerate(_load(f)["points"]):
        if p["dataset"] not in TWIN_DATASET:
            skipped.append({"source_file": _rel(f), "source_key": f"points.{i}", "reason": f"{p['dataset']}: MLP, no leaf step"})
            continue
        markers.append(_marker_from_block(p, TWIN_DATASET[p["dataset"]], "W", "default", None, const, f, f"points.{i}"))
    f = RES / "capsel_extra.json"
    sc = _load(f)["start_control_full"]
    blocks = [  # (block, setting, cap, arms drawn from it)
        ("lgbm_c2_released_pair", "santander_lgbm", 2.0, ("W0",)),
        ("lgbm_uncapped_released_pair", "santander_lgbm", None, ("W0",)),
        ("xgb_c2", "santander_xgb", 2.0, ("W", "W0")),
        ("xgb_uncapped", "santander_xgb", None, ("W", "W0")),
    ]
    for name, setting, cap, arms in blocks:
        for arm in arms:
            key = f"start_control_full.{name}.realized_share.{arm}"
            start = "weighted_prior" if arm == "W0" else "default"
            markers.append(_marker_from_block(_at(sc, key.split(".", 1)[1]), setting, arm, start, cap, const, f, key))
    skipped += [
        {"source_file": _rel(f), "source_key": f"start_control_full.{n}.realized_share.{a}",
         "reason": why}
        for n, a, why in (
            ("lgbm_c2_released_pair", "W", "the released pair's W is plotted from twin_realized_shift.json (same arrays)"),
            ("lgbm_uncapped_released_pair", "W", "the released pair's W is plotted from twin_realized_shift_uncapped.json (same arrays)"),
            ("lgbm_c2", "W", "a re-training of the plotted Santander LightGBM c = 2 configuration; the released pair is plotted"),
            ("lgbm_uncapped", "W", "a re-training of the plotted uncapped Santander LightGBM configuration; the released pair is plotted"),
            ("lgbm_c2", "W0", "the same W0 and twin arrays as lgbm_c2_released_pair (identical values); plotted once"),
            ("lgbm_uncapped", "W0", "the same W0 arrays as lgbm_uncapped_released_pair against a re-trained twin (same median and quartiles); the released-pair block is plotted"),
        )
    ]
    for fname, name, cap in (("instacart_start_control_c5.json", "lgbm_c5", 5.0), ("instacart_start_control.json", "lgbm_uncapped", None)):
        f = RES / fname
        sc = _load(f)["start_control_full"][name]["realized_share"]
        markers.append(_marker_from_block(sc["W0"], "instacart_lgbm", "W0", "weighted_prior", cap, const, f,
                                          f"start_control_full.{name}.realized_share.W0"))
        skipped.append({"source_file": _rel(f), "source_key": f"start_control_full.{name}.realized_share.W",
                        "reason": "the released pair's W is plotted from twin_realized_shift*.json (same arrays)"})
    # the skipped W blocks must be the plotted ones, value for value (one marker per configuration)
    _same = [
        ("capsel_extra.json", "start_control_full.lgbm_c2_released_pair.realized_share.W", "twin_realized_shift.json", ("santander", 2.0)),
        ("capsel_extra.json", "start_control_full.lgbm_uncapped_released_pair.realized_share.W", "twin_realized_shift_uncapped.json", ("santander", None)),
        ("instacart_start_control_c5.json", "start_control_full.lgbm_c5.realized_share.W", "twin_realized_shift.json", ("instacart", 5.0)),
        ("instacart_start_control.json", "start_control_full.lgbm_uncapped.realized_share.W", "twin_realized_shift_uncapped.json", ("instacart", None)),
    ]
    for fa, ka, fb, (ds, cap) in _same:
        a = _at(_load(RES / fa), ka)
        b = next(p for p in _load(RES / fb)["points"] if p["dataset"] == ds and p["cap"] == cap)
        assert a["ratio_median"] == b["ratio_median"] and a["ratio_quartiles"] == b["ratio_quartiles"], f"{fa}:{ka} != {fb}"
    sc = _load(RES / "capsel_extra.json")["start_control_full"]
    for retrained, released in (("lgbm_c2", "lgbm_c2_released_pair"), ("lgbm_uncapped", "lgbm_uncapped_released_pair")):
        a, b = sc[retrained]["realized_share"]["W0"], sc[released]["realized_share"]["W0"]
        assert a["ratio_median"] == b["ratio_median"] and a["ratio_quartiles"] == b["ratio_quartiles"], f"W0 of {retrained} != {released}"
    return markers, skipped


def extra_markers(path: Path, const: dict) -> list[dict]:
    doc = _load(path)
    out = []
    for i, m in enumerate(doc["markers"]):
        where = f"{path.name} marker {i}"
        missing = [k for k in REQUIRED if k not in m]
        assert not missing, f"{where}: missing {missing}"
        assert m["setting"] in SETTINGS, f"{where}: setting {m['setting']!r} is not one of {sorted(SETTINGS)}"
        assert m["start"] in ("default", "weighted_prior"), f"{where}: start must be 'default' or 'weighted_prior'"
        assert m["cap"] is None or m["cap"] > 0, f"{where}: cap must be positive or null"
        c = const[m["setting"]]
        x = _x(m["T"], m["eta"], m["cap"], c["median_ln_w"])
        if m.get("median_ln_w") is not None:
            assert math.isclose(m["median_ln_w"], c["median_ln_w"], rel_tol=1e-9), f"{where}: median_ln_w differs from the setting's"
        if m.get("x") is not None or x is not None:
            assert m.get("x") is None or math.isclose(m["x"], x, rel_tol=1e-6), f"{where}: x = {m.get('x')} but T*eta*c/median ln w_j = {x}"
        if "spread" in m and m["spread"] is not None:
            assert list(m.get("spread_quantiles", [])) == SPREAD_Q, f"{where}: spread_quantiles must be {SPREAD_Q}"
            assert len(m["spread"]) == 2 and m["spread"][0] <= m["y_median"] <= m["spread"][1], f"{where}: spread must bracket y_median"
        src = (ROOT / m["source_file"]) if not Path(m["source_file"]).is_absolute() else Path(m["source_file"])
        verified = False
        if src.exists() and src.suffix == ".json":
            try:
                blk = _at(_load(src), m["source_key"])
            except (KeyError, IndexError, ValueError, TypeError):
                blk = None
            if isinstance(blk, dict) and "ratio_median" in blk:
                assert math.isclose(blk["ratio_median"], m["y_median"], abs_tol=1e-12), f"{where}: y_median differs from {m['source_file']}"
                if m.get("spread") is not None and blk.get("ratio_quartiles") is not None:
                    assert all(math.isclose(a, b, abs_tol=1e-12) for a, b in zip(blk["ratio_quartiles"], m["spread"], strict=True)), f"{where}: spread differs"
                verified = True
        print(f"extra marker {i}: {m['setting']} {m['arm']} cap={m['cap']} T={m['T']}: "
              + ("checked against its source" if verified else "source not checked (file or key not resolvable here)"))
        out.append({**m, "median_ln_w": c["median_ln_w"], "x": x,
                    "spread_quantiles": SPREAD_Q if m.get("spread") is not None else None,
                    "spread": m.get("spread"), "origin": f"extra: {path.name}", "source_checked": verified})
    return out


def draw(markers: list[dict], out_dir: Path) -> dict:
    """Draw the map; returns every number printed in the figure."""
    ys = [m["y_median"] for m in markers]
    ylo = min(YLO_DEFAULT, max(YLO_FLOOR, min(ys) - 0.2))
    yhi = max(YHI_DEFAULT, max(ys) + 0.2)
    plt.rcParams.update({"font.size": FS, "pdf.fonttype": 42, "ps.fonttype": 42, "axes.linewidth": 0.6,
                         "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.minor.width": 0.4})
    W_IN, H_IN = 4.8, 3.6 / 2.54
    fig = plt.figure(figsize=(W_IN, H_IN))
    left, bottom, top = 0.108, 0.215, 0.975
    main_w, gap, unc_w = 0.690, 0.018, 0.178
    ax = fig.add_axes([left, bottom, main_w, top - bottom])
    au = fig.add_axes([left + main_w + gap, bottom, unc_w, top - bottom], sharey=ax)
    UNCX = {"santander_lgbm": -0.80, "santander_xgb": -0.20, "instacart_lgbm": 0.35}  # W at the value, W0 to its right
    W0_OFF, STACK_CAPPED, STACK_UNCAPPED = 0.30, 1.08, 0.12
    # drawn positions: the setting's dodge; a marker that would land on an earlier one of the same setting and start
    # (an extra marker at a released budget) moves one more step sideways per marker already there
    seen: dict = {}
    for m in markers:
        k = (m["setting"], m["start"], None if m["x"] is None else round(m["x"], 9))
        n = seen[k] = seen.get(k, -1) + 1
        if m["cap"] is not None:
            m["x_drawn"] = m["x"] * SETTINGS[m["setting"]][5] * STACK_CAPPED**n
        else:
            m["x_drawn"] = UNCX[m["setting"]] + (W0_OFF if m["start"] == "weighted_prior" else 0.0) + STACK_UNCAPPED * n
    xs = [m["x_drawn"] for m in markers if m["cap"] is not None]
    XLO, XHI = min(0.088, min(xs) / 1.25), max(2.75, max(xs) * 1.25)
    for a in (ax, au):
        a.axhspan(1 - BAND, 1 + BAND, color=GRAY, alpha=0.16, lw=0, zorder=0)
        a.axhline(1.0, color=INK, lw=0.6, ls=":", zorder=1)
        a.axhline(0.0, color=GRAY, lw=0.6, zorder=1)
        a.set_ylim(ylo, yhi)
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
        a.tick_params(labelsize=FS, length=2.5, pad=1.5)
    ax.set_xscale("log")
    ax.set_xlim(XLO, XHI)
    xt = [t for t in (0.02, 0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20) if XLO <= t <= XHI]
    ax.set_xticks(xt, [f"{t:g}" for t in xt])
    ax.tick_params(axis="x", which="minor", length=1.5)
    step = 0.5 if yhi - ylo <= 3.0 else 1.0
    yt = np.arange(math.ceil(ylo / step) * step, yhi + 1e-9, step)
    ax.set_yticks(yt, [f"{t:g}".replace("-", "−") for t in yt + 0.0])
    au.set_xlim(-1.1, 1.2)
    au.set_xticks([0.0], ["no cap"])
    au.tick_params(axis="x", length=0)
    au.tick_params(axis="y", left=False, labelleft=False)
    au.spines["left"].set_visible(False)
    cx = np.geomspace(XLO, min(XHI, yhi / CEILING_SLOPE), 200)
    ax.plot(cx, CEILING_SLOPE * cx, color=INK, lw=0.7, ls=(0, (3, 2)), zorder=1)

    printed = {"band": f"1 ± {BAND:g}", "ceiling": f"y = {CEILING_SLOPE:g}x (default start)", "clipped": [], "yrange": [ylo, yhi]}
    marker_size = 20
    for m in markers:
        _, shape, col, *_ = SETTINGS[m["setting"]]
        a = ax if m["cap"] is not None else au
        xx = m["x_drawn"]
        yy = min(max(m["y_median"], ylo + 0.05), yhi - 0.05)
        median_clipped = yy != m["y_median"]
        if m.get("spread") is not None:
            lo, hi = m["spread"]
            blo, bhi = max(lo, ylo), min(hi, yhi)
            a.plot([xx, xx], [blo, bhi], color=col, lw=0.8, alpha=0.7, zorder=3, solid_capstyle="butt")
            for end, lim, sgn in ((lo, ylo, -1), (hi, yhi, 1)):
                if (sgn < 0 and end < lim) or (sgn > 0 and end > lim):  # the bar runs off the axis: arrow + value
                    a.annotate("", xy=(xx, lim), xytext=(0, -sgn * 7), textcoords="offset points",
                               arrowprops=dict(arrowstyle="-|>", color=col, lw=0.8, mutation_scale=5, shrinkA=0, shrinkB=0), zorder=3)
                    txt = f"{end:.1f}".replace("-", "−")
                    left_side = (a is au and xx < 0.0) or median_clipped  # a clipped median writes its value on the right
                    a.annotate(txt, xy=(xx, lim), xytext=(-2.5 if left_side else 2.5, -sgn * 0.5), textcoords="offset points",
                               ha="right" if left_side else "left", va="bottom" if sgn < 0 else "top", fontsize=FS, color=col)
                    printed["clipped"].append({"setting": m["setting"], "arm": m["arm"], "cap": m["cap"], "which": "spread end", "value": end, "text": txt})
        kw = dict(marker=shape, s=marker_size if shape != "D" else marker_size * 0.8, zorder=4, linewidths=0.9)
        if m["start"] == "weighted_prior":
            a.scatter([xx], [yy], facecolors="white", edgecolors=col, **kw)
        else:
            a.scatter([xx], [yy], color=col, edgecolors=col, **kw)
        if median_clipped:  # a median beyond the floor: at the edge, value written beside it in the series colour
            txt = f"{m['y_median']:.1f}".replace("-", "−")
            a.annotate(txt, xy=(xx, yy), xytext=(4, 0), textcoords="offset points", ha="left", va="center", fontsize=FS, color=col)
            printed["clipped"].append({"setting": m["setting"], "arm": m["arm"], "cap": m["cap"], "which": "median", "value": m["y_median"], "text": txt})

    # in-axes label: the meaning of 0 (the ceiling is named in the legend); set on two lines so that it ends left of the start
    # key (B7.9 release audit S1: on one line its last word ran into the key's "W: default start"); same words, same place
    ax.text(0.095, -0.06, "below 0: shifted\nthe wrong way", ha="left", va="top", fontsize=FS, color=INK, linespacing=1.0)
    ax.set_xlabel("step budget $T\\eta c$ / median $\\ln w_j$ (log scale)", fontsize=FS, labelpad=1)
    # two short lines, each shorter than the 3.6 cm panel (round 4, G2: the longer label was clipped at the top edge)
    ax.set_ylabel("realized share $r_j$\n(median over labels)", fontsize=FS, labelpad=1, linespacing=1.1)

    # two compact key blocks inside the axes, one on each side of the dashed line: the settings (left, under the zero
    # line) and the start and the band (right, bottom); the threshold label sits at the foot of the dashed line
    y_axes = lambda y: (y - ylo) / (yhi - ylo)  # noqa: E731
    shapes = [Line2D([], [], ls="", marker=SETTINGS[k][1], color=SETTINGS[k][2], ms=4.0 if SETTINGS[k][1] != "D" else 3.6,
                     label=SETTINGS[k][0]) for k in SETTINGS]
    starts = [
        Line2D([], [], ls="", marker="o", color=INK, ms=4.0, label="W: default start"),
        Line2D([], [], ls="", marker="o", mfc="white", mec=INK, ms=4.0, label="W0: weighted-prior start"),
        Patch(facecolor=GRAY, alpha=0.16, edgecolor="none", label=f"promise kept: 1 ± {BAND:g}"),
        Line2D([], [], color=INK, lw=0.7, ls=(0, (3, 2)), label="W's ceiling (Theorem 1(b)): $y=2x$"),
    ]
    common = dict(fontsize=FS, frameon=False, handletextpad=0.3, labelspacing=0.2, borderpad=0.1, borderaxespad=0.15,
                  handlelength=1.0)
    # the settings key at the lower left, the "below 0" note under the zero line at the left, the start key at the lower
    # right: three blocks that do not touch (reviewers saw the note and the start key touch). The settings key's rows are
    # packed (labelspacing 0) so that the two-line note clears its first row (B7.9 release audit S1; measured in points)
    leg1 = ax.legend(handles=shapes, loc="lower left", bbox_to_anchor=(0.0, 0.0), **{**common, "labelspacing": 0.0})
    ax.add_artist(leg1)
    ax.legend(handles=starts, loc="lower right", bbox_to_anchor=(1.0, 0.0), **common)

    out_dir.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(out_dir / f"{STEM}.{ext}", dpi=300, metadata={"CreationDate": None} if ext == "pdf" else {})
    plt.close(fig)
    return printed


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--extra-markers", type=Path, default=None, help="JSON {'markers': [...]} of extra markers (default: none)")
    ap.add_argument("--out-dir", type=Path, default=OUT, help=f"output directory (default {OUT})")
    args = ap.parse_args()
    const = setting_constants()
    markers, skipped = released_markers(const)
    if args.extra_markers is not None:
        ex = extra_markers(args.extra_markers, const)
        for e in ex:
            same = [m for m in markers if m["setting"] == e["setting"] and m["start"] == e["start"] and m["x"] == e["x"]]
            if same:
                print(f"note: an extra {e['setting']} {e['arm']} marker sits at the x of a plotted one (cap={e['cap']}, T={e['T']})")
        markers += ex
    printed = draw(markers, args.out_dir)
    n_open = sum(1 for m in markers if m["start"] == "weighted_prior")
    sidecar = {
        "figure": f"{STEM}.pdf",
        "definition": {
            "y_median": "median over labels of r_j = median over the test cells strictly inside (0,1) in both arms of (logit p_arm - logit p_twin) / ln w_j; twin = the unweighted arm with the same cap",
            "spread": f"percentiles {SPREAD_Q} of r_j over the labels with inner cells (numpy linear interpolation); a spread over labels, not an uncertainty",
            "x": "T * eta * cap / median_j ln w_j of the setting; null = uncapped (drawn in the 'no cap' band)",
            "x_drawn": "x times the setting's dodge factor (capped), or the position in the 'no cap' band; one more step per earlier marker of the same setting, start and x",
            "one_run": "every marker is one trained run",
        },
        "settings": {k: {**v, "label": SETTINGS[k][0], "marker": SETTINGS[k][1], "colour": SETTINGS[k][2], "dodge": SETTINGS[k][5]} for k, v in const.items()},
        "printed": {**printed, "n_markers": len(markers), "n_filled": len(markers) - n_open, "n_open": n_open,
                    "n_capped": sum(1 for m in markers if m["cap"] is not None), "n_uncapped": sum(1 for m in markers if m["cap"] is None)},
        "markers": markers,
        "not_plotted": skipped,
    }
    with open(args.out_dir / f"{STEM}.json", "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(sidecar, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {args.out_dir / (STEM + '.pdf')} (+ .png, .json): {len(markers)} markers, {len(markers) - n_open} filled, {n_open} open")
    for k, c in const.items():
        print(f"  {k}: T={c['T']} eta={c['eta']} median ln w_j={c['median_ln_w']:.4f} over {c['n_labels']} labels")
    print(f"  band 1 +/- {BAND:g}; ceiling y = {CEILING_SLOPE:g}x from the default start (Theorem 1(b), median label); y range {printed['yrange']}")
    for m in markers:
        if m["x"] is not None and m["start"] == "default":
            assert m["y_median"] <= CEILING_SLOPE * m["x"] + 1e-12, f"{m['setting']} {m['arm']} cap={m['cap']}: above the Theorem 1(b) ceiling"
    print("  every default-start capped marker lies on or below the ceiling")
    for c in printed["clipped"]:
        print(f"  clipped {c['which']}: {c['setting']} {c['arm']} cap={c['cap']} value {c['value']:.4f} printed as {c['text'].replace(chr(0x2212), '-')}")
    for m in markers:
        xs = "no cap" if m["x"] is None else f"x={m['x']:.4f}"
        sp = "" if m.get("spread") is None else f" spread [{m['spread'][0]:+.3f}, {m['spread'][1]:+.3f}]"
        print(f"  {m['setting']:15s} {m['arm']:2s} cap={str(m['cap']):5s} {xs:10s} y={m['y_median']:+.4f}{sp}  {m['source_file'].rsplit('/', 1)[-1]}#{m['source_key']}")


if __name__ == "__main__":
    main()
