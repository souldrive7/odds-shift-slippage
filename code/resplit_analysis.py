#!/usr/bin/env python3
"""PREREG_v16 (a1) analysis: the registered selection, calibration and bootstrap of code/factorial_analysis.py, run inside
each of the ten 5x2 cross-validation re-partitioned replicates of one benchmark (code/mulan_resplit.py), then the
registered categories R1-R5 over the replicates and Alpaydin's combined 5x2cv F statistic.

Written on 2026-10-03, before prereg/PREREG_v16_resplit.md is registered; until the plan is committed every run on arrays
is refused (--selftest excepted: synthetic arrays in a temporary directory).

Per replicate rep{r}{A|B} (input <arrays>/rep{r}{A|B}/fx_{arm}_c{cap}_full/T{k}/predictions.npz, arms w, w0, n, n0):
  factorial_analysis.analyse(), unchanged, on the replicate's full-fit configurations with no draws (draws = []):
  selection of B60 and B* per arm on the replicate's validation rows (raw MAP@7, the registered tie rule), the deployment
  protocol (per-label isotonic regression with the prior fallback, fitted on the validation rows), scoring on the
  replicate's test half, and the paired row bootstrap (B = 2000, seed 42). The prior (fallback prevalence and rare
  tercile) is the replicate's own fx_n_cinf_full/run_meta.json. Two calls: roles as registered (W and W0 against N), and
  with N0 in the twin's role (W0 against N0, PREREG_v11's --roles "w=w,w0=w0,n=n0"). The blocks factorial_analysis
  writes under "full_data_reference" are the replicate's results (point estimate, 95% and 90% row-bootstrap intervals).
Contrasts (delta = twin minus weighted, positive = the twin leads): W vs N, W0 vs N, W0 vs N0 ("own" cells), at B* (primary)
  and B60 (secondary), on MAP@7 and rare-tercile recall@7.
Over the replicates, per (contrast, budget, metric):
  category: capsel_draws.categorize's rule with the ten replicates in place of the five draws: categorize_over() below,
            which is categorize's code with "n == 5" read as "n == the planned number" (b = 0 and no "(n = k)" suffix for
            a complete set; b = max - min and the suffix otherwise; incomplete below three). The literal
            capsel_draws.categorize() on the same values is recorded beside it ("categorize_literal") as a check only.
  summary:  median, min, max, numbers positive / above eps / below -eps of the point estimates (capsel_draws.summary).
  F:        Alpaydin (1999) combined 5x2cv F = sum_{i,j} p_ij^2 / (2 sum_i s_i^2), s_i^2 = sum_j (p_ij - pbar_i)^2, with
            p_ij the point estimate of replicate rep{i}{A|B}; F(10, 5) upper tail (scipy.stats.f.sf). Needs all ten;
            undefined (None) when sum_i s_i^2 = 0. Reported, no threshold, no decision.
  keep:     factorial_calsel.keep_verdict (C49) on the B* categories of MAP@7 and rare-tercile recall@7 per contrast:
            "kept" (the weighted arm), "twin" or "undecided"; descriptive, beside the registered verdicts, not in their place.

Output: <out> JSON (artifacts/results/resplit/<dataset>_resplit.json) with the plan, provenance, per-replicate selections and
blocks, input content hashes and the summaries. Every invocation is appended to artifacts/results/factorial_invocations.log.

  python code/resplit_analysis.py --selftest
  python code/resplit_analysis.py --dataset bibtex --arrays <out-root>/bibtex --machine-code A --out artifacts/results/resplit/bibtex_resplit.json
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import factorial_analysis as fa  # noqa: E402
from capsel_draws import categorize  # noqa: E402
from factorial_calsel import keep_verdict  # noqa: E402
from run_experiment import atomic_write_json  # noqa: E402
from run_provenance import provenance  # noqa: E402

UTC = timezone.utc
PLAN_V16 = "prereg/PREREG_v16_resplit.md"
DATASETS = ("corel5k", "bibtex", "corel16k", "enron")
N_PAIRS = 5
REPLICATES: tuple[str, ...] = tuple(f"rep{r}{h}" for r in range(N_PAIRS) for h in ("A", "B"))
ARMS_V16 = ("w", "w0", "n", "n0")
K = 7
EPS = {"map_at_k": fa.EPS_MAP, "rare_tercile_recall_at_k": 0.02}  # PREREG_v4 section 5
BUDGETS = ("Bstar", "B60")  # primary first
METRICS = fa.METRICS  # {"map_at_k": "delta_map", "rare_tercile_recall_at_k": "delta_rare"}
# contrast -> (which analysis call, weighted role in that call)
CONTRASTS: dict[str, tuple[str, str]] = {"w_vs_n": ("n_twin", "w"), "w0_vs_n": ("n_twin", "w0"), "w0_vs_n0": ("n0_twin", "w0")}
ROLES = {"n_twin": None, "n0_twin": {"n": "n0"}}
RULE = {
    "replicates": "rep{r}A trains on A_r = first n // 2 rows of default_rng(100 + r).permutation(n) of the pooled MULAN train and "
    "test files and is tested on B_r = the rest; rep{r}B the reverse (code/mulan_resplit.py)",
    "per_replicate": "factorial_analysis.analyse unchanged with draws = []: selection (B60, B*) per arm on the replicate's "
    "validation rows; deployment calibration; the replicate's test half; paired row bootstrap B = 2000, seed 42",
    "category": "capsel_draws.categorize's rule over the replicates, the complete set (10) in place of the five draws: "
    "b = 0 when all are present, b = max - min and '(n = k)' otherwise, incomplete below 3 (categorize_over)",
    "f_test": "Alpaydin 1999 combined 5x2cv F on the per-replicate point estimates, F(10, 5) upper tail; all ten needed",
    "keep": "factorial_calsel.keep_verdict (C49) on the B* categories; descriptive",
}


def _log(msg: str) -> None:
    print(f"[{datetime.now(UTC).strftime('%H:%M:%S')}] {msg}", flush=True)


# ---- aggregation -----------------------------------------------------------------------------------------------


def categorize_over(points: list[float], ci95: list[list[float]], ci90: list[list[float]], eps: float, n_planned: int = len(REPLICATES)) -> dict:
    """capsel_draws.categorize's code line for line, with its "n == 5" (the complete set of draws) read as
    "n == n_planned". With n_planned = 5 it returns exactly what categorize returns (tests/test_resplit.py checks it)."""
    n = len(points)
    trace: list[str] = []
    if n < 3:
        return {"category": "incomplete", "n": n, "rule_trace": [f"n={n} < 3"]}
    d = np.asarray(points)
    b = 0.0 if n == n_planned else float(d.max() - d.min())
    med = float(np.median(d))
    suffix = "" if n == n_planned else f" (n = {n})"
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


def f_5x2cv(points: dict[str, float]) -> dict:
    """Alpaydin's combined 5x2cv F from the point estimates of the ten replicates (keys rep{i}A, rep{i}B)."""
    if set(points) != set(REPLICATES):
        return {"F": None, "p": None, "df": [10, 5], "note": f"needs all ten replicates; {len(points)} present"}
    p = np.array([[points[f"rep{i}A"], points[f"rep{i}B"]] for i in range(N_PAIRS)], dtype=np.float64)
    pbar = p.mean(1)
    s2 = ((p - pbar[:, None]) ** 2).sum(1)
    num, den = float((p**2).sum()), float(2.0 * s2.sum())
    out = {"sum_sq": num, "sum_s2": float(s2.sum()), "s2": s2.tolist(), "df": [10, 5]}
    if den == 0.0:
        return {**out, "F": None, "p": None, "note": "undefined: every pair has two equal estimates (sum of s_i^2 = 0)"}
    from scipy.stats import f as f_dist

    F = num / den
    return {**out, "F": F, "p": float(f_dist.sf(F, 10, 5))}


