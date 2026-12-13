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
Secondary metrics (descriptive; no decision), on the same calibrated arms and test rows: MAP@3/5/10 (k capped at L),
  NDCG@K, P@K and PSP@K (tail_utility.propensity / row_prec_psp); per-draw point differences twin - weighted, their
  min / median / max, positive / negative counts and sign agreement with the draw's MAP@K difference. No intervals.
Fixed-cell mode (--fixed, a setting without selection such as Instacart): arm=config templates with {draw}; no
  selection, no full-data requirement, one budget "fixed", every weighted arm given against the twin ("own"); the
  full-data reference only with --fixed-reference (per arm a config name under --arrays or a directory path, recorded
  as parent/name); --flat-layout reads <arrays>/<config>/predictions.npz, otherwise
  <arrays>/<config>/T<--fixed-checkpoint>/predictions.npz; --prior-meta is required. Everything else as above.

Usage:
  python code/factorial_analysis.py --selftest
  python code/factorial_analysis.py --setting santander_lgbm --arrays <root> --customer-ids <customer_ids_te.npz>
      --eps-rare <eps> --machine-code A --out <dir>/santander_lgbm_factorial.json
  (Santander XGBoost: --checkpoints 60,120,180,240,300; MULAN: no --customer-ids, rows are the clusters)
  python code/factorial_analysis.py --setting instacart --arrays <draws root> --prior-meta <I>/outputs_matched_pair/unweighted/run_meta.json
      --fixed "w0=fx_w0_cinf_{draw},n=fx_n_cinf_{draw}" --flat-layout
      --fixed-reference "w0=<I>/outputs_capsel_draws/weighted_bfa0,n=<I>/outputs_matched_pair/unweighted"
      --eps-rare <eps> --machine-code A --out <dir>/instacart_factorial.json
  PREREG_v5 (--plan prereg/PREREG_v5_factorial.md: guarded, recorded and logged instead of PREREG_v4): bookmarks as a
  MULAN setting (--setting mulan_bookmarks), and Instacart with both weighted arms,
      --fixed "w=fx_w_cinf_{draw},w0=fx_w0_cinf_{draw},n=fx_n_cinf_{draw}" --flat-layout
      --fixed-reference "w=<I>/outputs_matched_pair/weighted,w0=<I>/outputs_capsel_draws/weighted_bfa0,n=<I>/outputs_matched_pair/unweighted"
  PREREG_v6 (--plan prereg/PREREG_v6_factorial.md): the milder weight, fx_wh_* and fx_w0h_* in their own root playing
  W and W0 against PREREG_v4's twin fx_n_* in PREREG_v4's root (recorded as arm_configs / arrays_roots),
      --setting santander_lgbm_mild --arrays <v6 root> --twin-arrays <v4 root> --arms wh,w0h --customer-ids <ids> ...
      --setting mulan_corel5k_mild --arrays <v6 root>/corel5k --twin-arrays <v4 root>/corel5k --arms wh,w0h ...
  and Instacart's W0 against N0, the twin started at the same point (fixed mode, one root, no full-data reference),
      --setting instacart_n0 --arrays <draws root> --prior-meta <I>/outputs_matched_pair/unweighted/run_meta.json
      --fixed "w0=fx_w0_cinf_{draw},n=fx_n0_cinf_{draw}" --flat-layout
