"""C57 page fit and printed text (2026-09-26). For each HYPOTHETICAL mock case (make_mocks.py output): copy the case's
generated files into the worktree's publications/shared/figures, build main.tex (trackw_build.sh: labels settled, the
page of \\label{end:body}) and the supplement (derive_supplement.py + pdflatex), save both PDFs and their text, extract
the abstract, the Introduction's interpretive sentences, Section 6's result paragraph, the Conclusion and Supp. S8's
registered-sentence paragraph, then remove the copied files again.

usage: python fit_c57.py <worktree> <mock dir> <out dir> [case ...]
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

WT = Path(sys.argv[1])
MOCK = Path(sys.argv[2])
OUT = Path(sys.argv[3])
CASES = sys.argv[4:]
OUT.mkdir(parents=True, exist_ok=True)
FIG = WT / "publications/shared/figures"
ECIR = WT / "publications/ecir"
FILES = ["factorial_numbers.tex", "fig_factorial_ecir.pdf", "fig_factorial_map_ecir.pdf", "fig_factorial_rare_ecir.pdf",
         "fig_factorial_verdicts_ecir.pdf", "tab_factorial_body.tex", "tab_factorial_categories_body.tex",
         "tab_factorial_secondary_body.tex", "tab_factorial_se_supp.tex", "tab_factorial_mild_categories_supp.tex"]
MIKTEX = "<home>/AppData/Local/Programs/MiKTeX/miktex/bin/x64"
PDFTOTEXT = f"{MIKTEX}/pdftotext.exe"
ENV = {**__import__("os").environ, "PATH": MIKTEX + ";" + __import__("os").environ["PATH"]}


def text(pdf: Path, first: int | None = None, last: int | None = None) -> str:
    args = [PDFTOTEXT, "-enc", "UTF-8"] + (["-f", str(first), "-l", str(last)] if first else []) + [str(pdf), "-"]
    return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace").stdout


def flat(s: str) -> str:
    s = re.sub(r"-\n(?=[a-z])", "", s)  # hyphenation at line ends
    return re.sub(r"\s+", " ", s)


def between(s: str, a: str, b: str) -> str:
    i = s.find(a)
    if i < 0:
        return f"<not found: {a!r}>"
    j = s.find(b, i + len(a))
    return s[i: j if j > 0 else i + 3000]


def build_supp() -> str:
    subprocess.run([sys.executable, "derive_supplement.py"], cwd=ECIR, capture_output=True, check=True)
    for f in ("supplement.aux", "supplement.bbl"):
        (ECIR / f).unlink(missing_ok=True)
    ok = True
    for step in (["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "supplement.tex"], ["bibtex", "supplement"],
                 ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "supplement.tex"],
                 ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "supplement.tex"]):
        r = subprocess.run(step, cwd=ECIR, capture_output=True, text=True, env=ENV, encoding="utf-8", errors="replace")
        if r.returncode != 0 and step[0] == "pdflatex":
            ok = False
            break
    log = (ECIR / "supplement.log").read_text(encoding="utf-8", errors="replace")
    pages = re.search(r"Output written on supplement.pdf \((\d+) pages", log)
    undef = sorted(set(re.findall(r"(?:Reference|Citation) `[^']*' .*undefined", log)))
    return f"supplement {'ok' if ok else 'FAILED'}; {pages.group(1) if pages else '?'} pages; undefined: {undef[:3]}"


for f in FILES:
    assert not (FIG / f).exists(), f"{f} already in the worktree; remove it first"
report = []
try:
    for case in CASES:
        for f in FILES:
            if (MOCK / case / f).exists():
                shutil.copy(MOCK / case / f, FIG / f)
        r = subprocess.run(["bash", "C:/dev/capsel_run_2026-09-24/trackw_build.sh", str(WT)], capture_output=True, text=True)
        info = [ln for ln in r.stdout.splitlines() if ln.strip()]
        end = next((ln.split("page ")[1].split(";")[0] for ln in info if "body ends" in ln), "?")
        pdf = ECIR / "main.pdf"
        shutil.copy(pdf, OUT / f"main_{case}.pdf")
        whole = text(pdf)
        (OUT / f"main_{case}.txt").write_text(whole, encoding="utf-8")
        last = text(pdf, int(end), int(end)) if end.isdigit() else ""
        body_lines = last.split("Reproducibility")[0].count("\n")
        aux = (ECIR / "main.aux").read_text(encoding="utf-8", errors="replace")
        pages = {lab: (m.group(1) if (m := re.search(r"\\newlabel\{" + re.escape(lab) + r"\}\{\{[^}]*\}\{([0-9]+)\}", aux)) else "?")
                 for lab in ("tab:factorial", "fig:factorial", "sec:decision")}
        supp = build_supp()
        spdf = ECIR / "supplement.pdf"
        shutil.copy(spdf, OUT / f"supp_{case}.pdf")
        stext = text(spdf)
        (OUT / f"supp_{case}.txt").write_text(stext, encoding="utf-8")
        w = flat(whole)
        s = flat(stext)
        abstract = between(w, "Abstract.", "Keywords")
        n_words = sum(any(ch.isalnum() for ch in tok) for tok in abstract.replace("Abstract.", "").split())
        parts = {
            "abstract": abstract,
            "introduction (interpretive)": between(w, "A registered factorial answers the third question", "Contributions") if "Contributions" in w else between(w, "A registered factorial answers the third question", "("),
            "Section 6 design": between(w, "The factorial (PREREG", "Margins:"),
            "Section 6 result": between(w, "The factorial: result.", "Rare labels and popularity."),
            "Scope": between(w, "Scope.", "Strength of the evidence."),
            "Registration": between(w, "Registration.", "Reproducibility") if "Registration." in w else "<none>",
            "Conclusion": between(w, "From the default start a booster does not realize", "Reproducibility"),
            "Table 3 caption": between(w, "The registered factorial: the category", "Numbers:"),
            "Supp S8 sentences": between(s, "The registered sentences, verbatim", "Table S-F"),
            "Supp factorial paragraph": between(s, "The registered factorial (PREREG_v4 to v6).", "Each arm is tuned"),
        }
        head = f"{case:16s} {info} | lines on page {end} up to Reproducibility: {body_lines} | Table 3 p.{pages['tab:factorial']}, Fig. factorial p.{pages['fig:factorial']} | abstract words (pdftotext) {n_words} | {supp}"
        print(head, flush=True)
        report.append("=" * 100 + "\n" + head + "\n" + "\n".join(f"--- {k}:\n{v}" for k, v in parts.items()))
finally:
    for f in FILES:
        (FIG / f).unlink(missing_ok=True)
(OUT / "fit_report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
print("removed the copied mock files; report:", OUT / "fit_report.txt")
