"""Run provenance for the PREREG_v2_capsel training runs: machine code, library versions, git state and the
training-mask hash, recorded in every run_meta.json. No hostname or user path is recorded."""

from __future__ import annotations

import hashlib
import os
import platform
import subprocess
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
MACHINE_CODES = ("A", "B")


def _git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def mask_sha256(mask: np.ndarray | None) -> str | None:
    return None if mask is None else hashlib.sha256(np.packbits(np.asarray(mask, dtype=bool)).tobytes()).hexdigest()


PLAN_V2 = "prereg/PREREG_v2_capsel.md"


def provenance(machine_code: str, allow_uncommitted: bool = False, mask: np.ndarray | None = None, plan: str = PLAN_V2) -> dict:
    """Refuses to run on a dirty tree (unless allowed, for smoke runs) or without a machine code A/B.

    ``plan`` names the registration the run belongs to; its last commit is recorded as ``prereg_commit``. Runs of the
    PREREG_v4 factorial pass their own plan file and also record its path (earlier runs keep their fields as they were).
    """
    if machine_code not in MACHINE_CODES:
        raise SystemExit(f"--machine-code must be one of {MACHINE_CODES}")
    # the analyses append to their own tracked invocation logs before this check runs, so those files are not evidence
    # that the code or the results were edited
    logs = ("artifacts/results/capsel_invocations.log", "artifacts/results/factorial_invocations.log")
    changed = [ln for ln in _git("status", "--porcelain", "--untracked-files=no").splitlines() if not ln.endswith(logs)]
    dirty = bool(changed)
    if dirty and not allow_uncommitted:
        raise SystemExit("uncommitted changes to tracked files; commit first or pass --allow-uncommitted (smoke runs only)")
    versions = {"python": platform.python_version(), "numpy": np.__version__}
    for mod in ("sklearn", "lightgbm", "xgboost"):
        try:
            versions[mod] = __import__(mod).__version__
        except ImportError:
            versions[mod] = None
    out = {
        "machine_code": machine_code,
        "versions": versions,
        "logical_cpus": os.cpu_count(),
        "omp_num_threads": os.environ.get("OMP_NUM_THREADS"),
        "git_commit": _git("rev-parse", "HEAD"),
        "uncommitted_changes": dirty,
        "prereg_commit": _git("log", "-1", "--format=%H", "--", plan),
        "train_mask_sha256": mask_sha256(mask),
    }
    if plan != PLAN_V2:
        out["plan"] = plan
    return out
