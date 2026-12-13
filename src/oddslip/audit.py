"""The paper's three-step audit of a per-label class weight, as one call and one command.

    audit(p_twin, w, ...) -> dict

Three tiers, each reported only when its inputs are given, in the order of what they cost:

  tier 0, no extra training   the share of the weighted arm's scores stored at exactly 1.0 (ties that no per-label
                              monotone map can order); the labels without calibration positives (a fallback, not
                              the calibrator, decides their rank); the step budget T * eta * c against ln w_j; and
                              the pre-screen of Theorem 1(b): from start offset a_j (0 at the default start, ln w_j
                              at the weighted prior) label j's promise is deliverable only if ln w_j - a_j <= 2 T eta c,
                              so the set I = {j : ln w_j - a_j > 2 T eta c} is known before any training.
  tier 1, one unweighted fit  the shifted-twin prediction (the twin's logits plus ln w_j), the promised shift and
                              the class-weight slippage of the trained weighted arm; with both arms' scores, the
                              score-level reading of Definition 1: per label the realized share r_j (median over
                              rows of (f_W - f_N) / ln w_j on the cells not stored at 1.0), the censored share, and
                              the start term ln w_j - a_j beside the median slippage.
  tier 2, the matched twin    both arms calibrated separately, per label, with the prior fallback, on the same
                              calibration rows; the twin's score minus the weighted arm's on the utility fixed in
                              advance (MAP@K here). Whether that difference matters is the user's margin, which
                              this function reports against and does not choose.

Nothing here decides anything: the audit returns numbers and the conditions under which they were computed.
``audit_card`` collects the items of the audit card (Supp. S8) the arrays determine, with the ones the caller states
(learner, weight rule, which twins, utilities, margins, draws) passed through as given.

Command line (the layout the trainers of this repository write: predictions.npz with p_te, p_va, Y_te, Y_va and
run_meta.json with per_label[].n_pos and scale_pos_weight, n_train, n_trees, learning_rate, max_delta_step):

    python -m oddslip.audit <twin dir> <weighted dir> [--k 7] [--margin 0.005] [--start default|weighted_prior]
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from .core import calibrate_per_label, dead_labels, map_at_k, predict_rank_loss


def audit(
    p_twin: np.ndarray,
    w: np.ndarray,
    y: np.ndarray | None = None,
    p_weighted: np.ndarray | None = None,
    p_cal_twin: np.ndarray | None = None,
    p_cal_weighted: np.ndarray | None = None,
    y_cal: np.ndarray | None = None,
    prior: np.ndarray | None = None,
    k: int = 7,
    n_trees: int | None = None,
    learning_rate: float | None = None,
    cap: float | None = None,
    margin: float | None = None,
    start: str | None = None,
    card: dict | None = None,
) -> dict:
    """start: "default" (a_j = 0) or "weighted_prior" (a_j = ln w_j), the weighted arm's start relative to the twin's;
    card: the audit-card items the arrays cannot tell (e.g. learner, weight_rule, start_flag, twins, utilities,
    margins, draws), returned under audit_card as given."""
    w = np.asarray(w, dtype=np.float64)
    ln_w = np.log(w)
    if start not in (None, "default", "weighted_prior"):
        raise ValueError(f"start must be 'default' or 'weighted_prior', got {start!r}")
    a = None if start is None else (np.zeros_like(ln_w) if start == "default" else ln_w.copy())
    out: dict = {"k": int(k), "n_labels": int(len(w)), "ln_w_max": float(ln_w.max()), "ln_w_median": float(np.median(ln_w))}

    tier0: dict = {}
    if p_weighted is not None:
        tier0["share_of_weighted_scores_at_exactly_one"] = float((np.asarray(p_weighted) == 1.0).mean())
    if y_cal is not None:
        dead = dead_labels(y_cal)
        tier0["labels_without_calibration_positives"] = int(len(dead))
    if n_trees is not None and learning_rate is not None:
        capped = cap is not None and cap > 0
        budget = float(n_trees * learning_rate * cap) if capped else float("inf")
        tier0["step_budget_T_eta_c"] = budget if capped else None
        tier0["labels_with_ln_w_beyond_the_budget"] = int((ln_w > budget).sum()) if capped else 0
        tier0["note"] = "under a shared start a cap bounds the realized shift by the budget; without a cap the bound says nothing" if capped else "no cap: the step budget does not bind, read the share of scores at exactly one"
        if a is not None:
            two = 2.0 * budget if capped else float("inf")
            beyond = np.flatnonzero(ln_w - a > two) if capped else np.array([], dtype=int)
            tier0["pre_screen"] = {
                "start": start, "two_T_eta_c": two if capped else None,
                "labels_whose_promise_exceeds_the_budget": [int(j) for j in beyond],
                "n_labels_in_I": int(len(beyond)),
                "T_eta_c_that_empties_I_from_the_default_start": float(ln_w.max() / 2.0),
                "reading": "Theorem 1(b): from start offset a_j the realized shift lies within 2 T eta c of a_j, so a label in I "
                "cannot reach ln w_j whatever the trees do; I is empty from the weighted prior; it says nothing about utility",
            }
    out["tier0_no_training"] = tier0

    if y is not None:
        r = predict_rank_loss(p_twin, w, y, k, p_weighted)
        t1 = {"map_twin_raw": r["map_unweighted"], "map_shifted_twin": r["map_whatif"], "promised_shift": r["predicted_loss"]}
        if p_weighted is not None:
            t1.update({"map_weighted_raw": r["map_weighted"], "slippage": r["slippage_loss"], "raw_gap_twin_minus_weighted": r["actual_loss"]})
        if p_weighted is not None:
            pw, pn = np.asarray(p_weighted, dtype=np.float64), np.asarray(p_twin, dtype=np.float64)
            cens = pw >= 1.0
            with np.errstate(divide="ignore", invalid="ignore"):
                fw, fn = np.log(pw) - np.log1p(-pw), np.log(pn) - np.log1p(-pn)
                ratio = np.where(cens, np.nan, (fw - fn) / ln_w)
                slip = np.where(cens, np.nan, fn + ln_w - fw)
            share = np.array([np.nanmedian(ratio[:, j]) if (~cens[:, j]).any() else np.nan for j in range(len(w))])
            med_slip = np.array([np.nanmedian(slip[:, j]) if (~cens[:, j]).any() else np.nan for j in range(len(w))])
            sc: dict = {
                "realized_share_by_label": [None if np.isnan(v) else float(v) for v in share],
                "realized_share_median_over_labels": None if np.isnan(share).all() else float(np.nanmedian(share)),
                "censored_share": float(cens.mean()),
                "censored_share_by_label": [float(v) for v in cens.mean(0)],
                "median_slippage_by_label": [None if np.isnan(v) else float(v) for v in med_slip],
            }
            if a is not None:
                sc["start_term_by_label"] = [float(v) for v in ln_w - a]
                sc["reading"] = "Definition 1: slippage = start term - training residual; the residual is the start term minus the slippage"
            t1["score_level"] = sc
        out["tier1_one_unweighted_fit"] = t1

    if y is not None and p_weighted is not None and p_cal_twin is not None and p_cal_weighted is not None and y_cal is not None and prior is not None:
        c_n, _ = calibrate_per_label(p_cal_twin, y_cal, p_twin, prior, fallback="prior")
        c_w, _ = calibrate_per_label(p_cal_weighted, y_cal, p_weighted, prior, fallback="prior")
        m_n, m_w = map_at_k(y, c_n, k), map_at_k(y, c_w, k)
        t2 = {"map_twin_calibrated": m_n, "map_weighted_calibrated": m_w, "twin_minus_weighted": m_n - m_w,
              "protocol": "each arm calibrated separately per label (isotonic, prior fallback) on the same calibration rows"}
        if margin is not None:
            d = m_n - m_w
            t2["margin"] = float(margin)
            t2["against_the_margin"] = "twin ahead by more than the margin" if d > margin else ("weighted arm ahead by more than the margin" if d < -margin else "inside the margin")
        out["tier2_matched_twin"] = t2
    t0, t1 = out.get("tier0_no_training", {}), out.get("tier1_one_unweighted_fit", {})
    ps, sc = t0.get("pre_screen"), t1.get("score_level", {})
    out["audit_card"] = {
        "1_weight_range_ln_w": [float(ln_w.min()), float(ln_w.max())],
        "2_start": start, "2_start_offset": None if a is None else ("0" if start == "default" else "ln w_j"),
        "3_step_budget_T_eta_c": t0.get("step_budget_T_eta_c"), "3_pre_screen_I": None if ps is None else ps["labels_whose_promise_exceeds_the_budget"],
        "4_censored_share_weighted_arm": sc.get("censored_share", t0.get("share_of_weighted_scores_at_exactly_one")),
        "7_calibrated_twin_minus_weighted": out.get("tier2_matched_twin", {}).get("twin_minus_weighted"),
        "8_realized_share_median_over_labels": sc.get("realized_share_median_over_labels"),
        "stated_by_the_caller": dict(card or {}),
        "note": "items 5-7 (twins trained and how, utilities, margins, draws, categories, verdict) come from the audit design, "
        "not from one pair of arrays; a single pair gives one full-data difference, not a verdict",
    }
    return out


def _load(d: Path) -> tuple[dict, dict]:
    with np.load(d / "predictions.npz") as z:
        arrays = {k: z[k] for k in ("p_te", "p_va", "Y_te", "Y_va")}
    return arrays, json.loads((d / "run_meta.json").read_text(encoding="utf-8"))


def main() -> None:
    ap = argparse.ArgumentParser(description="Audit a per-label class weight against its unweighted twin.")
    ap.add_argument("twin", type=Path)
    ap.add_argument("weighted", type=Path)
    ap.add_argument("--k", type=int, default=7)
    ap.add_argument("--margin", type=float, default=None)
    ap.add_argument("--start", choices=("default", "weighted_prior"), default=None, help="the weighted arm's start (pre-screen and start term)")
    args = ap.parse_args()
    n, mn = _load(args.twin)
    s, ms = _load(args.weighted)
    assert np.array_equal(n["Y_te"], s["Y_te"]) and np.array_equal(n["Y_va"], s["Y_va"]), "the two arms disagree on the labels"
    pl = ms["per_label"]
    key = "scale_pos_weight" if "scale_pos_weight" in pl[0] else "pos_weight"
    w = np.array([d[key] for d in pl], dtype=np.float64)
    prior = np.array([d["n_pos"] for d in mn["per_label"]], dtype=np.float64) / float(mn["n_train"])
    res = audit(n["p_te"].astype(np.float64), w, n["Y_te"], s["p_te"].astype(np.float64), n["p_va"].astype(np.float64), s["p_va"].astype(np.float64), n["Y_va"], prior,
                k=args.k, n_trees=ms.get("n_trees"), learning_rate=ms.get("learning_rate"), cap=ms.get("max_delta_step"), margin=args.margin, start=args.start)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
