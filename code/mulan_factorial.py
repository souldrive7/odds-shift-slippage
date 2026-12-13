"""The factorial on public MULAN multi-label benchmarks: one LightGBM per label, trained to 600 trees with
predictions saved every 60 trees, for three arms x six leaf-step caps x six row draws (108 configs per dataset).

Written on 2026-09-24, before the plan PREREG_v4 was registered, to the shared engineering spec of the factorial
(arms, caps, draws, config names and output layout are identical to the Santander branch). This script trains and
writes predictions only; it computes no metric.

Data     the rule the plan states: the four MULAN datasets with the most labels among those whose earlier uncapped
         run finished in under 1,200 s, i.e. corel5k (374 labels), bibtex (159), corel16k (153; sample 001, the split
         the earlier Corel16k run used, mulan_dose.FILE_STEM) and enron (53). The MULAN ARFF/XML files are fetched
         once by URL into a local cache (--fetch-only) and pinned by the SHA-256 that the earlier MULAN runs recorded
         (PINNED below); training runs read only the cache and never touch the network.
         Features are the raw ARFF values: trees need no scaling, so the per-file z-score of
         mulan_io.parse_mulan_arff is not applied (mulan_io.parse_mulan_arff_raw).
Split    the MULAN test file is the test set. The train file is permuted with np.random.default_rng(42); the first
         floor(3n/5) rows of the permutation are the fit rows, the rest the validation rows (used by the analysis
         for cap/checkpoint selection and isotonic calibration).
         A dataset published as ONE file without a train/test split (SINGLE_FILE: bookmarks): all n rows are
         permuted with np.random.default_rng(42); the first floor(7n/10) rows of that permutation are the "train
         file" (in permutation order), the rest the test set; then the 60/40 split above and the draws below,
         exactly as for the other datasets.
PREREG_v5 (code written 2026-09-25, before prereg/PREREG_v5_factorial.md is registered): the MULAN dataset bookmarks
         (tag suggestion, 208 labels, one file). It is kept out of DATASETS (V5_DATASETS), so the default of a run
         is the four datasets of PREREG_v4, unchanged; its runs record PLAN_V5 (--plan, which must name each
         requested dataset's own plan, and whose file must have a commit unless --allow-uncommitted).
PREREG_v6 (code written 2026-09-25, before prereg/PREREG_v6_factorial.md is registered): arms wh and w0h with the
         milder weight sqrt(n_neg/n_pos) on the four PREREG_v4 datasets (V6_CONFIGS, 72 per dataset; not bookmarks):
         wh as scale_pos_weight from the default start, w0h as per-row sample weights (positives w, negatives 1)
         with boost_from_average, i.e. started at the weighted prior logit(pi) + ln w. They run alone, with
         --plan prereg/PREREG_v6_factorial.md (then the default --configs), into their own output root; the twin is
         PREREG_v4's fx_n_*, not retrained.
PREREG_v8 (code written 2026-09-27, before prereg/PREREG_v8_factorial.md is registered): arm n0, the unweighted twin
         started where w0 starts (no weight, boost_from_average=False, margin 0), on the four PREREG_v4 datasets, at
         caps 2, 5 and inf on the draws h0..h4 (V8_CONFIGS; the plan lists the cells, w0's registered cells or cap 2
         with w0's trees where w0's cap is 1 or less, and the queue passes them with --configs). Below a cap of 2 an
         unweighted booster cannot take its first step from margin 0 (see V8_CAPS). It runs alone, with
         --plan prereg/PREREG_v8_factorial.md, into its own output root; w0 is PREREG_v4's, not retrained.
Draws    on the fit rows: `full`, and `h0`..`h4` = np.random.default_rng(10 + s).random(n_fit) < 0.5.
Learner  LGBMClassifier per label: 600 trees, learning_rate 0.05, num_leaves 31, random_state 42,
         force_row_wise=True, verbose=-1, every other parameter at its default.
         w   scale_pos_weight = n_neg / max(n_pos, 1) on the rows fitted, default start (boost_from_average)
         w0  the same weight, boost_from_average=False: the trees start at margin 0, the weighted prior
         n   no weight, default start
         cap max_delta_step in {0.3, 0.7, 1, 2, 5}; `inf` = not set (LightGBM's 0.0, no cap)
         A label without a positive in the fitted rows (common in corel5k, and more so in the half draws) is not
         trained: probability 0 for every row at every checkpoint, flagged "constant": true in run_meta (a label
         without a negative, which MULAN does not have, gets probability 1 and the same flag).
Budget   raw margins accumulated block by block (predict(raw_score=True, start_iteration=a, num_iteration=b-a))
         at the checkpoints 60, 120, ..., 600, then the sigmoid; equal to the library's predict_proba at that
         number of trees (asserted by --selftest).

Outputs (every file written atomically; a config whose last checkpoint exists is skipped, so a run resumes):
  <out-root>/<dataset>/<config>/run_meta.json           config fields, checkpoints, n_train, n_train_full,
                                                        per_label, provenance, timings, dataset SHA-256
  <out-root>/<dataset>/<config>/T{k}/predictions.npz    p_te, p_va (float32), Y_te, Y_va (int8)
  <out-root>/<dataset>/<config>/T{k}/run_meta.json      the config's run_meta plus "checkpoint": k
  config = fx_{arm}_c{cap}_{draw}, cap tags 0.3 0.7 1 2 5 inf, e.g. fx_w0_cinf_h3, fx_n_c2_full

Usage (the cache and the output root are always given on the command line):
  python code/mulan_factorial.py --fetch-only --data-dir <cache>             # download and verify, compute nothing
  python code/mulan_factorial.py --selftest                                  # synthetic data only, under a minute
  python code/mulan_factorial.py --machine-code A --n-jobs 16 --data-dir <cache> --out-root <out>   # all four
  python code/mulan_factorial.py --machine-code A --data-dir <cache> --out-root <out> --datasets enron --configs fx_w_c2_full,fx_n_c2_full
  python code/mulan_factorial.py --fetch-only --data-dir <cache> --datasets bookmarks
  python code/mulan_factorial.py --machine-code A --n-jobs 16 --data-dir <cache> --out-root <out> --datasets bookmarks --plan prereg/PREREG_v5_factorial.md
With --n-jobs > 1 the labels of a config are trained in a process pool and every LightGBM runs with num_threads=1.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import sys
import tempfile
import time
import urllib.request
import warnings
from collections.abc import Iterator, Sequence
from concurrent.futures import ProcessPoolExecutor
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mulan_io  # noqa: E402
from mulan_dose import FILE_STEM  # noqa: E402
from run_provenance import MACHINE_CODES, provenance  # noqa: E402

# the plan's rule: the four MULAN datasets with the most labels among those whose earlier uncapped run finished in
# under 1,200 s, in the order of their label counts (374, 159, 153, 53)
DATASETS = ("corel5k", "bibtex", "corel16k", "enron")
PLAN = "prereg/PREREG_v4_factorial.md"  # the registration recorded in every run's provenance (the default of --plan)
# PREREG_v5 (2026-09-25): one more benchmark, run only when named (--datasets bookmarks) and under its own plan
V5_DATASETS = ("bookmarks",)
PLAN_V5 = "prereg/PREREG_v5_factorial.md"
KNOWN_DATASETS = DATASETS + V5_DATASETS
DATASET_PLAN: dict[str, str] = {**{name: PLAN for name in DATASETS}, **{name: PLAN_V5 for name in V5_DATASETS}}
SINGLE_FILE = ("bookmarks",)  # published as one ARFF without a train/test split: the split is made here (split_single_file)
# the data cache and the output root are given on the command line (no machine path is written into the code)

# SHA-256 and byte count of every MULAN file, as fetched by the earlier runs: the fetch_provenance of
# artifacts/results/canonical/mulan_dose_response.json (corel5k, bibtex, enron) and mulan_dose_response_corel16k.json
# (Corel16k001).
PINNED: dict[str, tuple[str, int]] = {
    "corel5k/Corel5k.xml": ("54ef6a6ccb7ca9b77524052b34b306d5d501661a5609b9d1cc7085b2b597679d", 11222),
    "corel5k/Corel5k-train.arff": ("d285b9e44171c3e760a7cb7fbceb68d7212fe6d0ffe3cd249f0e03cc55fe0b39", 7879772),
    "corel5k/Corel5k-test.arff": ("1907f52eb64cac755e24265990c6674ca209ebd868a967d9d0a36ef42e888cac", 895771),
    "bibtex/bibtex.xml": ("08fe20013c1e75dcf1888c185f5187c95e76495b8518ce289b4d3afce38d1232", 5880),
    "bibtex/bibtex-train.arff": ("8dcc9de6e0b2cebaec8c1f4fac78431adeeb73cfd3ab879b530a66d366e59174", 2292961),
    "bibtex/bibtex-test.arff": ("9b03329cde64d3f994bdf7fbbac3f3b10fe185c311cb9ae725475f59c7f3f922", 1215637),
    "corel16k/Corel16k001.xml": ("98dd73595b67dff0681c9af9993e251de40ba414b4c0792821bd5b51022f38bf", 4650),
    "corel16k/Corel16k001-train.arff": ("f40d018199f2f0821162548dae679f08661f3108964291f97b94fb2e775dbba1", 6793086),
    "corel16k/Corel16k001-test.arff": ("1b948b57684403b4973e54c9eba17cf077fd64be888727e783e8d0d166f956ee", 2295221),
    "enron/enron.xml": ("ed40c92d7f613eed51714912cab10dddc4ce456262137d8fef230d44c7f4457b", 1604),
    "enron/enron-train.arff": ("2988cefc1cdf7a8004a20ef84615cc8fa1b5d7434c16687283b41454e2d9d194", 607799),
    "enron/enron-test.arff": ("2f3aad54a8f54caaab4ab01246fe9dd385ba944a2633028f52747b57eac5474e", 324140),
    # bookmarks (PREREG_v5): no earlier MULAN run fetched it, so there is no fetch_provenance to copy. Pinned from the
    # fetch of 2026-09-24 15:40 UTC from the same mirror (mulan_io.BASE); the git blob SHA-1 of both files equalled the GitHub
    # listing of tsoumakas/mulan master (bookmarks.xml 3b8d1022..., bookmarks.arff a4811320...).
    "bookmarks/bookmarks.xml": ("710acecc1aa359f357df8766e9359190e2788c05e4927bc73dc280d3b80c9d97", 7547),
    "bookmarks/bookmarks.arff": ("5ce6788f4ed7704bb9b0f474b504c840055c68380f94f2889bc1e2a36bf5efd8", 73273832),
}
PIN_SOURCE_V5 = "the first fetch (2026-09-24 UTC); no earlier MULAN run fetched this dataset"

T_MAX = 600
CHECKPOINTS: tuple[int, ...] = tuple(range(60, T_MAX + 1, 60))
LEARNING_RATE = 0.05
NUM_LEAVES = 31
RANDOM_STATE = 42
SPLIT_SEED = 42
SINGLE_FILE_TRAIN = (7, 10)  # a SINGLE_FILE dataset: the first floor(7n/10) permuted rows are the train file
DRAW_SEED0 = 10
DRAW_FRAC = 0.5

ARMS = ("w", "w0", "n")
CAPS: dict[str, float] = {"0.3": 0.3, "0.7": 0.7, "1": 1.0, "2": 2.0, "5": 5.0, "inf": math.inf}
DRAWS = ("full", "h0", "h1", "h2", "h3", "h4")
CONFIG_RE = re.compile(r"^fx_(w|w0|n)_c(0\.3|0\.7|1|2|5|inf)_(full|h[0-4])$")


def config_name(arm: str, cap: str, draw: str) -> str:
    return f"fx_{arm}_c{cap}_{draw}"


def _cfg(arm: str, cap: str, draw: str) -> dict:
    return {
        "arm": arm,
        "weighted": arm != "n",
        "boost_from_average": arm != "w0",
        "cap": cap,
        "max_delta_step": 0.0 if cap == "inf" else CAPS[cap],  # 0.0 = LightGBM's "no cap"; not passed for inf
        "draw": draw,
        "draw_seed": None if draw == "full" else DRAW_SEED0 + int(draw[1:]),
        "draw_frac": None if draw == "full" else DRAW_FRAC,
    }


CONFIGS: dict[str, dict] = {config_name(a, c, d): _cfg(a, c, d) for d in DRAWS for c in CAPS for a in ARMS}

# PREREG_v6 (code written 2026-09-25, before prereg/PREREG_v6_factorial.md is registered): the milder weight
# w_j = sqrt(n_neg/n_pos) on the fitted rows, on the four PREREG_v4 datasets only (not bookmarks). wh: scale_pos_weight,
# default start; w0h: the same weight as per-row sample weights with boost_from_average on, so the trees start at the
# weighted prior logit(pi_j) + ln w_j. Caps, draws and checkpoints as PREREG_v4; the twin is PREREG_v4's fx_n_*.
PLAN_V6 = "prereg/PREREG_v6_factorial.md"
V6_ARMS = ("wh", "w0h")
V6_CONFIG_RE = re.compile(r"^fx_(wh|w0h)_c(0\.3|0\.7|1|2|5|inf)_(full|h[0-4])$")


def _cfg_v6(arm: str, cap: str, draw: str) -> dict:
    return {**_cfg("w", cap, draw), "arm": arm, "weight": "sqrt(n_neg / max(n_pos, 1))",
            "weight_applied_as": "per-row sample weights (positives w_j, negatives 1)" if arm == "w0h" else "scale_pos_weight"}


V6_CONFIGS: dict[str, dict] = {config_name(a, c, d): _cfg_v6(a, c, d) for d in DRAWS for c in CAPS for a in V6_ARMS}

# PREREG_v8 (code written 2026-09-27, before prereg/PREREG_v8_factorial.md is registered): the unweighted twin started
# at the weighted prior (n0) on the four PREREG_v4 datasets: no weight, boost_from_average=False, so the trees start at
# margin 0, which is W0's start for w_j = n_neg/n_pos. Caps 2, 5 and inf only: from margin 0 the unweighted Newton
# step of a leaf is 4 p_leaf - 2, inside (-2, 2), so at a cap of 2 or more the first tree splits as usual; at a cap c
# below 2 every candidate leaf with fewer than (2 - c)/4 positives clips to -c, and a label none of whose candidate
# leaves reaches that rate has no split with gain, so LightGBM writes a constant first tree instead (the label's
# prior, seen on synthetic data at caps 0.3 and 1; once, at cap 0.7, one clipped step that no later tree moved), and
# that label is not a twin started at margin 0 (selftest_v8_start shows the prior case on one synthetic label; whether
# a real label is affected depends on how its positives concentrate in feature space, not on its prevalence alone).
# The plan places n0 on the draws h0..h4 only (no full-data configuration, no selection), and the queue passes the
# plan's cells explicitly (--configs is required).
PLAN_V8 = "prereg/PREREG_v8_factorial.md"
V8_ARMS = ("n0",)
V8_CAPS = ("2", "5", "inf")
V8_CONFIG_RE = re.compile(r"^fx_n0_c(2|5|inf)_(h[0-4])$")


def _cfg_v8(cap: str, draw: str) -> dict:
    return {**_cfg("n", cap, draw), "arm": "n0", "boost_from_average": False}


V8_CONFIGS: dict[str, dict] = {config_name("n0", c, d): _cfg_v8(c, d) for d in DRAWS if d != "full" for c in V8_CAPS}
# PREREG_v11 (code written 2026-09-29, before prereg/PREREG_v11_crossed.md is registered): n0 tuned like every other arm,
# i.e. on the whole PREREG_v4 grid (every cap, full fit rows and h0..h4, 36 configurations per dataset), written under its
# own output root; the cells PREREG_v8 ran are recomputed there (the fits are deterministic, so they must equal PREREG_v8's
# files byte for byte). Below a cap of 2 a label's first tree from margin 0 can be constant (the comment above);
# per_label records it (first_tree_constant) for every n0 fit.
PLAN_V11 = "prereg/PREREG_v11_crossed.md"
V11_CONFIGS: dict[str, dict] = {config_name("n0", c, d): V8_CONFIGS.get(config_name("n0", c, d)) or _cfg_v8(c, d) for d in DRAWS for c in CAPS}
ALL_CONFIGS: dict[str, dict] = {**CONFIGS, **V6_CONFIGS, **V11_CONFIGS, **V8_CONFIGS}
# PREREG_v12 (a) (code written 2026-09-29, before prereg/PREREG_v12_folds.md is registered): the same 36 n0 configurations
# on bookmarks (PREREG_v5's dataset), under its own output root.
PLAN_V12 = "prereg/PREREG_v12_folds.md"
# PREREG_v13 (a) (code written 2026-09-30, before prereg/PREREG_v13_halves.md is registered): every arm (w, w0, n, n0) at
# any cap on two complementary halves k0, k1 of the fit rows of the four PREREG_v4 benchmarks, under its own output root.
PLAN_V13 = "prereg/PREREG_v13_halves.md"
# PREREG_v15 (code written 2026-10-01, before prereg/PREREG_v15_seed.md is registered): registered cells of any dataset
# retrained under a second learner seed (--seed, not RANDOM_STATE); a determinism check, no new configuration.
PLAN_V15 = "prereg/PREREG_v15_seed.md"
HALF_SEED = 20
V13_CONFIGS: dict[str, dict] = {
    config_name(a, c, d): (_cfg_v8(c, d) if a == "n0" else _cfg(a, c, d)) for d in ("k0", "k1") for c in CAPS for a in ("w", "w0", "n", "n0")
}
ALL_CONFIGS.update(V13_CONFIGS)
SCALE_POS_DOC = {  # run_meta's "scale_pos_weight" field of the PREREG_v6 arms (per_label records each label's weight)
    "wh": "sqrt(n_neg / max(n_pos, 1)) on the rows fitted, per label (per_label)",
    "w0h": "not set: sqrt(n_neg / max(n_pos, 1)) on the rows fitted enters as per-row sample weights of the positives (per_label)",
}


def _log(msg: str) -> None:
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


# ---------------------------------------------------------------- atomic writes (LF, UTF-8, no BOM)
def _atomic_write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


def _atomic_savez(path: Path, **arrays: np.ndarray) -> None:
    # The temp name must itself end in .npz -- np.savez_compressed appends .npz otherwise.
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.stem + ".partial.npz")
    np.savez_compressed(tmp, **arrays)
    os.replace(tmp, path)


def _atomic_write_bytes(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".partial")
    tmp.write_bytes(raw)
    os.replace(tmp, path)


# ---------------------------------------------------------------- data: cache, pins, parse, split
def dataset_files(name: str) -> list[str]:
    """Relative paths (as on the MULAN mirror and in the cache) of the label XML, the train and the test ARFF; for a
    SINGLE_FILE dataset the label XML and its one ARFF."""
    stem = FILE_STEM.get(name, name)
    if name in SINGLE_FILE:
        return [f"{name}/{stem}.xml", f"{name}/{stem}.arff"]
    return [f"{name}/{stem}.xml", f"{name}/{stem}-train.arff", f"{name}/{stem}-test.arff"]


def check_pinned(rel: str, raw: bytes) -> str:
    """SHA-256 of `raw`; refuses bytes that differ from the earlier fetch of the same file."""
    sha = hashlib.sha256(raw).hexdigest()
    pin_sha, pin_bytes = PINNED[rel]
    if sha != pin_sha or len(raw) != pin_bytes:
        raise SystemExit(f"{rel}: SHA-256 {sha} ({len(raw)} bytes) differs from the earlier fetch {pin_sha} ({pin_bytes} bytes)")
    return sha


def fetch(data_dir: Path, names: Sequence[str]) -> dict[str, dict]:
    """Download the files of `names` that are not cached yet, verify every file against PINNED, and record
    <data_dir>/fetch_provenance.json. The only function that uses the network."""
    prov_path = data_dir / "fetch_provenance.json"
    prov: dict[str, dict] = json.loads(prov_path.read_text(encoding="utf-8")) if prov_path.exists() else {}
    for name in names:
        for rel in dataset_files(name):
            dest = data_dir / rel
            url = mulan_io.BASE.format(rel)
            if dest.exists():
                raw, fetched_at = dest.read_bytes(), prov.get(rel, {}).get("fetched_at")
            else:
                _log(f"downloading {url}")
                raw, fetched_at = urllib.request.urlopen(url, timeout=300, context=mulan_io._CTX).read(), _now()
            sha = check_pinned(rel, raw)
            if not dest.exists():
                _atomic_write_bytes(dest, raw)
            if name in V5_DATASETS:  # no earlier run fetched it: the pin is the first fetch itself (see PINNED)
                prov[rel] = {"url": url, "sha256": sha, "bytes": len(raw), "matches_pin": True, "pin": PIN_SOURCE_V5, "fetched_at": fetched_at}
                _log(f"  {dest}  sha256 {sha}  ({len(raw)} bytes) matches the pin ({PIN_SOURCE_V5})")
                continue
            prov[rel] = {"url": url, "sha256": sha, "bytes": len(raw), "matches_earlier_fetch": True, "fetched_at": fetched_at}
            _log(f"  {dest}  sha256 {sha}  ({len(raw)} bytes) matches the earlier fetch")
    _atomic_write_json(prov_path, prov)
    return prov


def read_cached(data_dir: Path, name: str) -> tuple[dict[str, str], dict[str, dict]]:
    """The cached files of one dataset as text, each verified against PINNED (no network)."""
    texts: dict[str, str] = {}
    files: dict[str, dict] = {}
    for rel in dataset_files(name):
        path = data_dir / rel
        if not path.exists():
            raise SystemExit(f"{path} is missing: run --fetch-only first (training runs never download)")
        raw = path.read_bytes()
        files[rel] = {"url": mulan_io.BASE.format(rel), "sha256": check_pinned(rel, raw), "bytes": len(raw)}
        texts[rel] = raw.decode("utf-8", "ignore")
    return texts, files


@dataclass
class Prepared:
    """The arrays every config of one dataset shares: fit rows (before the draw), validation and test rows."""

    x_fit: np.ndarray
    y_fit: np.ndarray
    x_va: np.ndarray
    y_va: np.ndarray
    x_te: np.ndarray
    y_te: np.ndarray
    label_names: list[str]
    split: dict


def split_train_file(n: int) -> tuple[np.ndarray, np.ndarray]:
    """Fit and validation row indices of the MULAN train file: the first floor(3n/5) rows of
    np.random.default_rng(42).permutation(n), and the rest (both in permutation order)."""
    perm = np.random.default_rng(SPLIT_SEED).permutation(n)
    n_fit = n * 3 // 5
    return perm[:n_fit], perm[n_fit:]


def split_single_file(n: int) -> tuple[np.ndarray, np.ndarray]:
    """Train-file and test row indices of a SINGLE_FILE dataset of n rows: the first floor(7n/10) rows of
    np.random.default_rng(42).permutation(n), and the rest (both in permutation order)."""
    perm = np.random.default_rng(SPLIT_SEED).permutation(n)
    n_train_file = n * SINGLE_FILE_TRAIN[0] // SINGLE_FILE_TRAIN[1]
    return perm[:n_train_file], perm[n_train_file:]


def draw_mask(draw: str, n_fit: int) -> np.ndarray | None:
    """None for `full`; for `h{s}` the 50% row mask np.random.default_rng(10 + s).random(n_fit) < 0.5."""
    if draw == "full":
        return None
    if draw.startswith("k"):  # PREREG_v13 (a): two complementary halves, rows permutation(n_fit, seed 20)[k::2]
        mask = np.zeros(n_fit, dtype=bool)
        mask[np.random.default_rng(HALF_SEED).permutation(n_fit)[int(draw[1:])::2]] = True
        return mask
    return np.random.default_rng(DRAW_SEED0 + int(draw[1:])).random(n_fit) < DRAW_FRAC


def prepare(x_tr: np.ndarray, y_tr: np.ndarray, x_te: np.ndarray, y_te: np.ndarray, label_names: list[str], file_split: dict | None = None) -> Prepared:
    """file_split: the record of split_single_file for a SINGLE_FILE dataset (None: a MULAN train and test file)."""
    fit_idx, va_idx = split_train_file(len(x_tr))
    head = {"test": "the MULAN test file"} if file_split is None else file_split
    split = {
        **head,
        "n_train_file": int(len(x_tr)),
        "perm_seed": SPLIT_SEED,
        "fit_rows": "first floor(3n/5) rows of np.random.default_rng(42).permutation(n); validation = the rest",
        "fit_idx_sha256": hashlib.sha256(fit_idx.astype(np.int64).tobytes()).hexdigest(),
    }
    y_tr = np.asarray(y_tr).astype(np.int8)
    return Prepared(x_tr[fit_idx], y_tr[fit_idx], x_tr[va_idx], y_tr[va_idx], x_te, np.asarray(y_te).astype(np.int8), list(label_names), split)


def prepare_single_file(x: np.ndarray, y: np.ndarray, label_names: list[str]) -> Prepared:
    """A SINGLE_FILE dataset: the train file and test set of split_single_file, then prepare() as for every dataset."""
    tr_idx, te_idx = split_single_file(len(x))
    file_split = {
        "test": "the last n - floor(7n/10) rows of np.random.default_rng(42).permutation(n) of the one MULAN file",
        "n_file": int(len(x)),
        "file_perm_seed": SPLIT_SEED,
        "train_file_rows": "first floor(7n/10) rows of np.random.default_rng(42).permutation(n), in that order",
        "train_file_idx_sha256": hashlib.sha256(tr_idx.astype(np.int64).tobytes()).hexdigest(),
    }
    return prepare(x[tr_idx], y[tr_idx], x[te_idx], y[te_idx], label_names, file_split)


def load_dataset(data_dir: Path, name: str) -> tuple[Prepared, dict[str, dict]]:
    """Parse the cached files of one dataset (raw features) and split them. Returns the arrays and the file SHA-256."""
    texts, files = read_cached(data_dir, name)
    if name in SINGLE_FILE:
        xml, one = dataset_files(name)
        labels = mulan_io.parse_labels_xml(texts[xml])
        x, y, names = mulan_io.parse_mulan_arff_raw(texts[one], labels)
        del texts
        return prepare_single_file(x, y, names), files
    xml, train, test = dataset_files(name)
    labels = mulan_io.parse_labels_xml(texts[xml])
    x_tr, y_tr, names_tr = mulan_io.parse_mulan_arff_raw(texts[train], labels)
    x_te, y_te, names_te = mulan_io.parse_mulan_arff_raw(texts[test], labels)
    if names_tr != names_te or x_tr.shape[1] != x_te.shape[1]:
        raise SystemExit(f"{name}: train and test files disagree on the labels or the feature count")
    return prepare(x_tr, y_tr, x_te, y_te, names_tr), files


# ---------------------------------------------------------------- learner and checkpoints
@contextmanager
def _quiet() -> Iterator[None]:
    # scikit-learn's feature-name check warns on every predict of a LightGBM 4.6 model fitted on a bare array
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="X does not have valid feature names")
        yield


def lgbm_params(arm: str, cap: float, num_threads: int | None = None, seed: int = RANDOM_STATE) -> dict:
    """LGBMClassifier arguments shared by every label of a config (scale_pos_weight is added per label)."""
    params: dict[str, Any] = {
        "n_estimators": T_MAX,
        "learning_rate": LEARNING_RATE,
        "num_leaves": NUM_LEAVES,
        "random_state": int(seed),
        "force_row_wise": True,
        "verbose": -1,
    }
    if arm in ("w0", "n0"):  # n0 (PREREG_v8): the unweighted twin started where w0 starts, margin 0
        params["boost_from_average"] = False
    if math.isfinite(cap):
        params["max_delta_step"] = float(cap)
    if num_threads is not None:
        params["num_threads"] = int(num_threads)
    return params


def label_weight(arm: str, y: np.ndarray) -> float:
    """The weight of one label on the rows fitted: n_neg / max(n_pos, 1) for w and w0, its square root for the
    PREREG_v6 arms wh and w0h, 1 (not set) for n and for n0 (PREREG_v8)."""
    if arm in ("n", "n0"):
        return 1.0
    n_pos = int(np.sum(y))
    r = float((len(y) - n_pos) / max(n_pos, 1))
    return math.sqrt(r) if arm in V6_ARMS else r


def train_label(x: np.ndarray, y: np.ndarray, arm: str, cap: float, num_threads: int | None = None, seed: int = RANDOM_STATE) -> Any:
    """w, w0, wh: the weight as scale_pos_weight; w0h: as per-row sample weights (positives w, negatives 1), so that
    boost_from_average starts the trees at the weighted prior logit(pi) + ln w."""
    from lightgbm import LGBMClassifier

    params = lgbm_params(arm, cap, num_threads, seed)
    if arm == "w0h":
        return LGBMClassifier(**params).fit(x, y, sample_weight=np.where(y == 1, label_weight(arm, y), 1.0))
    if arm not in ("n", "n0"):
        params["scale_pos_weight"] = label_weight(arm, y)
    return LGBMClassifier(**params).fit(x, y)


def checkpoint_margins(clf: Any, x: np.ndarray, checkpoints: Sequence[int] = CHECKPOINTS) -> np.ndarray:
    """(len(checkpoints), n) raw margins: each block of trees added to the margin of the previous checkpoint.
    A model that stopped early (no split left) gets nothing from the blocks past its last tree."""
    out = np.empty((len(checkpoints), len(x)))
    m = np.zeros(len(x))
    a = 0
    with _quiet():
        for i, b in enumerate(checkpoints):
            m = m + clf.predict(x, raw_score=True, start_iteration=a, num_iteration=b - a)
            out[i] = m
            a = b
    return out


def sigmoid(z: np.ndarray) -> np.ndarray:
    with np.errstate(over="ignore"):
        return 1.0 / (1.0 + np.exp(-z))


def fit_label(x: np.ndarray, y: np.ndarray, x_evals: Sequence[np.ndarray], arm: str, cap: float, num_threads: int | None, seed: int = RANDOM_STATE) -> tuple[dict, list[np.ndarray]]:
    """Train one label; returns its timing record and the checkpoint margins on every evaluation set."""
    t0 = time.perf_counter()
    clf = train_label(x, y, arm, cap, num_threads, seed)
    t1 = time.perf_counter()
    margins = [checkpoint_margins(clf, xe) for xe in x_evals]
    rec = {"fit_sec": round(t1 - t0, 3), "predict_sec": round(time.perf_counter() - t1, 3), "n_iterations": int(clf.booster_.current_iteration())}
    if arm == "n0":  # started at margin 0: is the first tree constant (PREREG_v8 0 (vii))? recorded, never used by a rule
        with _quiet():
            m1 = clf.predict(x, raw_score=True, start_iteration=0, num_iteration=1)
        rec.update(first_tree_constant=bool(np.ptp(m1) < 1e-12), first_tree_value_median=float(np.median(m1)))
    return rec, margins


_WORKER: dict[str, Any] = {}


def _init_worker(x: np.ndarray, y: np.ndarray, x_evals: tuple[np.ndarray, ...], arm: str, cap: float, seed: int = RANDOM_STATE) -> None:
    _WORKER.update(x=x, y=y, x_evals=x_evals, arm=arm, cap=cap, seed=seed)


def _pool_task(j: int) -> tuple[dict, list[np.ndarray]]:
    w = _WORKER
    return fit_label(w["x"], w["y"][:, j], w["x_evals"], w["arm"], w["cap"], num_threads=1, seed=w["seed"])


# ---------------------------------------------------------------- one config
def config_done(out_dir: Path) -> bool:
    last = out_dir / f"T{CHECKPOINTS[-1]}"
    return (last / "predictions.npz").exists() and (last / "run_meta.json").exists()


def run_config(cname: str, data: Prepared, out_dir: Path, *, dataset: str, files: dict, load_sec: float, n_jobs: int, machine_code: str | None, allow_uncommitted: bool, plan: str = PLAN, seed: int = RANDOM_STATE) -> dict:
    """Train every label of one config, then write run_meta.json and the checkpoint directories (T600 last)."""
    cfg = ALL_CONFIGS[cname]
    arm, cap = cfg["arm"], CAPS[cfg["cap"]]
    mask = draw_mask(cfg["draw"], len(data.x_fit))
    x, y = (data.x_fit, data.y_fit) if mask is None else (data.x_fit[mask], data.y_fit[mask])
    prov = provenance(machine_code, allow_uncommitted, mask, plan=plan) if machine_code else None
    n, L = y.shape
    n_pos = y.sum(0).astype(int)
    constant = {j: (0.0 if n_pos[j] == 0 else 1.0) for j in range(L) if n_pos[j] in (0, n)}
    trained = [j for j in range(L) if j not in constant]
    num_threads = None if n_jobs == 1 else 1
    evals = (data.x_te, data.x_va)

    t0 = time.perf_counter()
    if n_jobs == 1 or len(trained) <= 1:
        results = [fit_label(x, y[:, j], evals, arm, cap, num_threads, seed) for j in trained]
    else:
        workers = min(n_jobs, 61, len(trained))  # 61: the Windows ceiling of ProcessPoolExecutor
        with ProcessPoolExecutor(max_workers=workers, initializer=_init_worker, initargs=(x, y, evals, arm, cap, seed)) as ex:
            results = list(ex.map(_pool_task, trained))
    wall = time.perf_counter() - t0

    n_ck = len(CHECKPOINTS)
    p_te = np.zeros((n_ck, len(data.x_te), L))
    p_va = np.zeros((n_ck, len(data.x_va), L))
    by_label = dict(zip(trained, results, strict=True))
    per_label = []
    for j in range(L):
        rec = {"label": data.label_names[j], "n_pos": int(n_pos[j]), "scale_pos_weight": label_weight(arm, y[:, j]), "constant": j in constant}
        if j in constant:
            p_te[:, :, j] = constant[j]
            p_va[:, :, j] = constant[j]
            rec.update(fit_sec=0.0, n_iterations=0)
        else:
            r, (m_te, m_va) = by_label[j]
            p_te[:, :, j] = sigmoid(m_te)
            p_va[:, :, j] = sigmoid(m_va)
            rec.update(fit_sec=r["fit_sec"], n_iterations=r["n_iterations"])
            rec.update({k: r[k] for k in ("first_tree_constant", "first_tree_value_median") if k in r})
        per_label.append(rec)

    meta = {
        "generated_at": _now(),
        "script": "code/mulan_factorial.py",
        "dataset": dataset,
        "config": cname,
        **cfg,
        "checkpoints": list(CHECKPOINTS),
        "n_estimators": T_MAX,
        "learning_rate": LEARNING_RATE,
        "num_leaves": NUM_LEAVES,
        "random_state": int(seed),
        "lgbm_params": lgbm_params(arm, cap, num_threads, seed),
        "scale_pos_weight": None if arm in ("n", "n0") else SCALE_POS_DOC.get(arm, "n_neg / max(n_pos, 1) on the rows fitted, per label (per_label)"),
        "api": "lightgbm.LGBMClassifier per label; probabilities = sigmoid of raw margins accumulated block by block",
        "features": "raw ARFF values (mulan_io.parse_mulan_arff_raw, no z-score)",
        "n_train": int(n),
        "n_train_full": int(len(data.x_fit)),
        "n_val": int(len(data.x_va)),
        "n_test": int(len(data.x_te)),
        "n_labels": int(L),
        "n_features": int(x.shape[1]),
        "n_constant_labels": len(constant),
        "split": data.split,
        "files": files,
        "label_names": data.label_names,
        "per_label": per_label,
        "provenance": prov,
        "timings": {
            "load_sec": round(load_sec, 2),
            "fit_predict_wall_sec": round(wall, 2),
            "fit_sec_sum": round(sum(r["fit_sec"] for r, _ in results), 2),
            "predict_sec_sum": round(sum(r["predict_sec"] for r, _ in results), 2),
            "n_jobs": int(n_jobs),
            "lgbm_num_threads": num_threads,
        },
    }
    _atomic_write_json(out_dir / "run_meta.json", meta)
    for i, k in enumerate(CHECKPOINTS):
        ck = out_dir / f"T{k}"
        _atomic_savez(ck / "predictions.npz", p_te=p_te[i].astype(np.float32), p_va=p_va[i].astype(np.float32), Y_te=data.y_te.astype(np.int8), Y_va=data.y_va.astype(np.int8))
        _atomic_write_json(ck / "run_meta.json", {**meta, "checkpoint": k})
    _log(f"[{dataset}] {cname}: {L} labels ({len(constant)} constant) on {n} rows, fit+predict {wall:.1f}s wall")
    return meta


def run_prepared(data: Prepared, dataset: str, configs: Sequence[str], out_root: Path, *, files: dict, load_sec: float = 0.0, n_jobs: int = 1, machine_code: str | None = None, allow_uncommitted: bool = False, plan: str = PLAN, seed: int = RANDOM_STATE) -> list[str]:
    """Every config of one dataset that is not finished yet; returns the configs trained in this call."""
    done = []
    for cname in configs:
        out_dir = out_root / dataset / cname
        if config_done(out_dir):
            _log(f"[{dataset}] {cname}: T{CHECKPOINTS[-1]} exists, skipped")
            continue
        run_config(cname, data, out_dir, dataset=dataset, files=files, load_sec=load_sec, n_jobs=n_jobs, machine_code=machine_code, allow_uncommitted=allow_uncommitted, plan=plan, seed=seed)
        done.append(cname)
    return done


def run(datasets: Sequence[str], configs: Sequence[str], data_dir: Path, out_root: Path, *, n_jobs: int, machine_code: str, allow_uncommitted: bool, plan: str = PLAN, seed: int = RANDOM_STATE) -> None:
    for name in datasets:
        todo = [c for c in configs if not config_done(out_root / name / c)]
        if not todo:
            _log(f"[{name}] all {len(configs)} configs finished")
            continue
        t0 = time.perf_counter()
        data, files = load_dataset(data_dir, name)
        load_sec = time.perf_counter() - t0
        _log(f"[{name}] fit {data.x_fit.shape}, val {data.x_va.shape}, test {data.x_te.shape}, {len(data.label_names)} labels; {len(todo)} of {len(configs)} configs to train")
        run_prepared(data, name, todo, out_root, files=files, load_sec=load_sec, n_jobs=n_jobs, machine_code=machine_code, allow_uncommitted=allow_uncommitted, plan=plan, seed=seed)


# ---------------------------------------------------------------- self-tests (synthetic data only)
SELFTEST_CONFIGS = ("fx_w_c0.3_full", "fx_w0_cinf_h3", "fx_n_c2_full", "fx_w_c2_h0")


def synthetic_dataset(n_train: int = 300, n_test: int = 120, d: int = 6, seed: int = 0) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, list[str]]:
    """Four labels: common, rare, never positive in the train file, and one with a single positive placed on a
    fit row that the h0 draw leaves out (trained in `full`, constant in `h0`)."""
    rng = np.random.default_rng(seed)
    x_tr, x_te = rng.normal(size=(n_train, d)), rng.normal(size=(n_test, d))

    def labels(x: np.ndarray) -> np.ndarray:
        e = rng.normal(size=(len(x), 2))
        return np.stack([x[:, 0] + e[:, 0] > 0.7, x[:, 1] + e[:, 1] > 2.0, np.zeros(len(x), bool), np.zeros(len(x), bool)], axis=1).astype(np.int8)

    y_tr, y_te = labels(x_tr), labels(x_te)
    fit_idx, _ = split_train_file(n_train)
    left_out = np.flatnonzero(~draw_mask("h0", len(fit_idx)))[0]
    y_tr[fit_idx[left_out], 3] = 1
    return x_tr, y_tr, x_te, y_te, ["common", "rare", "never", "single"]


def selftest_checkpoints() -> float:
    """(a) The block-accumulated probability equals LGBMClassifier.predict_proba(X, num_iteration=k)[:, 1] at every
    checkpoint, for every arm, capped and uncapped, and for a model that stopped after its first tree."""
    x_tr, y_tr, x_te, _, _ = synthetic_dataset()
    fit_idx, _ = split_train_file(len(x_tr))
    x, y = x_tr[fit_idx], y_tr[fit_idx, 1]
    cases = [(arm, cap, x) for arm in ARMS for cap in (0.7, math.inf)]
    cases.append(("w0", math.inf, np.ones_like(x)))  # no split possible: LightGBM stops after one tree
    worst = 0.0
    for arm, cap, xx in cases:
        clf = train_label(xx, y, arm, cap)
        if xx is not x:
            assert clf.booster_.current_iteration() == 1, "the constant-feature case should stop after one tree"
        m = checkpoint_margins(clf, x_te)
        with _quiet():
            for i, k in enumerate(CHECKPOINTS):
                ref = clf.predict_proba(x_te, num_iteration=k)[:, 1]
                worst = max(worst, float(np.abs(sigmoid(m[i]) - ref).max()))
    assert worst <= 1e-6, f"checkpoint probabilities differ from predict_proba by {worst:.3g}"
    return worst


def selftest_w0_start() -> dict:
    """(e) w0 starts at margin 0; w and n start at LightGBM's boost-from-average logit(pi), which ignores the
    weight. Under a cap c the first tree moves the margin by at most learning_rate * c, so its margin pins the start."""
    x_tr, y_tr, _, _, _ = synthetic_dataset()
    fit_idx, _ = split_train_file(len(x_tr))
    x, y = x_tr[fit_idx], y_tr[fit_idx, 1]
    pi = float(y.mean())
    prior = math.log(pi / (1 - pi))
    bound = LEARNING_RATE * 0.3 + 1e-12
    assert abs(prior) > 10 * bound, "the synthetic label must have a prior far from 0.5"
    m1 = {}
    with _quiet():
        for arm in ARMS:
            m1[arm] = train_label(x, y, arm, 0.3).predict(x, raw_score=True, start_iteration=0, num_iteration=1)
    assert np.abs(m1["w0"]).max() <= bound, "w0 must start at margin 0"
    assert np.abs(m1["w"] - prior).max() <= bound and np.abs(m1["n"] - prior).max() <= bound, "w and n must start at logit(pi)"
    offset = float(np.mean(m1["w"] - m1["w0"]))
    assert abs(offset - prior) <= 2 * bound, f"w - w0 after one tree is {offset:.4f}, not the offset logit(pi) = {prior:.4f}"
    return {"logit_pi": prior, "first_tree_w_minus_w0": offset}


def selftest_split() -> None:
    for n in (7, 300, 4880):
        fit, va = split_train_file(n)
        assert len(fit) == n * 3 // 5 and len(fit) + len(va) == n
        assert np.array_equal(np.sort(np.concatenate([fit, va])), np.arange(n))
        assert np.array_equal(fit, split_train_file(n)[0])
    assert draw_mask("full", 100) is None
    for s in range(5):
        assert np.array_equal(draw_mask(f"h{s}", 100), np.random.default_rng(10 + s).random(100) < 0.5)


def selftest_parser() -> None:
    """parse_mulan_arff_raw returns the ARFF values unscaled, and parse_mulan_arff is exactly its z-score."""
    labels = {"lab_a", "lab_b"}
    head = "@relation r\n@attribute f1 numeric\n@attribute lab_a {0,1}\n@attribute f2 {red,green}\n@attribute lab_b {0,1}\n@data\n"
    dense = head + "1.5,1,green,0\n-2,0,red,1\n4,1,?,1\n"
    sparse = head + "{0 1.5,1 1,2 green}\n{0 -2,3 1}\n{0 4,1 1,3 1}\n"
    for text in (dense, sparse):
        x, y, names = mulan_io.parse_mulan_arff_raw(text, labels)
        assert names == ["lab_a", "lab_b"]
        assert np.array_equal(x, [[1.5, 1.0], [-2.0, 0.0], [4.0, 0.0]]) and np.array_equal(y, [[1, 0], [0, 1], [1, 1]])
        xz, yz = mulan_io.parse_mulan_arff(text, labels)
        assert xz.tobytes() == ((x - x.mean(0)) / (x.std(0) + 1e-9)).tobytes() and np.array_equal(yz, y)


def check_config_names() -> None:
    """(b) 3 arms x 6 caps x 6 draws, named fx_{arm}_c{cap}_{draw} with the spec's cap tags."""
    assert len(CONFIGS) == 108 and all(CONFIG_RE.match(c) for c in CONFIGS)
    assert {"fx_w0_cinf_h3", "fx_n_c2_full", "fx_w_c0.3_h0", "fx_w0_c0.7_h4", "fx_n_c1_h2", "fx_w_c5_full"} <= set(CONFIGS)
    assert tuple(CAPS) == ("0.3", "0.7", "1", "2", "5", "inf") and CHECKPOINTS == (60, 120, 180, 240, 300, 360, 420, 480, 540, 600)


