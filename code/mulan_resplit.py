"""PREREG_v16 (a1): 5x2 cross-validation re-partitioned replicates on the four PREREG_v4 MULAN benchmarks (corel5k,
bibtex, corel16k, enron), with the four arms W, W0, N and N0 fitted on PREREG_v4's grid in every replicate.

Written on 2026-10-03, before prereg/PREREG_v16_resplit.md is registered. This script trains and writes predictions
only; it computes no metric. Every learner, checkpoint, output file and provenance field is that of
code/mulan_factorial.py (its run_config is called unchanged); only the rows differ.

Rows     the MULAN train and test files of a benchmark are pooled (train rows first, then test rows, each in file
         order; n = n_train_file + n_test_file). For r = 0..4: perm = np.random.default_rng(100 + r).permutation(n),
         A_r = perm[: n // 2], B_r = perm[n // 2 :] (both in permutation order).
         Replicate rep{r}A trains on A_r and is tested on B_r; rep{r}B trains on B_r and is tested on A_r. Within each
         replicate the training half is split exactly as mulan_factorial.prepare splits a MULAN train file: the first
         floor(3m/5) rows of np.random.default_rng(42).permutation(m) are the fit rows, the rest the validation rows
         (selection and isotonic calibration); m = the size of the training half. Training and test rows are disjoint
         within each replicate (and the two replicates of a pair swap them); rows are shared across pairs.
Arms     w, w0, n (PREREG_v4) and n0 (PREREG_v11): fx_{arm}_c{cap}_full, cap in {0.3, 0.7, 1, 2, 5, inf}, 600 trees,
         checkpoints every 60, random_state 42: 24 configurations per replicate, 240 per benchmark. No row draws.
Outputs  <out-root>/<dataset>/rep{r}{A|B}/fx_{arm}_c{cap}_full/run_meta.json and .../T{k}/{predictions.npz,run_meta.json}
         (mulan_factorial's layout; p_te/Y_te = the replicate's test half, p_va/Y_va = its validation rows). run_meta's
         "split" records the replicate (seed, half, pooled size, index hashes); its provenance records plan
         prereg/PREREG_v16_resplit.md, the machine code and the commits. A finished configuration is skipped (resume).

Pilot gate (PREREG_v16 section 6; --pilot): with re-partitioning off, the same code path (mulan_factorial.load_dataset
and run_config) trains registered full-fit configurations and compares the content SHA-256 of each checkpoint's p_te
and p_va (capsel_draws.load) and the labels with the values recorded in a registered analysis file
(artifacts/results/factorial/...json: inputs.arrays_content_sha256 and labels_sha256), or with a directory of registered
arrays (--pilot-reference-root). Exit status 0 only if every compared checkpoint is identical.

Usage:
  python code/mulan_resplit.py --selftest
  python code/mulan_resplit.py --pilot --data-dir <cache> --out-root <scratch> --datasets enron --n-jobs 8 \
      --configs fx_w_c0.7_full,fx_n0_c2_full \
      --pilot-expected artifacts/results/factorial/mulan_enron_factorial.json \
      --pilot-expected artifacts/results/factorial/crossed/mulan_enron_v11_n0twin.json --pilot-report <file.json>
  python code/mulan_resplit.py --machine-code A --n-jobs 14 --data-dir <cache> --out-root <out> --datasets bibtex,enron
  python code/mulan_resplit.py --sizes --data-dir <cache>          # the replicate sizes of every benchmark; no fit
  python code/mulan_resplit.py --datasets corel5k,corel16k --out-root <run1> --compare-root <run2> --manifest <file.json>
                                                                   # workstation B's double computation; no fit
--n-jobs must be at least 2: the registered fits ran one LightGBM thread per label in a process pool (n_jobs = 1 would let
LightGBM choose its own thread count, which the registered runs did not).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import tempfile
import time
from collections.abc import Sequence
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mulan_factorial as mf  # noqa: E402
from mulan_factorial import CAPS, CHECKPOINTS, DATASETS, Prepared, prepare  # noqa: E402

PLAN_V16 = "prereg/PREREG_v16_resplit.md"
RESPLIT_SEED0 = 100
N_PAIRS = 5
HALVES = ("A", "B")
REPLICATES: tuple[str, ...] = tuple(f"rep{r}{h}" for r in range(N_PAIRS) for h in HALVES)
ARMS_V16 = ("w", "w0", "n", "n0")
CONFIGS_V16: tuple[str, ...] = tuple(mf.config_name(a, c, "full") for a in ARMS_V16 for c in CAPS)


def _log(msg: str) -> None:
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def _idx_sha(idx: np.ndarray) -> str:
    return hashlib.sha256(np.asarray(idx).astype(np.int64).tobytes()).hexdigest()


# ---------------------------------------------------------------- rows
def resplit_halves(n: int, r: int) -> tuple[np.ndarray, np.ndarray]:
    """A_r and B_r of n pooled rows: the first n // 2 rows of np.random.default_rng(100 + r).permutation(n), and the
    rest (both in permutation order)."""
    if not 0 <= r < N_PAIRS:
        raise ValueError(f"pair index {r} outside 0..{N_PAIRS - 1}")
    perm = np.random.default_rng(RESPLIT_SEED0 + r).permutation(n)
    return perm[: n // 2], perm[n // 2 :]


def parse_replicate(rep: str) -> tuple[int, str]:
    if rep not in REPLICATES:
        raise ValueError(f"unknown replicate {rep!r}; expected one of {', '.join(REPLICATES)}")
    return int(rep[3:-1]), rep[-1]


def replicate_rows(n: int, rep: str) -> tuple[np.ndarray, np.ndarray]:
    """(training rows, test rows) of a replicate: rep{r}A trains on A_r and tests on B_r; rep{r}B the reverse."""
    r, h = parse_replicate(rep)
    a, b = resplit_halves(n, r)
    return (a, b) if h == "A" else (b, a)


def pool(x_tr: np.ndarray, y_tr: np.ndarray, x_te: np.ndarray, y_te: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """The MULAN train file's rows, then the test file's, each in file order."""
    if x_tr.shape[1] != x_te.shape[1] or y_tr.shape[1] != y_te.shape[1]:
        raise SystemExit("train and test files disagree on the feature or label count")
    return np.vstack([x_tr, x_te]), np.vstack([np.asarray(y_tr).astype(np.int8), np.asarray(y_te).astype(np.int8)])


def prepare_replicate(x: np.ndarray, y: np.ndarray, label_names: list[str], rep: str, n_train_file: int | None = None) -> Prepared:
    """The arrays of one replicate: mulan_factorial.prepare on (training half, test half), so the training half is split
    60/40 exactly as a MULAN train file is."""
    r, h = parse_replicate(rep)
    tr, te = replicate_rows(len(x), rep)
    record = {
        "test": f"the other half of the pooled MULAN train and test files (replicate {rep}, PREREG_v16)",
        "replicate": rep,
        "pair": r,
        "half_trained": h,
        "resplit_seed": RESPLIT_SEED0 + r,
        "n_pooled": int(len(x)),
        "n_pooled_from_train_file": None if n_train_file is None else int(n_train_file),
        "pooled_rows": "the MULAN train file's rows, then the test file's, each in file order",
        "halves": "A = first n // 2 rows of np.random.default_rng(100 + r).permutation(n), B = the rest; repA trains on A, repB on B",
        "train_half_idx_sha256": _idx_sha(tr),
        "test_half_idx_sha256": _idx_sha(te),
    }
    return prepare(x[tr], y[tr], x[te], y[te], label_names, record)


def load_pooled(data_dir: Path, name: str) -> tuple[np.ndarray, np.ndarray, list[str], int, dict]:
    """Parse one benchmark's cached files (verified against mulan_factorial.PINNED, raw features) and pool them.
    Returns X, Y, label names, the train file's row count and the file records."""
    if name not in DATASETS:
        raise SystemExit(f"{name}: PREREG_v16 covers {', '.join(DATASETS)} only")
    texts, files = mf.read_cached(data_dir, name)
    xml, train, test = mf.dataset_files(name)
    labels = mf.mulan_io.parse_labels_xml(texts[xml])
    x_tr, y_tr, names_tr = mf.mulan_io.parse_mulan_arff_raw(texts[train], labels)
    x_te, y_te, names_te = mf.mulan_io.parse_mulan_arff_raw(texts[test], labels)
    if names_tr != names_te:
        raise SystemExit(f"{name}: train and test files disagree on the labels")
    x, y = pool(x_tr, y_tr, x_te, y_te)
    return x, y, list(names_tr), int(len(x_tr)), files


