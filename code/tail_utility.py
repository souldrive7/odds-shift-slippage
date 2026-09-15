"""G3a of prereg/PREREG_v1.md: does the per-label training weight buy tail utility that inference-time reranking of
the unweighted model does not?

W is the weighted model after per-label isotonic regression with the prior fallback (S+iso). The frontier reranks the
calibrated unweighted model (N+iso): s(alpha) = logit(p) + alpha * ln w_j, alpha in {0, 0.1, ..., 1.0} (1.25 and 1.5
reported as a policy extension, never selected), plus p / pi_j and p * w_j. N raw is a sensitivity arm.

PSP@7 is the normalized propensity-scored precision of Jain et al. (2016): propensity
pi_j = 1 / (1 + C (N_j + B)^(-A)), A = 0.55, B = 1.5, C = (ln N - 1)(B + 1)^A with N_j the training positives and N the
training rows; each row's PSP@7 is divided by the best PSP@7 achievable in that row.

alpha* is chosen on the calibration rows (the 30% of the test-split protocol): the largest PSP@7 subject to
P@7(alpha) >= P@7(W) - 0.001, ties to the smaller alpha. On the evaluation rows the primary contrast is
(dP@7, dPSP@7) = N+iso reranked at alpha* - W, with a paired bootstrap (B = 2000, seed 42; Santander: customer
clusters from --customer-ids, otherwise rows and the result is flagged exploratory; Instacart: rows = users).

Decisions (PREREG_v1 section 4 with the clarifications recorded in prereg/deviations.md before the run):
  H_dom    dP@7 non-inferior (5th percentile > -0.001) and dPSP@7 supported above +delta (bootstrap p < 0.05; the Holm
           step over F1 is applied once G1a exists)
  H_trade  dP@7 equivalent (90% interval inside +-0.001) and dPSP@7 supported below -delta
  W_both   dP@7 upper 95% bound < -0.001 and dPSP@7 supported below -delta
  otherwise indeterminate
delta: 0.005 (Santander), 0.0015 (Instacart), the MAP@7 margins of PREREG_v1 section 1, applied to PSP@7.

Usage:
  python code/tail_utility.py --dataset santander --arrays-dir <outputs_matched_pair> --customer-ids <customer_ids_te.npz> [--out-dir <dir>]
Writes <out-dir>/<dataset>_tail_utility.json
"""

from __future__ import annotations

import argparse
import math
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from datasets import get_dataset, sha256  # noqa: E402
from run_experiment import OUT_DIR, K, _log, atomic_write_json, cal_split, logit, per_label_iso_multi  # noqa: E402

A_PROP, B_PROP = 0.55, 1.5
ALPHAS = [round(0.1 * i, 1) for i in range(11)]
ALPHAS_EXT = [1.25, 1.5]
DELTA = {"santander": 0.005, "instacart": 0.0015}
DELTA_P = 0.001
B_BOOT, SEED = 2000, 42


def propensity(n_pos: np.ndarray, n: int) -> np.ndarray:
    c = (math.log(n) - 1.0) * (B_PROP + 1.0) ** A_PROP
    return 1.0 / (1.0 + c * np.power(n_pos.astype(np.float64) + B_PROP, -A_PROP))


def row_prec_psp(y: np.ndarray, s: np.ndarray, inv_prop: np.ndarray, rows: np.ndarray, k: int = K) -> tuple[np.ndarray, np.ndarray]:
    """P@k and normalized PSP@k for the given rows (all of which have at least one positive)."""
    yr = y[rows]
    idx = np.argsort(-s[rows], axis=1, kind="stable")[:, :k]
    hit = np.take_along_axis(yr, idx, 1).astype(np.float64)
    prec = hit.sum(1) / k
    psp = (inv_prop[idx] * hit).sum(1)
    gains = yr.astype(np.float32) * inv_prop.astype(np.float32)
    ideal = -np.sort(-gains, axis=1)[:, :k].sum(1, dtype=np.float64)
    return prec, psp / ideal


