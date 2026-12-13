"""G1a of prereg/PREREG_v1.md section 3: does a row-dependent calibrator fitted on calibration rows recover order that
separable maps cannot? (Santander, and the Instacart variant whose row context is a rank-32 randomized PCA of the row's clipped logits.)

Per label j, an L2 logistic regression (the stacker) on
  (a) the own-label isotonic score logit, cross-fitted on the calibration rows (5 folds; the other rows take the logit
      of the mean of the five fold probabilities),
  (b) the own-cell flag 1[p = 1.0],
  (c) the row maximum clipped logit, (d) the row share of saturated cells,
  (e) the 24 clipped logits of the row;
sepLR uses (a) and (b) only. Logits are clipped to +-17.3287 nat (the float32 rounding threshold), features are
standardized with calibration-row moments, and C in {0.01, 0.1, 1, 10} is chosen per model family by the 5-fold
out-of-fold log-loss summed over labels with >= 20 calibration positives (ties to the smaller C). Labels without
calibration positives use the training prior; labels with 1-19 positives, or whose final fit reaches 1000 lbfgs
iterations, use the per-label isotonic score (prior fallback).

Arms on the evaluation rows (70% of the test-split protocol): S raw, S+iso, S+stacker, S+sepLR, N+iso, N+stacker.
Primary (F1): C4 = MAP@7(S+stacker) - MAP@7(S+sepLR), direction > 0, customer-cluster bootstrap (B = 2000, seed 42),
margin delta = 0.005; Holm over F1 = {C4, G3a} with the G3a p-value read from santander_tail_utility.json.
Tie-rule sensitivity of the primary contrast (registered in section 1, added 2026-09-16 as deviation C19):
C4 is re-scored under five permutations of the label order. _row_ap breaks ties by column index, so permuting
the columns permutes the tie rule; the separable comparator keeps the cells stored at 1.0 tied, which is what
makes the check non-vacuous here. Same mechanism and the same five seeds as tail_utility.py uses for G3a.
Secondary (F2, interpreted only when C4 is supported or equivalent): C1 = S+stacker - S+iso, C2 = N+stacker - S+stacker,
C3 = N+stacker - N+iso. Descriptive: the AUC over tied cells (p = 1.0) of S+iso and S+stacker, with the number of
tied positive-negative pairs, and the share of saturated within-row cell pairs whose stacker order differs from the
column-index order.

Usage:
  python code/nonseparable_repair.py --arrays-dir <outputs_matched_pair> --customer-ids <customer_ids_te.npz> [--out-dir <dir>] [--n-jobs 8]
  python code/nonseparable_repair.py --dataset instacart --arrays-dir <outputs_matched_pair> --labels-bundle <labels_topN.npz> [--n-jobs 8]
Writes <out-dir>/<dataset>_nonseparable_repair.json
"""

from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import time
import warnings
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

UTC = timezone.utc  # datetime.UTC needs 3.11; CI also runs 3.10
from pathlib import Path

import numpy as np
from sklearn.exceptions import ConvergenceWarning
from sklearn.isotonic import IsotonicRegression
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from datasets import get_dataset, sha256  # noqa: E402
from run_experiment import OUT_DIR, K, _log, _row_ap, atomic_write_json, cal_split, per_label_iso_multi  # noqa: E402

CANON = HERE.parent / "artifacts" / "results" / "canonical"
CLIP = math.log1p(-(2.0**-25)) - math.log(2.0**-25)
CS = (0.01, 0.1, 1.0, 10.0)
FOLDS, SEED, MIN_POS, MAX_ITER, ROW_CAP = 5, 42, 20, 1000, 1_000_000
B_BOOT, ALPHA = 2000, 0.05
DELTA_BY_DATASET = {"santander": 0.005, "instacart": 0.0015}  # PREREG_v1 section 3 and its margin table
PCA_RANK = 32          # Instacart row context: rank-32 randomized PCA of the clipped logits
C_SEL_LABELS = 400     # Instacart: C is chosen over 400 labels with at least MIN_POS calibration positives


def clipped_logit(p: np.ndarray) -> np.ndarray:
    p = np.clip(p.astype(np.float64), 1e-300, 1.0)
    with np.errstate(divide="ignore"):
        z = np.log(p) - np.log1p(-np.minimum(p, 1 - 1e-16))
    z[p >= 1.0] = CLIP
    return np.clip(z, -CLIP, CLIP)