V6_SELFTEST_CONFIGS = ("fx_wh_c2_full", "fx_w0h_cinf_h3")


def check_v6_config_names() -> None:
    """PREREG_v6: 2 arms x 6 caps x 6 draws, outside the PREREG_v4 grid, each with the cap, draw and default start
    (boost_from_average) of PREREG_v4's W at the same cell."""
    assert len(V6_CONFIGS) == 72 and all(V6_CONFIG_RE.match(c) for c in V6_CONFIGS) and not set(V6_CONFIGS) & set(CONFIGS)
    for name, cfg in V6_CONFIGS.items():
        w = CONFIGS[name.replace(f"fx_{cfg['arm']}_", "fx_w_", 1)]
        assert {k: cfg[k] for k in w if k != "arm"} == {k: v for k, v in w.items() if k != "arm"}, name
        assert cfg["arm"] in V6_ARMS and ALL_CONFIGS[name] is cfg


def selftest_v6_start() -> dict:
    """PREREG_v6: with constant features no split is possible, so with boost_from_average the raw score is the
    initial score: w0h (sample weights) starts at the weighted prior logit(pi) + ln sqrt(n_neg/n_pos), wh
    (scale_pos_weight) at LightGBM's default logit(pi)."""
    x_tr, y_tr, _, _, _ = synthetic_dataset()
    fit_idx, _ = split_train_file(len(x_tr))
    y = y_tr[fit_idx, 0]
    xc = np.ones((len(y), 3))
    pi = float(y.mean())
    prior, ln_w = math.log(pi / (1 - pi)), 0.5 * math.log((1 - pi) / pi)
    with _quiet():
        start = {arm: float(train_label(xc, y, arm, math.inf).predict(xc[:1], raw_score=True)[0]) for arm in V6_ARMS}
    assert abs(start["w0h"] - (prior + ln_w)) < 2e-7, (start, prior + ln_w)  # the sample weights are float32
    assert abs(start["wh"] - prior) < 2e-7 and abs(ln_w) > 0.3
    return {"logit_pi": prior, "ln_w": ln_w, **start}


