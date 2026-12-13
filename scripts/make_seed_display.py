"""PREREG_v15 display: the registered cells under a second learner seed, Santander LightGBM, beside the registered (seed-42)
categories; the benchmarks' determinism check; the one sentence the Limitations print.

Written 2026-10-01, before any file of PREREG_v15 was opened (plan section 3). Reads only factorial_analysis.py outputs and
the registered result files; every printed number and verdict word comes from them. A missing group prints as not run.

Inputs:
  --in <dir>          santander_lgbm_v15_seed2_{b60,bstar}_{w_vs_n,w0_vs_n,w0_vs_n0}.json  (fixed mode, --flat-layout)
  --registered <dir>  artifacts/results/factorial: santander_lgbm_factorial.json (W, W0 against the own-tuned twin) and
                      crossed/santander_lgbm_v11_n0twin.json (W0 against the tuned same-start twin N0)
  --bench <file>      mulan_v15_seed_check.json (workstation A's comparison with the registered benchmark files), optional
Outputs (--out <dir>): seed_numbers.tex (macros \\nSeed...), tab_seed_supp.tex (Supp. Table S-AA rows), seed_summary.md,
seed_display.json.

    python scripts/make_seed_display.py --in <dir> --registered artifacts/results/factorial --bench <file> --out <dir>
    python scripts/make_seed_display.py --mock <dir>      # synthetic files, then the display (no data)
    python scripts/make_seed_display.py --selftest
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from factorial_calsel import code_of, keep_verdict  # noqa: E402  (C49: the registered keep rule on two category strings)

# contrast tag -> (label, arm key in the seed-2 fixed file, registered file, registered budget key, registered arm key)
CONTRASTS = (
    ("b60_w_vs_n", "W - N (B60)", "w", "factorial", "B60", "w"),
    ("b60_w0_vs_n", "W0 - N (B60)", "w0", "factorial", "B60", "w0"),
    ("b60_w0_vs_n0", "W0 - N0 (B60)", "w0", "n0twin", "B60", "w0"),
    ("bstar_w_vs_n", "W - N (B*)", "w", "factorial", "Bstar", "w"),
    ("bstar_w0_vs_n", "W0 - N (B*)", "w0", "factorial", "Bstar", "w0"),
    ("bstar_w0_vs_n0", "W0 - N0 (B*)", "w0", "n0twin", "Bstar", "w0"),
)
METRICS = (("map", "map_at_k", "delta_map"), ("rare", "rare_tercile_recall_at_k", "delta_rare"))
KEEPS = (("W", "bstar_w_vs_n"), ("W0", "bstar_w0_vs_n"))  # the registered keep of each start reads the B* categories (PREREG_v4)
PREFIX = "santander_lgbm_v15_seed2_"
REGISTERED = {"factorial": "santander_lgbm_factorial.json", "n0twin": "crossed/santander_lgbm_v11_n0twin.json"}
SUPP = r"\Supp{S-AA}"


def _load(p: Path) -> dict | None:
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def registered_categories(reg_dir: Path) -> dict[str, dict[str, str]]:
    """contrast tag -> {map: category, rare: category} from the registered (seed-42) files."""
    files = {k: _load(reg_dir / v) for k, v in REGISTERED.items()}
    out: dict[str, dict[str, str]] = {}
    for tag, _, _, which, bud, arm in CONTRASTS:
        f = files[which]
        if f is None:
            out[tag] = {m: "incomplete" for m, _, _ in METRICS}
            continue
        s = f["summaries"][bud][arm]["own"]
        out[tag] = {m: s[key]["decision"]["category"] for m, key, _ in METRICS}
    return out


def seed_rows(in_dir: Path, reg: dict[str, dict[str, str]]) -> list[dict]:
    rows = []
    for tag, label, arm, _, _, _ in CONTRASTS:
        f = _load(in_dir / f"{PREFIX}{tag}.json")
        row: dict = {"tag": tag, "contrast": label, "complete": f is not None and not f.get("missing_cells")}
        for m, key, dkey in METRICS:
            row[f"reg_{m}"] = code_of(reg[tag][m])
            if row["complete"]:
                s = f["summaries"]["fixed"][arm]["own"][key]
                pts = [f["per_draw"][d]["fixed"][arm]["own"][dkey]["point"] for d in f["draws"]]
                row[f"seed_{m}"] = code_of(s["decision"]["category"])
                row[f"median_{m}"] = float(s["decision"]["median"])
                row[f"range_{m}"] = [float(min(pts)), float(max(pts))]
            else:
                row[f"seed_{m}"] = "incomplete"
        rows.append(row)
    return rows


def summarize(rows: list[dict], reg: dict[str, dict[str, str]], bench: dict | None) -> dict:
    by = {r["tag"]: r for r in rows}
    done = all(r["complete"] for r in rows)
    n_cat = 2 * len(rows)
    same = sum(1 for r in rows if r["complete"] for m, _, _ in METRICS if r[f"reg_{m}"] == r[f"seed_{m}"])
    keeps = []
    for start, tag in KEEPS:
        r = by[tag]
        k_reg = keep_verdict(reg[tag]["map"], reg[tag]["rare"])
        k_seed = keep_verdict(r["seed_map"], r["seed_rare"]) if r["complete"] else "undecided"
        keeps.append({"start": start, "registered": k_reg, "seed2": k_seed, "same": k_reg == k_seed})
    k_same = sum(1 for k in keeps if k["same"])
    b = None if bench is None else {"n_compared": int(bench["n_compared"]), "n_identical": int(bench["n_identical"])}
    return {"santander_done": done, "n_categories": n_cat, "n_categories_same": same, "n_keeps": len(keeps), "n_keeps_same": k_same, "keeps": keeps, "bench": b}


def sentence(s: dict) -> str:
    """The Limitations sentence (plan section 3 as amended by C92 before any result was read: the benchmark counts print in
    Supp. S-AA, the body's parenthesis names only the determinism). Prints only what was run."""
    bench_ok = s["bench"] is not None and s["bench"]["n_compared"] > 0
    all_id = bench_ok and s["bench"]["n_identical"] == s["bench"]["n_compared"]
    only = r"LightGBM's bin-boundary sample on Santander"
    if bench_ok and not all_id:  # C93: a differing benchmark fit is named in the lead, never contradicted by the parenthesis
        lead, paren = r"A second learner seed changes " + only + " and some benchmark fits", " (" + SUPP + ")"
    else:
        lead = r"A second learner seed changes nothing but " + only
        paren = (" (the other boosted fits do not use the seed; " + SUPP + ")") if all_id else (" (" + SUPP + ")")
    if not s["santander_done"]:
        return lead + paren + "; a second seed on Santander was not run."
    if s["n_categories_same"] == s["n_categories"] and s["n_keeps_same"] == s["n_keeps"]:
        return lead + paren + r", and there it left every registered category and keep verdict unchanged."
    return (lead + paren + r", and there it left \nSeedCatSame{} of \nSeedCategories{} registered categories and \nSeedKeepSame{} of "
            r"\nSeedKeeps{} keep verdicts unchanged.")


def write(out: Path, rows: list[dict], s: dict) -> None:
    out.mkdir(parents=True, exist_ok=True)
    b = s["bench"]
    lines = [
        "% AUTO-GENERATED by scripts/make_seed_display.py (PREREG_v15 section 3) -- do not edit.",
        rf"\newcommand{{\nSeedContrasts}}{{{len(rows)}}}",
        rf"\newcommand{{\nSeedCategories}}{{{s['n_categories']}}}",
        rf"\newcommand{{\nSeedCatSame}}{{{s['n_categories_same'] if s['santander_done'] else '--'}}}",
        rf"\newcommand{{\nSeedKeeps}}{{{s['n_keeps']}}}",
        rf"\newcommand{{\nSeedKeepSame}}{{{s['n_keeps_same'] if s['santander_done'] else '--'}}}",
        rf"\newcommand{{\nSeedBenchCells}}{{{'--' if b is None else b['n_compared']}}}",
        rf"\newcommand{{\nSeedBenchIdentical}}{{{'--' if b is None else b['n_identical']}}}",
        rf"\newcommand{{\nSeedSentence}}{{{sentence(s)}}}",
    ]
    (out / "seed_numbers.tex").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    tex = [r"\begin{tabular}{@{}lcccccc@{}}", r"\toprule",
           r"contrast & \multicolumn{2}{c}{MAP@7} & \multicolumn{2}{c}{rare-tercile recall@7} & \multicolumn{2}{c@{}}{seed 2: median [min, max] over the draws} \\",
           r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}\cmidrule(l){6-7}",
           r" & seed 42 & seed 2 & seed 42 & seed 2 & MAP@7 & rare-tercile recall@7 \\", r"\midrule"]
    md = ["| contrast | MAP@7 seed 42 | seed 2 | rare@7 seed 42 | seed 2 | seed-2 MAP@7 median [min, max] | seed-2 rare@7 median [min, max] |",
          "|---|---|---|---|---|---|---|"]
    for r in rows:
        if not r["complete"]:
            tex.append(f"{r['contrast']} & {r['reg_map']} & \\multicolumn{{5}}{{l}}{{not run}} \\\\")
            md.append(f"| {r['contrast']} | {r['reg_map']} | not run | {r['reg_rare']} | not run | | |")
            continue
        f = [f"{r[f'median_{m}']:+.4f} [{r[f'range_{m}'][0]:+.4f}, {r[f'range_{m}'][1]:+.4f}]" for m, _, _ in METRICS]
        tex.append(f"{r['contrast']} & {r['reg_map']} & {r['seed_map']} & {r['reg_rare']} & {r['seed_rare']} & "
                   + " & ".join(x.replace('[', '$[').replace(']', ']$') for x in f) + r" \\")
        md.append(f"| {r['contrast']} | {r['reg_map']} | {r['seed_map']} | {r['reg_rare']} | {r['seed_rare']} | {f[0]} | {f[1]} |")
    tex += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_seed_supp.tex").write_text("\n".join(tex) + "\n", encoding="utf-8", newline="\n")
    md += ["", f"keeps: {s['keeps']}", f"benchmark check: {b}", "", "sentence: " + sentence(s)]
    (out / "seed_summary.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    (out / "seed_display.json").write_text(json.dumps({"rows": rows, "summary": s, "sentence": sentence(s)}, indent=1), encoding="utf-8", newline="\n")


def build(in_dir: Path, reg_dir: Path, bench_file: Path | None, out: Path) -> dict:
    reg = registered_categories(reg_dir)
    rows = seed_rows(in_dir, reg)
    bench = _load(bench_file) if bench_file else None
    s = summarize(rows, reg, bench)
    write(out, rows, s)
    return {"rows": rows, "summary": s, "sentence": sentence(s)}


# ----------------------------------------------------------------------------------------------------- mock / selftest
def _cat(code: str) -> str:
    return {"R1": "R1 stable twin advantage", "R2": "R2 stable weighted advantage", "R3": "R3 practically equivalent",
            "R4": "R4 directional twin advantage", "R5": "R5 unresolved"}[code]


def _fixed_file(tag: str, arm: str, cats: dict[str, str], medians: dict[str, float]) -> dict:
    draws = ["h0", "h1", "h2", "h3", "h4"]
    per_draw = {d: {"fixed": {arm: {"own": {"delta_map": {"point": medians["map"] + 0.001 * (i - 2)},
                                           "delta_rare": {"point": medians["rare"] + 0.01 * (i - 2)}}}}} for i, d in enumerate(draws)}
    summ = {"fixed": {arm: {"own": {key: {"median": medians[m], "n_positive": 5, "decision": {"category": _cat(cats[m]), "median": medians[m]}}
                                    for m, key, _ in METRICS}}}}
    return {"setting": PREFIX + tag, "mode": "fixed", "draws": draws, "missing_cells": [], "per_draw": per_draw, "summaries": summ}


def mock(root: Path, *, change: bool = False, bench_identical: bool = True, santander: bool = True) -> tuple[Path, Path, Path]:
    in_dir, reg_dir, out = root / "in", root / "registered", root / "out"
    in_dir.mkdir(parents=True, exist_ok=True); (reg_dir / "crossed").mkdir(parents=True, exist_ok=True)
    reg_cats = {"B60": {"w": ("R1", "R4"), "w0": ("R3", "R5")}, "Bstar": {"w": ("R1", "R5"), "w0": ("R3", "R5")}}
    n0_cats = {"B60": {"w0": ("R3", "R5")}, "Bstar": {"w0": ("R3", "R5")}}

    def reg_file(cats: dict) -> dict:
        return {"summaries": {bud: {arm: {"own": {key: {"decision": {"category": _cat(cats[bud][arm][i])}} for i, (m, key, _) in enumerate(METRICS)}}
                                     for arm in cats[bud]} for bud in cats}}
    (reg_dir / "santander_lgbm_factorial.json").write_text(json.dumps(reg_file(reg_cats)), encoding="utf-8")
    (reg_dir / "crossed" / "santander_lgbm_v11_n0twin.json").write_text(json.dumps(reg_file(n0_cats)), encoding="utf-8")
    if santander:
        for tag, _, arm, which, bud, rarm in CONTRASTS:
            c = (reg_cats if which == "factorial" else n0_cats)[bud][rarm]
            cats = {"map": c[0], "rare": c[1]}
            if change and tag == "bstar_w_vs_n":
                cats = {"map": "R2", "rare": "R3"}  # a flipped keep under seed 2 (reported as seed sensitivity only)
            med = {"map": 0.02 if cats["map"] in ("R1", "R4") else (-0.01 if cats["map"] == "R2" else 0.002), "rare": 0.03 if cats["rare"] in ("R1", "R4") else 0.0}
            (in_dir / f"{PREFIX}{tag}.json").write_text(json.dumps(_fixed_file(tag, arm, cats, med)), encoding="utf-8")
    n = 150
    bench = {"plan": "prereg/PREREG_v15_seed.md", "seed": 2, "n_compared": n, "n_identical": n if bench_identical else n - 3, "rows": []}
    (root / "mulan_v15_seed_check.json").write_text(json.dumps(bench), encoding="utf-8")
    return in_dir, reg_dir, out


def selftest() -> None:
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        in_dir, reg_dir, out = mock(root)
        r = build(in_dir, reg_dir, root / "mulan_v15_seed_check.json", out)
        s = r["summary"]
        assert s["santander_done"] and s["n_categories"] == 12 and s["n_categories_same"] == 12 and s["n_keeps_same"] == 2
        assert [k["registered"] for k in s["keeps"]] == ["twin", "twin"]
        assert r["sentence"].startswith("A second learner seed changes nothing but") and "every registered category and keep verdict unchanged" in r["sentence"]
        assert "(the other boosted fits do not use the seed; " in r["sentence"] and "nSeedBench" not in r["sentence"] and r["sentence"].count("S-AA") == 1
        tex = (out / "seed_numbers.tex").read_text(encoding="utf-8")
        assert r"\newcommand{\nSeedCatSame}{12}" in tex and r"\newcommand{\nSeedBenchCells}{150}" in tex and r"\newcommand{\nSeedSentence}{" in tex
        assert (out / "tab_seed_supp.tex").read_text(encoding="utf-8").count(r"\\") == 6 + 2
        # a flipped keep and a benchmark difference: counted, never relabelled
        in_dir, reg_dir, out = mock(root / "b", change=True, bench_identical=False)
        r = build(in_dir, reg_dir, root / "b" / "mulan_v15_seed_check.json", out)
        s = r["summary"]
        assert s["n_categories_same"] == 10 and s["n_keeps_same"] == 1 and s["keeps"][0]["seed2"] == "kept" and s["keeps"][0]["registered"] == "twin"
        assert r"\nSeedCatSame{} of \nSeedCategories{}" in r["sentence"] and "and some benchmark fits" in r["sentence"] and "nothing but" not in r["sentence"] and r["sentence"].count("S-AA") == 1
        # Santander not run: the determinism half only
        in_dir, reg_dir, out = mock(root / "c", santander=False)
        r = build(in_dir, reg_dir, root / "c" / "mulan_v15_seed_check.json", out)
        assert not r["summary"]["santander_done"] and r["sentence"].startswith("A second learner seed changes nothing but") and r["sentence"].endswith("a second seed on Santander was not run.") and r["sentence"].count("S-AA") == 1
        assert "not run" in (out / "tab_seed_supp.tex").read_text(encoding="utf-8")
        # no benchmark file: no parenthesis
        r = build(in_dir, reg_dir, None, out)
        assert "(the other boosted" not in r["sentence"] and r["summary"]["bench"] is None and r["sentence"].count("S-AA") == 1
    print("selftest ok")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="in_dir", type=Path)
    ap.add_argument("--registered", type=Path, default=ROOT / "artifacts/results/factorial")
    ap.add_argument("--bench", type=Path, default=None)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--mock", type=Path, default=None)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        selftest(); return 0
    if a.mock is not None:
        in_dir, reg_dir, out = mock(a.mock)
        r = build(in_dir, reg_dir, a.mock / "mulan_v15_seed_check.json", out)
    else:
        if a.in_dir is None or a.out is None:
            ap.error("--in and --out are required (or --mock / --selftest)")
        r = build(a.in_dir, a.registered, a.bench, a.out)
    print((a.out if a.mock is None else a.mock / "out") / "seed_summary.md")
    print(r["sentence"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
