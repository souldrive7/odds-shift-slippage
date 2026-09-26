"""Page fit of the Table 3 prototypes under every d13 mock (HYPOTHETICAL values only).

For each variant: main.tex := the variant's patch applied to 627d2d7's main.tex (d13: the draft unchanged); for each
mock case: copy the case's display files (as fit_mocks_displays.py does) plus the variant's generated files into the
worktree's shared/figures, build with trackw_build.sh, record the page of \\label{end:body}, the page count, overfull
hboxes, the pages of Table 3 / Fig. 3 / the result paragraph, the free lines on the body's last page (PyMuPDF: the
distance from the last body line to the text-block bottom, in 12 pt baselines) and pdftotext's line count up to the
Reproducibility line (the measure of fit_report.txt); copy the PDF; render PNGs of the Table 3, Fig. 3 and last body
pages for the cases in PNG_CASES; remove the copied files; at the end restore main.tex from git.
usage: python fit_t3.py d13 v1 v2 v3 v4   [--cases clean,v6_same]"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pymupdf

HERE = Path("C:/dev/capsel_run_2026-09-24/table3_2026-09-25")
WT = HERE / "wt"
FIG = WT / "publications/shared/figures"
ECIR = WT / "publications/ecir"
MOCKS = Path("C:/dev/capsel_run_2026-09-24/d13_2026-09-25/mocks")
GEN = HERE / "gen"
BUILD = "C:/dev/capsel_run_2026-09-24/trackw_build.sh"
PDFTOTEXT = "<home>/AppData/Local/Programs/MiKTeX/miktex/bin/x64/pdftotext.exe"
MOCK_FILES = ["factorial_numbers.tex", "fig_factorial_ecir.pdf", "fig_factorial_map_ecir.pdf", "fig_factorial_rare_ecir.pdf",
              "fig_factorial_verdicts_ecir.pdf", "tab_factorial_body.tex", "tab_factorial_categories_body.tex"]
VARIANT_FILES = {"d13": [], "v1": ["tab_t3_v1_body.tex", "fig_t3_map_sym.pdf"], "v2": ["tab_t3_v2_body.tex", "fig_t3_map_code.pdf"],
                 "v3": ["fig_t3_v3_verdicts.pdf"], "v4": ["tab_t3_v4_body.tex", "fig_t3_map_sym.pdf"]}
CASES = ("clean", "mixed", "w0_leads", "incomplete", "hybrid", "v6_same", "v6_diff")
PNG_CASES = ("v6_same", "v6_diff")
BASELINE = 12.0  # LNCS 10 pt text on 12 pt baselines


def apply_variant(v: str) -> None:
    if v == "d13":
        subprocess.run(["git", "-C", str(WT), "checkout", "--", "publications/ecir/main.tex"], check=True)
        return
    # extra overrides (e.g. v1x = v1 with Fig. 3 moved) are separate patch scripts named patch_<v>.py
    subprocess.run([sys.executable, str(HERE / f"patch_{v}.py")], check=True, cwd=HERE)


def label_page(aux: str, label: str) -> str:
    m = re.search(r"\\newlabel\{" + re.escape(label) + r"\}\{\{([^}]*)\}\{([0-9]+)\}", aux)
    return f"{m.group(1)}@p{m.group(2)}" if m else "none"


def measure(pdf: Path, end: int) -> dict:
    doc = pymupdf.open(pdf)
    bottom = 0.0
    for pno in range(1, min(end, doc.page_count)):  # pages 2..end: the lowest text line of any body page
        for b in doc[pno].get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                txt = "".join(sp["text"] for sp in ln["spans"]).strip()
                if txt and max(sp["size"] for sp in ln["spans"]) > 9.5:
                    bottom = max(bottom, ln["bbox"][3])
    last_y = None
    page = doc[end - 1]
    for b in page.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            txt = "".join(sp["text"] for sp in ln["spans"])
            if "B771" in txt:
                last_y = ln["bbox"][3]
    res_page = next((p.number + 1 for p in doc if "The factorial: result." in p.get_text()), None)
    doc.close()
    free = None if last_y is None else round((bottom - last_y) / BASELINE, 1)
    return {"free_lines_last_page": free, "result_paragraph_page": res_page}


def render(pdf: Path, pages: list[int], stem: Path) -> list[str]:
    doc = pymupdf.open(pdf)
    out = []
    for p in sorted(set(pages)):
        pix = doc[p - 1].get_pixmap(dpi=150)
        f = stem.parent / f"{stem.name}-p{p:02d}.png"
        pix.save(f)
        out.append(str(f))
    doc.close()
    return out


def main(argv: list[str]) -> None:
    cases = CASES
    if "--cases" in argv:
        i = argv.index("--cases")
        cases = tuple(argv[i + 1].split(","))
        argv = argv[:i] + argv[i + 2:]
    variants = argv or list(VARIANT_FILES)
    (HERE / "pdf").mkdir(exist_ok=True)
    rows = []
    try:
        for v in variants:
            base_v = re.match(r"v\d|d13", v).group(0)
            apply_variant(v)
            files = VARIANT_FILES.get(v, VARIANT_FILES[base_v])
            for case in cases:
                copied = []
                for f in MOCK_FILES:
                    assert not (FIG / f).exists(), f"{f} already in the worktree"
                    if (MOCKS / case / f).exists():
                        shutil.copy(MOCKS / case / f, FIG / f)
                        copied.append(FIG / f)
                for f in files:
                    assert not (FIG / f).exists(), f"{f} already in the worktree"
                    shutil.copy(GEN / case / f, FIG / f)
                    copied.append(FIG / f)
                try:
                    r = subprocess.run(["bash", BUILD, WT.as_posix()], capture_output=True, text=True)
                    info = [ln for ln in r.stdout.splitlines() if ln.strip()]
                    endm = re.search(r"body ends on page ([0-9]+); ([0-9]+) pages", r.stdout)
                    ovm = re.search(r"overfull hboxes: ([0-9]+)", r.stdout)
                    if not endm:
                        rows.append({"variant": v, "case": case, "error": info})
                        print(v, case, "BUILD FAILED", info)
                        continue
                    end, npages = int(endm.group(1)), int(endm.group(2))
                    pdf = HERE / "pdf" / f"{v}_{case}.pdf"
                    shutil.copy(ECIR / "main.pdf", pdf)
                    aux = (ECIR / "main.aux").read_text(encoding="utf-8", errors="replace")
                    txt = subprocess.run([PDFTOTEXT, "-enc", "UTF-8", "-f", str(end), "-l", str(end), "-layout", str(pdf), "-"],
                                         capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
                    rec = {"variant": v, "case": case, "body_end_page": end, "pages": npages,
                           "overfull": int(ovm.group(1)) if ovm else None,
                           "table3": label_page(aux, "tab:factorial"), "fig3": label_page(aux, "fig:factorial"),
                           "pdftotext_lines_to_Reproducibility": txt.split("Reproducibility")[0].count("\n"),
                           **measure(pdf, end)}
                    log = (ECIR / "main.log").read_text(encoding="utf-8", errors="replace")
                    rec["overfull_detail"] = [ln for ln in log.splitlines() if ln.startswith("Overfull \\hbox")][:4]
                    rec["undefined"] = [ln for ln in info if "ndefined" in ln][:3]
                    if case in PNG_CASES:
                        t3p = int(rec["table3"].split("@p")[1]) if "@p" in rec["table3"] else end
                        f3p = int(rec["fig3"].split("@p")[1]) if "@p" in rec["fig3"] else end
                        (HERE / "png" / v).mkdir(parents=True, exist_ok=True)
                        rec["png"] = render(pdf, [t3p, f3p, end], HERE / "png" / v / case)
                    rows.append(rec)
                    print(json.dumps({k: rec[k] for k in rec if k not in ("png", "overfull_detail")}))
                finally:
                    for f in copied:
                        f.unlink(missing_ok=True)
    finally:
        subprocess.run(["git", "-C", str(WT), "checkout", "--", "publications/ecir/main.tex"], check=True)
        print("restored main.tex; copied files removed")
    out = HERE / "fit_results.jsonl"
    with out.open("a", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
