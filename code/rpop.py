#!/usr/bin/env python3
"""PREREG_v3_rpop (R-POP): popularity metrics of the ranked lists of four arms at one setting.

Arms: W (weighted, raw), INV (W after subtracting ln w_j: logit(p_W) - ln w_j), N (unweighted twin, raw),
W0 (weighted, started at its weighted prior, raw). Metrics on the top-7 of every test row with at least one
positive (the deployment-protocol row set), prevalence pi_j = n_pos,j / n_train of the W arm's training rows:
  ARP   mean over rows of the mean pi_j of the 7 listed labels
  APLT  mean over rows of the share of the 7 slots held by tail labels (tail = rarest third by pi_j)
  Gini  of the per-label exposure counts over the evaluation rows (all L labels; exploratory)
Criterion (prereg section 5, Santander only): ARP(INV) > ARP(N) and APLT(INV) < APLT(N), strictly.
Instacart c=5 is an out-of-domain probe: its direction is reported, it carries no category.

Guards: every input's SHA-256 equals the registered hash; Y_te equal across arms; W, N, W0 carry the same n_pos
and cap; ln w_j equal for W and W0; the tracked tree is clean and the prereg is committed; a setting with a
completion record in artifacts/results/regpop/rpop_invocations.log is refused; output only under
artifacts/results/regpop/. Arrays are read with numpy.load only.

  python code/rpop.py --selftest
  python code/rpop.py --setting santander_mds2 --w <dir> --n <dir> --w0 <dir> --machine-code B
Writes artifacts/results/regpop/rpop_<setting>.json
"""

from __future__ import annotations

import argparse
import json
import platform
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

UTC = timezone.utc
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from datasets import sha256  # noqa: E402
from run_experiment import atomic_write_json, logit  # noqa: E402

ROOT = HERE.parent
K = 7
OUT_DIR = ROOT / "artifacts" / "results" / "regpop"
LOG = OUT_DIR / "rpop_invocations.log"
PREREG = "prereg/PREREG_v3_rpop.md"
ARMS = ("W", "INV", "N", "W0")

# registered in PREREG_v3_rpop section 3; expected_rows = n_rows_with_positives of the deployment protocol in
# capsel_extra.json (lgbm_c2_released_pair) and instacart_start_control_c5.json (lgbm_c5)
SETTINGS = {
    "santander_mds2": {
        "dataset": "santander", "cap": 2.0, "role": "confirmatory", "expected_rows": 73495,
        "released_meta": {"W": "data/santander/outputs_matched_pair/weighted_mds2/run_meta.json",
                          "N": "data/santander/outputs_matched_pair/unweighted_mds2/run_meta.json"},
        "sha256": {"W": "f152f305f7f056fc62ad59c5cbde5e2ed920a9002b2f8ed83c4af1243c480d10",
                   "N": "ff84caa78fb548c82cf7c0a25a22ab63460c226d07401c943a0a60c0262d5828",
                   "W0": "fe42c584ddd8e7aaed847df6896a97cecf5bca11050cafe539def4b9fe5b4d42"},
    },
    "instacart_mds5": {
        "dataset": "instacart", "cap": 5.0, "role": "out-of-domain", "expected_rows": 127877,
        "released_meta": {"W": "data/instacart/outputs_matched_pair/weighted_mds5/run_meta.json",
                          "N": "data/instacart/outputs_matched_pair/unweighted_mds5/run_meta.json"},
        "sha256": {"W": "490893e195987308c6f4ec91bbcc384aa895f06a80c16d54902b4dd8e16d9007",
                   "N": "07788e8d60885d8b18661480d7770aa944e4b10413dd36f15a31fb4530077f2b",
                   "W0": "d1795d3673708ce2052e4ff9840476c37bd840cfc470d47a7b84aebf4e2732da"},
    },
}


def _now() -> str:
    return datetime.now(UTC).isoformat()


def _log(msg: str) -> None:
    print(f"[{datetime.now(UTC).strftime('%H:%M:%S')}] {msg}", flush=True)


def _git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


# ---- metrics ---------------------------------------------------------------------------------------------------