def crossfit_iso_feature(q: np.ndarray, y: np.ndarray, cal: np.ndarray, folds: np.ndarray, pi: np.ndarray, n_jobs: int) -> np.ndarray:
    n, L = q.shape
    is_cal = np.zeros(n, dtype=bool)
    is_cal[cal] = True
    other = np.flatnonzero(~is_cal)
    feat = np.empty((n, L))

    def one(j: int) -> None:
        acc = np.zeros(len(other))
        for f in range(FOLDS):
            tr, ho = cal[folds != f], cal[folds == f]
            yj = y[tr, j].astype(np.float64)
            if 0 < yj.sum() < len(yj):
                m = IsotonicRegression(out_of_bounds="clip", y_min=1e-9, y_max=1 - 1e-9).fit(q[tr, j].astype(np.float64), yj)
                p_ho, p_other = m.predict(q[ho, j].astype(np.float64)), m.predict(q[other, j].astype(np.float64))
            else:
                p_ho, p_other = np.full(len(ho), pi[j]), np.full(len(other), pi[j])
            feat[ho, j] = clipped_logit(p_ho)
            acc += p_other
        feat[other, j] = clipped_logit(acc / FOLDS)

    with ThreadPoolExecutor(n_jobs) as ex:
        list(ex.map(one, range(L)))
    return feat


def design(iso: np.ndarray, q: np.ndarray, j: int, rows: np.ndarray, stacker: bool, ctx: np.ndarray, rowmax: np.ndarray, satshare: np.ndarray) -> np.ndarray:
    cols = [iso[rows, j], (q[rows, j] >= 1.0).astype(np.float64)]
    if stacker:
        cols += [rowmax[rows], satshare[rows]]
        return np.column_stack(cols + [ctx[rows]])
    return np.column_stack(cols)


