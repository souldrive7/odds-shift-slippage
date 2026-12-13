"""XGB-default of prereg/PREREG_v1.md section 2 (descriptive, report only): the Santander XGBoost pair retrained
with the library defaults reg_lambda = 1, min_child_weight = 1 (the released pair uses 0 and 1e-3).

Quantities (test-split protocol, evaluation rows with at least one positive):
  MAP@7 raw, analytic inversion (known w), per-label isotonic (prior fallback), pooled isotonic, for S and N;
  sigma = share of weighted cells at exactly 1.0 (float32), sigma_N for the unweighted arm;
  R_inv = (inversion - S raw) / (N raw - S raw); odds-shift share = (N raw - N whatif) / (N raw - S raw);
  rho = median over labels of the median over test rows of (m^w - m^0) / ln w_j (stored float32 margins);
  b_j (label-free prevalence-matching offset) with the number of labels at the search bound; max margin;
  within-label AUC.

Interpretation, first match: E N raw - S raw < 0.05; A sigma <= max(1e-4, sigma_N) and R_inv >= 0.5;
B sigma <= max(1e-4, sigma_N) and R_inv < 0.5; C max(1e-4, sigma_N) < sigma < 1e-2; D sigma >= 1e-2. "Borderline" when
the interval of sigma (normal approximation over test rows) or of R_inv (row bootstrap, B = 2000, seed 42) straddles
the threshold that decided the match.

Usage:
  python code/xgb_default.py [--arrays-dir <outputs_matched_pair_xgb_default>] [--out-dir <dir>]
  python code/xgb_default.py --smoke-on-released --arrays-dir <outputs_matched_pair_xgb> --out-dir <scratch>   # code check
Writes <out-dir>/santander_xgb_default_summary.json
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from datasets import get_dataset, sha256  # noqa: E402
from run_experiment import OUT_DIR, K, _log, _row_ap, atomic_write_json, cal_split, elkan_inversion, logit, per_label_iso_multi, pooled_iso, prior_match_shift, sigmoid, within_label_auc  # noqa: E402

CANON = HERE.parent / "artifacts" / "results" / "canonical"
B_BOOT, SEED, BOUND = 2000, 42, 40.0


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arrays-dir", type=Path, default=None)
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    ap.add_argument("--smoke-on-released", action="store_true", help="code check on the released reg_lambda=0 arrays; skips the defaults assertion")
    args = ap.parse_args()
    t0 = time.time()
    ds = get_dataset("santander_xgb_default", args.arrays_dir)
    S, N = ds.S.config, ds.N.config
    params = {c: {k: ds.meta(c).get(k) for k in ("reg_lambda", "min_child_weight", "xgboost_version", "n_trees", "learning_rate", "max_leaves", "grow_policy")} for c in (S, N)}
    if not args.smoke_on_released:
        for c in (S, N):
            if params[c]["reg_lambda"] != 1.0 or params[c]["min_child_weight"] != 1.0:
                raise SystemExit(f"{c}: run_meta has reg_lambda={params[c]['reg_lambda']}, min_child_weight={params[c]['min_child_weight']}; expected the library defaults 1 and 1")
    prereg = subprocess.run(["git", "-C", str(HERE.parent), "log", "-1", "--format=%H", "--", "prereg/"], capture_output=True, text=True).stdout.strip()

    y = ds.y("te")
    va, te = cal_split(len(y))
    pi = ds.pi_train
    w = ds.spw(S)
    ln_w = np.log(w)
    yt = y[te]
    keep = yt.sum(1) > 0
    qS, qN = ds.scores(S), ds.scores(N)
    rows: dict[str, np.ndarray] = {
        "S_raw": _row_ap(yt, qS[te]),
        "N_raw": _row_ap(yt, qN[te]),
        "S_inversion": _row_ap(yt, elkan_inversion(qS, w)[te]),
        "S_per_label_iso_prior": _row_ap(yt, per_label_iso_multi(qS, y, va, pi, ("prior",))[0]["prior"][te]),
        "S_pooled_iso": _row_ap(yt, pooled_iso(qS, y, va)[te]),
        "N_per_label_iso_prior": _row_ap(yt, per_label_iso_multi(qN, y, va, pi, ("prior",))[0]["prior"][te]),
        "N_whatif": _row_ap(yt, sigmoid(logit(qN) + ln_w)[te]),
    }
    maps = {k: float(v.mean()) for k, v in rows.items()}
    loss = maps["N_raw"] - maps["S_raw"]
    r_inv = (maps["S_inversion"] - maps["S_raw"]) / loss if loss != 0 else None
    odds_share = (maps["N_raw"] - maps["N_whatif"]) / loss if loss != 0 else None

    sat_rows = (qS >= 1.0).mean(1)
    sigma_S, sigma_N = float(sat_rows.mean()), float((qN >= 1.0).mean())
    sigma_se = float(sat_rows.std(ddof=1) / np.sqrt(len(sat_rows)))
    b = prior_match_shift(qS, pi)[1]
    auc = {"S": within_label_auc(qS, y), "N": within_label_auc(qN, y)}
    del qS, qN

    mS, mN = ds.margins(S, "te"), ds.margins(N, "te")
    rho_labels = [float(np.median((mS[:, j] - mN[:, j]) / ln_w[j])) for j in range(mS.shape[1]) if ln_w[j] > 0]
    max_margin = float(mS.max())
    del mS, mN

    rng = np.random.default_rng(SEED)
    n = int(keep.sum())
    d_inv = rows["S_inversion"] - rows["S_raw"]
    d_loss = rows["N_raw"] - rows["S_raw"]
    r_boot = np.empty(B_BOOT)
    for i in range(B_BOOT):
        idx = rng.integers(0, n, size=n)
        den = d_loss[idx].mean()
        r_boot[i] = d_inv[idx].mean() / den if den != 0 else np.nan
    r_ci = [float(np.nanpercentile(r_boot, 2.5)), float(np.nanpercentile(r_boot, 97.5))]
    s_ci = [sigma_S - 1.959963984540054 * sigma_se, sigma_S + 1.959963984540054 * sigma_se]

    thr = max(1e-4, sigma_N)
    if loss < 0.05:
        case, straddle = "E", False
    elif sigma_S <= thr and r_inv >= 0.5:
        case, straddle = "A", (s_ci[0] <= thr <= s_ci[1]) or (r_ci[0] <= 0.5 <= r_ci[1])
    elif sigma_S <= thr:
        case, straddle = "B", (s_ci[0] <= thr <= s_ci[1]) or (r_ci[0] <= 0.5 <= r_ci[1])
    elif sigma_S < 1e-2:
        case, straddle = "C", (s_ci[0] <= thr <= s_ci[1]) or (s_ci[0] <= 1e-2 <= s_ci[1])
    else:
        case, straddle = "D", s_ci[0] <= 1e-2 <= s_ci[1]
    reading = {
        "E": "nothing to decompose",
        "A": "the XGBoost slippage is specific to the released settings",
        "B": "removing ties does not realize the promised shift",
        "C": "partial, no causal reading",
        "D": "robust to library defaults",
    }[case]

    released = {}
    try:
        lad = json.loads((CANON / "santander_xgb_ladder.json").read_text(encoding="utf-8"))
        cs = json.loads((CANON / "santander_xgb_capsweep.json").read_text(encoding="utf-8"))
        released = {
            "S_raw": lad["S_xgb_spw"]["raw"]["map7_te"], "N_raw": lad["N_xgb_unweighted"]["raw"]["map7_te"],
            "S_per_label_iso_prior": lad["S_xgb_spw"]["per_label_iso_prior"]["map7_te"],
            "S_inversion": cs["models"]["S_xgb_spw"]["map_elkan_inversion_known_w"]["map7_te"],
            "sigma_S": cs["models"]["S_xgb_spw"]["saturation"]["frac_exact_1"],
        }
    except (FileNotFoundError, KeyError):
        pass

    res = {
        "params": params,
        "map7_te": maps,
        "loss_te": loss,
        "sigma": {"S": sigma_S, "N": sigma_N, "S_ci95_normal": s_ci},
        "R_inv": {"point": r_inv, "ci95_row_bootstrap": r_ci},
        "odds_shift_share": odds_share,
        "rho": {"median_over_labels": float(np.median(rho_labels)), "quartiles": [float(np.percentile(rho_labels, 25)), float(np.percentile(rho_labels, 75))]},
        "b_prior": {"median": float(np.median(b)), "n_at_search_bound": int((np.abs(b) >= BOUND - 1e-6).sum())},
        "max_margin_S": max_margin,
        "within_label_auc": auc,
        "interpretation": {"case": case, "reading": reading, "borderline": bool(straddle), "threshold_sigma": thr},
        "released_reg_lambda_0": released,
        "n_evaluation_rows_with_positives": n,
        "_meta": {"generated_at": datetime.now(UTC).isoformat(), "dataset": ds.key, "k": K, "elapsed_sec": round(time.time() - t0, 1),
                  "prereg_dir_commit": prereg, "smoke_on_released": bool(args.smoke_on_released),
                  "inputs": {f"{ds.key}/{c}/{f}": sha256(ds.config_dir(c) / f) for c in (S, N) for f in ("predictions.npz", "margins.npz")}},
    }
    atomic_write_json(args.out_dir / "santander_xgb_default_summary.json", res)
    _log(f"wrote {args.out_dir / 'santander_xgb_default_summary.json'}: case {case} ({reading}), borderline {straddle}")


if __name__ == "__main__":
    main()