def descriptive(y: np.ndarray, s: np.ndarray, rows: np.ndarray, tail: np.ndarray, w_prop_inv: np.ndarray, k: int = K) -> dict:
    yr = y[rows]
    idx = np.argsort(-s[rows], axis=1, kind="stable")[:, :k]
    hit = np.take_along_axis(yr, idx, 1)
    L = y.shape[1]
    exposure = np.bincount(idx.ravel(), minlength=L).astype(np.float64)
    ex = np.sort(exposure)
    gini = float((2 * np.arange(1, L + 1) - L - 1).dot(ex) / (L * ex.sum())) if ex.sum() > 0 else 0.0
    tail_pos = yr[:, tail].sum()
    tail_hit = np.isin(idx, tail) & (hit > 0)
    pspw_num = (w_prop_inv[idx] * hit).sum(1)
    pspw_den = -np.sort(-(yr * w_prop_inv), axis=1)[:, :k].sum(1)
    ok = pspw_den > 0
    return {
        "coverage_at_7": float((exposure > 0).mean()),
        "exposure_gini": gini,
        "tail_recall_at_7": float(tail_hit.sum() / tail_pos) if tail_pos > 0 else None,
        "psp_w_at_7": float((pspw_num[ok] / pspw_den[ok]).mean()) if ok.any() else None,
    }


