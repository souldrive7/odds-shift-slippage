#!/usr/bin/env python3
"""PREREG_v2_capsel analysis: the validation-selected-cap comparison of a weighted booster and its same-cap
unweighted twin over five 90% training-row draws (prereg/PREREG_v2_capsel.md, sections 5-12).

For one setting (santander_lgbm, santander_xgb, instacart) it reads the draw arrays written by the trainers'
``*_capsel*`` configs and reports, per draw and protocol (deployment = primary, test_split = secondary):
calibrated MAP@7 of both arms (per-label isotonic regression, prior fallback), Delta = twin - weighted with a
paired cluster bootstrap (customers on Santander, users on Instacart), secondary metrics, the tie-rule
sensitivity, the 2x2 calibration interaction, Experiment B / own-cap selections and the W0 contrasts where their
arms exist, and the registered decision category (R1-R5) with its rule trace.

Guards: before the analysis freeze T_a (2026-09-24T03:00Z) only --reference-only runs are allowed (the
full-data pairs, whose test-split gaps are known); every invocation is appended to
artifacts/results/capsel_invocations.log.

  python code/capsel_draws.py --setting santander_lgbm --draw-arrays <dir> --prior-meta <unweighted/run_meta.json>
      --customer-ids <customer_ids_te.npz> --ref-weighted <dir/weighted_mds2> --ref-twin <dir/unweighted_mds2>
      [--run2-arrays <dir>] [--reference-only] --out artifacts/results/canonical/santander_lgbm_capsel_draws.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone

UTC = timezone.utc  # datetime.UTC needs 3.11; CI also runs 3.10
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from nonseparable_repair import cluster_boot  # noqa: E402
from run_experiment import atomic_write_json, cal_split, map_at_k, per_label_iso_multi  # noqa: E402
from run_provenance import provenance  # noqa: E402

ROOT = HERE.parent
K = 7
EPS = 0.005
EPS_INSTACART_SENSITIVITY = 0.0015
T_A = datetime(2026, 9, 24, 3, 0, 0, tzinfo=UTC)
CUTOFF = datetime(2026, 9, 24, 14, 59, 59, tzinfo=UTC)
CAPS = (0.3, 0.7, 1.0, 2.0, 5.0)
FIXED_CAP = {"santander_lgbm": 2.0, "santander_xgb": 2.0, "instacart": 5.0}
DRAWS = (0, 1, 2, 3, 4)
LOG = ROOT / "artifacts" / "results" / "capsel_invocations.log"


def _log(msg: str) -> None:
    print(f"[{datetime.now(UTC).strftime('%H:%M:%S')}] {msg}", flush=True)


def load(d: Path) -> dict:
    z = np.load(d / "predictions.npz")
    out = {k: z[k] for k in ("p_te", "p_va", "Y_te", "Y_va")}
    out["content_sha256"] = hashlib.sha256(out["p_te"].tobytes() + out["p_va"].tobytes()).hexdigest()
    return out


# ---- metrics on rows with at least one positive (Kaggle MAP@K definition) -------------------------------------


def row_metrics(y: np.ndarray, s: np.ndarray, rare: np.ndarray) -> dict[str, np.ndarray]:
    keep = y.sum(1) > 0
    y, s = y[keep], s[keep]
    idx = np.argsort(-s, axis=1, kind="stable")[:, :K]
    rel = np.take_along_axis(y, idx, 1).astype(np.float64)
    npos = y.sum(1).astype(np.float64)
    prec = np.cumsum(rel, 1) / np.arange(1, K + 1)
    disc = 1.0 / np.log2(np.arange(2, K + 2))
    idcg = np.cumsum(disc)[np.minimum(npos, K).astype(int) - 1]
    rare_hit = (rel * rare[idx]).sum(1)
    return {
        "ap": (prec * rel).sum(1) / np.minimum(npos, K),
        "p": rel.sum(1) / K,
        "r": rel.sum(1) / npos,
        "ndcg": (rel * disc).sum(1) / idcg,
        "rare_hit": rare_hit,
        "rare_pos": (y * rare[None, :]).sum(1).astype(np.float64),
    }


def summarize(m: dict[str, np.ndarray]) -> dict:
    rp = float(m["rare_pos"].sum())
    return {"map7": float(m["ap"].mean()), "p7": float(m["p"].mean()), "r7": float(m["r"].mean()), "ndcg7": float(m["ndcg"].mean()), "rare_tercile_recall7": (float(m["rare_hit"].sum()) / rp) if rp > 0 else None}


def calibrate(q_fit: np.ndarray, y_fit: np.ndarray, q_ev: np.ndarray, prior: np.ndarray) -> tuple[np.ndarray, int]:
    q = np.vstack([q_fit, q_ev])
    y = np.vstack([y_fit, np.zeros((len(q_ev), y_fit.shape[1]), dtype=y_fit.dtype)])
    cal, n_dead, _ = per_label_iso_multi(q, y, np.arange(len(q_fit)), prior, ("prior",))
    return cal["prior"][len(q_fit) :], int(n_dead)


def protocol_views(arm: dict, protocol: str) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """(q_fit, y_fit, q_ev, y_ev, ev_rows_in_test) for a protocol."""
    if protocol == "deployment":
        return arm["p_va"], arm["Y_va"], arm["p_te"], arm["Y_te"], np.arange(len(arm["Y_te"]))
    cal, ev = cal_split(len(arm["Y_te"]))
    return arm["p_te"][cal], arm["Y_te"][cal], arm["p_te"][ev], arm["Y_te"][ev], ev


def compare(w: dict, n: dict, prior: np.ndarray, protocol: str, clusters_te: np.ndarray, rare: np.ndarray, rng_seed: int, tie_perms: bool) -> dict:
    qf_w, yf, qe_w, ye, ev = protocol_views(w, protocol)
    qf_n, _, qe_n, _, _ = protocol_views(n, protocol)
    cw, dead_w = calibrate(qf_w, yf, qe_w, prior)
    cn, dead_n = calibrate(qf_n, yf, qe_n, prior)
    keep = ye.sum(1) > 0
    m = {"W_cal": row_metrics(ye, cw, rare), "N_cal": row_metrics(ye, cn, rare), "W_raw": row_metrics(ye, qe_w, rare), "N_raw": row_metrics(ye, qe_n, rare)}
    res = {k: summarize(v) for k, v in m.items()}
    delta = m["N_cal"]["ap"] - m["W_cal"]["ap"]
    diffs = {"delta": delta, "interaction": (m["W_cal"]["ap"] - m["W_raw"]["ap"]) - (m["N_cal"]["ap"] - m["N_raw"]["ap"]), "one_sided_Wcal_minus_Nraw": m["W_cal"]["ap"] - m["N_raw"]["ap"]}
    boot = cluster_boot(diffs, clusters_te[ev][keep], np.random.default_rng(rng_seed))
    out = {"n_rows_with_positives": int(keep.sum()), "n_dead_W": dead_w, "n_dead_N": dead_n, "arms": res}
    for k, v in diffs.items():
        b = boot[k]
        out[k] = {"point": float(v.mean()), "boot_se": float(b.std(ddof=1)), "ci95": [float(np.quantile(b, 0.025)), float(np.quantile(b, 0.975))], "ci90": [float(np.quantile(b, 0.05)), float(np.quantile(b, 0.95))]}
    out["frac_cells_exact_1"] = {"W": float((qe_w == 1.0).mean()), "N": float((qe_n == 1.0).mean())}
    if tie_perms:
        vals = []
        for s in range(5):
            perm = np.random.default_rng(s).permutation(ye.shape[1])
            vals.append(map_at_k(ye[:, perm], cn[:, perm]) - map_at_k(ye[:, perm], cw[:, perm]))
        out["delta_tie_permutations"] = vals
    return out


# ---- registered decision rule (section 10) --------------------------------------------------------------------


def categorize(points: list[float], ci95: list[list[float]], ci90: list[list[float]], eps: float) -> dict:
    n = len(points)
    trace: list[str] = []
    if n < 3:
        return {"category": "incomplete", "n": n, "rule_trace": [f"n={n} < 3"]}
    d = np.asarray(points)
    b = 0.0 if n == 5 else float(d.max() - d.min())
    med = float(np.median(d))
    suffix = "" if n == 5 else f" (n = {n})"
    r1 = d.min() - b > eps and all(c[0] > 0 for c in ci95)
    trace.append(f"R1 min-b={d.min() - b:.5f}>eps and all L95>0: {r1}")
    if r1:
        return {"category": "R1 stable twin advantage" + suffix, "n": n, "b": b, "median": med, "rule_trace": trace}
    r2 = bool((d < 0).all() and med < -eps)
    trace.append(f"R2 all<0 and median<-eps: {r2}")
    if r2:
        stable = d.max() + b < -eps and all(c[1] < 0 for c in ci95)
        return {"category": ("R2 stable weighted advantage" if stable else "R2 weighted advantage") + suffix, "n": n, "b": b, "median": med, "rule_trace": trace}
    r3 = bool(np.abs(d).max() + b < eps and all(-eps < c[0] and c[1] < eps for c in ci90))
    trace.append(f"R3 max|d|+b<eps and all 90% CI inside: {r3}")
    if r3:
        return {"category": "R3 practically equivalent" + suffix, "n": n, "b": b, "median": med, "rule_trace": trace}
    r4 = bool((d > 0).all() and med > eps)
    trace.append(f"R4 all>0 and median>eps: {r4}")
    if r4:
        return {"category": "R4 directional twin advantage" + suffix, "n": n, "b": b, "median": med, "rule_trace": trace}
    qual = " (twin not worse by more than eps)" if d.min() > -eps else ""
    return {"category": "R5 unresolved" + qual + suffix, "n": n, "b": b, "median": med, "n_positive": int((d > 0).sum()), "rule_trace": trace}


def summary(per_draw: dict[int, dict], key: str, eps: float) -> dict:
    pts = [per_draw[s][key]["point"] for s in sorted(per_draw)]
    ci95 = [per_draw[s][key]["ci95"] for s in sorted(per_draw)]
    ci90 = [per_draw[s][key]["ci90"] for s in sorted(per_draw)]
    d = np.asarray(pts) if pts else np.zeros(0)
    base = {"draws": sorted(per_draw), "values": pts}
    if len(d):
        base.update({"median": float(np.median(d)), "min": float(d.min()), "max": float(d.max()), "n_positive": int((d > 0).sum()), "n_above_eps": int((d > eps).sum()), "n_below_minus_eps": int((d < -eps).sum()), "sd_draws": float(d.std(ddof=1)) if len(d) > 1 else None, "mean_within_draw_se": float(np.mean([per_draw[s][key]["boot_se"] for s in per_draw]))})
    base["decision"] = categorize(pts, ci95, ci90, eps)
    return base


def table_body(result: dict, path: Path) -> None:
    """One row per draw of this setting: the two calibrated scores, Delta with its cluster interval under both
    protocols, and the selected cap of Experiment B where it was run. Written as a table body for the supplement."""
    rows = []
    dep, ts = result["draws"]["deployment"], result["draws"]["test_split"]
    for s_key in sorted(dep, key=int):
        d, t = dep[s_key], ts.get(s_key, {})
        sel = result.get("experiment_B_and_own_cap", {}).get(s_key, {}).get("selected_cap_weighted")
        rows.append(
            f"draw {s_key} & {d['arms']['W_cal']['map7']:.4f} & {d['arms']['N_cal']['map7']:.4f} & "
            f"{d['delta']['point']:+.4f}~[{d['delta']['ci95'][0]:+.4f},\\,{d['delta']['ci95'][1]:+.4f}] & "
            + (f"{t['delta']['point']:+.4f}" if t else "--")
            + " & " + (f"{sel:g}" if sel is not None else "--") + " \\\\"
        )
    ref = result.get("full_data_reference", {}).get("deployment")
    if ref:
        rows.append("\\midrule")
        rows.append(
            f"full data (reference) & {ref['arms']['W_cal']['map7']:.4f} & {ref['arms']['N_cal']['map7']:.4f} & "
            f"{ref['delta']['point']:+.4f}~[{ref['delta']['ci95'][0]:+.4f},\\,{ref['delta']['ci95'][1]:+.4f}] & "
            + (f"{result['full_data_reference']['test_split']['delta']['point']:+.4f}" if "test_split" in result.get("full_data_reference", {}) else "--")
            + " & -- \\\\"
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    _log(f"wrote {path}")


def val_raw_map(arm: dict) -> float:
    return map_at_k(arm["Y_va"], arm["p_va"])


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--setting", required=True, choices=sorted(FIXED_CAP))
    ap.add_argument("--draw-arrays", type=Path, required=True)
    ap.add_argument("--run2-arrays", type=Path, default=None, help="second computation (workstation B): content hashes must match")
    ap.add_argument("--prior-meta", type=Path, required=True, help="full-data unweighted run_meta.json: fallback prevalence")
    ap.add_argument("--customer-ids", type=Path, default=None, help="Santander customer_ids_te.npz (te_ncodpers)")
    ap.add_argument("--ref-weighted", type=Path, default=None)
    ap.add_argument("--ref-twin", type=Path, default=None)
    ap.add_argument("--reference-only", action="store_true", help="full-data reference pair only (allowed before T_a)")
    ap.add_argument("--machine-code", required=True)
    ap.add_argument("--allow-uncommitted", action="store_true")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    now = datetime.now(UTC)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a", encoding="utf-8", newline="\n") as f:
        f.write(f"{now.isoformat()} setting={args.setting} reference_only={args.reference_only} out={args.out.name}\n")
    if not args.reference_only and now < T_A:
        sys.exit(f"refused: capped draws may not be analysed before T_a = {T_A.isoformat()} (PREREG_v2_capsel section 9)")
    prov = provenance(args.machine_code, args.allow_uncommitted)

    pm = json.loads(args.prior_meta.read_text(encoding="utf-8"))
    prior = np.array([d["n_pos"] for d in pm["per_label"]], dtype=np.float64) / float(pm["n_train"])
    rare = np.zeros(len(prior))
    rare[np.argsort(prior, kind="stable")[: len(prior) // 3]] = 1.0
    cap = FIXED_CAP[args.setting]
    tag = f"{cap:g}"

    def clusters_for(n_te: int) -> np.ndarray:
        if args.setting.startswith("santander"):
            z = np.load(args.customer_ids)
            c = z["te_ncodpers"]
            assert len(c) == n_te, "customer ids do not match the test rows"
            return c
        return np.arange(n_te)

    result: dict = {"setting": args.setting, "fixed_cap_A": cap, "grid": list(CAPS), "eps": EPS, "protocols": {"primary": "deployment", "secondary": "test_split"}}
    inputs: dict[str, str] = {}

    if args.ref_weighted and args.ref_twin:
        w, n = load(args.ref_weighted), load(args.ref_twin)
        assert np.array_equal(w["Y_te"], n["Y_te"]) and np.array_equal(w["Y_va"], n["Y_va"])
        cl = clusters_for(len(w["Y_te"]))
        inputs.update({f"ref/{args.ref_weighted.name}": w["content_sha256"], f"ref/{args.ref_twin.name}": n["content_sha256"]})
        result["full_data_reference"] = {"note": "not a draw; its test-split gap was known before registration", "test_split": compare(w, n, prior, "test_split", cl, rare, 42, False)}
        if not args.reference_only:  # the deployment reference stays blind until the analysis after T_a
            result["full_data_reference"]["deployment"] = compare(w, n, prior, "deployment", cl, rare, 42, False)
        _log(f"reference test_split delta {result['full_data_reference']['test_split']['delta']['point']:+.6f}")
        del w, n
    if args.reference_only:
        result["_meta"] = {"generated_at": now.isoformat(), "reference_only": True, "provenance": prov, "inputs": inputs}
        atomic_write_json(args.out, result)
        return

    per = {"deployment": {}, "test_split": {}}
    per_w0 = {"deployment": {}, "test_split": {}}
    double: dict[str, str] = {}
    sel_b: dict[int, dict] = {}
    for s in DRAWS:
        wd, nd = args.draw_arrays / f"weighted_mds{tag}_sub{s}", args.draw_arrays / f"unweighted_mds{tag}_sub{s}"
        if not ((wd / "predictions.npz").exists() and (nd / "predictions.npz").exists()):
            _log(f"draw {s}: arms missing, not analysed")
            continue
        w, n = load(wd), load(nd)
        for name, arm in ((wd.name, w), (nd.name, n)):
            inputs[name] = arm["content_sha256"]
            if args.run2_arrays is not None:
                h2 = load(args.run2_arrays / name)["content_sha256"]
                double[name] = "identical" if h2 == arm["content_sha256"] else "DIFFERENT"
        if any(double.get(x) == "DIFFERENT" for x in (wd.name, nd.name)):
            _log(f"draw {s}: run1/run2 differ, excluded (section 9)")
            continue
        assert np.array_equal(w["Y_te"], n["Y_te"]) and np.array_equal(w["Y_va"], n["Y_va"])
        cl = clusters_for(len(w["Y_te"]))
        for proto in per:
            per[proto][s] = compare(w, n, prior, proto, cl, rare, 42, proto == "deployment")
            _log(f"draw {s} {proto}: delta {per[proto][s]['delta']['point']:+.6f}")
        w0d = args.draw_arrays / f"weighted_bfa0_mds{tag}_sub{s}"
        if (w0d / "predictions.npz").exists():
            w0 = load(w0d)
            inputs[w0d.name] = w0["content_sha256"]
            for proto in per_w0:
                per_w0[proto][s] = {"N_minus_W0": compare(w0, n, prior, proto, cl, rare, 42, False), "W0_minus_W": compare(w, w0, prior, proto, cl, rare, 42, False)}
            del w0
        # Experiment B and own-cap (weighted arms at every cap present in this draw)
        vw = {c: val_raw_map(load(args.draw_arrays / f"weighted_mds{c:g}_sub{s}")) for c in CAPS if (args.draw_arrays / f"weighted_mds{c:g}_sub{s}" / "predictions.npz").exists()}
        vn = {c: val_raw_map(load(args.draw_arrays / f"unweighted_mds{c:g}_sub{s}")) for c in CAPS if (args.draw_arrays / f"unweighted_mds{c:g}_sub{s}" / "predictions.npz").exists()}
        if len(vw) == len(CAPS):
            cw = max(vw, key=lambda c: (vw[c], -c))
            rec = {"validation_raw_map7_weighted": {f"{c:g}": v for c, v in vw.items()}, "selected_cap_weighted": cw}
            bt = args.draw_arrays / f"unweighted_mds{cw:g}_sub{s}"
            if cw != cap and (bt / "predictions.npz").exists():
                rec["B_deployment"] = compare(load(args.draw_arrays / f"weighted_mds{cw:g}_sub{s}"), load(bt), prior, "deployment", cl, rare, 42, False)
            if len(vn) == len(CAPS):
                cn = max(vn, key=lambda c: (vn[c], -c))
                rec["validation_raw_map7_twin"] = {f"{c:g}": v for c, v in vn.items()}
                rec["selected_cap_twin"] = cn
                rec["own_cap_deployment"] = compare(load(args.draw_arrays / f"weighted_mds{cw:g}_sub{s}"), load(args.draw_arrays / f"unweighted_mds{cn:g}_sub{s}"), prior, "deployment", cl, rare, 42, False)
            sel_b[s] = rec
        del w, n

    result["draws"] = {proto: {str(s): v for s, v in d.items()} for proto, d in per.items()}
    result["summary_A"] = {proto: summary(d, "delta", EPS) for proto, d in per.items()}
    if args.setting == "instacart":
        result["summary_A_eps_sensitivity"] = {"eps": EPS_INSTACART_SENSITIVITY, "deployment": summary(per["deployment"], "delta", EPS_INSTACART_SENSITIVITY)}
    if any(per_w0.values()):
        result["W0"] = {proto: {str(s): v for s, v in d.items()} for proto, d in per_w0.items()}
        result["summary_W0"] = {proto: {k: summary({s: v[k] for s, v in d.items()}, "delta", EPS) for k in ("N_minus_W0", "W0_minus_W")} for proto, d in per_w0.items() if d}
    if sel_b:
        result["experiment_B_and_own_cap"] = {str(s): v for s, v in sel_b.items()}
    prim, sec = result["summary_A"]["deployment"]["decision"]["category"], result["summary_A"]["test_split"]["decision"]["category"]
    result["decision"] = {"category_primary": prim, "category_secondary": sec, "direction_disagreement": (prim[:2] in ("R1", "R4") and sec[:2] == "R2") or (prim[:2] == "R2" and sec[:2] in ("R1", "R4"))}
    result["_meta"] = {"generated_at": now.isoformat(), "analysis_freeze_utc": T_A.isoformat(), "cutoff_utc": CUTOFF.isoformat(), "after_cutoff": now > CUTOFF, "provenance": prov, "double_computation": double or "single (workstation A)", "cal_split": {"seed": 42, "frac": 0.3}, "bootstrap": {"B": 2000, "seed": 42, "unit": "customer" if args.setting.startswith("santander") else "user (one row per user)"}, "inputs": inputs, "prior_source": args.prior_meta.name}
    atomic_write_json(args.out, result)
    table_body(result, ROOT / "publications" / "shared" / "figures" / f"tab_capsel_{args.setting}_body.tex")
    _log(f"wrote {args.out}: primary {prim}; secondary {sec}")


if __name__ == "__main__":
    main()
