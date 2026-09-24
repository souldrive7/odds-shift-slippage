#!/usr/bin/env python3
"""Factorial analysis (FACTORIAL_SPEC 2026-09-24; plan prereg/PREREG_v4_factorial.md): does a per-label class weight
pay for a boosted one-vs-rest top-K ranker once both arms are calibrated identically, across start rule (w: default
start, w0: weighted-prior start) and training budget, with the leaf-step cap selected per arm on validation?

Written on 2026-09-24 BEFORE prereg/PREREG_v4_factorial.md was registered. The plan is written after this code and
fixes eps_rare; until the plan file exists and is committed, every run on arrays is refused (--selftest excepted,
which builds synthetic arrays in a temporary directory and never reads real ones).

Input layout (one setting): <arrays>/fx_{arm}_c{cap}_{draw}/T{t}/predictions.npz (p_te, p_va, Y_te, Y_va) and
<arrays>/fx_{arm}_c{cap}_{draw}/run_meta.json, arm in {w, w0, n}, cap in {0.3, 0.7, 1, 2, 5, inf},
draw in {full, h0..h4}, t in the checkpoints.

Selection (full-data fits only, validation rows with at least one positive, raw scores, MAP@K):
  B60  for arm a: the cap maximising the validation MAP@K of fx_{a}_c{cap}_full/T60
  B*   for arm a: the (cap, checkpoint) maximising it over every cap and checkpoint of fx_{a}_c{cap}_full
  ties (exact equality of the validation value): smaller checkpoint first, then smaller cap; inf is the largest cap.
  Every candidate's validation value is written to the output.
Comparisons, for each budget in {B60, B*} and weighted arm a in {w, w0}:
  own          arm a at its own selected cell against the twin n at ITS OWN selected cell (primary)
  same_config  arm a at its selected cell against the twin at the same cap and checkpoint (secondary)
  on every draw h0..h4 and on the full-data fits (a reference, not a draw). Both arms are calibrated identically
  (per-label isotonic regression with the prior fallback, fit on the validation rows, applied to the test rows:
  the deployment protocol of capsel_draws.py); on test rows with at least one positive: MAP@K and the rare-tercile
  recall@K of both arms (calibrated and raw), Delta = twin - weighted (positive = the twin leads) with a paired
  cluster bootstrap (B = 2000, seed 42; customers on Santander, rows otherwise) for both metrics.
Decisions: capsel_draws.summary / categorize, unchanged, per (budget, arm, comparison, metric) over the draws, with
  eps = --eps-map for MAP@K and --eps-rare for the rare-tercile recall; the per-draw sign agreement of the two
  metrics is reported beside them.

Usage:
  python code/factorial_analysis.py --selftest
  python code/factorial_analysis.py --setting santander_lgbm --arrays <root> --customer-ids <customer_ids_te.npz>
      --eps-rare <eps> --machine-code A --out <dir>/santander_lgbm_factorial.json
  (Santander XGBoost: --checkpoints 60,120,180,240,300; MULAN: no --customer-ids, rows are the clusters)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
import zlib
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

UTC = timezone.utc  # datetime.UTC needs 3.11; CI also runs 3.10
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import capsel_draws  # noqa: E402
from capsel_draws import calibrate, categorize, load, summary  # noqa: E402
from nonseparable_repair import B_BOOT, cluster_boot  # noqa: E402
from run_experiment import atomic_write_json, map_at_k  # noqa: E402
from run_provenance import provenance  # noqa: E402

ROOT = HERE.parent
SPEC_VERSION = "FACTORIAL_SPEC 2026-09-24"
PLAN = "prereg/PREREG_v4_factorial.md"
LOG = ROOT / "artifacts" / "results" / "factorial_invocations.log"  # every invocation, appended before any check
ARMS = ("w", "w0", "n")
WEIGHTED = ("w", "w0")
TWIN = "n"
CAP_TAGS = ("0.3", "0.7", "1", "2", "5", "inf")
CHECKPOINTS_DEFAULT = tuple(range(60, 601, 60))
B60_CHECKPOINT = 60
BUDGETS = ("B60", "Bstar")
COMPARISONS = ("own", "same_config")
METRICS = {"map_at_k": "delta_map", "rare_tercile_recall_at_k": "delta_rare"}
DRAWS_DEFAULT = ("h0", "h1", "h2", "h3", "h4")
EPS_MAP = 0.005
BOOT_SEED = 42

RULES = {
    "selection": "full-data fits only; validation rows (p_va, Y_va) with at least one positive; raw scores; MAP@K "
    "(run_experiment.map_at_k, np.argsort(-s, kind='stable')). B60: the cap maximising it at checkpoint 60. "
    "Bstar: the (cap, checkpoint) maximising it over every cap and checkpoint. Selected per arm (w, w0, n); the "
    "draws use the cells selected on the full-data fits.",
    "tie": "exact equality of the validation value; smaller checkpoint first, then smaller cap; inf is the largest cap",
    "delta": "twin minus weighted (positive = the twin leads)",
    "calibration": "per-label isotonic regression with the prior fallback, fit on each arm's validation rows and "
    "applied to its test rows (capsel_draws.calibrate, deployment protocol), identically for both arms",
    "rare_tercile": "micro recall@K over the positives of the L // 3 labels with the lowest prevalence n_pos / n_train "
    "of the prior meta (np.argsort(pi, kind='stable')), rows with at least one positive",
    "bootstrap": "paired cluster bootstrap (nonseparable_repair.cluster_boot) over test rows with at least one "
    "positive; the rare-tercile interval is the ratio of the resampled numerator and denominator sums",
    "decision": "capsel_draws.summary / categorize unchanged, over the draws, eps per metric",
    "sign_agreement": "np.sign(delta_map.point) == np.sign(delta_rare.point), per draw",
}


def _log(msg: str) -> None:
    print(f"[{datetime.now(UTC).strftime('%H:%M:%S')}] {msg}", flush=True)


# ---- plan guard ------------------------------------------------------------------------------------------------


def _git(repo: Path, *args: str) -> str:
    try:
        return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        raise SystemExit(f"refused: git {' '.join(args)} failed in {repo}: {e}") from e


def plan_guard(repo: Path = ROOT) -> dict:
    """The factorial may be analysed only after its plan is registered: PLAN must exist, have a commit
    (git log -1 -- PLAN) and carry no uncommitted change. Returns the plan commit and the file's SHA-256."""
    path = repo / PLAN
    if not path.is_file():
        raise SystemExit(f"refused: {PLAN} does not exist; the factorial may not be analysed before its plan is registered")
    commit = _git(repo, "log", "-1", "--format=%H", "--", PLAN)
    if not commit:
        raise SystemExit(f"refused: {PLAN} is not committed (git log -1 -- {PLAN} is empty)")
    if _git(repo, "status", "--porcelain", "--", PLAN):
        raise SystemExit(f"refused: {PLAN} has uncommitted changes")
    return {"path": PLAN, "commit": commit, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


# ---- names, selection ------------------------------------------------------------------------------------------


def cap_value(tag: str) -> float:
    return float("inf") if tag == "inf" else float(tag)


def config_name(arm: str, cap: str, draw: str) -> str:
    return f"fx_{arm}_c{cap}_{draw}"


def cell_name(cell: tuple[str, str, int], draw: str) -> str:
    arm, cap, t = cell
    return f"{config_name(arm, cap, draw)}/T{t}"


def select(values: dict[tuple[str, int], float]) -> dict:
    """values: {(cap tag, checkpoint): validation MAP@K}. The maximum wins; among exact ties the smaller checkpoint,
    then the smaller cap (inf the largest)."""
    v = np.array(list(values.values()), dtype=np.float64)
    if not np.isfinite(v).all():
        raise SystemExit("refused: a validation MAP@K is not finite")
    best = max(values.values())
    tied = sorted((c for c, x in values.items() if x == best), key=lambda c: (c[1], cap_value(c[0])))
    cap, t = tied[0]
    return {"cap": cap, "checkpoint": int(t), "validation_raw_map_at_k": float(best), "tied_candidates": [[c, int(s)] for c, s in tied]}


# ---- metrics (rows with at least one positive) -----------------------------------------------------------------


def rare_tercile_mask(prior: np.ndarray) -> np.ndarray:
    rare = np.zeros(len(prior))
    rare[np.argsort(prior, kind="stable")[: len(prior) // 3]] = 1.0
    return rare


def _row_metrics_general(y: np.ndarray, s: np.ndarray, rare: np.ndarray, k: int) -> dict[str, np.ndarray]:
    """capsel_draws.row_metrics (AP@K, rare-tercile hits and positives) at any K."""
    keep = y.sum(1) > 0
    y, s = y[keep], s[keep]
    idx = np.argsort(-s, axis=1, kind="stable")[:, :k]
    rel = np.take_along_axis(y, idx, 1).astype(np.float64)
    npos = y.sum(1).astype(np.float64)
    prec = np.cumsum(rel, 1) / np.arange(1, k + 1)
    return {
        "ap": (prec * rel).sum(1) / np.minimum(npos, k),
        "rare_hit": (rel * rare[idx]).sum(1),
        "rare_pos": (y * rare[None, :]).sum(1).astype(np.float64),
    }


def row_metrics_k(y: np.ndarray, s: np.ndarray, rare: np.ndarray, k: int) -> dict[str, np.ndarray]:
    """At K = 7 the registered capsel_draws.row_metrics itself; otherwise the same definition at K."""
    if k == capsel_draws.K:
        m = capsel_draws.row_metrics(y, s, rare)
        return {key: m[key] for key in ("ap", "rare_hit", "rare_pos")}
    return _row_metrics_general(y, s, rare, k)


def arm_summary(m: dict[str, np.ndarray]) -> dict:
    rp = float(m["rare_pos"].sum())
    return {"map_at_k": float(m["ap"].mean()), "rare_tercile_recall_at_k": (float(m["rare_hit"].sum()) / rp) if rp > 0 else None}


def interval(point: float, boot: np.ndarray) -> dict:
    """The interval block of capsel_draws.compare."""
    return {"point": float(point), "boot_se": float(boot.std(ddof=1)), "ci95": [float(np.quantile(boot, 0.025)), float(np.quantile(boot, 0.975))], "ci90": [float(np.quantile(boot, 0.05)), float(np.quantile(boot, 0.95))]}


def evaluate_cell(arm: dict, prior: np.ndarray, rare: np.ndarray, k: int) -> dict:
    """Deployment protocol of capsel_draws.compare for one arm: calibrate on the validation rows, score the test rows."""
    cal, n_dead = calibrate(arm["p_va"], arm["Y_va"], arm["p_te"], prior)
    return {"cal": row_metrics_k(arm["Y_te"], cal, rare, k), "raw": row_metrics_k(arm["Y_te"], arm["p_te"], rare, k), "n_dead": n_dead}


def compare_pairs(rows: dict, pairs: dict[str, tuple], clusters_keep: np.ndarray, seed: int = BOOT_SEED) -> dict[str, dict]:
    """Paired comparisons (twin minus weighted) of evaluated cells. One cluster_boot call carries every pair: the
    resampling stream depends only on the number of clusters and the seed, so each pair's interval equals the one a
    separate cluster_boot(..., default_rng(seed)) call gives, as in capsel_draws.compare."""
    if not pairs:
        return {}
    rare_pos = next(iter(rows.values()))["cal"]["rare_pos"]
    diffs: dict[str, np.ndarray] = {"rare_den": rare_pos}
    for pid, (wc, nc) in pairs.items():
        assert np.array_equal(rows[wc]["cal"]["rare_pos"], rare_pos) and np.array_equal(rows[nc]["cal"]["rare_pos"], rare_pos)
        diffs[f"{pid}|map"] = rows[nc]["cal"]["ap"] - rows[wc]["cal"]["ap"]
        diffs[f"{pid}|rare_num"] = rows[nc]["cal"]["rare_hit"] - rows[wc]["cal"]["rare_hit"]
    boot = cluster_boot(diffs, clusters_keep, np.random.default_rng(seed))
    den = float(rare_pos.sum())
    out: dict[str, dict] = {}
    for pid, (wc, nc) in pairs.items():
        w, n = rows[wc], rows[nc]
        arms = {"W_cal": arm_summary(w["cal"]), "N_cal": arm_summary(n["cal"]), "W_raw": arm_summary(w["raw"]), "N_raw": arm_summary(n["raw"])}
        blk: dict = {"n_rows_with_positives": int(len(rare_pos)), "n_rare_positives": int(den), "n_dead": {"weighted": w["n_dead"], "twin": n["n_dead"]}, "arms": arms}
        blk["delta_map"] = interval(diffs[f"{pid}|map"].mean(), boot[f"{pid}|map"])
        if den > 0:
            with np.errstate(divide="ignore", invalid="ignore"):
                rb = boot[f"{pid}|rare_num"] / boot["rare_den"]
            ok = np.isfinite(rb)
            blk["delta_rare"] = interval(diffs[f"{pid}|rare_num"].sum() / den, rb[ok])
            blk["delta_rare"]["n_undefined_replicates"] = int((~ok).sum())
        else:
            blk["delta_rare"] = None
        raw_rare = None if arms["W_raw"]["rare_tercile_recall_at_k"] is None else arms["N_raw"]["rare_tercile_recall_at_k"] - arms["W_raw"]["rare_tercile_recall_at_k"]
        blk["delta_raw"] = {"map_at_k": float((n["raw"]["ap"] - w["raw"]["ap"]).mean()), "rare_tercile_recall_at_k": raw_rare}
        out[pid] = blk
    return out


# ---- inputs ----------------------------------------------------------------------------------------------------


class MissingCell(Exception):
    pass


class ArrayReader:
    """Reads prediction arrays with capsel_draws.load, records their content hashes, refuses a cell whose content
    changes between two reads, and checks that every cell carries the same labels."""

    def __init__(self, root: Path) -> None:
        self.root = root
        self.inputs: dict[str, str] = {}
        self.y_te: np.ndarray | None = None
        self.y_va: np.ndarray | None = None

    def get(self, arm: str, cap: str, draw: str, t: int) -> dict:
        name = cell_name((arm, cap, t), draw)
        d = self.root / config_name(arm, cap, draw) / f"T{t}"
        if not (d / "predictions.npz").is_file():
            raise MissingCell(name)
        a = load(d)
        prev = self.inputs.setdefault(name, a["content_sha256"])
        if prev != a["content_sha256"]:
            raise SystemExit(f"refused: {name} changed between two reads ({prev[:12]} -> {a['content_sha256'][:12]})")
        if self.y_te is None:
            self.y_te, self.y_va = a["Y_te"], a["Y_va"]
        elif not (np.array_equal(a["Y_te"], self.y_te) and np.array_equal(a["Y_va"], self.y_va)):
            raise SystemExit(f"refused: {name} carries different labels from the first cell read")
        if a["p_te"].shape != a["Y_te"].shape or a["p_va"].shape != a["Y_va"].shape:
            raise SystemExit(f"refused: {name} scores and labels differ in shape")
        return a


def check_run_meta(root: Path, config: str, checkpoints: list[int]) -> None:
    """The selection domain must be the whole run: the config's run_meta.json lists exactly these checkpoints."""
    p = root / config / "run_meta.json"
    if not p.is_file():
        raise SystemExit(f"refused: {config}/run_meta.json is missing")
    got = json.loads(p.read_text(encoding="utf-8")).get("checkpoints")
    if got is None or [int(x) for x in got] != list(checkpoints):
        raise SystemExit(f"refused: {config}/run_meta.json lists checkpoints {got}, the analysis was given {list(checkpoints)} (see --checkpoints)")


def load_prior(meta_path: Path) -> np.ndarray:
    pm = json.loads(meta_path.read_text(encoding="utf-8"))
    return np.array([d["n_pos"] for d in pm["per_label"]], dtype=np.float64) / float(pm["n_train"])


def _sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ---- analysis --------------------------------------------------------------------------------------------------


def analyse(setting: str, arrays: Path, prior_meta: Path, customer_ids: Path | None, k: int, checkpoints: list[int], eps_map: float, eps_rare: float | None, draws: list[str], selection_only: bool = False) -> dict:
    """The whole analysis of one setting, without the plan guard and provenance (added by main).

    ``selection_only`` stops after the selection on the validation rows of the full-data fits and returns, besides
    the selection, the configurations the draws must train (each arm's own selections and the twin at the weighted
    arms' configurations): no test row is scored. It lets a slow setting train its draws at the selected
    configurations only.
    """
    checkpoints = sorted(int(t) for t in checkpoints)
    if B60_CHECKPOINT not in checkpoints:
        raise SystemExit(f"refused: checkpoint {B60_CHECKPOINT} (budget B60) is not among {checkpoints}")
    prior = load_prior(prior_meta)
    L = len(prior)
    rare = rare_tercile_mask(prior)
    k_eff = min(k, L)
    reader = ArrayReader(arrays)
    result: dict = {
        "setting": setting,
        "spec_version": SPEC_VERSION,
        "rules": RULES,
        "k": {"requested": k, "effective": k_eff, "n_labels": L},
        "eps": {"map_at_k": eps_map, "rare_tercile_recall_at_k": eps_rare},
        "arms": {"weighted": list(WEIGHTED), "twin": TWIN},
        "caps": list(CAP_TAGS),
        "checkpoints": checkpoints,
        "draws": list(draws),
        "rare_tercile_labels": [int(j) for j in np.flatnonzero(rare)],
    }

    # selection on the full-data fits
    sel: dict[str, dict] = {}
    for arm in ARMS:
        vals: dict[tuple[str, int], float] = {}
        n_va = None
        for cap in CAP_TAGS:
            check_run_meta(arrays, config_name(arm, cap, "full"), checkpoints)
            for t in checkpoints:
                try:
                    a = reader.get(arm, cap, "full", t)
                except MissingCell as e:
                    raise SystemExit(f"refused: full-data cell {e} is missing; the selection needs every cell") from e
                vals[(cap, t)] = map_at_k(a["Y_va"], a["p_va"], k_eff)
                n_va = int((a["Y_va"].sum(1) > 0).sum())
                del a
        sel[arm] = {
            "validation_raw_map_at_k": {cap: {str(t): float(vals[(cap, t)]) for t in checkpoints} for cap in CAP_TAGS},
            "n_validation_rows_with_positives": n_va,
            "B60": select({c: v for c, v in vals.items() if c[1] == B60_CHECKPOINT}),
            "Bstar": select(vals),
        }
        _log(f"selection {arm}: B60 cap {sel[arm]['B60']['cap']} T{sel[arm]['B60']['checkpoint']}; Bstar cap {sel[arm]['Bstar']['cap']} T{sel[arm]['Bstar']['checkpoint']}")
    result["selection"] = sel

    # the compared cells
    def cell_of(arm: str, budget: str) -> tuple[str, str, int]:
        s = sel[arm][budget]
        return (arm, s["cap"], s["checkpoint"])

    pairs_plan: dict[str, dict[str, dict[str, tuple]]] = {}
    for budget in BUDGETS:
        pairs_plan[budget] = {}
        for arm in WEIGHTED:
            wc = cell_of(arm, budget)
            pairs_plan[budget][arm] = {"own": (wc, cell_of(TWIN, budget)), "same_config": (wc, (TWIN, wc[1], wc[2]))}
    pid_of = {pair: f"{pair[0][0]}/c{pair[0][1]}/T{pair[0][2]}|{pair[1][0]}/c{pair[1][1]}/T{pair[1][2]}" for b in pairs_plan.values() for a in b.values() for pair in a.values()}
    unique_pairs = {pid: pair for pair, pid in pid_of.items()}
    cells = sorted({c for pair in unique_pairs.values() for c in pair}, key=lambda c: (ARMS.index(c[0]), CAP_TAGS.index(c[1]), c[2]))
    result["compared_cells"] = {
        b: {a: {cmp: {"weighted": cell_name(pair[0], "{draw}"), "twin": cell_name(pair[1], "{draw}")} for cmp, pair in pairs_plan[b][a].items()} for a in WEIGHTED} for b in BUDGETS
    }
    if selection_only:
        result["configs_for_draws"] = sorted({f"fx_{arm}_c{cap}" for arm, cap, _t in cells}, key=lambda c: (ARMS.index(c.split("_")[1]), CAP_TAGS.index(c.split("_c", 1)[1])))
        result["note"] = "selection only: validation rows of the full-data fits; no test row was scored"
        return result

    # clusters of the test rows with at least one positive
    assert reader.y_te is not None
    n_te = len(reader.y_te)
    keep = reader.y_te.sum(1) > 0
    if customer_ids is not None:
        cl = np.load(customer_ids)["te_ncodpers"]
        if len(cl) != n_te:
            raise SystemExit(f"refused: {len(cl)} customer ids for {n_te} test rows")
        unit = "customer (te_ncodpers)"
    else:
        cl = np.arange(n_te)
        unit = "row"
    clusters_keep = cl[keep]

    # every draw and the full-data reference
    per_draw: dict[str, dict] = {}
    missing: list[str] = []
    for draw in ["full", *draws]:
        rows: dict = {}
        for c in cells:
            try:
                a = reader.get(c[0], c[1], draw, c[2])
            except MissingCell as e:
                if draw == "full":
                    raise SystemExit(f"refused: full-data cell {e} is missing") from e
                missing.append(str(e))
                _log(f"{draw}: {e} missing")
                continue
            rows[c] = evaluate_cell(a, prior, rare, k_eff)
            del a
        pairs_here = {pid: pair for pid, pair in unique_pairs.items() if pair[0] in rows and pair[1] in rows}
        blocks = compare_pairs(rows, pairs_here, clusters_keep)
        out: dict = {}
        for budget in BUDGETS:
            for arm in WEIGHTED:
                for cmp, pair in pairs_plan[budget][arm].items():
                    pid = pid_of[pair]
                    if pid in blocks:
                        blk = dict(blocks[pid], weighted=cell_name(pair[0], draw), twin=cell_name(pair[1], draw))
                        out.setdefault(budget, {}).setdefault(arm, {})[cmp] = blk
        per_draw[draw] = out
        pts = [f"{b}/{a}/{c} {out[b][a][c]['delta_map']['point']:+.5f}" for b in out for a in out[b] for c in out[b][a]]
        _log(f"{draw}: delta MAP@{k_eff} " + "; ".join(pts))
        del rows

    result["full_data_reference"] = {"note": "full-data fits: a reference, not a draw; not part of any decision", **per_draw.pop("full")}
    result["per_draw"] = per_draw
    result["missing_cells"] = missing

    # decisions over the draws
    summaries: dict = {}
    agreement: dict = {}
    decisions: list[dict] = []
    for budget in BUDGETS:
        for arm in WEIGHTED:
            for cmp in COMPARISONS:
                blocks_by_draw = {d: per_draw[d][budget][arm][cmp] for d in draws if cmp in per_draw.get(d, {}).get(budget, {}).get(arm, {})}
                sm: dict = {}
                for metric, key in METRICS.items():
                    eps = eps_map if metric == "map_at_k" else eps_rare
                    pd = {int(d[1:]): blk for d, blk in blocks_by_draw.items() if blk[key] is not None}
                    sm[metric] = summary(pd, key, eps)
                    decisions.append({"budget": budget, "arm": arm, "comparison": cmp, "metric": metric, "eps": eps, "n_draws": len(pd), "category": sm[metric]["decision"]["category"]})
                summaries.setdefault(budget, {}).setdefault(arm, {})[cmp] = sm
                sa: dict = {}
                for d, blk in blocks_by_draw.items():
                    if blk["delta_rare"] is None:
                        continue
                    sm_, sr_ = int(np.sign(blk["delta_map"]["point"])), int(np.sign(blk["delta_rare"]["point"]))
                    sa[d] = {"sign_map": sm_, "sign_rare": sr_, "agree": sm_ == sr_}
                agreement.setdefault(budget, {}).setdefault(arm, {})[cmp] = {"per_draw": sa, "n_agree": sum(v["agree"] for v in sa.values()), "n_draws": len(sa)}
    result["summaries"] = summaries
    result["sign_agreement"] = agreement
    result["decisions"] = decisions

    y_hash = hashlib.sha256(reader.y_te.tobytes() + reader.y_va.tobytes()).hexdigest()  # type: ignore[union-attr]
    result["inputs"] = {
        "arrays_content_sha256": dict(sorted(reader.inputs.items())),
        "labels_sha256": y_hash,
        "prior_meta": {"file": f"{prior_meta.parent.name}/{prior_meta.name}", "sha256": _sha256_file(prior_meta)},
        "customer_ids": None if customer_ids is None else {"file": customer_ids.name, "sha256": _sha256_file(customer_ids)},
    }
    result["bootstrap"] = {"B": B_BOOT, "seed": BOOT_SEED, "unit": unit, "n_clusters": int(len(np.unique(clusters_keep))), "paired": True}
    return result


def console_summary(result: dict) -> None:
    for arm in ARMS:
        s = result["selection"][arm]
        _log(f"{arm}: B60 = cap {s['B60']['cap']} T{s['B60']['checkpoint']} (val {s['B60']['validation_raw_map_at_k']:.4f}); "
             f"Bstar = cap {s['Bstar']['cap']} T{s['Bstar']['checkpoint']} (val {s['Bstar']['validation_raw_map_at_k']:.4f})")
    for budget in BUDGETS:
        for arm in WEIGHTED:
            for cmp in COMPARISONS:
                sm = result["summaries"][budget][arm][cmp]
                ag = result["sign_agreement"][budget][arm][cmp]
                _log(f"{budget:5s} {arm:2s} {cmp:11s} MAP: {sm['map_at_k']['decision']['category']} | rare: "
                     f"{sm['rare_tercile_recall_at_k']['decision']['category']} | signs agree {ag['n_agree']}/{ag['n_draws']}")


# ---- synthetic arrays (self-test and pytest) -------------------------------------------------------------------

# planted validation optimum per arm: quality baseline, planted cells, and exact-copy (tie) cells -> their source
_PLANT_WEIGHTED = {"base": 0.2, "best": {("5", 60): 0.8, ("2", 120): 1.4}, "alias": {("inf", 60): ("5", 60), ("0.7", 180): ("2", 120), ("inf", 120): ("2", 120)}}
_PLANT_TWIN_LEAD = {"base": 1.7, "best": {("0.3", 60): 2.3, ("1", 240): 2.9}, "alias": {("0.7", 60): ("0.3", 60), ("5", 240): ("1", 240), ("1", 300): ("1", 240)}}
EXPECTED_SELECTION = {
    "weighted": {"B60": ("5", 60), "Bstar": ("2", 120)},
    "twin_lead": {"B60": ("0.3", 60), "Bstar": ("1", 240)},
}


def _plant(scenario: str, arm: str) -> dict:
    return _PLANT_TWIN_LEAD if (scenario == "twin_lead" and arm == TWIN) else _PLANT_WEIGHTED


def write_synthetic(root: Path, scenario: str, checkpoints: list[int], draws: tuple[str, ...] = DRAWS_DEFAULT, n_va: int = 500, n_te: int = 700, L: int = 12, seed: int = 0, with_customer_ids: bool = True) -> Path | None:
    """Synthetic arrays in the spec layout. scenario 'twin_lead': the twin ranks better than both weighted arms in
    every cell; 'null': all three arms share the same noise and the weighted arms differ from the twin only by a
    per-label logit shift (ln w_j, plus 0.5 for w0), which the per-label calibrator undoes; 'noisy_null': the same
    quality in every arm, each arm with its own noise. Returns the customer-id file (clusters of about two rows) or
    None."""
    rng = np.random.default_rng(seed)
    pi = rng.permutation(np.geomspace(0.03, 0.35, L))
    y_va = (rng.random((n_va, L)) < pi).astype(np.int8)
    y_te = (rng.random((n_te, L)) < pi).astype(np.int8)
    lpi = np.log(pi) - np.log1p(-pi)
    ln_w = -lpi  # scale_pos_weight = n_neg / n_pos
    n_full = 10_000
    per_label = [{"label": f"y{j}", "n_pos": int(round(pi[j] * n_full)), "scale_pos_weight": float(np.exp(ln_w[j])), "fit_sec": 0.0} for j in range(L)]
    for arm in ARMS:
        pl = _plant(scenario, arm)
        for cap in CAP_TAGS:
            for draw in ("full", *draws):
                cfg = root / config_name(arm, cap, draw)
                meta = {"config": cfg.name, "arm": arm, "cap": cap, "draw": draw, "checkpoints": list(checkpoints), "n_train": n_full if draw == "full" else n_full // 2, "n_train_full": n_full, "per_label": per_label, "synthetic": True}
                for t in checkpoints:
                    src = pl["alias"].get((cap, t), (cap, t))
                    q = pl["best"].get(src, pl["base"])
                    noise_arm = TWIN if scenario == "null" else arm  # "noisy_null": own noise, same quality
                    r = np.random.default_rng(zlib.crc32(f"{noise_arm}|{src[0]}|{src[1]}|{draw}".encode()))
                    shift = 0.0 if arm == TWIN else ln_w + (0.5 if arm == "w0" else 0.0)
                    z_va = lpi + q * (2 * y_va - 1) + r.normal(0, 1, (n_va, L)) + shift
                    z_te = lpi + q * (2 * y_te - 1) + r.normal(0, 1, (n_te, L)) + shift
                    d = cfg / f"T{t}"
                    d.mkdir(parents=True, exist_ok=True)
                    np.savez(d / "predictions.npz", p_te=(1 / (1 + np.exp(-z_te))).astype(np.float32), p_va=(1 / (1 + np.exp(-z_va))).astype(np.float32), Y_te=y_te, Y_va=y_va)
                    (d / "run_meta.json").write_text(json.dumps({**meta, "checkpoint": t}), encoding="utf-8", newline="\n")
                (cfg / "run_meta.json").write_text(json.dumps(meta), encoding="utf-8", newline="\n")
    if not with_customer_ids:
        return None
    ids = root.parent / f"{root.name}_customer_ids" / "customer_ids_te.npz"
    ids.parent.mkdir(parents=True, exist_ok=True)
    np.savez(ids, te_ncodpers=rng.integers(0, n_te // 2, n_te).astype(np.int64))
    return ids


def analyse_synthetic(root: Path, ids: Path | None, checkpoints: list[int], eps_rare: float = 0.01) -> dict:
    return analyse(f"synthetic_{root.name}", root, root / config_name(TWIN, "inf", "full") / "run_meta.json", ids, 7, checkpoints, EPS_MAP, eps_rare, list(DRAWS_DEFAULT))


def run_synthetic(root: Path, scenario: str, checkpoints: list[int], eps_rare: float = 0.01, **kw) -> dict:
    return analyse_synthetic(root, write_synthetic(root, scenario, checkpoints, **kw), checkpoints, eps_rare)


def recategorize(result: dict, budget: str, arm: str, cmp: str, metric: str) -> str:
    """categorize() recomputed from the per-draw blocks, independently of summary()."""
    key = METRICS[metric]
    blks = [result["per_draw"][d][budget][arm][cmp][key] for d in result["draws"]]
    eps = result["eps"][metric]
    return categorize([b["point"] for b in blks], [b["ci95"] for b in blks], [b["ci90"] for b in blks], eps)["category"]


def hand_example() -> tuple[np.ndarray, np.ndarray, np.ndarray, int, float, float]:
    """(Y, scores, prior, K, MAP@K, rare-tercile recall@K) of a four-row example worked by hand.
    prior -> rare labels {3, 1}; row 2 has no positive and is dropped; row 3 has a three-way tie at 0.5 that the
    stable argsort breaks toward label 0. Hits of rare positives: row 0 one of one, row 1 zero of one, row 3 zero
    of two -> recall 1/4. AP@2: row 0 1, row 1 0.25, row 3 0.5 -> MAP 1.75/3."""
    prior = np.array([0.30, 0.02, 0.20, 0.01, 0.10, 0.05])
    y = np.array([[1, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 1], [0, 0, 0, 0, 0, 0], [0, 1, 1, 1, 0, 0]], dtype=np.int8)
    s = np.array([[0.9, 0.8, 0.1, 0.1, 0.1, 0.1], [0.1, 0.1, 0.1, 0.2, 0.9, 0.8], [0.1, 0.9, 0.1, 0.9, 0.1, 0.1], [0.5, 0.5, 0.9, 0.5, 0.1, 0.1]], dtype=np.float32)
    return y, s, prior, 2, 1.75 / 3, 0.25


def _guard_cases(tmp: Path) -> list[tuple[str, bool]]:
    """(case, refused) for the plan guard in a scratch git repository."""
    repo = tmp / "guard_repo"
    repo.mkdir()
    ident = ["-c", "user.name=selftest", "-c", "user.email=selftest@localhost", "-c", "commit.gpgsign=false"]
    _git(repo, "init", "-q")
    (repo / "README").write_text("x\n", encoding="utf-8", newline="\n")
    _git(repo, "add", "README")
    _git(repo, *ident, "commit", "-q", "-m", "init")
    out: list[tuple[str, bool]] = []

    def attempt(case: str) -> None:
        try:
            plan_guard(repo)
            out.append((case, False))
        except SystemExit:
            out.append((case, True))

    attempt("absent")
    (repo / "prereg").mkdir()
    (repo / PLAN).write_text("plan\n", encoding="utf-8", newline="\n")
    attempt("untracked")
    _git(repo, "add", PLAN)
    attempt("staged, not committed")
    _git(repo, *ident, "commit", "-q", "-m", "plan")
    attempt("committed")
    (repo / PLAN).write_text("plan, edited\n", encoding="utf-8", newline="\n")
    attempt("committed, then edited")
    return out


def selftest() -> None:
    """Synthetic arrays only, in a temporary directory: (a) selection and tie rule, (b) twin lead -> R1 and null ->
    R3/R5 as categorize gives, (c) the rare-tercile recall by hand, (d) bootstrap determinism, (e) the plan guard."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        # (a) tie rule on a constructed table
        vals = {("2", 120): 0.5, ("0.7", 180): 0.5, ("inf", 120): 0.5, ("5", 60): 0.4, ("0.3", 60): 0.3}
        s = select(vals)
        assert (s["cap"], s["checkpoint"]) == ("2", 120), s
        assert select({("inf", 60): 0.4, ("5", 60): 0.4})["cap"] == "5"
        # (a, b) twin lead, the default checkpoints 60..600
        ckpt = list(CHECKPOINTS_DEFAULT)
        res = run_synthetic(tmp / "lead", "twin_lead", ckpt)
        for arm in ARMS:
            exp = EXPECTED_SELECTION["twin_lead" if arm == TWIN else "weighted"]
            for budget in BUDGETS:
                got = (res["selection"][arm][budget]["cap"], res["selection"][arm][budget]["checkpoint"])
                assert got == exp[budget], (arm, budget, got, exp[budget])
                assert len(res["selection"][arm][budget]["tied_candidates"]) >= 2, (arm, budget)
        print("(a) selection picks the planted cells and applies the tie rule: OK")
        for budget in BUDGETS:
            for arm in WEIGHTED:
                for cmp in COMPARISONS:
                    cat = res["summaries"][budget][arm][cmp]["map_at_k"]["decision"]["category"]
                    assert cat.startswith("R1"), (budget, arm, cmp, cat)
                    assert cat == recategorize(res, budget, arm, cmp, "map_at_k")
        print("(b) planted twin lead -> R1 on MAP@K in all 8 cells: OK")
        # (b) nulls: the exact odds-shift null with six labels (K = min(7, L) = 6) and rows as clusters, and the
        # noisy null (same quality, own noise per arm) with customer clusters
        nul = run_synthetic(tmp / "null", "null", [60, 120, 180, 240, 300], L=6, with_customer_ids=False)
        assert nul["k"]["effective"] == 6 and nul["bootstrap"]["unit"] == "row"
        noisy = run_synthetic(tmp / "noisy", "noisy_null", [60, 120, 180, 240, 300])
        for r in (nul, noisy):
            for budget in BUDGETS:
                for arm in WEIGHTED:
                    for cmp in COMPARISONS:
                        for metric in METRICS:
                            cat = r["summaries"][budget][arm][cmp][metric]["decision"]["category"]
                            assert cat == recategorize(r, budget, arm, cmp, metric), (budget, arm, cmp, metric)
                            if metric == "map_at_k":
                                assert cat.startswith(("R3", "R5")), (r["setting"], budget, arm, cmp, cat)
        print("(b) planted nulls -> R3/R5 as categorize gives: OK")
        # (c) the rare-tercile recall by hand
        y, sc, prior, k, map_hand, rec_hand = hand_example()
        m = arm_summary(row_metrics_k(y, sc, rare_tercile_mask(prior), k))
        assert abs(m["rare_tercile_recall_at_k"] - rec_hand) < 1e-12 and abs(m["map_at_k"] - map_hand) < 1e-12, m
        assert abs(m["map_at_k"] - map_at_k(y, sc, k)) < 1e-12
        print("(c) rare-tercile recall and MAP@K match the hand computation: OK")
        # (d) determinism: the same arrays analysed a second time
        again = analyse_synthetic(tmp / "lead", tmp / "lead_customer_ids" / "customer_ids_te.npz", ckpt)
        assert json.dumps(again, sort_keys=True) == json.dumps(res, sort_keys=True)
        print("(d) two runs give identical output: OK")
        # (e) the plan guard
        cases = dict(_guard_cases(tmp))
        assert cases == {"absent": True, "untracked": True, "staged, not committed": True, "committed": False, "committed, then edited": True}, cases
        print("(e) guard refuses an absent or uncommitted plan and accepts a committed one: OK")
        # (f) selection only: the same selection as the full analysis, the configurations the draws need, no scoring
        so = analyse(f"synthetic_{(tmp / 'lead').name}", tmp / "lead", tmp / "lead" / config_name(TWIN, "inf", "full") / "run_meta.json",
                     tmp / "lead_customer_ids" / "customer_ids_te.npz", 7, ckpt, EPS_MAP, None, list(DRAWS_DEFAULT), selection_only=True)
        assert so["selection"] == res["selection"] and "per_draw" not in so and "full_data_reference" not in so
        compared = {cell.split("_{draw}")[0] for b in so["compared_cells"].values() for a in b.values() for p in a.values() for cell in p.values()}
        assert set(so["configs_for_draws"]) == compared, (so["configs_for_draws"], compared)
        print(f"(f) selection only: same selection, {len(so['configs_for_draws'])} configurations for the draws, no test row scored: OK")
    print("selftest OK")


# ---- command line ----------------------------------------------------------------------------------------------


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--setting", help="free name, e.g. santander_lgbm, santander_xgb, mulan_bibtex, mulan_corel16k")
    ap.add_argument("--arrays", type=Path, help="root holding the fx_* configs")
    ap.add_argument("--prior-meta", type=Path, default=None, help="full-data unweighted run_meta.json (default <arrays>/fx_n_cinf_full/run_meta.json)")
    ap.add_argument("--customer-ids", type=Path, default=None, help="npz with te_ncodpers (Santander); rows are the clusters when absent")
    ap.add_argument("--k", type=int, default=7, help="K of MAP@K and recall@K; min(K, L) is used")
    ap.add_argument("--checkpoints", default=",".join(str(t) for t in CHECKPOINTS_DEFAULT))
    ap.add_argument("--eps-map", type=float, default=EPS_MAP)
    ap.add_argument("--eps-rare", type=float, default=None, help="margin of the rare-tercile recall (fixed by the plan)")
    ap.add_argument("--draws", default=",".join(DRAWS_DEFAULT))
    ap.add_argument("--machine-code", default=None)
    ap.add_argument("--allow-uncommitted", action="store_true", help="smoke runs only; recorded in the provenance")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--selftest", action="store_true", help="synthetic arrays in a temporary directory; no plan needed")
    ap.add_argument("--selection-only", action="store_true", help="the selection and the configurations the draws need; no test row is scored")
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    needed = ("setting", "arrays", "machine_code", "out") if args.selection_only else ("setting", "arrays", "eps_rare", "machine_code", "out")
    absent = [f"--{f.replace('_', '-')}" for f in needed if getattr(args, f) is None]
    if absent:
        ap.error("required: " + ", ".join(absent))
    if args.setting.startswith("santander") and args.customer_ids is None:
        ap.error("Santander settings are resampled by customer: pass --customer-ids")
    draws = [d.strip() for d in args.draws.split(",") if d.strip()]
    if not draws or any(not (d.startswith("h") and d[1:].isdigit()) for d in draws):
        ap.error(f"--draws must be h<int> names, got {args.draws}")
    checkpoints = [int(t) for t in args.checkpoints.split(",") if t.strip()]
    now = datetime.now(UTC)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a", encoding="utf-8", newline="\n") as f:
        f.write(f"{now.isoformat()} setting={args.setting} out={args.out.name} eps_map={args.eps_map} eps_rare={args.eps_rare}\n")
    plan = plan_guard()  # before any array is read
    prov = provenance(args.machine_code, args.allow_uncommitted, plan=PLAN)
    prior_meta = args.prior_meta or args.arrays / config_name(TWIN, "inf", "full") / "run_meta.json"
    result = analyse(args.setting, args.arrays, prior_meta, args.customer_ids, args.k, checkpoints, args.eps_map, args.eps_rare, draws, selection_only=args.selection_only)
    result["plan"] = plan
    result["provenance"] = prov
    result["generated_at"] = now.isoformat()
    atomic_write_json(args.out, result)
    if args.selection_only:
        _log("configurations the draws need: " + ", ".join(result["configs_for_draws"]))
    else:
        console_summary(result)
    _log(f"wrote {args.out}")


if __name__ == "__main__":
    main()
