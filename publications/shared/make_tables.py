"""Generate every number the manuscript cites from the released result JSON files.

Outputs (all under figures/):
  numbers.tex   \\newcommand macros (\\nXxx) used in prose -- numbers are never hand-typed
  numbers.json  flat key -> value map (for verify_numbers.py and for the reader)
  tab_*.tex     table bodies included with \\input

Run:  python make_tables.py   (from the paper directory)
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


BS = chr(92)
# learner keys as they are printed in the paper; used by several sections
LNAME = {
    "lgbm_default": "LightGBM",
    "lgbm_strong": "LightGBM (regularized)",
    "xgb": "XGBoost",
    "logreg": "logistic regression",
    "mlp_posweight": "MLP",
}


def _results_dir() -> Path:
    """Locate canonical results, with the legacy directory as a read-only fallback."""
    for cand in (
        ROOT / "artifacts" / "results" / "canonical",
        ROOT / "results",
    ):
        if (cand / "santander_ladder.json").exists():
            return cand
    raise FileNotFoundError("results directory with santander_ladder.json not found")


RES = _results_dir()
FIG = HERE / "figures"
FIG.mkdir(exist_ok=True)

NUM: dict[str, float | int | str] = {}


def load(name):
    return json.load(open(RES / name, encoding="utf-8"))


def _why(e):
    """Name what is missing. repr(FileNotFoundError) hides the filename, which is the whole point."""
    if isinstance(e, FileNotFoundError):
        name = getattr(e, "filename", None) or e
        return f"no result file {name}"
    return f"missing key {e} in a result file"


# A TeX control sequence is letters only, so a macro name may not carry a digit.
# Dataset names do (corel5k), and the failure is a "Missing \begin{document}" at the
# \newcommand line, which names neither the digit nor the dataset.
_DIGIT_WORD = str.maketrans(
    dict(
        zip(
            "0123456789",
            ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"],
            strict=True,
        )
    )
)


def tex_name(key: str) -> str:
    """Macro-safe form of a key: digits spelled out, so corel5k -> Corelfivek."""
    return key.translate(_DIGIT_WORD)


def put(key, val, fmt=None):
    key = tex_name(key)
    NUM[key] = val if fmt is None else fmt
    return NUM[key]


def f3(x):
    return f"{x:.3f}"


def pct(x):
    return f"{100 * x:+.1f}"


def write(path: Path, text: str):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def _try_load(name):
    try:
        return load(name)
    except FileNotFoundError:
        return None


# ---------------------------------------------------------------- v3 helpers: second dataset, second learner
# Macro families (TeX stops a control sequence at the first digit, so no digits in names):
#   Santander LightGBM  S / N            (v2 names, emitted by the block below, unchanged)
#   Instacart LightGBM  IS / IN          dataset-level scalars  I...
#   Santander MLP       MS / MN          dataset-level scalars  M...
#   Instacart MLP       IMS / IMN        dataset-level scalars  IM...   (top-N columns)
#   Instacart MLP, all  IMAS / IMAN      dataset-level scalars  IMA...  (chunked.py, 49,688 products)
#   cap variants        {tag_s}mds{PointThree,PointSeven,One,Two,Five}...  (Santander keeps Smdsa / Smdsb too)
# The Santander block (S / W / N / Nh) is left as it was so that the v2 macros stay byte-identical.
CAP_TAG = {0.3: "PointThree", 0.7: "PointSeven", 1.0: "One", 2.0: "Two", 5.0: "Five"}
SEARCH_BOUND = (
    39.9  # bisection bound of the label-free prevalence-matching shift (run_experiment.py)
)
MIN_IDENT_LABELS = 3  # below this a median over identifiable labels is not worth quoting
# run_experiment.py clips probabilities to [EPS, 1-EPS] with EPS = 1e-15 before taking a logit, so a
# clipped cell sits at +-ln((1-EPS)/EPS) nat. The paper states both, because the shift estimator's
# failure mode is exactly that these constants, not the learner, set b_j on a saturated label.
SHIFT_EPS_LOGIT = 34.5


def emit_ladder_generic(prefix, tag_s, tag_n, lad, s_key, n_key, whatif=None, bootstrap=None):
    """Ladder macros for a dataset/learner pair with the santander_ladder.json schema."""
    S, N, m = lad[s_key], lad[n_key], lad["_meta"]
    put(f"{prefix}nTest", f"{m['n_test']:,}")
    put(f"{prefix}nTrain", f"{m['n_train']:,}")
    put(f"{prefix}nLabels", f"{len(m['label_names']):,}")
    put(f"{prefix}nVal", f"{m['cal_split']['n_val']:,}")
    put(f"{prefix}wMax", f"{max(m['scale_pos_weight_S']):,.0f}")
    put(f"{prefix}wMin", f"{min(m['scale_pos_weight_S']):,.0f}")
    put(f"{prefix}lnwMin", f"{min(__import__('math').log(w) for w in m['scale_pos_weight_S']):.1f}")
    put(f"{prefix}lnwMax", f"{max(__import__('math').log(w) for w in m['scale_pos_weight_S']):.1f}")
    put(f"{prefix}popMAP", f3(lad["popularity_train_prevalence"]["map7_te"]))
    csp = lad.get("calibration_split_positives")
    if csp:
        put(f"{prefix}calPosMinAlive", csp["cal_pos_min_alive"])
        put(f"{prefix}calPosMedAlive", f"{csp['cal_pos_median_alive']:,.0f}")
        put(f"{prefix}nDeadTest", len(csp["dead_in_test_idx"]))
    for tag, r in ((tag_s, S), (tag_n, N)):
        put(f"{tag}raw", f3(r["raw"]["map7_te"]))
        put(f"{tag}plIsoId", f3(r["per_label_iso_identity"]["map7_te"]))
        put(f"{tag}plIsoPrior", f3(r["per_label_iso_prior"]["map7_te"]))
        put(f"{tag}plIsoExcl", f3(r["per_label_iso_exclude"]["map7_te"]))
        put(f"{tag}pooled", f3(r["pooled_iso"]["map7_te"]))
        put(f"{tag}ceil", f3(r["oracle_in_sample_per_label_iso"]["map7_all"]))
        put(f"{tag}auc", f3(r["within_label_auc_mean_sub200k"]))
        put(f"{tag}satOne", f"{100 * r['saturation']['frac_exact_1']:.1f}")
        put(f"{tag}satZero", f"{100 * r['saturation']['frac_exact_0']:.1f}")
        put(f"{tag}nDead", r["per_label_iso_identity"]["n_dead_in_cal"])
        for kind in ("offset", "platt", "beta"):
            if f"per_label_{kind}_prior" in r:
                put(f"{tag}pl{kind.capitalize()}Prior", f3(r[f"per_label_{kind}_prior"]["map7_te"]))
        put(
            f"{tag}plIsoIdRel",
            pct(r["per_label_iso_identity"]["map7_te"] / r["raw"]["map7_te"] - 1),
        )
        put(
            f"{tag}plIsoPriorRel",
            pct(r["per_label_iso_prior"]["map7_te"] / r["raw"]["map7_te"] - 1),
        )
    put(
        f"{tag_s}elkan", f3(S["elkan_inversion_known_w"]["map7_te"])
    )  # 70% evaluation split, as the mds table
    put(f"{tag_s}elkanAll", f3(S["elkan_inversion_known_w"]["map7_all"]))
    put(f"{tag_s}labelFree", f3(S["prior_match_shift_label_free"]["map7_te"]))
    # labels on which the prevalence-matching shift is NOT identifiable: it either ran to the
    # bisection bound or was pinned by a saturated cell (see emit_shift_ratio)
    put(
        f"{prefix}nCappedShift",
        sum(
            1
            for x, s in zip(
                S["prior_match_shift_label_free"]["shift_b"],
                S["saturation"]["frac_exact_1_per_label"],
                strict=True,
            )
            if x is None or abs(x) >= SEARCH_BOUND or s > 0
        ),
    )
    loss = N["raw"]["map7_te"] - S["raw"]["map7_te"]
    put(f"{tag_s}loss", f3(loss))
    put(
        f"{tag_s}ceilGap", f3(N["raw"]["map7_te"] - S["oracle_in_sample_per_label_iso"]["map7_all"])
    )
    put(
        f"{tag_s}plIsoPriorCeilGap",
        f3(S["oracle_in_sample_per_label_iso"]["map7_all"] - S["per_label_iso_prior"]["map7_te"]),
    )
    share = None
    if loss > 0:

        def share(x):
            return f"{100 * x / loss:.0f}"

        put(
            f"{prefix}repairShare", share(S["per_label_iso_prior"]["map7_te"] - S["raw"]["map7_te"])
        )
        put(
            f"{prefix}ceilShare",
            share(S["oracle_in_sample_per_label_iso"]["map7_all"] - S["raw"]["map7_te"]),
        )
        put(
            f"{prefix}tieShare",
            share(N["raw"]["map7_te"] - S["oracle_in_sample_per_label_iso"]["map7_all"]),
        )
        put(
            f"{prefix}elkanShare",
            share(S["elkan_inversion_known_w"]["map7_all"] - S["raw"]["map7_te"]),
        )
        put(
            f"{prefix}labelFreeShare",
            share(S["prior_match_shift_label_free"]["map7_te"] - S["raw"]["map7_te"]),
        )
        for kind in ("offset", "platt", "beta"):
            if f"per_label_{kind}_prior" in S:
                put(
                    f"{prefix}{kind}Share",
                    share(S[f"per_label_{kind}_prior"]["map7_te"] - S["raw"]["map7_te"]),
                )
    if whatif:
        wi = whatif
        put(f"{prefix}whatifN", f3(wi["N_raw"]))
        put(f"{prefix}whatifIdeal", f3(wi["whatif_N_plus_a_lnw"]["1.0"]))
        put(f"{prefix}whatifHalf", f3(wi["whatif_N_plus_a_lnw"]["0.5"]))
        put(f"{prefix}whatifS", f3(wi["S_actual"]))
        if wi["loss_share"]["odds_shift_part"] is not None:
            put(f"{prefix}oddsShare", f"{100 * wi['loss_share']['odds_shift_part']:.0f}")
            put(f"{prefix}satShare", f"{100 * wi['loss_share']['residual_saturation_part']:.0f}")
            if loss > 0:
                extra = (S["per_label_iso_prior"]["map7_te"] - S["raw"]["map7_te"]) / loss - wi[
                    "loss_share"
                ]["odds_shift_part"]
                put(f"{prefix}repairExtraShare", f"{100 * extra:.0f}")
        put(f"{prefix}overlapWhatif", f"{wi['top7_overlap_N_vs_whatif']['mean']:.2f}")
        put(f"{prefix}overlapS", f"{wi['top7_overlap_N_vs_S_actual']['mean']:.2f}")
        put(
            f"{prefix}fracRowsChangedWhatif",
            f"{100 * wi['top7_overlap_N_vs_whatif']['frac_rows_changed']:.0f}",
        )
    if bootstrap:
        put(f"{prefix}bootB", bootstrap["_meta"]["B"])
        put(f"{prefix}bootN", f"{bootstrap['_meta']['n_rows_with_positives_te']:,}")
        for key, tag in (
            ("S_per_label_iso_prior_minus_popularity", "ciSpriorMinusPop"),
            ("S_per_label_iso_identity_minus_popularity", "ciSidMinusPop"),
            ("N_per_label_iso_prior_minus_N_raw", "ciNprior"),
            ("N_raw_minus_S_per_label_iso_prior", "ciNminusS"),
            ("N_raw_minus_S_raw", "ciNminusSraw"),
            ("S_per_label_iso_prior_minus_S_elkan_inversion_known_w", "ciSpriorMinusElkan"),
        ):
            d = bootstrap["differences"].get(key)
            if d:
                put(
                    f"{prefix}{tag}",
                    f"{d['point']:+.3f}~[{d['ci95'][0]:+.3f},\\,{d['ci95'][1]:+.3f}]",
                )


def emit_deploy_generic(prefix, tag_s, tag_n, dep, s_cfg, n_cfg):
    """Deployment-protocol macros ({dataset}_deploy.json): calibrators fitted on the validation period."""
    S, N = dep[s_cfg], dep[n_cfg]
    for tag, r in ((tag_s, S), (tag_n, N)):
        put(f"dep{tag}raw", f3(r["raw"]))
        put(f"dep{tag}plIsoPrior", f3(r["per_label_iso_prior"]["map7"]))
        put(f"dep{tag}plIsoId", f3(r["per_label_iso_identity"]["map7"]))
        put(f"dep{tag}pooled", f3(r["pooled_iso"]))
        put(f"dep{tag}ceil", f3(r["oracle_in_sample_per_label_iso"]))
        put(f"dep{tag}nDeadVal", r["per_label_iso_prior"]["n_dead_in_val"])
        # distance from each deployment-protocol rung to its own in-sample ceiling, so the
        # text quotes measured gaps instead of a single rounded bound that fits only one arm
        put(
            f"dep{tag}CeilGap",
            f3(r["oracle_in_sample_per_label_iso"] - r["per_label_iso_prior"]["map7"]),
        )
        if "per_label_offset_prior" in r:
            put(f"dep{tag}plOffsetPrior", f3(r["per_label_offset_prior"]))
    put(f"dep{prefix}popMAP", f3(S["popularity"]))
    put(f"dep{prefix}nVal", f"{S['n_val']:,}")
    if "elkan_inversion_known_w" in S:
        put(f"dep{tag_s}elkan", f3(S["elkan_inversion_known_w"]))
    loss = N["raw"] - S["raw"]
    put(f"dep{tag_s}loss", f3(loss))
    if loss > 0:
        put(
            f"dep{prefix}SrepairShare",
            f"{100 * (S['per_label_iso_prior']['map7'] - S['raw']) / loss:.0f}",
        )
        if "per_label_offset_prior" in S:
            put(
                f"dep{prefix}SoffsetShare",
                f"{100 * (S['per_label_offset_prior'] - S['raw']) / loss:.0f}",
            )
    put(f"dep{tag_n}prGain", f"{N['per_label_iso_prior']['map7'] - N['raw']:+.3f}")


def emit_capsweep(prefix, tag_s, cs, stem):
    """Cap-sweep macros ({dataset}_capsweep.json): the realized shift against the step budget T*eta*c,
    read from the JSON per model (never from literals). Also writes figures/tab_capsweep_{stem}_body.tex."""
    n_caps = n_ok = 0
    worst = float("-inf")
    rows = []
    for r in cs["models"].values():
        if r.get("cap") is None:  # the uncapped weighted model
            put(f"{prefix}capNoneSatOne", f"{100 * r['saturation']['frac_exact_1']:.1f}")
            put(f"{prefix}capNoneBPriorMax", f"{r['b_prior']['max_abs']:.2f}")
            put(f"{prefix}capNoneBDirectMax", f"{r['b_direct']['max_abs']:.2f}")
            put(f"{prefix}capNoneNatBound", r["b_prior"]["n_at_search_bound"])
            put(f"{prefix}capNoneRaw", f3(r["map_raw"]["map7_te"]))
            put(f"{prefix}capNoneElkan", f3(r["map_elkan_inversion_known_w"]["map7_te"]))
            put(f"{prefix}capNonePlIsoPrior", f3(r["map_per_label_iso_prior"]["map7_te"]))
            put(f"{prefix}capLnwMax", f"{r['ln_w']['max']:.1f}")
            put(f"{prefix}capLnwMedian", f"{r['ln_w']['median']:.1f}")
            continue
        tec, bc = r["T_eta_c"], r["bound_check"]
        assert abs(tec - r["T"] * r["eta"] * r["cap"]) < 1e-9
        t = f"{tag_s}mds{CAP_TAG[float(r['cap'])]}"
        put(f"{t}raw", f3(r["map_raw"]["map7_te"]))
        put(f"{t}satOne", f"{100 * r['saturation']['frac_exact_1']:.1f}")
        put(f"{t}elkan", f3(r["map_elkan_inversion_known_w"]["map7_te"]))
        put(f"{t}plIsoPrior", f3(r["map_per_label_iso_prior"]["map7_te"]))
        put(f"{t}bPriorMax", f"{r['b_prior']['max_abs']:.2f}")
        put(f"{t}bPriorMedian", f"{r['b_prior']['median']:.2f}")
        put(f"{t}bDirectMax", f"{r['b_direct']['max_abs']:.2f}")
        put(f"{t}TEtaC", f"{tec:.1f}")
        # The falsifiable content of the step budget is the over-correction it forces on the analytic
        # inversion: ln w_j - b_j >= ln w_j - T*eta*c on every label whose intended shift exceeds the
        # budget. Both medians are read from the per-label arrays of the result file.
        _lnw = np.asarray(r["ln_w_per_label"], dtype=float)
        _b = np.asarray(r["b_prior"]["per_label"], dtype=float)
        put(f"{t}overMedian", f"{np.median(_lnw - _b):.1f}")
        put(f"{t}overBoundMedian", f"{np.median(np.maximum(_lnw - tec, 0.0)):.1f}")
        put(f"{t}nLnwAboveBudget", int((_lnw > tec).sum()))
        # the unweighted twin with the same cap, where it was trained (Santander, added 2026-09-12)
        tw = r.get("unweighted_twin")
        if tw is not None:
            put(f"{t}Nraw", f3(tw["map_raw"]["map7_te"]))
            put(f"{t}NrawAll", f3(tw["map_raw"]["map7_all"]))
            put(f"{t}NplIsoPrior", f3(tw["map_per_label_iso_prior"]["map7_te"]))
            put(f"{t}Nceil", f3(tw["oracle_in_sample_per_label_iso"]["map7_all"]))
            put(f"{t}Nauc", f3(tw["within_label_auc_mean_sub200k"]))
            put(f"{t}NsatOne", f"{100 * tw['saturation']['frac_exact_1']:.1f}")
            if tw.get("odds_shift_share_te") is not None:
                put(f"{t}oddsShare", f"{100 * tw['odds_shift_share_te']:.0f}")
            put(f"{t}NminusSplIsoPrior", f"{tw['map_per_label_iso_prior']['map7_te'] - r['map_per_label_iso_prior']['map7_te']:+.3f}")
        put(f"{t}fracWithinBound", f"{100 * bc['frac_labels_abs_b_prior_le_T_eta_c']:.0f}")
        put(
            f"{t}fracWithinBoundSlack",
            f"{100 * bc['frac_labels_abs_b_prior_le_T_eta_c_plus_0.1']:.0f}",
        )
        put(f"{t}maxExcess", f"{bc['max_excess_b_prior']:+.2f}")
        put(f"{t}fracLnwAbove", f"{100 * bc['frac_labels_ln_w_gt_T_eta_c']:.0f}")
        put(f"{t}nAtBound", r["b_prior"]["n_at_search_bound"])
        put(f"{t}whatifBound", f3(r["map_whatif_N_plus_bound"]["map7_all"]))
        n_caps += 1
        n_ok += bc["frac_labels_abs_b_prior_le_T_eta_c_plus_0.1"] == 1.0
        worst = max(worst, bc["max_excess_b_prior"])
        rows.append((float(r["cap"]), t))
    if not rows:
        raise KeyError("no capped model in the cap sweep")
    put(f"{prefix}capN", n_caps)
    put(f"{prefix}capNwithinBound", n_ok)
    put(f"{prefix}capAllWithinBound", "yes" if n_ok == n_caps else "no")
    put(f"{prefix}capMaxExcess", f"{worst:+.2f}")
    first = next(r for r in cs["models"].values() if r.get("cap") is not None)
    put(f"{prefix}capT", first["T"])
    put(f"{prefix}capEta", first["eta"])
    put(f"{prefix}capNraw", f3(cs["N_raw"]))
    n_twins = sum(1 for _c, t in rows if (t + "Nraw") in NUM)
    put(f"{prefix}capNtwins", n_twins)
    # retrained core arrays (capsweep_twins.py): LightGBM did not reproduce the canonical arrays bit for bit
    rc = cs.get("retrain_check", {}).get("models", {})
    for cfg, tag in (("weighted", "S"), ("unweighted", "N")):
        if cfg in rc:
            put(f"{tag_s}{tag}retrainRaw", f3(rc[cfg]["map_raw"]["map7_te"]))
            put(f"{tag_s}{tag}retrainRawAll", f3(rc[cfg]["map_raw"]["map7_all"]))
            put(f"{tag_s}{tag}retrainSatOne", f"{100 * rc[cfg]['saturation']['frac_exact_1']:.1f}")
    if n_twins:
        # over all caps with a twin: where does the calibrated weighted arm sit against the calibrated
        # unweighted twin (positive = twin ahead)
        gaps = [float(NUM[t + "NminusSplIsoPrior"]) for _c, t in rows if (t + "Nraw") in NUM]
        put(f"{prefix}capTwinGapMin", f"{min(gaps):+.3f}")
        put(f"{prefix}capTwinGapMax", f"{max(gaps):+.3f}")
        put(f"{prefix}capNtwinsAhead", sum(1 for g in gaps if g > 0))
    write(
        FIG / f"tab_capsweep_{stem}_body.tex",
        "\n".join(
            f"${c:g}$ & {NUM[t + 'TEtaC']} & {NUM[t + 'bPriorMax']} & {NUM[t + 'overMedian']} & {NUM[t + 'satOne']} & {NUM[t + 'raw']} & {NUM[t + 'elkan']} & {NUM[t + 'plIsoPrior']} & {NUM.get(t + 'Nraw', '--')} & {NUM.get(t + 'NplIsoPrior', '--')} \\\\"
            for c, t in sorted(rows)
        )
        + "\n",
    )


def emit_tie(prefix, tag_s, tie):
    """Tie-attribution macros ({dataset}_tie.json) for the uncapped weighted model."""
    r = next(v for v in tie["models"].values() if v.get("cap") is None)
    put(f"{tag_s}tieCellsExactOne", f"{100 * r['frac_cells_exact_1']:.1f}")
    put(f"{tag_s}tieRowsGeOne", f"{100 * r['saturated_cells_per_row']['frac_rows_ge1']:.0f}")
    put(f"{tag_s}tieRowsGeK", f"{100 * r['saturated_cells_per_row']['frac_rows_ge_k']:.0f}")
    put(f"{tag_s}tieCellsPerRowMean", f"{r['saturated_cells_per_row']['mean']:.2f}")
    put(f"{tag_s}tieColumnOrder", f3(r["column_order"]["map7_all"]))
    if "unweighted_order" in r:
        put(f"{tag_s}tieRandom", f3(r["random"]["map7_all_mean"]))
        put(f"{tag_s}tieUnwOrder", f3(r["unweighted_order"]["map7_all"]))
        put(f"{tag_s}tieOracle", f3(r["oracle"]["map7_all"]))
        if r.get("recovered_share_unweighted_order") is not None:
            put(f"{prefix}tieShareUnw", f"{100 * r['recovered_share_unweighted_order']:.0f}")
            put(f"{prefix}tieShareOracle", f"{100 * r['recovered_share_oracle']:.0f}")
    put(f"{prefix}tieNraw", f3(tie["N_raw"]["map7_all"]))


def emit_seeds(prefix, sd):
    """Mean +- SD over the 90% train-row draws ({dataset}_seeds.json)."""
    su = sd["summary"]
    if not su:
        raise KeyError("no draws")
    put(f"{prefix}seedN", sd["_meta"]["n_draws"])
    for key, tag, scale in (
        ("S_raw_te", "seedSraw", 1),
        ("N_raw_te", "seedNraw", 1),
        ("S_per_label_iso_prior_te", "seedSplIsoPrior", 1),
        ("N_per_label_iso_prior_te", "seedNplIsoPrior", 1),
        ("S_pooled_iso_te", "seedSpooled", 1),
        ("S_oracle_te", "seedSceil", 1),
        ("N_oracle_te", "seedNceil", 1),
        ("S_elkan_inversion_known_w_te", "seedSelkan", 1),
        ("S_saturation_frac_exact_1", "seedSsatOne", 100),
        ("loss_share_odds_shift", "seedOddsShare", 100),
    ):
        v = su[key]
        mean, s = scale * v["mean"], (scale * v["sd"] if v["sd"] is not None else None)
        fmt = ".1f" if scale == 100 else ".3f"
        put(f"{prefix}{tag}", f"{mean:{fmt}}" if s is None else f"{mean:{fmt}} \\pm {s:{fmt}}")
    # audit round 12: the headline gap (unweighted raw minus the repaired weighted arm) over the draws, beside the
    # bootstrap interval that holds the trained pair fixed; sample SD as in the summary block
    gaps = [d["N_raw"]["map7_te"] - d["S_per_label_iso_prior"]["map7_te"]
            for d in sd.get("draws", []) if "N_raw" in d and "S_per_label_iso_prior" in d]
    if len(gaps) >= 2:
        m = sum(gaps) / len(gaps)
        g_sd = (sum((g - m) ** 2 for g in gaps) / (len(gaps) - 1)) ** 0.5
        put(f"{prefix}seedNminusSplIsoPrior", f"{m:.3f} \\pm {g_sd:.3f}")


def _median(xs):
    xs = sorted(xs)
    m = len(xs)
    return xs[m // 2] if m % 2 else 0.5 * (xs[m // 2 - 1] + xs[m // 2])


def emit_shift_ratio(tag_s, lad, s_key):
    """How much of the intended shift the learner actually put in.

    b_j solves mean_i sigmoid(logit q_ij + b) = pi_j by bisection on [-SEARCH_BOUND, SEARCH_BOUND].
    On a label with a cell at exactly 1.0 that equation has no solution driven by the model: the
    clipped cells contribute a constant whatever b is, so the bisection settles wherever the
    remaining cells put it, which is typically just under the bound. Filtering on |b| < SEARCH_BOUND
    alone therefore keeps labels whose b_j is an artefact of the clip (measured: 4 of the 9 labels
    it kept on Santander LightGBM, 7 of 9 on the Santander MLP). b_j is identifiable only where no
    cell saturates, so that is the filter."""
    import math

    m = lad[s_key]
    pm = m["prior_match_shift_label_free"]
    sat = m["saturation"]["frac_exact_1_per_label"]
    keep, dropped_sat = [], 0
    for b, w, s in zip(pm["shift_b"], pm["ln_w"], sat, strict=True):
        if b is None or w == 0 or abs(b) >= SEARCH_BOUND:
            continue
        if s > 0:  # a saturated cell makes b_j unidentifiable, not large
            dropped_sat += 1
            continue
        keep.append(b / w)
    put(f"{tag_s}nSatDroppedShift", dropped_sat)
    put(f"{tag_s}nLabelsShift", len(pm["shift_b"]))
    if len(keep) < MIN_IDENT_LABELS:
        # too few identifiable labels to quote a median; the paper must say so instead
        put(f"{tag_s}nIdentShift", len(keep))
        return
    median = _median(keep)
    put(f"{tag_s}bOverLnwMedian", f"{median:.2f}")
    put(f"{tag_s}nIdentShift", len(keep))
    put(f"{tag_s}bOverLnwMin", f"{min(keep):.2f}")
    put(f"{tag_s}bOverLnwMax", f"{max(keep):.2f}")
    assert math.isfinite(median)


# deployable rungs of the ladder: the oracle ceiling is a reference, not something you can ship
CAP_RUNGS = (
    "raw",
    "elkan_inversion_known_w",
    "pooled_iso",
    "per_label_offset_prior",
    "per_label_platt_prior",
    "per_label_beta_prior",
    "prior_match_shift_label_free",
    "per_label_iso_prior",
)


def emit_cap_rungs(prefix, tag_s, lad):
    """Is per-label isotonic with the prior fallback really the best rung at every cap?

    The cap-sweep JSON carries only raw / inversion / per-label iso, so the full comparison has to
    come from the ladder file, which runs every rung on each capped model. Measured, it is not the
    best rung everywhere: on Santander at c=0.3 it is the worst, below doing nothing, and its own
    in-sample ceiling is below the raw score there, so no per-label isotonic map can help."""
    n_best = n_caps = 0
    for cap, tag in CAP_TAG.items():
        m = lad.get(f"S_weighted_mds{cap:g}")
        if m is None:
            continue
        vals = {
            k: m[k]["map7_te"]
            for k in CAP_RUNGS
            if isinstance(m.get(k), dict) and m[k].get("map7_te") is not None
        }
        if "per_label_iso_prior" not in vals:
            continue
        n_caps += 1
        best = max(vals.values())
        n_best += vals["per_label_iso_prior"] >= best - 1e-9
        t = f"{tag_s}mds{tag}"
        put(f"{t}Ceil", f3(m["oracle_in_sample_per_label_iso"]["map7_all"]))
        put(f"{t}PlBetaPrior", f3(vals["per_label_beta_prior"]))
        put(f"{t}BestRung", f3(best))
    put(f"{prefix}nCapsIsoBest", n_best)
    put(f"{prefix}nCapsRungs", n_caps)


def emit_shift_direct(tag_s, cap, s_key):
    """Second, instrument-independent reading of the realized shift, for the matched pairs where the
    cap sweep ran: the per-label median of logit(S) - logit(N) over the cells strictly inside
    (1e-6, 1-1e-6) in BOTH models. No bisection and no clipped cell enters it, so it cannot inherit
    the artefact above. It needs the unweighted twin, which is why it is the check and not the
    headline: the prevalence-matching shift is label-free and deployable without a matched pair."""
    m = cap["models"][s_key]
    lnw = m["ln_w_per_label"]
    bd = m["b_direct"]["per_label"]
    n_inner = m["b_direct"]["n_inner_cells_per_label"]
    keep = [
        b / w
        for b, w, n in zip(bd, lnw, n_inner, strict=True)
        if b is not None and w not in (0, None) and n > 0
    ]
    if len(keep) < MIN_IDENT_LABELS:
        raise KeyError("too few labels with unclipped cells for the direct shift")
    put(f"{tag_s}bDirectOverLnwMedian", f"{_median(keep):.2f}")
    put(f"{tag_s}nDirectShift", f"{len(keep):,}")


def emit_mlp_all(prefix, tag, res):
    """All-product Instacart MLP ladder (chunked.py: instacart_mlp_all_ladder_{wr,w1}.json)."""
    mp = res["map7"]
    put(f"{prefix}nLabels", f"{res['L']:,}")
    put(f"{prefix}nTest", f"{res['n_test']:,}")
    put(f"{prefix}wMax", f"{res['w_true']['max']:,.0f}")
    put(f"{prefix}wMedian", f"{res['w_true']['median']:,.0f}")
    put(f"{prefix}popMAP", f3(mp["popularity"]["map7_te"]))
    put(f"{tag}raw", f3(mp["raw"]["map7_te"]))
    put(f"{tag}plIsoPrior", f3(mp["per_label_iso_prior"]["map7_te"]))
    put(f"{tag}plIsoId", f3(mp["per_label_iso_identity"]["map7_te"]))
    put(f"{tag}labelFree", f3(mp["prior_match_label_free"]["map7_te"]))
    put(f"{tag}elkan", f3(mp["elkan_inversion_known_w"]["map7_te"]))
    put(f"{tag}whatifPi", f3(mp["whatif_from_pi"]["map7_te"]))
    put(f"{tag}satOne", f"{100 * res['saturation']['frac_exact_1']:.1f}")
    put(f"{tag}satZero", f"{100 * res['saturation']['frac_exact_0']:.1f}")
    put(f"{tag}auc", f3(res["within_label_auc_mean_sub200k"]))
    put(f"{tag}nDead", f"{res['dead_labels']['n_dead_in_cal_split']:,}")
    put(f"{tag}nDeadVal", f"{res['dead_labels']['n_dead_in_val']:,}")
    put(f"{tag}nCappedShift", res["prior_match_shift_label_free"]["n_at_search_bound"])
    put(f"dep{tag}raw", f3(res["deploy"]["raw"]["map7_all"]))
    put(f"dep{tag}plIsoPrior", f3(res["deploy"]["per_label_iso_prior"]["map7_all"]))


# Table 1 (v3): (Santander, Instacart) x (LightGBM, MLP) x (w=r, w=1); "--" where a result is not available yet
COLS_V3 = [
    ("S", ""),
    ("N", ""),
    ("MS", "M"),
    ("MN", "M"),
    ("IS", "I"),
    ("IN", "I"),
    ("IMS", "IM"),
    ("IMN", "IM"),
]


def _c3(tag, key, bold=False):
    v = str(NUM.get(f"{tag}{key}", "--"))
    return f"\\textbf{{{v}}}" if bold and v != "--" else v


def write_ladder_v3():
    rows = [
        ("raw score", lambda t, p: _c3(t, "raw")),
        (
            "analytic inversion with $w_j$",
            lambda t, p: _c3(t, "elkan") if t.endswith("S") else "--",
        ),
        ("per-label iso, dead$\\to$prior", lambda t, p: _c3(t, "plIsoPrior", bold=True)),
        ("pooled (shared) isotonic", lambda t, p: _c3(t, "pooled")),
        ("popularity (train prevalence)", lambda t, p: str(NUM.get(f"{p}popMAP", "--"))),
        None,
        ("oracle per-label ceiling", lambda t, p: _c3(t, "ceil")),
        ("mean within-label AUC", lambda t, p: _c3(t, "auc")),
        ("cells at $1.0$ (\\%)", lambda t, p: _c3(t, "satOne")),
        ("labels without calibration positives", lambda t, p: _c3(t, "nDead")),
    ]
    write(
        FIG / "tab_ladder_v3_body.tex",
        "\n".join(
            "\\midrule"
            if row is None
            else f"{row[0]} & " + " & ".join(row[1](t, p) for t, p in COLS_V3) + " \\\\"
            for row in rows
        )
        + "\n",
    )


# ---------------------------------------------------------------- Santander ladder
lad = load("santander_ladder.json")
S, W, N = lad["S_lgbm_spw"], lad["W_wgboost"], lad["N_lgbm_unweighted"]
pop = lad["popularity_train_prevalence"]["map7_te"]
rows = [("S", S), ("W", W), ("N", N)]
Nh = lad.get("Nh_lgbm_unweighted_100")  # earlier 100-tree, subsampled run (4th column)
if Nh:
    rows.append(("Nh", Nh))
csp = lad.get("calibration_split_positives")
if csp:
    put("calPosMinAlive", csp["cal_pos_min_alive"])
    put("calPosMedAlive", f"{csp['cal_pos_median_alive']:,.0f}")
    put("nDeadTest", len(csp["dead_in_test_idx"]))
    put("nDeadCalAlsoTest", len(set(csp["dead_in_cal_idx"]) & set(csp["dead_in_test_idx"])))
put("nTest", f"{lad['_meta']['n_test']:,}")
put("nTrain", f"{lad['_meta']['n_train']:,}")
put("nLabels", 24)
put("nVal", f"{lad['_meta']['cal_split']['n_val']:,}")
put("wMax", f"{max(lad['_meta']['scale_pos_weight_S']):,.0f}")
put("wMin", f"{min(lad['_meta']['scale_pos_weight_S']):,.0f}")
put("popMAP", f3(pop))
for tag, r in rows:
    put(f"{tag}raw", f3(r["raw"]["map7_te"]))
    put(f"{tag}plIsoId", f3(r["per_label_iso_identity"]["map7_te"]))
    put(f"{tag}plIsoPrior", f3(r["per_label_iso_prior"]["map7_te"]))
    put(f"{tag}plIsoExcl", f3(r["per_label_iso_exclude"]["map7_te"]))
    put(f"{tag}pooled", f3(r["pooled_iso"]["map7_te"]))
    put(f"{tag}ceil", f3(r["oracle_in_sample_per_label_iso"]["map7_all"]))
    put(f"{tag}auc", f3(r["within_label_auc_mean_sub200k"]))
    put(f"{tag}satOne", f"{100 * r['saturation']['frac_exact_1']:.1f}")
    put(f"{tag}satZero", f"{100 * r['saturation']['frac_exact_0']:.1f}")
    put(f"{tag}nDead", r["per_label_iso_identity"]["n_dead_in_cal"])
put("SplIsoIdRel", pct(S["per_label_iso_identity"]["map7_te"] / S["raw"]["map7_te"] - 1))
put("SplIsoPriorRel", pct(S["per_label_iso_prior"]["map7_te"] / S["raw"]["map7_te"] - 1))
put("WplIsoIdRel", pct(W["per_label_iso_identity"]["map7_te"] / W["raw"]["map7_te"] - 1))
put("WplIsoPriorRel", pct(W["per_label_iso_prior"]["map7_te"] / W["raw"]["map7_te"] - 1))
put("NplIsoPriorRel", pct(N["per_label_iso_prior"]["map7_te"] / N["raw"]["map7_te"] - 1))
put("Selkan", f3(S["elkan_inversion_known_w"]["map7_all"]))
# three-way decomposition of the weighted model's loss (all from the ladder)
loss = N["raw"]["map7_te"] - S["raw"]["map7_te"]
put("Sloss", f3(loss))
put(
    "tieShare",
    f"{100 * (N['raw']['map7_te'] - S['oracle_in_sample_per_label_iso']['map7_all']) / loss:.0f}",
)
put(
    "repairShare", f"{100 * (S['per_label_iso_prior']['map7_te'] - S['raw']['map7_te']) / loss:.0f}"
)
put(
    "ceilShare",
    f"{100 * (S['oracle_in_sample_per_label_iso']['map7_all'] - S['raw']['map7_te']) / loss:.0f}",
)
put(
    "elkanShare",
    f"{100 * (S['elkan_inversion_known_w']['map7_all'] - S['raw']['map7_te']) / loss:.0f}",
)
put("SceilGap", f3(N["raw"]["map7_te"] - S["oracle_in_sample_per_label_iso"]["map7_all"]))
put(
    "SplIsoPriorCeilGap",
    f3(S["oracle_in_sample_per_label_iso"]["map7_all"] - S["per_label_iso_prior"]["map7_te"]),
)
b = S["prior_match_shift_label_free"]["shift_b"]
# not identifiable = ran to the bisection bound OR pinned by a saturated cell (see emit_shift_ratio)
put(
    "nCappedShift",
    sum(
        1
        for x, s in zip(b, S["saturation"]["frac_exact_1_per_label"], strict=True)
        if x is None or abs(x) >= SEARCH_BOUND or s > 0
    ),
)
for kind in ("offset", "platt", "beta"):
    if f"per_label_{kind}_prior" in S:
        for tag, r in rows:
            put(f"{tag}pl{kind.capitalize()}Prior", f3(r[f"per_label_{kind}_prior"]["map7_te"]))
        put(
            f"{kind}Share",
            f"{100 * (S[f'per_label_{kind}_prior']['map7_te'] - S['raw']['map7_te']) / loss:.0f}",
        )
put(
    "labelFreeShare",
    f"{100 * (S['prior_match_shift_label_free']['map7_te'] - S['raw']['map7_te']) / loss:.0f}",
)
put("SplIsoPriorFour", f"{S['per_label_iso_prior']['map7_te']:.4f}")
put("SceilFour", f"{S['oracle_in_sample_per_label_iso']['map7_all']:.4f}")
put(
    "WplPlattIsoGap",
    f3(W["per_label_iso_prior"]["map7_te"] - W["per_label_platt_prior"]["map7_te"])
    if "per_label_platt_prior" in W
    else "",
)
put(
    "NplPlattIsoGap",
    f3(N["per_label_iso_prior"]["map7_te"] - N["per_label_platt_prior"]["map7_te"])
    if "per_label_platt_prior" in N
    else "",
)
put(
    "NplBetaIsoGap",
    f3(N["per_label_iso_prior"]["map7_te"] - N["per_label_beta_prior"]["map7_te"])
    if "per_label_beta_prior" in N
    else "",
)
dd = W["per_label_iso_identity"].get("dead_label_diagnostics")
if dd:
    put("WdeadMeanInTop", f"{dd['mean_dead_labels_in_top7']:.2f}")
    put("WdeadAllRowsPct", f"{100 * dd['frac_rows_all_dead_in_top7']:.0f}")
    put("WdeadRawMean", f"{dd['mean_raw_score_dead_labels']:.3f}")
    put("WaliveCalMax", f"{dd['max_mean_calibrated_score_alive_labels']:.4f}")
put("SlabelFree", f3(S["prior_match_shift_label_free"]["map7_te"]))

TAGS = [
    t for t, _ in rows if t != "Nh"
]  # main table: S, W, N; the earlier run goes to the appendix
if csp and "n_rows_with_positives_te" in lad.get("_meta", {}):
    pass
# share of evaluation rows with at least one positive (MAP averages over these rows only)
try:
    _bs = load("santander_bootstrap.json")
    _n_te_rows = lad["_meta"]["n_test"] - lad["_meta"]["cal_split"]["n_val"]
    put("fracRowsWithPos", f"{100 * _bs['_meta']['n_rows_with_positives_te'] / _n_te_rows:.1f}")
    put("nEvalRows", f"{_n_te_rows:,}")
except (FileNotFoundError, KeyError):
    pass


def _cols(key, bold=False, fmt=None):
    cells = []
    for t in TAGS:
        v = NUM.get(f"{t}{key}", "--") if fmt is None else fmt(t)
        cells.append(f"\\textbf{{{v}}}" if bold else str(v))
    return " & ".join(cells)


tab_ladder = "\n".join(
    [
        f"raw score & {_cols('raw')} \\\\",
        f"per-label iso, dead$\\to$identity & {_cols('plIsoId')} \\\\",
        f"per-label iso, dead$\\to$prior & {_cols('plIsoPrior', bold=True)} \\\\",
        f"per-label iso, dead$\\to$excluded & {_cols('plIsoExcl')} \\\\",
        *(
            [
                f"per-label logit shift (intercept only), dead$\\to$prior & {_cols('plOffsetPrior')} \\\\"
            ]
            if "SplOffsetPrior" in NUM
            else []
        ),
        *(
            [
                f"per-label Platt, dead$\\to$prior & {_cols('plPlattPrior')} \\\\",
                f"per-label beta, dead$\\to$prior & {_cols('plBetaPrior')} \\\\",
            ]
            if "SplPlattPrior" in NUM
            else []
        ),
        f"pooled (shared) isotonic & {_cols('pooled')} \\\\",
        f"label-free prevalence shift & {NUM['SlabelFree']} & "
        + " & ".join("--" for _ in TAGS[1:])
        + " \\\\",
        "popularity (train prevalence) & " + " & ".join(str(NUM["popMAP"]) for _ in TAGS) + " \\\\",
        "\\midrule",
        f"oracle per-label ceiling & {_cols('ceil')} \\\\",
        f"mean within-label AUC & {_cols('auc')} \\\\",
        f"cells at 1.0 / 0.0 (\\%) & {_cols('', fmt=lambda t: str(NUM[t + 'satOne']) + ' / ' + str(NUM[t + 'satZero']))} \\\\",
    ]
)
write(FIG / "tab_ladder_body.tex", tab_ladder + "\n")
if Nh:  # appendix: the matched control against the earlier 100-tree, subsampled run
    keys = [
        ("raw score", "raw"),
        ("per-label iso, dead$\\to$identity", "plIsoId"),
        ("per-label iso, dead$\\to$prior", "plIsoPrior"),
        ("per-label iso, dead$\\to$excluded", "plIsoExcl"),
        ("per-label logit shift (intercept only)", "plOffsetPrior"),
        ("per-label Platt", "plPlattPrior"),
        ("per-label beta", "plBetaPrior"),
        ("pooled (shared) isotonic", "pooled"),
        ("oracle per-label ceiling", "ceil"),
        ("mean within-label AUC", "auc"),
    ]
    write(
        FIG / "tab_ladder_earlier_body.tex",
        "\n".join(
            f"{lab} & {NUM['N' + k]} & {NUM['Nh' + k]} \\\\"
            for lab, k in keys
            if "N" + k in NUM and "Nh" + k in NUM
        )
        + "\n",
    )
    put(
        "NhMaxAbsDiff",
        f"{max(abs(float(NUM['N' + k]) - float(NUM['Nh' + k])) for _, k in keys if k != 'auc' and 'N' + k in NUM and 'Nh' + k in NUM):.3f}",
    )

# ---------------------------------------------------------------- max_delta_step variants (B2)
for cfg, tag in (
    ("S_orig_lgbm_spw", "Sorig"),
    ("S_weighted_mds0.7", "Smdsa"),
    ("S_weighted_mds2", "Smdsb"),
):
    r = lad.get(cfg)
    if not r:
        continue
    put(f"{tag}raw", f3(r["raw"]["map7_te"]))
    put(f"{tag}satOne", f"{100 * r['saturation']['frac_exact_1']:.1f}")
    put(f"{tag}satZero", f"{100 * r['saturation']['frac_exact_0']:.1f}")
    put(f"{tag}plIsoPrior", f3(r["per_label_iso_prior"]["map7_te"]))
    put(f"{tag}pooled", f3(r["pooled_iso"]["map7_te"]))
    put(f"{tag}ceil", f3(r["oracle_in_sample_per_label_iso"]["map7_all"]))
    put(f"{tag}auc", f3(r["within_label_auc_mean_sub200k"]))
    if "elkan_inversion_known_w" in r:
        put(f"{tag}elkan", f3(r["elkan_inversion_known_w"]["map7_te"]))
        put(f"{tag}elkanAll", f3(r["elkan_inversion_known_w"]["map7_all"]))
        lo_ = N["raw"]["map7_te"] - r["raw"]["map7_te"]
        if lo_ > 0:
            put(
                f"{tag}elkanShare",
                f"{100 * (r['elkan_inversion_known_w']['map7_te'] - r['raw']['map7_te']) / lo_:.0f}",
            )
            put(
                f"{tag}repairShare",
                f"{100 * (r['per_label_iso_prior']['map7_te'] - r['raw']['map7_te']) / lo_:.0f}",
            )
    put(f"{tag}loss", f3(N["raw"]["map7_te"] - r["raw"]["map7_te"]))
    if (
        "prior_match_shift_label_free" in r
    ):  # realized per-label shift (prevalence matching), excluding unreachable labels
        bb = [abs(x) for x in r["prior_match_shift_label_free"]["shift_b"] if abs(x) < 39.9]
        put(f"{tag}shiftMax", f"{max(bb):.2f}" if bb else "--")
        put(
            f"{tag}nCapped",
            sum(1 for x in r["prior_match_shift_label_free"]["shift_b"] if abs(x) >= 39.9),
        )
# total logit movement a leaf step cap allows in T rounds at learning rate eta: T * eta * cap (design constants of the runs)
put("mdsBoundA", f"{60 * 0.05 * 0.7:.1f}")
put("mdsBoundB", f"{60 * 0.05 * 2.0:.1f}")
put("lnwMin", f"{min(__import__('math').log(w) for w in lad['_meta']['scale_pos_weight_S']):.1f}")
put("lnwMax", f"{max(__import__('math').log(w) for w in lad['_meta']['scale_pos_weight_S']):.1f}")
if "Smdsaraw" in NUM:
    put("SorigMinusS", f"{lad['S_orig_lgbm_spw']['raw']['map7_te'] - S['raw']['map7_te']:+.4f}")
    # Santander has its own dose-response: the same configuration was trained at
    # sqrt(r) and 10r as well. The paper used to say these arms did not exist.
    for _k, _tag in (("S_weighted_sqrt", "SsqrtRaw"), ("S_weighted_10r", "StenrRaw")):
        put(_tag, f3(lad[_k]["raw"]["map7_te"]))
    put("SsqrtPlIsoPrior", f3(lad["S_weighted_sqrt"]["per_label_iso_prior"]["map7_te"]))
    put("StenrPlIsoPrior", f3(lad["S_weighted_10r"]["per_label_iso_prior"]["map7_te"]))
    for _k, _tag in (("S_weighted_sqrt", "Ssqrt"), ("S_weighted_10r", "Stenr")):
        put(f"{_tag}SatOne", f"{100 * lad[_k]['saturation']['frac_exact_1']:.1f}")
    put("Selkan", f3(S["elkan_inversion_known_w"]["map7_te"]))  # same split as the mds rows
    mds_rows = [
        ("no cap (\\Sm)", "S"),
        ("no cap, earlier run", "Sorig"),
        ("cap $0.7$", "Smdsa"),
        ("cap $2$", "Smdsb"),
    ]
    lines = []
    for label, t in mds_rows:
        elk = NUM.get(f"{t}elkan", NUM.get("Selkan", "--"))
        lines.append(
            f"{label} & {NUM[t + 'raw']} & {NUM[t + 'satOne']} & {elk} & {NUM[t + 'plIsoPrior']} & {NUM[t + 'ceil']} & {NUM[t + 'auc']} \\\\"
        )
    write(FIG / "tab_mds_body.tex", "\n".join(lines) + "\n")

# ---------------------------------------------------------------- what-if decomposition
try:
    wi = load("santander_whatif.json")
    put("whatifN", f3(wi["N_raw"]))
    put("whatifIdeal", f3(wi["whatif_N_plus_a_lnw"]["1.0"]))
    put("whatifHalf", f3(wi["whatif_N_plus_a_lnw"]["0.5"]))
    put("whatifS", f3(wi["S_actual"]))
    put("oddsShare", f"{100 * wi['loss_share']['odds_shift_part']:.0f}")
    put("satShare", f"{100 * wi['loss_share']['residual_saturation_part']:.0f}")
    put("overlapWhatif", f"{wi['top7_overlap_N_vs_whatif']['mean']:.2f}")
    put("overlapS", f"{wi['top7_overlap_N_vs_S_actual']['mean']:.2f}")
    put("fracRowsChangedWhatif", f"{100 * wi['top7_overlap_N_vs_whatif']['frac_rows_changed']:.0f}")
    put("idealRel", pct(wi["whatif_N_plus_a_lnw"]["1.0"] / wi["N_raw"] - 1))
    put("SactualRel", pct(wi["S_actual"] / wi["N_raw"] - 1))
    # share of the loss that per-label isotonic recovers beyond the ideal odds-shift share
    odds_share = (wi["N_raw"] - wi["whatif_N_plus_a_lnw"]["1.0"]) / (wi["N_raw"] - wi["S_actual"])
    repair_share = (S["per_label_iso_prior"]["map7_te"] - S["raw"]["map7_te"]) / loss
    put("repairExtraShare", f"{100 * (repair_share - odds_share):.0f}")
except (FileNotFoundError, KeyError) as e:  # result not (yet) available in the expected schema
    print("skipped section:", _why(e))

# ---------------------------------------------------------------- bootstrap
try:
    bs = load("santander_bootstrap.json")
    put("bootB", bs["_meta"]["B"])
    put("bootN", f"{bs['_meta']['n_rows_with_positives_te']:,}")
    for key, tag in [
        ("S_per_label_iso_prior_minus_popularity", "ciSpriorMinusPop"),
        ("S_per_label_iso_identity_minus_popularity", "ciSidMinusPop"),
        ("W_per_label_iso_prior_minus_W_raw", "ciWprior"),
        ("N_per_label_iso_prior_minus_N_raw", "ciNprior"),
        ("N_raw_minus_S_per_label_iso_prior", "ciNminusS"),
    ]:
        d = bs["differences"][key]
        put(tag, f"{d['point']:+.3f}~[{d['ci95'][0]:+.3f},\\,{d['ci95'][1]:+.3f}]")
except (FileNotFoundError, KeyError) as e:  # result not (yet) available in the expected schema
    print("skipped section:", _why(e))

# ---------------------------------------------------------------- MULAN dose response
try:
    mu = load("mulan_dose_response.json")
    lines = []
    for name, d in mu["datasets"].items():
        for lname in mu["learners"]:
            for wname in mu["weight_schemes"]:
                c = d["cells"].get(f"{lname}|{wname}")
                if not c or "error" in c:
                    continue
                wi_ = c.get("map_whatif_unweighted_plus_lnw")
                lname_tex = lname.replace("_", "\\_")
                lines.append(
                    f"{name} & {d['L']} & {lname_tex} & {wname} & {c['map_raw']:.3f} & "
                    f"{'--' if wi_ is None else f'{wi_:.3f}'} & {c['map_elkan_inversion_known_w']:.3f} & {c['map_per_label_iso_identity']:.3f} & "
                    f"{c['map_per_label_iso_prior']:.3f} & {c['map_pooled_iso']:.3f} & {c['map_oracle_ceiling']:.3f} & {c['within_label_auc']:.3f} & "
                    f"{c['distinct_scores_per_label_test']:.1f} & {100 * c['sat_ge_1m1e9']:.1f} \\\\"
                )
    write(FIG / "tab_mulan_full_body.tex", "\n".join(lines) + "\n")
    # Split into parts of two datasets each so that each fits one page of the appendix.
    # The part COUNT follows the data: a fixed range(4) silently dropped the three
    # datasets added when the sweep went from 8 to 11, while the supplement went on
    # promising "every MULAN cell". The assert below makes that failure impossible.
    names = list(mu["datasets"])
    per_part = 2
    n_parts = -(-len(names) // per_part)
    covered, calls = [], []
    for part in range(n_parts):
        sel = set(names[per_part * part : per_part * (part + 1)])
        part_lines = [ln for ln in lines if ln.split(" & ")[0] in sel]
        covered += part_lines
        write(FIG / f"tab_mulan_full_part{part + 1}.tex", chr(10).join(part_lines) + chr(10))
        calls.append(
            BS
            + f"mulanfulltable{{All MULAN cells, part {part + 1} of {n_parts}.}}"
            + f"{{tab:mulan_full_{part + 1}}}{{figures/tab_mulan_full_part{part + 1}.tex}}"
        )
    assert covered == lines, (
        f"the per-cell tables print {len(covered)} of {len(lines)} MULAN rows; "
        "every dataset must appear in exactly one part"
    )
    # the supplement inputs this, so the number of printed tables always matches the data
    write(FIG / "tab_mulan_full_parts.tex", chr(10).join(calls) + chr(10))
    put("nMulanFullParts", n_parts)
    # compact headline: per dataset, lgbm_default w=1 vs w=r (raw / whatif / inversion / per-label prior / ceiling)
    comp = []
    try:
        calstats = load("mulan_cal_stats.json")["datasets"]
    except FileNotFoundError:
        calstats = {}
    for name, d in mu["datasets"].items():
        a = d["cells"].get("lgbm_default|w=1")
        b = d["cells"].get("lgbm_default|w=r")
        if not a or not b or "error" in a or "error" in b:
            continue
        calmed = f"{calstats[name]['cal_pos_per_label_median']:.0f}" if name in calstats else "--"
        # K = min(7, L) is the evaluated depth; on a dataset with L <= 7 it selects nothing, so the
        # metric measures ordering only. min r is reported because a label with r < 1 is
        # majority-positive, where w_j = r_j down-weights the positive class instead of up-weighting it.
        comp.append(
            f"{name} & {d['L']} & {min(7, d['L'])} & {d['n_fit']} & {d['n_test']} & {calmed} & "
            f"{d['r_neg_over_pos']['min']:.1f} & {d['r_neg_over_pos']['max']:.0f} & {d['popularity_map']:.3f} & {a['map_raw']:.3f} & {a['map_per_label_iso_prior']:.3f} & {b['map_raw']:.3f} & "
            f"{b['map_whatif_unweighted_plus_lnw']:.3f} & {b['map_elkan_inversion_known_w']:.3f} & {b['map_per_label_iso_prior']:.3f} & {b['map_oracle_ceiling']:.3f} & "
            f"{a['distinct_scores_per_label_test']:.0f} & {b['distinct_scores_per_label_test']:.0f} \\\\"
        )
    write(FIG / "tab_mulan_compact_body.tex", "\n".join(comp) + "\n")
    put("nMulan", len(mu["datasets"]))
    put("nLearners", len(mu["learners"]))
    dss = mu["datasets"].values()
    # datasets where the evaluated depth covers every label, so top-K selects nothing
    put("nMulanKeqL", sum(1 for d in dss if min(7, d["L"]) >= d["L"]))
    # datasets carrying a majority-positive label, where the recommended weight is a down-weight
    put("nMulanMajPos", sum(1 for d in dss if d["r_neg_over_pos"]["min"] < 1.0))
    put("nMulanMaxrMax", f"{max(d['r_neg_over_pos']['max'] for d in dss):.0f}")

    # named cells used in prose (never hand-typed)
    def cell(ds, lname, wname):
        return mu["datasets"][ds]["cells"].get(f"{lname}|{wname}", {})

    en1, enr = cell("enron", "lgbm_strong", "w=1"), cell("enron", "lgbm_strong", "w=r")
    if en1 and enr:
        put("enronStrongRawWone", f3(en1["map_raw"]))
        put("enronStrongRawWr", f3(enr["map_raw"]))
        put("enronStrongInvWr", f3(enr["map_elkan_inversion_known_w"]))
        put("enronStrongWhatifWr", f3(enr["map_whatif_unweighted_plus_lnw"]))
    me1, me10 = cell("medical", "lgbm_strong", "w=1"), cell("medical", "lgbm_strong", "w=10r")
    if me1 and me10:
        put("medStrongDistinctWone", f"{me1['distinct_scores_per_label_test']:.0f}")
        put("medStrongDistinctWtenr", f"{me10['distinct_scores_per_label_test']:.1f}")
        put("medStrongCeilWone", f3(me1["map_oracle_ceiling"]))
        put("medStrongCeilWtenr", f3(me10["map_oracle_ceiling"]))
    md = mu["datasets"].get("medical")
    if md:
        put("medL", md["L"])
        put("medDeadCal", md["n_labels_zero_pos_cal"])
        gaps = [
            c["map_per_label_iso_prior"] - c["map_per_label_iso_identity"]
            for c in md["cells"].values()
            if "error" not in c
        ]
        put("medIdVsPriorMaxGap", f"{max(gaps):.2f}")
    # genbase/XGBoost is the counter-example to "a distinct-score collapse sinks the ceiling":
    # the count collapses further than on medical and the ceiling and the inversion both hold
    _gx1 = mu["datasets"]["genbase"]["cells"]["xgb|w=1"]
    _gxr = mu["datasets"]["genbase"]["cells"]["xgb|w=r"]
    put("genbaseXgbDistinctWone", f"{_gx1['distinct_scores_per_label_test']:.1f}")
    put("genbaseXgbDistinctWr", f"{_gxr['distinct_scores_per_label_test']:.1f}")
    put("genbaseXgbCeilWone", f3(_gx1["map_oracle_ceiling"]))
    put("genbaseXgbCeilWr", f3(_gxr["map_oracle_ceiling"]))
    put("genbaseXgbInvWr", f3(_gxr["map_elkan_inversion_known_w"]))
    put("genbaseXgbRawWone", f3(_gx1["map_raw"]))
    put(
        "medStrongSatWtenr",
        f"{100 * mu['datasets']['medical']['cells']['lgbm_strong|w=10r']['sat_ge_1m1e9']:.2f}",
    )
    put("nMulanModest", sum(1 for d in mu["datasets"].values() if d["r_neg_over_pos"]["max"] < 100))
    # the modest-imbalance claim needs both scopes: the default learner alone is
    # one-signed, and across the five learners the bound is much wider
    modest = [n for n, d in mu["datasets"].items() if d["r_neg_over_pos"]["max"] < 100]
    _dl = [
        mu["datasets"][n]["cells"]["lgbm_default|w=r"]["map_raw"]
        - mu["datasets"][n]["cells"]["lgbm_default|w=1"]["map_raw"]
        for n in modest
    ]
    put("modestDefaultWorst", f"{min(_dl):+.3f}")
    put("modestDefaultBest", f"{max(_dl):+.3f}")
    _al = []
    for n in modest:
        for lname in mu["learners"]:
            c1 = mu["datasets"][n]["cells"].get(f"{lname}|w=1")
            cr = mu["datasets"][n]["cells"].get(f"{lname}|w=r")
            if c1 and cr and "error" not in c1 and "error" not in cr:
                _al.append((cr["map_raw"] - c1["map_raw"], n, lname))
    _lo, _hi = min(_al), max(_al)
    put("modestAnyWorst", f"{_lo[0]:+.3f}")
    put("modestAnyWorstCell", f"{_lo[1]} ({LNAME[_lo[2]]})")
    put("modestAnyBest", f"{_hi[0]:+.3f}")
    put(
        "nMulanLtSeventy",
        sum(1 for _n, d in mu["datasets"].items() if d["r_neg_over_pos"]["max"] < 70),
    )
    for ds, tag in (("birds", "birds"), ("medical", "med")):
        dd_ = mu["datasets"][ds]
        c1 = dd_["cells"]["lgbm_default|w=1"]
        put(f"{tag}Ncal", dd_["n_cal"])
        put(f"{tag}RawWone", f3(c1["map_raw"]))
        put(f"{tag}PlIsoPriorWone", f3(c1["map_per_label_iso_prior"]))
    gb = mu["datasets"]["genbase"]["cells"]
    put("genbaseDistinctWone", f"{gb['lgbm_default|w=1']['distinct_scores_per_label_test']:.0f}")
    put("genbaseDistinctWr", f"{gb['lgbm_default|w=r']['distinct_scores_per_label_test']:.0f}")
    mc = mu["datasets"]["medical"]["cells"]
    put("medLogregRawWone", f3(mc["logreg|w=1"]["map_raw"]))
    put("medLogregRawWr", f3(mc["logreg|w=r"]["map_raw"]))
    put("medXgbRawWone", f3(mc["xgb|w=1"]["map_raw"]))
    put("medXgbRawWr", f3(mc["xgb|w=r"]["map_raw"]))
    # datasets on which per-label iso (prior) hurts the unweighted model, by learner
    hurt = {}
    for name, d in mu["datasets"].items():
        for lname in mu["learners"]:
            c = d["cells"].get(f"{lname}|w=1", {})
            if c and "error" not in c and c["map_per_label_iso_prior"] < c["map_raw"] - 0.005:
                hurt.setdefault(name, []).append(lname)
    put("nHurtAllLearners", sum(1 for v in hurt.values() if len(v) == len(mu["learners"])))
    put("hurtDatasets", ", ".join(sorted(hurt)))
    # default LightGBM only: datasets where per-label iso (prior) lowers MAP@K by more than 0.005 at w=1
    deltas = {
        name: d["cells"]["lgbm_default|w=1"]["map_per_label_iso_prior"]
        - d["cells"]["lgbm_default|w=1"]["map_raw"]
        for name, d in mu["datasets"].items()
    }
    put("hurtDefaultDatasets", ", ".join(sorted(n for n, v in deltas.items() if v < -0.005)))
    put("nHurtDefault", sum(1 for v in deltas.values() if v < -0.005))
    put("maxAbsDeltaElsewhere", f"{max(abs(v) for n, v in deltas.items() if v >= -0.005):.3f}")
    try:
        cs = load("mulan_cal_stats.json")["datasets"]
        for name, s in cs.items():
            put(f"calPosMed{name.capitalize()}", f"{s['cal_pos_per_label_median']:.0f}")
        med_lines = []
        for name in mu["datasets"]:
            s = cs.get(name)
            if s:
                med_lines.append(
                    f"{name} & {s['n_cal']} & {s['cal_pos_per_label_median']:.0f} & {s['n_labels_lt10_cal_pos']} \\\\"
                )
        write(FIG / "tab_mulan_calstats_body.tex", "\n".join(med_lines) + "\n")
    except FileNotFoundError:
        pass
    # how often the what-if prediction is within 0.03 of the trained weighted model (default LightGBM, w=r)
    close = 0
    drops_modest = []
    for _name, d in mu["datasets"].items():
        b = d["cells"].get("lgbm_default|w=r", {})
        a = d["cells"].get("lgbm_default|w=1", {})
        if b and "error" not in b:
            close += abs(b["map_whatif_unweighted_plus_lnw"] - b["map_raw"]) <= 0.03
            if d["r_neg_over_pos"]["max"] < 100:
                drops_modest.append(a["map_raw"] - b["map_raw"])
    put("nWhatifClose", close)
    put("maxDropModest", f"{max(drops_modest):.3f}")
    put(
        "enronDefaultWhatifWr",
        f3(mu["datasets"]["enron"]["cells"]["lgbm_default|w=r"]["map_whatif_unweighted_plus_lnw"]),
    )
    put("enronDefaultRawWr", f3(mu["datasets"]["enron"]["cells"]["lgbm_default|w=r"]["map_raw"]))
    put(
        "genbaseDefaultWhatifWr",
        f3(
            mu["datasets"]["genbase"]["cells"]["lgbm_default|w=r"]["map_whatif_unweighted_plus_lnw"]
        ),
    )
    put(
        "genbaseDefaultRawWr", f3(mu["datasets"]["genbase"]["cells"]["lgbm_default|w=r"]["map_raw"])
    )
    # ------------------------------------------------------------ the collapse on MULAN
    # Corel5k and delicious are the two added datasets whose label count is in the regime
    # of Section 3. Read the collapse the same way as there: how far raw falls at w=r,
    # whether the loss is between labels (within-label AUC) rather than within them, and
    # whether the separable repair returns the pair to the unweighted level.
    HALF = 0.5
    cells_all, collapsed = [], []
    for name, d in mu["datasets"].items():
        for lname in mu["learners"]:
            c1 = d["cells"].get(f"{lname}|w=1")
            cr = d["cells"].get(f"{lname}|w=r")
            if not c1 or not cr or "error" in c1 or "error" in cr:
                continue
            cells_all.append((name, lname, c1, cr))
            if cr["map_raw"] < HALF * c1["map_raw"]:
                collapsed.append((name, lname, c1, cr))
    put("nDoseCells", len(cells_all))
    put("nCollapseCells", len(collapsed))
    # sensitivity of the "collapse" count to the (design-choice) threshold HALF
    for thr, tag in ((0.3, "PointThree"), (0.7, "PointSeven"), (0.9, "PointNine")):
        put(f"nCollapseCellsAt{tag}", sum(1 for _n, _l, c1, cr in cells_all if cr["map_raw"] < thr * c1["map_raw"]))
    put("collapseDatasets", ", ".join(sorted({n for n, _l, _a, _b in collapsed})))
    put("nDelCollapseLearners", sum(1 for n, _l, _a, _b in collapsed if n == "delicious"))
    put("nCorelCollapseLearners", sum(1 for n, _l, _a, _b in collapsed if n == "corel5k"))
    # whatever is left over, so the three counts always add up to nCollapseCells
    put(
        "nOtherCollapseCells",
        sum(1 for n, _l, _a, _b in collapsed if n not in ("delicious", "corel5k")),
    )
    # ECIR audit round 10: how many cells lose more than 0.05 of MAP@K at w=r, and on how many
    # datasets, so the abstract can give counts instead of "benign or mildly harmful on most"
    LOSS = 0.05
    lossy = [(n, l) for n, l, c1, cr in cells_all if cr["map_raw"] < c1["map_raw"] - LOSS]
    put("nLossCells", len(lossy))
    put("nLossDatasets", len({n for n, _l in lossy}))
    # per-dataset readings for the two, default LightGBM
    for name, tag in (("corel5k", "corel"), ("delicious", "del")):
        d = mu["datasets"][name]
        c1 = d["cells"]["lgbm_default|w=1"]
        cr = d["cells"]["lgbm_default|w=r"]
        put(f"{tag}L", f"{d['L']:,}")
        put(f"{tag}Nfit", f"{d['n_fit']:,}")
        put(f"{tag}NtestDose", f"{d['n_test']:,}")
        put(f"{tag}Maxr", f"{d['r_neg_over_pos']['max']:,.0f}")
        put(f"{tag}Pop", f3(d["popularity_map"]))
        put(f"{tag}DeadFit", d["n_labels_zero_pos_fit"])
        put(f"{tag}DeadCalDose", cr["n_dead_in_cal"])
        put(f"{tag}RawWone", f3(c1["map_raw"]))
        put(f"{tag}RawWr", f3(cr["map_raw"]))
        put(f"{tag}PlIsoPriorWone", f3(c1["map_per_label_iso_prior"]))
        put(f"{tag}PlIsoPriorWr", f3(cr["map_per_label_iso_prior"]))
        put(f"{tag}PlIsoIdWr", f3(cr["map_per_label_iso_identity"]))
        put(f"{tag}PooledWr", f3(cr["map_pooled_iso"]))
        put(f"{tag}InvWr", f3(cr["map_elkan_inversion_known_w"]))
        put(f"{tag}CeilWr", f3(cr["map_oracle_ceiling"]))
        put(f"{tag}AucWone", f"{c1['within_label_auc']:.3f}")
        put(f"{tag}AucWr", f"{cr['within_label_auc']:.3f}")
    # the two controls that keep us from naming a threshold: bibtex has the label count
    # without the weight spread, enron has the weight spread without the label count
    en = mu["datasets"]["enron"]
    put("enronL", f"{en['L']:,}")
    put("enronMaxr", f"{en['r_neg_over_pos']['max']:,.0f}")
    bx = mu["datasets"]["bibtex"]
    put("bibtexL", f"{bx['L']:,}")
    put("bibtexMaxr", f"{bx['r_neg_over_pos']['max']:,.0f}")
    put("bibtexRawWone", f3(bx["cells"]["lgbm_default|w=1"]["map_raw"]))
    put("bibtexRawWr", f3(bx["cells"]["lgbm_default|w=r"]["map_raw"]))
    # does the separable repair put the weighted arm back where the unweighted one sits
    # under the same calibrator? Measured on every learner of the two collapse datasets.
    gaps, pooled_gaps = [], []
    for name in ("corel5k", "delicious"):
        d = mu["datasets"][name]
        for lname in mu["learners"]:
            c1 = d["cells"].get(f"{lname}|w=1")
            cr = d["cells"].get(f"{lname}|w=r")
            if not c1 or not cr or "error" in c1 or "error" in cr:
                continue
            gaps.append(c1["map_per_label_iso_prior"] - cr["map_per_label_iso_prior"])
            pooled_gaps.append(c1["map_per_label_iso_prior"] - cr["map_pooled_iso"])
    put("maxRepairGapCollapse", f"{max(gaps):.3f}")
    put("minPooledGapCollapse", f"{min(pooled_gaps):.3f}")
    put("nRepairCollapseCells", len(gaps))
    # the shape of the sweep away from the collapse cells, so the abstract can state it
    # instead of asserting a monotone dose-response the data does not show
    gain_cells = mono_cells = 0
    for _n, d in mu["datasets"].items():
        for lname in mu["learners"]:
            c1 = d["cells"].get(f"{lname}|w=1")
            cr = d["cells"].get(f"{lname}|w=r")
            if not c1 or not cr or "error" in c1 or "error" in cr:
                continue
            if cr["map_raw"] >= HALF * c1["map_raw"] and cr["map_raw"] > c1["map_raw"]:
                gain_cells += 1
            seq = [
                d["cells"][f"{lname}|{w}"]["map_raw"]
                for w in mu["weight_schemes"]
                if f"{lname}|{w}" in d["cells"] and "error" not in d["cells"][f"{lname}|{w}"]
            ]
            if len(seq) == len(mu["weight_schemes"]) and all(
                seq[i] >= seq[i + 1] - 1e-12 for i in range(len(seq) - 1)
            ):
                mono_cells += 1
    put("nDoseGain", gain_cells)
    put("nDoseMonotone", mono_cells)
    # the prior-vs-identity fallback gap on Corel5k is a default-LightGBM reading, not the
    # dataset's: on XGBoost the two fallbacks are indistinguishable
    _cg = [
        d_["map_per_label_iso_prior"] - d_["map_per_label_iso_identity"]
        for lname in mu["learners"]
        if (d_ := mu["datasets"]["corel5k"]["cells"].get(f"{lname}|w=r")) and "error" not in d_
    ]
    put("corelIdGapMin", f"{min(_cg):.3f}")
    put("corelIdGapMax", f"{max(_cg):.3f}")
except (FileNotFoundError, KeyError) as e:  # result not (yet) available in the expected schema
    print("skipped section:", _why(e))

# ---------------------------------------------------------------- synthetic
try:
    sy = load("synthetic_check.json")
    import statistics as st

    groups: dict[tuple, list] = {}
    for c in sy["cells"]:
        groups.setdefault((c["prev_decades"], c["weight_exponent"]), []).append(c)
    lines = []
    for (pd_, e), cs in sorted(groups.items()):

        def m(path, cs=cs):
            vals = []
            for c in cs:
                v = c
                for k in path:
                    v = v[k]
                vals.append(v)
            return st.mean(vals)

        cells = [
            f"{pd_:.0f}",
            f"{e:.1f}",
            f"{m(['ln_w_spread']):.1f}",
            f"{m(['map_true_p']):.3f}",
            f"{m(['logreg', 'map_raw']):.3f}",
            f"{m(['logreg', 'map_elkan_inversion']):.3f}",
            f"{m(['lgbm_small', 'map_raw']):.3f}",
            f"{m(['lgbm_small', 'map_elkan_inversion']):.3f}",
            f"{m(['lgbm_small', 'map_oracle_ceiling']):.3f}",
            f"{100 * m(['lgbm_small', 'sat_ge_1m1e9']):.0f}",
            f"{m(['lgbm_large', 'map_raw']):.3f}",
            f"{m(['lgbm_large', 'map_elkan_inversion']):.3f}",
            f"{m(['lgbm_large', 'map_oracle_ceiling']):.3f}",
            f"{100 * m(['lgbm_large', 'sat_ge_1m1e9']):.0f}",
            f"{m(['xgb', 'map_raw']):.3f}",
            f"{m(['xgb', 'map_elkan_inversion']):.3f}",
            f"{m(['mlp_posweight', 'map_raw']):.3f}",
            f"{m(['mlp_posweight', 'map_elkan_inversion']):.3f}",
        ]
        lines.append(" & ".join(cells) + " \\\\")
    write(FIG / "tab_synthetic_body.tex", "\n".join(lines) + "\n")
    cfg = sy["config"]
    put("synL", cfg["L"])
    put("synN", f"{cfg['n_tr']:,}")
    put("synSeeds", len(cfg["seeds"]))
    put("synK", cfg["k"])
    g3 = groups.get((3.0, 1.0), [])
    if g3:
        put("synTrueD", f3(st.mean(c["map_true_p"] for c in g3)))
        put("synLRrawD", f3(st.mean(c["logreg"]["map_raw"] for c in g3)))
        put("synLRinvD", f3(st.mean(c["logreg"]["map_elkan_inversion"] for c in g3)))
        put("synLRrawDeZero", f3(st.mean(c["logreg"]["map_raw"] for c in groups[(3.0, 0.0)])))
        put("synSmallInvD", f3(st.mean(c["lgbm_small"]["map_elkan_inversion"] for c in g3)))
        put("synSmallCeilD", f3(st.mean(c["lgbm_small"]["map_oracle_ceiling"] for c in g3)))
        put("synSmallSatD", f"{100 * st.mean(c['lgbm_small']['sat_ge_1m1e9'] for c in g3):.0f}")
        put("synLargeRawD", f3(st.mean(c["lgbm_large"]["map_raw"] for c in g3)))
        put("synLargeInvD", f3(st.mean(c["lgbm_large"]["map_elkan_inversion"] for c in g3)))
        put("synLargeCeilD", f3(st.mean(c["lgbm_large"]["map_oracle_ceiling"] for c in g3)))
        put("synLargeSatD", f"{100 * st.mean(c['lgbm_large']['sat_ge_1m1e9'] for c in g3):.0f}")
        put("synXgbRawD", f3(st.mean(c["xgb"]["map_raw"] for c in g3)))
        put("synXgbInvD", f3(st.mean(c["xgb"]["map_elkan_inversion"] for c in g3)))
        put("synMlpInvD", f3(st.mean(c["mlp_posweight"]["map_elkan_inversion"] for c in g3)))
except (FileNotFoundError, KeyError) as e:  # result not (yet) available in the expected schema
    print("skipped section:", _why(e))

# ---------------------------------------------------------------- leaf lemma
try:
    lf = load("leaf_check.json")
    lines = []
    for name, d in lf["datasets"].items():
        for wname, t in d["tree_exact"].items():
            lines.append(
                f"{name} & {wname} & {100 * t['predicted_sat_from_lemma']:.1f} & {100 * t['measured_sat']:.1f} & {t['map_raw']:.3f} & {t['map_oracle_ceiling']:.3f} & {t['distinct_scores_per_label']:.0f} \\\\"
            )
    write(FIG / "tab_leaf_tree_body.tex", "\n".join(lines) + "\n")
    lines = []
    for name, d in lf["datasets"].items():
        for mc in lf["min_child"]:
            cells = [d["lgbm"][f"min_child={mc}|{w}"] for w in lf["weights"]]
            lines.append(
                f"{name} & {mc} & "
                + " & ".join(f"{100 * c['sat_ge_1m1e3']:.1f}" for c in cells)
                + " & "
                + " & ".join(f"{c['map_oracle_ceiling']:.3f}" for c in cells)
                + " \\\\"
            )
    write(FIG / "tab_leaf_lgbm_body.tex", "\n".join(lines) + "\n")
    all_sat = [c["sat_ge_1m1e3"] for d in lf["datasets"].values() for c in d["lgbm"].values()]
    put("leafLgbmMaxSat", f"{100 * max(all_sat):.0f}")
    # the single-tree implementation check saturates further than the LightGBM sweep, so the
    # two bounds are emitted separately and the prose can name which table each one belongs to
    tree_sat = [
        t["measured_sat"] for d in lf["datasets"].values() for t in d["tree_exact"].values()
    ]
    put("leafTreeMaxSat", f"{100 * max(tree_sat):.1f}")
    med = lf["datasets"]["medical"]["lgbm"]
    put("leafMedCeilFiftyWone", f3(med["min_child=50|w=1"]["map_oracle_ceiling"]))
    put("leafMedCeilFiftyWhundred", f3(med["min_child=50|w=100r"]["map_oracle_ceiling"]))
except (FileNotFoundError, KeyError) as e:  # result not (yet) available in the expected schema
    print("skipped section:", _why(e))

# ---------------------------------------------------------------- MULAN tau selection (recipe check)
try:
    tu = load("mulan_tau_select.json")
    put("nTauCands", len(tu["taus"]))
    put("tauList", ", ".join(str(t) for t in tu["taus"]))
    put("tauFolds", tu["cv"]["n_folds"])
    put("tauBootB", tu["bootstrap"]["B"])

    def ci_str(c):
        return f"{c['point']:+.3f}~[{c['ci95'][0]:+.3f},\\,{c['ci95'][1]:+.3f}]"

    lines = []
    hurt0 = hurt_sel = 0  # default LightGBM, w=1: CI of (calibrated - raw) entirely below zero
    n_shared = 0
    for name, d in tu["datasets"].items():
        c = d["cells"].get("lgbm_default|w=1")
        if not c or "error" in c:
            continue
        sel = c["choice"] if c["choice"] in ("shared", "raw") else f"$\\tau={c['tau_selected']}$"
        n_shared += c["choice"] == "shared"
        hurt0 += c["ci_tau0_minus_raw"]["ci95"][1] < 0
        hurt_sel += c["ci_selected_minus_raw"]["ci95"][1] < 0
        d_sel = "--" if c["choice"] == "raw" else ci_str(c["ci_selected_minus_raw"])
        lines.append(
            f"{name} & {d['n_cal']} & {d['n_test']} & {c['map_raw']:.3f} & {c['map_per_label_iso_prior_tau0']:.3f} & {ci_str(c['ci_tau0_minus_raw'])} & {sel} & {c['map_selected']:.3f} & {d_sel} & {c['map_shared']:.3f} \\\\"
        )
        tag = {
            "birds": "birds",
            "medical": "med",
            "flags": "flags",
            "genbase": "genbase",
            "enron": "enron",
            "corel5k": "corel",
            "delicious": "del",
        }.get(name)
        if tag:
            put(f"{tag}Ntest", d["n_test"])
            put(
                f"{tag}TauSel",
                c["choice"] if c["choice"] in ("shared", "raw") else str(c["tau_selected"]),
            )
            put(f"{tag}PlIsoTauSel", f3(c["map_selected"]))
            put(f"{tag}CiTauZero", ci_str(c["ci_tau0_minus_raw"]))
            put(f"{tag}CiTauSel", ci_str(c["ci_selected_minus_raw"]))
            put(f"{tag}Shared", f3(c["map_shared"]))
    write(FIG / "tab_mulan_tau_body.tex", "\n".join(lines) + "\n")
    put("nHurtTauZeroCI", hurt0)
    put("nHurtAfterTau", hurt_sel)
    put("nTauChoseShared", n_shared)
    # what-if CI at w=r (default LightGBM): how many datasets have |what-if - raw| CI covering 0
    wc = 0
    for name, d in tu["datasets"].items():
        c = d["cells"].get("lgbm_default|w=r", {})
        if c.get("ci_whatif_minus_raw"):
            lo_, hi_ = c["ci_whatif_minus_raw"]["ci95"]
            wc += lo_ <= 0 <= hi_
            tag = {"flags": "flags", "genbase": "genbase", "enron": "enron"}.get(name)
            if tag:
                put(f"{tag}CiWhatif", ci_str(c["ci_whatif_minus_raw"]))
    put("nWhatifCiCoversZero", wc)
    # across all learners and both weights: the worst outcome of the selection rule against raw, and where
    worst_cell = min(
        (
            (c["map_selected"] - c["map_raw"], name, key)
            for name, d in tu["datasets"].items()
            for key, c in d["cells"].items()
            if "error" not in c
        ),
        key=lambda t: t[0],
    )
    put("tauWorstSelMinusRaw", f"{worst_cell[0]:+.3f}")
    put(
        "tauWorstSelCell",
        f"{worst_cell[1]}, {LNAME[worst_cell[2].split('|')[0]]}, ${worst_cell[2].split('|')[1].replace('w=', 'w{=}')}$",
    )
    wc_ = tu["datasets"][worst_cell[1]]["cells"][worst_cell[2]]
    oof_ = wc_["oof_map_by_candidate"]
    put("tauWorstOofRaw", f3(oof_["raw"]))
    put(
        "tauWorstOofSel",
        f3(
            oof_["shared"]
            if wc_["choice"] == "shared"
            else oof_[f"per_label_tau{wc_['tau_selected']}"]
        ),
    )
    put("tauWorstOofMin", f3(min(oof_.values())))
    put("tauWorstTestRaw", f3(wc_["map_raw"]))
    put("tauWorstTestSel", f3(wc_["map_selected"]))
    put("tauWorstTestMin", f3(min(wc_["map_per_label_iso_prior_by_tau"].values())))
    # every cell where the selected candidate ends more than 0.01 below raw, named
    fails = [
        (name, key)
        for name, d in tu["datasets"].items()
        for key, c in d["cells"].items()
        if "error" not in c and c["map_selected"] < c["map_raw"] - 0.01
    ]
    put(
        "tauFailCells",
        "; ".join(
            f"{n} ({LNAME[k.split('|')[0]]}, ${k.split('|')[1].replace('w=', 'w{=}')}$)"
            for n, k in fails
        ),
    )
    # Table 6: non-raw selections whose paired interval lies entirely above zero
    put(
        "nTauSigGain",
        sum(
            1
            for d in tu["datasets"].values()
            for k, c in d["cells"].items()
            if k == "lgbm_default|w=1"
            and "error" not in c
            and c["choice"] != "raw"
            and c["ci_selected_minus_raw"]["ci95"][0] > 0
        ),
    )
    n_cells = sum(
        1 for d in tu["datasets"].values() for c in d["cells"].values() if "error" not in c
    )
    put("nTauCells", n_cells)
    # what the rule chose, over all cells: raw, the shared map, or a per-label map at each tau
    _choices = [
        c["choice"] if c["choice"] in ("shared", "raw") else f"tau{c['tau_selected']}"
        for d in tu["datasets"].values()
        for c in d["cells"].values()
        if "error" not in c
    ]
    put("nTauChoiceRaw", _choices.count("raw"))
    put("nTauChoiceShared", _choices.count("shared"))
    put("nTauChoicePerLabel", sum(1 for ch in _choices if ch.startswith("tau")))
    put("tauMax", max(tu["taus"]))
    put("nTauChoiceMaxTau", _choices.count(f"tau{max(tu['taus'])}"))
    put(
        "tauChoiceDist",
        ", ".join(f"$\\tau={t}$: {_choices.count(f'tau{t}')}" for t in tu["taus"]),
    )
    # the shared map is not a safe fallback: it is what the rule picked in its own worst cell
    shared_bad = [
        (name, k, c)
        for name, d in tu["datasets"].items()
        for k, c in d["cells"].items()
        if "error" not in c and c["map_shared"] < c["map_raw"] - 0.01
    ]
    put("nSharedBelowRaw", len(shared_bad))
    put("nSharedBelowRawWone", sum(1 for _n, k, _c in shared_bad if k.endswith("|w=1")))
    _sw = min(shared_bad, key=lambda t: t[2]["map_shared"] - t[2]["map_raw"])
    _swd = _sw[2]["map_shared"] - _sw[2]["map_raw"]
    put("sharedWorstDelta", f"{_swd:+.3f}")
    _swl, _sww = _sw[1].split("|")
    put("sharedWorstCell", f"{_sw[0]} ({LNAME[_swl]}, $w{{=}}{_sww[2:]}$)")
    put(
        "nTauSelBelowRaw",
        sum(
            1
            for d in tu["datasets"].values()
            for c in d["cells"].values()
            if "error" not in c and c["map_selected"] < c["map_raw"] - 0.01
        ),
    )
    # ECIR audit round 10: the size of the rule's worst failure, not only the count
    put(
        "tauSelWorstLoss",
        f"{max(c['map_raw'] - c['map_selected'] for d in tu['datasets'].values() for c in d['cells'].values() if 'error' not in c):.3f}",
    )
    put(
        "nTauZeroBelowRaw",
        sum(
            1
            for d in tu["datasets"].values()
            for c in d["cells"].values()
            if "error" not in c and c["map_per_label_iso_prior_tau0"] < c["map_raw"] - 0.01
        ),
    )
    put(
        "nTauChoseRaw",
        sum(
            1
            for d in tu["datasets"].values()
            for c in d["cells"].values()
            if "error" not in c and c["choice"] == "raw"
        ),
    )
    worst0 = min(
        c["map_per_label_iso_prior_tau0"] - c["map_raw"]
        for d in tu["datasets"].values()
        for c in d["cells"].values()
        if "error" not in c
    )
    put("tauWorstZeroMinusRaw", f"{worst0:+.3f}")
except (FileNotFoundError, KeyError) as e:  # result not (yet) available in the expected schema
    print("skipped section:", _why(e))

# ---------------------------------------------------------------- deployment protocol (calibrate on val period)
try:
    dp = load("santander_deploy.json")
    tagmap = {
        "unweighted": "depN",
        "weighted": "depS",
        "weighted_mds0.7": "depSmdsa",
        "weighted_mds2": "depSmdsb",
    }
    for cfg, tag in tagmap.items():
        r = dp.get(cfg)
        if not r:
            continue
        put(f"{tag}raw", f3(r["raw"]))
        put(f"{tag}plIsoId", f3(r["per_label_iso_identity"]["map7"]))
        put(f"{tag}plIsoPrior", f3(r["per_label_iso_prior"]["map7"]))
        put(f"{tag}plIsoExcl", f3(r["per_label_iso_exclude"]["map7"]))
        put(f"{tag}pooled", f3(r["pooled_iso"]))
        put(f"{tag}plOffsetPrior", f3(r["per_label_offset_prior"]))
        put(f"{tag}plPlattPrior", f3(r["per_label_platt_prior"]))
        put(f"{tag}ceil", f3(r["oracle_in_sample_per_label_iso"]))
        put(f"{tag}nDeadVal", r["per_label_iso_prior"]["n_dead_in_val"])
    if "depNraw" in NUM and "depSraw" in NUM:
        put("depPop", f3(dp["unweighted"]["popularity"]))
        put("nValRows", f"{dp['unweighted']['n_val']:,}")
        lo_ = dp["unweighted"]["raw"] - dp["weighted"]["raw"]
        put("depSloss", f3(lo_))
        put(
            "depSrepairShare",
            f"{100 * (dp['weighted']['per_label_iso_prior']['map7'] - dp['weighted']['raw']) / lo_:.0f}",
        )
        put(
            "depSoffsetShare",
            f"{100 * (dp['weighted']['per_label_offset_prior'] - dp['weighted']['raw']) / lo_:.0f}",
        )
        put(
            "depNprGain",
            f"{dp['unweighted']['per_label_iso_prior']['map7'] - dp['unweighted']['raw']:+.3f}",
        )
        put(
            "depSminusN",
            f"{dp['weighted']['per_label_iso_prior']['map7'] - dp['unweighted']['raw']:+.3f}",
        )
        # largest difference between the two protocols on the per-label isotonic (prior) rung
        put(
            "protoMaxDiff",
            f3(
                max(
                    abs(
                        dp["weighted"]["per_label_iso_prior"]["map7"]
                        - S["per_label_iso_prior"]["map7_te"]
                    ),
                    abs(
                        dp["unweighted"]["per_label_iso_prior"]["map7"]
                        - N["per_label_iso_prior"]["map7_te"]
                    ),
                )
            ),
        )
        rows_dep = [
            ("raw score", "raw"),
            ("per-label iso, dead$\\to$prior", "plIsoPrior"),
            ("per-label iso, dead$\\to$identity", "plIsoId"),
            ("per-label logit shift (intercept only)", "plOffsetPrior"),
            ("pooled (shared) isotonic", "pooled"),
            ("oracle per-label ceiling", "ceil"),
        ]
        write(
            FIG / "tab_deploy_body.tex",
            "\n".join(f"{lab} & {NUM['depS' + k]} & {NUM['depN' + k]} \\\\" for lab, k in rows_dep)
            + "\n",
        )
except (FileNotFoundError, KeyError) as e:  # result not (yet) available in the expected schema
    print("skipped section:", _why(e))

# ---------------------------------------------------------------- calibration-split size sweep (B3)
try:
    cz = load("santander_calsize.json")
    import statistics as st_

    lines = []
    band = None  # on the unweighted model N: smallest split at which per-label (prior) still beats the shared map
    lose = None  # on N: largest split at which per-label loses to the shared map
    s_pl_min, s_po_max = 1.0, 0.0
    max_sd = 0.0
    for fr in cz["fracs"]:
        cells = []
        for tag in ("S", "N"):
            rs = [r for r in cz["models"][tag] if r["frac"] == fr]
            pl = st_.mean(r["per_label_iso_prior"] for r in rs)
            po = st_.mean(r["pooled_iso"] for r in rs)
            raw_ = st_.mean(r["raw"] for r in rs)
            dead = st_.mean(r["n_dead"] for r in rs)
            med = st_.mean(r["cal_pos_median"] for r in rs)
            for k_ in ("per_label_iso_prior", "pooled_iso", "raw"):
                max_sd = max(max_sd, st_.pstdev([r[k_] for r in rs]))
            if tag == "S":  # split statistics are identical for both models (same rows): print once
                cells += [f"{rs[0]['n_cal']:,}", f"{med:.0f}", f"{dead:.1f}"]
            cells += [
                f"{raw_:.3f}",
                f"{pl:.3f}",
                f"{po:.3f}",
            ]
            # macro names must not contain digits (TeX stops the control sequence at the first digit)
            key = f"calsize{tag}" + {
                0.3: "ThirtyPct",
                0.1: "TenPct",
                0.03: "ThreePct",
                0.01: "OnePct",
                0.003: "PointThreePct",
            }.get(
                fr,
                "Frac"
                + str(fr)
                .replace(".", "p")
                .replace("0", "Zero")
                .replace("1", "One")
                .replace("3", "Three"),
            )
            put(f"{key}Pl", f3(pl))
            put(f"{key}Pooled", f3(po))
            put(f"{key}Raw", f3(raw_))
            put(f"{key}Dead", f"{dead:.1f}")
            put(f"{key}Ncal", f"{rs[0]['n_cal']:,}")
            put(f"{key}Med", f"{med:.0f}")
            if tag == "N":
                if pl > po:
                    band = (fr, rs[0]["n_cal"], med)
                elif lose is None:
                    lose = (fr, rs[0]["n_cal"], med, pl, raw_)
            else:
                s_pl_min = min(s_pl_min, pl)
                s_po_max = max(s_po_max, po)
        lines.append(f"{fr} & " + " & ".join(cells) + " \\\\")
    write(FIG / "tab_calsize_body.tex", "\n".join(lines) + "\n")
    if band:
        put("calsizeSmallestFracPlWins", str(band[0]))
        put("calsizeSmallestNcalPlWins", f"{band[1]:,}")
        put("calsizeSmallestMedPlWins", f"{band[2]:.0f}")
    if lose:
        put("calsizeLoseFrac", str(lose[0]))
        put("calsizeLoseNcal", f"{lose[1]:,}")
        put("calsizeLoseMed", f"{lose[2]:.0f}")
        put("calsizeLosePl", f3(lose[3]))
        put("calsizeLoseRaw", f3(lose[4]))
    put("calsizeSplMin", f3(s_pl_min))
    put("calsizeSpooledMax", f3(s_po_max))
    put("calsizeMaxSd", f"{max_sd:.4f}")
except (FileNotFoundError, KeyError) as e:  # result not (yet) available in the expected schema
    print("skipped section:", _why(e))

# ---------------------------------------------------------------- dead-label frequency (gate G)
try:
    df_ = load("dead_label_frequency.json")
    sa = df_["santander"]["by_frac"]
    put("deadFreqSantOnePct", f"{sa['0.01']['dead_mean']:.1f}")
    put("deadFreqSantTenPct", f"{sa['0.1']['dead_mean']:.1f}")
    put("deadFreqSantThirtyPct", f"{sa['0.3']['dead_mean']:.1f}")
    put("deadFreqSantOnePctNcal", f"{sa['0.01']['n_cal']:,}")
    n_any = sum(1 for r in df_["mulan"].values() if r["by_frac"]["0.3"]["dead_mean"] > 0)
    put("nMulanDeadAtThirty", n_any)
    n_any10 = sum(1 for r in df_["mulan"].values() if r["by_frac"]["0.1"]["dead_mean"] > 0)
    put("nMulanDeadAtTen", n_any10)
    put("deadFreqMedicalThirty", f"{df_['mulan']['medical']['by_frac']['0.3']['dead_mean']:.0f}")
    put("deadFreqEnronThirty", f"{df_['mulan']['enron']['by_frac']['0.3']['dead_mean']:.1f}")
    put("deadFreqBirdsTen", f"{df_['mulan']['birds']['by_frac']['0.1']['dead_mean']:.1f}")
    # implementation survey of single-class calibration windows (docs/dead_label_survey_20260907.md
    # in the thesis repository): 17 implementation rows across 11 code bases, one identity pass-through
    put("nSurveyImpl", 17)
except (FileNotFoundError, KeyError) as e:  # result not (yet) available in the expected schema
    print("skipped section:", _why(e))

# ---------------------------------------------------------------- v3: Instacart, MLP, cap sweep, ties, draws, all products
# Everything below is appended after the v2 macros, so the first 408 lines of numbers.tex do not move.
put(
    "InLabels", "4,000"
)  # top-N products of the Instacart matched pair (label_meta.json; overwritten from the ladder JSON)
LADDERS = [  # prefix, tag_s, tag_n, S key, N key, S config, N config, results stem
    ("I", "IS", "IN", "S_lgbm_spw", "N_lgbm_unweighted", "weighted", "unweighted", "instacart"),
    ("M", "MS", "MN", "S_mlp_posweight", "N_mlp_unweighted", "wr", "w1", "santander_mlp"),
    ("IM", "IMS", "IMN", "S_mlp_posweight", "N_mlp_unweighted", "wr", "w1", "instacart_mlp"),
]
for prefix, tag_s, tag_n, s_key, n_key, s_cfg, n_cfg, stem in LADDERS:
    try:
        emit_ladder_generic(
            prefix,
            tag_s,
            tag_n,
            load(f"{stem}_ladder.json"),
            s_key,
            n_key,
            whatif=_try_load(f"{stem}_whatif.json"),
            bootstrap=_try_load(f"{stem}_bootstrap.json"),
        )
    except (FileNotFoundError, KeyError) as e:  # result not (yet) available in the expected schema
        print("skipped section:", _why(e))
    try:
        emit_deploy_generic(prefix, tag_s, tag_n, load(f"{stem}_deploy.json"), s_cfg, n_cfg)
    except (FileNotFoundError, KeyError) as e:
        print("skipped section:", _why(e))
    try:
        # how far the deployment protocol moves the per-label isotonic rung away from the
        # test-split one, so the text quotes a measured bound rather than "to the third decimal"
        _dp = load(f"{stem}_deploy.json")
        _ld = load(f"{stem}_ladder.json")
        _diffs = [
            abs(
                _dp[cfg]["per_label_iso_prior"]["map7"] - _ld[key]["per_label_iso_prior"]["map7_te"]
            )
            for cfg, key in ((s_cfg, s_key), (n_cfg, n_key))
        ]
        put(f"{prefix}protoMaxDiffPair", f3(max(_diffs)))
    except (FileNotFoundError, KeyError) as e:
        print("skipped section:", _why(e))
for prefix, tag_s, stem in (("", "S", "santander"), ("I", "IS", "instacart")):
    try:
        emit_capsweep(prefix, tag_s, load(f"{stem}_capsweep.json"), stem)
    except (FileNotFoundError, KeyError) as e:
        print("skipped section:", _why(e))
    try:
        emit_tie(prefix, tag_s, load(f"{stem}_tie.json"))
    except (FileNotFoundError, KeyError, StopIteration) as e:
        print("skipped section:", _why(e))
    try:
        emit_seeds(prefix, load(f"{stem}_seeds.json"))
    except (FileNotFoundError, KeyError) as e:
        print("skipped section:", _why(e))
for cfg, tag in (("wr", "IMAS"), ("w1", "IMAN")):
    try:
        emit_mlp_all("IMA", tag, load(f"instacart_mlp_all_ladder_{cfg}.json"))
    except (FileNotFoundError, KeyError) as e:
        print("skipped section:", _why(e))
for tag_s, s_key, stem in (
    ("S", "S_lgbm_spw", "santander"),
    ("MS", "S_mlp_posweight", "santander_mlp"),
    ("IS", "S_lgbm_spw", "instacart"),
    ("IMS", "S_mlp_posweight", "instacart_mlp"),
):
    try:
        emit_shift_ratio(tag_s, load(f"{stem}_ladder.json"), s_key)
    except (FileNotFoundError, KeyError) as e:
        print("skipped section:", _why(e))
    try:  # the clipping-free cross-check, where the cap sweep ran (LightGBM pairs)
        emit_shift_direct(tag_s, load(f"{stem}_capsweep.json"), s_key)
    except (FileNotFoundError, KeyError) as e:
        print("skipped section:", _why(e))
    try:  # which rung actually wins at each cap
        emit_cap_rungs("" if tag_s == "S" else tag_s[:-1], tag_s, load(f"{stem}_ladder.json"))
    except (FileNotFoundError, KeyError) as e:
        print("skipped section:", _why(e))
# the two instrument constants the shift estimator depends on, so the paper can state them
put("shiftClipLogit", f"{SHIFT_EPS_LOGIT:.1f}")
put("shiftSearchBound", "40")
# The prediction arrays are stored as single-precision probabilities, so "exactly 1.0"
# is a statement about that representation: it means a raw margin above this many nat.
# Emitted as a macro so the paper states the instrument rather than implying an
# infinite score. See docs/audit_20260910_gates.md, Gate 2.
# A stored value rounds to 1.0 once the true probability passes the midpoint between the largest
# float below one and one (ties-to-even round that midpoint up), so the threshold is that midpoint.
# The midpoint is 1 - 2^-(p+1) for a p-bit significand (float32: p = 24, float64: p = 53); the logit of
# 1 - e is log1p(-e) - log(e), written that way because 1 - 2^-54 is not representable in float64.
def _logit_one_minus(e: float) -> float:
    return math.log1p(-e) - math.log(e)

put("satMarginF", f"{_logit_one_minus(2.0**-25):.1f}")
put("satMarginD", f"{_logit_one_minus(2.0**-54):.1f}")
write_ladder_v3()

# ---------------------------------------------------------------- ECIR revision (2026-09): new result files only
# Everything below reads files that did not exist at v0.4.1 and appends macros; no macro above moves.
# Families: {tag}{rung}{Prec,Rec,Ndcg} for the metrics of each ladder rung (tags S/N, MS/MN, IS/IN, IMS/IMN,
# XS/XN), dep{tag}..., {prefix}ci{...}{Map,Prec,Rec,Ndcg}, Iptf... (personal frequency), tauWide..., Smargin/Nmargin...

METRIC_TAG = {"map7": "Map", "prec7": "Prec", "rec7": "Rec", "ndcg7": "Ndcg"}
RUNG_TAG = {  # result key -> macro stem, and which split the ladder quotes
    "raw": ("raw", "te"),
    "per_label_iso_prior": ("plIsoPrior", "te"),
    "per_label_iso_identity": ("plIsoId", "te"),
    "per_label_iso_exclude": ("plIsoExcl", "te"),
    "pooled_iso": ("pooled", "te"),
    "per_label_offset_prior": ("plOffsetPrior", "te"),
    "per_label_platt_prior": ("plPlattPrior", "te"),
    "per_label_beta_prior": ("plBetaPrior", "te"),
    "oracle_in_sample_per_label_iso": ("ceil", "all"),
    "elkan_inversion_known_w": ("elkan", "te"),
    "prior_match_shift_label_free": ("labelFree", "te"),
}
CI_KEYS = {
    "N_raw_minus_S_per_label_iso_prior": "ciNminusS",
    "S_per_label_iso_prior_minus_S_raw": "ciSpriorMinusSraw",
    "N_raw_minus_S_raw": "ciNminusSraw",
    "N_per_label_iso_prior_minus_N_raw": "ciNprior",
    "S_per_label_iso_prior_minus_popularity": "ciSpriorMinusPop",
}
MULAN_TAG = {"delicious": "del", "corel5k": "corel", "birds": "birds", "medical": "med", "genbase": "genbase", "enron": "enron", "bibtex": "bibtex", "flags": "flags"}
_metrics_agree_all: list[bool] = []
_metrics_rows: dict[str, dict] = {}  # for the compact/long table bodies: dataset label -> {row: {metric: str}}


def _ci_str(c):
    return f"{c['point']:+.3f}~[{c['ci95'][0]:+.3f},\\,{c['ci95'][1]:+.3f}]"


def emit_metrics_generic(prefix, tag_s, tag_n, met, s_key, n_key, lad, boot_canon, label):
    """P@7 / R@7 / NDCG@7 macros for a metrics file, guarded against the canonical ladder and bootstrap."""
    for key, tag in ((s_key, tag_s), (n_key, tag_n)):
        r = met[key]
        # provenance guard: the metrics file must have been computed on the canonical arrays
        assert abs(r["raw"]["te"]["map7"] - lad[key]["raw"]["map7_te"]) < 1e-12, (label, key, "MAP@7 differs from the ladder")
        for rk, (stem, split) in RUNG_TAG.items():
            if rk not in r:
                continue
            for m in ("prec7", "rec7", "ndcg7"):
                put(f"{tag}{stem}{METRIC_TAG[m]}", f3(r[rk][split][m]))
    for m in ("prec7", "rec7", "ndcg7"):
        put(f"{prefix}pop{METRIC_TAG[m]}", f3(met["popularity_train_prevalence"]["te"][m]))
    for cfg, d in met.get("deploy", {}).items():
        tag = tag_s if d["model"] == s_key else tag_n
        for m in ("prec7", "rec7", "ndcg7"):
            put(f"dep{tag}raw{METRIC_TAG[m]}", f3(d["raw"][m]))
            put(f"dep{tag}plIsoPrior{METRIC_TAG[m]}", f3(d["per_label_iso_prior"][m]))
    b = met["bootstrap"]
    if boot_canon is not None:
        for ek in ("S_raw", "N_raw", "S_per_label_iso_prior", "N_per_label_iso_prior", "popularity"):
            if ek in boot_canon and ek in b["entries"]:
                assert abs(b["entries"][ek]["map7"]["point"] - boot_canon[ek]["point"]) < 1e-12, (label, ek, "bootstrap point differs from the canonical bootstrap")
    agree = pairs = 0
    ci_agree = 0
    for dk, tag in CI_KEYS.items():
        d = b["differences"].get(dk)
        if not d:
            continue
        for m in ("map7", "prec7", "rec7", "ndcg7"):
            put(f"{prefix}{tag}{METRIC_TAG[m]}", _ci_str(d[m]))
        s_map = d["map7"]["point"] > 0
        for m in ("prec7", "rec7", "ndcg7"):
            pairs += 1
            agree += (d[m]["point"] > 0) == s_map
            lo, hi = d[m]["ci95"]
            ci_agree += (lo > 0) == (d["map7"]["ci95"][0] > 0) and (hi < 0) == (d["map7"]["ci95"][1] < 0)
    put(f"{prefix}nMetricsAgree", agree)
    put(f"{prefix}nMetricsPairs", pairs)
    put(f"{prefix}nMetricsCiAgree", ci_agree)
    _metrics_agree_all.append(agree == pairs)
    rows = {
        "S raw": met[s_key]["raw"]["te"],
        "S per-label iso, dead$\\to$prior": met[s_key]["per_label_iso_prior"]["te"],
        "N raw": met[n_key]["raw"]["te"],
        "N per-label iso, dead$\\to$prior": met[n_key]["per_label_iso_prior"]["te"],
        "popularity": met["popularity_train_prevalence"]["te"],
    }
    _metrics_rows[label] = rows


def write_metrics_bodies():
    if not _metrics_rows:
        return
    order = [lab for lab in ("Santander, LightGBM", "Santander, XGBoost", "Santander, MLP", "Instacart, LightGBM", "Instacart, MLP") if lab in _metrics_rows]
    lines = []
    for lab in order:
        lines.append(f"\\multicolumn{{5}}{{l}}{{\\emph{{{lab}}}}} \\\\")
        for row, v in _metrics_rows[lab].items():
            lines.append(f"\\quad {row} & {f3(v['map7'])} & {f3(v['prec7'])} & {f3(v['rec7'])} & {f3(v['ndcg7'])} \\\\")
    write(FIG / "tab_metrics_body.tex", "\n".join(lines) + "\n")
    # compact: rows = rungs, columns = (dataset) x (P@7, NDCG@7)
    compact_order = [lab for lab in ("Santander, LightGBM", "Instacart, LightGBM", "Santander, MLP", "Instacart, MLP") if lab in _metrics_rows]
    put("nMetricsCompactCols", len(compact_order))
    lines = []
    for row in ("S raw", "S per-label iso, dead$\\to$prior", "N raw", "N per-label iso, dead$\\to$prior", "popularity"):
        cells = []
        for lab in compact_order:
            v = _metrics_rows[lab][row]
            cells += [f3(v["prec7"]), f3(v["ndcg7"])]
        lines.append(f"{row} & " + " & ".join(cells) + " \\\\")
    write(FIG / "tab_metrics_compact_body.tex", "\n".join(lines) + "\n")
    put("metricsAllAgree", "yes" if all(_metrics_agree_all) else "no")
    put("nMetricsDatasets", len(_metrics_agree_all))


METRICS_SETS = [  # prefix, tag_s, tag_n, S key, N key, stem, canonical bootstrap stem, label
    ("", "S", "N", "S_lgbm_spw", "N_lgbm_unweighted", "santander", "santander_bootstrap.json", "Santander, LightGBM"),
    ("I", "IS", "IN", "S_lgbm_spw", "N_lgbm_unweighted", "instacart", "instacart_bootstrap.json", "Instacart, LightGBM"),
    ("M", "MS", "MN", "S_mlp_posweight", "N_mlp_unweighted", "santander_mlp", None, "Santander, MLP"),
    ("IM", "IMS", "IMN", "S_mlp_posweight", "N_mlp_unweighted", "instacart_mlp", None, "Instacart, MLP"),
    ("X", "XS", "XN", "S_xgb_spw", "N_xgb_unweighted", "santander_xgb", "santander_xgb_bootstrap.json", "Santander, XGBoost"),
]
for prefix, tag_s, tag_n, s_key, n_key, stem, boot_stem, label in METRICS_SETS:
    try:
        emit_metrics_generic(prefix, tag_s, tag_n, load(f"{stem}_metrics.json"), s_key, n_key, load(f"{stem}_ladder.json"), _try_load(boot_stem) if boot_stem else None, label)
    except (FileNotFoundError, KeyError) as e:
        print("skipped section:", _why(e))
write_metrics_bodies()

# ---- personal-frequency baselines on Instacart (instacart_ptopfreq.json)
PTF_TAG = {"ptopfreq": "Iptf", "ptopfreq_recency": "IptfRec", "ptopfreq_pop": "IptfPop", "ptopfreq_recency_pop": "IptfRecPop"}
PTF_NAME = {"ptopfreq": "P-TopFreq (own purchase count)", "ptopfreq_recency": "\\quad + recency tie-break", "ptopfreq_pop": "\\quad + popularity fallback", "ptopfreq_recency_pop": "\\quad + both"}
try:
    pt = load("instacart_ptopfreq.json")
    for v, tag in PTF_TAG.items():
        for m in ("map7", "prec7", "rec7", "ndcg7"):
            put(f"{tag}{METRIC_TAG[m]}", f3(pt["variants"][v]["te"][m]))
    best = pt["best_variant_te_map"]
    put("IptfBestName", PTF_NAME[best].replace("\\quad + ", "P-TopFreq + "))
    for m in ("map7", "prec7", "rec7", "ndcg7"):
        put(f"IptfBest{METRIC_TAG[m]}", f3(pt["variants"][best]["te"][m]))
    put("IptfFracRowsLtK", f"{100 * pt['prior_products']['frac_rows_lt_k']:.1f}")
    put("IptfFracRowsZero", f"{100 * pt['prior_products']['frac_rows_zero']:.1f}")
    put("IptfMedianPrior", f"{pt['prior_products']['median']:.0f}")
    put("IptfFracPosRowsAllRepeats", f"{100 * pt['coverage']['frac_pos_rows_all_repeats']:.1f}")
    put("IptfFracPosCellsRepeat", f"{100 * pt['coverage']['frac_pos_cells_repeat']:.1f}")
    b = pt["bootstrap"]
    for dk, tag in (
        (f"N_raw_minus_{best}", "IciNminusPtf"),
        (f"S_per_label_iso_prior_minus_{best}", "IciSpriorMinusPtf"),
        (f"S_raw_minus_{best}", "IciSrawMinusPtf"),
        (f"{best}_minus_popularity", "IciPtfMinusPop"),
    ):
        d = b["differences"].get(dk)
        if d:
            for m in ("map7", "prec7", "rec7", "ndcg7"):
                put(f"{tag}{METRIC_TAG[m]}", _ci_str(d[m]))
    e = b["entries"]
    put("IptfBeatsN", "yes" if e[best]["map7"]["point"] > e["N_raw"]["map7"]["point"] else "no")
    put("IptfBeatsSprior", "yes" if e[best]["map7"]["point"] > e["S_per_label_iso_prior"]["map7"]["point"] else "no")
    lines = []
    for v, name in PTF_NAME.items():
        r = pt["variants"][v]["te"]
        lines.append(f"{name} & {f3(r['map7'])} & {f3(r['prec7'])} & {f3(r['rec7'])} & {f3(r['ndcg7'])} \\\\")
    r = pt["variants"]["popularity"]["te"]
    lines.append(f"popularity (train prevalence) & {f3(r['map7'])} & {f3(r['prec7'])} & {f3(r['rec7'])} & {f3(r['ndcg7'])} \\\\")
    lines.append("\\midrule")
    for ek, name in (("N_raw", "LGBM $w{=}1$ raw"), ("S_raw", "LGBM $w{=}r$ raw"), ("S_per_label_iso_prior", "LGBM $w{=}r$ pl-iso, dead$\\to$prior")):
        if ek in e:
            lines.append(f"{name} & " + " & ".join(f3(e[ek][m]["point"]) for m in ("map7", "prec7", "rec7", "ndcg7")) + " \\\\")
    if "Instacart, MLP" in _metrics_rows:
        for row, name in (("N raw", "MLP $w{=}1$ raw"), ("S per-label iso, dead$\\to$prior", "MLP $w{=}r$ pl-iso, dead$\\to$prior")):
            v = _metrics_rows["Instacart, MLP"][row]
            lines.append(f"{name} & {f3(v['map7'])} & {f3(v['prec7'])} & {f3(v['rec7'])} & {f3(v['ndcg7'])} \\\\")
    write(FIG / "tab_ptopfreq_body.tex", "\n".join(lines) + "\n")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))

# ---- the selection rule on the wide tau grid (mulan_tau_select_wide.json; the canonical file is untouched)
try:
    tw = load("mulan_tau_select_wide.json")
    taus_w = tw["taus"]
    put("tauWideList", ", ".join(str(t) for t in taus_w))
    put("nTauWideCands", len(taus_w))
    put("tauWideMax", max(taus_w))
    narrow_max = max(tw["narrow_taus"])
    n_cells = n_pl = n_above = n_top = n_raw = n_shared = 0
    n_changed = n_better = n_worse = 0
    gains = []
    n_below_wide = n_below_narrow = 0
    n_narrow_top = 0
    hurt_sel_w = 0
    lines = []
    for name, d in tw["datasets"].items():
        for ck, c in d["cells"].items():
            if "error" in c:
                continue
            n_cells += 1
            if c["choice"] == "per_label":
                n_pl += 1
                n_above += c["tau_selected"] > narrow_max
                n_top += c["tau_selected"] == max(taus_w)
            n_raw += c["choice"] == "raw"
            n_shared += c["choice"] == "shared"
            if c.get("choice_narrow_grid") == "per_label" and c.get("tau_selected_narrow_grid") == narrow_max:
                n_narrow_top += 1
            changed = (c["choice"], c["tau_selected"]) != (c.get("choice_narrow_grid"), c.get("tau_selected_narrow_grid"))
            if changed:
                n_changed += 1
                g = c["map_selected"] - c["map_selected_narrow_grid"]
                gains.append(g)
                n_better += g > 1e-9
                n_worse += g < -1e-9
            n_below_wide += c["map_selected"] < c["map_raw"] - 0.01
            n_below_narrow += c.get("map_selected_narrow_grid", c["map_selected"]) < c["map_raw"] - 0.01
            if ck == "lgbm_default|w=1":
                if c.get("ci_selected_minus_raw"):
                    hurt_sel_w += c["ci_selected_minus_raw"]["ci95"][1] < 0
                sel_w = c["choice"] if c["choice"] in ("shared", "raw") else f"$\\tau={c['tau_selected']}$"
                sel_n = c["choice_narrow_grid"] if c["choice_narrow_grid"] in ("shared", "raw") else f"$\\tau={c['tau_selected_narrow_grid']}$"
                d_sel = "--" if c["choice"] == "raw" or not c.get("ci_selected_minus_raw") else _ci_str(c["ci_selected_minus_raw"])
                lines.append(f"{name} & {c['map_raw']:.3f} & {sel_n} & {c['map_selected_narrow_grid']:.3f} & {sel_w} & {c['map_selected']:.3f} & {d_sel} \\\\")
    put("nTauWideCells", n_cells)
    put("nTauWideChoicePerLabel", n_pl)
    put("nTauWideChoiceAboveTen", n_above)
    put("nTauWideAtGridTop", n_top)
    put("nTauWideChoiceRaw", n_raw)
    put("nTauWideChoiceShared", n_shared)
    put("nTauWideNarrowAtTop", n_narrow_top)
    put("nTauWideChangedFromNarrow", n_changed)
    put("nTauWideChangedBetter", n_better)
    put("nTauWideChangedWorse", n_worse)
    _mg = (sum(gains) / len(gains)) if gains else 0.0
    put("tauWideChangedMeanGain", "0.000" if abs(_mg) < 5e-4 else f"{_mg:+.3f}")  # no signed zero
    put("nTauWideSelBelowRaw", n_below_wide)
    put("nTauWideNarrowSelBelowRaw", n_below_narrow)
    put("nHurtAfterTauWide", hurt_sel_w)
    for name, d in tw["datasets"].items():  # the wide-grid pick of the default LightGBM at w=1, per named dataset
        c = d["cells"].get("lgbm_default|w=1")
        tag = MULAN_TAG.get(name)
        if c and "error" not in c and tag:
            put(f"{tag}TauSelWide", c["choice"] if c["choice"] in ("shared", "raw") else str(c["tau_selected"]))
    # how many cells the narrow re-pick (same OOF scores, refit learners) differs from the canonical pick
    _canon = _try_load("mulan_tau_select.json")
    if _canon is not None:
        _ne = 0
        for name, d in tw["datasets"].items():
            for ck, c in d["cells"].items():
                cc = _canon["datasets"].get(name, {}).get("cells", {}).get(ck)
                if "error" in c or not cc or "error" in cc:
                    continue
                _ne += (c.get("choice_narrow_grid"), c.get("tau_selected_narrow_grid")) != (cc["choice"], cc["tau_selected"])
        put("nTauWideNarrowNeCanonical", _ne)
    write(FIG / "tab_mulan_tau_wide_body.tex", "\n".join(lines) + "\n")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))

# ---- the XGBoost matched pair (santander_xgb_*.json): the same emitters as the LightGBM pairs, prefix X
try:
    _xl = load("santander_xgb_ladder.json")
    _m = _xl["_meta"]
    put("nXnLabelsBelowClamp", sum(1 for p in _m["n_pos_train"] if p / _m["n_train"] < 1e-6))  # labels whose prevalence XGBoost's base_score clamp would raise
    emit_ladder_generic("X", "XS", "XN", _xl, "S_xgb_spw", "N_xgb_unweighted", whatif=_try_load("santander_xgb_whatif.json"), bootstrap=_try_load("santander_xgb_bootstrap.json"))
    _xs_gap = _xl["S_xgb_spw"]["oracle_in_sample_per_label_iso"]["map7_all"] - _xl["S_xgb_spw"]["per_label_iso_prior"]["map7_te"]
    put("XSplIsoPriorCeilGapUp", f"{math.ceil(_xs_gap * 1000) / 1000:.3f}")  # upper bound at the third decimal, for "within ... of the ceiling"
    # Table: LightGBM S/N beside XGBoost XS/XN on the same rows
    _rows = [
        ("raw score", lambda t: _c3(t, "raw")),
        ("analytic inversion with $w_j$", lambda t: _c3(t, "elkan") if t.endswith("S") else "--"),
        ("per-label iso, dead$\\to$prior", lambda t: _c3(t, "plIsoPrior", bold=True)),
        ("pooled (shared) isotonic", lambda t: _c3(t, "pooled")),
        None,
        ("oracle per-label ceiling", lambda t: _c3(t, "ceil")),
        ("mean within-label AUC", lambda t: _c3(t, "auc")),
        ("cells at $1.0$ (\\%)", lambda t: _c3(t, "satOne")),
        ("labels without calibration positives", lambda t: _c3(t, "nDead")),
    ]
    write(FIG / "tab_ladder_xgb_body.tex", "\n".join("\\midrule" if r is None else f"{r[0]} & " + " & ".join(r[1](t) for t in ("S", "N", "XS", "XN")) + " \\\\" for r in _rows) + "\n")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))
try:
    emit_deploy_generic("X", "XS", "XN", load("santander_xgb_deploy.json"), "weighted", "unweighted")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))
try:
    emit_capsweep("X", "XS", load("santander_xgb_capsweep.json"), "santander_xgb")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))
try:
    emit_tie("X", "XS", load("santander_xgb_tie.json"))
except (FileNotFoundError, KeyError, StopIteration) as e:
    print("skipped section:", _why(e))
try:
    emit_shift_ratio("XS", load("santander_xgb_ladder.json"), "S_xgb_spw")
    emit_shift_direct("XS", load("santander_xgb_capsweep.json"), "S_xgb_spw")
    emit_cap_rungs("X", "XS", load("santander_xgb_ladder.json"))
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))

# ---- the raw-margin arm (santander_margin.json): one retrained LightGBM pair, four representations
REP_TAG = {"p32": "ProbF", "p64": "ProbD", "m32": "MarginF", "m64": "MarginD"}
REP_NAME = {"p32": "stored float32 probability", "p64": "float64 probability", "m32": "float32 margin", "m64": "float64 margin"}
try:
    mg = load("santander_margin.json")
    put("marginSecondMachine", "yes" if mg["_meta"].get("second_machine_pair") else "no")
    put("marginThrF", f"{mg['thresholds_nat']['float32_rounds_to_one']:.1f}")
    put("marginThrD", f"{mg['thresholds_nat']['float64_rounds_to_one']:.1f}")
    lines = []
    for role in ("S", "N"):
        arm = mg["arms"][role]
        tag = f"{role}margin"
        for rep, rt in REP_TAG.items():
            r = arm["representations"][rep]
            put(f"{tag}Raw{rt}", f3(r["raw"]["te"]["map7"]))
            put(f"{tag}PlIsoPrior{rt}", f3(r["per_label_iso_prior"]["te"]["map7"]))
            for m in ("prec7", "rec7", "ndcg7"):
                put(f"{tag}Raw{rt}{METRIC_TAG[m]}", f3(r["raw"]["te"][m]))
        sat = arm["saturation"]
        put(f"{tag}SatProbF", f"{100 * sat['frac_p32_exact_1']:.1f}")
        put(f"{tag}SatProbD", f"{100 * sat['frac_p64_exact_1']:.2f}")
        put(f"{tag}SatMarginF", f"{100 * sat['frac_m64_ge_float32_threshold']:.1f}")
        put(f"{tag}SatMarginD", f"{100 * sat['frac_m64_ge_float64_threshold']:.2f}")
        put(f"{tag}MaxMargin", f"{sat['max_margin']:.1f}")
        ties = arm["ties"]
        if "frac_tied_cells_resolved_by_m64" in ties:
            put(f"{tag}RowsGeTwoSat", f"{100 * ties['frac_rows_with_ge2_saturated_cells']:.1f}")
            put(f"{tag}TiedResolvedMarginD", f"{100 * ties['frac_tied_cells_resolved_by_m64']:.1f}")
            put(f"{tag}TiedResolvedMarginF", f"{100 * ties['frac_tied_cells_resolved_by_m32']:.1f}")
            put(f"{tag}TiedResolvedProbD", f"{100 * ties['frac_tied_cells_resolved_by_p64']:.1f}")
            put(f"{tag}RowsFullyResolved", f"{100 * ties['frac_rows_fully_resolved_by_m64']:.1f}")
        sat_by_rep = {"p32": sat["frac_p32_exact_1"], "p64": sat["frac_p64_exact_1"], "m32": sat["frac_m64_ge_float32_threshold"], "m64": sat["frac_m64_ge_float64_threshold"]}
        res_by_rep = {"p32": None, "p64": ties.get("frac_tied_cells_resolved_by_p64"), "m32": ties.get("frac_tied_cells_resolved_by_m32"), "m64": ties.get("frac_tied_cells_resolved_by_m64")}
        for rep, rt in REP_TAG.items():
            r = arm["representations"][rep]
            res_col = res_by_rep[rep]
            res_txt = "--" if res_col is None else f"{100 * res_col:.1f}"
            lines.append(f"{role}, {REP_NAME[rep]} & {f3(r['raw']['te']['map7'])} & {f3(r['raw']['te']['prec7'])} & {f3(r['raw']['te']['ndcg7'])} & {f3(r['per_label_iso_prior']['te']['map7'])} & {100 * sat_by_rep[rep]:.1f} & {res_txt} \\\\")
        if role == "S":
            lines.append("\\midrule")
    rec = mg["recovery"]
    put("SmarginLoss", f3(rec["loss_te_p32"]))
    _n_raw = mg["arms"]["N"]["representations"]["p32"]["raw"]["te"]["map7"]
    _s_pl = mg["arms"]["S"]["representations"]["p32"]["per_label_iso_prior"]["te"]["map7"]
    put("SmarginResidueToN", f3(_n_raw - _s_pl))  # the pair's own tie residue: N raw minus S repaired on the stored probability
    _reps = mg["arms"]["S"]["representations"]
    for rep in ("p64", "m32", "m64"):  # what the per-label map gains from the representation (the raw-ranking delta above is a different number)
        put(f"SmarginPlIsoGain{REP_TAG[rep]}", f"{_reps[rep]['per_label_iso_prior']['te']['map7'] - _reps['p32']['per_label_iso_prior']['te']['map7']:+.3f}")
    for rep in ("p64", "m32", "m64"):
        put(f"SmarginRecover{REP_TAG[rep]}", f"{rec['S_delta_map7_te'][rep]:+.3f}")
        sh = rec["S_share_of_pair_loss"][rep]
        put(f"SmarginRecoverShare{REP_TAG[rep]}", "--" if sh is None else f"{100 * sh:.0f}")
    rc = mg.get("retrain_check", {}).get("models", {})
    for cfg, role in (("weighted", "S"), ("unweighted", "N")):
        if cfg in rc:
            put(f"{role}marginRetrainRaw", f3(rc[cfg]["map7_te_p32"]))
            put(f"{role}marginCanonRaw", f3(rc[cfg]["canonical_map7_te"]))
    write(FIG / "tab_margin_body.tex", "\n".join(lines) + "\n")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))

# ---- Instacart capped unweighted twins, sidecar of the canonical cap sweep (instacart_capsweep_twins.json)
try:
    tw2 = load("instacart_capsweep_twins.json")
    rows = []
    gaps = []
    for name, r in tw2["models"].items():
        t = f"ISmds{CAP_TAG[float(r['cap'])]}"
        u = r["unweighted_twin"]
        w = r["weighted_ref"]
        put(f"{t}Nraw", f3(u["map_raw"]["map7_te"]))
        put(f"{t}NrawAll", f3(u["map_raw"]["map7_all"]))
        put(f"{t}NplIsoPrior", f3(u["map_per_label_iso_prior"]["map7_te"]))
        put(f"{t}Nceil", f3(u["oracle_in_sample_per_label_iso"]["map7_all"]))
        put(f"{t}Nauc", f3(u["within_label_auc_mean_sub200k"]))
        put(f"{t}NsatOne", f"{100 * u['saturation']['frac_exact_1']:.1f}")
        if u.get("odds_shift_share_te") is not None:
            put(f"{t}oddsShare", f"{100 * u['odds_shift_share_te']:.0f}")
        gap = u["map_per_label_iso_prior"]["map7_te"] - w["map_per_label_iso_prior"]["map7_te"]
        put(f"{t}NminusSplIsoPrior", f"{gap:+.3f}")
        gaps.append(gap)
        rows.append((float(r["cap"]), f"${r['cap']:g}$ & {r['T_eta_c']:.1f} & {f3(w['map_raw']['map7_te'])} & {f3(w['map_per_label_iso_prior']['map7_te'])} & {f3(u['map_raw']['map7_te'])} & {f3(u['map_per_label_iso_prior']['map7_te'])} & {gap:+.3f} \\\\"))
    put("IcapNtwinsSide", len(rows))
    put("IcapTwinGapMinSide", f"{min(gaps):+.3f}")
    put("IcapTwinGapMaxSide", f"{max(gaps):+.3f}")
    put("IcapNtwinsAheadSide", sum(1 for g in gaps if g > 0))
    put("IcapTwinCaps", ", ".join(f"{c:g}" for c, _ in sorted(rows)))
    write(FIG / "tab_capsweep_instacart_twins_body.tex", "\n".join(line for _c, line in sorted(rows)) + "\n")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))

import math
# ---- MULAN cells under four metrics (mulan_metrics.json; retrained, so the MAP drift against the canonical
# dose-response file is recorded as a macro). K = min(7, L) per dataset, so the metric keys carry that K.
try:
    mm = load("mulan_metrics.json")
    dose = load("mulan_dose_response.json")
    drift = 0.0
    n_cells = 0
    coll = {"map": 0, "ndcg": 0, "prec": 0, "rec": 0}
    n_pairs = 0
    lines = []
    for name, ds in mm["datasets"].items():
        k = ds["k"]
        for ck, cell in ds["cells"].items():
            if "error" in cell:
                continue
            ref = dose["datasets"].get(name, {}).get("cells", {}).get(ck, {}).get("map_raw")
            if ref is not None:
                drift = max(drift, abs(cell["raw"][f"map{k}"] - ref))
                n_cells += 1
        for lname in mm["learners"]:
            a = ds["cells"].get(f"{lname}|w=1", {})
            b = ds["cells"].get(f"{lname}|w=r", {})
            if "raw" in a and "raw" in b:
                n_pairs += 1
                for m in coll:
                    coll[m] += b["raw"][f"{m}{k}"] < 0.5 * a["raw"][f"{m}{k}"]
        a = ds["cells"].get("lgbm_default|w=1", {})
        b = ds["cells"].get("lgbm_default|w=r", {})
        if "raw" in a and "raw" in b:
            lines.append(
                f"{name} & {k} & {f3(a['raw'][f'prec{k}'])} & {f3(a['raw'][f'ndcg{k}'])} & {f3(b['raw'][f'prec{k}'])} & {f3(b['raw'][f'ndcg{k}'])} & {f3(b['per_label_iso_prior'][f'prec{k}'])} & {f3(b['per_label_iso_prior'][f'ndcg{k}'])} \\\\"
            )
            tag = MULAN_TAG.get(name)
            if tag:
                for m, mt in (("prec", "Prec"), ("rec", "Rec"), ("ndcg", "Ndcg")):
                    put(f"{tag}Raw{mt}Wone", f3(a["raw"][f"{m}{k}"]))
                    put(f"{tag}Raw{mt}Wr", f3(b["raw"][f"{m}{k}"]))
                    put(f"{tag}PlIsoPrior{mt}Wr", f3(b["per_label_iso_prior"][f"{m}{k}"]))
                    put(f"{tag}PlIsoPrior{mt}Wone", f3(a["per_label_iso_prior"][f"{m}{k}"]))
    put("mulanMetricsMaxMapDrift", f"{math.ceil(drift * 1000) / 1000:.3f}")  # an upper bound at the third decimal ("to within")
    put("nMulanMetricsCells", n_cells)
    put("nMulanMetricsPairs", n_pairs)
    for m, mt in (("map", "Map"), ("prec", "Prec"), ("rec", "Rec"), ("ndcg", "Ndcg")):
        put(f"nCollapseCells{mt}Metrics", coll[m])
    write(FIG / "tab_mulan_metrics_body.tex", "\n".join(lines) + "\n")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))


# ---- |twin gap| at c=5 for "within ... of" (the signed macros keep their sign for the tables)
for _t in ("SmdsFive", "XSmdsFive"):
    if (_t + "NminusSplIsoPrior") in NUM:
        _gap = abs(float(NUM[_t + "NminusSplIsoPrior"]))
        put(_t + "TwinGapAbs", f3(max(0.001, math.ceil(_gap * 1000 - 1e-9) / 1000)))  # quoted after "within": the tightest bound the printed precision carries

# ---- ECIR Table 1: the v3 ladder body plus the repeat-purchase reference row (audit round 4, R2)
try:
    _ptf = load("instacart_ptopfreq.json")
    _best = _ptf["variants"][_ptf["best_variant_te_map"]]["te"]["map7"]
    _v3 = (FIG / "tab_ladder_v3_body.tex").read_text(encoding="utf-8").rstrip("\n").split("\n")
    # round 9: the figures' name for the repair row, and the ceiling row directly under it
    _v3 = [l.replace("per-label iso, dead$\\to$prior", "per-label isotonic, prior fallback") for l in _v3]
    _ceil = [l for l in _v3 if l.startswith("oracle per-label ceiling")]
    assert len(_ceil) == 1, _ceil
    _v3 = [l for l in _v3 if not l.startswith("oracle per-label ceiling")]
    _ib = [i for i, l in enumerate(_v3) if l.startswith("per-label isotonic, prior fallback")]
    assert len(_ib) == 1, _ib
    _v3.insert(_ib[0] + 1, _ceil[0])
    _row = "repeat-purchase baseline (Instacart) & -- & -- & -- & -- & " + " & ".join(f3(_best) for _ in range(4)) + " \\\\"
    # ECIR only (audit round 13, #4): the in-sample fit is a reference, not a ceiling; tables tracked at v0.4.1 keep their label
    _v3 = [l.replace("oracle per-label ceiling", "in-sample isotonic reference") for l in _v3]
    write(FIG / "tab_ladder_ecir_body.tex", "\n".join(_v3 + [_row]) + "\n")

    # The caption of ECIR Table 1 states how far the deployable rung sits below its in-sample
    # reference. Read it off the printed rows, never from one arm's macro: the largest gap is the
    # Instacart twin's, and a caption quoting the weighted arm's gap was wrong by four times
    # (audit 2026-09-18, P0-1).
    def _cells(prefix: str) -> list[float]:
        row = [l for l in _v3 if l.startswith(prefix)]
        assert len(row) == 1, (prefix, len(row))
        out = []
        for c in row[0].split("&")[1:]:
            c = c.strip().rstrip("\\").strip().replace("\\textbf{", "").rstrip("}")
            out.append(float(c) if c not in ("--", "") else float("nan"))
        return out

    _bold = _cells("per-label isotonic, prior fallback")
    _ref = _cells("in-sample isotonic reference")
    assert len(_bold) == len(_ref), (len(_bold), len(_ref))
    _gaps = [r - b for b, r in zip(_bold, _ref)]
    _worst = max(range(len(_gaps)), key=lambda i: _gaps[i])
    # column order: Santander LightGBM w=r, w=1, MLP w=r, w=1, then the same for Instacart
    _names = ["the Santander LightGBM weighted arm", "the Santander LightGBM twin",
              "the Santander MLP weighted arm", "the Santander MLP twin",
              "the Instacart LightGBM weighted arm", "the Instacart LightGBM twin",
              "the Instacart MLP weighted arm", "the Instacart MLP twin"]
    put("LadderMaxCeilGap", f3(_gaps[_worst]))
    put("LadderMaxCeilGapWhere", _names[_worst] if _worst < len(_names) else "one column")
    _tw = load("instacart_capsweep_twins.json")
    put("IptfTwinGap", f3(_best - _tw["models"]["S_weighted_mds5"]["unweighted_twin"]["map_raw"]["map7_te"]))  # how far the best-fitted twin sits below the baseline
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))

# ---- paired row-bootstrap intervals for the capped unweighted twins (code/twins_bootstrap.py; new files)
def _ci_str(x):
    # the sign is kept even when the value rounds to zero: "-0.000" says the point estimate favours the weighted arm
    # (re-audit 2026-09-17; the earlier version printed "+0.000" for the Santander c=5 point, -0.00025)
    return f"{x['point']:+.3f}~[{x['ci95'][0]:+.3f},\\,{x['ci95'][1]:+.3f}]"

try:
    _rows = []
    for _tag, _dsk, _dsn in (("S", "santander", "Santander, LightGBM"), ("IS", "instacart", "Instacart, LightGBM"), ("XS", "santander_xgb", "Santander, XGBoost")):
        _b = _try_load(f"{_dsk}_capsweep_twins_bootstrap.json")
        if _b is None:
            continue
        _n = _n_excl = 0
        for _key, _m in sorted(_b["models"].items(), key=lambda kv: float(kv[1]["cap"])):
            _ct = CAP_TAG[float(_m["cap"])]
            _d = _m["differences"]
            _pl = _d["twin_per_label_iso_prior_minus_S_per_label_iso_prior"]
            put(f"{_tag}mds{_ct}ciTwinPlIso", _ci_str(_pl))
            put(f"{_tag}mds{_ct}ciTwinRaw", _ci_str(_d["twin_raw_minus_S_raw"]))
            _n += 1
            _n_excl += int(_pl["ci95"][0] > 0)
            _rows.append(f"{_dsn} & {float(_m['cap']):g} & {_ci_str(_d['twin_raw_minus_S_raw'])} & {_ci_str(_pl)} \\\\")
        put(f"n{_tag}capTwinCi", _n)
        put(f"n{_tag}capTwinCiExclZero", _n_excl)  # intervals entirely above zero (twin ahead)
    if _rows:
        write(FIG / "tab_capsweep_twins_ci_body.tex", "\n".join(_rows) + "\n")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))

# ---- MLP seed replications ({instacart,santander}_mlp_seeds.json; new files): the spread across seeds of the
# headline numbers of both MLP arms, and one supplement table body per dataset
for _tag, _dsk in (("IM", "instacart_mlp"), ("M", "santander_mlp")):
    try:
        _sd = load(f"{_dsk}_seeds.json")
        _seeds = sorted((k for k in _sd["seeds"] if k.isdigit()), key=int)  # numeric seeds only; the tagged machine rows are added by block4
        put(f"n{_tag}seeds", len(_seeds))
        _rows = []
        for _s in _seeds:
            _S, _N = _sd["seeds"][_s]["S_mlp_posweight"], _sd["seeds"][_s]["N_mlp_unweighted"]
            _rows.append(
                f"{_s} & {f3(_N['raw']['map7_te'])} & {f3(_N['per_label_iso_prior']['map7_te'])} & {f3(_S['raw']['map7_te'])} & "
                f"{f3(_S['elkan_inversion_known_w']['map7_all'])} & {f3(_S['per_label_iso_prior']['map7_te'])} & {100 * _S['saturation']['frac_exact_1']:.1f} \\\\"
            )
        write(FIG / f"tab_{_dsk}_seeds_body.tex", "\n".join(_rows) + "\n")
        for _arm, _at in (("S_mlp_posweight", f"{_tag}S"), ("N_mlp_unweighted", f"{_tag}N")):
            for _key, _mt in (("raw.map7_te", "Raw"), ("per_label_iso_prior.map7_te", "PlIsoPrior"), ("elkan_inversion_known_w.map7_all", "Elkan"), ("saturation.frac_exact_1", "SatOne")):
                _sp = _sd["spread"][_arm].get(_key)
                if _sp is None:
                    continue
                if _mt == "SatOne":
                    put(f"{_at}seed{_mt}Min", f"{100 * _sp['min']:.1f}")
                    put(f"{_at}seed{_mt}Max", f"{100 * _sp['max']:.1f}")
                else:
                    put(f"{_at}seed{_mt}Min", f3(_sp["min"]))
                    put(f"{_at}seed{_mt}Max", f3(_sp["max"]))
        # the largest seed-to-seed range of the repaired weighted arm, the number the Limitations quote
        _r = _sd["spread"]["S_mlp_posweight"]["per_label_iso_prior.map7_te"]
        put(f"{_tag}SseedPlIsoPriorRange", f3(_r["max"] - _r["min"]))
        _r = _sd["spread"]["S_mlp_posweight"]["raw.map7_te"]
        put(f"{_tag}SseedRawRange", f3(_r["max"] - _r["min"]))
    except (FileNotFoundError, KeyError) as e:
        print("skipped section:", _why(e))

# ---- tuned Instacart pair (E7): the checkpoint curve, T*, and the full ladder at T* under the T tags
try:
    _cv = load("instacart_tuned_curve.json")
    _ts = _cv["t_star"]
    put("tunedTstar", int(_ts))
    for _k, _v in _cv["checkpoints"].items():
        for _arm in ("N", "S"):
            if _arm in _v:
                put(f"tuned{_arm}vaT{_k}", f3(_v[_arm]["map7_va"]))
                put(f"tuned{_arm}teT{_k}", f3(_v[_arm]["map7_te_all"]))
                put(f"tuned{_arm}satT{_k}", f"{100 * _v[_arm]['frac_exact_1_te']:.1f}")
    _rows = [
        f"{_k}{' (released pair)' if _v['N'].get('released_pair') else ''} & {f3(_v['N']['map7_va'])} & {f3(_v['N']['map7_te_all'])} & {f3(_v['S']['map7_va'])} & {f3(_v['S']['map7_te_all'])} & {100 * _v['S']['frac_exact_1_te']:.1f} \\\\"
        for _k, _v in sorted(_cv["checkpoints"].items(), key=lambda kv: int(kv[0]))
        if "N" in _v and "S" in _v
    ]
    write(FIG / "tab_tuned_curve_body.tex", "\n".join(_rows) + "\n")
    _tuned_keys = sorted((k for k, v in _cv["checkpoints"].items() if not v["N"].get("released_pair")), key=int)
    put("tunedTmax", int(_tuned_keys[-1]))
    put("tunedNteBestOverTuned", f3(max(_cv["checkpoints"][k]["N"]["map7_te_all"] for k in _tuned_keys)))  # best unweighted raw test score over the tuned checkpoints (all test rows)
    put("tunedNvaBestOverTuned", f3(max(_cv["checkpoints"][k]["N"]["map7_va"] for k in _tuned_keys)))
    put("tunedSsatTmin", f"{100 * min(_cv['checkpoints'][k]['S']['frac_exact_1_te'] for k in _tuned_keys):.1f}")
    put("tunedSsatTmax", f"{100 * max(_cv['checkpoints'][k]['S']['frac_exact_1_te'] for k in _tuned_keys):.1f}")
    for _rk, _rv in _cv["checkpoints"].items():
        if _rv["N"].get("released_pair"):  # the released pair's row (its rounds come from its run_meta)
            put("tunedTreleased", int(_rk))
            put("tunedNvaReleased", f3(_rv["N"]["map7_va"]))
            put("tunedNteReleased", f3(_rv["N"]["map7_te_all"]))
            put("tunedSsatReleased", f"{100 * _rv['S']['frac_exact_1_te']:.1f}")
    _tl = load(f"instacart_t{_ts}_ladder.json")
    emit_ladder_generic("T", "TS", "TN", _tl, "S_lgbm_spw", "N_lgbm_unweighted", whatif=_try_load(f"instacart_t{_ts}_whatif.json"), bootstrap=_try_load(f"instacart_t{_ts}_bootstrap.json"))
    _ptf = load("instacart_ptopfreq.json")
    _best = _ptf["variants"][_ptf["best_variant_te_map"]]["te"]["map7"]
    put("tunedNminusPtf", f"{_tl['N_lgbm_unweighted']['raw']['map7_te'] - _best:+.3f}")  # tuned unweighted raw against the repeat-purchase baseline (test split)
    put("tunedPtfMinusN", f3(_best - _tl['N_lgbm_unweighted']['raw']['map7_te']))  # the same gap, unsigned (baseline minus the tuned unweighted raw)
    _rl = load("instacart_ladder.json")
    def _ladder_row(name, lad):
        _S, _N = lad["S_lgbm_spw"], lad["N_lgbm_unweighted"]
        return (f"{name} & {f3(_N['raw']['map7_te'])} & {f3(_N['per_label_iso_prior']['map7_te'])} & {f3(_S['raw']['map7_te'])} & "
                f"{f3(_S['elkan_inversion_known_w']['map7_all'])} & {f3(_S['per_label_iso_prior']['map7_te'])} & {100 * _S['saturation']['frac_exact_1']:.1f} \\\\")
    _released_key = [k for k, v in _cv["checkpoints"].items() if v["N"].get("released_pair")][0]  # the released pair's rounds, from its run_meta via the curve file
    write(FIG / "tab_ladder_tuned_body.tex", _ladder_row(f"{_released_key} (released pair)", _rl) + "\n" + _ladder_row(f"{_ts} ($T^*$)", _tl) + "\n")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))

import math

# ---- MLP seed table rows with the machine-effect entries (keys "<seed>_<label>" from mlp_seeds.py --merge-tagged)
for _tag, _dsk in (("IM", "instacart_mlp"), ("M", "santander_mlp")):
    try:
        _sd = load(f"{_dsk}_seeds.json")
        _label = {"cpu_pod": "CPU, compute server", "gpu_pod": "GPU, compute server"}
        def _row_name(k):
            if k.isdigit():
                dev = _sd["seeds"][k]["S_mlp_posweight"]["run_meta"].get("device") or "cpu"
                where = "released" if k == "42" else ("GPU, compute server" if dev == "cuda" else "CPU, this machine")
                return f"{k} ({where})"
            s, lab = k.split("_", 1)
            return f"{s} ({_label.get(lab, lab)})"
        _keys = sorted(_sd["seeds"], key=lambda k: (0 if k.isdigit() else 1, int(k.split('_')[0]), k))
        _rows = []
        for _k in _keys:
            _S, _N = _sd["seeds"][_k]["S_mlp_posweight"], _sd["seeds"][_k]["N_mlp_unweighted"]
            _rows.append(
                f"{_row_name(_k)} & {f3(_N['raw']['map7_te'])} & {f3(_N['per_label_iso_prior']['map7_te'])} & {f3(_S['raw']['map7_te'])} & "
                f"{f3(_S['elkan_inversion_known_w']['map7_all'])} & {f3(_S['per_label_iso_prior']['map7_te'])} & {100 * _S['saturation']['frac_exact_1']:.1f} \\\\"
            )
        write(FIG / f"tab_{_dsk}_seeds_body.tex", "\n".join(_rows) + "\n")  # overrides the plain rows of block3
        _tagged = [k for k in _sd["seeds"] if not k.isdigit()]
        if _tagged:  # machine effect: the largest absolute difference of the repaired weighted arm between the same seed on two machines
            _diff = max(abs(_sd["seeds"][k]["S_mlp_posweight"]["per_label_iso_prior"]["map7_te"] - _sd["seeds"][k.split("_")[0]]["S_mlp_posweight"]["per_label_iso_prior"]["map7_te"]) for k in _tagged)
            put(f"{_tag}SmachinePlIsoPriorDiff", f3(math.ceil(_diff * 1000 - 1e-9) / 1000))  # ceiling at three decimals ("within")
            _diff = max(abs(_sd["seeds"][k]["S_mlp_posweight"]["raw"]["map7_te"] - _sd["seeds"][k.split("_")[0]]["S_mlp_posweight"]["raw"]["map7_te"]) for k in _tagged)
            put(f"{_tag}SmachineRawDiff", f3(math.ceil(_diff * 1000 - 1e-9) / 1000))
    except (FileNotFoundError, KeyError) as e:
        print("skipped section:", _why(e))

# ---- Corel16k verification run (mulan_dose_response_corel16k.json; new file): one row per learner in S6's terms
try:
    _c16 = load("mulan_dose_response_corel16k.json")
    _v = _c16["datasets"]["corel16k"]
    put("corelXVIL", int(_v["L"]))
    put("corelXVIPopMAP", f3(_v["popularity_map"]))
    put("corelXVIWallMin", f"{_c16['_meta_run']['wall_sec'] / 60:.0f}")
    put("corelXVIRssGB", f"{_c16['_meta_run']['max_rss_mb'] / 1024:.1f}")
    _rows = []
    _worst_ratio, _n_repair_ge = 1.0, 0
    _worst_ten, _n_repair_ten, _n_collapse_ten, _n_collapse_r = 1.0, 0, 0, 0
    for _lk, _lname, _ltag in (("lgbm_default", "LightGBM (default)", "Default"), ("lgbm_strong", "LightGBM (regularized)", "Strong"), ("xgb", "XGBoost", "Xgb"), ("logreg", "Logistic regression", "Logreg"), ("mlp_posweight", "MLP (pos\\_weight)", "Mlp")):
        _a, _b = _v["cells"][f"{_lk}|w=1"], _v["cells"][f"{_lk}|w=r"]
        _q, _t = _v["cells"][f"{_lk}|w=sqrt(r)"], _v["cells"][f"{_lk}|w=10r"]
        put(f"corelXVIRawWone{_ltag}", f3(_a["map_raw"]))
        put(f"corelXVIRawWr{_ltag}", f3(_b["map_raw"]))
        put(f"corelXVIPlIsoPriorWr{_ltag}", f3(_b["map_per_label_iso_prior"]))
        put(f"corelXVIPooledWr{_ltag}", f3(_b["map_pooled_iso"]))
        put(f"corelXVIRawWsqrt{_ltag}", f3(_q["map_raw"]))
        put(f"corelXVIRawWten{_ltag}", f3(_t["map_raw"]))
        put(f"corelXVIPlIsoPriorWten{_ltag}", f3(_t["map_per_label_iso_prior"]))
        _worst_ratio = min(_worst_ratio, _b["map_raw"] / _a["map_raw"])
        _n_repair_ge += int(_b["map_per_label_iso_prior"] >= _a["map_raw"] - 0.01)
        _n_collapse_r += int(_b["map_raw"] < 0.5 * _a["map_raw"])
        _worst_ten = min(_worst_ten, _t["map_raw"] / _a["map_raw"])
        _n_repair_ten += int(_t["map_per_label_iso_prior"] >= _a["map_raw"] - 0.01)
        _n_collapse_ten += int(_t["map_raw"] < 0.5 * _a["map_raw"])
        _rows.append(f"{_lname} & {f3(_a['map_raw'])} & {f3(_q['map_raw'])} & {f3(_b['map_raw'])} & {f3(_b['map_per_label_iso_prior'])} & {f3(_b['map_pooled_iso'])} & {f3(_t['map_raw'])} & {f3(_t['map_per_label_iso_prior'])} \\\\")
    put("corelXVIWorstKeptShare", f"{100 * _worst_ratio:.0f}")  # at w=r: the weighted model keeps at least this share of its unweighted score (worst learner)
    put("nCorelXVIRepairWithin", _n_repair_ge)  # at w=r: learners whose per-label repair is within 0.01 of (or above) the unweighted raw score
    put("nCorelXVICollapseWr", _n_collapse_r)  # cells below half of the unweighted score at w=r (Figure 3's threshold)
    put("corelXVIWorstKeptShareTen", f"{100 * _worst_ten:.0f}")  # the same at w=10r
    put("nCorelXVIRepairWithinTen", _n_repair_ten)
    put("nCorelXVICollapseWten", _n_collapse_ten)
    write(FIG / "tab_mulan_corel16k_body.tex", "\n".join(_rows) + "\n")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))

# ---- ECIR abstract (2026-09-16): counts and medians the replacement abstract states; new macros only
def _put_new(key, val):
    assert tex_name(key) not in NUM, f"macro {key} already exists"  # never overwrite a released macro
    return put(key, val)


try:
    # MULAN, w=r cells where the weight costs more than 0.05 of MAP@K (nLossCells): the share of that loss the
    # analytic inversion returns, split by Figure 2B's saturation threshold (share of cells within 1e-9 of one)
    _sat_thr = 1e-4
    _md = load("mulan_dose_response.json")
    _unsat, _sat = [], []
    for _g in _md["datasets"].values():
        for _lk in _md["learners"]:
            _a, _b = _g["cells"][f"{_lk}|w=r"], _g["cells"][f"{_lk}|w=1"]
            _loss = _b["map_raw"] - _a["map_raw"]
            if _loss <= 0.05:
                continue
            _share = (_a["map_elkan_inversion_known_w"] - _a["map_raw"]) / _loss
            (_sat if _a["sat_ge_1m1e9"] >= _sat_thr else _unsat).append(_share)
    assert len(_unsat) + len(_sat) == int(NUM["nLossCells"]), "loss cells disagree with nLossCells"
    _put_new("MulanSatThresholdPct", f"{100 * _sat_thr:g}")
    _put_new("nMulanInvUnsatCells", len(_unsat))
    _put_new("nMulanInvSatCells", len(_sat))
    _put_new("MulanInvShareUnsatMedian", f"{100 * _median(_unsat):.0f}")
    _put_new("MulanInvShareSatMedian", f"{100 * _median(_sat):.0f}")

    # same-cap unweighted twins under per-label isotonic regression with the prior fallback: the weighted arm
    # trails (interval above zero), is level (interval contains zero) or leads (interval below zero)
    _trail = _level = _lead = 0
    for _dsk in ("santander", "instacart", "santander_xgb"):
        for _m in load(f"{_dsk}_capsweep_twins_bootstrap.json")["models"].values():
            _ci = _m["differences"]["twin_per_label_iso_prior_minus_S_per_label_iso_prior"]["ci95"]
            _trail += int(_ci[0] > 0)
            _lead += int(_ci[1] < 0)
            _level += int(_ci[0] <= 0 <= _ci[1])
    _put_new("nTwinCompare", _trail + _level + _lead)
    _put_new("nTwinWeightedTrail", _trail)
    _put_new("nTwinWeightedLevel", _level)
    _put_new("nTwinWeightedLead", _lead)

    # T5/T5b: one scale_pos_weight shared by all labels (santander_common_ladder.json, instacart_common_ladder.json)
    for _tag, _dsk in (("S", "santander"), ("IS", "instacart")):
        _c = load(f"{_dsk}_common_ladder.json")["S_lgbm_common"]
        _put_new(f"{_tag}commonSatOnePct", f"{100 * _c['saturation']['frac_exact_1']:.0f}")
        _put_new(f"{_tag}commonSatOne", f"{100 * _c['saturation']['frac_exact_1']:.2f}")
        _put_new(f"{_tag}commonRaw", f3(_c["raw"]["map7_te"]))
        _put_new(f"{_tag}commonPlIsoPrior", f3(_c["per_label_iso_prior"]["map7_te"]))

    # G1a (prereg/PREREG_v1.md section 3): row-dependent stacker against a separable model fitted the same way
    _gc = load("santander_nonseparable_repair.json")["contrasts"]
    _put_new("StackerGainSep", f3(_gc["C4_S_stacker_minus_S_sepLR"]["point"]))
    _put_new("StackerGainUnw", f3(_gc["C3_N_stacker_minus_N_iso"]["point"]))
    _put_new("StackerNahead", f3(_gc["C2_N_stacker_minus_S_stacker"]["point"]))
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))


# ---- ECIR body (2026-09-16): the pre-registered T and PREREG_v1 results the rewritten body states; new macros only
def _ci4(c, signed=True):
    s = "+" if signed else ""
    return f"{c['point']:{s}.4f}~[{c['ci95'][0]:{s}.4f},\\,{c['ci95'][1]:{s}.4f}]"


def _ci3(c, signed=True):
    s = "+" if signed else ""
    return f"{c['point']:{s}.3f}~[{c['ci95'][0]:{s}.3f},\\,{c['ci95'][1]:{s}.3f}]"


try:
    # T1: the Instacart unweighted MLP with the output bias initialized at the prior (outcome b)
    _t1 = load("instacart_mlp_prior_select.json")["decision"]
    _put_new("IMpriorNraw", f3(_t1["unweighted_raw_map7_te"]))
    _put_new("IMpriorNauc", f3(_t1["unweighted_within_label_auc"]))

    # T2: the Instacart LightGBM pair retrained with float32 margins stored (byte-identical probabilities)
    _t2 = load("instacart_margin.json")
    _put_new("ISmarginRawProb", f"{_t2['arms']['S']['representations']['p32']['raw']['te']['map7']:.4f}")
    _put_new("ISmarginRawMargin", f"{_t2['arms']['S']['representations']['m32']['raw']['te']['map7']:.4f}")
    _put_new("IStiedResolvedMarginPct", f"{100 * _t2['arms']['S']['ties']['frac_tied_cells_resolved_by_m32']:.3f}")
    _put_new("nISmarginIdentical", sum(int(m["identical_file"]) for m in _t2["retrain_check"]["models"].values()))

    # T3: calibration and evaluation split by customer (santander_custsplit.json)
    _t3 = load("santander_custsplit.json")
    _put_new("ScustOverlapPct", f"{100 * _t3['customers']['released_split_evaluation_rows_whose_customer_has_a_calibration_row']:.0f}")
    _put_new("ScustPlIsoPrior", f3(_t3["arms"]["S"]["customer_grouped"]["per_label_iso_prior_map7"]))
    _put_new("ScustDiff", f"{_t3['arms']['S']['grouped_minus_released_repair']:+.4f}")

    # T4: twin-referenced realized shift and inversion share per capped pair (twin_realized_shift.json)
    _t4 = {(p["dataset"], float(p["cap"])): p for p in load("twin_realized_shift.json")["points"]}
    for (_ds, _cap), _tag in (
        (("santander", 5.0), "SmdsFive"),
        (("santander", 2.0), "SmdsTwo"),
        (("santander_xgb", 5.0), "XSmdsFive"),
        (("instacart", 5.0), "ISmdsFive"),
    ):
        _put_new(f"{_tag}TwinRatio", f"{_t4[(_ds, _cap)]['ratio_median']:.2f}")
        _put_new(f"{_tag}TwinInvShare", f"{100 * _t4[(_ds, _cap)]['twin_referenced_inversion_share']:.0f}")
    _ish = [p["twin_referenced_inversion_share"] for (d, _), p in _t4.items() if d == "instacart"]
    _put_new("IcapTwinInvShareMin", f"{100 * min(_ish):.0f}")
    _put_new("IcapTwinInvShareMax", f"{100 * max(_ish):.0f}")
    _put_new("nTwinShareAtLeastHalf", sum(int(p["twin_referenced_inversion_share"] >= 0.5) for p in _t4.values()))
    _put_new("nTwinPoints", len(_t4))
    # capped settings whose median realized share is below one half (a count made after the results; the registered
    # rule of T4 is the implication the other way round); in each of them the inverse lowered MAP@7
    assert all(p["twin_referenced_inversion_share"] < 0 for p in _t4.values() if p["ratio_median"] < 0.5)
    _put_new("nRatioBelowHalf", sum(int(p["ratio_median"] < 0.5) for p in _t4.values()))

    # T6: cap chosen on the validation period (cap_select_validation.json)
    _t6 = load("cap_select_validation.json")["learners"]
    for _tag, _lk in (("S", "santander"), ("IS", "instacart"), ("XS", "santander_xgb")):
        _put_new(f"{_tag}capSelected", f"{_t6[_lk]['selected_cap']:g}")
        if _t6[_lk]["twin"] is not None:
            _put_new(f"{_tag}capSelTwinGap", _ci3(_t6[_lk]["twin"]["twin_per_label_iso_prior_minus_arm_per_label_iso_prior"]))

    # G1a: confidence intervals and descriptive tie statistics (santander_nonseparable_repair.json)
    _g1 = load("santander_nonseparable_repair.json")
    _put_new("StackerGainSepCi", _ci3(_g1["contrasts"]["C4_S_stacker_minus_S_sepLR"]))
    _put_new("StackerGainUnwCi", _ci3(_g1["contrasts"]["C3_N_stacker_minus_N_iso"]))
    _put_new("StackerNaheadCi", _ci3(_g1["contrasts"]["C2_N_stacker_minus_S_stacker"]))
    _put_new("SstackerMap", f3(_g1["map7_te"]["S_stacker"]))
    _put_new("NstackerMap", f3(_g1["map7_te"]["N_stacker"]))
    _put_new("StackerTiedAuc", f3(_g1["descriptive"]["tied_cell_auc"]["S_stacker"]["auc"]))
    _put_new("StackerReorderPct", f"{100 * _g1['descriptive']['within_row_reordering']['share_reordered_by_stacker']:.0f}")
    _put_new("StackerGainIso", f3(_g1["contrasts"]["C1_S_stacker_minus_S_iso"]["point"]))  # like-for-like with C3 (over isotonic)

    # uncapped and MLP pairs on the twin-referenced axis (twin_realized_shift_uncapped.json, descriptive)
    _unc = load("twin_realized_shift_uncapped.json")["points"]
    _sat_sh = [p["twin_referenced_inversion_share"] for p in _unc if p["weighted_saturation_frac_exact_1"] >= 1e-4]
    _put_new("nSatPairsTwin", len(_sat_sh))
    _put_new("SatPairsInvShareMax", f"{100 * max(_sat_sh):.0f}")

    # the largest stored margin in scientific notation for the prose (the released macro keeps its plain form)
    _mm = float(str(NUM["SmarginMaxMargin"]).replace(",", ""))
    _ex = int(math.floor(math.log10(_mm)))
    _put_new("SmarginMaxMarginSci", f"{_mm / 10 ** _ex:.1f}\\times10^{{{_ex}}}")

    # G3a: does the weight buy tail utility that reranking the unweighted model does not? (santander_tail_utility.json)
    _g3 = load("santander_tail_utility.json")
    _put_new("TailDprecCi", _ci4(_g3["primary"]["dP7"]))
    _put_new("TailDpspCi", _ci4(_g3["primary"]["dPSP7"]))
    _put_new("TailDpspMargin", f"{_g3['primary']['delta_psp']:g}")
    _put_new("TailAlphaStar", f"{_g3['alpha_star']:g}")
    _put_new("TailRecallW", f"{_g3['descriptive']['W']['tail_recall_at_7']:.2f}")
    _put_new("TailRecallN", f"{_g3['descriptive']['N_iso']['tail_recall_at_7']:.2f}")
    _put_new("TailCoverW", f"{_g3['descriptive']['W']['coverage_at_7']:.2f}")
    _put_new("TailCoverN", f"{_g3['descriptive']['N_iso']['coverage_at_7']:.2f}")

    # XGB-default: library-default regularization (santander_xgb_default_summary.json)
    _xd = load("santander_xgb_default_summary.json")
    _put_new("XDSsatOne", f"{100 * _xd['sigma']['S']:.1f}")
    _put_new("XDNraw", f3(_xd["map7_te"]["N_raw"]))
    _put_new("XDSraw", f3(_xd["map7_te"]["S_raw"]))
    _put_new("XDSplIsoPrior", f3(_xd["map7_te"]["S_per_label_iso_prior"]))
    _put_new("XDinvShare", f"{100 * _xd['R_inv']['point']:.0f}")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))

# ---- ECIR supplement S8 (2026-09-16): table bodies for the pre-registered checks; new files only
try:
    _lab = {"santander": ("Santander", "LightGBM"), "santander_xgb": ("Santander", "XGBoost"), "instacart": ("Instacart", "LightGBM"),
            "santander_mlp": ("Santander", "MLP"), "instacart_mlp": ("Instacart", "MLP")}
    _rows = []
    for _name in ("twin_realized_shift.json", "twin_realized_shift_uncapped.json"):
        for _p in load(_name)["points"]:
            _ds, _lr = _lab[_p["dataset"]]
            _cap = "none" if _p["cap"] is None else f"{float(_p['cap']):g}"
            _rows.append(
                f"{_ds} & {_lr} & {_cap} & ${_p['ratio_median']:.2f}$ & {100 * _p['weighted_saturation_frac_exact_1']:.1f} & "
                f"{f3(_p['weighted_raw_map7_te'])} & {f3(_p['inversion_map7_te'])} & {f3(_p['twin_raw_map7_te'])} & "
                f"${100 * _p['twin_referenced_inversion_share']:.0f}$ \\\\"
            )
    write(FIG / "tab_twin_shift_body.tex", "\n".join(_rows) + "\n")

    _g1m = load("santander_nonseparable_repair.json")["map7_te"]
    _rows = [f"{_a} & {f3(_g1m[_k])} \\\\" for _a, _k in (
        ("\\Sm raw", "S_raw"), ("\\Sm, per-label isotonic (prior fallback)", "S_iso"), ("\\Sm, separable logistic model (a, b)", "S_sepLR"),
        ("\\Sm, row-dependent stacker (a--e)", "S_stacker"), ("\\Nm, per-label isotonic (prior fallback)", "N_iso"), ("\\Nm, row-dependent stacker (a--e)", "N_stacker"))]
    write(FIG / "tab_nonseparable_body.tex", "\n".join(_rows) + "\n")

    _xd = load("santander_xgb_default_summary.json")
    _xr, _xm = _xd["released_reg_lambda_0"], _xd["map7_te"]
    _rows = [
        f"weighted raw & {f3(_xr['S_raw'])} & {f3(_xm['S_raw'])} \\\\",
        f"analytic inversion & {f3(_xr['S_inversion'])} & {f3(_xm['S_inversion'])} \\\\",
        f"per-label isotonic, prior fallback & {f3(_xr['S_per_label_iso_prior'])} & {f3(_xm['S_per_label_iso_prior'])} \\\\",
        f"unweighted raw & {f3(_xr['N_raw'])} & {f3(_xm['N_raw'])} \\\\",
        f"weighted cells at $1.0$ (\\%) & {100 * _xr['sigma_S']:.1f} & {100 * _xd['sigma']['S']:.1f} \\\\",
    ]
    write(FIG / "tab_xgb_default_body.tex", "\n".join(_rows) + "\n")

    _t6l = load("cap_select_validation.json")["learners"]
    _rows = []
    for _lk, _nm in (("santander", "Santander, LightGBM"), ("santander_xgb", "Santander, XGBoost"), ("instacart", "Instacart, LightGBM")):
        _v = _t6l[_lk]
        _by = _v["validation_raw_map7_by_cap"]
        _gap = _v["twin"]["twin_per_label_iso_prior_minus_arm_per_label_iso_prior"] if _v["twin"] else None
        _rows.append(
            f"{_nm} & " + " & ".join(f3(_by[_c]) for _c in ("0.3", "0.7", "1", "2", "5"))
            + f" & {_v['selected_cap']:g} & {f3(_v['selected_test_per_label_iso_prior_map7_te'])} & "
            + (f"${_ci3(_gap)}$" if _gap else "--") + " \\\\"
        )
    write(FIG / "tab_cap_select_body.tex", "\n".join(_rows) + "\n")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))
# ---- P4 (prereg/PREREG_v1.md section 5, descriptive): the odds-shift share over the six train-row draws.
# santander_seeds.json is frozen at v0.4.1 and is not recomputed; draws 0-2 of the new file are its three draws.
try:
    _p4 = load("santander_odds_share_draws.json")["odds_shift_share"]
    _put_new("nOddsShareDraws", _p4["n_draws"])
    _put_new("OddsShareDrawMin", f"{100 * _p4['min']:.0f}")
    _put_new("OddsShareDrawMax", f"{100 * _p4['max']:.0f}")
    # the same six uncapped draws: class-weight slippage per draw (what-if minus the weighted arm's raw score)
    _p4slip = [d["whatif"] - d["S_raw"] for d in load("santander_odds_share_draws.json")["draws"]]
    assert len(_p4slip) == _p4["n_draws"] and min(_p4slip) > 0
    # two separately seeded draws of a share 0.9 of the training rows (train_matched_pair.py, sub=0.9) have 0.9 squared of the rows in common in expectation
    _put_new("DrawPairOverlapPct", f"{100 * 0.9 * 0.9:.0f}")
    _put_new("OddsShareDrawSlipMin", f"{min(_p4slip):+.2f}")
    _put_new("OddsShareDrawSlipMax", f"{max(_p4slip):+.2f}")
    _p4raw = [d["S_raw"] for d in load("santander_odds_share_draws.json")["draws"]]
    _put_new("OddsShareDrawSrawMin", f3(min(_p4raw)))
    _put_new("OddsShareDrawSrawMax", f3(max(_p4raw)))
    _put_new("OddsShareDrawMean", f"{100 * _p4['mean']:.0f}")
    _put_new("OddsShareDrawSd", f"{100 * _p4['sd']:.1f}")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))
# ---- G1a on Instacart (prereg/PREREG_v1.md section 3, the F2 secondary contrast; result file added 2026-09-16).
# The registered test does not reproduce the Santander gain: C4 is equivalent inside the margin.
try:
    _isg = load("instacart_nonseparable_repair.json")
    _put_new("ISstackerGainSepCi", _ci3(_isg["contrasts"]["C4_S_stacker_minus_S_sepLR"]))
    _put_new("ISstackerNaheadCi", _ci3(_isg["contrasts"]["C2_N_stacker_minus_S_stacker"]))
    _put_new("ISstackerMap", f3(_isg["map7_te"]["S_stacker"]))
    _put_new("ISstackerTiedAuc", f3(_isg["descriptive"]["tied_cell_auc"]["S_stacker"]["auc"]))
    _put_new("nISstackerPcaRank", _isg["fits"]["S_stacker"]["row_context_pca"]["rank"])
    _put_new("nISstackerCsel", _isg["fits"]["S_stacker"]["labels_in_C_selection"])
    _put_new("nISstackerEligible", f"{_isg['fits']['S_stacker']['labels_eligible']:,}")
    # the optional tie-rule sensitivity of the F2 contrast (C19): the contrast does not move, the collapsed
    # weighted raw arm does, which is what shows the permutation is live on this dataset too
    _ist = _isg["tie_rule_sensitivity"]["permutations"]
    _put_new("ISTieSpreadCfour", f"{max(r['C4'] for r in _ist) - min(r['C4'] for r in _ist):.4f}")
    _put_new("ISTieRawMin", f"{min(r['S_raw_map7'] for r in _ist):.4f}")
    _put_new("ISTieRawMax", f"{max(r['S_raw_map7'] for r in _ist):.4f}")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))
# ---- Registered per-contrast reporting (prereg/PREREG_v1.md section 1): the achieved power at twice the margin,
# and the five-permutation tie-rule sensitivity of the G3a primary contrast (the G1a one was not computed; C19).
try:
    _rp1 = load("santander_nonseparable_repair.json")
    _rp2 = load("santander_tail_utility.json")
    _rpt = _rp2["primary"]["tie_rule_sensitivity"]
    _put_new("nTiePerms", len(_rpt))
    _put_new("PowerCfour", f"{_rp1['contrasts']['C4_S_stacker_minus_S_sepLR']['power_2delta']:.2f}")
    _put_new("PowerDpsp", f"{_rp2['primary']['dPSP7']['power_2delta']:.2f}")
    _put_new("TieSpreadDpsp", f"{max(r['dPSP'] for r in _rpt) - min(r['dPSP'] for r in _rpt):.4f}")
    # the same check on the G1a primary contrast, with the weighted raw arm carried as the control that shows
    # the permutation does move cells that are tied (C19)
    _rpc = _rp1["tie_rule_sensitivity"]["permutations"]
    _put_new("TieSpreadCfour", f"{max(r['C4'] for r in _rpc) - min(r['C4'] for r in _rpc):.4f}")
    _put_new("TieRawMin", f3(min(r["S_raw_map7"] for r in _rpc)))
    _put_new("TieRawMax", f3(max(r["S_raw_map7"] for r in _rpc)))
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))
# ---- ECIR reconstruction (2026-09-17 re-audit): counts and ranges the rewritten text states; re-aggregations of
# existing result files only, each checked against the macros it must agree with. Descriptive, not registered.
try:
    # capped weighted settings, and the ones with a same-cap unweighted twin
    _capped = 0
    for _dsk in ("santander", "santander_xgb", "instacart"):
        _capped += sum(1 for _k, _m in load(f"{_dsk}_capsweep.json")["models"].items() if float(_m.get("cap") or 0) > 0)
    _put_new("nCapWeighted", _capped)

    # promised-shift share against the same-cap twin: above 1 means the trained arm lost less than promised
    _shares = {}
    for _dsk, _file in (("santander", "santander_capsweep.json"), ("santander_xgb", "santander_xgb_capsweep.json"),
                        ("instacart", "instacart_capsweep_twins.json")):
        for _m in load(_file)["models"].values():
            if "unweighted_twin" in _m:
                _shares[(_dsk, float(_m["cap"]))] = _m["unweighted_twin"]["odds_shift_share_te"]
    assert len(_shares) == int(NUM["nTwinCompare"]), "twin settings disagree with nTwinCompare"
    _sant = [v for (d, _), v in _shares.items() if d in ("santander", "santander_xgb")]
    _inst = [v for (d, _), v in _shares.items() if d == "instacart"]
    _put_new("nSantTwinSettings", len(_sant))
    _put_new("nSantOverPromised", sum(int(v > 1) for v in _sant))
    _put_new("nIcapTwinSettings", len(_inst))
    _put_new("nIcapUnderPromised", sum(int(v < 1) for v in _inst))

    # raw twin against raw weighted arm, and the calibrated weighted arm against the RAW twin (mismatched calibrator)
    _raw_trail = _mis_ahead = 0
    for _dsk in ("santander", "instacart", "santander_xgb"):
        for _m in load(f"{_dsk}_capsweep_twins_bootstrap.json")["models"].values():
            _d = _m["differences"]
            _raw_trail += int(_d["twin_raw_minus_S_raw"]["ci95"][0] > 0)
            _mis_ahead += int(_d["twin_raw_minus_S_per_label_iso_prior"]["ci95"][1] < 0)
    _put_new("nTwinRawTrail", _raw_trail)
    _put_new("nTwinMismatchWeightedAhead", _mis_ahead)
    for _tag, _dsk in (("S", "santander"), ("XS", "santander_xgb")):
        _put_new(f"{_tag}mdsFiveciTwinRawVsIso", _ci_str(
            load(f"{_dsk}_capsweep_twins_bootstrap.json")["models"]["S_weighted_mds5"]["differences"]["twin_raw_minus_S_per_label_iso_prior"]))

    # capped settings where subtracting ln w_j raised MAP@7 (twin-referenced inversion share above zero)
    _t4r = load("twin_realized_shift.json")["points"]
    assert len(_t4r) == int(NUM["nTwinPoints"])
    _put_new("nInvHelped", sum(int(p["twin_referenced_inversion_share"] > 0) for p in _t4r))

    # same-calibrator twin lead of the uncapped pairs over the three train-row draws
    for _tag, _dsk in (("", "santander"), ("I", "instacart")):
        _gaps = [d["N_per_label_iso_prior"]["map7_te"] - d["S_per_label_iso_prior"]["map7_te"] for d in load(f"{_dsk}_seeds.json")["draws"]]
        assert len(_gaps) == int(NUM[f"{_tag}seedN"])
        _put_new(f"{_tag}seedTwinGapMin", f"{min(_gaps):+.3f}")
        _put_new(f"{_tag}seedTwinGapMax", f"{max(_gaps):+.3f}")

    # the twin's lead at the validation-selected cap as a point value (the interval macros carry the CI)
    _cs = load("cap_select_validation.json")["learners"]
    _put_new("ScapSelTwinGapPoint", f"{_cs['santander']['twin']['twin_per_label_iso_prior_minus_arm_per_label_iso_prior']['point']:+.3f}")
    _put_new("IScapSelTwinGapPoint", f"{_cs['instacart']['twin']['twin_per_label_iso_prior_minus_arm_per_label_iso_prior']['point']:+.3f}")
    assert NUM["ScapSelTwinGap"].startswith(NUM["ScapSelTwinGapPoint"]) and NUM["IScapSelTwinGap"].startswith(NUM["IScapSelTwinGapPoint"])

    # the label-free prevalence offset on the uncapped Santander model: labels whose bisection hit the search bound
    _put_new("SlabelFreeAtBound", load("santander_capsweep.json")["models"]["S_lgbm_spw"]["b_prior"]["n_at_search_bound"])

    # T1, Santander MLP initialized at the prior (registered "supplement only"; santander_mlp_prior_ladder.json)
    _mp = load("santander_mlp_prior_ladder.json")
    _put_new("MpriorSraw", f3(_mp["S_mlp_posweight"]["raw"]["map7_te"]))
    _put_new("MpriorSplIsoPrior", f3(_mp["S_mlp_posweight"]["per_label_iso_prior"]["map7_te"]))
    _put_new("MpriorNraw", f3(_mp["N_mlp_unweighted"]["raw"]["map7_te"]))
    _put_new("MpriorNplIsoPrior", f3(_mp["N_mlp_unweighted"]["per_label_iso_prior"]["map7_te"]))

    # G1a on Instacart (F2): the registered equivalence margin, for the registered outcome sentence
    _put_new("ISstackerDelta", f"{load('instacart_nonseparable_repair.json')['_meta']['delta']:g}")
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))
# ---- ECIR C''' draft (2026-09-17): the signed decomposition in metric points, and how far Theorem 1 reaches over the
# twin settings. Re-aggregations of existing result files only, each checked against the shares or counts already
# released. Descriptive, chosen after the results (deviation C31).
try:
    # uncapped pairs (all test rows): promised-shift component M_0 - M_shift and class-weight slippage M_shift - M_w
    for _tag, _file in (("S", "santander_whatif.json"), ("XS", "santander_xgb_whatif.json"), ("IS", "instacart_whatif.json"),
                        ("MS", "santander_mlp_whatif.json"), ("IMS", "instacart_mlp_whatif.json")):
        _w = load(_file)
        _m0, _msh, _mw = _w["N_raw"], _w["whatif_N_plus_a_lnw"]["1.0"], _w["S_actual"]
        assert abs((_m0 - _msh) / (_m0 - _mw) - _w["loss_share"]["odds_shift_part"]) < 1e-9, _file
        _put_new(f"{_tag}prom", f"{_m0 - _msh:.3f}")
        _put_new(f"{_tag}slip", f"{_msh - _mw:+.3f}")

    # capped settings with a same-cap twin (70% evaluation split): the same two quantities
    _slip = {}
    for _tag, _dsk, _twfile in (("S", "santander", "santander_capsweep.json"), ("XS", "santander_xgb", "santander_xgb_capsweep.json"),
                                ("IS", "instacart", "instacart_capsweep_twins.json")):
        _arms = load(f"{_dsk}_capsweep.json")["models"]
        for _k, _m in load(_twfile)["models"].items():
            if "unweighted_twin" not in _m:
                continue
            _tw = _m["unweighted_twin"]
            _m0, _msh = _tw["map_raw"]["map7_te"], _tw["map_whatif_N_plus_lnw"]["map7_te"]
            _mw = _arms[_k]["map_raw"]["map7_te"]
            assert abs((_m0 - _msh) / (_m0 - _mw) - _tw["odds_shift_share_te"]) < 1e-9, (_dsk, _k)
            _c = float(_m["cap"])
            _slip[(_tag, _c)] = _msh - _mw
            _put_new(f"{_tag}mds{CAP_TAG[_c]}prom", f"{_m0 - _msh:.3f}")
            _put_new(f"{_tag}mds{CAP_TAG[_c]}slip", f"{_msh - _mw:+.3f}")
    assert len(_slip) == int(NUM["nTwinCompare"])
    _sant = [v for (t, _), v in _slip.items() if t in ("S", "XS")]
    assert sum(int(v < 0) for v in _sant) == int(NUM["nSantOverPromised"])
    _put_new("SslipCapMin", f"{min(_sant):+.3f}")
    _put_new("SslipCapMax", f"{max(_sant):+.3f}")

    # intervals for the capped slippage values above ({dataset}_slippage_bootstrap.json; descriptive, deviation C41 (o)):
    # evaluation rows resampled by customer where customer ids exist (Santander), by row otherwise (Instacart: one row per user)
    _sb_rows, _sb_excl = [], 0
    for _tag, _dsk, _dn, _ln in (("S", "santander", "Santander", "LightGBM"), ("XS", "santander_xgb", "Santander", "XGBoost"),
                                 ("IS", "instacart", "Instacart", "LightGBM")):
        for _m in sorted(load(f"{_dsk}_slippage_bootstrap.json")["models"].values(), key=lambda m: m["cap"]):
            _c = float(_m["cap"])
            assert ("customer_bootstrap" in _m) == (_tag in ("S", "XS")), (_dsk, _c)  # Santander by customer, Instacart by row (one row per user)
            _ci = _m.get("customer_bootstrap", _m["row_bootstrap"])["slippage_shifted_twin_minus_weighted_raw"]
            _pc = _m.get("customer_bootstrap", _m["row_bootstrap"])["predicted_cost_twin_raw_minus_shifted_twin"]
            assert abs(_ci["point"] - _slip[(_tag, _c)]) < 1e-9, (_dsk, _c)
            _lo, _hi = _ci["ci95"]
            _sb_excl += int(_lo > 0 or _hi < 0)
            if _tag in ("S", "XS"):
                assert _hi < 0, (_dsk, _c)  # the body says every Santander interval lies below zero
            _put_new(f"{_tag}mds{CAP_TAG[_c]}slipCi", f"[{_lo:+.4f},\\,{_hi:+.4f}]")
            _sb_rows.append(f"{_dn} & {_ln} & {_c:g} & ${_pc['point']:.3f}$ & $[{_pc['ci95'][0]:.3f},\\,{_pc['ci95'][1]:.3f}]$ & "
                            f"${_ci['point']:+.4f}$ & $[{_lo:+.4f},\\,{_hi:+.4f}]$ \\\\")
    assert len(_sb_rows) == int(NUM["nTwinCompare"])
    _put_new("nSlipCiExcludeZero", _sb_excl)
    write(FIG / "tab_slippage_ci_body.tex", "\n".join(_sb_rows) + "\n")

    # the capped Santander twin comparisons with whole customers resampled ({dataset}_capsweep_twins_bootstrap_customer.json;
    # descriptive, deviation C41 (q)): the verdict of every comparison must be reported beside the row bootstrap's
    def _side(ci):
        return "twin" if ci[0] > 0 else ("weighted" if ci[1] < 0 else "zero")
    _cu_rows, _cu_n, _cu_same = [], 0, 0
    for _dsk, _ln in (("santander", "LightGBM"), ("santander_xgb", "XGBoost")):
        for _m in sorted(load(f"{_dsk}_capsweep_twins_bootstrap_customer.json")["models"].values(), key=lambda m: m["cap"]):
            for _name in _m["differences"]:
                _cu_n += 1
                _cu_same += int(_side(_m["differences"][_name]["ci95"]) == _side(_m["row_bootstrap_reference"][_name]["ci95"]))
            _g, _r = _m["differences"]["twin_per_label_iso_prior_minus_S_per_label_iso_prior"], _m["row_bootstrap_reference"]["twin_per_label_iso_prior_minus_S_per_label_iso_prior"]
            assert abs(_g["point"] - _r["point"]) < 1e-9
            _cu_rows.append(f"{_ln} & {_m['cap']:g} & ${_g['point']:+.4f}$ & $[{_r['ci95'][0]:+.4f},\\,{_r['ci95'][1]:+.4f}]$ & $[{_g['ci95'][0]:+.4f},\\,{_g['ci95'][1]:+.4f}]$ \\\\")
    _put_new("nCustomerTwinComparisons", _cu_n)
    _cm = load("santander_capsweep_twins_bootstrap_customer.json")["_meta"]
    _put_new("CustRowsPerCustomer", f"{_cm['n_rows_with_positives_te'] / _cm['n_customers']:.2f}")
    _cs = load("santander_custsplit.json")["customers"]
    _put_new("CustRowsPerCustomerAll", f"{_cs['n_test_rows'] / _cs['n_customers']:.1f}")  # all test rows per customer
    _put_new("nCustomerTwinSameVerdict", _cu_same)
    write(FIG / "tab_twins_customer_body.tex", "\n".join(_cu_rows) + "\n")

    # classical score normalizations of metasearch on the released pairs ({dataset}_ir_normalization.json; descriptive)
    _ir_rows = []
    for _dsk, _dn, _tagp in (("santander", "Santander", "S"), ("instacart", "Instacart", "IS")):
        _ir = load(f"{_dsk}_ir_normalization.json")["models"]
        _lad = load(f"{_dsk}_ladder.json")
        for _mk, _arm, _tag in (("S_lgbm_spw", "weighted", "W"), ("N_lgbm_unweighted", "twin", "N")):
            _m = _ir[_mk]
            assert abs(_m["raw"]["map7_te"] - _lad[_mk]["raw"]["map7_te"]) < 1e-9, (_dsk, _mk)
            _iso = _lad[_mk]["per_label_iso_prior"]["map7_te"]
            _best = max(_m[k]["map7_te"] for k in ("standard", "sum", "zmuv"))
            if _tag == "W":
                _put_new(f"{_tagp}irNormBest{_tag}", f3(_best))
            _ir_rows.append(f"{_dn} & {_arm} & {f3(_m['raw']['map7_te'])} & {f3(_m['standard']['map7_te'])} & {f3(_m['sum']['map7_te'])} & "
                            f"{f3(_m['zmuv']['map7_te'])} & {f3(_iso)} \\\\")
        _capk = "S_weighted_mds2" if _dsk == "santander" else "S_weighted_mds5"
        _m = _ir[_capk]
        _ir_rows.append(f"{_dn} & weighted, $c={_m['config'].split('mds')[1]}$ & {f3(_m['raw']['map7_te'])} & {f3(_m['standard']['map7_te'])} & "
                        f"{f3(_m['sum']['map7_te'])} & {f3(_m['zmuv']['map7_te'])} & {f3(_lad[_capk]['per_label_iso_prior']['map7_te'])} \\\\")
    write(FIG / "tab_ir_normalization_body.tex", "\n".join(_ir_rows) + "\n")
    # labels without a scale (all calibration scores equal): only the uncapped weighted Instacart arm has any
    _irI = load("instacart_ir_normalization.json")["models"]
    _nconst = {m["standard"]["labels_with_constant_calibration_scores"] for k, m in _irI.items() if k != "S_lgbm_spw"}
    _nconst |= {m["standard"]["labels_with_constant_calibration_scores"] for m in load("santander_ir_normalization.json")["models"].values()}
    assert _nconst == {0}, _nconst
    # the paragraph says: the best label-free normalization beats the analytic inverse on both uncapped weighted arms
    for _dsk in ("santander", "instacart"):
        _b = max(load(f"{_dsk}_ir_normalization.json")["models"]["S_lgbm_spw"][k]["map7_te"] for k in ("standard", "sum", "zmuv"))
        assert _b > load(f"{_dsk}_ladder.json")["S_lgbm_spw"]["elkan_inversion_known_w"]["map7_te"], _dsk
    _put_new("nISirNormConstLabels", _irI["S_lgbm_spw"]["standard"]["labels_with_constant_calibration_scores"])
    _put_new("ISirNormBestWConstZero", f3(max(_irI["S_lgbm_spw"][k]["map7_te_constant_labels_set_to_zero"] for k in ("standard", "sum", "zmuv"))))
    assert max(_irI["S_lgbm_spw"][k]["map7_te_constant_labels_set_to_zero"] for k in ("standard", "sum", "zmuv")) < load("instacart_ladder.json")["S_lgbm_spw"]["per_label_iso_prior"]["map7_te"]
    # the supplement says: on the twins and on every capped weighted arm all three normalizations lower the raw score,
    # except the standard normalization of the Instacart twin; and the best one stays below the per-label isotonic map
    for _dsk in ("santander", "instacart"):
        _ir = load(f"{_dsk}_ir_normalization.json")["models"]
        _lad = load(f"{_dsk}_ladder.json")
        for _mk, _m in _ir.items():
            _raw = _m["raw"]["map7_te"]
            if _mk == "N_lgbm_unweighted" or "_mds" in _mk:
                for _k in ("standard", "sum", "zmuv"):
                    if (_dsk, _mk, _k) == ("instacart", "N_lgbm_unweighted", "standard"):
                        assert _m[_k]["map7_te"] > _raw
                    else:
                        assert _m[_k]["map7_te"] < _raw, (_dsk, _mk, _k)
        assert max(_ir["S_lgbm_spw"][k]["map7_te"] for k in ("standard", "sum", "zmuv")) < _lad["S_lgbm_spw"]["per_label_iso_prior"]["map7_te"]

    # capped settings where subtracting ln w_j lowered MAP@7 below the weighted arm's raw score
    _t4r = load("twin_realized_shift.json")["points"]
    _put_new("nInvHurt", sum(int(p["twin_referenced_inversion_share"] < 0) for p in _t4r))
    assert int(NUM["nInvHurt"]) + int(NUM["nInvHelped"]) == int(NUM["nTwinPoints"])
    # within-label AUC of each weighted arm against its twin, and the MAP@7 gap per-label calibration leaves
    # (twin minus weighted, both calibrated with the prior fallback); 11 capped settings plus the 3 uncapped pairs
    _auc = []
    for _lad, _twf, _bf in (("santander_ladder.json", "santander_capsweep.json", "santander_capsweep_twins_bootstrap.json"),
                            ("santander_xgb_ladder.json", "santander_xgb_capsweep.json", "santander_xgb_capsweep_twins_bootstrap.json"),
                            ("instacart_ladder.json", "instacart_capsweep_twins.json", "instacart_capsweep_twins_bootstrap.json")):
        _L, _T, _B = load(_lad), load(_twf)["models"], load(_bf)["models"]
        for _k, _b in _B.items():
            _tw, _pt = _T[_k]["unweighted_twin"], _b["point"]
            _auc.append((_lad, float(_T[_k]["cap"]), _L[_k]["within_label_auc_mean_sub200k"], _tw["within_label_auc_mean_sub200k"],
                         _pt["twin_per_label_iso_prior"] - _pt["S_per_label_iso_prior"]))
    for _lad, _sk, _nk in (("santander_ladder.json", "S_lgbm_spw", "N_lgbm_unweighted"), ("santander_xgb_ladder.json", "S_xgb_spw", "N_xgb_unweighted"),
                           ("instacart_ladder.json", "S_lgbm_spw", "N_lgbm_unweighted")):
        _L = load(_lad)
        _auc.append((_lad, 0.0, _L[_sk]["within_label_auc_mean_sub200k"], _L[_nk]["within_label_auc_mean_sub200k"],
                     _L[_nk]["per_label_iso_prior"]["map7_te"] - _L[_sk]["per_label_iso_prior"]["map7_te"]))
    assert len(_auc) == int(NUM["nTwinCompare"]) + 3

    def _ranks(v):
        _order = sorted(range(len(v)), key=lambda i: v[i])
        _r = [0.0] * len(v)
        i = 0
        while i < len(v):
            j = i
            while j + 1 < len(v) and v[_order[j + 1]] == v[_order[i]]:
                j += 1
            for m in range(i, j + 1):
                _r[_order[m]] = (i + j) / 2 + 1
            i = j + 1
        return _r
    _rx, _ry = _ranks([a[3] - a[2] for a in _auc]), _ranks([a[4] for a in _auc])
    _mx, _my = sum(_rx) / len(_rx), sum(_ry) / len(_ry)
    _rho = sum((a - _mx) * (b - _my) for a, b in zip(_rx, _ry)) / (
        sum((a - _mx) ** 2 for a in _rx) ** 0.5 * sum((b - _my) ** 2 for b in _ry) ** 0.5)
    _put_new("nAucSettings", len(_auc))
    _put_new("rhoAucGap", f"{_rho:.2f}")
    _low = [a for a in _auc if a[0] in ("santander_ladder.json", "santander_xgb_ladder.json") and 0 < a[1] <= 1]
    _put_new("SaucLowCapMin", f"{min(a[2] for a in _low):.2f}")
    _put_new("SaucLowCapMax", f"{max(a[2] for a in _low):.2f}")
    _put_new("STwinAucLowCapMin", f"{min(a[3] for a in _low):.2f}")
    _put_new("STwinAucLowCapMax", f"{max(a[3] for a in _low):.2f}")
    _put_new("SgapLowCapMin", f"{min(a[4] for a in _low):.2f}")
    _put_new("SgapLowCapMax", f"{max(a[4] for a in _low):.2f}")
    # the same association on the public benchmarks (out of the settings it was read from): every MULAN learner
    # cell at w=r against the same learner at w=1, AUC deficit against the gap after per-label isotonic regression
    _mu = []
    for _dsd in load("mulan_dose_response.json")["datasets"].values():
        _cells = _dsd["cells"]
        for _lk in sorted({k.split("|")[0] for k in _cells}):
            _a, _b = _cells.get(f"{_lk}|w=1"), _cells.get(f"{_lk}|w=r")
            if _a and _b:
                _mu.append((_a["within_label_auc"] - _b["within_label_auc"], _a["map_per_label_iso_prior"] - _b["map_per_label_iso_prior"]))
    assert len(_mu) == int(NUM["nDoseCells"])
    _mrx, _mry = _ranks([m[0] for m in _mu]), _ranks([m[1] for m in _mu])
    _mmx, _mmy = sum(_mrx) / len(_mrx), sum(_mry) / len(_mry)
    _mrho = sum((a - _mmx) * (b - _mmy) for a, b in zip(_mrx, _mry)) / (
        sum((a - _mmx) ** 2 for a in _mrx) ** 0.5 * sum((b - _mmy) ** 2 for b in _mry) ** 0.5)
    _put_new("mulanAucGapRho", f"{_mrho:.2f}")

    # a moderate weight: Santander LightGBM at w = sqrt(n-/n+) (uncapped, all test rows) against the same twin, with
    # the what-if at a = 0.5 (the twin's logits plus 0.5 ln w_j); and the 55 MULAN learner cells at w = sqrt(r)
    _lad = load("santander_ladder.json")
    _wi = load("santander_whatif.json")
    _m0, _mw = _wi["N_raw"], _lad["S_weighted_sqrt"]["raw"]["map7_all"]
    assert abs(_m0 - _lad["N_lgbm_unweighted"]["raw"]["map7_all"]) < 1e-9
    _msh = _wi["whatif_N_plus_a_lnw"]["0.5"]
    _put_new("SsqrtTotal", f"{_m0 - _mw:.3f}")
    _put_new("SsqrtProm", f"{_m0 - _msh:.3f}")
    _put_new("SsqrtSlip", f"{_msh - _mw:+.3f}")
    _put_new("SsqrtPromShare", f"{100 * (_m0 - _msh) / (_m0 - _mw):.0f}")
    _put_new("SsqrtInvShare", f"{100 * (_lad['S_weighted_sqrt']['elkan_inversion_known_w']['map7_all'] - _mw) / (_m0 - _mw):.0f}")
    _put_new("SsqrtAuc", f"{_lad['S_weighted_sqrt']['within_label_auc_mean_sub200k']:.3f}")
    _put_new("SsqrtCalGap", f"{_lad['N_lgbm_unweighted']['per_label_iso_prior']['map7_te'] - _lad['S_weighted_sqrt']['per_label_iso_prior']['map7_te']:.3f}")
    _sq_cost = _sq_col = 0
    for _dsd in load("mulan_dose_response.json")["datasets"].values():
        for _key, _c in _dsd["cells"].items():
            _lk, _wk = _key.split("|")
            if _wk != "w=sqrt(r)":
                continue
            _b0 = _dsd["cells"][f"{_lk}|w=1"]["map_raw"]
            _sq_cost += int(_b0 - _c["map_raw"] > 0.05)
            _sq_col += int(_c["map_raw"] < 0.5 * _b0)
    _put_new("nMulanSqrtCostCells", _sq_cost)
    _put_new("nMulanSqrtCollapseCells", _sq_col)
    # MULAN uncapped boosters at w=r: cells whose weighted raw score falls below the unweighted what-if (positive slippage)
    _bp = _bn = 0
    for _dsd in load("mulan_dose_response.json")["datasets"].values():
        for _lk in ("lgbm_default", "lgbm_strong", "xgb"):
            _c = _dsd["cells"][f"{_lk}|w=r"]
            _bn += 1
            _bp += int(_c["map_whatif_unweighted_plus_lnw"] - _c["map_raw"] > 0)
    assert _bn == 3 * int(NUM["nMulan"])
    _put_new("nMulanBoostCells", _bn)
    _put_new("nMulanBoostPosSlip", _bp)
    _five = [a for a in _auc if a[0] == "santander_ladder.json" and a[1] == 5.0][0]
    _put_new("SmdsFiveAuc", f"{_five[2]:.2f}")
    _put_new("SmdsFiveTwinAuc", f"{_five[3]:.2f}")

    # realized share of ln w_j over the Santander settings with a twin (LightGBM and XGBoost): all below one
    _sr = [p["ratio_median"] for p in _t4r if p["dataset"] in ("santander", "santander_xgb")]
    assert len(_sr) == int(NUM["nSantTwinSettings"]) and max(_sr) < 1
    _put_new("SratioCapMin", f"{min(_sr):.2f}")
    _put_new("SratioCapMax", f"{max(_sr):.2f}")
    # realized share of ln w_j at the Instacart caps where slippage stays positive despite under-realization
    for _p in _t4r:
        if _p["dataset"] == "instacart" and float(_p["cap"]) in (0.3, 1.0):
            _put_new(f"ISmds{CAP_TAG[float(_p['cap'])]}TwinRatio", f"{_p['ratio_median']:.2f}")

    # Theorem 1(b): twin settings whose log-weights spread beyond 4 T eta c (no row-constant residual possible);
    # Santander labels whose ln w_j exceeds 2 T eta c (delta = 0 impossible); Theorem 1(c): label pairs more than
    # T eta c apart in ln w_j, whose corrected order is forced into the prevalence direction
    _excl = 0
    for _dsk, _twfile in (("santander", "santander_capsweep.json"), ("santander_xgb", "santander_xgb_capsweep.json"),
                          ("instacart", "instacart_capsweep_twins.json")):
        _twins = load(_twfile)["models"]
        for _k, _m in load(f"{_dsk}_capsweep.json")["models"].items():
            if "unweighted_twin" not in _twins.get(_k, {}):
                continue
            _lnw, _tec = _m["ln_w_per_label"], float(_m["T_eta_c"])
            assert abs(_tec - float(_m["T"]) * float(_m["eta"]) * float(_m["cap"])) < 1e-9
            _excl += int(max(_lnw) - min(_lnw) > 4 * _tec)
            if _dsk == "santander":
                _ct = CAP_TAG[float(_m["cap"])]
                _put_new(f"Smds{_ct}nLnwAboveTwoBudget", sum(int(v > 2 * _tec) for v in _lnw))
                _pairs = [abs(a - b) > _tec for i, a in enumerate(_lnw) for b in _lnw[i + 1:]]
                _put_new(f"Smds{_ct}PairsBeyondBudgetPct", f"{100 * sum(_pairs) / len(_pairs):.0f}")
    _put_new("nSpreadExcl", _excl)
except (FileNotFoundError, KeyError) as e:
    print("skipped section:", _why(e))
# ---- The descriptive arms of deviation C37 (capsel_extra.json, 2026-09-18): the initial-score 2x2 and the round
# budget at the selected cap. Not registered; no registered decision uses them. New macros only.
_f = RES / "capsel_extra.json"
if _f.exists():
    _xe = json.loads(_f.read_text(encoding="utf-8"))

    def _pt(block, proto="deployment"):
        return block[proto]["delta"]["point"]

    def _ci(block, proto="deployment"):
        c = block[proto]["delta"]["ci95"]
        return f"{_pt(block, proto):+.4f}~[{c[0]:+.4f},\\,{c[1]:+.4f}]"

    _two = _xe["initial_score_2x2"]
    _put_new("StartTwinGap", _ci(_two["N_minus_W"]))
    _put_new("StartTwinGapSameStart", _ci(_two["N0_minus_W0"]))
    _put_new("StartWeightedGain", _ci(_two["W0_minus_W"]))
    _put_new("StartTwinLoss", _ci(_two["N0_minus_N"]))
    _put_new("StartTwinGapPoint", f"{_pt(_two['N_minus_W']):+.4f}")
    _put_new("StartSameStartPoint", f"{_pt(_two['N0_minus_W0']):+.4f}")
    for _t, _v in _xe.get("round_budget", {}).items():
        _put_new(f"RoundsT{_t}Gap", _ci(_v))
        _put_new(f"RoundsT{_t}Point", f"{_pt(_v):+.4f}")
        _put_new(f"RoundsT{_t}Budget", f"{int(round(60 * 0.05 * 2 * int(_t) / 60))}")
    _put_new("nRoundsBudgetT", ", ".join(sorted(_xe.get("round_budget", {}), key=int)))
    # the full-data point N - W0 (each arm at the best constant of its own loss): a difference of two arms already
    # printed, no bootstrap (deviation C41); and the test-split point of the retrained pair, which labels the two
    # full-data c = 2 references of C40(e) beside the released pair's \nScapSelTwinGapPoint
    _put_new("StartDeltaZeroPoint", f"{_two['N_minus_W']['deployment']['arms']['N_cal']['map7'] - _two['N0_minus_W0']['deployment']['arms']['W_cal']['map7']:+.4f}")
    _put_new("StartTwinGapTs", f"{_pt(_two['N_minus_W'], 'test_split'):+.3f}")
    # C41: the full-data W0 contrasts that PREREG_v2_capsel section 5 registers (uncapped and c = 2), and the
    # descriptive reading of W0 against the twin's what-if (slippage, realized share, inversion) beside W's
    # LightGBM: the blocks that set W0 against the released pair, so that the comparators \nSsatOne, \nSslip and
    # \nSmdsTwoslip beside these macros come from the same twin (the retrained-pair blocks stay in the file)
    _SCF = {"lgbm_uncapped_released_pair": "UncLgbm", "lgbm_c2_released_pair": "TwoLgbm", "xgb_uncapped": "UncXgb", "xgb_c2": "TwoXgb"}
    # Instacart (workstation A, C40(c) arms; instacart_start_control.json, the uncapped block on 2026-09-19 and the
    # c = 5 block when its file arrives): the same macros with the Ic tags
    _scf_sources = [(_xe, _SCF)]
    for _icf, _icmap in (("instacart_start_control.json", {"lgbm_uncapped": "UncIc", "lgbm_c5": "FiveIc"}),
                         ("instacart_start_control_c5.json", {"lgbm_c5": "FiveIc"})):
        if (RES / _icf).exists():
            _scf_sources.append((json.loads((RES / _icf).read_text(encoding="utf-8")), _icmap))
    for _xe_src, _map in _scf_sources:
      for _k, _tag in _map.items():
          _b = _xe_src.get("start_control_full", {}).get(_k)
          if not _b:
              continue
          _rows = "all" if "uncapped" in _k else "te70"  # the row set of the body's decomposition for that regime
          _d = _b["decomposition"][_rows]
          _put_new(f"StartWzeroDeltaZero{_tag}", _ci(_b["N_minus_W0"]))
          _put_new(f"StartWzeroDeltaZero{_tag}Point", f"{_pt(_b['N_minus_W0']):+.4f}")
          _put_new(f"StartWzeroDeltaZeroTs{_tag}", f"{_pt(_b['N_minus_W0'], 'test_split'):+.4f}")
          _put_new(f"StartTwinGap{_tag}Point", f"{_pt(_b['N_minus_W']):+.4f}")  # the default-start pair of the block
          _cal = _b["N_minus_W0"]["deployment"]["arms"]
          _put_new(f"StartWzeroCal{_tag}", f"{_cal['W_cal']['map7']:.3f}")
          _put_new(f"StartTwinCal{_tag}", f"{_cal['N_cal']['map7']:.3f}")
          _put_new(f"StartWzeroGain{_tag}", _ci(_b["W0_minus_W"]))
          _put_new(f"StartWzeroSatPct{_tag}", f"{100 * _b['saturation_frac_exact_1']['W0']:.1f}")
          _put_new(f"StartWzeroRaw{_tag}", f"{_d['W0_raw']:.3f}")
          _put_new(f"StartWzeroSlip{_tag}", f"{_d['slippage_W0']:+.3f}")
          _put_new(f"StartWzeroInv{_tag}", f"{_d['inversion_W0']:.3f}")
          _put_new(f"StartWzeroInvShare{_tag}", f"{100 * _d['twin_referenced_inversion_share_W0']:.0f}")
          if _b["realized_share"]["W0"]["ratio_median"] is not None:
              _put_new(f"StartWzeroRatio{_tag}", f"{_b['realized_share']['W0']['ratio_median']:.2f}")
          _arms = _b["N_minus_W0"]["deployment"]["arms"]
          if _arms["W_cal"]["rare_tercile_recall7"] is not None:
              _put_new(f"StartWzeroRareRecall{_tag}", f"{_arms['W_cal']['rare_tercile_recall7']:.2f}")
              _put_new(f"StartTwinRareRecall{_tag}", f"{_arms['N_cal']['rare_tercile_recall7']:.2f}")
    _var = _xe.get("initial_score_variants", {})
    _NAME = {"lgbm_c1": "StartLgbmCOne", "lgbm_c5": "StartLgbmCFive", "lgbm_sqrt_c2": "StartLgbmSqrt", "xgb_c2": "StartXgb"}
    for _k, _tag in _NAME.items():
        if _k in _var:
            _put_new(f"{_tag}Default", f"{_pt(_var[_k]['N_minus_W']):+.4f}")
            _put_new(f"{_tag}Shared", f"{_pt(_var[_k]['N0_minus_W0']):+.4f}")
    if _var:
        _shared = [_pt(_v["N0_minus_W0"]) for _v in _var.values()] + [_pt(_two["N0_minus_W0"])]
        _put_new("nStartSettings", len(_shared))
        _put_new("StartSharedMax", f"{max(abs(x) for x in _shared):.4f}")
        # the same three LightGBM comparisons under the secondary protocol, where the weighted arm leads instead
        _lgbm_ts = [_pt(_two["N0_minus_W0"], "test_split")] + [_pt(_var[k]["N0_minus_W0"], "test_split") for k in ("lgbm_c1", "lgbm_c5") if k in _var]
        _put_new("StartSharedTsMax", f"{min(_lgbm_ts):+.4f}")

# ---- The decision rule read on the public benchmarks (mulan_twin_decision.json, 2026-09-18): a re-aggregation of
# the dose-response file, descriptive and not registered (deviations C37); new macros only.
_f = RES / "mulan_twin_decision.json"
if _f.exists():
    _md = json.loads(_f.read_text(encoding="utf-8"))
    _put_new("nMulanTwinCells", _md["n_cells"])
    _put_new("nMulanTwinAhead", _md["n_twin_ahead"])
    _put_new("nMulanWeightedAhead", _md["n_weighted_ahead"])
    _put_new("nMulanTwinWithinEps", _md["n_within_eps"])
    _put_new("nMulanWeightedWinDatasets", _md["n_datasets_with_a_weighted_win"])
    _put_new("MulanTwinLeadMax", f"{_md['max_twin_lead']:+.3f}")
    _put_new("MulanWeightedLeadMax", f"{_md['max_weighted_lead']:+.3f}")

# ---- Three ways to ship the documented weight on the public benchmarks (2026-09-22): a re-aggregation of the
# dose-response file, descriptive and not registered; new macros only. The third way is the decision rule above.
_f = RES / "mulan_dose_response.json"
if _f.exists():
    _dr = json.loads(_f.read_text(encoding="utf-8"))
    _ways = {"Raw": [], "Inv": [], "Cal": []}
    for _x in _dr["datasets"].values():
        for _L in _dr["learners"]:
            _n, _w = _x["cells"].get(f"{_L}|w=1"), _x["cells"].get(f"{_L}|w=r")
            if _n is None or _w is None:
                continue
            _ways["Raw"].append(_n["map_raw"] - _w["map_raw"])
            _ways["Inv"].append(_n["map_raw"] - _w["map_elkan_inversion_known_w"])
            _ways["Cal"].append(_n["map_per_label_iso_prior"] - _w["map_per_label_iso_prior"])
    _eps = 0.005
    for _k, _v in _ways.items():
        _put_new(f"nMulanShip{_k}TwinAhead", sum(1 for _g in _v if _g > _eps))
        _put_new(f"nMulanShip{_k}Within", sum(1 for _g in _v if abs(_g) <= _eps))
        _put_new(f"nMulanShip{_k}WeightAhead", sum(1 for _g in _v if _g < -_eps))
        _put_new(f"MulanShip{_k}Mean", f"{sum(_v) / len(_v):+.3f}")
        _put_new(f"MulanShip{_k}Max", f"{max(_v):+.3f}")
    # the third way must be the comparison the paper already prints
    _md2 = json.loads((RES / "mulan_twin_decision.json").read_text(encoding="utf-8"))
    assert [sum(1 for _g in _ways["Cal"] if _g > _eps), sum(1 for _g in _ways["Cal"] if _g < -_eps), len(_ways["Cal"])] == [_md2["n_twin_ahead"], _md2["n_weighted_ahead"], _md2["n_cells"]]

# ---- PREREG_v2_capsel (2026-09-24): the replication at the validation-selected caps. Nothing is emitted until
# the analysis has run, so the paper builds unchanged before the freeze; every macro is new.
CAPSEL = {"santander_lgbm": "Slgbm", "santander_xgb": "Sxgb", "instacart": "Ic"}
for _setting, _tag in CAPSEL.items():
    _f = RES / f"{_setting}_capsel_draws.json"
    if not _f.exists():
        continue
    _r = json.loads(_f.read_text(encoding="utf-8"))
    _dep = _r["summary_A"]["deployment"]
    _ts = _r["summary_A"]["test_split"]
    _put_new(f"Capsel{_tag}Category", _dep["decision"]["category"].split(" ", 1)[0])
    _put_new(f"Capsel{_tag}CategoryWords", _dep["decision"]["category"])
    _put_new(f"Capsel{_tag}Draws", len(_dep["values"]))
    _put_new(f"Capsel{_tag}Median", f"{_dep['median']:+.4f}")
    _put_new(f"Capsel{_tag}Min", f"{_dep['min']:+.4f}")
    _put_new(f"Capsel{_tag}Max", f"{_dep['max']:+.4f}")
    _put_new(f"Capsel{_tag}NPos", _dep["n_positive"])
    _put_new(f"Capsel{_tag}NAboveEps", _dep["n_above_eps"])
    _put_new(f"Capsel{_tag}TsCategory", _ts["decision"]["category"].split(" ", 1)[0])
    _put_new(f"Capsel{_tag}TsMedian", f"{_ts['median']:+.4f}")
    _ref = _r.get("full_data_reference", {}).get("deployment", {}).get("delta")
    if _ref:
        _put_new(f"Capsel{_tag}Ref", f"{_ref['point']:+.4f}")
    # the bootstrap size of the replication itself (Fig. 3's caption quotes it; before the freeze the caption used the
    # row-bootstrap macro \nbootB, which happens to hold the same value)
    _bb = _r.get("_meta", {}).get("bootstrap", {}).get("B")
    if _bb:
        _put_new(f"Capsel{_tag}BootB", int(_bb))
        if _tag == "Slgbm":  # one shared macro for the caption, from the first setting
            _put_new("CapselBootB", int(_bb))
    _w0 = _r.get("summary_W0", {}).get("deployment", {})
    if _w0:
        _put_new(f"Capsel{_tag}WzeroMedian", f"{_w0['N_minus_W0']['median']:+.4f}")
        _put_new(f"Capsel{_tag}WzeroMin", f"{_w0['N_minus_W0']['min']:+.4f}")
        _put_new(f"Capsel{_tag}WzeroMax", f"{_w0['N_minus_W0']['max']:+.4f}")
        _put_new(f"Capsel{_tag}WzeroCategory", _w0["N_minus_W0"]["decision"]["category"].split(" ", 1)[0])
        _put_new(f"Capsel{_tag}StartMedian", f"{_w0['W0_minus_W']['median']:+.4f}")
    _sel = _r.get("experiment_B_and_own_cap", {})
    if _sel:
        _caps = [d.get("selected_cap_weighted") for d in _sel.values() if d.get("selected_cap_weighted") is not None]
        if _caps:
            _put_new(f"Capsel{_tag}SelectedCapsAgree", sum(1 for c in _caps if c == _r["fixed_cap_A"]))
            _put_new(f"Capsel{_tag}SelectedCapsN", len(_caps))

# ---- PREREG_v2_capsel, the outputs plan section 10 computes "with the same rules" and labels descriptive (hand
# wording section 4), and the two per-draw readings fixed before T_a (runbook 2c, 2d; deviation C42 (j), (k)).
# From the new result files only; every macro is new (2026-09-24). The registered categorize/summary functions are
# taken from code/capsel_draws.py unchanged, without importing that module (its imports need scikit-learn).
import ast as _ast

_capsel_ns: dict = {"np": np}
for _node in _ast.parse((ROOT / "code" / "capsel_draws.py").read_text(encoding="utf-8")).body:
    _keep = isinstance(_node, _ast.FunctionDef) and _node.name in ("categorize", "summary")
    _keep = _keep or (isinstance(_node, _ast.Assign) and [getattr(t, "id", None) for t in _node.targets] == ["EPS"])
    if _keep:
        exec(compile(_ast.Module(body=[_node], type_ignores=[]), "capsel_draws.py", "exec"), _capsel_ns)
_tie_spread = []
for _setting, _tag in CAPSEL.items():
    _f = RES / f"{_setting}_capsel_draws.json"
    if not _f.exists():
        continue
    _r = json.loads(_f.read_text(encoding="utf-8"))
    _dep = _r["summary_A"]["deployment"]
    _put_new(f"Capsel{_tag}NBelowEps", _dep["n_below_minus_eps"])
    _put_new(f"Capsel{_tag}SdDraws", f"{_dep['sd_draws']:.4f}")
    _put_new(f"Capsel{_tag}MeanSe", f"{_dep['mean_within_draw_se']:.4f}")
    for _d in _r["draws"]["deployment"].values():
        _tp = _d.get("delta_tie_permutations")
        if _tp:
            _tie_spread.append(max(_tp) - min(_tp))
    if "summary_A_eps_sensitivity" in _r:
        _put_new(f"Capsel{_tag}EpsSensCategory", _r["summary_A_eps_sensitivity"]["deployment"]["decision"]["category"].split(" ", 1)[0])
        _put_new(f"Capsel{_tag}EpsSens", f"{_r['summary_A_eps_sensitivity']['eps']:g}")
    _w0ts = _r.get("summary_W0", {}).get("test_split", {})
    if _w0ts:
        _put_new(f"Capsel{_tag}WzeroTsCategory", _w0ts["N_minus_W0"]["decision"]["category"].split(" ", 1)[0])
    _sel = _r.get("experiment_B_and_own_cap", {})
    _own = {int(s): d["own_cap_deployment"] for s, d in _sel.items() if "own_cap_deployment" in d}
    if _own:
        _tcaps = {d["selected_cap_twin"] for d in _sel.values() if "own_cap_deployment" in d}
        assert len(_tcaps) == 1, f"{_setting}: the twins chose different caps {_tcaps}; the sentence names one"
        _os = _capsel_ns["summary"](_own, "delta", _capsel_ns["EPS"])
        _put_new(f"Capsel{_tag}OwnTwinCap", f"{_tcaps.pop():g}")
        _put_new(f"Capsel{_tag}OwnCapCategory", _os["decision"]["category"].split(" ", 1)[0])
        _put_new(f"Capsel{_tag}OwnCapMin", f"{_os['min']:+.4f}")
        _put_new(f"Capsel{_tag}OwnCapMax", f"{_os['max']:+.4f}")
        _put_new(f"Capsel{_tag}OwnCapN", len(_own))
if _tie_spread:
    _put_new("CapselTieSpreadMax", f"{max(_tie_spread):.5f}")

_sec_agree = _sec_n = _sec_neg = 0
for _setting, _tag in CAPSEL.items():
    _f = RES / f"{_setting}_draw_secondary_metrics.json"
    if not _f.exists():
        continue
    for _proto in json.loads(_f.read_text(encoding="utf-8"))["protocols"].values():
        for _m in ("p7", "r7", "ndcg7", "rare_tercile_recall7"):
            _sec_agree += _proto[_m]["n_sign_agrees_with_map7"]
            _sec_n += _proto[_m]["n"]
            _sec_neg += _proto[_m]["n_negative"]
if _sec_n:
    _put_new("CapselSecAgree", _sec_agree)
    _put_new("CapselSecN", _sec_n)
    _put_new("CapselSecNeg", _sec_neg)

for _setting, _tag in CAPSEL.items():
    _f = RES / f"{_setting}_draw_slippage.json"
    if not _f.exists():
        continue
    _ds = json.loads(_f.read_text(encoding="utf-8"))
    _sc = f"{_ds['_meta']['selected_cap']:g}"
    _sl = _ds["over_draws_by_cap"][_sc]["slippage"]
    _put_new(f"DrawSlip{_tag}Min", f"{_sl['min']:+.4f}")
    _put_new(f"DrawSlip{_tag}Max", f"{_sl['max']:+.4f}")
    _put_new(f"DrawSlip{_tag}N", _sl["n"])
    _put_new(f"DrawSlip{_tag}NNeg", _sl["n_negative"])
    _put_new(f"DrawSlip{_tag}NPos", _sl["n_positive"])
    _caps_all = _ds["over_draws_by_cap"]
    _put_new(f"DrawSlip{_tag}CapsN", len(_caps_all))
    _put_new(f"DrawSlip{_tag}CapsAllNeg", sum(1 for v in _caps_all.values() if v["slippage"]["n_negative"] == v["slippage"]["n"]))
    _w0s = _caps_all[_sc].get("slippage_weighted_prior_start")
    if _w0s:
        _put_new(f"DrawSlip{_tag}WzeroMin", f"{_w0s['min']:+.4f}")
        _put_new(f"DrawSlip{_tag}WzeroMax", f"{_w0s['max']:+.4f}")
# the full-data Instacart slippage at its selected cap, at the precision of the per-draw range (the released macro
# rounds it to three decimals); the same two published values the descriptive script's self-test reproduces
_fi, _ft = RES / "instacart_capsweep.json", RES / "instacart_capsweep_twins.json"
if (RES / "instacart_draw_slippage.json").exists() and _fi.exists() and _ft.exists():
    _m5 = json.loads(_ft.read_text(encoding="utf-8"))["models"]["S_weighted_mds5"]["unweighted_twin"]["map_whatif_N_plus_lnw"]["map7_te"]
    _put_new("DrawSlipIcFullData", f"{_m5 - json.loads(_fi.read_text(encoding='utf-8'))['models']['S_weighted_mds5']['map_raw']['map7_te']:+.4f}")

# ---- R-POP (PREREG_v3_rpop, 2026-09-23/24): the popularity of the inverse's ranked lists. Santander c = 2 is the
# registered criterion (P1), Instacart c = 5 an out-of-domain probe (case A of the addendum). New macros only, and the
# body of Supp. Table S-R. The asserts guard the directions the sentences state in words.
_rp = {s: ROOT / "artifacts" / "results" / "regpop" / f"rpop_{s}.json" for s in ("santander_mds2", "instacart_mds5")}
ARMS_RPOP = ("W", "INV", "N", "W0")
if all(p.exists() for p in _rp.values()):
    _rs, _ri = (json.loads(p.read_text(encoding="utf-8")) for p in _rp.values())
    for _r in (_rs, _ri):
        _m = _r["metrics"]
        assert _r["verdict"]["cond1_ARP_INV_gt_N"] and _r["verdict"]["cond2_APLT_INV_lt_N"], "the sentences state both directions"
        assert _m["W0"]["ARP"] < min(_m[a]["ARP"] for a in ("W", "INV", "N")), "the supplement calls W0's lists the least popular"
    assert _rs["verdict"]["category"] == "P1" and _rs["metrics"]["INV"]["APLT"] == 0, "the body says the inverse lists no tail label"
    _put_new("RpopSCategory", _rs["verdict"]["category"])
    _put_new("RpopSArpGainPct", f"{100 * (_rs['metrics']['INV']['ARP'] / _rs['metrics']['N']['ARP'] - 1):.1f}")
    _put_new("RpopSApltNPct", f"{100 * _rs['metrics']['N']['APLT']:.2f}")
    _put_new("RpopIArpGainPct", f"{100 * (_ri['metrics']['INV']['ARP'] / _ri['metrics']['N']['ARP'] - 1):.0f}")
    _put_new("RpopIApltInvPct", f"{100 * _ri['metrics']['INV']['APLT']:.2f}")
    _put_new("RpopIApltNPct", f"{100 * _ri['metrics']['N']['APLT']:.1f}")
    _put_new("RpopINLabels", len(_ri["metrics"]["N"]["exposure_counts"]))
    _put_new("RpopIInvExposed", sum(1 for x in _ri["metrics"]["INV"]["exposure_counts"] if x > 0))
    _rows = []
    for _r, _head in ((_rs, r"Santander, LightGBM, $c=\nScapSelected$ (registered criterion; category \nRpopSCategory)"),
                      (_ri, r"Instacart, LightGBM, $c=\nIScapSelected$ (out-of-domain probe: Theorem~1(c) guarantees nothing here)")):
        _m = _r["metrics"]
        if _rows:
            _rows.append(r"\midrule")
        _rows.append(r"\multicolumn{5}{@{}l}{\emph{" + _head + r"}} \\")
        _rows.append("ARP (\\%) & " + " & ".join(f"{100 * _m[a]['ARP']:.3f}" for a in ARMS_RPOP) + r" \\")
        _rows.append("APLT (\\%) & " + " & ".join(f"{100 * _m[a]['APLT']:.3f}" for a in ARMS_RPOP) + r" \\")
        _rows.append("Gini of exposure (exploratory) & " + " & ".join(f"{_m[a]['Gini']:.3f}" for a in ARMS_RPOP) + r" \\")
        _nl = len(_m["N"]["exposure_counts"])
        _rows.append(f"labels in some top 7 (of {_nl:,}) & ".replace(",", "{,}") + " & ".join(f"{sum(1 for x in _m[a]['exposure_counts'] if x > 0):,}".replace(",", "{,}") for a in ARMS_RPOP) + r" \\")
    write(FIG / "tab_rpop_body.tex", "\n".join(_rows) + "\n")

# ---- PREREG_v2_capsel, the five draws read arm by arm (2026-09-24): descriptive. For each arm, the range over the
# draws of its calibrated MAP@7 and rare-tercile recall@7 under the deployment protocol (the registered primary), and
# the range over the draws of the twin's lead in rare-tercile recall@7 (twin minus arm, computed per draw). Twin N and
# the default-start weighted arm W from draws.deployment.<draw>.arms.{N_cal, W_cal}; the weighted-prior arm W0 from
# W0.deployment.<draw>.N_minus_W0.arms.W_cal, only where the plan registers it (Santander LightGBM). New macros only.
for _setting, _tag in CAPSEL.items():
    _f = RES / f"{_setting}_capsel_draws.json"
    if not _f.exists():
        continue
    _r = json.loads(_f.read_text(encoding="utf-8"))
    _dd = _r["draws"]["deployment"]
    _w0d = _r.get("W0", {}).get("deployment", {})
    _arms = {"Twin": [], "Weighted": [], "Wzero": []}
    for _s in sorted(_dd, key=int):
        _a = _dd[_s]["arms"]
        _arms["Twin"].append(_a["N_cal"])
        _arms["Weighted"].append(_a["W_cal"])
        if _w0d:
            _b = _w0d[_s]["N_minus_W0"]["arms"]
            assert _b["N_cal"] == _a["N_cal"], f"{_setting} draw {_s}: the twin differs between the W and W0 blocks"
            assert _w0d[_s]["W0_minus_W"]["arms"]["W_cal"] == _a["W_cal"], f"{_setting} draw {_s}: W differs between blocks"
            _arms["Wzero"].append(_b["W_cal"])
    if not _arms["Wzero"]:
        del _arms["Wzero"]
    for _arm, _v in _arms.items():
        assert len(_v) == len(_dd) and all(_m["rare_tercile_recall7"] is not None for _m in _v), f"{_setting} {_arm}"
        _put_new(f"Capsel{_tag}Cal{_arm}Min", f"{min(_m['map7'] for _m in _v):.4f}")
        _put_new(f"Capsel{_tag}Cal{_arm}Max", f"{max(_m['map7'] for _m in _v):.4f}")
        _put_new(f"Capsel{_tag}Rare{_arm}Min", f"{min(_m['rare_tercile_recall7'] for _m in _v):.3f}")
        _put_new(f"Capsel{_tag}Rare{_arm}Max", f"{max(_m['rare_tercile_recall7'] for _m in _v):.3f}")
    for _arm, _suffix in (("Weighted", ""), ("Wzero", "Wzero")):
        if _arm in _arms:
            _gap = [_n["rare_tercile_recall7"] - _m["rare_tercile_recall7"] for _n, _m in zip(_arms["Twin"], _arms[_arm], strict=True)]
            _put_new(f"Capsel{_tag}RareGap{_suffix}Min", f"{min(_gap):+.3f}")
            _put_new(f"Capsel{_tag}RareGap{_suffix}Max", f"{max(_gap):+.3f}")

# ---------------------------------------------------------------- Table 3, row (2), Santander, deployment protocol (B9)
# The main text's Table 3 prints deployment-protocol values since revision B9 (deviation C124); its row (2) needs the Santander
# inverse (the weighted arm's logits minus ln w_j) under that protocol, as \ndepISelkan gives it for Instacart (emit_deploy_generic).
# Appended here so that no earlier line of numbers.tex moves.
try:
    put("depSelkan", f3(load("santander_deploy.json")["weighted"]["elkan_inversion_known_w"]))
except (FileNotFoundError, KeyError) as e:  # result not (yet) available in the expected schema
    print("skipped section:", _why(e))

# ---------------------------------------------------------------- emit macros
macros = ["% AUTO-GENERATED by make_tables.py -- do not edit"]
assert all(k.isalpha() for k in NUM), (
    f"non-letter macro names: {sorted(k for k in NUM if not k.isalpha())}"
)
for k, v in NUM.items():
    macros.append(f"\\newcommand{{\\n{k}}}{{{v}}}")
write(FIG / "numbers.tex", "\n".join(macros) + "\n")
write(FIG / "numbers.json", json.dumps(NUM, indent=1, ensure_ascii=False) + "\n")
print(f"wrote {len(NUM)} macros and tables to {FIG}")
