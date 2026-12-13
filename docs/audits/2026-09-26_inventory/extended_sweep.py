"""Extended mechanical sweep for the 2026-09-26 inventory of ALL past experiments (the author asked to include C:/dev,
Git, other local folders and the G: drive). Lists every directory that holds experiment evidence (run_meta.json,
prediction arrays, result JSONs, training logs) with the key fields of each run_meta.json and a hash to find copies,
and, per Git repository, every result-like file ever committed on any branch. Read-only; never reads prediction
arrays; computes no metric. Skips sealed paths: any directory whose name contains "factorial", fx_results, fx_logs.
usage: .venv python extended_sweep.py   (output: ./extended/)"""
import hashlib
import json
import os
import subprocess
import time
from pathlib import Path

OUT = Path(__file__).parent / "extended"
OUT.mkdir(exist_ok=True)
HOME = Path("<home>")
ROOTS = [Path("C:/dev")] + [HOME / d for d in ("Documents", "Downloads", "Projects", "OneDrive", "_gdrive_dvc", "Desktop")] \
    + [HOME / "AppData/Local/Temp/claude", Path("G:/マイドライブ/06_研究")]
SKIP_NAMES = {".git", ".venv", "venv", "node_modules", "site-packages", "__pycache__", ".pytest_cache", "fx_results", "fx_logs",
              ".mypy_cache", ".ipynb_checkpoints"}
KEYS = ["config", "arm", "weighted", "boost_from_average", "cap", "max_delta_step", "n_estimators", "learning_rate", "draw",
        "draw_seed", "sub", "sub_seed", "train_subsample", "weight_power", "weight_multiplier", "common_weight", "generated_at",
        "script", "plan", "machine_code", "dataset", "learner"]
ARR = (".npz", ".npy", ".pkl", ".joblib", ".parquet")


def sealed(name):
    return "factorial" in name.lower() or name in SKIP_NAMES


dirs, metas, errors = [], [], []
t0 = time.time()
for root in ROOTS:
    if not root.exists():
        errors.append(f"missing root {root}")
        continue
    for dp, dn, fn in os.walk(root, onerror=lambda e: errors.append(str(e))):
        dn[:] = [d for d in dn if not sealed(d)]
        n_meta = fn.count("run_meta.json")
        n_arr = sum(1 for f in fn if f.endswith(ARR))
        n_json = sum(1 for f in fn if f.endswith(".json") and f != "run_meta.json")
        n_log = sum(1 for f in fn if f.endswith((".log", ".out")))
        if n_meta or n_arr or (n_json and any(k in dp.lower() for k in ("result", "output", "canonical", "experiment"))):
            try:
                mt = time.strftime("%Y-%m-%d %H:%M", time.localtime(os.path.getmtime(dp)))
            except OSError:
                mt = ""
            dirs.append({"dir": dp.replace("\\", "/"), "run_meta": n_meta, "arrays": n_arr, "json": n_json, "logs": n_log, "mtime": mt})
        if n_meta:
            p = Path(dp, "run_meta.json")
            try:
                raw = p.read_bytes()
                m = json.loads(raw.decode("utf-8"))
            except Exception as e:  # unreadable or online-only
                errors.append(f"{p}: {e}")
                continue
            row = {"dir": dp.replace("\\", "/"), "sha1": hashlib.sha1(raw).hexdigest()[:12]}
            for k in KEYS:
                if k in m:
                    v = m[k]
                    row[k] = v if isinstance(v, (str, int, float, bool)) or v is None else json.dumps(v)[:120]
            for pk in ("lgbm_params", "params", "xgb_params"):
                if isinstance(m.get(pk), dict):
                    for k in ("max_delta_step", "n_estimators", "boost_from_average", "scale_pos_weight", "base_score"):
                        if k in m[pk] and k not in row:
                            row[f"{pk}.{k}"] = m[pk][k] if not isinstance(m[pk][k], (list, dict)) else "list"
            metas.append(row)
fs_sec = round(time.time() - t0)

