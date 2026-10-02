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

--plain (candidate B9's Figure 2; float review fig2.md) reads the same released markers and writes
<out-dir>/fig_configmap_plain.pdf (+ .png, + .json) instead; the default layout above is then not written.
  panels  Santander and Instacart side by side; each a capped axes plus a narrow "no cap" column, y shared.
  x       the leaf-step cap c itself (log scale, ticks at the design caps 0.3, 0.7, 1, 2, 5); the normalized step budget
          T*eta*c / median ln w_j stays in the sidecar as x_budget. Santander LightGBM sits at c*0.93 and XGBoost at
          c*1.07 (dodge); Instacart is not dodged.
  y       as above (median over labels of r_j; bar = its 25th to 75th percentiles over labels).
  colour  the start, as in Figure 1: orange = W (default start), blue = W0 (weighted prior).
  shape   the learner: circle = LightGBM, square = XGBoost (shape key at the top left of each panel).
  dashed  Theorem 1(b)'s ceiling for the median label, y = (2 T eta / median ln w_j) * c per panel, up to y = 1.
  no band. The uncapped default-start rankers are not drawn: they store part of their scores at exactly 1.0, so r_j is
          censored (Definition 1); the column says "W: saturated", and the sidecar keeps their values with
          "drawn": false and their saturation shares, which are asserted against the macros nSsatOne, nIStieCellsExactOne
          and nXSsatOne of figures/numbers.tex. Every drawn marker stores no score at 1.0 (asserted), and the drawn values
          the text quotes are asserted against their macros too. Layout (text inside the figure and its axes, no text
          on a marker, a bar or a line it does not label, every font >= 6.5 pt) is asserted in the renderer.
  --extra-markers is not accepted with --plain.
Usage:  python publications/shared/make_fig_configmap.py [--extra-markers PATH] [--out-dir DIR]
        python publications/shared/make_fig_configmap.py --plain [--out-dir DIR]
"""

from __future__ import annotations

import argparse
import json
import math
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from matplotlib.text import Text  # noqa: E402
from matplotlib.ticker import NullLocator  # noqa: E402
from matplotlib.transforms import Bbox  # noqa: E402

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


# ---------------------------------------------------------------------------------------------------------------------
# --plain: candidate B9's Figure 2 (float review fig2.md). The released markers above, drawn per dataset against the cap,
# coloured by start as in Figure 1; the uncapped default-start rankers are censored and not drawn.
PLAIN_STEM = "fig_configmap_plain"
NUMBERS_TEX = HERE / "figures" / "numbers.tex"  # the macros the text prints; read here, never typed
START_COLOUR = {"default": ORANGE, "weighted_prior": BLUE}  # Figure 1's code (scripts/make_fig_forest.py)
START_KEY = {"default": "W: default start", "weighted_prior": "W0: weighted prior"}
CEILING_KEY = "W's ceiling (Theorem 1(b))"
# setting key -> marker shape (the learner), panel index, x factor at a cap (sideways dodge), x in the no-cap column
PLAIN_SETTINGS = {  # dodge 0.91/1.10: at 0.93/1.07 the circle and the square of one cap touched (4.5 pt apart, 4.5 pt wide)
    "santander_lgbm": ("o", 0, 0.91, -0.3),
    "santander_xgb": ("s", 0, 1.10, 0.3),
    "instacart_lgbm": ("o", 1, 1.0, 0.0),
}
# panel -> name, shape key (top left of the capped axes), [left, width] of the capped axes and of the no-cap column
PLAIN_PANELS = (
    ("Santander", "Santander:  \u25cf LightGBM  \u25a0 XGBoost", (0.078, 0.318), (0.404, 0.105)),
    ("Instacart", "Instacart:  \u25cf LightGBM", (0.544, 0.318), (0.870, 0.105)),
)
PLAIN_W_IN, PLAIN_H_IN = 4.80, 2.90 / 2.54  # full LNCS text width (12.19 cm) by 2.90 cm, placed at its own size
PLAIN_BOTTOM, PLAIN_TOP = 0.255, 0.985  # axes, figure fraction (0.225 put the "c = 0.3" labels on the key row)
YLO, YHI = -0.05, 1.20
XLIM = (0.22, 7.0)  # cap c, log scale
CAP_TICKS = (0.3, 0.7, 1, 2, 5)  # the design caps of Section 3
MARKER_S, MARKER_EDGE = 20, 0.4  # scatter area (pt^2) and its white edge (pt)
FS_MIN = 6.5  # no font below this, in pt at print size
# uncapped default-start rankers: censored, not drawn; their share of scores at exactly 1.0 (in %) must print as the macro
SATURATED = {"santander_lgbm": "nSsatOne", "instacart_lgbm": "nIStieCellsExactOne", "santander_xgb": "nXSsatOne"}
NOT_DRAWN_WHY = ("uncapped default start: the ranker stores {pct}% of its test scores at exactly 1.0, so r_j is censored "
                 "(Definition 1) and its median over the unsaturated cells is selection-affected; the no-cap column "
                 "notes 'W: saturated' instead")


def _macros(path: Path = NUMBERS_TEX) -> dict[str, list[str]]:
    """name -> bodies of every one-level newcommand in numbers.tex."""
    out: dict[str, list[str]] = {}
    for name, body in re.findall(r"\\newcommand\{\\([A-Za-z]+)\}\{([^{}]*)\}", path.read_text(encoding="utf-8")):
        out.setdefault(name, []).append(body)
    return out


def _macro(macros: dict, name: str) -> str:
    bodies = macros.get(name, [])
    assert len(bodies) == 1, f"{NUMBERS_TEX.name}: macro {name} defined {len(bodies)} times"
    return bodies[0]


def _saturation(m: dict) -> float:
    """The arm's share of test scores stored at exactly 1.0, read next to the block the marker comes from."""
    doc = _load(ROOT / m["source_file"])
    if m["source_key"].startswith("points."):  # twin_realized_shift*.json: the weighted arm, W from the default start
        assert m["arm"] == "W", f"{m['source_key']}: a twin-file point is a default-start W"
        return float(_at(doc, m["source_key"])["weighted_saturation_frac_exact_1"])
    head, arm = m["source_key"].rsplit(".realized_share.", 1)
    assert arm == m["arm"], f"{m['source_key']}: arm {m['arm']}"
    return float(_at(doc, f"{head}.saturation_frac_exact_1.{arm}"))


def plain_slopes(const: dict) -> dict:
    """Theorem 1(b)'s ceiling for the median label, y = (2 T eta / median ln w_j) * c: one slope per setting and panel."""
    per_setting = {k: 2.0 * c["T"] * c["eta"] / c["median_ln_w"] for k, c in const.items()}
    per_panel = {}
    for k, s in per_setting.items():
        name = PLAIN_PANELS[PLAIN_SETTINGS[k][1]][0]
        assert name not in per_panel or math.isclose(per_panel[name], s, rel_tol=1e-12), f"{name}: two ceilings in one panel"
        per_panel[name] = s
    return {"setting": per_setting, "panel": per_panel}


def plain_markers(markers: list[dict], slopes: dict, macros: dict) -> tuple[list[dict], dict]:
    """The released markers with the plain layout's fields; asserts the values the text prints against their macros."""
    assert all(m["origin"] == "released" for m in markers), "--plain draws the released markers only"
    out, checks = [], {}
    for m in markers:
        _, panel, dodge, x_uncapped = PLAIN_SETTINGS[m["setting"]]
        p = {("x_budget" if k == "x" else k): v for k, v in m.items()}  # plot x is the cap; the budget stays as data
        sat = _saturation(m)
        p.update(panel=PLAIN_PANELS[panel][0], saturation_frac_exact_1=sat,
                 drawn=not (m["start"] == "default" and m["cap"] is None))
        if p["drawn"]:
            assert sat == 0.0, f"{m['setting']} {m['arm']} cap={m['cap']}: {sat} of its scores at 1.0, yet drawn"
            p["x_drawn"] = x_uncapped if m["cap"] is None else m["cap"] * dodge
            lo, hi = m["spread"]
            assert YLO <= lo <= m["y_median"] <= hi <= YHI, f"{m['setting']} {m['arm']} cap={m['cap']}: outside [{YLO}, {YHI}]"
        else:
            name = SATURATED[m["setting"]]
            pct = f"{100.0 * sat:.1f}"
            assert pct == _macro(macros, name), f"{m['setting']} uncapped W: {pct}% at 1.0, but {name} = {_macro(macros, name)}"
            checks[name] = {"value": sat, "printed": pct, "macro": _macro(macros, name)}
            p.update(x_drawn=None, not_drawn=NOT_DRAWN_WHY.format(pct=pct))
        out.append(p)
    assert sorted(p["setting"] for p in out if not p["drawn"]) == sorted(SATURATED), "the censored markers are not the three uncapped W"
    for p in out:  # Theorem 1(b) from the default start: y <= 2 T eta c / median ln w_j (the same inequality as y <= 2x)
        if p["drawn"] and p["start"] == "default":
            assert p["y_median"] <= slopes["setting"][p["setting"]] * p["cap"] + 1e-12, f"{p['setting']} cap={p['cap']}: above the ceiling"

    def y(setting: str, start: str, cap):
        (v,) = [p["y_median"] for p in out if p["drawn"] and (p["setting"], p["start"], p["cap"]) == (setting, start, cap)]
        return v

    s_w = [p for p in out if p["drawn"] and p["panel"] == "Santander" and p["start"] == "default"]
    lo_w, hi_w = min(s_w, key=lambda p: p["y_median"]), max(s_w, key=lambda p: p["y_median"])
    assert (lo_w["cap"], hi_w["cap"]) == (0.3, 5.0), "the text quotes Santander's lowest share at c = 0.3 and its highest at c = 5"
    drawn_values = {  # the drawn values Section 4 prints (2 decimals)
        "nSratioCapMin": lo_w["y_median"], "nSratioCapMax": hi_w["y_median"],
        "nSmdsFiveTwinRatio": y("santander_lgbm", "default", 5.0), "nXSmdsFiveTwinRatio": y("santander_xgb", "default", 5.0),
        "nISmdsPointThreeTwinRatio": y("instacart_lgbm", "default", 0.3), "nISmdsOneTwinRatio": y("instacart_lgbm", "default", 1.0),
        "nISmdsFiveTwinRatio": y("instacart_lgbm", "default", 5.0),
        "nStartWzeroRatioTwoLgbm": y("santander_lgbm", "weighted_prior", 2.0),
        "nStartWzeroRatioUncLgbm": y("santander_lgbm", "weighted_prior", None),
        "nStartWzeroRatioTwoXgb": y("santander_xgb", "weighted_prior", 2.0),
        "nStartWzeroRatioUncXgb": y("santander_xgb", "weighted_prior", None),
        "nStartWzeroRatioFiveIc": y("instacart_lgbm", "weighted_prior", 5.0),
        "nStartWzeroRatioUncIc": y("instacart_lgbm", "weighted_prior", None),
    }
    for name, v in drawn_values.items():
        assert f"{v:.2f}" == _macro(macros, name), f"{name} = {_macro(macros, name)}, but the drawn value is {v}"
        checks[name] = {"value": v, "printed": f"{v:.2f}", "macro": _macro(macros, name)}
    return out, checks


def _plain_layout(fig, axes: list, placed: list, texts: dict, key, slopes: dict) -> dict:
    """Measure the drawn figure in the renderer: every text inside the figure and >= FS_MIN pt; the shape keys, the notes and
    'full promise' inside their axes and clear of every marker, bar and ceiling; tick labels, y label and key apart."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    pt = fig.dpi / 72.0  # display units per point

    def inside(bb, outer) -> bool:
        return bb.x0 >= outer.x0 and bb.x1 <= outer.x1 and bb.y0 >= outer.y0 and bb.y1 <= outer.y1

    def apart(bb, boxes) -> float:
        """The smallest gap in pt between bb and the boxes (negative: they overlap)."""
        gaps = []
        for b in boxes:
            dx, dy = max(b.x0 - bb.x1, bb.x0 - b.x1), max(b.y0 - bb.y1, bb.y0 - b.y1)
            gaps.append(float(max(dx, dy) / pt))
        return min(gaps) if gaps else math.inf

    shown = [t for t in fig.findobj(Text) if t.get_visible() and t.get_text().strip()]
    for t in shown:
        assert t.get_fontsize() >= FS_MIN, f"{t.get_text()!r}: {t.get_fontsize()} pt"
        # mathtext sets a sub- or superscript at 0.7 of the font size, below FS_MIN at FS = 7
        assert not re.search(r"\$[^$]*[_^][^$]*\$", t.get_text()), f"{t.get_text()!r}: a math sub/superscript prints below {FS_MIN} pt"
        assert inside(t.get_window_extent(r), fig.bbox), f"{t.get_text()!r} runs off the figure"
    marks: dict = {a: [] for pair in axes for a in pair}
    for m, a in placed:
        cx, cy = a.transData.transform((m["x_drawn"], m["y_median"]))
        rad = (math.sqrt(MARKER_S) + MARKER_EDGE) / 2.0 * pt
        marks[a].append(Bbox.from_extents(cx - rad, cy - rad, cx + rad, cy + rad))
        (bx, blo), (_, bhi) = a.transData.transform([(m["x_drawn"], m["spread"][0]), (m["x_drawn"], m["spread"][1])])
        marks[a].append(Bbox.from_extents(bx - 0.4 * pt, blo, bx + 0.4 * pt, bhi))
    lines: dict = {a: [] for pair in axes for a in pair}
    for pi, (ac, _) in enumerate(axes):
        k = slopes["panel"][PLAIN_PANELS[pi][0]]
        cx = np.geomspace(XLIM[0], 1.0 / k, 400)
        lines[ac] += [Bbox.from_extents(x - 0.35 * pt, y - 0.35 * pt, x + 0.35 * pt, y + 0.35 * pt)
                      for x, y in ac.transData.transform(np.column_stack([cx, k * cx]))]
    for pair in axes:
        for a in pair:  # the dotted full-promise line and the zero line, across the axes
            for yy, half in ((1.0, 0.3), (0.0, 0.3)):
                y_disp = a.transData.transform((1.0 if a.get_xscale() == "log" else 0.0, yy))[1]
                lines[a].append(Bbox.from_extents(a.bbox.x0, y_disp - half * pt, a.bbox.x1, y_disp + half * pt))
    gaps = {}
    for pi, (ac, au) in enumerate(axes):
        name = PLAIN_PANELS[pi][0]
        panel = Bbox.union([ac.bbox, au.bbox])  # the dataset panel: its capped axes and its no-cap column
        for tag, t, box, parts in ((f"shape key {name}", texts[f"title_{name}"], panel, (ac, au)),
                                   (f"note {name}", texts[f"note_{name}"], au.bbox, (au,))):
            bb = t.get_window_extent(r)
            assert inside(bb, box), f"{tag} ({t.get_text()!r}) does not fit inside its {'panel' if len(parts) > 1 else 'column'}"
            g = min(min(apart(bb, marks[a]), apart(bb, lines[a])) for a in parts)
            assert g > 0.0, f"{tag} ({t.get_text()!r}) touches a marker, a bar or a line"
            gaps[tag] = {"clear_of_marks_and_lines_pt": round(g, 2), "width_pt": round(float(bb.width / pt), 2),
                         "room_pt": round(float(box.width / pt), 2)}
    ac0 = axes[0][0]
    bb = texts["full_promise"].get_window_extent(r)
    assert inside(bb, ac0.bbox), "'full promise' does not fit inside the Santander axes"
    g_promise = apart(bb, marks[ac0] + lines[ac0])
    assert g_promise > 0.0, "'full promise' touches a marker, a bar or a line"
    gaps["full promise"] = {"clear_of_marks_and_lines_pt": round(g_promise, 2)}
    ticks = [t for pair in axes for a in pair for t in a.get_xticklabels() + a.get_yticklabels()
             if t.get_visible() and t.get_text().strip()]
    tbb = [t.get_window_extent(r) for t in ticks]
    for i in range(len(tbb)):
        for j in range(i + 1, len(tbb)):
            assert apart(tbb[i], [tbb[j]]) > 0.0, f"tick labels {ticks[i].get_text()!r} and {ticks[j].get_text()!r} touch"
    kb = key.get_window_extent(r)
    assert inside(kb, fig.bbox), "the key runs off the figure"
    ylab = ac0.yaxis.label.get_window_extent(r)
    g_key = apart(kb, tbb + [ylab])
    assert g_key > 0.0, "the key touches a tick label or the y label"
    g_ylab = apart(ylab, tbb)
    assert g_ylab > 0.0, "the y label touches a tick label"
    gaps["key"] = {"clear_of_tick_labels_and_y_label_pt": round(g_key, 2), "width_cm": round(float(kb.width / pt * 2.54 / 72), 2)}
    gaps["y label"] = {"clear_of_tick_labels_pt": round(g_ylab, 2)}
    gaps["fonts_pt"] = sorted({float(t.get_fontsize()) for t in shown})
    return gaps


def draw_plain(markers: list[dict], slopes: dict, out_dir: Path) -> dict:
    """Draw the plain layout; returns every text the figure prints and the measured layout."""
    plt.rcParams.update({"font.size": FS, "pdf.fonttype": 42, "ps.fonttype": 42, "axes.linewidth": 0.6,
                         "xtick.major.width": 0.6, "ytick.major.width": 0.6, "ytick.minor.width": 0.4})
    fig = plt.figure(figsize=(PLAIN_W_IN, PLAIN_H_IN))
    height = PLAIN_TOP - PLAIN_BOTTOM
    axes, first = [], None
    for _name, _title, (lc, wc), (lu, wu) in PLAIN_PANELS:
        ac = fig.add_axes([lc, PLAIN_BOTTOM, wc, height], sharey=first)
        first = first or ac
        au = fig.add_axes([lu, PLAIN_BOTTOM, wu, height], sharey=first)
        axes.append((ac, au))
    for ac, au in axes:
        for a in (ac, au):
            a.axhline(1.0, color=INK, lw=0.6, ls=":", zorder=1)
            a.axhline(0.0, color=GRAY, lw=0.6, zorder=1)
            for s in ("top", "right"):
                a.spines[s].set_visible(False)
            a.tick_params(labelsize=FS, length=2.5, pad=1.5)
            a.tick_params(which="minor", length=1.5)
        ac.set_xscale("log")
        ac.set_xlim(*XLIM)
        ac.set_xticks(CAP_TICKS, [("$c$ = " if i == 0 else "") + f"{t:g}" for i, t in enumerate(CAP_TICKS)])
        ac.xaxis.set_minor_locator(NullLocator())
        au.set_xlim(-1.0, 1.0)
        au.set_xticks([0.0], ["no cap"])
        au.tick_params(axis="x", length=0)
        au.tick_params(axis="y", which="both", left=False, labelleft=False)
        au.spines["left"].set_visible(False)
    first.set_ylim(YLO, YHI)
    first.set_yticks([0.0, 0.5, 1.0], ["0", "0.5", "1"])
    first.set_yticks([0.25, 0.75], minor=True)
    axes[1][0].tick_params(axis="y", which="both", labelleft=False)
    # no symbol: in "$r_j$" the subscript printed at 0.7 x 7 = 4.9 pt (below FS_MIN); the caption names r_j
    first.set_ylabel("realized share", fontsize=FS, labelpad=1)
    for pi, (ac, _) in enumerate(axes):  # Theorem 1(b) for the median label, from c = 0.22 up to the full-promise line
        k = slopes["panel"][PLAIN_PANELS[pi][0]]
        cx = np.geomspace(XLIM[0], 1.0 / k, 200)
        ac.plot(cx, k * cx, color=INK, lw=0.7, ls=(0, (3, 2)), zorder=2)
    placed = []
    for m in markers:
        if not m["drawn"]:
            continue
        shape, pi, *_ = PLAIN_SETTINGS[m["setting"]]
        a = axes[pi][0 if m["cap"] is not None else 1]
        col = START_COLOUR[m["start"]]
        x = m["x_drawn"]
        a.plot([x, x], m["spread"], color=col, lw=0.8, alpha=0.6, zorder=3, solid_capstyle="butt")
        a.scatter([x], [m["y_median"]], marker=shape, s=MARKER_S, facecolors=col, edgecolors="white",
                  linewidths=MARKER_EDGE, zorder=4)
        placed.append((m, a))
    texts = {}
    for (name, title, (lc, wc), _), (ac, au) in zip(PLAIN_PANELS, axes, strict=True):
        # the dataset's header and shape key, over its capped axes and its no-cap column (a figure text, drawn above both
        # axes: as an axes text the Santander key ran under the no-cap column, 129 pt in a 110 pt axes)
        texts[f"title_{name}"] = fig.text(lc + 0.015 * wc, PLAIN_TOP, title, ha="left", va="top", fontsize=FS, color=INK)
        texts[f"note_{name}"] = au.text(0.0, 0.40, "W:\nsaturated", ha="center", va="center", fontsize=FS, color=ORANGE,
                                        linespacing=1.0)
    ac0 = axes[0][0]
    texts["full_promise"] = ac0.annotate("full promise", xy=(0.015, 1.0), xycoords=ac0.get_yaxis_transform(), xytext=(0, -1.5),
                                         textcoords="offset points", ha="left", va="top", fontsize=FS, color=INK)
    handles = [Line2D([], [], ls="", marker="o", ms=math.sqrt(MARKER_S), mfc=START_COLOUR[s], mec="white", mew=MARKER_EDGE,
                      label=START_KEY[s]) for s in ("default", "weighted_prior")]
    handles.append(Line2D([], [], color=INK, lw=0.7, ls=(0, (3, 2)), label=CEILING_KEY))
    key = fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.0), ncol=3, frameon=False, fontsize=FS,
                     borderaxespad=0.0, borderpad=0.0, handlelength=1.6, handletextpad=0.4, columnspacing=1.6)
    layout = _plain_layout(fig, axes, placed, texts, key, slopes)
    out_dir.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(out_dir / f"{PLAIN_STEM}.{ext}", dpi=300, metadata={"CreationDate": None} if ext == "pdf" else {})
    plt.close(fig)
    return {
        "figure_cm": [round(PLAIN_W_IN * 2.54, 2), round(PLAIN_H_IN * 2.54, 2)], "font_pt": FS,
        "x_ticks": [t.get_text() for t in axes[0][0].get_xticklabels()], "x_ticks_no_cap": ["no cap"],
        "y_ticks": ["0", "0.5", "1"], "y_ticks_minor_unlabelled": [0.25, 0.75], "y_range": [YLO, YHI], "x_range_cap": list(XLIM),
        "y_label": first.get_ylabel(), "texts": {k: t.get_text() for k, t in texts.items()},
        "key": [h.get_label() for h in handles],
        "ceiling": {name: {"slope": slopes["panel"][name], "c_at_full_promise": 1.0 / slopes["panel"][name], "drawn_from_c": XLIM[0]}
                    for name, *_ in PLAIN_PANELS},
        "layout": layout,
    }


def main_plain(const: dict, markers: list[dict], skipped: list[dict], out_dir: Path) -> None:
    slopes = plain_slopes(const)
    pm, checks = plain_markers(markers, slopes, _macros())
    printed = draw_plain(pm, slopes, out_dir)
    drawn = [p for p in pm if p["drawn"]]
    sidecar = {
        "figure": f"{PLAIN_STEM}.pdf",
        "definition": {
            "y_median": "median over labels of r_j = median over the test cells strictly inside (0,1) in both arms of (logit p_arm - logit p_twin) / ln w_j; twin = the unweighted arm with the same cap (the same-cap reference)",
            "spread": f"percentiles {SPREAD_Q} of r_j over the labels with inner cells (numpy linear interpolation); a spread over labels, not an uncertainty",
            "x_drawn": "the cap c times the setting's dodge factor (capped), or the position in the panel's 'no cap' column (x range -1 to 1)",
            "x_budget": "T * eta * cap / median_j ln w_j of the setting (not drawn; null = uncapped)",
            "colour": "the start: orange = W (default start), blue = W0 (weighted prior), as in Figure 1",
            "shape": "the learner: circle = LightGBM, square = XGBoost",
            "ceiling": "Theorem 1(b) from the default start for the median label: y = ceiling_slope * c, ceiling_slope = 2 T eta / median_j ln w_j (kappa asserted < 1 + 1e-4), drawn from c = 0.22 up to y = 1",
            "drawn": "false for the uncapped default-start rankers: they store part of their scores at exactly 1.0 (saturation_frac_exact_1), so r_j is censored (Definition 1)",
            "one_run": "every marker is one trained full-data run, not registered",
        },
        "panels": {name: {"settings": [k for k, v in PLAIN_SETTINGS.items() if v[1] == i], "ceiling_slope": slopes["panel"][name],
                          "axes_capped": list(cap_ax), "axes_no_cap": list(unc_ax)}
                   for i, (name, _t, cap_ax, unc_ax) in enumerate(PLAIN_PANELS)},
        "settings": {k: {**v, "label": SETTINGS[k][0], "shape": PLAIN_SETTINGS[k][0], "panel": PLAIN_PANELS[PLAIN_SETTINGS[k][1]][0],
                         "dodge": PLAIN_SETTINGS[k][2], "x_no_cap": PLAIN_SETTINGS[k][3], "ceiling_slope": slopes["setting"][k]}
                     for k, v in const.items()},
        "printed": {**printed, "n_markers": len(pm), "n_drawn": len(drawn), "n_not_drawn": len(pm) - len(drawn),
                    "n_drawn_default": sum(1 for p in drawn if p["start"] == "default"),
                    "n_drawn_weighted_prior": sum(1 for p in drawn if p["start"] == "weighted_prior")},
        "macro_checks": {"source": _rel(NUMBERS_TEX), **checks},
        "markers": pm,
        "not_drawn": [{"setting": p["setting"], "arm": p["arm"], "cap": p["cap"], "y_median": p["y_median"], "spread": p["spread"],
                       "saturation_frac_exact_1": p["saturation_frac_exact_1"], "reason": p["not_drawn"],
                       "source_file": p["source_file"], "source_key": p["source_key"]} for p in pm if not p["drawn"]],
        "not_plotted": skipped,
    }
    with open(out_dir / f"{PLAIN_STEM}.json", "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(sidecar, indent=1, ensure_ascii=False) + "\n")
    w_cm, h_cm = printed["figure_cm"]
    print(f"wrote {out_dir / (PLAIN_STEM + '.pdf')} (+ .png, .json): {w_cm} x {h_cm} cm; {len(drawn)} of {len(pm)} markers drawn "
          f"({sidecar['printed']['n_drawn_default']} W, {sidecar['printed']['n_drawn_weighted_prior']} W0)")
    print(f"  x ticks {printed['x_ticks']} + 'no cap'; y ticks {printed['y_ticks']}; y range {printed['y_range']}; y label {printed['y_label']!r}")
    print(f"  texts {ascii(list(printed['texts'].values()))}; key {printed['key']}")  # ascii(): stdout stays ASCII (the glyphs)
    for name, c in printed["ceiling"].items():
        print(f"  {name}: ceiling y = {c['slope']:.4f} c (not printed), reaches 1 at c = {c['c_at_full_promise']:.3f}")
    for name, c in checks.items():
        print(f"  {name}: {c['printed']} == numbers.tex {c['macro']}")
    for p in pm:
        if not p["drawn"]:
            print(f"  not drawn: {p['setting']} {p['arm']} uncapped, y={p['y_median']:+.4f}, {100 * p['saturation_frac_exact_1']:.1f}% of scores at 1.0")
    for tag, g in printed["layout"].items():
        print(f"  layout {tag}: {g}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--extra-markers", type=Path, default=None, help="JSON {'markers': [...]} of extra markers (default: none)")
    ap.add_argument("--out-dir", type=Path, default=OUT, help=f"output directory (default {OUT})")
    ap.add_argument("--plain", action="store_true",
                    help=f"candidate B9's layout (per-dataset cap axes, colour = start), written as {PLAIN_STEM}.pdf/.png/.json")
    args = ap.parse_args()
    if args.plain and args.extra_markers is not None:
        ap.error("--plain draws the released markers only; --extra-markers is not accepted with it")
    const = setting_constants()
    markers, skipped = released_markers(const)
    if args.plain:
        main_plain(const, markers, skipped, args.out_dir)
        return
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