def run_synthetic_v6(out_root: Path, n_jobs: int = 2) -> list[str]:
    x_tr, y_tr, x_te, y_te, names = synthetic_dataset()
    return run_prepared(prepare(x_tr, y_tr, x_te, y_te, names), "synthetic", V6_SELFTEST_CONFIGS, out_root, files={}, n_jobs=n_jobs)


def check_v6_run(out_root: Path) -> None:
    """The PREREG_v6 arms write the spec's layout, record their arm and weight, and w0h's first label equals a direct
    LGBMClassifier fit with the sample weights."""
    check_layout(out_root, "synthetic", V6_SELFTEST_CONFIGS)
    x_tr, y_tr, x_te, _, _ = synthetic_dataset()
    fit_idx, _ = split_train_file(len(x_tr))
    for cname in V6_SELFTEST_CONFIGS:
        d = out_root / "synthetic" / cname
        meta = json.loads((d / "run_meta.json").read_text(encoding="utf-8"))
        cfg = V6_CONFIGS[cname]
        assert meta["arm"] == cfg["arm"] and meta["weight_applied_as"] == cfg["weight_applied_as"] and meta["boost_from_average"] is True
        mask = draw_mask(cfg["draw"], len(fit_idx))
        y = y_tr[fit_idx][:, 0] if mask is None else y_tr[fit_idx][mask][:, 0]
        n_pos = int(y.sum())
        assert meta["per_label"][0]["scale_pos_weight"] == math.sqrt((len(y) - n_pos) / n_pos)
        x = x_tr[fit_idx] if mask is None else x_tr[fit_idx][mask]
        from lightgbm import LGBMClassifier

        kw = {} if cfg["arm"] == "w0h" else {"scale_pos_weight": math.sqrt((len(y) - n_pos) / n_pos)}
        cap = CAPS[cfg["cap"]]
        ref = LGBMClassifier(**lgbm_params(cfg["arm"], cap), **kw)
        ref = ref.fit(x, y, sample_weight=np.where(y == 1, math.sqrt((len(y) - n_pos) / n_pos), 1.0)) if cfg["arm"] == "w0h" else ref.fit(x, y)
        with np.load(d / f"T{CHECKPOINTS[-1]}" / "predictions.npz") as z, _quiet():
            assert np.abs(z["p_te"][:, 0] - ref.predict_proba(x_te)[:, 1]).max() < 1e-6