# Git: every distinct repository under C:/dev; every result-like path ever committed on any ref
repos = {}
for d in sorted(Path("C:/dev").iterdir()):
    if not d.is_dir() or sealed(d.name):
        continue
    try:
        common = subprocess.run(["git", "-C", str(d), "rev-parse", "--path-format=absolute", "--git-common-dir"],
                                capture_output=True, text=True, timeout=30).stdout.strip()
    except Exception:
        common = ""
    if common:
        repos.setdefault(common, []).append(d.as_posix())
git_rows = []
for common, wts in repos.items():
    top = wts[0]
    refs = subprocess.run(["git", "-C", top, "for-each-ref", "--format=%(refname:short)"], capture_output=True, text=True).stdout.split()
    log = subprocess.run(["git", "-C", top, "log", "--all", "--name-status", "--format=@@%h|%ad|%s", "--date=short", "--",
                          "*run_meta.json", "*results*/*.json", "*canonical*/*.json", "*.npz", "*.npy", "*_results.json",
                          "*outputs*/*.json"], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    files, commits, cur = {}, 0, None
    for ln in log.splitlines():
        if ln.startswith("@@"):
            commits += 1
            cur = ln[2:]
            continue
        parts = ln.split("\t")
        if len(parts) >= 2:
            path = parts[-1]
            if "factorial" in path.lower() and not path.lower().endswith(".py"):
                path = "[sealed-name] " + path  # listed by name only, never opened
            f = files.setdefault(path, {"status": set(), "first": None, "last": None})
            f["status"].add(parts[0][0])
            date = cur.split("|")[1] if cur else ""
            f["first"] = date if not f["first"] or date < f["first"] else f["first"]
            f["last"] = date if not f["last"] or date > f["last"] else f["last"]
    git_rows.append({"repo": common, "worktrees": wts, "n_refs": len(refs), "refs": refs, "result_commits": commits,
                     "result_files": {k: {"status": "".join(sorted(v["status"])), "first": v["first"], "last": v["last"]}
                                      for k, v in sorted(files.items())}})

(OUT / "extended_sweep.json").write_text(json.dumps({"roots": [str(r) for r in ROOTS], "fs_seconds": fs_sec, "dirs": dirs,
                                                     "run_meta": metas, "git": git_rows, "errors": errors[:500]},
                                                    ensure_ascii=False, indent=1), encoding="utf-8")
dup = {}
for r in metas:
    dup.setdefault(r["sha1"], []).append(r["dir"])
lines = ["# Extended sweep (C:/dev, Git, other local folders, G:/マイドライブ/06_研究)", "",
         f"Roots: {', '.join(str(r) for r in ROOTS)}. Sealed directories (name contains 'factorial', fx_results, fx_logs) skipped.", "",
         f"{len(dirs)} evidence directories; {len(metas)} run_meta.json ({len(dup)} distinct by content); {len(git_rows)} Git repositories; {len(errors)} errors.", "",
         "## Evidence directories by top-level area", "", "| area | dirs | run_meta | arrays |", "|---|---|---|---|"]
area = {}
for d in dirs:
    parts = d["dir"].split("/")
    key = "/".join(parts[:4]) if d["dir"].startswith("C:/dev") else "/".join(parts[:5])
    a = area.setdefault(key, [0, 0, 0])
    a[0] += 1; a[1] += d["run_meta"]; a[2] += d["arrays"]
lines += [f"| {k} | {v[0]} | {v[1]} | {v[2]} |" for k, v in sorted(area.items())]
lines += ["", "## Git repositories", "", "| repo | worktrees | refs | commits touching result files | result paths ever committed |", "|---|---|---|---|---|"]
lines += [f"| {g['repo']} | {len(g['worktrees'])} | {g['n_refs']} | {g['result_commits']} | {len(g['result_files'])} |" for g in git_rows]
lines += ["", "## run_meta copies (same content in several folders)", ""]
lines += [f"- {h}: " + "; ".join(v) for h, v in dup.items() if len(v) > 1][:300]
lines += ["", "## Errors (first 50)", ""] + [f"- {e}" for e in errors[:50]]
(OUT / "extended_sweep.md").write_text("\n".join(lines), encoding="utf-8")
print(f"done in {round(time.time() - t0)} s: {len(dirs)} dirs, {len(metas)} run_meta, {len(git_rows)} repos, {len(errors)} errors")
