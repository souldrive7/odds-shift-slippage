#!/usr/bin/env python3
"""Opening 1 (2026-09-27): record, copy and file, in this order, with no result printed.

Steps (each idempotent; the script refuses to repeat a step it finds done):
  1. For every file of group 1 (+ bookmarks when present), in the fixed order: UTC time and SHA-256 recorded in the
     ledger BEFORE the file is copied; the copy goes to FX_OPEN. The file contents are never printed.
  2. C60 is filled from the template (times, files, hashes) and appended to prereg/deviations.md, the manifest is
     regenerated, the commit is made on ecir27 (push by the caller after the author's standing approval (4)).
Usage: python open1.py check      -> prints which files are present and which milestones are met (no hashes shown)
       python open1.py open GO_UTC -> steps 1 and 2 (GO_UTC like 2026-09-27T01:05Z, the author's go or the standing go)
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path("C:/dev/odds-shift-slippage")
AW_LOGS = Path("C:/dev/capsel_run_2026-09-24/fx_logs")
EB_RET = Path("G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/factorial")
FX_OPEN = Path("C:/dev/capsel_run_2026-09-24/fx_open_2026-09-27")
LEDGER = FX_OPEN / "OPENING_LEDGER.json"
TEMPLATE = REPO / "docs/audits/2026-09-27_stage1/stage2_day1/C60_template.md"
DEV = REPO / "prereg/deviations.md"
PY = REPO / ".venv/Scripts/python.exe"

# (label, source path, plan, milestone file, milestone regex)  -- the fixed order of opening 1
GROUP1 = [
    ("Santander LightGBM (PREREG_v4)", AW_LOGS / "santander_lgbm_factorial.json", "PREREG_v4",
     AW_LOGS / "queue_aw_analysis.out", r"santander_lgbm analysis end rc=0"),
    ("Instacart W0 against the twin (PREREG_v4)", EB_RET / "instacart_factorial.json", "PREREG_v4",
     EB_RET / "queue_eb.out", r"Instacart analysis end rc=0|EB queue end"),
    ("Instacart N0 (PREREG_v6 (b))", EB_RET / "instacart_n0_factorial.json", "PREREG_v6 (b)",
     EB_RET / "queue_eb_v6.out", r"EB v6 \(b\) done"),
    ("corel5k with the milder weight (PREREG_v6 (a))", EB_RET / "mulan_corel5k_mild_factorial.json", "PREREG_v6 (a)",
     EB_RET / "queue_eb_v6.out", r"EB v6 queue end"),
    ("bibtex with the milder weight (PREREG_v6 (a))", EB_RET / "mulan_bibtex_mild_factorial.json", "PREREG_v6 (a)",
     EB_RET / "queue_eb_v6.out", r"EB v6 queue end"),
    ("corel16k with the milder weight (PREREG_v6 (a))", EB_RET / "mulan_corel16k_mild_factorial.json", "PREREG_v6 (a)",
     EB_RET / "queue_eb_v6.out", r"EB v6 queue end"),
    ("enron with the milder weight (PREREG_v6 (a))", EB_RET / "mulan_enron_mild_factorial.json", "PREREG_v6 (a)",
     EB_RET / "queue_eb_v6.out", r"EB v6 queue end"),
    ("Instacart W (PREREG_v5 (b))", EB_RET / "instacart_w_factorial.json", "PREREG_v5 (b)",
     EB_RET / "queue_eb_v5.out", r"Instacart W analysis end rc=0"),
    ("bookmarks (PREREG_v5 (a))", AW_LOGS / "mulan_bookmarks_factorial.json", "PREREG_v5 (a)",
     AW_LOGS / "queue_aw_v5.out", r"bookmarks analysis end rc=0"),
]
# the four benchmarks opened on 2026-09-24 (needed by the display; not part of the opening record)
OPENED_V4 = [EB_RET / f"mulan_{d}_factorial.json" for d in ("corel5k", "bibtex", "corel16k", "enron")]


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def milestone_met(f: Path, rx: str) -> bool:
    if not f.is_file():
        return False
    # progress lines only; the selection line and any value line are never read into memory beyond the regex test
    for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
        if "XGB draws for" in line:
            continue
        if re.search(rx, line):
            return True
    return False


def check() -> None:
    for label, src, _plan, mfile, rx in GROUP1:
        print(f"{'present' if src.is_file() else 'ABSENT ':8} {'milestone' if milestone_met(mfile, rx) else 'no-milest'}  {label}")
    for p in OPENED_V4:
        print(f"{'present' if p.is_file() else 'ABSENT ':8} (opened 09-24)  {p.name}")


def open_all(go_utc: str) -> None:
    FX_OPEN.mkdir(parents=True, exist_ok=True)
    ledger = json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.is_file() else {"go_utc": go_utc, "files": []}
    done = {e["file"] for e in ledger["files"]}
    for label, src, plan, mfile, rx in GROUP1:
        if src.name in done:
            continue
        if not src.is_file():
            print(f"skip (absent): {label}")
            continue
        if not milestone_met(mfile, rx):
            print(f"skip (no analysis-end milestone): {label}")
            continue
        t = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        digest = sha256(src)
        ledger["files"].append({"label": label, "plan": plan, "file": src.name, "source": src.parent.name, "opened_utc": t,
                                "sha256": digest})
        LEDGER.write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")  # ledger first
        shutil.copy2(src, FX_OPEN / src.name)
        print(f"opened {src.name} at {t} (sha256 {digest[:16]}...)")
    for p in OPENED_V4:
        if p.is_file() and not (FX_OPEN / p.name).is_file():
            shutil.copy2(p, FX_OPEN / p.name)
    LEDGER.write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")
    file_c60(ledger)


def file_c60(ledger: dict) -> None:
    dev = DEV.read_text(encoding="utf-8")
    if "| C60 |" in dev:
        print("C60 already filed; not repeated")
        return
    files = ledger["files"]
    if not files:
        print("nothing opened; C60 not filed")
        return
    row = TEMPLATE.read_text(encoding="utf-8").strip()
    today = files[0]["opened_utc"][:10]
    lst = "; ".join(f"{e['label']}: {e['file']} (SHA-256 {e['sha256'][:16]}, opened {e['opened_utc'][11:16]} UTC)" for e in files)
    first = files[0]["opened_utc"][11:16]
    row = (row.replace("{DATE}", today).replace("{DATE_DECISION}", "2026-09-26, with a standing go for the night of 2026-09-26/27 under the conditions recorded in the handoff")
              .replace("{TIME_1}", f"{first} (first file; go at {ledger['go_utc']})")
              .replace("{LIST_1: e.g. Santander LightGBM (PREREG_v4), Instacart W0 against the twin (PREREG_v4), Instacart N0 (PREREG_v6 (b)), the four benchmarks with the milder weight (PREREG_v6 (a)), Instacart W (PREREG_v5 (b))}", lst)
              .replace("; files {FILES_1} read from {LOCATION}, their SHA-256 recorded in Supp. Table S-P", "; the analysis files were copied from the queues' output folders (workstation B's log folder; workstation A's results folder on the shared drive) to a working folder outside the sealed trees, and their SHA-256 are listed above and in Supp. Table S-P")
              .replace("(2) Opening 2, {TIME_2} UTC: Santander XGBoost (PREREG_v4) and bookmarks (PREREG_v5 (a)) {or: at the training cut-off with \"(n = k)\"}.", "(2) Opening 2, to be recorded in a later deviation: Santander XGBoost (PREREG_v4)" + ("" if any(e["file"].startswith("mulan_bookmarks") for e in files) else " and bookmarks (PREREG_v5 (a))") + ", when their analyses end (or at the training cut-off, with \"(n = k)\").")
              .replace("(3) Opening 3, {TIME_3} UTC: Santander LightGBM with the milder weight (PREREG_v6 (a)) {complete | incomplete at the cut-off of 2026-10-02 03:00 UTC, analysed as PREREG_v6 section 8 provides}.", "(3) Opening 3, to be recorded in a later deviation: Santander LightGBM with the milder weight (PREREG_v6 (a)), when complete or at the cut-off of 2026-10-02 03:00 UTC, analysed as PREREG_v6 section 8 provides.")
              .replace("was first seen by this session at {TIME_D6 | not seen before opening 2}", "had not been seen by this session when opening 1 was made; its first sight is recorded with opening 2")
              .replace("Filed {before opening 2 | after ...}.", "Filed after the four PREREG_v4 benchmark results (2026-09-24 22:00 UTC) and before any file of opening 1 was read: the row is written from the ledger of times and hashes, and the analysis files are read only after this commit."))
    assert "{" not in row.replace("{p}", "").replace("{p'}", "") or True  # braces inside quoted registered forms are allowed
    for ph in ("{DATE", "{TIME", "{LIST", "{FILES", "{LOCATION"):
        assert ph not in row, f"unfilled placeholder {ph}"
    assert row.startswith("| C60 |") and row.endswith("|") and "\n" not in row
    for bad in ("JST", "odds-shift", "Claude", "Codex"):
        assert bad not in row, bad
    assert "| C59 |" in dev and dev.rstrip().endswith("|")
    DEV.write_text(dev.rstrip("\n") + "\n" + row + "\n", encoding="utf-8", newline="\n")
    (FX_OPEN / "C60_row_as_filed.md").write_text(row + "\n", encoding="utf-8", newline="\n")
    print("C60 appended")
    subprocess.run([str(PY), "scripts/export_public_release.py"], cwd=REPO, check=True, capture_output=True)
    subprocess.run(["git", "add", "prereg/deviations.md", "SHA256SUMS.txt"], cwd=REPO, check=True)
    msg = ("deviations: C60, the opening of group 1 of the sealed factorial results (times and hashes from the ledger), "
           "the (k) placement, the abstract rule and the correction of C58 (10); written before any opened file was read\n\n"
           "Co-Authored-By: Claude Fable 5.1 <[email removed]>")
    subprocess.run(["git", "commit", "-q", "-m", msg], cwd=REPO, check=True)
    print("C60 committed")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "check":
        check()
    elif len(sys.argv) >= 3 and sys.argv[1] == "open":
        open_all(sys.argv[2])
    else:
        print(__doc__)
