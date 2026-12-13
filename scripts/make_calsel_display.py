"""PREREG_v10 section 6: the E2 and I1 sentences and the supplement table, from the outputs of code/factorial_calsel.py.

Writes publications/shared/figures/calsel_numbers.tex (macros) and publications/shared/figures/tab_calsel_body.tex
(table rows). The sentences follow PREREG_v10 6 (a) and (b) in C49's form:

  E2: "Re-selected on calibrated validation MAP@7, the rule keeps the weight from the default start {in no setting |
       on S} and from its weighted prior {in no setting | on S}{, and it is undecided on U}."
  I1: "Adding alpha ln w_j to the calibrated twin's logits at serving (alpha chosen on validation), the rule keeps the
       adjusted twin over the twin {in no setting | on S}{, and it is undecided on U}."

A setting of the seven without an output is named after ", and it was not computed on N" (PREREG_v10 8: reported as
not computed). \\nCalselKeepClause is the E2 sentence starting in lower case without its full stop, for the
Introduction's selection clause (6 (a)). Every sentence carries no outcome word of its own beyond the rule's.

Usage:  python scripts/make_calsel_display.py <calsel_*.json ...> [--out-dir publications/shared/figures]
        python scripts/make_calsel_display.py --selftest
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SETTINGS = ("santander_lgbm", "santander_xgb", "mulan_corel5k", "mulan_bibtex", "mulan_corel16k", "mulan_enron", "mulan_bookmarks")
NAMES = {"santander_lgbm": "Santander LightGBM", "santander_xgb": "Santander XGBoost", "mulan_corel5k": "corel5k", "mulan_bibtex": "bibtex",
         "mulan_corel16k": "corel16k", "mulan_enron": "enron", "mulan_bookmarks": "bookmarks"}
BENCH4 = ("mulan_corel5k", "mulan_bibtex", "mulan_corel16k", "mulan_enron")
SANT = ("santander_lgbm", "santander_xgb")
START = {"w": "from the default start", "w0": "from its weighted prior"}


def group(settings: list[str]) -> str:
    """C46-like names: 'the four benchmarks', 'both Santander learners', otherwise the settings in SETTINGS order."""
    ss = [s for s in SETTINGS if s in settings]
    parts: list[str] = []
    if all(s in ss for s in SANT):
        parts.append("both Santander learners")
        ss = [s for s in ss if s not in SANT]
    if all(s in ss for s in BENCH4):
        rest = [s for s in ss if s not in BENCH4]
        parts += [NAMES[s] for s in rest if s in SANT] + ["the four benchmarks"] + [NAMES[s] for s in rest if s not in SANT]
    else:
        parts += [NAMES[s] for s in ss]
    return parts[0] if len(parts) == 1 else (", ".join(parts[:-1]) + " and " + parts[-1])


def where(settings: list[str]) -> str:
    return "in no setting" if not settings else ("in every setting" if len(settings) == len(SETTINGS) else "on " + group(settings))


def code(cat: str) -> str:
    return cat.split()[0] if cat.startswith("R") else "inc."


def load(paths: list[Path]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for p in paths:
        r = json.loads(p.read_text(encoding="utf-8"))
        s = r["setting"]
        if s not in SETTINGS:
            raise SystemExit(f"refused: unknown setting {s!r} in {p.name}")
        if s in out:
            raise SystemExit(f"refused: two outputs for {s}")
        out[s] = r
    return out


def sentences(res: dict[str, dict]) -> dict[str, str]:
    missing = [s for s in SETTINGS if s not in res]
    tail_nc = "" if not missing else f", and it was not computed on {group(missing)}"
    by = {a: {v: [s for s in SETTINGS if s in res and res[s]["keep"][a] == v] for v in ("kept", "twin", "undecided")} for a in ("w", "w0")}
    und = []
    for a in ("w", "w0"):
        if by[a]["undecided"]:
            und.append(f"on {group(by[a]['undecided'])} {START[a]}")
    tail_u = "" if not und else ", and it is undecided " + " and ".join(und)
    core = (f"the rule keeps the weight {START['w']} {where(by['w']['kept'])} and {START['w0']} {where(by['w0']['kept'])}{tail_u}{tail_nc}")
    e2 = f"Re-selected on calibrated validation $\\mapseven$, {core}."
    clause = f"re-selected on calibrated validation $\\mapseven$ (registered after the results), {core}"
    la = {v: [s for s in SETTINGS if s in res and res[s]["logit_adjustment"]["keep"] == v] for v in ("kept", "twin", "undecided")}
    tail_lu = "" if not la["undecided"] else f", and it is undecided on {group(la['undecided'])}"
    i1 = (f"Adding $\\alpha\\ln w_j$ to the calibrated twin's logits at serving ($\\alpha$ chosen on validation), the rule keeps the adjusted twin "
          f"over the twin {where(la['kept'])}{tail_lu}{tail_nc}.")
    return {"CalselKeepSentence": e2, "CalselKeepClause": clause, "CalselLaSentence": i1, "CalselNComputed": str(len(res))}


def table_rows(res: dict[str, dict]) -> list[str]:
    rows = []
    for s in SETTINGS:
        if s not in res:
            rows.append(f"{NAMES[s]} & \\multicolumn{{8}}{{l}}{{not computed}} \\\\")
            continue
        r = res[s]
        for a in ("w", "w0"):
            reg, cal = r["selection_registered_recomputed"][a]["Bstar"], r["selection"][a]["Bstar"]
            sm = r["summaries"]["Bstar"][a]["own"]
            med = sm["map_at_k"].get("median")
            med_s = "--" if med is None else f"{med:+.4f}"
            cm, cr = code(sm["map_at_k"]["decision"]["category"]), code(sm["rare_tercile_recall_at_k"]["decision"]["category"])
            nc = r["selection"]["n"]["Bstar"]
            rows.append(f"{NAMES[s] if a == 'w' else ''} & {a.upper()} & {reg['cap']}/{reg['checkpoint']} & {cal['cap']}/{cal['checkpoint']} & "
                        f"{nc['cap']}/{nc['checkpoint']} & {med_s} & {cm} & {cr} & {r['keep'][a]} \\\\")
    return rows


def la_rows(res: dict[str, dict]) -> list[str]:
    rows = []
    for s in SETTINGS:
        if s not in res:
            continue
        la = res[s]["logit_adjustment"]
        sm = la["summaries"]
        med = sm["map_at_k"].get("median")
        medr = sm["rare_tercile_recall_at_k"].get("median")
        rows.append(f"{NAMES[s]} & {la['alpha']:g} & {'--' if med is None else f'{med:+.4f}'} & {code(sm['map_at_k']['decision']['category'])} & "
                    f"{'--' if medr is None else f'{medr:+.4f}'} & {code(sm['rare_tercile_recall_at_k']['decision']['category'])} & {la['keep']} \\\\")
    return rows


def write(res: dict[str, dict], out_dir: Path) -> None:
    sents = sentences(res)
    head = "% generated by scripts/make_calsel_display.py from the PREREG_v10 outputs; do not edit\n"
    macros = "".join(f"\\newcommand{{\\n{k}}}{{{v}}}\n" for k, v in sents.items())
    (out_dir / "calsel_numbers.tex").write_text(head + macros, encoding="utf-8", newline="\n")
    (out_dir / "tab_calsel_body.tex").write_text(head + "\n".join(table_rows(res)) + "\n", encoding="utf-8", newline="\n")
    (out_dir / "tab_calsel_la_body.tex").write_text(head + "\n".join(la_rows(res)) + "\n", encoding="utf-8", newline="\n")


def selftest() -> None:
    sys.path.insert(0, str(ROOT / "code"))
    import factorial_analysis as fa
    import factorial_calsel as fc
    checks = []
    checks.append(("group names", group(["mulan_bibtex"]) == "bibtex" and group(list(BENCH4)) == "the four benchmarks"
                   and group(["santander_lgbm", "santander_xgb", "mulan_enron"]) == "both Santander learners and enron"
                   and group(["santander_lgbm", "mulan_bibtex", "mulan_enron"]) == "Santander LightGBM, bibtex and enron"))
    with tempfile.TemporaryDirectory() as td:
        cps = [60, 120, 180]
        res = {}
        for name, scen in (("mulan_bibtex", "sel"), ("santander_lgbm", "null")):
            root = Path(td) / name
            ids = fc.write_selection_synthetic(root, cps) if scen == "sel" else fa.write_synthetic(root, "null", cps)
            r = fc.analyse_calsel(name, root, root / fa.config_name(fa.TWIN, "inf", "full") / "run_meta.json", ids if name.startswith("santander") else None, 7, cps, fa.EPS_MAP, 0.01, list(fa.DRAWS_DEFAULT))
            res[name] = json.loads(json.dumps(r, default=float))
        out = Path(td) / "fig"
        out.mkdir()
        write(res, out)
        mac = (out / "calsel_numbers.tex").read_text(encoding="utf-8")
        tab = (out / "tab_calsel_body.tex").read_text(encoding="utf-8")
        checks.append(("four macros", mac.count("\\newcommand") == 4))
        checks.append(("not-computed tail names the five missing settings", "it was not computed on Santander XGBoost, the four" not in mac and "not computed on Santander XGBoost, corel5k, corel16k, enron and bookmarks" in mac))
        checks.append(("null setting keeps the twin from both starts", res["santander_lgbm"]["keep"] == {"w": "twin", "w0": "twin"}))
        checks.append(("table: two rows per computed setting, one per missing", tab.count("\\\\") == 2 * 2 + 5))
        checks.append(("no braces left open", mac.count("{") == mac.count("}")))
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(("PASS " if ok else "FAIL ") + n)
    if bad:
        raise SystemExit(f"selftest failed: {bad}")
    print(f"selftest: {len(checks)} checks passed")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="*", type=Path)
    ap.add_argument("--out-dir", type=Path, default=ROOT / "publications" / "shared" / "figures")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    if not args.inputs:
        ap.error("give the calsel_*.json outputs")
    write(load(args.inputs), args.out_dir)
    print(f"wrote calsel_numbers.tex, tab_calsel_body.tex and tab_calsel_la_body.tex to {args.out_dir}")


if __name__ == "__main__":
    main()