def summarize(blocks: dict[str, dict], key: str, eps: float) -> dict:
    """Over the replicates present: values, summary numbers, the category (categorize_over), the literal categorize()
    output (a check), and the 5x2cv F statistic."""
    reps = [r for r in REPLICATES if r in blocks and blocks[r] is not None]
    pts = [blocks[r]["point"] for r in reps]
    ci95 = [blocks[r]["ci95"] for r in reps]
    ci90 = [blocks[r]["ci90"] for r in reps]
    d = np.asarray(pts, dtype=np.float64)
    out: dict = {"replicates": reps, "values": [float(x) for x in pts], "eps": eps}
    if len(d):
        out.update({"median": float(np.median(d)), "min": float(d.min()), "max": float(d.max()), "n_positive": int((d > 0).sum()),
                    "n_above_eps": int((d > eps).sum()), "n_below_minus_eps": int((d < -eps).sum()), "n_ci95_above_zero": int(sum(c[0] > 0 for c in ci95)),
                    "n_ci95_below_zero": int(sum(c[1] < 0 for c in ci95))})
    out["decision"] = categorize_over(pts, ci95, ci90, eps)
    out["categorize_literal"] = categorize(pts, ci95, ci90, eps)["category"]
    out["f_5x2cv"] = f_5x2cv({r: blocks[r]["point"] for r in reps})
    return out