"""

from __future__ import annotations

import argparse
import datetime as _datetime_module
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import zlib
from collections.abc import Callable
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

UTC = timezone.utc  # datetime.UTC needs 3.11; CI also runs 3.10
if not hasattr(_datetime_module, "UTC"):  # tail_utility imports datetime.UTC (3.11+); give 3.10 the same object
    _datetime_module.UTC = timezone.utc  # type: ignore[attr-defined]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import capsel_draws  # noqa: E402
from capsel_draws import calibrate, categorize, load, summary  # noqa: E402
from nonseparable_repair import B_BOOT, cluster_boot  # noqa: E402
from run_experiment import _row_ap, atomic_write_json, map_at_k  # noqa: E402
from run_provenance import provenance  # noqa: E402
from tail_utility import A_PROP, B_PROP, propensity, row_prec_psp  # noqa: E402

ROOT = HERE.parent
SPEC_VERSION = "FACTORIAL_SPEC 2026-09-24"
PLAN = "prereg/PREREG_v4_factorial.md"
PLAN_V5 = "prereg/PREREG_v5_factorial.md"  # the extensions (bookmarks; Instacart's W): --plan, recorded instead of PLAN
PLAN_V6 = "prereg/PREREG_v6_factorial.md"  # the milder weight (--arms wh,w0h --twin-arrays) and Instacart's N0 (fixed mode)
PLAN_V8 = "prereg/PREREG_v8_factorial.md"  # the four benchmarks' N0 at W0's registered cells (fixed mode, the twin in its own root)
PLAN_V9 = "prereg/PREREG_v9_factorial.md"  # Santander LightGBM's N0 at W0's registered cells (fixed mode, the twin in its own root, customer clusters)
PLAN_V11 = "prereg/PREREG_v11_crossed.md"  # N0 tuned like the other arms (selection mode, --roles/--role-arrays); Instacart's capped cell and the fixed-cell contrasts (fixed mode)
PLAN_V12 = "prereg/PREREG_v12_folds.md"  # bookmarks' N0 (selection mode, --roles) and Santander's disjoint folds (fixed mode, draws k0..k4)
PLAN_V13 = "prereg/PREREG_v13_halves.md"  # the four benchmarks on two complementary halves (fixed mode, draws k0, k1)
PLAN_V15 = "prereg/PREREG_v15_seed.md"  # the registered cells under a second learner seed (fixed mode, --flat-layout, the cell's T directory in the template)
PLANS = (PLAN, PLAN_V5, PLAN_V6, PLAN_V8, PLAN_V9, PLAN_V11, PLAN_V12, PLAN_V13, PLAN_V15)
V11_ROLE_ARMS = ("w", "w0", "n", "n0")  # --roles: the configuration arms a role may be played by under PREREG_v11
V6_ARMS = ("wh", "w0h")  # --arms: the configuration arms that play the roles w and w0 under PREREG_v6
LOG =ROOT / "artifacts" / "results" / "factorial_invocations.log"  # every invocation, appended before any check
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
SECONDARY_MAP_KS = (3, 5, 10)
SECONDARY = ("map_at_3", "map_at_5", "map_at_10", "ndcg_at_k", "p_at_k", "psp_at_k")
FIXED_BUDGET = "fixed"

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
    "secondary_metrics": "descriptive; no decision. MAP@k for k in {3, 5, 10} (k capped at L), NDCG@K, P@K and PSP@K "
    "(the normalized propensity-scored precision of Jain et al. 2016: tail_utility.propensity and row_prec_psp, "
    "propensities from n_pos and n_train of the prior meta), K = the effective K, on the same calibrated arms and "
    "test rows (at least one positive) as the primary metrics. Per draw the point difference twin minus weighted; "
    "over the draws min / median / max, the numbers of positive and negative draws and of draws whose sign "
    "(np.sign) agrees with that draw's MAP@K difference. No bootstrap, interval, category or margin.",
}
RULE_FIXED = ("fixed cells, no selection: every weighted arm given against the twin arm given ('own' only), budget "
              "'fixed'; config templates with {draw} replaced by h0..h4; the full-data reference only from "
              "--fixed-reference")


def _log(msg: str) -> None:
    print(f"[{datetime.now(UTC).strftime('%H:%M:%S')}] {msg}", flush=True)


# ---- plan guard ------------------------------------------------------------------------------------------------


def _git(repo: Path, *args: str) -> str:
    try:
        return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        raise SystemExit(f"refused: git {' '.join(args)} failed in {repo}: {e}") from e


def plan_guard(repo: Path = ROOT, plan: str = PLAN) -> dict:
    """The factorial may be analysed only after its plan is registered: the plan (PLAN, or PLAN_V5 for the PREREG_v5
    extensions) must exist, have a commit (git log -1 -- plan) and carry no uncommitted change. Returns the plan path,
    its commit and the file's SHA-256."""
    path = repo / plan
    if not path.is_file():
        raise SystemExit(f"refused: {plan} does not exist; the factorial may not be analysed before its plan is registered")
    commit = _git(repo, "log", "-1", "--format=%H", "--", plan)
    if not commit:
        raise SystemExit(f"refused: {plan} is not committed (git log -1 -- {plan} is empty)")
    if _git(repo, "status", "--porcelain", "--", plan):
        raise SystemExit(f"refused: {plan} has uncommitted changes")
    return {"path": plan, "commit": commit, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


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
    """capsel_draws.row_metrics (AP@K, rare-tercile hits and positives, NDCG@K, P@K) at any K."""
    keep = y.sum(1) > 0
    y, s = y[keep], s[keep]
    idx = np.argsort(-s, axis=1, kind="stable")[:, :k]
    rel = np.take_along_axis(y, idx, 1).astype(np.float64)
    npos = y.sum(1).astype(np.float64)
    prec = np.cumsum(rel, 1) / np.arange(1, k + 1)
    disc = 1.0 / np.log2(np.arange(2, k + 2))
    idcg = np.cumsum(disc)[np.minimum(npos, k).astype(int) - 1]
    return {
        "ap": (prec * rel).sum(1) / np.minimum(npos, k),
        "rare_hit": (rel * rare[idx]).sum(1),
        "rare_pos": (y * rare[None, :]).sum(1).astype(np.float64),
        "ndcg": (rel * disc).sum(1) / idcg,
        "p": rel.sum(1) / k,
    }


def row_metrics_k(y: np.ndarray, s: np.ndarray, rare: np.ndarray, k: int) -> dict[str, np.ndarray]:
    """At K = 7 the registered capsel_draws.row_metrics itself; otherwise the same definition at K."""
    if k == capsel_draws.K:
        m = capsel_draws.row_metrics(y, s, rare)
        return {key: m[key] for key in ("ap", "rare_hit", "rare_pos", "ndcg", "p")}
    return _row_metrics_general(y, s, rare, k)


def secondary_row_metrics(y: np.ndarray, s: np.ndarray, inv_prop: np.ndarray, k: int, prim: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    """Per-row descriptive metrics on the rows with at least one positive: AP@k (run_experiment._row_ap) for k in
    SECONDARY_MAP_KS capped at L, NDCG@K (from row_metrics_k, passed as prim), and P@K and normalized PSP@K
    (tail_utility.row_prec_psp)."""
    L = y.shape[1]
    out = {f"map_at_{kk}": _row_ap(y, s, min(kk, L)) for kk in SECONDARY_MAP_KS}
    out["ndcg_at_k"] = prim["ndcg"]
    out["p_at_k"], out["psp_at_k"] = row_prec_psp(y, s, inv_prop, np.flatnonzero(y.sum(1) > 0), k)
    return out


def secondary_k(k: int, L: int) -> dict[str, int]:
    return {**{f"map_at_{kk}": min(kk, L) for kk in SECONDARY_MAP_KS}, "ndcg_at_k": k, "p_at_k": k, "psp_at_k": k}


def secondary_summary(blocks_by_draw: dict[str, dict]) -> dict:
    """Over the draws, per descriptive metric: the point differences (twin minus weighted), min / median / max, the
    numbers of positive and negative draws and of draws whose sign agrees with the draw's MAP@K difference."""
    out: dict = {}
    for m in SECONDARY:
        per = {d: b["secondary_metrics"][m]["delta"] for d, b in blocks_by_draw.items() if "secondary_metrics" in b}
        v = np.array(list(per.values()), dtype=np.float64)
        agree = sum(int(np.sign(x)) == int(np.sign(blocks_by_draw[d]["delta_map"]["point"])) for d, x in per.items())
        out[m] = {
            "per_draw": per,
            "n_draws": len(per),
            "min": float(v.min()) if len(v) else None,
            "median": float(np.median(v)) if len(v) else None,
            "max": float(v.max()) if len(v) else None,
            "n_positive": int((v > 0).sum()),
            "n_negative": int((v < 0).sum()),
            "n_sign_agrees_with_map": int(agree),
        }
    return out


def arm_summary(m: dict[str, np.ndarray]) -> dict:
    rp = float(m["rare_pos"].sum())
    return {"map_at_k": float(m["ap"].mean()), "rare_tercile_recall_at_k": (float(m["rare_hit"].sum()) / rp) if rp > 0 else None}


def interval(point: float, boot: np.ndarray) -> dict:
    """The interval block of capsel_draws.compare."""
    return {"point": float(point), "boot_se": float(boot.std(ddof=1)), "ci95": [float(np.quantile(boot, 0.025)), float(np.quantile(boot, 0.975))], "ci90": [float(np.quantile(boot, 0.05)), float(np.quantile(boot, 0.95))]}


def evaluate_cell(arm: dict, prior: np.ndarray, rare: np.ndarray, k: int, inv_prop: np.ndarray | None = None) -> dict:
    """Deployment protocol of capsel_draws.compare for one arm: calibrate on the validation rows, score the test rows.
    With inv_prop, also the descriptive secondary metrics of the calibrated scores ("sec")."""
    cal, n_dead = calibrate(arm["p_va"], arm["Y_va"], arm["p_te"], prior)
    out = {"cal": row_metrics_k(arm["Y_te"], cal, rare, k), "raw": row_metrics_k(arm["Y_te"], arm["p_te"], rare, k), "n_dead": n_dead}
    if inv_prop is not None:
        out["sec"] = secondary_row_metrics(arm["Y_te"], cal, inv_prop, k, out["cal"])
    return out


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
        if "sec" in w and "sec" in n:  # descriptive; no decision
            blk["secondary_metrics"] = {m: {"weighted": float(w["sec"][m].mean()), "twin": float(n["sec"][m].mean()), "delta": float((n["sec"][m] - w["sec"][m]).mean())} for m in SECONDARY}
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
        return self.get_dir(cell_name((arm, cap, t), draw), self.root / config_name(arm, cap, draw) / f"T{t}")

    def get_dir(self, name: str, d: Path) -> dict:
        """The arrays of directory d (holding predictions.npz), recorded under name."""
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


RUN_SETTINGS = ("versions", "omp_num_threads", "machine_code", "lgbm_num_threads", "n_jobs")


def _run_settings(meta: dict) -> dict:
    """The library versions and thread settings a run_meta.json records (None where it records nothing)."""
    prov = meta.get("provenance") or {}
    timings = meta.get("timings") or {}
    return {"versions": prov.get("versions"), "omp_num_threads": prov.get("omp_num_threads"), "machine_code": prov.get("machine_code"),
            "lgbm_num_threads": timings.get("lgbm_num_threads"), "n_jobs": timings.get("n_jobs")}


def run_meta_check(roots: dict[str, Path], names: dict[str, str]) -> dict:
    """PREREG_v6 section 2 (a): the weighted arms must use the twin's library versions and thread settings. Compares
    each weighted role's full-data run_meta.json (every cap) with the twin's fx_n_cinf_full and reports every
    difference; nothing is refused (the plan says a mismatch is reported)."""
    twin_cfg = config_name(names[TWIN], "inf", "full")
    twin = _run_settings(json.loads((roots[TWIN] / twin_cfg / "run_meta.json").read_text(encoding="utf-8")))
    mismatches = []
    for arm in WEIGHTED:
        for cap in CAP_TAGS:
            cfg = config_name(names[arm], cap, "full")
            got = _run_settings(json.loads((roots[arm] / cfg / "run_meta.json").read_text(encoding="utf-8")))
            mismatches += [{"config": cfg, "field": f, "weighted": got[f], "twin": twin[f]} for f in RUN_SETTINGS if got[f] != twin[f]]
    for m in mismatches:
        _log(f"run_meta check: {m['config']} {m['field']} {m['weighted']} differs from the twin's {m['twin']}")
    return {"fields": list(RUN_SETTINGS), "twin_reference": twin_cfg, "n_compared": len(WEIGHTED) * len(CAP_TAGS), "mismatches": mismatches}


def load_prior(meta_path: Path) -> np.ndarray:
    pm = json.loads(meta_path.read_text(encoding="utf-8"))
    return np.array([d["n_pos"] for d in pm["per_label"]], dtype=np.float64) / float(pm["n_train"])


def load_inv_propensity(meta_path: Path) -> tuple[np.ndarray, int]:
    """1 / propensity (tail_utility.propensity) from n_pos and n_train of the prior meta, and n_train."""
    pm = json.loads(meta_path.read_text(encoding="utf-8"))
    n_pos = np.array([d["n_pos"] for d in pm["per_label"]], dtype=np.float64)
    return 1.0 / propensity(n_pos, int(pm["n_train"])), int(pm["n_train"])


def _sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ---- analysis --------------------------------------------------------------------------------------------------


def analyse(setting: str, arrays: Path, prior_meta: Path, customer_ids: Path | None, k: int, checkpoints: list[int], eps_map: float, eps_rare: float | None, draws: list[str], selection_only: bool = False,
            arm_names: dict[str, str] | None = None, twin_arrays: Path | None = None, role_arrays: dict[str, Path] | None = None) -> dict:
    """The whole analysis of one setting, without the plan guard and provenance (added by main).

    ``selection_only`` stops after the selection on the validation rows of the full-data fits and returns, besides
    the selection, the configurations the draws must train (each arm's own selections and the twin at the weighted
    arms' configurations): no test row is scored. It lets a slow setting train its draws at the selected
    configurations only.

    PREREG_v6: ``arm_names`` maps a role (w, w0, n) to the arm of the configuration names that plays it (e.g.
    {"w": "wh", "w0": "w0h"}: fx_wh_c2_h0 plays W), and ``twin_arrays`` is the root the twin's configurations are read
    from (PREREG_v4's output root) while the weighted arms come from ``arrays``. Both are recorded in the output
    (roots as parent/name); every result stays keyed by role. Without them the analysis is PREREG_v4's, unchanged.

    PREREG_v11: ``role_arrays`` gives any role its own root (e.g. {"n": <N0 root>} with arm_names {"n": "n0"}: N0 plays
    the twin, selected by the same rule over its own full-data fits; or {"w0": <N0 root>} with {"w0": "n0"}: N0 against N).
    """
    names = {**{a: a for a in ARMS}, **(arm_names or {})}
    roots = {a: arrays for a in ARMS}
    if twin_arrays is not None:
        roots[TWIN] = twin_arrays
    if role_arrays:
        roots.update(role_arrays)

    def cfg_of(role: str, cap: str, draw: str) -> str:
        return config_name(names[role], cap, draw)

    def label(c: tuple[str, str, int], draw: str) -> str:
        return cell_name((names[c[0]], c[1], c[2]), draw)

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
    if arm_names or twin_arrays is not None or role_arrays:  # PREREG_v6/v11: who plays each role, and where each role's arrays are
        result["arm_configs"] = {a: f"fx_{names[a]}_c{{cap}}_{{draw}}" for a in ARMS}
        result["arrays_roots"] = {a: ref_label(str(roots[a])) for a in ARMS}
        result["run_meta_check"] = run_meta_check(roots, names)

    # selection on the full-data fits
    sel: dict[str, dict] = {}
    for arm in ARMS:
        vals: dict[tuple[str, int], float] = {}
        n_va = None
        for cap in CAP_TAGS:
            check_run_meta(roots[arm], cfg_of(arm, cap, "full"), checkpoints)
            for t in checkpoints:
                try:
                    a = reader.get_dir(label((arm, cap, t), "full"), roots[arm] / cfg_of(arm, cap, "full") / f"T{t}")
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
        b: {a: {cmp: {"weighted": label(pair[0], "{draw}"), "twin": label(pair[1], "{draw}")} for cmp, pair in pairs_plan[b][a].items()} for a in WEIGHTED} for b in BUDGETS
    }
    if selection_only:
        role_caps = sorted({(arm, cap) for arm, cap, _t in cells}, key=lambda rc: (ARMS.index(rc[0]), CAP_TAGS.index(rc[1])))
        result["configs_for_draws"] = [f"fx_{names[arm]}_c{cap}" for arm, cap in role_caps]
        result["note"] = "selection only: validation rows of the full-data fits; no test row was scored"
        return result

    def resolve(c: tuple, draw: str) -> tuple[str, Path]:
        return label(c, draw), roots[c[0]] / cfg_of(c[0], c[1], draw) / f"T{c[2]}"

    return _score(result, reader, pairs_plan, pid_of, cells, resolve, draws, True, prior, rare, k_eff, prior_meta, customer_ids, eps_map, eps_rare)


def _clusters(y_te: np.ndarray, customer_ids: Path | None) -> tuple[np.ndarray, str]:
    """Cluster ids of the test rows with at least one positive: customers from te_ncodpers, otherwise rows."""
    n_te = len(y_te)
    keep = y_te.sum(1) > 0
    if customer_ids is not None:
        cl = np.load(customer_ids)["te_ncodpers"]
        if len(cl) != n_te:
            raise SystemExit(f"refused: {len(cl)} customer ids for {n_te} test rows")
        return cl[keep], "customer (te_ncodpers)"
    return np.arange(n_te)[keep], "row"


def _score(result: dict, reader: ArrayReader, pairs_plan: dict, pid_of: dict, cells: list, resolve: Callable[[tuple, str], tuple[str, Path]], draws: list[str], with_reference: bool, prior: np.ndarray, rare: np.ndarray, k_eff: int, prior_meta: Path, customer_ids: Path | None, eps_map: float, eps_rare: float | None) -> dict:
    """Scoring shared by the selection and fixed modes: every draw (and the full-data reference when given) with
    the primary metrics, their bootstrap and decisions, and the descriptive secondary metrics.

    pairs_plan: {budget: {weighted arm: {comparison: (weighted cell, twin cell)}}}; resolve(cell, draw) gives the
    cell's recorded name and the directory holding its predictions.npz (draw "full" = the full-data reference)."""
    inv_prop, n_train = load_inv_propensity(prior_meta)
    unique_pairs = {pid: pair for pair, pid in pid_of.items()}
    clusters_keep: np.ndarray | None = None
    unit = None

    # every draw and the full-data reference
    per_draw: dict[str, dict] = {}
    missing: list[str] = []
    for draw in (["full"] if with_reference else []) + list(draws):
        rows: dict = {}
        for c in cells:
            name, d = resolve(c, draw)
            try:
                a = reader.get_dir(name, d)
            except MissingCell as e:
                if draw == "full":
                    raise SystemExit(f"refused: full-data cell {e} is missing") from e
                missing.append(str(e))
                _log(f"{draw}: {e} missing")
                continue
            rows[c] = evaluate_cell(a, prior, rare, k_eff, inv_prop)
            del a
        if rows and clusters_keep is None:
            clusters_keep, unit = _clusters(reader.y_te, customer_ids)  # type: ignore[arg-type]
        pairs_here = {pid: pair for pid, pair in unique_pairs.items() if pair[0] in rows and pair[1] in rows}
        blocks = compare_pairs(rows, pairs_here, clusters_keep)  # type: ignore[arg-type]
        out: dict = {}
        for budget, by_arm in pairs_plan.items():
            for arm, by_cmp in by_arm.items():
                for cmp, pair in by_cmp.items():
                    pid = pid_of[pair]
                    if pid in blocks:
                        blk = dict(blocks[pid], weighted=resolve(pair[0], draw)[0], twin=resolve(pair[1], draw)[0])
                        out.setdefault(budget, {}).setdefault(arm, {})[cmp] = blk
        per_draw[draw] = out
        pts = [f"{b}/{a}/{c} {out[b][a][c]['delta_map']['point']:+.5f}" for b in out for a in out[b] for c in out[b][a]]
        _log(f"{draw}: delta MAP@{k_eff} " + "; ".join(pts))
        del rows
    if clusters_keep is None:
        raise SystemExit("refused: no prediction arrays were found for any draw")

    if with_reference:
        result["full_data_reference"] = {"note": "full-data fits: a reference, not a draw; not part of any decision", **per_draw.pop("full")}
    else:
        result["full_data_reference"] = {"note": "not computed: no full-data reference was given"}
    result["per_draw"] = per_draw
    result["missing_cells"] = missing

    # decisions over the draws; descriptive secondary metrics beside them
    summaries: dict = {}
    agreement: dict = {}
    decisions: list[dict] = []
    secondary: dict = {}
    for budget, by_arm in pairs_plan.items():
        for arm, by_cmp in by_arm.items():
            for cmp in by_cmp:
                blocks_by_draw = {d: per_draw[d][budget][arm][cmp] for d in draws if cmp in per_draw.get(d, {}).get(budget, {}).get(arm, {})}
                secondary.setdefault(budget, {}).setdefault(arm, {})[cmp] = secondary_summary(blocks_by_draw)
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
    result["secondary_metrics"] = {
        "label": "descriptive; no decision",
        "k": secondary_k(k_eff, len(prior)),
        "propensity": {"source": "tail_utility.propensity / row_prec_psp", "A": A_PROP, "B": B_PROP, "n_train": n_train},
        "by_comparison": secondary,
    }

    y_hash = hashlib.sha256(reader.y_te.tobytes() + reader.y_va.tobytes()).hexdigest()  # type: ignore[union-attr]
    result["inputs"] = {
        "arrays_content_sha256": dict(sorted(reader.inputs.items())),
        "labels_sha256": y_hash,
        "prior_meta": {"file": f"{prior_meta.parent.name}/{prior_meta.name}", "sha256": _sha256_file(prior_meta)},
        "customer_ids": None if customer_ids is None else {"file": customer_ids.name, "sha256": _sha256_file(customer_ids)},
    }
    result["bootstrap"] = {"B": B_BOOT, "seed": BOOT_SEED, "unit": unit, "n_clusters": int(len(np.unique(clusters_keep))), "paired": True}
    return result


def is_path_ref(ref: str) -> bool:
    """A --fixed-reference value is a directory path (absolute, or containing a path separator) or a config name."""
    return Path(ref).is_absolute() or "/" in ref or "\\" in ref


def ref_label(ref: str) -> str:
    """The recorded name of a reference: the config name, or parent/name of a directory path (no machine path)."""
    if not is_path_ref(ref):
        return ref
    p = Path(ref)
    return f"{p.parent.name}/{p.name}"


def check_fixed(fixed: dict[str, str], reference: dict[str, str] | None, flat: bool, checkpoint: int | None) -> list[str]:
    """Validates the fixed-cell arguments; returns the weighted arms given, in the order of WEIGHTED."""
    unknown = sorted(set(fixed) - set(ARMS))
    if unknown:
        raise SystemExit(f"refused: --fixed names unknown arms {unknown} (arms: {', '.join(ARMS)})")
    weighted = [a for a in WEIGHTED if a in fixed]
    if TWIN not in fixed or not weighted:
        raise SystemExit(f"refused: --fixed needs the twin arm {TWIN} and at least one weighted arm ({', '.join(WEIGHTED)})")
    no_draw = [t for t in fixed.values() if "{draw}" not in t]
    if no_draw:
        raise SystemExit(f"refused: --fixed templates without {{draw}}: {no_draw}")
    if reference is not None and set(reference) != set(fixed):
        raise SystemExit(f"refused: --fixed-reference arms {sorted(reference)} differ from --fixed arms {sorted(fixed)}")
    if reference is not None and len({ref_label(r) for r in reference.values()}) != len(reference):
        raise SystemExit(f"refused: two --fixed-reference values record the same name: {sorted(ref_label(r) for r in reference.values())}")
    if not flat and checkpoint is None:
        raise SystemExit("refused: --fixed without --flat-layout needs --fixed-checkpoint")
    if flat and checkpoint is not None:
        raise SystemExit("refused: --flat-layout has no T<k> directory; drop --fixed-checkpoint")
    return weighted


def fixed_run_meta_check(cells: list, resolve: Callable[[tuple, str], tuple[str, Path]], draws: list[str]) -> dict:
    """Fixed mode (PREREG_v8 section 2): for every draw, compares each weighted cell's run_meta.json with the twin
    cell's (the checkpoint directory's file, else the configuration directory's; a cell without one is skipped, as in
    the earlier flat layouts) and reports every difference in library versions or thread settings; nothing is refused."""

    def settings_of(p: Path) -> dict | None:
        for d in (p, p.parent):
            f = d / "run_meta.json"
            if f.is_file():
                return _run_settings(json.loads(f.read_text(encoding="utf-8")))
        return None

    twin_cell, mismatches, compared = cells[-1], [], 0
    for draw in draws:
        twin = settings_of(resolve(twin_cell, draw)[1])
        if twin is None:
            continue
        for c in cells[:-1]:
            name, p = resolve(c, draw)
            got = settings_of(p)
            if got is None:
                continue
            compared += 1
            mismatches += [{"config": name, "field": f, "weighted": got[f], "twin": twin[f]} for f in RUN_SETTINGS if got[f] != twin[f]]
    for m in mismatches:
        _log(f"run_meta check: {m['config']} {m['field']} {m['weighted']} differs from the twin's {m['twin']}")
    return {"fields": list(RUN_SETTINGS), "n_compared": compared, "mismatches": mismatches}


def analyse_fixed(setting: str, arrays: Path, prior_meta: Path, customer_ids: Path | None, k: int, eps_map: float, eps_rare: float, draws: list[str], fixed: dict[str, str], reference: dict[str, str] | None = None, flat: bool = False, checkpoint: int | None = None) -> dict:
    """Fixed-cell mode for a setting without selection (Instacart): no selection and no full-data requirement; the
    only budget is "fixed" and the comparisons are every weighted arm given against the twin given ("own" only).

    fixed: {arm: config template with {draw}}, e.g. {"w0": "fx_w0_cinf_{draw}", "n": "fx_n_cinf_{draw}"};
    reference: {arm: config name under arrays, or a directory path (absolute, or containing a path separator) used as
    the config directory itself} of the full-data reference (skipped when None); a path is recorded as parent/name.
    flat: <config dir>/predictions.npz; otherwise <config dir>/T<checkpoint>/predictions.npz. Scoring, bootstrap,
    decisions and secondary metrics are those of the selection mode (_score)."""
    weighted = check_fixed(fixed, reference, flat, checkpoint)
    prior = load_prior(prior_meta)
    L = len(prior)
    rare = rare_tercile_mask(prior)
    k_eff = min(k, L)
    result: dict = {
        "setting": setting,
        "spec_version": SPEC_VERSION,
        "mode": "fixed",
        "rules": {**{key: v for key, v in RULES.items() if key not in ("selection", "tie")}, "fixed": RULE_FIXED},
        "k": {"requested": k, "effective": k_eff, "n_labels": L},
        "eps": {"map_at_k": eps_map, "rare_tercile_recall_at_k": eps_rare},
        "arms": {"weighted": weighted, "twin": TWIN},
        "fixed_cells": {a: ref_label(t) for a, t in fixed.items()},  # a path template is recorded as parent/name
        "fixed_reference": None if reference is None else {a: ref_label(r) for a, r in reference.items()},
        "layout": "flat" if flat else f"T{checkpoint}",
        "draws": list(draws),
        "rare_tercile_labels": [int(j) for j in np.flatnonzero(rare)],
    }

    def resolve(c: tuple, draw: str) -> tuple[str, Path]:
        if draw == "full" and reference is not None:
            ref = reference[c[0]]
            config, base = (ref_label(ref), Path(ref)) if is_path_ref(ref) else (ref, arrays / ref)
        else:
            tpl = c[1].replace("{draw}", draw)
            # PREREG_v8: a template with a path separator names the configuration directory itself (an arm in its own
            # root beside the other arm's, e.g. N0 beside PREREG_v4's W0); recorded as parent/name, no machine path
            config, base = (ref_label(tpl), Path(tpl)) if is_path_ref(tpl) else (tpl, arrays / tpl)
        return (config, base) if flat else (f"{config}/T{checkpoint}", base / f"T{checkpoint}")

    twin_cell = (TWIN, fixed[TWIN])
    pairs_plan = {FIXED_BUDGET: {a: {"own": ((a, fixed[a]), twin_cell)} for a in weighted}}
    pid_of = {pair: f"{pair[0][0]}={pair[0][1]}|{pair[1][0]}={pair[1][1]}" for by in pairs_plan[FIXED_BUDGET].values() for pair in by.values()}
    cells = [(a, fixed[a]) for a in weighted] + [twin_cell]
    result["run_meta_check"] = fixed_run_meta_check(cells, resolve, draws)  # PREREG_v8 section 2: differences reported, never refused
    result["compared_cells"] = {FIXED_BUDGET: {a: {"own": {"weighted": resolve(p[0], "{draw}")[0], "twin": resolve(p[1], "{draw}")[0]}} for a, by in pairs_plan[FIXED_BUDGET].items() for p in by.values()}}
    return _score(result, ArrayReader(arrays), pairs_plan, pid_of, cells, resolve, draws, reference is not None, prior, rare, k_eff, prior_meta, customer_ids, eps_map, eps_rare)


def console_summary(result: dict) -> None:
    for arm, s in result.get("selection", {}).items():
        _log(f"{arm}: B60 = cap {s['B60']['cap']} T{s['B60']['checkpoint']} (val {s['B60']['validation_raw_map_at_k']:.4f}); "
             f"Bstar = cap {s['Bstar']['cap']} T{s['Bstar']['checkpoint']} (val {s['Bstar']['validation_raw_map_at_k']:.4f})")
    for budget, by_arm in result["summaries"].items():
        for arm, by_cmp in by_arm.items():
            for cmp, sm in by_cmp.items():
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
    rng, pi, y_va, y_te = _synthetic_labels(seed, n_va, n_te, L)
    n_full = 10_000
    per_label = _synthetic_per_label(pi, n_full)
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
                    d = cfg / f"T{t}"
                    _synthetic_npz(d, y_va, y_te, pi, q, arm, f"{noise_arm}|{src[0]}|{src[1]}|{draw}")
                    (d / "run_meta.json").write_text(json.dumps({**meta, "checkpoint": t}), encoding="utf-8", newline="\n")
                (cfg / "run_meta.json").write_text(json.dumps(meta), encoding="utf-8", newline="\n")
    return _synthetic_customer_ids(rng, root, n_te) if with_customer_ids else None


def _synthetic_labels(seed: int, n_va: int, n_te: int, L: int) -> tuple[np.random.Generator, np.ndarray, np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    pi = rng.permutation(np.geomspace(0.03, 0.35, L))
    y_va = (rng.random((n_va, L)) < pi).astype(np.int8)
    y_te = (rng.random((n_te, L)) < pi).astype(np.int8)
    return rng, pi, y_va, y_te


def _synthetic_per_label(pi: np.ndarray, n_full: int) -> list[dict]:
    ln_w = -(np.log(pi) - np.log1p(-pi))  # scale_pos_weight = n_neg / n_pos
    return [{"label": f"y{j}", "n_pos": int(round(pi[j] * n_full)), "scale_pos_weight": float(np.exp(ln_w[j])), "fit_sec": 0.0} for j in range(len(pi))]


def _synthetic_npz(d: Path, y_va: np.ndarray, y_te: np.ndarray, pi: np.ndarray, q: float, arm: str, noise_key: str) -> None:
    """Scores logit(pi_j) + q (2y - 1) + N(0, 1) noise seeded by noise_key; the weighted arms add ln w_j (w0: + 0.5)."""
    lpi = np.log(pi) - np.log1p(-pi)
    ln_w = -lpi  # scale_pos_weight = n_neg / n_pos
    r = np.random.default_rng(zlib.crc32(noise_key.encode()))
    shift = 0.0 if arm == TWIN else ln_w + (0.5 if arm == "w0" else 0.0)
    z_va = lpi + q * (2 * y_va - 1) + r.normal(0, 1, y_va.shape) + shift
    z_te = lpi + q * (2 * y_te - 1) + r.normal(0, 1, y_te.shape) + shift
    d.mkdir(parents=True, exist_ok=True)
    np.savez(d / "predictions.npz", p_te=(1 / (1 + np.exp(-z_te))).astype(np.float32), p_va=(1 / (1 + np.exp(-z_va))).astype(np.float32), Y_te=y_te, Y_va=y_va)


def _synthetic_customer_ids(rng: np.random.Generator, root: Path, n_te: int) -> Path:
    ids = root.parent / f"{root.name}_customer_ids" / "customer_ids_te.npz"
    ids.parent.mkdir(parents=True, exist_ok=True)
    np.savez(ids, te_ncodpers=rng.integers(0, n_te // 2, n_te).astype(np.int64))
    return ids


FLAT_TEMPLATES = {arm: f"fx_{arm}_cinf_{{draw}}" for arm in ARMS}
FLAT_REFERENCE = {"w": "weighted", "w0": "weighted_bfa0", "n": "unweighted"}


def write_synthetic_flat(root: Path, scenario: str = "twin_lead", draws: tuple[str, ...] = DRAWS_DEFAULT, n_va: int = 500, n_te: int = 700, L: int = 12, seed: int = 0, with_customer_ids: bool = True) -> Path | None:
    """Synthetic arrays in the flat layout of the fixed mode: <root>/fx_{arm}_cinf_{draw}/predictions.npz for the
    draws and <root>/{weighted, weighted_bfa0, unweighted}/predictions.npz for the full-data reference, each with a
    run_meta.json (the prior meta is unweighted/run_meta.json). 'twin_lead': the twin ranks better than both weighted
    arms; 'null': shared noise, the weighted arms differ from the twin by the per-label logit shift only."""
    rng, pi, y_va, y_te = _synthetic_labels(seed, n_va, n_te, L)
    n_full = 10_000
    per_label = _synthetic_per_label(pi, n_full)
    for arm in ARMS:
        q = 2.3 if (scenario == "twin_lead" and arm == TWIN) else 0.8
        noise_arm = TWIN if scenario == "null" else arm
        for draw in ("full", *draws):
            config = FLAT_REFERENCE[arm] if draw == "full" else FLAT_TEMPLATES[arm].replace("{draw}", draw)
            _synthetic_npz(root / config, y_va, y_te, pi, q, arm, f"flat|{noise_arm}|{draw}")
            meta = {"config": config, "arm": arm, "draw": draw, "n_train": n_full if draw == "full" else n_full // 2, "n_train_full": n_full, "per_label": per_label, "synthetic": True}
            (root / config / "run_meta.json").write_text(json.dumps(meta), encoding="utf-8", newline="\n")
    return _synthetic_customer_ids(rng, root, n_te) if with_customer_ids else None


def analyse_synthetic_fixed(root: Path, ids: Path | None, arms: tuple[str, ...] = ("w0", "n"), with_reference: bool = True, eps_rare: float = 0.01) -> dict:
    fixed = {a: FLAT_TEMPLATES[a] for a in arms}
    reference = {a: FLAT_REFERENCE[a] for a in arms} if with_reference else None
    return analyse_fixed(f"synthetic_fixed_{root.name}", root, root / FLAT_REFERENCE[TWIN] / "run_meta.json", ids, 7, EPS_MAP, eps_rare, list(DRAWS_DEFAULT), fixed, reference, flat=True)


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


def hand_example_secondary() -> tuple[np.ndarray, np.ndarray, np.ndarray, int, dict[str, float]]:
    """(Y, scores, 1/propensity, K, expected) for the rows of hand_example at K = 3 with 1/propensity (1, 2, 1, 4, 1, 3).
    Stable orders: row 0 (0, 1, 2, ...), row 1 (4, 5, 3, 0, 1, 2), row 3 (2, 0, 1, 3, 4, 5); row 2 has no positive.
    AP@3: 1, 7/12, 5/9. AP@5 (and AP@10, capped at L = 6): 1, 7/12, 29/36. P@3: 2/3 each.
    NDCG@3: 1, (1/log2 3 + 1/2) / (1 + 1/log2 3), (1 + 1/2) / (1 + 1/log2 3 + 1/2).
    PSP@3: row 0 (1 + 2) / 3, row 1 (3 + 4) / 7, row 3 (1 + 2) / (4 + 2 + 1) = 3/7."""
    y, s, _, _, _, _ = hand_example()
    g = 1.0 / np.log2(3.0)
    expected = {
        "map_at_3": (1 + 7 / 12 + 5 / 9) / 3,
        "map_at_5": (1 + 7 / 12 + 29 / 36) / 3,
        "map_at_10": (1 + 7 / 12 + 29 / 36) / 3,
        "ndcg_at_k": (1 + (g + 0.5) / (1 + g) + 1.5 / (1 + g + 0.5)) / 3,
        "p_at_k": 2 / 3,
        "psp_at_k": (1 + 1 + 3 / 7) / 3,
    }
    return y, s, np.array([1.0, 2.0, 1.0, 4.0, 1.0, 3.0]), 3, expected


def _guard_cases(tmp: Path, plan: str = PLAN) -> list[tuple[str, bool]]:
    """(case, refused) for the plan guard of `plan` in a scratch git repository."""
    repo = tmp / ("guard_repo" if plan == PLAN else "guard_repo_" + Path(plan).stem)
    repo.mkdir()
    ident = ["-c", "user.name=selftest", "-c", "user.email=selftest@localhost", "-c", "commit.gpgsign=false"]
    _git(repo, "init", "-q")
    (repo / "README").write_text("x\n", encoding="utf-8", newline="\n")
    (repo / "prereg").mkdir()
    if plan != PLAN:  # another plan: PREREG_v4 is committed from the start and must not satisfy its guard
        (repo / PLAN).write_text("v4 plan\n", encoding="utf-8", newline="\n")
    _git(repo, "add", ".")
    _git(repo, *ident, "commit", "-q", "-m", "init")
    out: list[tuple[str, bool]] = []

    def attempt(case: str) -> None:
        try:
            got = plan_guard(repo) if plan == PLAN else plan_guard(repo, plan)
            assert got["path"] == plan
            out.append((case, False))
        except SystemExit:
            out.append((case, True))

    attempt("absent")
    (repo / plan).write_text("plan\n", encoding="utf-8", newline="\n")
    attempt("untracked")
    _git(repo, "add", plan)
    attempt("staged, not committed")
    _git(repo, *ident, "commit", "-q", "-m", "plan")
    attempt("committed")
    (repo / plan).write_text("plan, edited\n", encoding="utf-8", newline="\n")
    attempt("committed, then edited")
    return out


def selftest() -> None:
    """Synthetic arrays only, in a temporary directory: (a) selection and tie rule, (b) twin lead -> R1 and null ->
    R3/R5 as categorize gives, (c) the rare-tercile recall by hand, (d) bootstrap determinism, (e) the plan guard,
    (f) selection only, (g) the secondary metrics by hand and their sign-agreement counts, (h) the fixed mode."""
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
        for plan in PLANS:
            cases = dict(_guard_cases(tmp, plan))
            assert cases == {"absent": True, "untracked": True, "staged, not committed": True, "committed": False, "committed, then edited": True}, (plan, cases)
        print("(e) guard refuses an absent or uncommitted plan and accepts a committed one (PREREG_v4 and PREREG_v5): OK")
        # (f) selection only: the same selection as the full analysis, the configurations the draws need, no scoring
        so = analyse(f"synthetic_{(tmp / 'lead').name}", tmp / "lead", tmp / "lead" / config_name(TWIN, "inf", "full") / "run_meta.json",
                     tmp / "lead_customer_ids" / "customer_ids_te.npz", 7, ckpt, EPS_MAP, None, list(DRAWS_DEFAULT), selection_only=True)
        assert so["selection"] == res["selection"] and "per_draw" not in so and "full_data_reference" not in so
        compared = {cell.split("_{draw}")[0] for b in so["compared_cells"].values() for a in b.values() for p in a.values() for cell in p.values()}
        assert set(so["configs_for_draws"]) == compared, (so["configs_for_draws"], compared)
        print(f"(f) selection only: same selection, {len(so['configs_for_draws'])} configurations for the draws, no test row scored: OK")
        # (g) descriptive secondary metrics: by hand, and their sign-agreement counts in the twin-lead run
        y, sc, inv_prop, k, exp = hand_example_secondary()
        got = {m: float(v.mean()) for m, v in secondary_row_metrics(y, sc, inv_prop, k, row_metrics_k(y, sc, np.zeros(y.shape[1]), k)).items()}
        assert all(abs(got[m] - exp[m]) < 1e-12 for m in SECONDARY), (got, exp)
        for budget in BUDGETS:
            for arm in WEIGHTED:
                for cmp in COMPARISONS:
                    sec = res["secondary_metrics"]["by_comparison"][budget][arm][cmp]
                    for m in SECONDARY:
                        per = sec[m]["per_draw"]
                        n_agree = sum(np.sign(per[d]) == np.sign(res["per_draw"][d][budget][arm][cmp]["delta_map"]["point"]) for d in per)
                        assert sec[m]["n_draws"] == 5 and sec[m]["n_sign_agrees_with_map"] == n_agree, (budget, arm, cmp, m)
        print("(g) secondary metrics match the hand computation; sign-agreement counts consistent: OK")
        # (h) fixed-cell mode on the flat layout (no selection): the planted twin lead is R1
        fx_ids = write_synthetic_flat(tmp / "flat", "twin_lead")
        fx = analyse_synthetic_fixed(tmp / "flat", fx_ids)
        assert list(fx["summaries"]) == [FIXED_BUDGET] and list(fx["summaries"][FIXED_BUDGET]) == ["w0"] and "selection" not in fx
        cat = fx["summaries"][FIXED_BUDGET]["w0"]["own"]["map_at_k"]["decision"]["category"]
        assert cat.startswith("R1"), cat
        assert "fixed" in fx["full_data_reference"] and analyse_synthetic_fixed(tmp / "flat", fx_ids, with_reference=False)["full_data_reference"].keys() == {"note"}
        print(f"(h) fixed mode, flat layout: planted twin lead -> {cat}: OK")
        # (h2) PREREG_v8: the twin's template a path in its own root (the arrays copied there); identical scores and
        # categories, the cell recorded as parent/name, no machine path in the output
        other = tmp / "other_root"
        for d in DRAWS_DEFAULT:
            src = tmp / "flat" / FLAT_TEMPLATES[TWIN].replace("{draw}", d)
            shutil.copytree(src, other / src.name)
        fixed2 = {"w0": FLAT_TEMPLATES["w0"], TWIN: str(other / FLAT_TEMPLATES[TWIN])}
        fx2 = analyse_fixed(f"synthetic_fixed_{(tmp / 'flat').name}", tmp / "flat", tmp / "flat" / FLAT_REFERENCE[TWIN] / "run_meta.json", fx_ids, 7, EPS_MAP, 0.01, list(DRAWS_DEFAULT), fixed2, None, flat=True)
        fx1 = analyse_synthetic_fixed(tmp / "flat", fx_ids, with_reference=False)
        assert json.dumps(fx2["summaries"], sort_keys=True) == json.dumps(fx1["summaries"], sort_keys=True)
        assert json.dumps(fx2["per_draw"], sort_keys=True).replace("other_root/", "") == json.dumps(fx1["per_draw"], sort_keys=True)  # only the twin's recorded name differs
        assert fx2["fixed_cells"][TWIN] == f"other_root/{FLAT_TEMPLATES[TWIN]}" and fx2["fixed_cells"]["w0"] == FLAT_TEMPLATES["w0"]
        assert str(tmp) not in json.dumps(fx2) and str(other) not in json.dumps(fx2)
        print("(h2) fixed mode, the twin's template a path in another root: same scores and categories, recorded as parent/name: OK")
    print("selftest OK")


# ---- command line ----------------------------------------------------------------------------------------------


def parse_arm_map(ap: argparse.ArgumentParser, opt: str, text: str) -> dict[str, str]:
    """'a=x,b=y' -> {'a': 'x', 'b': 'y'}; every pair needs both sides and each arm appears once."""
    out: dict[str, str] = {}
    for part in text.split(","):
        arm, sep, cfg = (x.strip() for x in part.partition("="))
        if not sep or not arm or not cfg or arm in out:
            ap.error(f"{opt}: expected arm=config pairs separated by commas, got {text!r}")
        out[arm] = cfg
    return out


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
    ap.add_argument("--fixed", default=None, help='fixed-cell mode, no selection: arm=config template pairs, e.g. "w0=fx_w0_cinf_{draw},n=fx_n_cinf_{draw}"')
    ap.add_argument("--flat-layout", action="store_true", help="fixed mode: arrays are <arrays>/<config>/predictions.npz (no T<k> directory)")
    ap.add_argument("--fixed-checkpoint", type=int, default=None, help="fixed mode without --flat-layout: read <arrays>/<config>/T<k>/predictions.npz")
    ap.add_argument("--fixed-reference", default=None, help='fixed mode: full-data reference per arm, a config name under --arrays or a directory path '
                    '(absolute or with a separator), e.g. "w0=weighted_bfa0,n=unweighted" (skipped when absent)')
    ap.add_argument("--plan", choices=PLANS, default=PLAN, help="the registration: guarded (committed, unchanged), recorded in the output and the "
                    f"provenance, and logged when not the default; {PLAN_V5} for its extensions (bookmarks, Instacart's W); {PLAN_V6} for the "
                    f"milder weight (with --arms) and Instacart's N0 (fixed mode); {PLAN_V8} for the four benchmarks' N0 at W0's cells "
                    "(fixed mode, --fixed-checkpoint, the twin's template a path in its own root)")
    ap.add_argument("--arms", default=None, help=f"PREREG_v6, selection mode: the configuration arms that play W and W0, e.g. {','.join(V6_ARMS)} "
                    "(fx_wh_* plays w, fx_w0h_* plays w0); the twin stays fx_n_*")
    ap.add_argument("--roles", default=None, help=f"PREREG_v11, selection mode: role=arm pairs, arms from {','.join(V11_ROLE_ARMS)}, e.g. "
                    "\"w=w,w0=w0,n=n0\" (N0 plays the twin) or \"w=w,w0=n0,n=n\" (N0 against N)")
    ap.add_argument("--role-arrays", default=None, help="PREREG_v11, with --roles: role=root pairs for roles whose configurations are not under --arrays")
    ap.add_argument("--twin-arrays", type=Path, default=None, help="PREREG_v6, with --arms: the root holding the twin's fx_n_* configurations "
                    "(PREREG_v4's output root); --arrays then holds the weighted arms")
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    needed = ("setting", "arrays", "machine_code", "out") if args.selection_only else ("setting", "arrays", "eps_rare", "machine_code", "out")
    absent = [f"--{f.replace('_', '-')}" for f in needed if getattr(args, f) is None]
    if absent:
        ap.error("required: " + ", ".join(absent))
    fixed = reference = None
    if args.fixed is None:
        if args.flat_layout or args.fixed_reference is not None or args.fixed_checkpoint is not None:
            ap.error("--flat-layout, --fixed-checkpoint and --fixed-reference need --fixed")
    else:
        if args.selection_only:
            ap.error("--selection-only has no meaning with --fixed (the fixed mode has no selection)")
        if args.prior_meta is None:
            ap.error("--fixed needs --prior-meta (the full-data unweighted run_meta.json)")
        fixed = parse_arm_map(ap, "--fixed", args.fixed)
        reference = parse_arm_map(ap, "--fixed-reference", args.fixed_reference) if args.fixed_reference is not None else None
        check_fixed(fixed, reference, args.flat_layout, args.fixed_checkpoint)
    if args.setting.startswith("santander") and args.customer_ids is None:
        ap.error("Santander settings are resampled by customer: pass --customer-ids")
    if "bookmarks" in args.setting and args.plan not in (PLAN_V5, PLAN_V12):
        ap.error(f"bookmarks is registered in {PLAN_V5}: pass --plan {PLAN_V5}")
    arm_names = None
    if args.arms is not None or args.twin_arrays is not None:  # PREREG_v6, selection mode
        if fixed is not None or args.arms is None:
            ap.error("--twin-arrays needs --arms; --arms is for the selection mode (not --fixed)")
        got = tuple(a.strip() for a in args.arms.split(","))
        if got != V6_ARMS:
            ap.error(f"--arms: the arms registered to play w and w0 are {','.join(V6_ARMS)}, got {args.arms!r}")
        arm_names = dict(zip(WEIGHTED, got, strict=True))
        if args.plan != PLAN_V6:
            ap.error(f"--arms {args.arms} is registered in {PLAN_V6}: pass --plan {PLAN_V6}")
    role_arrays = None
    if args.roles is not None or args.role_arrays is not None:  # PREREG_v11, selection mode
        if fixed is not None or args.roles is None or arm_names is not None or args.plan not in (PLAN_V11, PLAN_V12, PLAN_V13):
            ap.error(f"--roles/--role-arrays are the selection mode of {PLAN_V11}, {PLAN_V12} and {PLAN_V13} (not with --fixed or --arms); --role-arrays needs --roles")
        roles = parse_arm_map(ap, "--roles", args.roles)
        if set(roles) - set(ARMS) or set(roles.values()) - set(V11_ROLE_ARMS) or len(set(roles.values())) != len(roles):
            ap.error(f"--roles: roles from {','.join(ARMS)}, arms from {','.join(V11_ROLE_ARMS)}, each arm once; got {args.roles!r}")
        arm_names = roles
        role_arrays = {r: Path(v) for r, v in parse_arm_map(ap, "--role-arrays", args.role_arrays).items()} if args.role_arrays else None
        if role_arrays and set(role_arrays) - set(ARMS):
            ap.error(f"--role-arrays: roles from {','.join(ARMS)}")
        if args.prior_meta is None:
            ap.error(f"{args.plan} needs --prior-meta (the registered analysis's full-data unweighted run_meta.json)")
    if args.plan == PLAN_V11 and fixed is None and args.roles is None and not args.selection_only:
        ap.error(f"{PLAN_V11} in the selection mode needs --roles")
    if args.plan == PLAN_V8 and (fixed is None or args.flat_layout or args.fixed_checkpoint is None or not args.setting.startswith("mulan_") or "_n0_" not in args.setting):
        ap.error(f"{PLAN_V8} analyses the four benchmarks' N0 against W0 in the fixed mode at one cell: --setting mulan_<dataset>_n0_<b60|bstar> "
                 "--fixed \"w0=fx_w0_c<cap>_{draw},n=<N0 root>/<dataset>/fx_n0_c<cap>_{draw}\" --fixed-checkpoint <the cell's trees>")
    if args.plan == PLAN_V9 and (fixed is None or args.flat_layout or args.fixed_checkpoint is None or not args.setting.startswith("santander_lgbm_n0_")):
        ap.error(f"{PLAN_V9} analyses Santander LightGBM's N0 against W0 in the fixed mode at one cell: --setting santander_lgbm_n0_<b60|bstar> "
                 "--fixed \"w0=fx_w0_c<cap>_{draw},n=<N0 root>/fx_n0_c<cap>_{draw}\" --fixed-checkpoint <the cell's trees> --customer-ids <ids>")
    if fixed is not None and any(is_path_ref(t) for t in fixed.values()) and args.plan not in (PLAN_V8, PLAN_V9, PLAN_V11, PLAN_V12, PLAN_V13, PLAN_V15):
        ap.error(f"a --fixed template with a path is registered in {PLAN_V8}, {PLAN_V9} and {PLAN_V11} only: pass that plan")
    if args.plan == PLAN_V6 and fixed is None and args.arms is None and args.twin_arrays is None:
        ap.error(f"{PLAN_V6} in the selection mode analyses the milder weight: pass --arms {','.join(V6_ARMS)} (and --twin-arrays <PREREG_v4 root>)")
    draws = [d.strip() for d in args.draws.split(",") if d.strip()]
    prefixes = ("h", "k") if args.plan in (PLAN_V12, PLAN_V13) else ("h",)  # PREREG_v12 (b): the disjoint folds k0..k4
    if not draws or any(not (d[:1] in prefixes and d[1:].isdigit()) for d in draws):
        ap.error(f"--draws must be {'/'.join(prefixes)}<int> names, got {args.draws}")
    checkpoints = [int(t) for t in args.checkpoints.split(",") if t.strip()]
    now = datetime.now(UTC)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a", encoding="utf-8", newline="\n") as f:
        ref_note = None if reference is None else ",".join(f"{a}={ref_label(r)}" for a, r in reference.items())  # no machine path
        fixed_tpl = None if fixed is None else ",".join(f"{a}={ref_label(t)}" for a, t in fixed.items())  # no machine path (PREREG_v8 templates)
        fixed_note = "" if fixed is None else f" fixed={fixed_tpl} flat={args.flat_layout} checkpoint={args.fixed_checkpoint} reference={ref_note}"
        plan_note = "" if args.plan == PLAN else f" plan={args.plan}"  # a PREREG_v4 line stays as it was
        arms_note = "" if arm_names is None else f" arms={args.arms} twin_arrays={None if args.twin_arrays is None else ref_label(str(args.twin_arrays))}"
        if role_arrays is not None or args.roles is not None:
            arms_note = f" roles={args.roles} role_arrays={None if role_arrays is None else ','.join(f'{r}={ref_label(str(v))}' for r, v in role_arrays.items())}"
        f.write(f"{now.isoformat()} setting={args.setting} out={args.out.name} eps_map={args.eps_map} eps_rare={args.eps_rare}{fixed_note}{plan_note}{arms_note}\n")
    plan = plan_guard(plan=args.plan)  # before any array is read
    prov = provenance(args.machine_code, args.allow_uncommitted, plan=args.plan)
    prior_meta = args.prior_meta or (args.twin_arrays or args.arrays) / config_name(TWIN, "inf", "full") / "run_meta.json"
    if fixed is not None:
        result = analyse_fixed(args.setting, args.arrays, prior_meta, args.customer_ids, args.k, args.eps_map, args.eps_rare, draws, fixed, reference, args.flat_layout, args.fixed_checkpoint)
    else:
        result = analyse(args.setting, args.arrays, prior_meta, args.customer_ids, args.k, checkpoints, args.eps_map, args.eps_rare, draws, selection_only=args.selection_only,
                         arm_names=arm_names, twin_arrays=args.twin_arrays, role_arrays=role_arrays)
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
