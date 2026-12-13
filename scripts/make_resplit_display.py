"""PREREG_v16 display: 5x2 cross-validation re-partitioned replicates on the four benchmarks, beside the registered categories
and keep verdicts; the body sentence and the Limitations sentence.

Written 2026-10-03, before any file of PREREG_v16 exists (plan section 7). Reads only code/resplit_analysis.py outputs and the
registered result files; every printed number and verdict word comes from them. A benchmark without a complete output (all
ten replicates) prints as not run, and the counts cover the complete benchmarks only.

Inputs:
  --in <dir>          <dataset>_resplit.json for corel5k, bibtex, corel16k, enron (artifacts/results/resplit)
  --registered <dir>  artifacts/results/factorial: mulan_<dataset>_factorial.json (W and W0 against N, PREREG_v4) and
                      crossed/mulan_<dataset>_v11_n0twin.json (W0 against the tuned N0, PREREG_v11)
Outputs (--out <dir>, default publications/shared/figures):
  resplit_numbers.tex   macros \\nRs... (below)
  tab_resplit_body.tex  the rows of Supp. Table S-RS; 12 columns:
                        benchmark & contrast & MAP@7: registered | replicates | median [min, max] | F (p)
                        & rare-tercile recall@7: registered | replicates | median [min, max] | F (p)
                        & kept: registered | replicates \\\\   (B* block first, then a B60 block without the kept columns)
  resplit_summary.md, resplit_display.json

Macros. Counts: \\nRsReplicates (10), \\nRsPairs (5), \\nRsBenchDone (complete benchmarks), \\nRsCategories and \\nRsCatSame
(registered categories compared / unchanged: 3 contrasts x 2 budgets x 2 utilities per complete benchmark), \\nRsKeeps and
\\nRsKeepSame (keep verdicts at B*: 3 per complete benchmark). Per benchmark D in {CorelFive, Bibtex, CorelSixteen, Enron},
contrast C in {WN, WzN, WzNz} (W vs N, W0 vs N, W0 vs N0), budget B in {Bs, Bsixty} (B*, B60) and utility U in {Map, Rare}:
\\nRsCat<D><C><B><U> (category code over the replicates), \\nRsMed / \\nRsMin / \\nRsMax<D><C><B><U> (point estimates, twin minus
weighted), \\nRsF / \\nRsP<D><C><B><U> (5x2cv F and its F(10, 5) upper-tail p); \\nRsKeep<D><C> and \\nRsRegKeep<D><C>.
Sentences: \\nRsBodySentence (Section 3.2, Robustness, at most two lines), \\nRsLimitSentence (Limitations).

    python scripts/make_resplit_display.py --in artifacts/results/resplit --registered artifacts/results/factorial --out <dir>
    python scripts/make_resplit_display.py --mock <dir>      # synthetic files, then the display (no data)
    python scripts/make_resplit_display.py --selftest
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

DATASETS = ("corel5k", "bibtex", "corel16k", "enron")
DS_TAG = {"corel5k": "CorelFive", "bibtex": "Bibtex", "corel16k": "CorelSixteen", "enron": "Enron"}
# contrast -> (macro tag, label, registered file key, registered arm)
CONTRASTS = (
    ("w_vs_n", "WN", r"W vs N", "factorial", "w"),
    ("w0_vs_n", "WzN", r"W0 vs N", "factorial", "w0"),
    ("w0_vs_n0", "WzNz", r"W0 vs N0", "n0twin", "w0"),
)
BUDGETS = (("Bstar", "Bs", "B*"), ("B60", "Bsixty", "B60"))
METRICS = (("map_at_k", "Map", "MAP@7"), ("rare_tercile_recall_at_k", "Rare", "rare-tercile recall@7"))
REGISTERED = {"factorial": "mulan_{ds}_factorial.json", "n0twin": "crossed/mulan_{ds}_v11_n0twin.json"}
N_REPLICATES, N_PAIRS = 10, 5
SUPP = r"\Supp{Table~S-RS}"
MISSING = "--"


def _load(p: Path) -> dict | None:
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def num(x: float | None, digits: int = 4, signed: bool = True) -> str:
    if x is None:
        return MISSING
    return rf"\ensuremath{{{x:+.{digits}f}}}" if signed else f"{x:.{digits}f}"


def pval(p: float | None) -> str:
    if p is None:
        return MISSING
    return r"\ensuremath{<}0.001" if p < 0.001 else f"{p:.3f}"


def registered(reg_dir: Path) -> dict:
    """{dataset: {contrast: {budget: {metric: category}, 'keep': verdict}}} from the registered files."""
    out: dict = {}
    for ds in DATASETS:
        files = {k: _load(reg_dir / v.format(ds=ds)) for k, v in REGISTERED.items()}
        out[ds] = {}
        for c, _, _, which, arm in CONTRASTS:
            f = files[which]
            row: dict = {}
            for b, _, _ in BUDGETS:
                row[b] = {m: ("incomplete" if f is None else f["summaries"][b][arm]["own"][m]["decision"]["category"]) for m, _, _ in METRICS}
            row["keep"] = keep_verdict(row["Bstar"]["map_at_k"], row["Bstar"]["rare_tercile_recall_at_k"])
            out[ds][c] = row
    return out


def rows_of(in_dir: Path, reg: dict) -> dict:
    """{dataset: {'complete': bool, contrast: {...}}} with the replicate summaries beside the registered categories."""
    out: dict = {}
    for ds in DATASETS:
        f = _load(in_dir / f"{ds}_resplit.json")
        complete = f is not None and bool(f.get("complete")) and len(f.get("replicates_analysed", [])) == N_REPLICATES
        d: dict = {"complete": complete}
        for c, *_ in CONTRASTS:
            row: dict = {"reg_keep": reg[ds][c]["keep"], "keep": f["keep_over_replicates"][c] if complete else "not run"}
            for b, _, _ in BUDGETS:
                for m, _, _ in METRICS:
                    cell = {"reg": code_of(reg[ds][c][b][m])}
                    if complete:
                        s = f["summaries"][c][b][m]
                        cell.update(rep=code_of(s["decision"]["category"]), median=s["median"], min=s["min"], max=s["max"],
                                    F=s["f_5x2cv"]["F"], p=s["f_5x2cv"]["p"])
                    else:
                        cell.update(rep="not run", median=None, min=None, max=None, F=None, p=None)
                    row[f"{b}|{m}"] = cell
            d[c] = row
        out[ds] = d
    return out


def summarize(rows: dict) -> dict:
    done = [ds for ds in DATASETS if rows[ds]["complete"]]
    n_cat = same = n_keep = keep_same = 0
    for ds in done:
        for c, *_ in CONTRASTS:
            r = rows[ds][c]
            for b, _, _ in BUDGETS:
                for m, _, _ in METRICS:
                    n_cat += 1
                    same += r[f"{b}|{m}"]["reg"] == r[f"{b}|{m}"]["rep"]
            n_keep += 1
            keep_same += r["reg_keep"] == r["keep"]
    return {"bench_done": done, "n_bench_done": len(done), "n_categories": n_cat, "n_categories_same": same, "n_keeps": n_keep, "n_keeps_same": keep_same}


def body_sentence(s: dict) -> str:
    """Section 3.2 (Robustness), after "The other checks were filed after the results."; outcome-neutral: the counts are the
    only slots. Variants by the number of complete benchmarks only. Measured on 2026-10-03 in llncs with T1 fontenc (slots
    filled with two-digit counts): 679 pt (all four) and 688 pt (some) against two lines of 347 pt."""
    core = r"Re-tuned in \nRsReplicates{} re-partitioned replicates (training and test rows disjoint within each pair)"
    tail = r", \nRsKeepSame{} of \nRsKeeps{} keep verdicts stood (" + SUPP + ")."
    if s["n_bench_done"] == len(DATASETS):
        return core + " per benchmark" + tail
    if s["n_bench_done"] == 0:
        return ""
    return core + r" on \nRsBenchDone{} benchmarks" + tail


def limit_sentence(s: dict) -> str:
    if s["n_bench_done"] == 0:
        return ""
    return (r"The re-partitioned replicates share rows across pairs, cover " + ("the four benchmarks" if s["n_bench_done"] == len(DATASETS) else r"\nRsBenchDone{} benchmarks")
            + r" only and were filed after the results.")


def macro_name(*parts: str) -> str:
    name = "nRs" + "".join(parts)
    if not name.isalpha():
        raise ValueError(f"macro name {name!r} is not letters only")
    return name


def write(out: Path, rows: dict, s: dict) -> dict[str, str]:
    out.mkdir(parents=True, exist_ok=True)
    mac: dict[str, str] = {
        macro_name("Replicates"): str(N_REPLICATES),
        macro_name("Pairs"): str(N_PAIRS),
        macro_name("BenchDone"): str(s["n_bench_done"]),
        macro_name("Categories"): str(s["n_categories"]),
        macro_name("CatSame"): str(s["n_categories_same"]),
        macro_name("Keeps"): str(s["n_keeps"]),
        macro_name("KeepSame"): str(s["n_keeps_same"]),
    }
    for ds in DATASETS:
        for c, ct, *_ in CONTRASTS:
            r = rows[ds][c]
            mac[macro_name("Keep", DS_TAG[ds], ct)] = r["keep"]
            mac[macro_name("RegKeep", DS_TAG[ds], ct)] = r["reg_keep"]
            for b, bt, _ in BUDGETS:
                for m, mt, _ in METRICS:
                    cell = r[f"{b}|{m}"]
                    tag = (DS_TAG[ds], ct, bt, mt)
                    mac[macro_name("Cat", *tag)] = cell["rep"] if cell["rep"] != "not run" else MISSING
                    mac[macro_name("Med", *tag)] = num(cell["median"])
                    mac[macro_name("Min", *tag)] = num(cell["min"])
                    mac[macro_name("Max", *tag)] = num(cell["max"])
                    mac[macro_name("F", *tag)] = num(cell["F"], 2, signed=False)
                    mac[macro_name("P", *tag)] = pval(cell["p"])
    mac[macro_name("BodySentence")] = body_sentence(s)
    mac[macro_name("LimitSentence")] = limit_sentence(s)
    lines = ["% AUTO-GENERATED by scripts/make_resplit_display.py (PREREG_v16 section 7) -- do not edit."]
    lines += [rf"\newcommand{{\{k}}}{{{v}}}" for k, v in mac.items()]
    (out / "resplit_numbers.tex").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    tex = ["% AUTO-GENERATED by scripts/make_resplit_display.py (PREREG_v16 section 7) -- do not edit. Supp. Table S-RS rows (12 columns)."]
    md = ["| budget | benchmark | contrast | MAP@7 reg | rep | median [min, max] | F (p) | rare reg | rep | median [min, max] | F (p) | kept reg | rep |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    heading = {"Bstar": r"$B^\ast$ (primary)", "B60": r"$B_{60}$ (secondary)"}
    for b, _, blabel in BUDGETS:
        tex.append(r"\multicolumn{12}{@{}l}{\emph{" + heading[b] + r"}} \\")
        for i, ds in enumerate(DATASETS):
            for j, (c, _, clabel, *_r) in enumerate(CONTRASTS):
                r = rows[ds][c]
                first = ds if j == 0 else ""
                if not rows[ds]["complete"]:
                    reg = " & ".join(r[f"{b}|{m}"]["reg"] for m, _, _ in METRICS)
                    tex.append(f"{first} & {clabel} & \\multicolumn{{10}}{{l}}{{not run (registered: {reg})}} \\\\")
                    md.append(f"| {blabel} | {ds} | {clabel} | {r[f'{b}|map_at_k']['reg']} | not run | | | {r[f'{b}|rare_tercile_recall_at_k']['reg']} | not run | | | {r['reg_keep']} | not run |")
                    continue
                parts, mparts = [], []
                for m, _, _ in METRICS:
                    cell = r[f"{b}|{m}"]
                    rng = f"{num(cell['median'])}~[{num(cell['min'])}, {num(cell['max'])}]"
                    fp = MISSING if cell["F"] is None else f"{num(cell['F'], 2, signed=False)} ({pval(cell['p'])})"
                    parts.append(f"{cell['reg']} & {cell['rep']} & {rng} & {fp}")
                    mparts.append(f"{cell['reg']} | {cell['rep']} | {cell['median']:+.4f} [{cell['min']:+.4f}, {cell['max']:+.4f}] | "
                                  + ("--" if cell["F"] is None else f"{cell['F']:.2f} ({cell['p']:.3f})"))
                keep = f"{r['reg_keep']} & {r['keep']}" if b == "Bstar" else " & "
                tex.append(f"{first} & {clabel} & " + " & ".join(parts) + f" & {keep} \\\\")
                md.append(f"| {blabel} | {ds} | {clabel} | " + " | ".join(mparts) + (f" | {r['reg_keep']} | {r['keep']} |" if b == "Bstar" else " | | |"))
            if i < len(DATASETS) - 1:
                tex.append(r"\addlinespace[2pt]")
        if b == "Bstar":
            tex.append(r"\midrule")
    (out / "tab_resplit_body.tex").write_text("\n".join(tex) + "\n", encoding="utf-8", newline="\n")
    md += ["", f"summary: {s}", "", "body: " + body_sentence(s), "", "limitations: " + limit_sentence(s)]
    (out / "resplit_summary.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    (out / "resplit_display.json").write_text(json.dumps({"rows": rows, "summary": s, "body_sentence": body_sentence(s), "limit_sentence": limit_sentence(s)}, indent=1),
                                              encoding="utf-8", newline="\n")
    return mac


def build(in_dir: Path, reg_dir: Path, out: Path) -> dict:
    reg = registered(reg_dir)
    rows = rows_of(in_dir, reg)
    s = summarize(rows)
    mac = write(out, rows, s)
    return {"rows": rows, "summary": s, "macros": mac, "body_sentence": body_sentence(s), "limit_sentence": limit_sentence(s)}


# ----------------------------------------------------------------------------------------------------- mock / selftest
CAT = {"R1": "R1 stable twin advantage", "R2": "R2 weighted advantage", "R3": "R3 practically equivalent", "R4": "R4 directional twin advantage", "R5": "R5 unresolved"}
REG_MOCK = {"w_vs_n": ("R1", "R3"), "w0_vs_n": ("R2", "R2"), "w0_vs_n0": ("R5", "R5")}  # (MAP, rare) at both budgets


def mock(root: Path, *, datasets: tuple[str, ...] = DATASETS, flip: bool = False) -> tuple[Path, Path, Path]:
    """Registered files with REG_MOCK's categories; resplit outputs for `datasets` that repeat them (flip: bibtex's W0 vs N
    becomes R1/R1 over the replicates, which changes 4 categories and 1 keep verdict)."""
    in_dir, reg_dir, out = root / "in", root / "registered", root / "out"
    in_dir.mkdir(parents=True, exist_ok=True)
    (reg_dir / "crossed").mkdir(parents=True, exist_ok=True)
    for ds in DATASETS:
        def summ(arms: dict) -> dict:
            return {"summaries": {b: {arm: {"own": {m: {"decision": {"category": CAT[codes[i]]}} for i, (m, _, _) in enumerate(METRICS)}}
                                      for arm, codes in arms.items()} for b, _, _ in BUDGETS}}
        (reg_dir / f"mulan_{ds}_factorial.json").write_text(json.dumps(summ({"w": REG_MOCK["w_vs_n"], "w0": REG_MOCK["w0_vs_n"]})), encoding="utf-8")
        (reg_dir / "crossed" / f"mulan_{ds}_v11_n0twin.json").write_text(json.dumps(summ({"w0": REG_MOCK["w0_vs_n0"]})), encoding="utf-8")
    for ds in datasets:
        summaries, keeps = {}, {}
        for c, *_ in CONTRASTS:
            codes = ("R1", "R1") if (flip and ds == "bibtex" and c == "w0_vs_n") else REG_MOCK[c]
            summaries[c] = {}
            for b, _, _ in BUDGETS:
                summaries[c][b] = {}
                for i, (m, _, _) in enumerate(METRICS):
                    med = {"R1": 0.02, "R2": -0.012, "R3": 0.0, "R4": 0.01, "R5": 0.003}[codes[i]]
                    summaries[c][b][m] = {"median": med, "min": med - 0.004, "max": med + 0.005, "decision": {"category": CAT[codes[i]]},
                                          "f_5x2cv": {"F": None, "p": None} if codes[i] == "R3" else {"F": 6.5 if codes[i] in ("R1", "R2") else 1.2, "p": 0.024 if codes[i] in ("R1", "R2") else 0.44}}
            keeps[c] = keep_verdict(CAT[codes[0]], CAT[codes[1]])
        doc = {"setting": f"mulan_{ds}", "complete": True, "replicates_analysed": [f"rep{r}{h}" for r in range(5) for h in "AB"], "summaries": summaries, "keep_over_replicates": keeps}
        (in_dir / f"{ds}_resplit.json").write_text(json.dumps(doc), encoding="utf-8")
    return in_dir, reg_dir, out


BANNED = ("replication", "independent replication", "independent seeds", "independent training sets", "significant", "confirmed", "causes", "explains", "never", "fails")


def selftest() -> None:
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        r = build(*mock(root / "a"))
        s = r["summary"]
        assert s["n_bench_done"] == 4 and s["n_categories"] == 48 and s["n_categories_same"] == 48 and s["n_keeps"] == 12 and s["n_keeps_same"] == 12
        tex = (root / "a" / "out" / "resplit_numbers.tex").read_text(encoding="utf-8")
        assert r"\newcommand{\nRsCatBibtexWzNBsMap}{R2}" in tex and r"\newcommand{\nRsKeepBibtexWzN}{kept}" in tex and r"\newcommand{\nRsFEnronWNBsRare}{--}" in tex
        assert "re-partitioned replicates (training and test rows disjoint within each pair)" in r["body_sentence"] and r["body_sentence"].count("S-RS") == 1
        assert all(w not in (r["body_sentence"] + r["limit_sentence"]).lower() for w in BANNED)
        assert tex.count("{") == tex.count("}") and all(line.startswith(("%", r"\newcommand{\nRs")) for line in tex.splitlines())
        tab = (root / "a" / "out" / "tab_resplit_body.tex").read_text(encoding="utf-8")
        data_rows = [ln for ln in tab.splitlines() if ln.endswith(r"\\") and not ln.startswith(r"\multicolumn")]
        assert len(data_rows) == 24 and all(ln.count("&") == 11 for ln in data_rows), [ln.count("&") for ln in data_rows]
        # a changed outcome: counted, not relabelled
        r = build(*mock(root / "b", flip=True))
        assert r["summary"]["n_categories_same"] == 44 and r["summary"]["n_keeps_same"] == 11
        assert r["rows"]["bibtex"]["w0_vs_n"]["reg_keep"] == "kept" and r["rows"]["bibtex"]["w0_vs_n"]["keep"] == "twin"
        # two benchmarks not run: counts over the complete ones; the sentence names how many
        r = build(*mock(root / "c", datasets=("bibtex", "enron")))
        assert r["summary"]["n_bench_done"] == 2 and r["summary"]["n_keeps"] == 6 and r"on \nRsBenchDone{} benchmarks" in r["body_sentence"]
        assert "not run" in (root / "c" / "out" / "tab_resplit_body.tex").read_text(encoding="utf-8")
        # nothing run: no sentence
        r = build(*mock(root / "d", datasets=()))
        assert r["body_sentence"] == "" and r["limit_sentence"] == ""
    print("selftest ok")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="in_dir", type=Path, default=ROOT / "artifacts/results/resplit")
    ap.add_argument("--registered", type=Path, default=ROOT / "artifacts/results/factorial")
    ap.add_argument("--out", type=Path, default=ROOT / "publications/shared/figures")
    ap.add_argument("--mock", type=Path, default=None)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        selftest()
        return 0
    if a.mock is not None:
        r = build(*mock(a.mock))
        out = a.mock / "out"
    else:
        r = build(a.in_dir, a.registered, a.out)
        out = a.out
    print(out / "resplit_summary.md")
    print(r["body_sentence"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