# ---- one replicate ---------------------------------------------------------------------------------------------


def replicate_complete(root: Path, checkpoints: list[int]) -> list[str]:
    """The configurations of a replicate that lack their run_meta.json or any checkpoint's predictions (empty = complete)."""
    return [f"fx_{a}_c{c}_full" for a in ARMS_V16 for c in fa.CAP_TAGS
            if not ((root / f"fx_{a}_c{c}_full" / "run_meta.json").is_file()
                    and all((root / f"fx_{a}_c{c}_full" / f"T{t}" / "predictions.npz").is_file() for t in checkpoints))]


def analyse_replicate(setting: str, root: Path, checkpoints: list[int], k: int = K) -> dict:
    """Both factorial_analysis calls on one replicate; returns the selections, the contrast blocks and the input hashes."""
    prior_meta = root / fa.config_name(fa.TWIN, "inf", "full") / "run_meta.json"
    calls = {}
    for name, roles in ROLES.items():
        calls[name] = fa.analyse(f"{setting}/{root.name}/{name}", root, prior_meta, None, k, checkpoints, EPS["map_at_k"], EPS["rare_tercile_recall_at_k"], [],
                                 arm_names=roles)
    sel = {a: calls["n_twin"]["selection"][a] for a in ("w", "w0", "n")}
    sel["n0"] = calls["n0_twin"]["selection"]["n"]
    blocks: dict = {}
    for c, (call, role) in CONTRASTS.items():
        ref = calls[call]["full_data_reference"]
        blocks[c] = {b: ref[b][role]["own"] for b in BUDGETS}
    return {
        "selection": {a: {b: {"cap": s[b]["cap"], "checkpoint": s[b]["checkpoint"], "validation_raw_map_at_k": s[b]["validation_raw_map_at_k"],
                              "tied_candidates": s[b]["tied_candidates"]} for b in BUDGETS} for a, s in sel.items()},
        "validation_raw_map_at_k": {a: s["validation_raw_map_at_k"] for a, s in sel.items()},
        "contrasts": blocks,
        "compared_cells": {c: {b: calls[call]["compared_cells"][b][role]["own"] for b in BUDGETS} for c, (call, role) in CONTRASTS.items()},
        "inputs": {name: r["inputs"] for name, r in calls.items()},
        "bootstrap": calls["n_twin"]["bootstrap"],
        "k": calls["n_twin"]["k"],
        "run_meta_check_n0_twin": calls["n0_twin"].get("run_meta_check"),
    }


