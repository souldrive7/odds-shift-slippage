#!/usr/bin/env python3
"""Fill the outcome placeholders of the ECIR paper with the sentences PREREG_v2_capsel section 12 fixes.

The sentence for each decision category was written on 2026-09-18, before any capped draw was analysed
(docs/ecir_capsel_case_sentences.md). This script selects among them by the category the analysis reports and
writes the result into publications/ecir/main.tex, so that the wording cannot be chosen after seeing the numbers.
Every number in the sentences is a macro that publications/shared/make_tables.py derives from the same result
files (\\nCapsel...), never a typed value.

  python code/fill_case_sentences.py --dry-run     # print what would be written
  python code/fill_case_sentences.py               # write main.tex

Placeholders: [REPL-RESULT], [RECIPE-VERDICT], [CONCLUSION-VERDICT], [START-CONTROL], [START-CONTROL-DECISION],
[FIG3-TITLE].
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "artifacts" / "results" / "canonical"
MAIN = ROOT / "publications" / "ecir" / "main.tex"
SETTINGS = [
    ("santander_lgbm", "Slgbm", "Santander LightGBM"),
    ("santander_xgb", "Sxgb", "Santander XGBoost"),
    ("instacart", "Ic", "Instacart"),
]


def _cat(setting: str) -> tuple[str, dict]:
    f = RES / f"{setting}_capsel_draws.json"
    if not f.exists():
        raise SystemExit(f"missing {f}; run code/capsel_draws.py first")
    r = json.loads(f.read_text(encoding="utf-8"))
    return r["summary_A"]["deployment"]["decision"]["category"].split(" ", 1)[0], r


def _range(tag: str) -> str:
    return rf"\nCapsel{tag}Min{{}} to \nCapsel{tag}Max{{}}"


def repl_result(cats: dict[str, str]) -> str:
    """One sentence per setting, in the registered wording for its category (plan section 12)."""
    per = []
    for setting, tag, name in SETTINGS:
        c = cats[setting]
        rng, med = _range(tag), rf"\nCapsel{tag}Median{{}}"
        if c == "R1":
            per.append(rf"on {name} the twin exceeded the identically calibrated weighted arm by more than $0.005$ $\mapseven$ in every draw ({rng})")
        elif c == "R4":
            per.append(rf"on {name} the twin led in every draw (median {med}, {rng}), not always beyond $0.005$ $\mapseven$")
        elif c == "R3":
            per.append(rf"on {name} the two arms differed by less than $0.005$ $\mapseven$ in every draw ({rng})")
        elif c == "R2":
            per.append(rf"on {name} the weighted arm led (median {med}, {rng}), reversing its single full-data run")
        else:
            per.append(rf"on {name} the direction depended on the draw (the twin led in \nCapsel{tag}NPos{{}} of \nCapsel{tag}Draws{{}}, {rng})")
    s = "In the pre-registered replication, " + "; ".join(per) + "."
    s += " The full-data runs are a reference, not draws."
    if any(cats[k] in ("R1", "R4") for k, _, _ in SETTINGS) and any(
        json.loads((RES / f"{k}_capsel_draws.json").read_text(encoding="utf-8"))["decision"]["direction_disagreement"] for k, _, _ in SETTINGS
    ):
        s += r" Under the test-split protocol the direction was reversed on at least one setting, so the verdict depends on where the calibrator is fitted."
    return s


def recipe_verdict(cats: dict[str, str]) -> str:
    vals = set(cats.values())
    if vals <= {"R1", "R4"}:
        return r"In our replication the twin met that bar in every draw of every setting, so we would not keep the weight for this utility."
    if vals <= {"R3"}:
        return r"In our replication neither arm cleared $0.005$ $\mapseven$ in any draw, so the weight was neither needed nor harmful here."
    if "R2" in vals:
        return r"In our replication the weighted arm met that bar in at least one setting, so a weight can pay at a validation-selected cap."
    return r"In our replication the direction depended on the training draw in at least one setting, so a single comparison is not enough to decide."


def conclusion_verdict(cats: dict[str, str]) -> str:
    vals = set(cats.values())
    if vals <= {"R1", "R4"}:
        return r"and in the pre-registered replication the twin led in every draw."
    if vals <= {"R3"}:
        return r"and in the pre-registered replication the two arms stayed within $0.005$ $\mapseven$ of each other."
    if "R2" in vals:
        return r"and in the pre-registered replication the weighted arm led where a single run had not."
    return r"and the pre-registered replication left the direction dependent on the training draw."


def start_control(cats: dict[str, str]) -> tuple[str, str]:
    """The body sentence on the initial-score control, and the decision sentence in Section 5."""
    r = json.loads((RES / "santander_lgbm_capsel_draws.json").read_text(encoding="utf-8"))
    w0 = r.get("summary_W0", {}).get("deployment", {}).get("N_minus_W0", {}).get("decision", {}).get("category", "").split(" ", 1)[0]
    if not w0:
        return ("The control that starts a weighted arm at its own weighted prior is reported in \\Supp{S8}.", "")
    if w0 in ("R1", "R4"):
        body = r"Starting the weighted arm at its own weighted prior leaves the twin ahead as well (\Supp{S8}), so what we report is not an artefact of the initial score."
        dec = rf"Started at its own weighted prior the weighted arm still trailed the twin ({_range('SlgbmWzero')})."
    elif w0 == "R3":
        body = r"Started at its own weighted prior the same weight comes within the margin of its twin (\Supp{S8}), so the initial score is part of what the comparison measures."
        dec = rf"Started at its own weighted prior the weighted arm was within $0.005$ $\mapseven$ of the twin ({_range('SlgbmWzero')}), so the weight and its initial score have to be reported together."
    elif w0 == "R2":
        body = r"Started at its own weighted prior the same weight leads its twin (\Supp{S8}), so the failure we report belongs to the initial score as much as to the weight."
        dec = rf"Started at its own weighted prior the weighted arm led the twin ({_range('SlgbmWzero')}), so the initial score, not the weight alone, drives the comparison."
    else:
        body = r"The control that starts a weighted arm at its own weighted prior did not resolve the direction (\Supp{S8})."
        dec = rf"Started at its own weighted prior the direction depended on the draw ({_range('SlgbmWzero')})."
    return body, dec


def fig3_title(cats: dict[str, str]) -> str:
    vals = set(cats.values())
    if vals <= {"R1", "R4"}:
        return r"At the validation-selected caps the unweighted twin led its weighted arm in every training draw."
    if vals <= {"R3"}:
        return r"At the validation-selected caps the two arms stayed within the registered margin in every training draw."
    if "R2" in vals:
        return r"At the validation-selected caps the weighted arm led its twin in at least one setting."
    return r"At the validation-selected caps the direction of the comparison depended on the training draw."


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    cats = {s: _cat(s)[0] for s, _, _ in SETTINGS}
    body, dec = start_control(cats)
    filling = {
        "[REPL-RESULT]": repl_result(cats),
        "[RECIPE-VERDICT]": recipe_verdict(cats),
        "[CONCLUSION-VERDICT]": conclusion_verdict(cats),
        "[START-CONTROL]": body,
        "[START-CONTROL-DECISION]": dec,
        "[FIG3-TITLE]": fig3_title(cats),
    }
    text = MAIN.read_text(encoding="utf-8")
    for key, sentence in filling.items():
        print(f"{key}\n  -> {sentence}\n")
        if not args.dry_run:
            if text.count(key) != 1:
                raise SystemExit(f"{key} appears {text.count(key)} times in main.tex")
            text = text.replace(key, sentence)
    if not args.dry_run:
        MAIN.write_text(text, encoding="utf-8", newline="\n")
        print(f"wrote {MAIN}")
    print("categories:", cats)


if __name__ == "__main__":
    main()
