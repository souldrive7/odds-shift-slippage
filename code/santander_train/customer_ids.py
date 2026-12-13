#!/usr/bin/env python3
"""The customer (ncodpers) of every Santander test row, for the customer-grouped calibration split (ECIR revision,
T3; docs/ecir_plan.md, pre-registered 2026-09-15).

The prediction arrays carry no customer id. This script rebuilds the rows exactly as train_matched_pair.py does
(load_panel_csv -> build_xy_pairs_fast -> featurize -> _time_split_idx) and keeps ``ncodpers`` of the test rows.
The time split sorts rows by month with numpy's default argsort, so the order of rows within one month is an
implementation detail that could differ between machines; two guards stop the script before a misaligned mapping
is written:

  1. Y_te and Y_va rebuilt from the CSV equal Y_te / Y_va of the canonical unweighted predictions.npz (the
     pre-registered guard);
  2. one label of the unweighted configuration is retrained on the rebuilt training rows and its test
     probabilities must be byte-identical to that column of the canonical p_te. Guard 1 alone is weak because
     most test rows have no positive label, so rows of one month could be permuted without changing Y_te. Run the
     script on the machine that trained the canonical arrays.

The label defaults to the canonical column with the most distinct test probabilities; the report records the share
of test rows whose canonical probability in that column is shared with another row (a permutation among those rows
is invisible to guard 2).

Writes <out> (te_ncodpers int64, te_month int64 as YYYYMM) and <out>.report.json.

Usage:
  python code/santander_train/customer_ids.py --data-dir <dir with train_ver2.csv> \
      --arrays-dir <outputs_matched_pair with unweighted/> --out <path/customer_ids_te.npz>
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from io_data import build_xy_pairs_fast, featurize, load_panel_csv  # noqa: E402
from train_matched_pair import _time_split_idx  # noqa: E402
from train_models import PerLabelScalePosLGBM, build_preprocess, split_cat_num  # noqa: E402


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""):
            h.update(b)
    return h.hexdigest()


def _log(msg: str) -> None:
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data-dir", type=Path, required=True)
    p.add_argument("--csv", type=str, default="train_ver2.csv")
    p.add_argument("--arrays-dir", type=Path, required=True, help="canonical outputs_matched_pair (reads unweighted/)")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--check-label", type=int, default=None, help="label index for guard 2 (default: most distinct canonical test probabilities)")
    p.add_argument("--test-frac", type=float, default=0.2)
    p.add_argument("--val-frac", type=float, default=0.15)
    args = p.parse_args()
    t0 = time.time()
    csv_path = args.data_dir / args.csv
    npz = args.arrays_dir / "unweighted" / "predictions.npz"
    meta = json.loads((args.arrays_dir / "unweighted" / "run_meta.json").read_text(encoding="utf-8"))
    report: dict = {
        "generated_at": datetime.now(UTC).isoformat(),
        "inputs": {"csv": csv_path.name, "csv_sha256": _sha256(csv_path), "unweighted/predictions.npz": _sha256(npz)},
        "split": {"test_frac": args.test_frac, "val_frac": args.val_frac, "rule": "train_matched_pair._time_split_idx (argsort of fecha_dato)"},
    }

    _log(f"loading {csv_path}")
    df = load_panel_csv(csv_path)
    X_raw, Y, prod_cols = build_xy_pairs_fast(df)
    del df
    fecha = pd.to_datetime(X_raw["fecha_dato"])
    tr_idx, va_idx, te_idx = _time_split_idx(fecha, args.test_frac, args.val_frac)
    ncod = X_raw["ncodpers"].to_numpy(dtype=np.int64)
    month = (fecha.dt.year * 100 + fecha.dt.month).to_numpy(dtype=np.int64)
    _log(f"rows {len(X_raw):,}: train {len(tr_idx):,} val {len(va_idx):,} test {len(te_idx):,}")

    with np.load(npz) as z:
        y_te_c, y_va_c = z["Y_te"], z["Y_va"]
        p_te_c = z["p_te"]
    guard1 = bool(np.array_equal(Y[te_idx].astype(np.int8), y_te_c) and np.array_equal(Y[va_idx].astype(np.int8), y_va_c))
    report["guard1_labels_equal"] = guard1
    _log(f"guard 1 (Y_te, Y_va equal to the canonical arrays): {guard1}")
    if not guard1:
        report["result"] = "STOPPED: guard 1 failed"
        Path(str(args.out) + ".report.json").write_text(json.dumps(report, indent=2), encoding="utf-8", newline="\n")
        return 2

    j = args.check_label
    distinct = [int(np.unique(p_te_c[:, c]).size) for c in range(p_te_c.shape[1])]
    if j is None:
        j = int(np.argmax(distinct))
    col = p_te_c[:, j]
    _, inv, counts = np.unique(col, return_inverse=True, return_counts=True)
    report["guard2_label"] = {"index": j, "name": prod_cols[j], "distinct_test_probabilities": distinct[j], "share_of_test_rows_with_a_shared_probability": float((counts[inv] > 1).mean())}

    X_df, feat_names = featurize(X_raw, prod_cols)
    del X_raw
    cat_cols, num_cols = split_cat_num(feat_names, prod_cols)
    pre = build_preprocess(cat_cols, num_cols)
    X_tr = X_df.iloc[tr_idx]
    _log("fitting the preprocessor on the training rows")
    pre.fit(X_tr)
    X_tr_t = np.ascontiguousarray(pre.transform(X_tr), dtype=np.float32)
    X_te_t = np.ascontiguousarray(pre.transform(X_df.iloc[te_idx]), dtype=np.float32)
    del X_df, X_tr
    _log(f"retraining label {j} ({prod_cols[j]}) of the unweighted configuration")
    model = PerLabelScalePosLGBM(
        n_estimators=int(meta["n_trees"]),
        learning_rate=float(meta["learning_rate"]),
        num_leaves=int(meta["num_leaves"]),
        random_state=int(meta["random_state"]),
        weighted=False,
    )
    model.fit(X_tr_t, Y[tr_idx][:, j : j + 1])
    p_new = model.predict_proba_matrix(X_te_t)[:, 0].astype(np.float32)
    guard2 = bool(np.array_equal(p_new, col))
    report["guard2_retrained_column_identical"] = guard2
    report["guard2_cells_differing"] = int((p_new != col).sum())
    _log(f"guard 2 (retrained test column byte-identical): {guard2}")
    if not guard2:
        report["result"] = "STOPPED: guard 2 failed"
        Path(str(args.out) + ".report.json").write_text(json.dumps(report, indent=2), encoding="utf-8", newline="\n")
        return 3

    te_ncod = ncod[te_idx]
    te_month = month[te_idx]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.out.with_name(args.out.stem + ".partial.npz")
    np.savez_compressed(tmp, te_ncodpers=te_ncod, te_month=te_month)
    tmp.replace(args.out)
    months, per_month = np.unique(te_month, return_counts=True)
    report["test_rows"] = {
        "n": int(len(te_idx)),
        "n_customers": int(np.unique(te_ncod).size),
        "months": {int(m): int(c) for m, c in zip(months, per_month)},
        "rows_per_customer_max": int(np.unique(te_ncod, return_counts=True)[1].max()),
    }
    report["output"] = {"file": args.out.name, "sha256": _sha256(args.out), "keys": ["te_ncodpers", "te_month"]}
    report["result"] = "OK"
    report["elapsed_sec"] = round(time.time() - t0, 1)
    Path(str(args.out) + ".report.json").write_text(json.dumps(report, indent=2), encoding="utf-8", newline="\n")
    _log(f"wrote {args.out} ({report['test_rows']['n_customers']:,} customers)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