V8_SELFTEST_CONFIGS = ("fx_n0_c2_h3", "fx_n0_cinf_h0")


def check_v8_config_names() -> None:
    """PREREG_v8: one arm x 3 caps (2, 5, inf) x 5 draws (no full-data configuration), outside the earlier grids;
    each equals PREREG_v4's n at the same cell except for its name and its start (boost_from_average off)."""
    assert len(V8_CONFIGS) == 15 and all(V8_CONFIG_RE.match(c) for c in V8_CONFIGS)
    assert not set(V8_CONFIGS) & (set(CONFIGS) | set(V6_CONFIGS))
    skip = ("arm", "boost_from_average")
    for name, cfg in V8_CONFIGS.items():
        n = CONFIGS[name.replace("fx_n0_", "fx_n_", 1)]
        assert {k: cfg[k] for k in n if k not in skip} == {k: v for k, v in n.items() if k not in skip}, name
        assert cfg["arm"] == "n0" and cfg["boost_from_average"] is False and cfg["weighted"] is False and ALL_CONFIGS[name] is cfg


def selftest_v8_start() -> dict:
    """PREREG_v8: on the synthetic rare label (pi = 0.05, weak signal) n0 carries no weight (label_weight 1, no
    scale_pos_weight) and, at a cap of 2, starts at margin 0: its first tree splits and moves the margin by at most
    learning_rate * 2, while w0's at the same cap moves by at most learning_rate * 2 as well and n's first tree sits
    at logit(pi). At caps 0.3 and 1 none of this label's candidate leaves reaches (2 - c)/4 positives, so the
    unweighted Newton step from margin 0 (4 p_leaf - 2) is clipped in every leaf, no split has gain, and LightGBM
    writes a constant first tree instead (the prior, or one clipped step): such a label has no twin started at
    margin 0, which is why the plan's cells use caps of 2 or more (a label whose positives concentrate in some leaf
    still splits at a small cap; the condition is on the leaves, not on the prevalence). With constant features
    every arm's raw score is the library's constant tree, logit(pi)."""
    x_tr, y_tr, _, _, _ = synthetic_dataset()
    fit_idx, _ = split_train_file(len(x_tr))
    x, y = x_tr[fit_idx], y_tr[fit_idx, 1]
    pi = float(y.mean())
    prior = math.log(pi / (1 - pi))
    assert abs(prior) > 2.5, "the synthetic label must be rare (its Newton step from 0 clipped at a cap of 1)"
    assert label_weight("n0", y) == 1.0 and "scale_pos_weight" not in lgbm_params("n0", 2.0)
    assert lgbm_params("n0", 2.0)["boost_from_average"] is False and lgbm_params("n", 2.0).get("boost_from_average") is None
    xc = np.ones((len(y), 3))
    with _quiet():
        first = {arm: train_label(x, y, arm, 2.0).predict(x, raw_score=True, start_iteration=0, num_iteration=1) for arm in ("n0", "w0", "n")}
        small = {cap: train_label(x, y, "n0", cap).predict(x, raw_score=True, start_iteration=0, num_iteration=1) for cap in (0.3, 1.0)}
        const = {arm: float(train_label(xc, y, arm, math.inf).predict(xc[:1], raw_score=True)[0]) for arm in ("n0", "n")}
    bound = LEARNING_RATE * 2.0 + 1e-12
    assert np.abs(first["n0"]).max() <= bound and np.ptp(first["n0"]) > 1e-6, "n0 at cap 2 must start at margin 0 and split"
    assert np.abs(first["w0"]).max() <= bound and np.abs(first["n"] - prior).max() <= bound
    for cap, m in small.items():
        assert np.ptp(m) < 1e-9, f"at cap {cap} the unweighted first tree from margin 0 is expected constant (all leaves clipped)"
        assert abs(m[0] - prior) < 1e-9 or abs(m[0]) <= LEARNING_RATE * cap + 1e-12, (cap, m[0], prior)
    assert abs(const["n0"] - prior) < 1e-9 and abs(const["n"] - prior) < 1e-9, (const, prior)
    return {"logit_pi": prior, "cap2_first_tree_max_abs": float(np.abs(first["n0"]).max()),
            "cap2_first_tree_range": float(np.ptp(first["n0"])), "small_cap_first_tree": {c: float(m[0]) for c, m in small.items()}}


