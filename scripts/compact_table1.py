"""Table 1 (the body's numeric category table, C55 (1), C68) in its compact print form; run after make_factorial_display.py.

Three presentation changes, no value, mark or category changes (round-4 review, G3, 2026-09-29):
  1. the ln w column leaves the body table (it was an en dash in six of eight rows; the medians stay in the supplement);
  2. a kept cell's weight mark (W, W0, Wh, W0h) is set in bold, so the two rows where the rule keeps a weight stand out;
  3. the caption keys (\\nFxCatTableKey, \\nFxCatTableKeptKey in factorial_numbers.tex) name only the marks the table prints.
Every other cell, the column order and the table's size and \\tabcolsep stay as the generator's width model chose them.
Idempotent: a table already compacted (its "% COMPACTED" line) is left as it is.

Usage: python scripts/compact_table1.py [--figures publications/shared/figures]
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

TABLE = "tab_factorial_table2_body.tex"
NUMBERS = "factorial_numbers.tex"
MARKER = "% COMPACTED by scripts/compact_table1.py: ln w column dropped, kept weight marks in bold, caption keys pruned to the marks printed"
GLYPH = {"R1": r"\blacktriangledown", "R4": r"\triangledown", "R2": r"\blacktriangle", "R3": r"\approx", "R5": r"\diamond",
         "R5+": r"\diamond\!\downarrow", "R5-": r"\diamond\!\uparrow"}
WEIGHT_MARK = re.compile(r"(?<![A-Za-z{])(W0h|Wh|W0|W)(?![A-Za-z0-9])")


def split_row(line: str) -> list[str]:
    return line[: -len(r" \\")].split(" & ")


def present_glyphs(rows: list[list[str]]) -> set[str]:
    text = " ".join(" ".join(r) for r in rows)
    found = set()
    for k, g in GLYPH.items():
        if k in ("R5+", "R5-"):
            if g in text:
                found.add(k)
        elif re.search(re.escape(g) + r"(?!\\!)(?![A-Za-z])", text):
            found.add(k)
    return found


def mark_key(found: set[str], text: str) -> str:
    parts = []
    twin = [f"${GLYPH[k]}$ {k}" for k in ("R1", "R4") if k in found]
    if twin:
        parts.append(" and ".join(twin) + ", the twin ahead")
    if "R2" in found:
        parts.append(f"${GLYPH['R2']}$ R2, the arm ahead")
    if "R3" in found:
        parts.append(f"${GLYPH['R3']}$ R3, within the margin")
    if "R5" in found or "R5+" in found or "R5-" in found:
        sub = [(k, w) for k, w in (("R5+", "the twin"), ("R5-", "the arm")) if k in found]
        s = f"${GLYPH['R5']}$ R5"
        if sub:
            s += " (" + " / ".join(f"${GLYPH[k]}$" for k, _ in sub) + ": " + " / ".join(w for _, w in sub) + " ahead in every draw, within the margin at the median)"
        parts.append(s)
    if "inc." in text:
        parts.append("inc.: fewer than three draws")
    if re.search(r"\(\d\)", text):
        parts.append("(k) after a MAP@7 mark or a B60 pair: that comparison's draws, both utilities")
    return "; ".join(parts)


def compact(fig: Path) -> bool:
    tpath, npath = fig / TABLE, fig / NUMBERS
    lines = tpath.read_text(encoding="utf-8").splitlines()
    if any(ln.startswith("% COMPACTED") for ln in lines):
        return False
    out, body_rows = [], []
    header_seen = 0
    for ln in lines:
        if ln.startswith(r"\begingroup\setlength{\tabcolsep}") and ln.endswith(r"\tiny"):
            # without ln w the table is narrower than the text: set it one size up and scale it to the text width
            # (about 7.7 pt printed instead of 7 pt); graphicx is loaded by main.tex
            ln = ln[: -len(r"\tiny")] + r"\scriptsize\resizebox{\textwidth}{!}{%"
        elif ln == r"\end{tabular}":
            ln = r"\end{tabular}}"
        elif ln.startswith(r"\begin{tabular}{@{}lr"):
            ln = ln.replace(r"\begin{tabular}{@{}lr", r"\begin{tabular}{@{}l", 1)
        elif ln.startswith(r"\cmidrule"):
            ln = re.sub(r"\{(\d+)-(\d+)\}", lambda m: "{%d-%d}" % (int(m.group(1)) - 1, int(m.group(2)) - 1), ln)
        elif ln.startswith(" & ") and ln.endswith(r" \\"):  # a header row: its second cell is ln w's (empty in the two group rows)
            header_seen += 1
            ln = ln.replace(r" & $\ln w$ & ", " & ", 1) if r"$\ln w$" in ln else ln.replace(" & & ", " & ", 1)
        elif ln.endswith(r" \\") and " & " in ln:
            cells = split_row(ln)
            if True:
                cells = cells[:1] + cells[2:]
                ncols_kept = 2 if cells[-1].startswith(("N", "W", r"\mbox")) and cells[-2].startswith(("N", "W", r"\mbox")) else 1
                for i in range(len(cells) - ncols_kept, len(cells)):
                    cells[i] = WEIGHT_MARK.sub(lambda m: r"\textbf{" + m.group(1) + "}", cells[i])
                body_rows.append(cells)
            ln = " & ".join(cells) + r" \\"
        out.append(ln)
    assert header_seen == 3, f"expected three header rows, found {header_seen}"
    out.insert(1, MARKER)
    tpath.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")

    text = " ".join(" ".join(r) for r in body_rows)
    nums = npath.read_text(encoding="utf-8")
    key = mark_key(present_glyphs(body_rows), text)
    nums, n1 = re.subn(r"(\\newcommand\{\\nFxCatTableKey\}\{).*(\}\n)", lambda m: m.group(1) + key.replace("\\", "\\\\").replace("\\\\", "\\") + m.group(2), nums)
    kept = [c for r in body_rows for c in r[-2:]]
    kept_key = r"Kept at B$^{*}$ (Instacart: its cell), default / weighted-prior start: N the twin, \textbf{W} or \textbf{W0} the weight"
    if any("?" in c for c in kept):
        kept_key += ", ? undecided"
    kept_key += r", -- no comparison; the $\sqrt{\cdot}$ column: Wh, W0h"
    nums, n2 = re.subn(r"(\\newcommand\{\\nFxCatTableKeptKey\}\{).*(\}\n)", lambda m: m.group(1) + kept_key + m.group(2), nums)
    assert n1 == 1 and n2 == 1, (n1, n2)
    npath.write_text(nums, encoding="utf-8", newline="\n")
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--figures", type=Path, default=Path(__file__).resolve().parents[1] / "publications" / "shared" / "figures")
    a = ap.parse_args()
    print("compacted" if compact(a.figures) else "already compact", a.figures / TABLE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
