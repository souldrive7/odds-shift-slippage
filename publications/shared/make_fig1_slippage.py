"""Fig. 1, design C' -- per label, does a trained booster deliver the shift its class weight promises?

C' is design C revised after the first blind paired reader test (2026-09-26): the panel (c) words sit on their own
row, panel (b) names its per-label denominator, the reach line says it binds the default start only, the Q2 count is
printed from the sidecar, and the worked examples sit off the point cloud with leader lines. The data shown are the
same as in design C.

Three panels at the LNCS text width (12.2 cm), drawn from released result files only; nothing is trained, typed or
re-estimated here. Every plotted value is arithmetic on stored fields (realized shift_j = r_j x ln w_j; the reach
2 T eta c from the stored T, eta and the validation-selected cap).

  (a) selected cap: x = the promised shift ln w_j (the weight's log, nat); y = the realized shift, the median over test
      rows of the arm's logit minus its same-configuration twin's (the same learner and cap without the weight).
      The 1:1 line is the promise kept; the drop from a W point to the line is that label's class-weight slippage
      at score level. Dashed: 2 T eta c, the most a default-start arm can move a score in T trees of rate eta under
      cap c (Theorem 1(b), BUILT-IN); it binds the default start only (W0 starts at its weighted prior and is not
      bound); a W label whose ln w_j exceeds it must fall short (shaded, guaranteed). The key prints how many
      labels W realizes at less than half of the promise (the same count as the sidecar's nFigOneLabelsWBelowHalf).
      W = the default-start arm (filled ink); W0 = the arm started at its weighted prior (open orange).
      The rarest label (largest ln w_j) and the commonest label (smallest ln w_j) are annotated as worked examples.
  (b) no cap, saturation per label: of each label's own test scores, the share stored at exactly 1.0 (W filled;
      W0 open, none stored at 1.0).
      Squares: labels with no readable uncapped shift (no test cell strictly inside (0, 1) in both arms).
  (c) MAP@7 on raw scores after subtracting ln w_j (the textbook inverse), each arm against its twin, the direction
      written in words on the row's own line (a right-hand column).

Claim discipline printed in the figure: guaranteed (Theorem 1(b) from ln w_j, T, eta, c), BUILT-IN (fixed by the
configuration), observed (one full-data run per arm; dated, not registered -- the caption says so).

Sources (artifacts/results/canonical/):
  santander_ladder.json             S_lgbm_spw.prior_match_shift_label_free.ln_w (ln w_j per label),
                                    S_lgbm_spw.saturation.frac_exact_1_per_label (uncapped W, panel b),
                                    _meta.label_names, calibration_split_positives.test_pos_per_label
  santander_capsweep.json           models.S_weighted_mds<c>.{T, eta, cap, T_eta_c, ln_w_per_label}
  cap_select_validation.json        learners.santander.selected_cap (the validation-selected cap)
  capsel_extra.json                 start_control_full.{lgbm_c2_released_pair, lgbm_uncapped_released_pair}:
                                    realized_share.{W,W0}.ratio_per_label (r_j), saturation_frac_exact_1,
                                    decomposition.all.{N_raw, inversion_W, inversion_W0, n_rows},
                                    N_minus_W.deployment.n_rows_with_positives
  --learner xgb draws the XGBoost mirror (supplement) from santander_xgb_ladder.json, santander_xgb_capsweep.json and
  the xgb_c2 / xgb_uncapped blocks.

Outputs (<out-dir>): fig1_slippage_ecir.pdf (+ .png) and fig1_slippage_values.json, every annotated value with the
JSON key it came from, so that caption macros can be generated from it (numbers.tex is not touched here).
Usage:  python publications/shared/make_fig1_slippage.py [--learner lgbm|xgb] [--out-dir DIR]
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.transforms  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
RES = HERE.parents[1] / "artifacts" / "results" / "canonical"
OUT = HERE / "figures"
BLUE, ORANGE, INK, GRAY, LIGHT, SHADE = "#0072B2", "#D55E00", "#333333", "#8C8C8C", "#E6E6E6", "#F2F2F2"
FS, FS_S = 7.0, 6.5  # axis / annotation font sizes at print width

LEARNERS = {
    "lgbm": dict(ladder="santander_ladder.json", arm_key="S_lgbm_spw", capsweep="santander_capsweep.json",
                 capsel="santander", capped="lgbm_c2_released_pair", uncapped="lgbm_uncapped_released_pair",
                 name="Santander LightGBM", stem="fig1_slippage_ecir", values="fig1_slippage_values.json"),
    "xgb": dict(ladder="santander_xgb_ladder.json", arm_key="S_xgb_spw", capsweep="santander_xgb_capsweep.json",
                capsel="santander_xgb", capped="xgb_c2", uncapped="xgb_uncapped",
                name="Santander XGBoost", stem="fig1_slippage_xgb_ecir", values="fig1_slippage_xgb_values.json"),
}


def _load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _arr(values: list) -> np.ndarray:
    return np.array([np.nan if v is None else v for v in values], dtype=float)


def read_inputs(learner: str, res: Path) -> dict:
    """Read every plotted quantity from the released files and check the fields against each other."""
    cfg = LEARNERS[learner]
    lad = _load(res / cfg["ladder"])
    sweep = _load(res / cfg["capsweep"])
    capsel = _load(res / "cap_select_validation.json")["learners"][cfg["capsel"]]
    scf = _load(res / "capsel_extra.json")["start_control_full"]
    capped, uncapped = scf[cfg["capped"]], scf[cfg["uncapped"]]

    c = float(capsel["selected_cap"])
    assert f"c{c:g}" in cfg["capped"], (c, cfg["capped"])  # the released pair is the one at the selected cap
    model = sweep["models"][f"S_weighted_mds{c:g}"]
    T, eta = int(model["T"]), float(model["eta"])
    assert abs(model["T_eta_c"] - T * eta * c) < 1e-9 and float(model["cap"]) == c
    assert lad[cfg["arm_key"]]["params"]["n_trees"] == T and lad[cfg["arm_key"]]["params"]["learning_rate"] == eta

    lnw = np.array(lad[cfg["arm_key"]]["prior_match_shift_label_free"]["ln_w"], dtype=float)
    assert np.allclose(lnw, np.array(model["ln_w_per_label"], dtype=float))
    names = list(lad["_meta"]["label_names"])
    L = len(lnw)
    assert L == len(names) == capped["realized_share"]["W"]["n_labels"]

    def share(block: dict, arm: str) -> np.ndarray:
        blk = block["realized_share"][arm]
        r = _arr(blk["ratio_per_label"])
        assert len(r) == L and int(np.isfinite(r).sum()) == blk["n_labels_with_inner_cells"]
        assert abs(float(np.nanmedian(r)) - blk["ratio_median"]) < 1e-12
        return r

    rW, rW0 = share(capped, "W"), share(capped, "W0")
    rW_unc, rW0_unc = share(uncapped, "W"), share(uncapped, "W0")
    assert np.isfinite(rW).all() and np.isfinite(rW0).all()  # at the selected cap every label is readable
    assert capped["saturation_frac_exact_1"]["W"] == 0.0 and capped["saturation_frac_exact_1"]["W0"] == 0.0

    sat_unc_W = np.array(lad[cfg["arm_key"]]["saturation"]["frac_exact_1_per_label"], dtype=float)
    assert len(sat_unc_W) == L
    sat_overall_W = float(lad[cfg["arm_key"]]["saturation"]["frac_exact_1"])
    assert abs(sat_overall_W - uncapped["saturation_frac_exact_1"]["W"]) < 1e-12
    sat_overall_W0 = float(uncapped["saturation_frac_exact_1"]["W0"])
    assert sat_overall_W0 == 0.0  # so every label's share is 0 for W0 (derived from the overall value)

    dec_c, dec_u = capped["decomposition"]["all"], uncapped["decomposition"]["all"]
    return dict(cfg=cfg, learner=learner, c=c, T=T, eta=eta, T_eta_c=T * eta * c, reach=2 * T * eta * c, lnw=lnw,
                names=names, rW=rW, rW0=rW0, rW_unc=rW_unc, rW0_unc=rW0_unc, sat_unc_W=sat_unc_W,
                sat_overall_W=sat_overall_W, sat_overall_W0=sat_overall_W0, dec_c=dec_c, dec_u=dec_u,
                n_rows=int(dec_c["n_rows"]),
                n_rows_with_positives=int(capped["N_minus_W"]["deployment"]["n_rows_with_positives"]),
                test_pos=list(lad["calibration_split_positives"]["test_pos_per_label"]),
                arms=dict(capped=capped["arms"], uncapped=uncapped["arms"]))


def _lead_words(arm_name: str, cfg_name: str, twin: float, arm: float) -> str:
    lead = twin - arm
    if lead >= 0:
        return f"{arm_name}, {cfg_name}: twin ahead by {lead:.3f}"
    return f"{arm_name}, {cfg_name}: {arm_name} ahead by {-lead:.3f}"


def _t(ax, *args, **kw):
    """Text inside an axes: never part of the layout computation (it must fit by construction, not shrink the axes)."""
    t = ax.text(*args, **kw)
    t.set_in_layout(False)
    return t


def _t(ax, *args, **kw):
    """Text inside an axes: never part of the layout computation (it must fit by construction, not shrink the axes)."""
    t = ax.text(*args, **kw)
    t.set_in_layout(False)
    return t


def _t(ax, *args, **kw):
    """Text inside an axes: never part of the layout computation (it must fit by construction, not shrink the axes)."""
    t = ax.text(*args, **kw)
    t.set_in_layout(False)
    return t


def _t(ax, *args, **kw):
    """Text inside an axes: never part of the layout computation (it must fit by construction, not shrink the axes)."""
    t = ax.text(*args, **kw)
    t.set_in_layout(False)
    return t


def _t(ax, *args, **kw):
    """Text inside an axes: never part of the layout computation (it must fit by construction, not shrink the axes)."""
    t = ax.text(*args, **kw)
    t.set_in_layout(False)
    return t


def draw(d: dict, out_dir: Path) -> dict:
    lnw, rW, rW0, reach = d["lnw"], d["rW"], d["rW0"], d["reach"]
    yW, yW0 = rW * lnw, rW0 * lnw  # realized shift in nat
    j_rare, j_common = int(np.argmax(lnw)), int(np.argmin(lnw))
    beyond = lnw > reach
    L = len(lnw)
    n_below_half = int((rW < 0.5).sum())  # the Q2 count: printed in (a) and written to the sidecar
    q2_text = f"{n_below_half} of {L} labels realize less than half of the promise"
    c_txt = f"$c{{=}}{d['c']:g}$"
    box = dict(boxstyle="square,pad=0.2", facecolor="white", edgecolor=GRAY, lw=0.4)
    leader = dict(arrowstyle="-", lw=0.5, color=GRAY, shrinkA=0, shrinkB=0)

    plt.rcParams.update({"font.size": FS, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.linewidth": 0.6, "xtick.major.width": 0.5, "ytick.major.width": 0.5,
                         "xtick.labelsize": FS, "ytick.labelsize": FS, "pdf.fonttype": 42})
    # exactly the LNCS text width; constrained layout keeps every axis label inside the canvas (no tight bbox, which
    # would widen the figure and shrink the fonts on the page); in-axes texts are excluded from the layout (_t)
    fig = plt.figure(figsize=(4.8, 2.1), layout="constrained")
    fig.get_layout_engine().set(w_pad=0.02, h_pad=0.02, wspace=0.06, hspace=0.08)
    gs = fig.add_gridspec(2, 2, width_ratios=[1.22, 1.0], height_ratios=[1.12, 0.88])
    a = fig.add_subplot(gs[:, 0])
    b = fig.add_subplot(gs[0, 1])
    cax = fig.add_subplot(gs[1, 1])

    # ---------------------------------------------------------------- (a) promise vs delivery at the selected cap
    lim = float(np.ceil(lnw.max())) + 4.0
    top = lim + 2.6  # head-room above the 1:1 line for the key (no point can lie there: y <= x for every label)
    a.axvspan(reach, lim, color=SHADE, lw=0, zorder=0)
    a.plot([0, lim], [0, lim], color=BLUE, lw=0.9, zorder=1)
    a.axhline(reach, color=GRAY, lw=0.7, ls="--", zorder=1)
    for x, y in zip(lnw, yW):
        a.plot([x, x], [y, x], color=INK, lw=0.45, alpha=0.5, zorder=2)
    a.scatter(lnw, yW, s=9, color=INK, zorder=3)
    a.scatter(lnw, yW0, s=11, facecolor="white", edgecolor=ORANGE, lw=0.8, zorder=4)
    # key, in the empty triangle above the line (top-left); one fact per line
    step = 1.32
    ky = top - 0.3
    _t(a, 0.4, ky, r"$\circ$ W0: weighted-prior start", color=ORANGE, fontsize=FS_S, va="top")
    _t(a, 0.4, ky - step, r"$\bullet$ W: default start (observed)", color=INK, fontsize=FS_S, va="top")
    _t(a, 0.4, ky - 2 * step, "drop to the line = slippage", color=INK, fontsize=FS_S, va="top")
    _t(a, 0.4, ky - 3 * step, f"W: {n_below_half} of {L} labels realize", color=INK, fontsize=FS_S, va="top")
    _t(a, 0.4, ky - 4 * step, "less than half of the promise", color=INK, fontsize=FS_S, va="top")
    # the reach line binds the default start only (W0 is not bound): said on the line, above and below it
    _t(a, 0.4, reach + 0.25 + step, r"$2T\eta c$ = reach from the default", fontsize=FS_S, color=INK, va="bottom")
    _t(a, 0.4, reach + 0.25, "start W only (built-in)", fontsize=FS_S, color=INK, va="bottom")
    _t(a, lim - 0.25, 0.35, "W: shortfall guaranteed", fontsize=FS_S, color=INK, va="bottom", ha="right",
       rotation=90)
    # worked example 1: the rarest label -- off the cloud, inside the shaded zone, a leader to its W0 point; its W
    # point is the one at the foot of the same drop line
    x_box = reach + 0.7
    y_box = reach - 2.6
    _t(a, x_box, y_box, f"rarest label\npromise {lnw[j_rare]:.1f}\nW {yW[j_rare]:.1f}\nW0 {yW0[j_rare]:.1f}",
       fontsize=FS_S, color=INK, va="top", ha="left", linespacing=1.05, bbox=box, zorder=5)
    a.annotate("", xy=(lnw[j_rare] + 0.3, yW0[j_rare] - 0.2), xytext=(x_box + 5.2, y_box + 0.1),
               arrowprops=leader, zorder=6).set_in_layout(False)
    # worked example 2: the commonest label -- in the triangle below the reach line, with a leader to its W point
    cy = reach - 0.5
    _t(a, 0.4, cy, f"commonest label\npromise {lnw[j_common]:.1f}\nW {yW[j_common]:.1f}\nW0 {yW0[j_common]:.1f}",
       fontsize=FS_S, color=INK, va="top", linespacing=1.05)
    a.annotate("", xy=(lnw[j_common] - 0.2, yW[j_common] + 0.25), xytext=(2.6, cy - 5.4),
               arrowprops=leader, zorder=2).set_in_layout(False)
    a.set_xlim(0, lim)
    a.set_ylim(-0.6, top)
    ticks = [t for t in (0, 5, 10, 15, 20) if t <= lim]
    a.set_xticks(ticks)
    a.set_yticks([t for t in ticks if t <= lnw.max() + 1])
    a.set_xlabel(r"promised shift $\ln w_j$ (nat)", labelpad=1)
    a.set_ylabel("realized shift (nat),\nmedian over test rows", labelpad=1)
    a.set_title(f"(a) cap {c_txt}, {d['T']} trees", fontsize=FS, loc="left", pad=2)

    # ---------------------------------------------------------------- (b) no cap: scores stored at exactly 1.0
    sat = 100 * d["sat_unc_W"]
    readable = np.isfinite(d["rW_unc"])
    b.scatter(lnw[readable], sat[readable], s=9, color=INK, zorder=3)
    b.scatter(lnw[~readable], sat[~readable], s=11, marker="s", color=INK, zorder=3)
    b.scatter(lnw, np.zeros_like(lnw), s=11, facecolor="white", edgecolor=ORANGE, lw=0.8, zorder=4)
    _t(b, lim - 0.3, 62, "W0: no score at 1.0", color=ORANGE, fontsize=FS_S, ha="right", va="top")
    _t(b, lim - 0.3, 47, r"$\bullet$ W (observed)", color=INK, fontsize=FS_S, ha="right", va="top")
    n_unread = int((~readable).sum())
    if n_unread:
        _t(b, 0.4, 101, f"$\\blacksquare$ {n_unread} labels:\nno readable\nshift", color=INK,
           fontsize=FS_S, ha="left", va="top", linespacing=1.05)
    b.set_xlim(0, lim)
    b.set_ylim(-5, 102)
    b.set_xticks(ticks)
    b.set_yticks([0, 50, 100])
    b.set_xlabel(r"promised shift $\ln w_j$ (nat)", labelpad=1)
    b.set_ylabel("test scores of\nthat label stored\nat exactly 1.0 (%)", labelpad=1, fontsize=FS_S)
    b.set_title("(b) no cap: saturation per label", fontsize=FS, loc="left", pad=2)

    # ---------------------------------------------------------------- (c) the ranking consequence after the inverse
    dc, du = d["dec_c"], d["dec_u"]
    rows = [("W", c_txt, dc["N_raw"], dc["inversion_W"], INK, True),
            ("W0", c_txt, dc["N_raw"], dc["inversion_W0"], ORANGE, False),
            ("W", "no cap", du["N_raw"], du["inversion_W"], INK, True),
            ("W0", "no cap", du["N_raw"], du["inversion_W0"], ORANGE, False)]
    row_words = []
    x_data_max, frac_data = 0.9, 0.40  # the data axis (0-0.9) takes the left 40% of the panel; the words the rest
    words_tf = matplotlib.transforms.blended_transform_factory(cax.transAxes, cax.transData)
    for i, (arm_name, cfg_name, tw, arm, col, filled) in enumerate(rows):
        y = -i
        cax.plot([0, max(arm, tw)], [y, y], color=LIGHT, lw=2.2, zorder=1, solid_capstyle="butt")
        cax.scatter([tw], [y], s=14, color=BLUE, zorder=3)
        cax.scatter([arm], [y], s=13, color=(col if filled else "white"), edgecolor=col, lw=0.8, zorder=4)
        words = _lead_words(arm_name, cfg_name, tw, arm)
        row_words.append(words)
        # the words of a row sit ON that row's line, in a right-hand column (same y as its markers and its label)
        _t(cax, frac_data + 0.03, y, words.split(": ", 1)[1], fontsize=FS_S, color=INK, va="center", ha="left",
           transform=words_tf)
    cax.set_yticks([0, -1, -2, -3], [f"{r[0]}, {r[1]}" for r in rows], fontsize=FS_S)
    cax.tick_params(axis="y", length=0, pad=2)
    cax.set_ylim(-3.45, 1.35)
    cax.spines["left"].set_visible(False)
    cax.set_xlim(0, x_data_max / frac_data)
    cax.spines["bottom"].set_bounds(0, x_data_max)
    cax.set_xticks([0, 0.4, 0.8])
    cax.set_xlabel("MAP@7, raw scores", labelpad=1, loc="left")
    cax.set_title(r"(c) after subtracting $\ln w_j$", fontsize=FS, loc="left", pad=2)
    _t(cax, 0.0, 0.75, r"$\bullet$ twin (same cap); observed", color=BLUE, fontsize=FS_S, ha="left", va="bottom")

    # the 1:1 line is labelled on the line itself, above it, where no point can lie; the angle is the line's angle on
    # the page, so it is computed after the layout has fixed the axes' aspect
    fig.draw_without_rendering()
    p0, p1 = a.transData.transform([(0.0, 0.0), (1.0, 1.0)])
    angle = float(np.degrees(np.arctan2(p1[1] - p0[1], p1[0] - p0[0])))
    x0 = 0.55 * reach  # the free stretch of the line between the commonest-label text and the reach texts
    _t(a, x0, x0 + 0.5, "promise kept", color=BLUE, fontsize=FS_S, rotation=angle, rotation_mode="anchor",
       ha="left", va="bottom")

    out_dir.mkdir(parents=True, exist_ok=True)
    stem = d["cfg"]["stem"]
    for ext in ("pdf", "png"):
        fig.savefig(out_dir / f"{stem}.{ext}", dpi=300, metadata={"CreationDate": None} if ext == "pdf" else {})
    plt.close(fig)

    return dict(j_rare=j_rare, j_common=j_common, yW=yW, yW0=yW0, beyond=beyond, readable=readable, rows=rows,
                row_words=row_words, q2_text=q2_text, n_below_half=n_below_half)


def values_json(d: dict, g: dict) -> dict:
    """Every annotated value with the field it came from (for caption macros; numbers.tex is generated elsewhere)."""
    cfg, lnw, rW, rW0 = d["cfg"], d["lnw"], d["rW"], d["rW0"]
    jr, jc = g["j_rare"], g["j_common"]
    ce = "capsel_extra.json start_control_full."
    src_r = {arm: f"{ce}{cfg['capped']}.realized_share.{arm}.ratio_per_label" for arm in ("W", "W0")}
    label = lambda j: dict(index=j, name=d["names"][j], ln_w=float(lnw[j]),  # noqa: E731
                           realized_share_W=float(rW[j]), realized_share_W0=float(rW0[j]),
                           realized_shift_W_nat=float(g["yW"][j]), realized_shift_W0_nat=float(g["yW0"][j]),
                           slippage_W_nat=float(lnw[j] - g["yW"][j]), slippage_W0_nat=float(lnw[j] - g["yW0"][j]),
                           beyond_reach=bool(g["beyond"][j]), test_positives=int(d["test_pos"][j]))
    per_label = [dict(index=j, name=d["names"][j], ln_w=float(lnw[j]), realized_shift_W_nat=float(g["yW"][j]),
                      realized_shift_W0_nat=float(g["yW0"][j]), uncapped_pct_at_1_W=float(100 * d["sat_unc_W"][j]),
                      uncapped_shift_readable_W=bool(g["readable"][j])) for j in range(len(lnw))]
    dc, du = d["dec_c"], d["dec_u"]
    r1 = lambda v: f"{v:.1f}"  # noqa: E731
    r3 = lambda v: f"{v:.3f}"  # noqa: E731
    caption = {
        "nFigOneCap": f"{d['c']:g}", "nFigOneT": str(d["T"]), "nFigOneEta": f"{d['eta']:g}",
        "nFigOneTEtaC": f"{d['T_eta_c']:g}", "nFigOneReach": f"{d['reach']:g}", "nFigOneLabels": str(len(lnw)),
        "nFigOneTestRows": f"{d['n_rows']:,}", "nFigOneRowsWithPositives": f"{d['n_rows_with_positives']:,}",
        "nFigOneRarestLnw": r1(lnw[jr]), "nFigOneRarestRealizedW": r1(g["yW"][jr]),
        "nFigOneRarestRealizedWzero": r1(g["yW0"][jr]),
        "nFigOneCommonestLnw": r1(lnw[jc]), "nFigOneCommonestRealizedW": r1(g["yW"][jc]),
        "nFigOneCommonestRealizedWzero": r1(g["yW0"][jc]),
        "nFigOneLabelsBeyondReach": str(int(g["beyond"].sum())),
        "nFigOneLabelsBeyondTEtaC": str(int((lnw > d["T_eta_c"]).sum())),
        "nFigOneLabelsWBelowHalf": str(int((rW < 0.5).sum())),
        "nFigOneQTwoText": g["q2_text"],
        "nFigOneMedianShareW": f"{np.median(rW):.2f}", "nFigOneMedianShareWzero": f"{np.median(rW0):.2f}",
        "nFigOneUncappedSatOneW": f"{100 * d['sat_overall_W']:.1f}",
        "nFigOneUncappedSatOneWMaxLabel": f"{100 * d['sat_unc_W'].max():.0f}",
        "nFigOneUncappedUnreadable": str(int((~g["readable"]).sum())),
        "nFigOneTwinRawCap": r3(dc["N_raw"]), "nFigOneInvWCap": r3(dc["inversion_W"]),
        "nFigOneInvWzeroCap": r3(dc["inversion_W0"]),
        "nFigOneTwinLeadWCap": r3(dc["N_raw"] - dc["inversion_W"]),
        "nFigOneTwinLeadWzeroCap": r3(dc["N_raw"] - dc["inversion_W0"]),
        "nFigOneTwinRawUnc": r3(du["N_raw"]), "nFigOneInvWUnc": r3(du["inversion_W"]),
        "nFigOneInvWzeroUnc": r3(du["inversion_W0"]),
        "nFigOneTwinLeadWUnc": r3(du["N_raw"] - du["inversion_W"]),
        "nFigOneTwinLeadWzeroUnc": r3(du["N_raw"] - du["inversion_W0"]),
    }
    return {
        "_meta": {
            "generated_by": "publications/shared/make_fig1_slippage.py", "learner": d["learner"], "setting": cfg["name"],
            "figure": f"{cfg['stem']}.pdf",
            "tier": "descriptive; one full-data run per arm; dated, not registered (the released pairs of the "
                    "start-control analysis, capsel_extra.json _meta.registration)",
            "definition": "realized shift_j = r_j * ln w_j, where r_j is the median over test cells strictly inside "
                          "(0, 1) in both arms of logit p(arm) - logit p(twin), divided by ln w_j (twin_realized_shift"
                          ".json _meta.definition); at the selected cap every cell is interior",
            "sources": {
                "ln_w": f"{cfg['ladder']} {cfg['arm_key']}.prior_match_shift_label_free.ln_w "
                        f"(== {cfg['capsweep']} models.S_weighted_mds{d['c']:g}.ln_w_per_label)",
                "T_eta_cap": f"{cfg['capsweep']} models.S_weighted_mds{d['c']:g}.{{T, eta, cap, T_eta_c}}; cap == "
                             f"cap_select_validation.json learners.{cfg['capsel']}.selected_cap",
                "realized_share_capped": src_r,
                "realized_share_uncapped": f"{ce}{cfg['uncapped']}.realized_share.{{W,W0}}.ratio_per_label (readability "
                                           "of the uncapped shift only)",
                "uncapped_pct_at_1_W": f"{cfg['ladder']} {cfg['arm_key']}.saturation.frac_exact_1_per_label",
                "uncapped_pct_at_1_W0": f"{ce}{cfg['uncapped']}.saturation_frac_exact_1.W0 == 0.0 (overall; every "
                                        "label therefore 0)",
                "map7": f"{ce}{{{cfg['capped']},{cfg['uncapped']}}}.decomposition.all.{{N_raw, inversion_W, "
                        "inversion_W0}} (all test rows)",
                "n_rows": f"{ce}{cfg['capped']}.decomposition.all.n_rows",
                "n_rows_with_positives": f"{ce}{cfg['capped']}.N_minus_W.deployment.n_rows_with_positives",
                "arms": d["arms"],
            },
            "claim_labels": {"guaranteed": "shortfall of every label with ln w_j > 2 T eta c (Theorem 1(b))",
                             "built-in": "the reach 2 T eta c; no score at 1.0 under the cap at T trees",
                             "observed": "the W and W0 points, the uncapped shares at 1.0, the MAP@7 values"},
        },
        "configuration": {"T": d["T"], "eta": d["eta"], "cap": d["c"], "T_eta_c": d["T_eta_c"], "reach_2TetaC": d["reach"],
                          "n_labels": len(lnw), "n_test_rows": d["n_rows"],
                          "n_rows_with_positives": d["n_rows_with_positives"]},
        "panel_a": {"rarest_label": label(jr), "commonest_label": label(jc),
                    "n_labels_beyond_reach": int(g["beyond"].sum()),
                    "n_labels_beyond_T_eta_c": int((lnw > d["T_eta_c"]).sum()),
                    "n_labels_W_share_below_half": int((rW < 0.5).sum()),
                    "q2_text_printed_in_panel_a": g["q2_text"],
                    "median_share_W": float(np.median(rW)), "median_share_W0": float(np.median(rW0)),
                    "per_label": per_label},
        "panel_b": {"overall_pct_at_1_W": 100 * d["sat_overall_W"], "overall_pct_at_1_W0": 100 * d["sat_overall_W0"],
                    "max_label_pct_at_1_W": float(100 * d["sat_unc_W"].max()),
                    "n_labels_no_readable_shift_W": int((~g["readable"]).sum()),
                    "labels_no_readable_shift_W": [d["names"][j] for j in np.flatnonzero(~g["readable"])]},
        "panel_c": [dict(arm=r[0], configuration=("cap" if i < 2 else "no cap"), twin_raw_map7=r[2],
                         arm_after_inverse_map7=r[3], twin_minus_arm=r[2] - r[3],
                         words=g["row_words"][i].replace("$c{=}", "c=").replace("$", ""))
                    for i, r in enumerate(g["rows"])],
        "caption_values": caption,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--learner", choices=sorted(LEARNERS), default="lgbm")
    ap.add_argument("--out-dir", type=Path, default=OUT)
    ap.add_argument("--results", type=Path, default=RES)
    args = ap.parse_args()
    d = read_inputs(args.learner, args.results)
    g = draw(d, args.out_dir)
    vals = values_json(d, g)
    (args.out_dir / d["cfg"]["values"]).write_text(json.dumps(vals, indent=1) + "\n", encoding="utf-8")
    cv = vals["caption_values"]
    print(f"wrote {args.out_dir / d['cfg']['stem']}.pdf and {d['cfg']['values']}: reach 2T*eta*c = {cv['nFigOneReach']}, "
          f"rarest label ln w = {cv['nFigOneRarestLnw']} (W {cv['nFigOneRarestRealizedW']}, W0 "
          f"{cv['nFigOneRarestRealizedWzero']}), {cv['nFigOneLabelsBeyondReach']} labels beyond reach, "
          f"{cv['nFigOneUncappedUnreadable']} uncapped labels unreadable")


if __name__ == "__main__":
    main()