def run_synthetic_v8(out_root: Path, n_jobs: int = 2) -> list[str]:
    x_tr, y_tr, x_te, y_te, names = synthetic_dataset()
    return run_prepared(prepare(x_tr, y_tr, x_te, y_te, names), "synthetic", V8_SELFTEST_CONFIGS, out_root, files={}, n_jobs=n_jobs)


def check_v8_run(out_root: Path) -> None:
    """The PREREG_v8 arm writes the spec's layout, records arm n0 with no weight and boost_from_average off, and its
    first label equals a direct unweighted LGBMClassifier fit with boost_from_average=False."""
    check_layout(out_root, "synthetic", V8_SELFTEST_CONFIGS)
    x_tr, y_tr, x_te, _, _ = synthetic_dataset()
    fit_idx, _ = split_train_file(len(x_tr))
    from lightgbm import LGBMClassifier

    for cname in V8_SELFTEST_CONFIGS:
        d = out_root / "synthetic" / cname
        meta = json.loads((d / "run_meta.json").read_text(encoding="utf-8"))
        cfg = V8_CONFIGS[cname]
        assert meta["arm"] == "n0" and meta["weighted"] is False and meta["boost_from_average"] is False and meta["scale_pos_weight"] is None
        assert meta["lgbm_params"]["boost_from_average"] is False and "scale_pos_weight" not in meta["lgbm_params"]
        mask = draw_mask(cfg["draw"], len(fit_idx))
        x = x_tr[fit_idx] if mask is None else x_tr[fit_idx][mask]
        y = y_tr[fit_idx][:, 0] if mask is None else y_tr[fit_idx][mask][:, 0]
        ref = LGBMClassifier(**lgbm_params("n0", CAPS[cfg["cap"]])).fit(x, y)
        with np.load(d / f"T{CHECKPOINTS[-1]}" / "predictions.npz") as z, _quiet():
            assert np.abs(z["p_te"][:, 0] - ref.predict_proba(x_te)[:, 1]).max() < 1e-6


