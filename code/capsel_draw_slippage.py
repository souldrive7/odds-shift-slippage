"""Per-draw class-weight slippage at every trained cap, from the arrays of the registered replication draws.

DESCRIPTIVE AND NOT REGISTERED. Written, committed and time-stamped before T_a = 2026-09-24T03:00Z with no draw
read, so that what it reports is fixed before any capped-draw metric exists; it decides nothing and changes no
registered category, sentence or rule (prereg/PREREG_v2_capsel.md; docs/ecir_capsel_analysis_runbook.md, section 2c).

For every draw that the registered analysis kept (the list ``summary_A.deployment.draws`` of the registered result
file, so a draw excluded under section 9 of the plan is excluded here too), for every cap of the registered grid at
which both arms of the draw were trained (the selected cap is flagged), and for the weighted arm W, its same-cap
twin N and, where trained (selected cap), the weighted arm started at its weighted prior W0:

    promised shift  = M(N raw) - M(N logits + ln w_j)
    slippage        = M(N logits + ln w_j) - M(W raw)          (and the same with W0 in place of W)

with M = MAP@7 on the 70% evaluation split of the test-split protocol, rows with at least one positive: the rows
and the definition of the capped decomposition of the paper (``run_experiment.part_capsweep`` and
``slippage_bootstrap.py``). ``ln w_j`` is the weight the draw's weighted arm was trained with (its ``run_meta.json``).
Reported: the per-draw values and, per cap, their minimum, median and maximum over the draws and the number of draws
with negative and with positive slippage. No interval, no test, no category. It reads only ``predictions.npz`` and
``run_meta.json`` of these arms.

The script refuses to read a draw before T_a. ``--self-test`` reads no draw: it recomputes the slippage of a
full-data pair whose value is already published in ``{dataset}_capsweep_twins.json`` and must reproduce it.

Usage (after T_a, after the registered analysis of the setting):
  python code/capsel_draw_slippage.py --setting santander_lgbm --draw-arrays <dir>
      --registered-result artifacts/results/canonical/santander_lgbm_capsel_draws.json
Self-test (any time):
  python code/capsel_draw_slippage.py --setting santander_lgbm --self-test
      --ref-weighted <outputs_matched_pair/weighted_mds2> --ref-twin <outputs_matched_pair/unweighted_mds2>
Writes artifacts/results/canonical/{setting}_draw_slippage.json (a new file; no existing result file is touched).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import UTC, datetime
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_experiment import _row_ap, atomic_write_json, cal_split, logit, sigmoid  # noqa: E402

EXP = Path(__file__).resolve().parents[1]
CAPS = ("0.3", "0.7", "1", "2", "5")  # the registered cap grid (capsel_draws.CAPS), as directory tags
T_A = datetime(2026, 9, 24, 3, 0, 0, tzinfo=UTC)
# the caps selected by the registered rule (PREREG_v2_capsel section 6) and the published reference of the self-test
SETTINGS = {
    "santander_lgbm": {"cap": "2", "capsweep": "santander", "model": "S_weighted_mds2"},
    "santander_xgb": {"cap": "2", "capsweep": "santander_xgb", "model": "S_weighted_mds2"},
    "instacart": {"cap": "5", "capsweep": "instacart", "model": "S_weighted_mds5"},
}


def file_sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def weights(d: Path) -> np.ndarray:
    pl = json.loads((d / "run_meta.json").read_text(encoding="utf-8"))["per_label"]
    key = "scale_pos_weight" if "scale_pos_weight" in pl[0] else "pos_weight"
    return np.array([x[key] for x in pl], dtype=np.float64)


def decompose(w_dir: Path, n_dir: Path, w0_dir: Path | None) -> dict:
    """MAP@7 of the twin, the shifted twin and the weighted arm(s) on the 70% evaluation split."""
    with np.load(n_dir / "predictions.npz") as z:
        y, qn = z["Y_te"].astype(np.int8), z["p_te"].astype(np.float64)
    with np.load(w_dir / "predictions.npz") as z:
        assert np.array_equal(z["Y_te"].astype(np.int8), y), "weighted arm and twin disagree on the test labels"
        qw = z["p_te"].astype(np.float64)
    ln_w = np.log(weights(w_dir))
    assert ln_w.shape == (y.shape[1],)
    _, te = cal_split(len(y))
    m_n = float(_row_ap(y[te], qn[te]).mean())
    m_shift = float(_row_ap(y[te], sigmoid(logit(qn) + ln_w)[te]).mean())
    m_w = float(_row_ap(y[te], qw[te]).mean())
    out = {
        "map7_twin_raw": m_n, "map7_shifted_twin": m_shift, "map7_weighted_raw": m_w,
        "promised_shift": m_n - m_shift, "slippage": m_shift - m_w, "raw_gap_twin_minus_weighted": m_n - m_w,
        "n_rows": int((y[te].sum(1) > 0).sum()),
        "inputs": {f"{d.name}/predictions.npz": file_sha256(d / "predictions.npz") for d in (w_dir, n_dir)},
    }
    assert abs(out["promised_shift"] + out["slippage"] - out["raw_gap_twin_minus_weighted"]) < 1e-12
    if w0_dir is not None:
        with np.load(w0_dir / "predictions.npz") as z:
            assert np.array_equal(z["Y_te"].astype(np.int8), y)
            q0 = z["p_te"].astype(np.float64)
        assert np.allclose(np.log(weights(w0_dir)), ln_w), "W0 and W were trained with different weights"
        m_0 = float(_row_ap(y[te], q0[te]).mean())
        out.update({"map7_weighted_prior_start_raw": m_0, "slippage_weighted_prior_start": m_shift - m_0})
        out["inputs"][f"{w0_dir.name}/predictions.npz"] = file_sha256(w0_dir / "predictions.npz")
    return out


def spread(v: list[float]) -> dict:
    a = np.array(v, dtype=np.float64)
    return {"n": int(len(a)), "min": float(a.min()), "median": float(np.median(a)), "max": float(a.max())}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--setting", required=True, choices=sorted(SETTINGS))
    ap.add_argument("--draw-arrays", type=Path)
    ap.add_argument("--registered-result", type=Path)
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--ref-weighted", type=Path)
    ap.add_argument("--ref-twin", type=Path)
    ap.add_argument("--out-dir", type=Path, default=EXP / "artifacts" / "results" / "canonical")
    args = ap.parse_args()
    cfg = SETTINGS[args.setting]

    if args.self_test:
        assert args.ref_weighted and args.ref_twin, "--self-test needs --ref-weighted and --ref-twin"
        for d in (args.ref_weighted, args.ref_twin):
            assert "_sub" not in d.name, "the self-test reads a full-data pair, never a draw"
        got = decompose(args.ref_weighted, args.ref_twin, None)
        side = args.out_dir / f"{cfg['capsweep']}_capsweep_twins.json"
        main_f = args.out_dir / f"{cfg['capsweep']}_capsweep.json"
        cs = json.loads(main_f.read_text(encoding="utf-8"))["models"]
        tw = (json.loads(side.read_text(encoding="utf-8"))["models"] if side.exists() else cs)[cfg["model"]]["unweighted_twin"]
        ref = tw["map_whatif_N_plus_lnw"]["map7_te"] - cs[cfg["model"]]["map_raw"]["map7_te"]
        print(f"self-test {args.setting}: slippage {got['slippage']:+.6f}, published {ref:+.6f}")
        assert abs(got["slippage"] - ref) < 1e-9, "the self-test does not reproduce the published slippage"
        print("self-test passed; no draw was read and no file was written")
        return

    now = datetime.now(UTC)
    if now < T_A:
        sys.exit(f"refused: capped draws may not be analysed before T_a = {T_A.isoformat()} (PREREG_v2_capsel section 9)")
    assert args.draw_arrays and args.registered_result, "--draw-arrays and --registered-result are required"
    reg = json.loads(args.registered_result.read_text(encoding="utf-8"))
    draws = [int(s) for s in reg["summary_A"]["deployment"]["draws"]]
    per: dict = {}
    for s_ in draws:
        per[str(s_)] = {}
        for tag in CAPS:
            w = args.draw_arrays / f"weighted_mds{tag}_sub{s_}"
            n = args.draw_arrays / f"unweighted_mds{tag}_sub{s_}"
            if not ((w / "predictions.npz").exists() and (n / "predictions.npz").exists()):
                continue
            w0 = args.draw_arrays / f"weighted_bfa0_mds{tag}_sub{s_}"
            rec = decompose(w, n, w0 if (w0 / "predictions.npz").exists() else None)
            rec["selected_cap"] = tag == cfg["cap"]
            per[str(s_)][tag] = rec
            print(f"draw {s_} cap {tag}: promised shift {rec['promised_shift']:+.6f}, slippage {rec['slippage']:+.6f}", flush=True)
        assert cfg["cap"] in per[str(s_)], f"draw {s_}: the arms at the selected cap are missing"
    over: dict = {}
    for tag in CAPS:
        recs = [v[tag] for v in per.values() if tag in v]
        if not recs:
            continue
        keys = ["promised_shift", "slippage", "raw_gap_twin_minus_weighted"]
        if all("slippage_weighted_prior_start" in r for r in recs):
            keys.append("slippage_weighted_prior_start")
        over[tag] = {k: spread([r[k] for r in recs]) for k in keys}
        over[tag]["slippage"].update({"n_negative": int(sum(r["slippage"] < 0 for r in recs)), "n_positive": int(sum(r["slippage"] > 0 for r in recs))})
    out = {
        "draws": per,
        "over_draws_by_cap": over,
        "_meta": {
            "generated_at": now.isoformat(),
            "setting": args.setting,
            "selected_cap": float(cfg["cap"]),
            "draws_from": {"file": args.registered_result.name, "sha256": file_sha256(args.registered_result)},
            "status": "descriptive; not registered; the script was committed before T_a with no draw read",
            "rows": "70% evaluation split of the test-split protocol, rows with at least one positive",
        },
    }
    dest = args.out_dir / f"{args.setting}_draw_slippage.json"
    assert not dest.exists(), f"{dest} exists: a new file only (move the old one away by hand if a rerun is intended)"
    atomic_write_json(dest, out)
    print("wrote", dest)


if __name__ == "__main__":
    main()