def analyse_resplit(setting: str, arrays: Path, checkpoints: list[int], k: int = K, replicates: tuple[str, ...] = REPLICATES, sealed_log: Path | None = None) -> dict:
    """Every replicate present and complete under <arrays>, then the summaries over the replicates.

    sealed_log: every line that carries a selection or a result (factorial_analysis's own log lines included) goes to
    this file instead of the console, which then shows progress only (the opening deviation is written before either
    file is read)."""
    import contextlib
    import io

    checkpoints = sorted(int(t) for t in checkpoints)
    per_rep: dict[str, dict] = {}
    missing: dict[str, list[str]] = {}
    sink = io.StringIO()
    for rep in replicates:
        root = arrays / rep
        gaps = replicate_complete(root, checkpoints)
        if gaps:
            missing[rep] = gaps
            _log(f"{rep}: {len(gaps)} configurations missing; not analysed")
            continue
        with contextlib.redirect_stdout(sink) if sealed_log is not None else contextlib.nullcontext():
            per_rep[rep] = analyse_replicate(setting, root, checkpoints, k)
            pts = [f"{c} {b} {per_rep[rep]['contrasts'][c][b]['delta_map']['point']:+.4f}" for c in CONTRASTS for b in BUDGETS]
            _log(f"{rep}: " + "; ".join(pts))
        if sealed_log is not None:
            _log(f"{rep}: analysed ({len(per_rep)} of {len(replicates)}); results sealed in {sealed_log.name}")
    if sealed_log is not None:
        sealed_log.parent.mkdir(parents=True, exist_ok=True)
        sealed_log.write_text(sink.getvalue(), encoding="utf-8", newline="\n")
    summaries: dict = {}
    keeps: dict = {}
    for c in CONTRASTS:
        for b in BUDGETS:
            for metric, key in METRICS.items():
                blocks = {r: per_rep[r]["contrasts"][c][b][key] for r in per_rep}
                summaries.setdefault(c, {}).setdefault(b, {})[metric] = summarize(blocks, key, EPS[metric])
        sb = summaries[c]["Bstar"]
        keeps[c] = keep_verdict(sb["map_at_k"]["decision"]["category"], sb["rare_tercile_recall_at_k"]["decision"]["category"])
    return {
        "setting": setting,
        "plan_name": "PREREG_v16_resplit",
        "label": "planned after the results; re-partitioned replicates (training and test rows disjoint within each pair); beside the registered verdicts, not in their place",
        "rules": RULE,
        "eps": EPS,
        "k": k,
        "checkpoints": checkpoints,
        "contrasts": {c: {"weighted": role, "twin": "n0" if call == "n0_twin" else "n", "delta": "twin minus weighted"} for c, (call, role) in CONTRASTS.items()},
        "budgets": {"primary": "Bstar", "secondary": "B60"},
        "replicates_planned": list(replicates),
        "replicates_analysed": list(per_rep),
        "missing": missing,
        "complete": len(per_rep) == len(replicates),
        "per_replicate": per_rep,
        "summaries": summaries,
        "keep_over_replicates": keeps,
    }


# ---- synthetic arrays (self-test and pytest) -------------------------------------------------------------------


def write_synthetic_replicates(root: Path, checkpoints: list[int], scenario: str = "twin_lead", replicates: tuple[str, ...] = REPLICATES, n_va: int = 300, n_te: int = 400, L: int = 12) -> None:
    """Each replicate: factorial_analysis.write_synthetic's full-fit arrays of W, W0 and N (labels drawn with a seed of
    its own), and N0 = a copy of W0's arrays under the N0 names (so W0 vs N0 is exactly zero in every replicate)."""
    import shutil

    for i, rep in enumerate(replicates):
        d = root / rep
        fa.write_synthetic(d, scenario, checkpoints, draws=(), n_va=n_va, n_te=n_te, L=L, seed=100 + i, with_customer_ids=False)
        for cap in fa.CAP_TAGS:
            src, dst = d / fa.config_name("w0", cap, "full"), d / fa.config_name("n0", cap, "full")
            shutil.copytree(src, dst)
            for p in [dst / "run_meta.json", *dst.glob("T*/run_meta.json")]:
                m = json.loads(p.read_text(encoding="utf-8"))
                m.update(config=dst.name, arm="n0")
                p.write_text(json.dumps(m), encoding="utf-8", newline="\n")


def selftest() -> None:
    # hand-computed 5x2cv F: pairs (1, 3), (2, 2), (0, 2), (1, 1), (3, 1): sum p^2 = 34, s^2 = 2, 0, 2, 0, 2 -> F = 34 / 12
    pts = {f"rep{i}{h}": v for i, pair in enumerate(((1, 3), (2, 2), (0, 2), (1, 1), (3, 1))) for h, v in zip("AB", pair)}
    f = f_5x2cv(pts)
    assert abs(f["F"] - 34 / 12) < 1e-12 and 0 < f["p"] < 1, f
    print(f"(a) 5x2cv F by hand 34/12 = {f['F']:.6f}, p = {f['p']:.4f}: OK")
    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "synthetic"
        ckpt = [60, 120, 180]
        write_synthetic_replicates(root, ckpt)
        res = analyse_resplit("synthetic", root, ckpt)
        assert res["complete"] and len(res["replicates_analysed"]) == 10
        for b in BUDGETS:
            for c in ("w_vs_n", "w0_vs_n"):
                assert res["summaries"][c][b]["map_at_k"]["decision"]["category"] == "R1 stable twin advantage", (c, b)
            z = res["summaries"]["w0_vs_n0"][b]["map_at_k"]
            assert z["decision"]["category"] == "R3 practically equivalent" and z["f_5x2cv"]["F"] is None
        assert res["keep_over_replicates"]["w_vs_n"] == "twin" and res["keep_over_replicates"]["w0_vs_n0"] == "twin"
        print("(b) planted twin lead -> R1 over 10 replicates; W0 vs a copy of itself -> R3, F undefined: OK")
    print("selftest OK")