def replicate_sizes(n: int, n_train_file: int) -> dict:
    """Row counts of a replicate (both halves of a pair have these sizes up to one row) and of the registered split."""
    m_a, m_b = n // 2, n - n // 2
    return {
        "n_pooled": n,
        "half_A": m_a,
        "half_B": m_b,
        "fit_rows_repA": m_a * 3 // 5,
        "val_rows_repA": m_a - m_a * 3 // 5,
        "fit_rows_repB": m_b * 3 // 5,
        "registered_fit_rows": n_train_file * 3 // 5,
        "registered_test_rows": n - n_train_file,
        "fit_ratio_repA_to_registered": round((m_a * 3 // 5) / (n_train_file * 3 // 5), 3),
    }


# ---------------------------------------------------------------- training
def replicate_done(out_root: Path, dataset: str, rep: str, configs: Sequence[str] = CONFIGS_V16) -> bool:
    return all(mf.config_done(out_root / dataset / rep / c) for c in configs)


def run_replicates(datasets: Sequence[str], replicates: Sequence[str], configs: Sequence[str], data_dir: Path, out_root: Path, *, n_jobs: int,
                   machine_code: str | None, allow_uncommitted: bool, seed: int = mf.RANDOM_STATE) -> list[str]:
    """Train every unfinished configuration of every replicate; returns '<dataset>/<rep>/<config>' for each trained."""
    trained: list[str] = []
    for name in datasets:
        todo = {rep: [c for c in configs if not mf.config_done(out_root / name / rep / c)] for rep in replicates}
        if not any(todo.values()):
            _log(f"[{name}] all {len(replicates)} replicates x {len(configs)} configs finished")
            continue
        t0 = time.perf_counter()
        x, y, names, n_tr, files = load_pooled(data_dir, name)
        load_sec = time.perf_counter() - t0
        _log(f"[{name}] pooled {x.shape}, {len(names)} labels; {sum(map(len, todo.values()))} configs to train")
        for rep in replicates:
            if not todo[rep]:
                continue
            data = prepare_replicate(x, y, names, rep, n_tr)
            _log(f"[{name}/{rep}] fit {data.x_fit.shape}, val {data.x_va.shape}, test {data.x_te.shape}")
            for cname in todo[rep]:
                mf.run_config(cname, data, out_root / name / rep / cname, dataset=name, files=files, load_sec=load_sec, n_jobs=n_jobs,
                              machine_code=machine_code, allow_uncommitted=allow_uncommitted, plan=PLAN_V16, seed=seed)
                trained.append(f"{name}/{rep}/{cname}")
    return trained


# ---------------------------------------------------------------- pilot gate (re-partitioning off)
def content_sha256(d: Path) -> tuple[str, str]:
    """(content SHA-256 of p_te + p_va as capsel_draws.load computes it, SHA-256 of Y_te + Y_va as factorial_analysis
    records labels_sha256) of a checkpoint directory."""
    with np.load(d / "predictions.npz") as z:
        p_te, p_va, y_te, y_va = z["p_te"], z["p_va"], z["Y_te"], z["Y_va"]
    return hashlib.sha256(p_te.tobytes() + p_va.tobytes()).hexdigest(), hashlib.sha256(y_te.tobytes() + y_va.tobytes()).hexdigest()


def expected_from_analyses(paths: Sequence[Path]) -> tuple[dict[str, str], set[str]]:
    """{'<config>/T<k>': content SHA-256} and the label hashes recorded by registered analysis files."""
    cells: dict[str, str] = {}
    labels: set[str] = set()
    for p in paths:
        r = json.loads(Path(p).read_text(encoding="utf-8"))
        for name, sha in r["inputs"]["arrays_content_sha256"].items():
            key = name.split("/", 1)[1] if name.count("/") == 2 else name  # a role in its own root: parent/config/T
            if cells.setdefault(key, sha) != sha:
                raise SystemExit(f"two registered files record different content for {key}")
        labels.add(r["inputs"]["labels_sha256"])
    return cells, labels


def pilot(dataset: str, configs: Sequence[str], data_dir: Path, out_root: Path, *, n_jobs: int, expected: Sequence[Path] = (),
          reference_root: Path | None = None) -> dict:
    """Re-partitioning off: the registered split (mulan_factorial.load_dataset), the same run_config as the replicates;
    every checkpoint compared with the registered content hash. Nothing registered is written or read beyond hashes."""
    exp_cells, exp_labels = expected_from_analyses(expected) if expected else ({}, set())
    t0 = time.perf_counter()
    data, files = mf.load_dataset(data_dir, dataset)
    root = out_root / dataset / "registered_split"
    for cname in configs:
        if not mf.config_done(root / cname):
            mf.run_config(cname, data, root / cname, dataset=dataset, files=files, load_sec=time.perf_counter() - t0, n_jobs=n_jobs,
                          machine_code=None, allow_uncommitted=True, plan=PLAN_V16)
    rows = []
    for cname in configs:
        for k in CHECKPOINTS:
            key = f"{cname}/T{k}"
            got, got_y = content_sha256(root / cname / f"T{k}")
            row: dict = {"cell": key, "content_sha256": got, "labels_sha256": got_y}
            if key in exp_cells:
                row["registered_content_sha256"] = exp_cells[key]
            if reference_root is not None and (reference_root / cname / f"T{k}" / "predictions.npz").is_file():
                ref, ref_y = content_sha256(reference_root / cname / f"T{k}")
                row["reference_content_sha256"], row["reference_labels_sha256"] = ref, ref_y
            checks = [row[f] == got for f in ("registered_content_sha256", "reference_content_sha256") if f in row]
            if exp_labels:
                checks.append(got_y in exp_labels)
            if "reference_labels_sha256" in row:
                checks.append(row["reference_labels_sha256"] == got_y)
            row["compared"] = bool(checks)
            row["identical"] = bool(checks) and all(checks)
            rows.append(row)
    n_cmp = sum(r["compared"] for r in rows)
    n_id = sum(r["identical"] for r in rows)
    return {
        "plan": PLAN_V16,
        "gate": "re-partitioning off: the registered split through the PREREG_v16 code path; content SHA-256 of p_te + p_va per checkpoint",
        "dataset": dataset,
        "configs": list(configs),
        "expected_from": [f"{Path(p).parent.name}/{Path(p).name}" for p in expected],
        "n_jobs": n_jobs,
        "n_compared": n_cmp,
        "n_identical": n_id,
        "passed": n_cmp > 0 and n_cmp == n_id == len(rows),
        "rows": rows,
    }


# ---------------------------------------------------------------- manifest and double computation
def manifest(out_root: Path, datasets: Sequence[str]) -> dict[str, str]:
    """{'<dataset>/<rep>/<config>/T<k>': content SHA-256 of p_te + p_va} of every checkpoint under out_root (sorted)."""
    out: dict[str, str] = {}
    for name in datasets:
        for p in sorted((out_root / name).glob("rep*/fx_*/T*/predictions.npz")):
            out[p.parent.relative_to(out_root).as_posix()] = content_sha256(p.parent)[0]
    return out


def compare_roots(first: Path, second: Path, datasets: Sequence[str]) -> dict:
    """Workstation B's double computation: the same checkpoints under both roots, each with the same content hash."""
    a, b = manifest(first, datasets), manifest(second, datasets)
    same = sorted(k for k in a.keys() & b.keys() if a[k] == b[k])
    return {"n_first": len(a), "n_second": len(b), "n_common": len(a.keys() & b.keys()), "n_identical": len(same),
            "only_first": sorted(a.keys() - b.keys()), "only_second": sorted(b.keys() - a.keys()),
            "different": sorted(k for k in a.keys() & b.keys() if a[k] != b[k]),
            "identical_all": bool(a) and a == b}


# ---------------------------------------------------------------- self-tests (synthetic data only)
def selftest_rows() -> None:
    for n in (7, 10, 101, 5000, 7395):
        seen_a = []
        for r in range(N_PAIRS):
            a, b = resplit_halves(n, r)
            assert len(a) == n // 2 and len(a) + len(b) == n
            assert not set(a.tolist()) & set(b.tolist()) and np.array_equal(np.sort(np.concatenate([a, b])), np.arange(n))
            assert np.array_equal(np.concatenate([a, b]), np.random.default_rng(100 + r).permutation(n))
            assert np.array_equal(a, resplit_halves(n, r)[0])
            tr_a, te_a = replicate_rows(n, f"rep{r}A")
            tr_b, te_b = replicate_rows(n, f"rep{r}B")
            assert np.array_equal(tr_a, te_b) and np.array_equal(te_a, tr_b)
            seen_a.append(a)
        if n >= 101:
            assert len({_idx_sha(a) for a in seen_a}) == N_PAIRS


def selftest_end_to_end(tmp: Path, n_jobs: int = 2) -> dict:
    """Synthetic train/test files pooled and re-partitioned; two configurations of two replicates trained through
    run_config; layout, rows and recorded split checked; a second call trains nothing."""
    x_tr, y_tr, x_te, y_te, names = mf.synthetic_dataset()
    x, y = pool(x_tr, y_tr, x_te, y_te)
    configs = ("fx_n0_c2_full", "fx_w0_cinf_full")
    reps = ("rep0A", "rep3B")
    for rep in reps:
        data = prepare_replicate(x, y, names, rep, len(x_tr))
        tr, te = replicate_rows(len(x), rep)
        fit, va = mf.split_train_file(len(tr))
        assert np.array_equal(data.x_te, x[te]) and np.array_equal(data.y_te, y[te])
        assert np.array_equal(data.x_fit, x[tr][fit]) and np.array_equal(data.x_va, x[tr][va])
        for c in configs:
            mf.run_config(c, data, tmp / "synthetic" / rep / c, dataset="synthetic", files={}, load_sec=0.0, n_jobs=n_jobs,
                          machine_code=None, allow_uncommitted=True, plan=PLAN_V16)
        for c in configs:
            d = tmp / "synthetic" / rep / c
            meta = json.loads((d / "run_meta.json").read_text(encoding="utf-8"))
            assert meta["split"]["replicate"] == rep and meta["split"]["n_pooled"] == len(x) and meta["n_test"] == len(te)
            assert meta["split"]["train_half_idx_sha256"] == _idx_sha(tr) and meta["n_train"] == len(fit) and meta["draw"] == "full"
            with np.load(d / f"T{CHECKPOINTS[-1]}" / "predictions.npz") as z:
                assert np.array_equal(z["Y_te"], y[te]) and np.array_equal(z["Y_va"], y[tr][va])
                assert z["p_te"].shape == (len(te), y.shape[1])
    stamp = {p: p.stat().st_mtime_ns for p in tmp.rglob("*") if p.is_file()}
    return {"replicates": list(reps), "configs": list(configs), "files": len(stamp)}


def selftest() -> int:
    t0 = time.perf_counter()
    assert len(REPLICATES) == 10 and len(CONFIGS_V16) == 24 and all(c in mf.ALL_CONFIGS for c in CONFIGS_V16)
    assert {mf.ALL_CONFIGS[c]["draw"] for c in CONFIGS_V16} == {"full"}
    print("ok  10 replicates (5 pairs x 2 halves), 24 configurations each (W, W0, N, N0 x 6 caps, full fit rows)")
    selftest_rows()
    print("ok  halves: disjoint, sizes n // 2 and n - n // 2, = permutation(n, seed 100 + r), deterministic; repB swaps repA")
    with tempfile.TemporaryDirectory(prefix="mulan_resplit_selftest_") as td:
        r = selftest_end_to_end(Path(td))
        print(f"ok  synthetic end to end: {r['replicates']} x {r['configs']}: rows, layout and split record as named")
    print(f"selftest passed in {time.perf_counter() - t0:.1f}s")
    return 0


# ---------------------------------------------------------------- CLI
def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="PREREG_v16: 5x2 cross-validation re-partitioned replicates on the four PREREG_v4 MULAN benchmarks")
    ap.add_argument("--datasets", default=",".join(DATASETS), help=f"comma list from {DATASETS}")
    ap.add_argument("--replicates", default=",".join(REPLICATES), help="comma list of rep{r}{A|B} (default: all ten)")
    ap.add_argument("--configs", default=None, help="comma list (default: the 24 fx_{w,w0,n,n0}_c{cap}_full)")
    ap.add_argument("--data-dir", type=Path, default=None)
    ap.add_argument("--out-root", type=Path, default=None)
    ap.add_argument("--machine-code", choices=mf.MACHINE_CODES, default=None)
    ap.add_argument("--allow-uncommitted", action="store_true", help="smoke runs only")
    ap.add_argument("--n-jobs", type=int, default=1)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--sizes", action="store_true", help="print the replicate sizes of every dataset and exit (no fit)")
    ap.add_argument("--pilot", action="store_true", help="the pilot gate: re-partitioning off, compared with registered hashes")
    ap.add_argument("--pilot-expected", type=Path, action="append", default=[], help="a registered analysis JSON (repeatable)")
    ap.add_argument("--pilot-reference-root", type=Path, default=None, help="a directory of registered configs of the dataset")
    ap.add_argument("--pilot-report", type=Path, default=None)
    ap.add_argument("--manifest", type=Path, default=None, help="write the content SHA-256 of every checkpoint under --out-root (no fit)")
    ap.add_argument("--compare-root", type=Path, default=None, help="a second computation's root: compare every checkpoint's content hash "
                    "with --out-root's (no fit); exit 0 only if all are identical")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    datasets = [s.strip() for s in args.datasets.split(",") if s.strip()]
    if any(s not in DATASETS for s in datasets):
        ap.error(f"PREREG_v16 covers {DATASETS} only")
    if args.manifest is not None or args.compare_root is not None:
        if args.out_root is None:
            ap.error("--manifest / --compare-root need --out-root")
        if args.manifest is not None:
            m = manifest(args.out_root, datasets)
            mf._atomic_write_json(args.manifest, {"plan": PLAN_V16, "datasets": datasets, "n_checkpoints": len(m), "content_sha256": m})
            _log(f"manifest: {len(m)} checkpoints -> {args.manifest}")
        if args.compare_root is not None:
            c = compare_roots(args.out_root, args.compare_root, datasets)
            _log(f"double computation: {c['n_identical']} of {c['n_first']} / {c['n_second']} checkpoints identical; "
                 f"{len(c['different'])} different, {len(c['only_first'])} only in the first, {len(c['only_second'])} only in the second: "
                 + ("IDENTICAL" if c["identical_all"] else "NOT IDENTICAL"))
            return 0 if c["identical_all"] else 1
        return 0
    if args.data_dir is None:
        ap.error("--data-dir is required")
    if args.sizes:
        for name in datasets:
            x, _, names, n_tr, _ = load_pooled(args.data_dir, name)
            print(name, len(names), "labels", json.dumps(replicate_sizes(len(x), n_tr)))
        return 0
    configs = list(CONFIGS_V16) if args.configs is None else [c.strip() for c in args.configs.split(",") if c.strip()]
    if any(c not in CONFIGS_V16 for c in configs) or len(set(configs)) != len(configs):
        ap.error(f"--configs: each at most once, from {', '.join(CONFIGS_V16)}")
    if args.out_root is None:
        ap.error("--out-root is required")
    if args.n_jobs < 2:  # the registered fits ran in a process pool with one LightGBM thread per label (run_meta: lgbm_num_threads 1)
        ap.error("--n-jobs must be at least 2: one LightGBM thread per label, the registered thread setting")
    if args.pilot:
        if len(datasets) != 1 or not (args.pilot_expected or args.pilot_reference_root):
            ap.error("--pilot: one dataset and at least one --pilot-expected file or --pilot-reference-root")
        rep = pilot(datasets[0], configs, args.data_dir, args.out_root, n_jobs=args.n_jobs, expected=args.pilot_expected, reference_root=args.pilot_reference_root)
        if args.pilot_report is not None:
            mf._atomic_write_json(args.pilot_report, rep)
        _log(f"pilot {rep['dataset']}: {rep['n_identical']} of {len(rep['rows'])} checkpoints identical ({rep['n_compared']} compared): {'PASSED' if rep['passed'] else 'FAILED'}")
        return 0 if rep["passed"] else 1
    replicates = [s.strip() for s in args.replicates.split(",") if s.strip()]
    if any(r not in REPLICATES for r in replicates) or len(set(replicates)) != len(replicates):
        ap.error(f"--replicates: each at most once, from {', '.join(REPLICATES)}")
    if args.machine_code is None:
        ap.error("--machine-code is required for a training run")
    prov = mf.provenance(args.machine_code, args.allow_uncommitted, plan=PLAN_V16)  # refuses a dirty tree before any data is read
    if not prov["prereg_commit"] and not args.allow_uncommitted:
        ap.error(f"{PLAN_V16} has no commit: training starts after the plan is registered (smoke runs: --allow-uncommitted)")
    run_replicates(datasets, replicates, configs, args.data_dir, args.out_root, n_jobs=args.n_jobs, machine_code=args.machine_code,
                   allow_uncommitted=args.allow_uncommitted)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