def fit_family(name: str, q: np.ndarray, y: np.ndarray, cal: np.ndarray, ev: np.ndarray, folds: np.ndarray, pi: np.ndarray, iso: np.ndarray, iso_full: np.ndarray, stacker: bool, n_jobs: int, pca_rank: int | None = None, c_sel_labels: int | None = None) -> tuple[np.ndarray, dict]:
    """Scores on the evaluation rows (n_ev, L) and a fit report for one model family.

    ``pca_rank`` replaces the raw row context by that many randomized-PCA components fitted on the
    calibration rows (Instacart); ``c_sel_labels`` samples that many eligible labels for the C search."""
    L = q.shape[1]
    Z = clipped_logit(q)
    rowmax, satshare = Z.max(1), (q >= 1.0).mean(1)
    ctx = Z
    pca_report = None
    if pca_rank is not None:
        pca = PCA(n_components=pca_rank, svd_solver="randomized", random_state=SEED).fit(Z[cal])
        ctx = pca.transform(Z).astype(np.float64)
        pca_report = {"rank": int(pca_rank), "explained_variance_ratio_sum": float(pca.explained_variance_ratio_.sum())}
        _log(f"[{name}] PCA rank {pca_rank}: {pca_report['explained_variance_ratio_sum']:.3f} of the variance")
    pos = y[cal].sum(0)
    eligible = [j for j in range(L) if pos[j] >= MIN_POS]
    sel = eligible
    if c_sel_labels is not None and len(eligible) > c_sel_labels:
        sel = sorted(np.random.default_rng(SEED).choice(eligible, c_sel_labels, replace=False).tolist())
    Xcal_by_label = {}

    def standardized(j: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        Xc = design(iso, q, j, cal, stacker, ctx, rowmax, satshare)
        mu, sd = Xc.mean(0), Xc.std(0)
        sd[sd == 0] = 1.0
        return (Xc - mu) / sd, mu, sd

    def oof_loss(args: tuple[int, float]) -> float:
        j, C = args
        Xc, _, _ = Xcal_by_label[j]
        yc = y[cal, j].astype(np.int8)
        loss = 0.0
        for f in range(FOLDS):
            tr, ho = folds != f, folds == f
            if yc[tr].sum() == 0:
                p = np.full(ho.sum(), pi[j])
            else:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore", ConvergenceWarning)
                    m = LogisticRegression(C=C, max_iter=MAX_ITER).fit(Xc[tr], yc[tr])
                p = m.predict_proba(Xc[ho])[:, 1]
            p = np.clip(p, 1e-12, 1 - 1e-12)
            loss -= float((yc[ho] * np.log(p) + (1 - yc[ho]) * np.log(1 - p)).sum())
        return loss

    for j in sel:
        Xcal_by_label[j] = standardized(j)
    with ThreadPoolExecutor(n_jobs) as ex:
        losses = list(ex.map(oof_loss, [(j, C) for C in CS for j in sel]))
    per_c = {C: float(sum(losses[i * len(sel) : (i + 1) * len(sel)])) for i, C in enumerate(CS)}
    best = min(per_c.values())
    c_star = next(C for C in CS if per_c[C] == best)
    _log(f"[{name}] C* = {c_star} (OOF log-loss {per_c})")

    out = np.empty((len(ev), L))
    fallback = {"prior": [], "isotonic_few_positives": [], "isotonic_not_converged": []}

    def final(j: int) -> None:
        if pos[j] == 0:
            out[:, j] = pi[j]
            fallback["prior"].append(j)
            return
        if pos[j] < MIN_POS:
            out[:, j] = iso_full[ev, j]
            fallback["isotonic_few_positives"].append(j)
            return
        Xc, mu, sd = Xcal_by_label[j] if j in Xcal_by_label else standardized(j)  # C came from the sample; every eligible label is fitted
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", ConvergenceWarning)
            m = LogisticRegression(C=c_star, max_iter=MAX_ITER).fit(Xc, y[cal, j].astype(np.int8))
        if int(np.max(m.n_iter_)) >= MAX_ITER:
            out[:, j] = iso_full[ev, j]
            fallback["isotonic_not_converged"].append(j)
            return
        Xe = (design(iso, q, j, ev, stacker, ctx, rowmax, satshare) - mu) / sd
        out[:, j] = m.predict_proba(Xe)[:, 1]

    with ThreadPoolExecutor(n_jobs) as ex:
        list(ex.map(final, range(L)))
    rep = {"C_star": c_star, "oof_logloss_by_C": {str(k): v for k, v in per_c.items()}, "labels_in_C_selection": len(sel),
           "labels_eligible": len(eligible), "fallbacks": {k: sorted(v) for k, v in fallback.items()}}
    if pca_report is not None:
        rep["row_context_pca"] = pca_report
    return out, rep


def cluster_boot(diffs: dict[str, np.ndarray], clusters: np.ndarray, rng: np.random.Generator) -> dict[str, np.ndarray]:
    present, c = np.unique(clusters, return_inverse=True)
    nc = len(present)
    cnt = np.bincount(c, minlength=nc).astype(np.float64)
    sums = {k: np.bincount(c, weights=v, minlength=nc) for k, v in diffs.items()}
    out = {k: np.empty(B_BOOT) for k in diffs}
    for b in range(B_BOOT):
        w = np.bincount(rng.integers(0, nc, size=nc), minlength=nc).astype(np.float64)
        tot = float((w * cnt).sum())
        for k in diffs:
            out[k][b] = float((w * sums[k]).sum()) / tot
    return out


def tied_auc(score: np.ndarray, q: np.ndarray, y: np.ndarray) -> dict:
    """AUC over the cells stored at exactly 1.0, per label, pooled by pair counts."""
    num = den = 0.0
    for j in range(q.shape[1]):
        t = q[:, j] >= 1.0
        yt, st = y[t, j], score[t, j]
        n1, n0 = int(yt.sum()), int(len(yt) - yt.sum())
        if n1 == 0 or n0 == 0:
            continue
        order = np.argsort(st, kind="mergesort")
        ranks = np.empty(len(st))
        s_sorted = st[order]
        _, first, counts = np.unique(s_sorted, return_index=True, return_counts=True)
        avg = first + (counts - 1) / 2.0 + 1.0
        ranks[order] = np.repeat(avg, counts)
        num += ranks[yt == 1].sum() - n1 * (n1 + 1) / 2.0
        den += n1 * n0
    return {"auc": float(num / den) if den > 0 else None, "tied_positive_negative_pairs": int(den)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dataset", choices=tuple(DELTA_BY_DATASET), default="santander")
    ap.add_argument("--arrays-dir", type=Path, required=True)
    ap.add_argument("--labels-bundle", type=Path, default=None, help="Instacart: labels_topN.npz")
    ap.add_argument("--customer-ids", type=Path, default=None)
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    ap.add_argument("--n-jobs", type=int, default=8)
    ap.add_argument("--allow-uncommitted", action="store_true", help="synthetic smoke tests only")
    args = ap.parse_args()
    t0 = time.time()
    root = HERE.parent
    dirty = subprocess.run(["git", "-C", str(root), "status", "--porcelain", "--", "prereg/", "code/nonseparable_repair.py"], capture_output=True, text=True).stdout.strip()
    if dirty and not args.allow_uncommitted:
        raise SystemExit(f"prereg/ or code/nonseparable_repair.py has uncommitted changes; commit them before a governed run:\n{dirty}")
    prereg = subprocess.run(["git", "-C", str(root), "log", "-1", "--format=%H", "--", "prereg/PREREG_v1.md"], capture_output=True, text=True).stdout.strip()
    prereg_dir = subprocess.run(["git", "-C", str(root), "log", "-1", "--format=%H", "--", "prereg/"], capture_output=True, text=True).stdout.strip()

    delta = DELTA_BY_DATASET[args.dataset]
    pca_rank = PCA_RANK if args.dataset == "instacart" else None
    c_sel = C_SEL_LABELS if args.dataset == "instacart" else None
    ds = get_dataset(args.dataset, args.arrays_dir)
    if args.labels_bundle is not None:
        ds.labels_bundle = args.labels_bundle
    y = ds.y("te")
    cal, ev = cal_split(len(y))
    if len(cal) > ROW_CAP:
        cal = np.sort(np.random.default_rng(SEED).choice(cal, ROW_CAP, replace=False))
    folds = np.random.default_rng(SEED).permutation(len(cal)) % FOLDS
    pi = ds.pi_train
    yev = y[ev]
    keep = yev.sum(1) > 0

    arms: dict[str, np.ndarray] = {}
    reports: dict[str, dict] = {}
    tied: dict[str, dict] = {}
    reorder = {}
    for tag, cfg in (("S", ds.S.config), ("N", ds.N.config)):
        _log(f"[{tag}] features")
        q = ds.scores(cfg)
        iso_full = per_label_iso_multi(q, y, cal, pi, ("prior",))[0]["prior"]
        iso_cf = crossfit_iso_feature(q, y, cal, folds, pi, args.n_jobs)
        arms[f"{tag}_iso"] = iso_full[ev]
        if tag == "S":
            arms["S_raw"] = q[ev]
            arms["S_sepLR"], reports["S_sepLR"] = fit_family("S_sepLR", q, y, cal, ev, folds, pi, iso_cf, iso_full, False, args.n_jobs, None, c_sel)
        arms[f"{tag}_stacker"], reports[f"{tag}_stacker"] = fit_family(f"{tag}_stacker", q, y, cal, ev, folds, pi, iso_cf, iso_full, True, args.n_jobs, pca_rank, c_sel)
        if tag == "S":
            qe = q[ev]
            tied = {"S_iso": tied_auc(arms["S_iso"], qe, yev), "S_stacker": tied_auc(arms["S_stacker"], qe, yev)}
            sat = qe >= 1.0
            pairs = reordered = 0
            L = qe.shape[1]
            for a in range(L):
                for b in range(a + 1, L):
                    both = sat[:, a] & sat[:, b]
                    k = int(both.sum())
                    if k:
                        pairs += k
                        reordered += int((arms["S_stacker"][both, b] > arms["S_stacker"][both, a]).sum())
            reorder = {"saturated_within_row_pairs": pairs, "share_reordered_by_stacker": reordered / pairs if pairs else None}
            del qe, sat
        del q, iso_full, iso_cf

    rows_ap = {k: _row_ap(yev, v) for k, v in arms.items()}
    maps = {k: float(v.mean()) for k, v in rows_ap.items()}
    contrasts = {
        "C4_S_stacker_minus_S_sepLR": rows_ap["S_stacker"] - rows_ap["S_sepLR"],
        "C1_S_stacker_minus_S_iso": rows_ap["S_stacker"] - rows_ap["S_iso"],
        "C2_N_stacker_minus_S_stacker": rows_ap["N_stacker"] - rows_ap["S_stacker"],
        "C3_N_stacker_minus_N_iso": rows_ap["N_stacker"] - rows_ap["N_iso"],
    }
    tie_perm = []
    for _sd in range(5):
        _order = np.random.default_rng(_sd).permutation(yev.shape[1])
        _yp = yev[:, _order]
        _a = _row_ap(_yp, arms["S_stacker"][:, _order])
        _b = _row_ap(_yp, arms["S_sepLR"][:, _order])
        # S_raw is carried as a control: it is the arm with the most cells stored at 1.0, so if the permutation
        # moves any score at all it moves this one. A run where S_raw is flat too would mean the check is inert.
        _c = _row_ap(_yp, arms["S_raw"][:, _order])
        tie_perm.append({"seed": _sd, "C4": float((_a - _b).mean()),
                         "S_sepLR_map7": float(_b.mean()), "S_raw_map7": float(_c.mean())})
        del _yp, _a, _b, _c
    clusters, resampling = None, "row bootstrap (no customer ids: exploratory)"
    if args.dataset == "instacart":
        resampling = "user bootstrap (one test row per user)"
    elif args.customer_ids is not None and args.customer_ids.exists():
        with np.load(args.customer_ids) as z:
            clusters = z["te_ncodpers"][ev][keep]
        resampling = "customer-cluster bootstrap"
    rng = np.random.default_rng(SEED)
    if clusters is None:
        clusters = np.arange(int(keep.sum()))
    bt = cluster_boot(contrasts, clusters, rng)

    def summary(k: str) -> dict:
        v, d = contrasts[k], bt[k]
        se = float(d.std(ddof=1))
        return {
            "point": float(v.mean()), "se": se,
            "ci95": [float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))],
            "ci90": [float(np.percentile(d, 5)), float(np.percentile(d, 95))],
            "p_H0_le_delta": float((d <= delta).mean()), "p_H0_ge_minus_delta": float((d >= -delta).mean()),
            "power_2delta": float(0.5 * (1 + math.erf(((2 * delta / se) - 1.6448536269514722) / math.sqrt(2)))) if se > 0 else 1.0,
        }

    stats = {k: summary(k) for k in contrasts}
    p_c4 = stats["C4_S_stacker_minus_S_sepLR"]["p_H0_le_delta"]
    p_g3a = None
    if args.dataset == "santander":  # F1 = {G1a C4, G3a} is the Santander pair; other datasets are the F2 secondary
        try:
            p_g3a = json.loads((CANON / "santander_tail_utility.json").read_text(encoding="utf-8"))["primary"]["dPSP7"]["p_H0_le_delta"]
        except (FileNotFoundError, KeyError):
            pass
    holm = {}
    if p_g3a is not None:
        ordered = sorted([("G1a_C4", p_c4), ("G3a", p_g3a)], key=lambda t: t[1])
        rejected, stop = {}, False
        for i, (name, p) in enumerate(ordered):
            thr = ALPHA / (len(ordered) - i)
            ok = (not stop) and p < thr
            rejected[name] = {"p": p, "threshold": thr, "rejected": ok}
            stop = stop or not ok
        holm = rejected
    c4 = stats["C4_S_stacker_minus_S_sepLR"]
    c4_supported = bool(holm.get("G1a_C4", {}).get("rejected", p_c4 < ALPHA))
    c4_equivalent = c4["ci90"][0] > -delta and c4["ci90"][1] < delta
    outcome = "supported" if c4_supported else ("equivalent" if c4_equivalent else "inconclusive")
    f2_open = outcome in ("supported", "equivalent")
    c2 = stats["C2_N_stacker_minus_S_stacker"]
    sentences = {
        "supported": "a row-dependent stacker adds [delta] [CI] MAP@7 over a separable model fitted the same way: part of the slippage is order stored across labels that only a non-separable map reaches.",
        "equivalent": f"no pre-registered row-dependent stacker improves on a matched separable model by more than {delta} MAP@7.",
        "inconclusive": "the pre-registered comparison of a row-dependent stacker with a matched separable model is inconclusive.",
    }
    res = {
        "map7_te": maps,
        "contrasts": stats,
        "fits": reports,
        "descriptive": {"tied_cell_auc": tied, "within_row_reordering": reorder},
        "tie_rule_sensitivity": {"contrast": "C4_S_stacker_minus_S_sepLR", "permutations": tie_perm},
        "decision": {
            "C4_outcome": outcome, "holm_F1": holm, "sentence": sentences[outcome],
            "F2_interpreted": f2_open,
            "C2_supported_N_ahead": bool(f2_open and c2["p_H0_le_delta"] < ALPHA),
            "resampling": resampling,
        },
        "_meta": {"generated_at": datetime.now(UTC).isoformat(), "dataset": ds.key, "k": K, "elapsed_sec": round(time.time() - t0, 1),
                  "prereg_commit": prereg, "prereg_dir_commit": prereg_dir, "uncommitted_changes_at_run": bool(dirty),
                  "calibration_rows": int(len(cal)), "evaluation_rows_with_positives": int(keep.sum()), "C_grid": list(CS), "folds": FOLDS, "seed": SEED, "B": B_BOOT, "delta": delta,
                  "row_context": ("rank-%d randomized PCA of the clipped logits" % PCA_RANK) if pca_rank else "the clipped logits of the row",
                  "inputs": {**{f"{ds.key}/{c}/predictions.npz": sha256(ds.npz(c)) for c in (ds.S.config, ds.N.config)}, **({f"customer_ids/{args.customer_ids.name}": sha256(args.customer_ids)} if args.customer_ids is not None and args.customer_ids.exists() else {})}},
    }
    name = f"{args.dataset}_nonseparable_repair.json"
    atomic_write_json(args.out_dir / name, res)
    _log(f"wrote {args.out_dir / name}: C4 {outcome} (point {c4['point']:+.4f}), elapsed {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