def check_datasets() -> None:
    """The four datasets of the plan's rule, each with its three files pinned; bookmarks (PREREG_v5) outside the
    default, with its two files pinned and its own plan."""
    assert DATASETS == ("corel5k", "bibtex", "corel16k", "enron") and V5_DATASETS == ("bookmarks",)
    assert set(PINNED) == {rel for name in KNOWN_DATASETS for rel in dataset_files(name)}
    assert dataset_files("bookmarks") == ["bookmarks/bookmarks.xml", "bookmarks/bookmarks.arff"]
    assert {DATASET_PLAN[n] for n in DATASETS} == {PLAN} and {DATASET_PLAN[n] for n in V5_DATASETS} == {PLAN_V5}


def selftest_single_file_split() -> None:
    """A SINGLE_FILE dataset: the first floor(7n/10) rows of np.random.default_rng(42).permutation(n) are the train
    file, the rest the test set; then the 60/40 split of the train file, exactly as for the other datasets. At the
    published size of bookmarks (87,856 rows): 36,899 fit, 24,600 validation and 26,357 test rows."""
    for n in (10, 301, 87856):
        tr, te = split_single_file(n)
        assert len(tr) == n * 7 // 10 and len(tr) + len(te) == n
        assert np.array_equal(np.concatenate([tr, te]), np.random.default_rng(42).permutation(n))
        assert np.array_equal(tr, split_single_file(n)[0])
    tr, te = split_single_file(87856)
    assert (len(split_train_file(len(tr))[0]), len(split_train_file(len(tr))[1]), len(te)) == (36899, 24600, 26357)
    n = 301
    x = np.arange(2 * n, dtype=np.float64).reshape(n, 2)
    y = (np.arange(n)[:, None] % np.array([2, 3]) == 0).astype(np.int8)
    data = prepare_single_file(x, y, ["a", "b"])
    tr, te = split_single_file(n)
    fit, va = split_train_file(len(tr))
    assert np.array_equal(data.x_te, x[te]) and np.array_equal(data.y_te, y[te])
    assert np.array_equal(data.x_fit, x[tr][fit]) and np.array_equal(data.y_fit, y[tr][fit])
    assert np.array_equal(data.x_va, x[tr][va]) and np.array_equal(data.y_va, y[tr][va])
    assert data.split["n_file"] == n and data.split["n_train_file"] == len(tr) and data.split["test"].startswith("the last n - floor(7n/10)")
    # the MULAN train/test datasets keep their split record exactly as before
    assert list(prepare(x, y, x[:3], y[:3], ["a", "b"]).split) == ["test", "n_train_file", "perm_seed", "fit_rows", "fit_idx_sha256"]


@contextmanager
def _pinned(extra: dict[str, tuple[str, int]]) -> Iterator[None]:
    """PINNED with `extra` in place of (or beside) its entries, restored afterwards (self-tests only)."""
    saved = {k: PINNED[k] for k in extra if k in PINNED}
    PINNED.update(extra)
    try:
        yield
    finally:
        for k in extra:
            if k in saved:
                PINNED[k] = saved[k]
            else:
                del PINNED[k]


SINGLE_FILE_SHAPE = {"n": 400, "d": 30, "L": 12}


def synthetic_single_file(cache: Path, name: str = "bookmarks", n: int = 400, d: int = 30, L: int = 12, seed: int = 5) -> tuple[dict[str, tuple[str, int]], np.ndarray, np.ndarray]:
    """A dataset as ONE sparse ARFF (binary features, then the labels) and its label XML, written into `cache` under
    the names of `name`; label L-1 never positive. Returns the pins of the two files and the designed X and Y."""
    rng = np.random.default_rng(seed)
    x = (rng.random((n, d)) < 0.15).astype(np.float64)
    feat = rng.integers(0, d, size=L)
    y = ((x[:, feat] == 1) & (rng.random((n, L)) < 0.6)).astype(np.int8)
    y[:, L - 1] = 0
    head = [f"@relation {name}_synthetic"] + [f"@attribute f{i} numeric" for i in range(d)] + [f"@attribute tag{j} {{0,1}}" for j in range(L)] + ["@data"]
    rows = ["{" + ",".join([f"{i} 1" for i in np.flatnonzero(x[r])] + [f"{d + j} 1" for j in np.flatnonzero(y[r])]) + "}" for r in range(n)]
    xml = '<?xml version="1.0" encoding="utf-8"?>\n<labels xmlns="http://mulan.sourceforge.net/labels">\n' + "".join(f'<label name="tag{j}"></label>\n' for j in range(L)) + "</labels>\n"
    pins = {}
    for rel, text in zip(dataset_files(name), (xml, "\n".join(head + rows) + "\n"), strict=True):
        raw = text.encode("utf-8")
        _atomic_write_bytes(cache / rel, raw)
        pins[rel] = (hashlib.sha256(raw).hexdigest(), len(raw))
    return pins, x, y


def check_single_file_end_to_end(tmp: Path, n_jobs: int = 2) -> dict[str, int]:
    """bookmarks read from a synthetic one-file cache: parsed, split by the fixed rule, trained with the spec's layout;
    the test and validation rows are those the rule names. Returns the constant labels per config."""
    cache, out = tmp / "cache", tmp / "out"
    pins, x, y = synthetic_single_file(cache, **SINGLE_FILE_SHAPE)
    with _pinned(pins):
        data, files = load_dataset(cache, "bookmarks")
    assert set(files) == set(dataset_files("bookmarks"))
    tr, te = split_single_file(len(x))
    fit, va = split_train_file(len(tr))
    assert np.array_equal(data.x_te, x[te]) and np.array_equal(data.y_te, y[te]) and np.array_equal(data.x_fit, x[tr][fit])
    assert data.label_names == [f"tag{j}" for j in range(y.shape[1])]
    assert run_prepared(data, "bookmarks", LIKE_CONFIGS, out, files=files, n_jobs=n_jobs) == list(LIKE_CONFIGS)
    check_layout(out, "bookmarks", LIKE_CONFIGS, (x[tr], y[tr], x[te], y[te], data.label_names))
    n_constant = {}
    for cname in LIKE_CONFIGS:
        meta = json.loads((out / "bookmarks" / cname / "run_meta.json").read_text(encoding="utf-8"))
        assert meta["split"]["n_file"] == len(x) and meta["split"]["test"].startswith("the last") and set(meta["files"]) == set(files)
        assert meta["per_label"][-1]["constant"] and meta["provenance"] is None
        with np.load(out / "bookmarks" / cname / f"T{CHECKPOINTS[-1]}" / "predictions.npz") as z:
            assert np.array_equal(z["Y_te"], y[te]) and np.array_equal(z["Y_va"], y[tr][va])
        n_constant[cname] = meta["n_constant_labels"]
    return n_constant