def tail_mask(pi: np.ndarray) -> np.ndarray:
    """The rarest third of labels by training prevalence (the rule of code/capsel_draws.py, PREREG_v2 section 7)."""
    m = np.zeros(len(pi), dtype=bool)
    m[np.argsort(pi, kind="stable")[: len(pi) // 3]] = True
    return m


def top_k(score_rows, n_rows: int, chunk: int) -> tuple[np.ndarray, int]:
    """Top-K label indices per row (stable descending sort: ties go to the smaller column index) and the number of
    rows whose K-th and (K+1)-th scores tie. score_rows(a, b) returns the score block of evaluation rows a..b-1."""
    idx = np.empty((n_rows, K), dtype=np.int32)
    boundary_ties = 0
    for a in range(0, n_rows, chunk):
        b = min(a + chunk, n_rows)
        neg = -score_rows(a, b)
        order = np.argsort(neg, axis=1, kind="stable")[:, : K + 1]
        idx[a:b] = order[:, :K]
        if neg.shape[1] > K:
            s = np.take_along_axis(neg, order[:, K - 1 : K + 1], 1)
            boundary_ties += int((s[:, 0] == s[:, 1]).sum())
    return idx, boundary_ties


def list_metrics(idx: np.ndarray, pi: np.ndarray, tail: np.ndarray) -> dict:
    L = len(pi)
    exposure = np.bincount(idx.ravel(), minlength=L).astype(np.float64)
    ex = np.sort(exposure)
    gini = float((2 * np.arange(1, L + 1) - L - 1).dot(ex) / (L * ex.sum())) if ex.sum() > 0 else None
    return {
        "ARP": float(pi[idx].mean(1).mean()),
        "APLT": float(tail[idx].mean(1).mean()),
        "Gini": gini,
        "exposure_counts": exposure.astype(np.int64).tolist(),
    }


def verdict(m: dict, role: str) -> dict:
    c1 = m["INV"]["ARP"] > m["N"]["ARP"]
    c2 = m["INV"]["APLT"] < m["N"]["APLT"]
    out = {
        "cond1_ARP_INV_gt_N": bool(c1), "cond2_APLT_INV_lt_N": bool(c2),
        "ties": {"ARP": m["INV"]["ARP"] == m["N"]["ARP"], "APLT": m["INV"]["APLT"] == m["N"]["APLT"]},
    }
    if role == "confirmatory":
        out["category"] = {2: "P1", 1: "P2", 0: "P3"}[int(c1) + int(c2)]
    else:
        out["category"] = None
        out["label"] = "out-of-domain (Theorem 1(c) vacuous at this cap; no bearing on the criterion)"
    return out


# ---- guards ----------------------------------------------------------------------------------------------------


def log_events(log: Path) -> list[dict]:
    if not log.exists():
        return []
    rows = []
    for ln in log.read_text(encoding="utf-8").splitlines():
        parts = ln.split()
        if parts:
            rows.append({"t": parts[0], **dict(p.split("=", 1) for p in parts[1:] if "=" in p)})
    return rows


def completed(log: Path, setting: str) -> bool:
    return any(r.get("setting") == setting and r.get("event") == "done" for r in log_events(log))


def append_log(log: Path, setting: str, event: str, **kv: str) -> None:
    log.parent.mkdir(parents=True, exist_ok=True)
    extra = "".join(f" {k}={v}" for k, v in kv.items())
    with open(log, "a", encoding="utf-8", newline="\n") as f:
        f.write(f"{_now()} setting={setting} event={event}{extra}\n")


def provenance(machine_code: str) -> dict:
    if machine_code not in ("A", "B"):
        raise SystemExit("--machine-code must be A or B")
    rel_log = LOG.relative_to(ROOT).as_posix()
    changed = [ln for ln in _git("status", "--porcelain", "--untracked-files=no").splitlines() if not ln.endswith(rel_log)]
    if changed:
        raise SystemExit(f"refused: uncommitted changes to tracked files: {changed}")
    prereg_commit = _git("log", "-1", "--format=%H", "--", PREREG)
    if not prereg_commit:
        raise SystemExit(f"refused: {PREREG} is not committed")
    return {
        "machine_code": machine_code,
        "versions": {"python": platform.python_version(), "numpy": np.__version__},
        "git_commit": _git("rev-parse", "HEAD"),
        "uncommitted_changes": False,
        "prereg_commit": prereg_commit,
    }


def per_label(meta: dict) -> tuple[np.ndarray, np.ndarray]:
    npos = np.array([d["n_pos"] for d in meta["per_label"]], dtype=np.float64)
    spw = np.array([np.nan if d["scale_pos_weight"] is None else d["scale_pos_weight"] for d in meta["per_label"]], dtype=np.float64)
    return npos, spw


def check_metas(metas: dict[str, dict], released: dict[str, dict], cap: float) -> None:
    n_train = metas["W"]["n_train"]
    npos_w, spw_w = per_label(metas["W"])
    for arm in ("N", "W0"):
        assert metas[arm]["n_train"] == n_train, f"{arm}: n_train differs from W"
        assert np.array_equal(per_label(metas[arm])[0], npos_w), f"{arm}: n_pos differs from W"
    for arm, m in metas.items():
        assert float(m["max_delta_step"]) == cap, f"{arm}: max_delta_step {m['max_delta_step']} != cap {cap}"
        assert [d["label"] for d in m["per_label"]] == [d["label"] for d in metas["W"]["per_label"]], f"{arm}: label order differs"
    assert metas["W0"].get("boost_from_average") is False, "W0: boost_from_average is not recorded as False"
    assert metas["W"]["weighted"] and metas["W0"]["weighted"] and not metas["N"]["weighted"], "weighted flags"
    assert np.allclose(np.log(spw_w), np.log(per_label(metas["W0"])[1])), "ln w_j differs between W and W0"
    assert np.allclose(spw_w, (n_train - npos_w) / npos_w), "scale_pos_weight != n_neg / n_pos"
    for arm, r in released.items():
        a, b = per_label(metas[arm]), per_label(r)
        assert np.array_equal(a[0], b[0]) and np.array_equal(np.isnan(a[1]), np.isnan(b[1])), f"{arm}: differs from released run_meta"


# ---- measurement -----------------------------------------------------------------------------------------------


def measure(arm_arrays, pi: np.ndarray, ln_w: np.ndarray, chunk: int) -> tuple[dict, dict]:
    """arm_arrays: callable name -> (p_te, Y_te) for W, N, W0, loaded one at a time."""
    tail = tail_mask(pi)
    metrics: dict = {}
    diag: dict = {"boundary_ties": {}, "cells_exact_0": {}, "cells_exact_1": {}}
    y_ref = rows = None
    for arm in ("W", "N", "W0"):
        p, y = arm_arrays(arm)
        if y_ref is None:
            y_ref = y
            rows = np.flatnonzero(y.sum(1) > 0)
        else:
            assert np.array_equal(y, y_ref), f"{arm}: Y_te differs from W"
        assert p.shape == y.shape and p.shape[1] == len(pi), f"{arm}: shape {p.shape}"
        assert np.isfinite(p).all(), f"{arm}: non-finite scores"
        diag["cells_exact_0"][arm] = int((p == 0).sum())
        diag["cells_exact_1"][arm] = int((p == 1).sum())
        variants = [(arm, lambda a, b: p[rows[a:b]])]
        if arm == "W":
            variants.append(("INV", lambda a, b: logit(p[rows[a:b]].astype(np.float64)) - ln_w))
        for name, fn in variants:
            idx, ties = top_k(fn, len(rows), chunk)
            metrics[name] = list_metrics(idx, pi, tail)
            diag["boundary_ties"][name] = ties
            _log(f"{name}: ARP {metrics[name]['ARP']:.6g}  APLT {metrics[name]['APLT']:.6g}  Gini {metrics[name]['Gini']:.6g}")
        del p, y
    diag["n_eval_rows"] = int(len(rows))
    diag["tail_labels"] = np.flatnonzero(tail).tolist()
    return metrics, diag


def run(args: argparse.Namespace) -> None:
    cfg = SETTINGS[args.setting]
    out = OUT_DIR / f"rpop_{args.setting}.json"
    assert out.resolve().parent == OUT_DIR.resolve(), "output outside artifacts/results/regpop"
    if completed(LOG, args.setting):
        raise SystemExit(f"refused: {args.setting} already has a completion record in {LOG.name} (single shot)")
    prov = provenance(args.machine_code)
    dirs = {"W": args.w, "N": args.n, "W0": args.w0}
    for arm, d in dirs.items():
        assert OUT_DIR.resolve() not in (d.resolve(), *d.resolve().parents), f"{arm}: input inside the output dir"
    append_log(LOG, args.setting, "start", git=prov["git_commit"][:12])

    hashes = {}
    for arm, d in dirs.items():
        h = sha256(d / "predictions.npz")
        _log(f"{arm}: sha256 {h[:16]}")
        if h != cfg["sha256"][arm]:
            append_log(LOG, args.setting, "refused", reason=f"sha256_mismatch_{arm}")
            raise SystemExit(f"refused: {arm} sha256 {h} != registered {cfg['sha256'][arm]}")
        hashes[arm] = h
    metas = {arm: json.loads((d / "run_meta.json").read_text(encoding="utf-8")) for arm, d in dirs.items()}
    released = {arm: json.loads((ROOT / p).read_text(encoding="utf-8")) for arm, p in cfg["released_meta"].items()}
    check_metas(metas, released, cfg["cap"])
    npos, spw = per_label(metas["W"])
    pi = npos / float(metas["W"]["n_train"])
    ln_w = np.log(spw)

    def arm_arrays(arm: str) -> tuple[np.ndarray, np.ndarray]:
        with np.load(dirs[arm] / "predictions.npz") as z:
            return z["p_te"], z["Y_te"]

    t0 = datetime.now(UTC)
    metrics, diag = measure(arm_arrays, pi, ln_w, args.chunk)
    diag["expected_eval_rows"] = cfg["expected_rows"]
    diag["eval_rows_match"] = diag["n_eval_rows"] == cfg["expected_rows"]
    diag["tail_label_names"] = [metas["W"]["per_label"][j]["label"] for j in diag["tail_labels"]]
    result = {
        "setting": args.setting, "dataset": cfg["dataset"], "cap": cfg["cap"], "role": cfg["role"],
        "metrics": {a: metrics[a] for a in ARMS},
        "verdict": verdict(metrics, cfg["role"]),
        "diagnostics": diag,
        "definitions": {
            "rows": "test rows with at least one positive (deployment-protocol row set)",
            "ranking": "raw scores; numpy.argsort(-s, axis=1, kind='stable')[:, :7]",
            "INV": "logit(float64(p_te_W)) - ln(scale_pos_weight_W)",
            "pi": "n_pos / n_train of the W arm's run_meta",
            "tail": "argsort(pi, stable)[: L // 3]",
            "ARP": "row mean of pi over top-7, averaged over rows",
            "APLT": "row share of top-7 slots held by tail labels, averaged over rows",
            "Gini": "sorted exposure counts x: sum (2i-L-1) x_i / (L sum x); exploratory",
        },
        "_meta": {
            "generated_at": _now(), "started_at": t0.isoformat(),
            "elapsed_sec": round((datetime.now(UTC) - t0).total_seconds(), 1),
            "registration": "PREREG_v3_rpop", "provenance": prov,
            "inputs": {f"{arm}:{dirs[arm].name}/predictions.npz": h for arm, h in hashes.items()},
            "input_run_meta_sha256": {arm: sha256(d / "run_meta.json") for arm, d in dirs.items()},
        },
    }
    atomic_write_json(out, result)
    append_log(LOG, args.setting, "done", out=out.name, git=prov["git_commit"][:12])
    _log(f"wrote {out}")
    v = result["verdict"]
    _log(f"cond1 {v['cond1_ARP_INV_gt_N']}  cond2 {v['cond2_APLT_INV_lt_N']}  category {v['category']}")


# ---- self-test on synthetic arrays only ------------------------------------------------------------------------


def selftest() -> None:
    # hand-checked metrics: 3 rows, 9 labels, pi descending with column index
    pi = np.array([0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1])
    tail = tail_mask(pi)
    assert tail.tolist() == [False] * 6 + [True] * 3
    s = np.tile(np.arange(9, 0, -1, dtype=np.float64), (3, 1))  # rank by column: top-7 = 0..6
    s[1] = s[1][::-1]  # row 1: top-7 = 8..2
    s[2] = 1.0  # row 2: all tied -> stable rule -> 0..6, and a boundary tie
    idx, ties = top_k(lambda a, b: s[a:b], 3, chunk=2)
    assert idx[0].tolist() == list(range(7)) and idx[1].tolist() == list(range(8, 1, -1)) and idx[2].tolist() == list(range(7))
    assert ties == 1, ties
    m = list_metrics(idx, pi, tail)
    arp = (pi[:7].mean() * 2 + pi[2:].mean()) / 3
    assert abs(m["ARP"] - arp) < 1e-12, m
    assert abs(m["APLT"] - (1 / 7 + 3 / 7 + 1 / 7) / 3) < 1e-12, m  # label 6 is a tail label
    ex = np.array(m["exposure_counts"], dtype=float)
    assert ex.tolist() == [2, 2, 3, 3, 3, 3, 3, 1, 1]
    exs = np.sort(ex)
    g = sum((2 * i - 9 - 1) * x for i, x in enumerate(exs, 1)) / (9 * exs.sum())
    assert abs(m["Gini"] - g) < 1e-12
    assert list_metrics(np.tile(np.arange(7), (4, 1)), np.linspace(1, 0.1, 7), np.zeros(7, bool))["Gini"] == 0.0

    # INV forces prevalence order when the log-weights are far apart (Theorem 1(c) regime)
    rng = np.random.default_rng(0)
    L, n = 24, 500
    pi = np.logspace(-2, -6, L)  # descending; adjacent ln w gaps ~0.4, so 2 ln w gaps exceed the noise range
    ln_w = np.log((1 - pi) / pi)
    base = -ln_w + rng.uniform(-0.1, 0.1, (n, L))  # W logits within a small budget of -ln w
    p_w = (1 / (1 + np.exp(-base))).astype(np.float32)
    idx_inv, _ = top_k(lambda a, b: logit(p_w[a:b].astype(np.float64)) - ln_w, n, 128)
    assert (idx_inv == np.arange(7)).all(), "INV should list the 7 most prevalent labels"

    # verdict mapping and strict ties
    mk = lambda a, t: {"ARP": a, "APLT": t}  # noqa: E731
    assert verdict({"INV": mk(2, 0.1), "N": mk(1, 0.2)}, "confirmatory")["category"] == "P1"
    assert verdict({"INV": mk(2, 0.3), "N": mk(1, 0.2)}, "confirmatory")["category"] == "P2"
    assert verdict({"INV": mk(1, 0.2), "N": mk(1, 0.2)}, "confirmatory")["category"] == "P3"
    assert verdict({"INV": mk(2, 0.1), "N": mk(1, 0.2)}, "out-of-domain")["category"] is None

    # end-to-end measure() on synthetic arms, and the single-shot log logic on a temporary log
    y = (rng.uniform(size=(n, L)) < 0.05).astype(np.int8)
    arms = {"W": p_w, "N": rng.uniform(size=(n, L)).astype(np.float32), "W0": rng.uniform(size=(n, L)).astype(np.float32)}
    metrics, diag = measure(lambda a: (arms[a], y), pi, ln_w, chunk=64)
    assert diag["n_eval_rows"] == int((y.sum(1) > 0).sum()) and set(metrics) == set(ARMS)
    assert abs(metrics["INV"]["ARP"] - float(np.mean(pi[:7]))) < 1e-15
    with tempfile.TemporaryDirectory() as td:
        log = Path(td) / "log"
        assert not completed(log, "x")
        append_log(log, "x", "start")
        assert not completed(log, "x")
        append_log(log, "x", "done", out="o.json")
        assert completed(log, "x") and not completed(log, "y")
    print("selftest OK")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--setting", choices=sorted(SETTINGS))
    ap.add_argument("--w", type=Path, help="W arm directory (predictions.npz, run_meta.json)")
    ap.add_argument("--n", type=Path, help="N arm directory")
    ap.add_argument("--w0", type=Path, help="W0 arm directory")
    ap.add_argument("--machine-code", default=None)
    ap.add_argument("--chunk", type=int, default=None, help="rows per sort block (default: 200000 / 2000)")
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    if not (args.setting and args.w and args.n and args.w0 and args.machine_code):
        ap.error("--setting, --w, --n, --w0 and --machine-code are required")
    if args.chunk is None:
        args.chunk = 200_000 if args.setting.startswith("santander") else 2_000
    run(args)


if __name__ == "__main__":
    main()
