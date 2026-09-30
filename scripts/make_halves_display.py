"""PREREG_v12 (b) as amended by C75: per-half contrasts of Santander LightGBM on two complementary training halves.

Written 2026-09-30, before any file of (b) was opened. Reads the six fixed-mode analysis files and prints, per contrast,
budget and half, the weighted-role arm minus the twin (calibrated MAP@7 and rare-tercile recall@7) with its 95%
customer-resampled interval, and whether the two halves' signs agree. No category (two halves), no decision.

    python scripts/make_halves_display.py --in <dir> --out <dir>
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

FILES = {  # file tag -> [(label, arm role in the file)]
    "bstar_vs_n": [("W - N (B*)", "w"), ("W0 - N (B*)", "w0")],
    "b60_vs_n": [("W - N (B60)", "w"), ("W0 - N (B60)", "w0")],
    "bstar_w0_vs_n0": [("W0 - N0 (B*)", "w0")],
    "b60_w0_vs_n0": [("W0 - N0 (B60)", "w0")],
    "bstar_n0_vs_n": [("N0 - N (B*)", "w0")],
    "b60_n0_vs_n": [("N0 - N (B60)", "w0")],
}
METRICS = (("map", "delta_map"), ("rare", "delta_rare"))
PREFIX = "santander_lgbm_v12_folds_"


def rows(d: Path) -> list[dict]:
    out = []
    for tag, items in FILES.items():
        p = d / f"{PREFIX}{tag}.json"
        if not p.exists():
            out += [{"contrast": lab, "complete": False} for lab, _ in items]
            continue
        r = json.loads(p.read_text(encoding="utf-8"))
        for lab, arm in items:
            rec: dict = {"contrast": lab, "complete": not r.get("missing_cells")}
            for m, key in METRICS:
                halves = []
                for draw in r["draws"]:
                    blk = r["per_draw"][draw]["fixed"][arm]["own"][key]
                    lo, hi = blk["ci95"]
                    halves.append({"half": draw, "value": -blk["point"], "ci95": [-hi, -lo]})  # weighted-role minus twin
                signs = {(h["value"] > 0) - (h["value"] < 0) for h in halves}
                rec[m] = {"halves": halves, "signs_agree": len(signs) == 1}
            out.append(rec)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="inp", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--prefix", default=PREFIX, help="file prefix, e.g. mulan_bibtex_v13_halves_")
    a = ap.parse_args()
    globals()["PREFIX"] = a.prefix
    rs = rows(a.inp)
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "halves_display.json").write_text(json.dumps(rs, indent=2), encoding="utf-8", newline="\n")
    md = ["| contrast | MAP@7 half 0 [95%] | half 1 [95%] | agree | rare@7 half 0 [95%] | half 1 [95%] | agree |", "|---|---|---|---|---|---|---|"]
    tex = [r"\begin{tabular}{@{}lllll@{}}", r"\toprule", r"contrast & MAP@7, half 0 & half 1 & rare-tercile recall@7, half 0 & half 1 \\", r"\midrule"]
    for r in rs:
        if not r["complete"]:
            md.append(f"| {r['contrast']} | incomplete |||||| ")
            tex.append(f"{r['contrast']} & \\multicolumn{{4}}{{l}}{{incomplete}} \\\\")
            continue
        f = [f"{h['value']:+.4f} [{h['ci95'][0]:+.4f}, {h['ci95'][1]:+.4f}]" for m in ("map", "rare") for h in r[m]["halves"]]
        md.append(f"| {r['contrast']} | {f[0]} | {f[1]} | {r['map']['signs_agree']} | {f[2]} | {f[3]} | {r['rare']['signs_agree']} |")
        tex.append(f"{r['contrast']} & " + " & ".join(x.replace('[', '$[').replace(']', ']$') for x in f) + r" \\")
    tex += [r"\bottomrule", r"\end{tabular}"]
    (a.out / "halves_summary.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    (a.out / "tab_halves_supp.tex").write_text("\n".join(tex) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