def boot_means(values: dict[str, np.ndarray], clusters: np.ndarray | None, rng: np.random.Generator) -> dict[str, np.ndarray]:
    """Bootstrap distribution of the mean of each per-row vector; clusters resampled with replacement if given."""
    n = len(next(iter(values.values())))
    out = {k: np.empty(B_BOOT) for k in values}
    if clusters is None:
        for b in range(B_BOOT):
            i = rng.integers(0, n, size=n)
            for k, v in values.items():
                out[k][b] = v[i].mean()
        return out
    present, c = np.unique(clusters, return_inverse=True)
    nc = len(present)
    cnt = np.bincount(c, minlength=nc).astype(np.float64)
    sums = {k: np.bincount(c, weights=v, minlength=nc) for k, v in values.items()}
    for b in range(B_BOOT):
        w = np.bincount(rng.integers(0, nc, size=nc), minlength=nc).astype(np.float64)
        tot = float((w * cnt).sum())
        for k in values:
            out[k][b] = float((w * sums[k]).sum()) / tot
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dataset", required=True, choices=("santander", "instacart"))
    ap.add_argument("--arrays-dir", type=Path, required=True)
    ap.add_argument("--labels-bundle", type=Path, default=None)
    ap.add_argument("--customer-ids", type=Path, default=None, help="Santander: te_ncodpers from code/santander_train/customer_ids.py")
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    ap.add_argument("--allow-uncommitted", action="store_true", help="synthetic smoke tests only: run although prereg/ or this script has uncommitted changes")
    args = ap.parse_args()
    t0 = time.time()
    ds = get_dataset(args.dataset, args.arrays_dir)
    if args.labels_bundle is not None:
        ds.labels_bundle = args.labels_bundle
    prereg = subprocess.run(["git", "-C", str(HERE.parent), "log", "-1", "--format=%H", "--", "prereg/PREREG_v1.md"], capture_output=True, text=True).stdout.strip()
    prereg_dir = subprocess.run(["git", "-C", str(HERE.parent), "log", "-1", "--format=%H", "--", "prereg/"], capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "-C", str(HERE.parent), "status", "--porcelain", "--", "prereg/", "code/tail_utility.py"], capture_output=True, text=True).stdout.strip()
    if dirty and not args.allow_uncommitted:
        raise SystemExit(f"prereg/ or code/tail_utility.py has uncommitted changes; commit them before a governed run:\n{dirty}")
    y = ds.y("te")
    va, te = cal_split(len(y))
    pi_train = ds.pi_train
    w = ds.spw(ds.S.config)
    ln_w = np.log(w)
    n_pos_train = ds.n_pos
    inv_prop = 1.0 / propensity(n_pos_train, ds.n_train)
    delta = DELTA[args.dataset]

    _log("calibrating S and N (per-label isotonic, prior fallback)")
    qS = ds.scores(ds.S.config)
    W = per_label_iso_multi(qS, y, va, pi_train, ("prior",))[0]["prior"]
    del qS
    qN = ds.scores(ds.N.config)
    Niso = per_label_iso_multi(qN, y, va, pi_train, ("prior",))[0]["prior"]
    base = {"N_iso": logit(Niso), "N_raw": logit(qN)}
    del qN

    va_rows = va[y[va].sum(1) > 0]
    te_rows = te[y[te].sum(1) > 0]
    pW_va, sW_va = row_prec_psp(y, W, inv_prop, va_rows)
    frontier: dict = {}
    for bname, bs in base.items():
        frontier[bname] = {}
        for a in ALPHAS + ALPHAS_EXT:
            s = bs + a * ln_w
            p_va, ps_va = row_prec_psp(y, s, inv_prop, va_rows)
            p_te, ps_te = row_prec_psp(y, s, inv_prop, te_rows)
            frontier[bname][f"{a:g}"] = {"cal_prec7": float(p_va.mean()), "cal_psp7": float(ps_va.mean()), "eval_prec7": float(p_te.mean()), "eval_psp7": float(ps_te.mean()), "extension": a in ALPHAS_EXT}
    for vname, s in (("N_iso_over_propensity", Niso * inv_prop), ("N_iso_times_w", Niso * w)):
        p_te, ps_te = row_prec_psp(y, s, inv_prop, te_rows)
        frontier[vname] = {"eval_prec7": float(p_te.mean()), "eval_psp7": float(ps_te.mean())}

    feasible = [a for a in ALPHAS if frontier["N_iso"][f"{a:g}"]["cal_prec7"] >= pW_va.mean() - DELTA_P]
    res: dict = {"W_cal": {"prec7": float(pW_va.mean()), "psp7": float(sW_va.mean())}, "frontier": frontier}
    if not feasible:
        res["alpha_star"] = None
        res["decision"] = {"outcome": "indeterminate", "reason": "no alpha satisfies the P@7 constraint on the calibration rows"}
    else:
        best = max(frontier["N_iso"][f"{a:g}"]["cal_psp7"] for a in feasible)
        a_star = next(a for a in feasible if frontier["N_iso"][f"{a:g}"]["cal_psp7"] == best)
        res["alpha_star"] = a_star
        R = base["N_iso"] + a_star * ln_w
        pW, sW = row_prec_psp(y, W, inv_prop, te_rows)
        pR, sR = row_prec_psp(y, R, inv_prop, te_rows)
        clusters, exploratory = None, False
        if args.dataset == "santander":
            if args.customer_ids is not None and args.customer_ids.exists():
                with np.load(args.customer_ids) as z:
                    clusters = z["te_ncodpers"][te_rows]
            else:
                exploratory = True
        rng = np.random.default_rng(SEED)
        bt = boot_means({"dP": pR - pW, "dPSP": sR - sW}, clusters, rng)
        dP, dPSP = float((pR - pW).mean()), float((sR - sW).mean())
        se_P, se_PSP = float(bt["dP"].std(ddof=1)), float(bt["dPSP"].std(ddof=1))
        p_psp_up = float((bt["dPSP"] <= delta).mean())
        p_psp_down = float((bt["dPSP"] >= -delta).mean())
        p5, p95 = float(np.percentile(bt["dP"], 5)), float(np.percentile(bt["dP"], 95))
        noninf = p5 > -DELTA_P
        equiv_P = (p5 > -DELTA_P) and (p95 < DELTA_P)
        w_better_P = float(np.percentile(bt["dP"], 95)) < -DELTA_P
        if noninf and p_psp_up < 0.05:
            outcome = "H_dom"
        elif equiv_P and p_psp_down < 0.05:
            outcome = "H_trade"
        elif w_better_P and p_psp_down < 0.05:
            outcome = "W_both"
        else:
            outcome = "indeterminate"
        z = 1.6448536269514722

        def power(se: float, eff: float) -> float:
            return float(0.5 * (1 + math.erf(((eff / se) - z) / math.sqrt(2)))) if se > 0 else 1.0

        perm = []
        for sd in range(5):
            order = np.random.default_rng(sd).permutation(y.shape[1])
            yp, Wp, Rp, ip = y[:, order], W[:, order], R[:, order], inv_prop[order]
            a1, b1 = row_prec_psp(yp, Wp, ip, te_rows)
            a2, b2 = row_prec_psp(yp, Rp, ip, te_rows)
            perm.append({"seed": sd, "dP": float((a2 - a1).mean()), "dPSP": float((b2 - b1).mean())})
            del yp, Wp, Rp
        tail_n = 8 if args.dataset == "santander" else y.shape[1] // 3
        tail = np.argsort(n_pos_train, kind="stable")[:tail_n]
        wprop = np.where(n_pos_train >= 10, w, 0.0)
        res["primary"] = {
            "delta_psp": delta, "delta_prec": DELTA_P, "n_evaluation_rows": int(len(te_rows)),
            "resampling": "customer-cluster bootstrap" if clusters is not None else "row bootstrap" + (" (Santander without customer ids: exploratory)" if exploratory else " (rows = users)"),
            "dP7": {"point": dP, "se": se_P, "p5": p5, "p95": p95, "ci95": [float(np.percentile(bt["dP"], 2.5)), float(np.percentile(bt["dP"], 97.5))], "non_inferior": noninf, "equivalent": equiv_P, "power_2delta": power(se_P, 2 * DELTA_P)},
            "dPSP7": {"point": dPSP, "se": se_PSP, "ci95": [float(np.percentile(bt["dPSP"], 2.5)), float(np.percentile(bt["dPSP"], 97.5))], "p_H0_le_delta": p_psp_up, "p_H0_ge_minus_delta": p_psp_down, "power_2delta": power(se_PSP, 2 * delta)},
            "tie_rule_sensitivity": perm,
        }
        res["decision"] = {"outcome": outcome, "exploratory": exploratory, "holm": "raw p-values; the Holm step over F1 = {G1a C4, G3a} is applied when both exist"}
        res["descriptive"] = {
            "tail_definition": f"{tail_n} labels with the fewest training positives",
            "W": descriptive(y, W, te_rows, tail, wprop),
            "N_iso_rerank_alpha_star": descriptive(y, R, te_rows, tail, wprop),
            "N_iso": descriptive(y, base["N_iso"], te_rows, tail, wprop),
        }
    inputs = {f"{ds.key}/{c}/predictions.npz": sha256(ds.npz(c)) for c in (ds.S.config, ds.N.config)}
    if args.customer_ids is not None and args.customer_ids.exists():
        inputs[f"customer_ids/{args.customer_ids.name}"] = sha256(args.customer_ids)
    res["_meta"] = {"generated_at": datetime.now(UTC).isoformat(), "dataset": ds.key, "k": K, "elapsed_sec": round(time.time() - t0, 1), "prereg_commit": prereg, "prereg_dir_commit": prereg_dir, "uncommitted_changes_at_run": bool(dirty), "inputs": inputs,
                    "propensity": {"A": A_PROP, "B": B_PROP}, "alphas": ALPHAS, "alphas_extension": ALPHAS_EXT, "B": B_BOOT, "seed": SEED}
    atomic_write_json(args.out_dir / f"{ds.key}_tail_utility.json", res)
    _log(f"wrote {args.out_dir / (ds.key + '_tail_utility.json')}: alpha* {res.get('alpha_star')}, outcome {res['decision']['outcome']}")


if __name__ == "__main__":
    main()
