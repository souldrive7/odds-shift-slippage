"""Deviation C110: display macro for the keep-or-drop reading of the registered margin grid (C55 (7), Supp. Table S-M).

Reads artifacts/results/factorial/margin_sensitivity/margin_sensitivity.json (written by the C55 (7) analysis) and applies the
registered keep-weight rule (C46 (5), C49: keep the weight only if one utility is R2 and the other R2 or R3) to the stored category
codes of every keep-or-drop comparison (own-tuned twin; B* for the tuned settings, the fixed cell for Instacart; both weights;
the N0 rows excluded) at every crossed pair of the grid's MAP@7 and rare-tercile recall@7 margins. No new quantity is computed:
the codes and the per-draw points are the analysis file's. The script asserts that the verdict at the registered pair
(0.005, 0.02) equals the registered keep (bibtex W0 and Instacart W0 kept, every other comparison dropped) and that exactly one
comparison changes its verdict anywhere in the grid, and only at the doubled rare-tercile margin; it writes the name of that
setting. It also asserts the fact Supp. Table S-M's caption states: with the full weight (W, W0) the two keeps are the only
comparisons whose every draw favours the weight (twin minus weighted below zero) on either utility, so no dropped full-weight
comparison can become R2 at any margin. Any other outcome stops the script (a sentence would be false).

    python scripts/make_margin_summary_macros.py [--in FILE] [--out DIR]
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REG = ("0.005", "0.02")
FULL_WEIGHT = ("W", "W0")
TEX = "margin_summary_numbers.tex"
SIDECAR = "margin_summary_numbers.json"
NAMES = {"mulan_bibtex": "bibtex", "mulan_corel5k": "corel5k", "mulan_corel16k": "corel16k", "mulan_enron": "enron",
         "mulan_bookmarks": "bookmarks", "santander_lgbm": "Santander LightGBM", "santander_xgb": "Santander XGBoost",
         "instacart": "Instacart", "instacart_w": "Instacart"}


def keep(m: str, r: str) -> bool:
    return (m == "R2" and r in ("R2", "R3")) or (r == "R2" and m in ("R2", "R3"))


def every_draw_favours_weight(metric: dict) -> bool:
    pts = metric["points"]
    return bool(pts) and all(p < 0 for p in pts)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--in", dest="inp", type=Path, default=ROOT / "artifacts/results/factorial/margin_sensitivity/margin_sensitivity.json")
    ap.add_argument("--out", type=Path, default=ROOT / "publications/shared/figures")
    a = ap.parse_args(argv)
    d = json.loads(a.inp.read_text(encoding="utf-8"))
    rows = [r for r in d["factorial"] if r["comparison"] == "own" and r["budget_name"] in ("B*", "fixed cell") and "_n0" not in r["setting"]]
    if len(rows) != 26:
        raise SystemExit(f"[make_margin_summary_macros] FAIL: {len(rows)} keep-or-drop comparisons, expected 26")
    kept, flips = set(), set()
    for r in rows:
        mc, rc = r["metrics"]["map"]["codes"], r["metrics"]["rare"]["codes"]
        base = keep(mc[REG[0]], rc[REG[1]])
        if base:
            kept.add((r["setting"], r["arm_name"]))
        for a_m in mc:
            for a_r in rc:
                if keep(mc[a_m], rc[a_r]) != base:
                    flips.add((r["setting"], r["arm_name"], a_m, a_r))
    if kept != {("mulan_bibtex", "W0"), ("instacart", "W0")}:
        raise SystemExit(f"[make_margin_summary_macros] FAIL: verdicts at the registered margins {sorted(kept)} differ from the registered keeps")
    moved = {(s, arm) for s, arm, _, _ in flips}
    if len(moved) != 1:
        raise SystemExit(f"[make_margin_summary_macros] FAIL: {len(moved)} comparisons change verdict in the grid: {sorted(flips)}")
    (setting, arm), = moved
    rare_margins = sorted({b for _, _, _, b in flips})
    if rare_margins != ["0.04"]:
        raise SystemExit(f"[make_margin_summary_macros] FAIL: the verdict changes at rare margins {rare_margins}, not only at the doubled 0.04")
    # Supp. Table S-M's caption: with the full weight only the two keeps have every draw favouring the weight on a utility,
    # so no margin turns a dropped full-weight comparison into R2 (R2 needs every point estimate below zero)
    favour = {util: sorted((r["setting"], r["arm_name"]) for r in rows if every_draw_favours_weight(r["metrics"][util])) for util in ("map", "rare")}
    favour_full = {k for util in favour for k in favour[util] if k[1] in FULL_WEIGHT}
    if favour_full != kept:
        raise SystemExit(f"[make_margin_summary_macros] FAIL: full-weight comparisons with every draw favouring the weight {sorted(favour_full)} "
                         "differ from the registered keeps")
    for s, arm_ in kept:
        r = next(x for x in rows if (x["setting"], x["arm_name"]) == (s, arm_))
        if any(len(r["metrics"][u]["points"]) != 5 for u in ("map", "rare")):
            raise SystemExit(f"[make_margin_summary_macros] FAIL: the keep {s} {arm_} does not have five draws on both utilities")
    lines = ["% AUTO-GENERATED by scripts/make_margin_summary_macros.py (deviation C110) -- do not edit. Display only: the one setting whose",
             "% keep-or-drop verdict changes anywhere in the crossed margin grid of C55 (7) (Supp. Table S-M); chosen after the results.",
             rf"\newcommand{{\nMsFlipSetting}}{{{NAMES.get(setting, setting)}}}"]
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / TEX).write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    side = {"generator": "scripts/make_margin_summary_macros.py", "deviation": "C110",
            "input": a.inp.resolve().relative_to(ROOT).as_posix() if a.inp.resolve().is_relative_to(ROOT) else a.inp.name,
            "input_sha256": hashlib.sha256(a.inp.read_bytes()).hexdigest(), "n_comparisons": len(rows),
            "registered_margins": {"map": REG[0], "rare": REG[1]}, "kept_at_registered_margins": sorted(kept),
            "flips": sorted(flips), "flip_setting": setting, "flip_arm": arm, "flip_rare_margins": rare_margins,
            "every_draw_favours_weight": {util: [list(k) for k in v] for util, v in favour.items()},
            "full_weight_every_draw_favours_weight": sorted(favour_full)}
    (a.out / SIDECAR).write_text(json.dumps(side, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"  26 comparisons; kept at (0.005, 0.02): {sorted(kept)}; verdict changes only for {setting} {arm} at rare margins {rare_margins};"
          f" full-weight comparisons with every draw favouring the weight: {sorted(favour_full)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