# ---- command line ----------------------------------------------------------------------------------------------


def comparable(path: Path) -> str:
    """An output without its run-specific fields (generated_at, provenance, arrays_root), canonically serialized."""
    r = json.loads(path.read_text(encoding="utf-8"))
    for key in ("generated_at", "provenance", "arrays_root"):
        r.pop(key, None)
    return json.dumps(r, sort_keys=True)



def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dataset", choices=DATASETS)
    ap.add_argument("--arrays", type=Path, help="<out-root>/<dataset>, holding rep{r}{A|B}/")
    ap.add_argument("--checkpoints", default=",".join(str(t) for t in fa.CHECKPOINTS_DEFAULT))
    ap.add_argument("--machine-code", default=None)
    ap.add_argument("--allow-uncommitted", action="store_true", help="smoke runs only; recorded in the provenance")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--print-results", action="store_true", help="print the categories (only after the opening deviation); "
                    "by default the results are sealed: written to --out and <out>.log, not to the console")
    ap.add_argument("--compare", type=Path, nargs=2, default=None, metavar=("FIRST", "SECOND"),
                    help="two outputs of the same analysis (workstation B's double computation): identical apart from generated_at "
                    "and provenance? Prints no result; exit 0 if identical")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args(argv)
    if args.selftest:
        selftest()
        return 0
    if args.compare is not None:
        same = comparable(args.compare[0]) == comparable(args.compare[1])
        _log(f"{args.compare[0].name} and {args.compare[1].name}: {'IDENTICAL' if same else 'DIFFERENT'} (generated_at, provenance and arrays_root excluded)")
        return 0 if same else 1
    absent = [f"--{f.replace('_', '-')}" for f in ("dataset", "arrays", "machine_code", "out") if getattr(args, f) is None]
    if absent:
        ap.error("required: " + ", ".join(absent))
    now = datetime.now(UTC)
    fa.LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(fa.LOG, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(f"{now.isoformat()} setting=mulan_{args.dataset}_resplit out={args.out.name} eps_map={EPS['map_at_k']} eps_rare={EPS['rare_tercile_recall_at_k']} plan={PLAN_V16}\n")
    plan = fa.plan_guard(plan=PLAN_V16)  # before any array is read
    prov = provenance(args.machine_code, args.allow_uncommitted, plan=PLAN_V16)
    sealed = None if args.print_results else args.out.with_name(args.out.stem + ".log")
    result = analyse_resplit(f"mulan_{args.dataset}", args.arrays, [int(t) for t in args.checkpoints.split(",") if t.strip()], sealed_log=sealed)
    result.update(plan=plan, provenance=prov, generated_at=now.isoformat(), arrays_root=fa.ref_label(str(args.arrays)))
    atomic_write_json(args.out, result)
    if args.print_results:
        for c in CONTRASTS:
            for b in BUDGETS:
                s = result["summaries"][c][b]
                _log(f"{c:9s} {b:5s} MAP {s['map_at_k']['decision']['category']} | rare {s['rare_tercile_recall_at_k']['decision']['category']}")
    import hashlib

    digest = hashlib.sha256(args.out.read_bytes()).hexdigest()
    _log(f"wrote {args.out} ({len(result['replicates_analysed'])} of {len(REPLICATES)} replicates; complete: {result['complete']}) sha256 {digest}"
         + ("" if sealed is None else f"; sealed log {sealed.name} sha256 {hashlib.sha256(sealed.read_bytes()).hexdigest()}"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
