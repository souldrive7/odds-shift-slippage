#!/usr/bin/env python3
"""Append the section-11 qualification of PREREG_v2_capsel to the Recipe (2) verdict, after the fill.

Section 11 of the plan: "W0 secondary: if Delta0 is R2 or R3 while Delta is R1 or R4, the recommendation is
qualified: '...for the weight as LightGBM applies it by default; started at its weighted prior the weight [was not
worse / helped]'". code/fill_case_sentences.py writes the verdict sentence but has no branch for this qualification
(deviation C41 (d)); this script runs after it, reads the same result files, and appends the registered wording to
the verdict sentence when the condition holds. It changes nothing otherwise.

  python code/apply_section11_qualifier.py --dry-run
  python code/apply_section11_qualifier.py
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RES = ROOT / "artifacts" / "results" / "canonical"
MAIN = ROOT / "publications" / "ecir" / "main.tex"
sys.path.insert(0, str(HERE))
from fill_case_sentences import SETTINGS, recipe_verdict  # noqa: E402

QUALIFIER = {
    "R3": ", for the weight as LightGBM applies it by default; started at its weighted prior the weight was not worse.",
    "R2": ", for the weight as LightGBM applies it by default; started at its weighted prior the weight helped.",
}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    cats = {}
    for setting, _tag, _name in SETTINGS:
        f = RES / f"{setting}_capsel_draws.json"
        if not f.exists():
            raise SystemExit(f"missing {f}; run code/capsel_draws.py and code/fill_case_sentences.py first")
        cats[setting] = json.loads(f.read_text(encoding="utf-8"))["summary_A"]["deployment"]["decision"]["category"].split(" ", 1)[0]
    r = json.loads((RES / "santander_lgbm_capsel_draws.json").read_text(encoding="utf-8"))
    d0 = r.get("summary_W0", {}).get("deployment", {}).get("N_minus_W0", {}).get("decision", {}).get("category", "").split(" ", 1)[0]
    delta = cats["santander_lgbm"]
    print(f"Delta (Santander LightGBM, primary): {delta}; Delta0 (N - W0): {d0 or 'absent'}")
    if not (d0 in QUALIFIER and delta in ("R1", "R4")):
        print("section 11 does not apply; nothing to do")
        return
    verdict = recipe_verdict(cats)
    assert verdict.endswith("."), verdict
    text = MAIN.read_text(encoding="utf-8")
    if text.count(verdict) != 1:
        raise SystemExit(f"the verdict sentence occurs {text.count(verdict)} times in main.tex; run fill_case_sentences.py first")
    new = verdict[:-1] + QUALIFIER[d0]
    if new in text:
        print("qualifier already present")
        return
    print("verdict:   " + verdict)
    print("qualified: " + new)
    if args.dry_run:
        print("dry run; main.tex unchanged")
        return
    MAIN.write_text(text.replace(verdict, new), encoding="utf-8", newline="\n")
    print(f"wrote {MAIN}")


if __name__ == "__main__":
    main()