def run_synthetic(out_root: Path, n_jobs: int = 2) -> list[str]:
    x_tr, y_tr, x_te, y_te, names = synthetic_dataset()
    return run_prepared(prepare(x_tr, y_tr, x_te, y_te, names), "synthetic", SELFTEST_CONFIGS, out_root, files={}, n_jobs=n_jobs)


# Shaped like the two sparse datasets of the four: the real label counts (corel5k 374, enron 53), binary features
# and a long tail of prevalences, with rows and features scaled down so that the check runs in seconds. n_val_only
# echoes the 21 corel5k labels without a fit positive in the earlier 70/30 split.
LIKE_SHAPES: dict[str, dict[str, int]] = {
    "corel5k_like": {"n_labels": 374, "n_train": 400, "n_test": 100, "d": 100, "n_empty": 10, "n_val_only": 21},
    "enron_like": {"n_labels": 53, "n_train": 300, "n_test": 100, "d": 100, "n_empty": 2, "n_val_only": 3},
}
LIKE_CONFIGS = ("fx_w_c2_full", "fx_w0_cinf_h1")


def synthetic_like(n_labels: int, n_train: int, n_test: int, d: int, n_empty: int, n_val_only: int, seed: int = 1) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, list[str]]:
    """Binary bag-of-words features; label j is positive with probability q_j (falling as a power of j) on the rows
    that carry its own feature. The last n_empty labels have no positive in the train file, the n_val_only labels
    before them have positives on validation rows only (both are constant in every draw), and label 0 has a single
    fit positive, on a row the h1 draw leaves out (trained in `full`, constant in `h1`). The tail adds more labels
    without fit positives, as in the real sets."""
    rng = np.random.default_rng(seed)
    x_tr = (rng.random((n_train, d)) < 0.2).astype(np.float64)
    x_te = (rng.random((n_test, d)) < 0.2).astype(np.float64)
    feat = rng.integers(0, d, size=n_labels)
    q = np.minimum(1.0, 2.0 * np.arange(1, n_labels + 1) ** -0.7)

    def labels(x: np.ndarray) -> np.ndarray:
        return ((x[:, feat] == 1) & (rng.random((len(x), n_labels)) < q)).astype(np.int8)

    y_tr, y_te = labels(x_tr), labels(x_te)
    fit_idx, va_idx = split_train_file(n_train)
    val_only = np.arange(n_labels - n_empty - n_val_only, n_labels - n_empty)
    y_tr[:, n_labels - n_empty :] = 0
    y_tr[fit_idx[:, None], val_only] = 0
    y_tr[va_idx[val_only % len(va_idx)], val_only] = 1
    y_tr[fit_idx, 0] = 0
    y_tr[fit_idx[np.flatnonzero(~draw_mask("h1", len(fit_idx)))[0]], 0] = 1
    return x_tr, y_tr, x_te, y_te, [f"label{j:03d}" for j in range(n_labels)]


def run_like(out_root: Path, name: str, n_jobs: int = 4) -> list[str]:
    x_tr, y_tr, x_te, y_te, names = synthetic_like(**LIKE_SHAPES[name])
    return run_prepared(prepare(x_tr, y_tr, x_te, y_te, names), name, LIKE_CONFIGS, out_root, files={}, n_jobs=n_jobs)


def check_like(out_root: Path, name: str) -> dict[str, int]:
    """Many labels, some never positive: every config finishes with the spec's layout, and a label is constant exactly
    when the rows it was fitted on hold no positive (probability 0 on every row at every checkpoint, flagged in
    run_meta), while every trained label scores some row above 0. Returns the constant labels per config."""
    shape = LIKE_SHAPES[name]
    arrays = synthetic_like(**shape)
    check_layout(out_root, name, LIKE_CONFIGS, arrays)
    x_tr, y_tr, _, y_te, _ = arrays
    fit_idx, va_idx = split_train_file(len(x_tr))
    L = shape["n_labels"]
    designed = np.arange(L - shape["n_empty"] - shape["n_val_only"], L)
    assert y_tr[va_idx][:, designed[: shape["n_val_only"]]].sum(0).min() > 0, "the validation-only labels need validation positives"
    n_constant = {}
    for cname in LIKE_CONFIGS:
        d = out_root / name / cname
        meta = json.loads((d / "run_meta.json").read_text(encoding="utf-8"))
        mask = draw_mask(CONFIGS[cname]["draw"], len(fit_idx))
        n_pos = (y_tr[fit_idx] if mask is None else y_tr[fit_idx][mask]).sum(0)
        const = n_pos == 0
        assert [r["n_pos"] for r in meta["per_label"]] == n_pos.tolist()
        assert [r["constant"] for r in meta["per_label"]] == const.tolist() and meta["n_constant_labels"] == int(const.sum())
        assert const[designed].all() and const[0] == (CONFIGS[cname]["draw"] == "h1")
        for k in CHECKPOINTS:
            with np.load(d / f"T{k}" / "predictions.npz") as z:
                assert not z["p_te"][:, const].any() and not z["p_va"][:, const].any()
                assert z["p_te"][:, ~const].any(0).all() and z["p_va"][:, ~const].any(0).all()
                assert np.array_equal(z["Y_te"], y_te) and np.array_equal(z["Y_va"], y_tr[va_idx])
        n_constant[cname] = int(const.sum())
    return n_constant


def check_layout(out_root: Path, dataset: str = "synthetic", configs: Sequence[str] = SELFTEST_CONFIGS, arrays: tuple | None = None) -> None:
    """(b) Exactly the files of the spec, with the spec's keys, dtypes and run_meta fields."""
    x_tr, y_tr, x_te, _, _ = arrays if arrays is not None else synthetic_dataset()
    n_fit, L = len(split_train_file(len(x_tr))[0]), y_tr.shape[1]
    for cname in configs:
        d = out_root / dataset / cname
        found = {p.relative_to(d).as_posix() for p in d.rglob("*") if p.is_file()}
        expected = {"run_meta.json"} | {f"T{k}/{f}" for k in CHECKPOINTS for f in ("predictions.npz", "run_meta.json")}
        assert found == expected, sorted(found ^ expected)
        meta = json.loads((d / "run_meta.json").read_text(encoding="utf-8"))
        for key in ("config", "arm", "cap", "draw", "max_delta_step", "boost_from_average", "weighted", "checkpoints", "n_train", "n_train_full", "per_label", "provenance", "timings", "files"):
            assert key in meta, key
        assert meta["config"] == cname and meta["checkpoints"] == list(CHECKPOINTS) and meta["n_train_full"] == n_fit
        assert meta["n_train"] == (n_fit if cname.endswith("_full") else int(draw_mask(cname[-2:], n_fit).sum()))
        assert len(meta["per_label"]) == L
        for rec in meta["per_label"]:
            assert {"label", "n_pos", "scale_pos_weight", "fit_sec", "constant"} <= set(rec)
        for k in CHECKPOINTS:
            assert json.loads((d / f"T{k}" / "run_meta.json").read_text(encoding="utf-8")) == {**meta, "checkpoint": k}
            with np.load(d / f"T{k}" / "predictions.npz") as z:
                assert sorted(z.files) == ["Y_te", "Y_va", "p_te", "p_va"]
                assert z["p_te"].dtype == np.float32 and z["p_va"].dtype == np.float32
                assert z["Y_te"].dtype == np.int8 and z["Y_va"].dtype == np.int8
                assert z["p_te"].shape == z["Y_te"].shape == (len(x_te), L) and z["p_va"].shape == z["Y_va"].shape == (len(x_tr) - n_fit, L)


def check_identical(root_a: Path, root_b: Path) -> int:
    """(c) Two runs write byte-identical predictions.npz."""
    files = sorted(p.relative_to(root_a) for p in root_a.rglob("predictions.npz"))
    assert len(files) == len(SELFTEST_CONFIGS) * len(CHECKPOINTS)
    for rel in files:
        assert (root_a / rel).read_bytes() == (root_b / rel).read_bytes(), f"{rel} differs between two runs"
    return len(files)


def check_zero_positive(out_root: Path) -> None:
    """(d) A label without a positive in the draw is constant 0 at every checkpoint and flagged in run_meta; the
    never-positive label is constant everywhere; the single-positive label is trained where its positive is kept."""
    for cname, single_constant in (("fx_w_c2_h0", True), ("fx_w_c0.3_full", False)):
        d = out_root / "synthetic" / cname
        per_label = json.loads((d / "run_meta.json").read_text(encoding="utf-8"))["per_label"]
        assert per_label[2]["constant"] and per_label[2]["n_pos"] == 0
        assert per_label[3]["constant"] is single_constant and per_label[3]["n_pos"] == (0 if single_constant else 1)
        assert not per_label[0]["constant"] and not per_label[1]["constant"]
        for k in CHECKPOINTS:
            with np.load(d / f"T{k}" / "predictions.npz") as z:
                assert not z["p_te"][:, 2].any() and not z["p_va"][:, 2].any()
                assert (not z["p_te"][:, 3].any()) is single_constant


def check_resume(out_root: Path) -> None:
    """A second call with the same configs trains nothing and leaves every file untouched."""
    stamp = {p: p.stat().st_mtime_ns for p in out_root.rglob("*") if p.is_file()}
    assert run_synthetic(out_root) == []
    assert stamp == {p: p.stat().st_mtime_ns for p in out_root.rglob("*") if p.is_file()}


