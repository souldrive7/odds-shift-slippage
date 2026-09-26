"""Inventory of the experiments on workstation A (EB), for the 2026-09-25 audit. Lists every experiment folder under
C:/dev/msc-thesis/experiments and summarises each run_meta.json (configuration, arm, weight, start, cap, trees, draw,
date, script). It never opens a path containing "factorial" (sealed registered results), never reads prediction arrays,
and computes no metric. Output: the project drive, transfer/eb_results/inventory_eb/ (JSON + Markdown).
usage (Git Bash on EB): /c/dev/msc-thesis/.venv/Scripts/python.exe <this file>"""
import json
import os
import time
from pathlib import Path

ROOT = Path("C:/dev/msc-thesis/experiments")
OUT = Path("C:/dev/capsel_run_2026-09-24/inventory_2026-09-25/inventory_aw_mech")
OUT.mkdir(parents=True, exist_ok=True)
KEYS = ["config", "arm", "weighted", "boost_from_average", "cap", "max_delta_step", "n_estimators", "learning_rate",
        "num_leaves", "draw", "draw_seed", "draw_frac", "sub", "sub_seed", "weight_multiplier", "weight_power", "power",
        "common_weight", "scale_pos_weight", "generated_at", "script", "plan", "machine_code", "n_train", "n_labels"]

runs, folders = [], []
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if "factorial" not in d.lower()]  # sealed: never enter
    rel = Path(dirpath).relative_to(ROOT).as_posix()
    if "factorial" in rel.lower():
        continue
    depth = rel.count("/") + (0 if rel == "." else 1)
    if depth <= 3:
        n_npz = sum(1 for f in filenames if f.endswith((".npz", ".npy")))
        folders.append({"folder": rel, "n_files": len(filenames), "n_arrays": n_npz,
                        "mtime": time.strftime("%Y-%m-%d %H:%M", time.localtime(os.path.getmtime(dirpath)))})
    if "run_meta.json" in filenames:
        try:
            m = json.loads(Path(dirpath, "run_meta.json").read_text(encoding="utf-8"))
        except Exception as e:  # unreadable or partial
            runs.append({"folder": rel, "error": str(e)})
            continue
        row = {"folder": rel}
        for k in KEYS:
            if k in m:
                v = m[k]
                row[k] = v if isinstance(v, (str, int, float, bool)) or v is None else json.dumps(v)[:200]
        lp = m.get("lgbm_params") or m.get("params") or {}
        if isinstance(lp, dict):
            for k in ("max_delta_step", "n_estimators", "learning_rate", "boost_from_average", "scale_pos_weight"):
                if k in lp and k not in row:
                    row["params." + k] = lp[k]
        runs.append(row)

(OUT / "inventory_eb.json").write_text(json.dumps({"root": str(ROOT), "folders": folders, "runs": runs}, ensure_ascii=False, indent=1), encoding="utf-8")
lines = ["# Workstation B (AW) experiment inventory", "", f"{len(folders)} folders (depth <= 3), {len(runs)} run_meta.json files; paths containing 'factorial' skipped.", "",
         "## Folders", "", "| folder | files | arrays | modified |", "|---|---|---|---|"]
lines += [f"| {f['folder']} | {f['n_files']} | {f['n_arrays']} | {f['mtime']} |" for f in folders]
lines += ["", "## Runs (run_meta.json)", "", "| folder | " + " | ".join(KEYS[:12]) + " | generated_at |", "|" + "---|" * 14]
for r in runs:
    lines.append(f"| {r['folder']} | " + " | ".join(str(r.get(k, '')) for k in KEYS[:12]) + f" | {r.get('generated_at', '')} |")
(OUT / "inventory_eb.md").write_text("\n".join(lines), encoding="utf-8")
print(f"wrote {OUT}: {len(folders)} folders, {len(runs)} runs")