def selftest() -> int:
    t0 = time.perf_counter()
    check_config_names()
    print("ok  config names: 108 = 3 arms x 6 caps x 6 draws, spec cap tags and checkpoints")
    check_datasets()
    print(f"ok  datasets {', '.join(DATASETS)} (PREREG_v4, the default) and {', '.join(V5_DATASETS)} (PREREG_v5): every file pinned")
    selftest_split()
    print("ok  split 60/40 on the train file (rng 42) and the h0..h4 masks (rng 10+s)")
    selftest_single_file_split()
    print("ok  one-file dataset (bookmarks): train file = first floor(7n/10) of permutation(n) (rng 42), test = the rest, then 60/40")
    selftest_parser()
    print("ok  raw ARFF parser: unscaled values; parse_mulan_arff = its z-score, byte for byte")
    print(f"ok  (a) block-accumulated probability = predict_proba(num_iteration=k), max |diff| {selftest_checkpoints():.2e}")
    r = selftest_w0_start()
    print(f"ok  (e) w0 starts at margin 0; w - w0 after one capped tree {r['first_tree_w_minus_w0']:.4f} vs logit(pi) {r['logit_pi']:.4f}")
    with tempfile.TemporaryDirectory(prefix="mulan_factorial_selftest_") as tmp:
        a, b = Path(tmp) / "a", Path(tmp) / "b"
        run_synthetic(a)
        run_synthetic(b)
        check_layout(a)
        print("ok  (b) layout <root>/<dataset>/<config>/T{k}/{predictions.npz,run_meta.json} + run_meta.json")
        print(f"ok  (c) two runs: {check_identical(a, b)} predictions.npz byte-identical")
        check_zero_positive(a)
        print("ok  (d) zero-positive label: constant 0 and \"constant\": true")
        check_resume(a)
        print("ok  resume: finished configs are skipped and left untouched")
        for name, shape in LIKE_SHAPES.items():
            run_like(a, name)
            n_constant = check_like(a, name)
            print(f"ok  {name} ({shape['n_labels']} labels): layout, and constant exactly where the fitted rows hold no positive {n_constant}")
        n_constant = check_single_file_end_to_end(Path(tmp) / "single")
        print(f"ok  bookmarks from a synthetic one-file cache: parsed, split by the rule, layout and rows as named {n_constant}")
        check_v6_config_names()
        v6 = selftest_v6_start()
        print(f"ok  PREREG_v6: 72 configs; w0h starts at logit(pi) + ln w = {v6['w0h']:.4f}, wh at logit(pi) = {v6['wh']:.4f}")
        assert run_synthetic_v6(Path(tmp) / "v6") == list(V6_SELFTEST_CONFIGS)
        check_v6_run(Path(tmp) / "v6")
        print("ok  PREREG_v6: wh / w0h layout, recorded weight, and w0h = a direct fit with the sample weights")
        check_v8_config_names()
        v8 = selftest_v8_start()
        print(f"ok  PREREG_v8: 15 configs (caps 2, 5, inf); at cap 2 n0 starts at margin 0 and splits (first tree max |m| "
              f"{v8['cap2_first_tree_max_abs']:.4f}, range {v8['cap2_first_tree_range']:.4f}); at caps 0.3 and 1 its first tree is constant "
              f"({', '.join(f'{c}: {m:.4f}' for c, m in v8['small_cap_first_tree'].items())}; logit(pi) = {v8['logit_pi']:.4f}), no weight")
        assert run_synthetic_v8(Path(tmp) / "v8") == list(V8_SELFTEST_CONFIGS)
        check_v8_run(Path(tmp) / "v8")
        print("ok  PREREG_v8: n0 layout, recorded arm, and n0 = a direct unweighted fit started at margin 0")
    print(f"selftest passed in {time.perf_counter() - t0:.1f}s")
    return 0


# ---------------------------------------------------------------- CLI
def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Factorial (arm x cap x draw x checkpoint) on MULAN corel5k, bibtex, Corel16k001 and enron (PREREG_v4), and bookmarks (PREREG_v5)")
    ap.add_argument("--datasets", default=",".join(DATASETS), help=f"comma list from {KNOWN_DATASETS} (default: the four of PREREG_v4)")
    ap.add_argument("--plan", default=PLAN, help=f"the registration recorded in the provenance; must be each requested dataset's own plan ({PLAN} for {', '.join(DATASETS)}; {PLAN_V5} for {', '.join(V5_DATASETS)}); {PLAN_V6} for the arms {', '.join(V6_ARMS)} (their 72 configurations by default)")
    ap.add_argument("--data-dir", type=Path, default=None, help="local cache of the MULAN files (required except for --selftest)")
    ap.add_argument("--out-root", type=Path, default=None, help="output root (required for training)")
    ap.add_argument("--configs", default=None, help="comma list of config names (default: all 108 of PREREG_v4, or the 72 of PREREG_v6 under its plan)")
    ap.add_argument("--machine-code", choices=MACHINE_CODES, default=None, help="required for training: recorded in the provenance")
    ap.add_argument("--allow-uncommitted", action="store_true", help="smoke runs only")
    ap.add_argument("--n-jobs", type=int, default=1, help="labels trained in parallel processes (LightGBM then uses one thread each)")
    ap.add_argument("--fetch-only", action="store_true", help="download and verify the cache, compute nothing")
    ap.add_argument("--selftest", action="store_true", help="synthetic data only")
    ap.add_argument("--seed", type=int, default=RANDOM_STATE, help=f"every label's LightGBM random_state (default {RANDOM_STATE}, the registered value; PREREG_v15 runs with another)")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()
    datasets = [s.strip() for s in args.datasets.split(",") if s.strip()]
    unknown = [s for s in datasets if s not in KNOWN_DATASETS]
    if unknown:
        ap.error(f"unknown datasets {unknown}; choose from {KNOWN_DATASETS}")
    if args.data_dir is None:
        ap.error("--data-dir is required")
    if args.fetch_only:
        fetch(args.data_dir, datasets)
        return 0
    if args.out_root is None:
        ap.error("--out-root is required for a training run")
    if args.machine_code is None:
        ap.error("--machine-code is required for a training run")
    if args.n_jobs < 1:
        ap.error("--n-jobs must be at least 1")
    default = V6_CONFIGS if args.plan == PLAN_V6 else CONFIGS  # PREREG_v6: its 72 configurations by default
    if args.plan == PLAN_V13 and args.configs is None:
        ap.error(f"{PLAN_V13} names its cells per dataset: pass --configs explicitly")
    if args.plan == PLAN_V12 and args.configs is None:
        args.configs = ",".join(V11_CONFIGS)
    if args.plan == PLAN_V11 and args.configs is None:
        args.configs = ",".join(V11_CONFIGS)  # PREREG_v11: n0's whole grid by default
    if args.plan == PLAN_V8 and args.configs is None:
        ap.error(f"{PLAN_V8} names its cells per dataset (W0's registered selection): pass --configs fx_n0_c<cap>_h<s>,... explicitly")
    configs = list(default) if args.configs is None else [c.strip() for c in args.configs.split(",") if c.strip()]
    unknown = [c for c in configs if c not in ALL_CONFIGS]
    if unknown:
        ap.error(f"unknown configs {unknown}")
    if len(set(configs)) != len(configs):
        ap.error("--configs lists a configuration twice")
    v6 = [c for c in configs if c in V6_CONFIGS]
    v8 = [] if args.plan in (PLAN_V11, PLAN_V12, PLAN_V13, PLAN_V15) else [c for c in configs if c in V8_CONFIGS]
    v11 = [c for c in configs if c in V11_CONFIGS]
    if args.plan != PLAN_V15 and int(args.seed) != RANDOM_STATE:  # every other plan runs at the registered seed
        ap.error(f"--seed {args.seed}: a learner seed other than {RANDOM_STATE} is registered in {PLAN_V15} only")
    if args.plan == PLAN_V15:  # PREREG_v15: registered cells of any dataset under a second learner seed; nothing else
        if int(args.seed) == RANDOM_STATE or args.configs is None or any(c in V13_CONFIGS or c in V6_CONFIGS for c in configs):
            ap.error(f"{PLAN_V15} retrains registered PREREG_v4 / v5 / v8 / v11 cells under a second seed: pass --seed (not {RANDOM_STATE}) and --configs explicitly")
    elif args.plan == PLAN_V13 or any(c in V13_CONFIGS for c in configs):  # PREREG_v13 (a): the halves, four benchmarks
        if any(c not in V13_CONFIGS for c in configs) or args.plan != PLAN_V13 or any(s not in DATASETS for s in datasets):
            ap.error(f"the PREREG_v13 halves run alone, on {', '.join(DATASETS)} only, with --plan {PLAN_V13}")
    elif args.plan == PLAN_V12:  # PREREG_v12 (a): n0's grid alone, on bookmarks only
        if len(v11) != len(configs) or datasets != ["bookmarks"]:
            ap.error(f"the PREREG_v12 arm (n0 on the whole grid) runs alone, on bookmarks only, with --plan {PLAN_V12}")
    elif args.plan == PLAN_V11 or (v11 and any(c not in V8_CONFIGS for c in v11)):  # PREREG_v11: n0's grid alone, four datasets
        if len(v11) != len(configs) or args.plan != PLAN_V11 or any(s not in DATASETS for s in datasets):
            ap.error(f"the PREREG_v11 arm (n0 on the whole grid) runs alone, on {', '.join(DATASETS)} only, with --plan {PLAN_V11}")
    elif v6:  # PREREG_v6: its arms alone, on the four PREREG_v4 datasets only, under its own plan
        if len(v6) != len(configs) or args.plan != PLAN_V6 or any(s not in DATASETS for s in datasets):
            ap.error(f"the PREREG_v6 arms ({', '.join(V6_ARMS)}) run alone, on {', '.join(DATASETS)} only, with --plan {PLAN_V6}")
    elif v8:  # PREREG_v8: n0 alone, on the four PREREG_v4 datasets only, under its own plan
        if len(v8) != len(configs) or args.plan != PLAN_V8 or any(s not in DATASETS for s in datasets):
            ap.error(f"the PREREG_v8 arm (n0) runs alone, on {', '.join(DATASETS)} only, with --plan {PLAN_V8}")
    else:
        other_plan = [s for s in datasets if DATASET_PLAN[s] != args.plan]
        if other_plan:
            ap.error(f"--plan {args.plan} is not the registration of {other_plan}: " + "; ".join(f"{s} runs under {DATASET_PLAN[s]}" for s in other_plan)
                     + " (datasets of different plans run in separate invocations)")
    prov = provenance(args.machine_code, args.allow_uncommitted, plan=args.plan)  # refuse a dirty tree before any data is read
    if not prov["prereg_commit"] and not args.allow_uncommitted:
        ap.error(f"{args.plan} has no commit: training starts after the plan is registered (smoke runs: --allow-uncommitted)")
    run(datasets, configs, args.data_dir, args.out_root, n_jobs=args.n_jobs, machine_code=args.machine_code, allow_uncommitted=args.allow_uncommitted, plan=args.plan, seed=int(args.seed))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
