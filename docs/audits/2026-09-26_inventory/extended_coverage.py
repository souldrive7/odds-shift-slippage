"""Second coverage pass for RECONCILED.md section A2 (2026-09-26): the extended sweep.

Inputs: extended/extended_sweep.json (evidence directories and run_meta of C:/dev, user folders, Claude scratchpads,
G:/マイドライブ/06_研究; sealed directories were skipped by the sweep), the two machine listings and coverage_A2.py's
row rules. Every run_meta.json of the sweep is read as JSON (no array is opened, no path containing 'factorial' is
read) and classified:
  row      a run of section A1 (the file sits in C:/dev/msc-thesis/experiments, the AW listing)
  copy     (b) a copy of an A1 run: equal JSON, or the same config and generated_at (the repository's copies rename
           'dataset'); the canonical copy is the AW (or EB) original
  earlier  (b) an earlier version of an A1 run
  smoke    (a) a smoke test or tooling check
  missing  (c) a real experiment missing from section A
  oos      out of scope (not a class-weight arm of this study)
Evidence directories without a run_meta are classified by path. Writes extended_coverage.md and prints the counts.

usage: python extended_coverage.py
"""
import importlib.util
import json
import re
import sys
from collections import Counter, OrderedDict, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
INV = Path(__file__).resolve().parent
EXT = INV / "extended"
BS = chr(92)
ROOT = "C:/dev/msc-thesis/experiments/"
spec = importlib.util.spec_from_file_location("cov", INV / "coverage_A2.py")
cov = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cov)


def norm(p: str) -> str:
    return p.replace(BS, "/")


def load(p: str) -> dict:
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return {"__error__": str(e)}


def canon(m: dict) -> str:
    return json.dumps(m, sort_keys=True, ensure_ascii=False)


def leaf(p: str) -> str:
    return p.rstrip("/").split("/")[-1]


# ------------------------------------------------------------------ run_meta without a match in the listings
# (regex on the normalised path, class, label, reason)
NONE_RULES = [
    (r"/scratchpad/synth/", "smoke", "S-synth", "synthetic arrays (5,000-10,000 rows, no provenance) written for the factorial analysis self-test and display mocks; configs fx_{w,w0,n}_c{0.3..inf}_{full,h0-h4} and unweighted/weighted/weighted_bfa0"),
    (r"/scratchpad/smoke_fx(_xgb)?/", "smoke", "S-smoke-fx", "factorial trainer smoke on 2,707-3,000 rows and 4-5 labels (2026-09-24 12:53-12:57 UTC), before PREREG_v4 was filed"),
    (r"/scratchpad/tier0/lgbm_anchor2?/", "smoke", "S-tier0-anchor", "deviation C33 (b) determinism anchors: full-scale AW retrains of S06 draw 0 (weighted_sub0) and of the S02/S03 c = 2 pair, compared by hash only (2026-09-17 15:25-15:36 UTC)"),
    (r"/scratchpad/tier0/lgbm_smoke/", "smoke", "S-tier0-smoke", "PREREG_v2 pipeline smoke at full scale (unweighted_mds2_sub1, weighted_bfa0_mds2_sub1 = S09/S12 draw-1 configurations) before the governed runs (15:27-15:30 UTC); read by no analysis"),
    (r"/scratchpad/tier0/xgb_(anchor|smoke)/", "smoke", "S-tier0-xgb", "C33 (a) XGBoost intercept check: 1-2 labels, 270k-300k rows or full rows"),
    (r"/scratchpad/det_mlp/", "smoke", "S-mlp", "MLP determinism check for T1 (20,000 rows, 200 labels)"),
    (r"/scratchpad/smoke_(mlp|flush)/", "smoke", "S-mlp", "T1 smoke and the flush-denormal check of the amendment (DEV:8): 3,000 rows, 50 labels"),
    (r"/scratchpad/smoke_tuned2?/", "smoke", "S-tuned", "E7 tuned-pair smoke: 3 labels, 2-6 trees"),
    (r"/scratchpad/smoke_e2_arrays/", "smoke", "S-e2", "T2 margin smoke: 20 Instacart labels"),
    (r"/scratchpad/smoke_t5b/", "smoke", "S-t5b", "the T5b 20-label smoke test, disclosed as prior information (DEV:18, row 11; PREREG_v1.md:24; S8:410)"),
    (r"/scratchpad/xgb_smoke2?/", "smoke", "S-xgb", "XGBoost smoke of 2026-09-12 (400,000 rows, 3 labels) that exposed base_score clamping (SXG:225-227)"),
    (r"msc-thesis/_archive/experiments/outputs_uq_real_full_presignfix$", "earlier", "H02", "pre-sign-fix WGBoost / spw run of 2026-05-17, superseded by outputs_uq_real_full_signfix (row H02)"),
    (r"msc-thesis/_archive/experiments/outputs_cal_extra_L24_wg_presignfix$", "oos", "analysis of thesis arrays", "calibrator comparison on the pre-sign-fix WGBoost arrays; no model trained"),
    (r"msc-thesis/_archive/experiments/cikm_v3_xgboost_w_witness/", "smoke", "S-cikm", "CIKM v3 XGBoost regime witness, smoke scale (3,000,000 panel rows), unweighted, archived (RESULTS.md)"),
    (r"msc-thesis/manuscript/figures$", "oos", "thesis binary tasks", "Bank Marketing run_meta (41,188 samples) behind thesis figures"),
]
# unreadable run_meta (empty Drive placeholders): classified by path and siblings
ERROR_RULES = [
    (r"transfer/outputs_matched_pair/weighted_mds(1|5)/run_meta\.json", "copy", "I02", "empty Drive copy of an Instacart W cap arm (siblings in this folder are JSON-equal to I01/I02/I04)"),
    (r"transfer/instacart_outputs_mlp/wr/run_meta\.json", "copy", "M01", "empty Drive copy of the Instacart MLP wr arm (sibling w1 is JSON-equal to M01)"),
]
# ------------------------------------------------------------------ evidence directories without a run_meta
DIR_RULES = [
    (r"C:/dev/msc-thesis/experiments/(.*)$", "listing", None, None),
    (r"/artifacts/results/(canonical|regpop)$", "copy", "CAN", "copy of the canonical / R-POP result files at some commit (worktree of the paper repository)"),
    (r"/scratchpad/[^/]+/(canonical|results)$", "copy", "CAN", "mirror or audit copy of the canonical result files at some commit"),
    (r"/scratchpad/[^/]+/artifacts/results/(canonical|results)$", "copy", "CAN", "mirror or audit copy of the canonical result files"),
    (r"<home>/Documents/Codex/.*/artifacts/results/canonical$", "copy", "CAN", "Codex verification clone of the public repository (2026-09-11)"),
    (r"/data/instacart/results$", "copy", "infra", "copy of the Instacart eda.json (init-score check, dataset EDA) in a worktree or mirror of the paper repository"),
    (r"C:/dev/capsel_run_2026-09-24/table3_2026-09-25/", "copy", "CAN", "worktree copy used for Table 3 mocks"),
    (r"/transfer/eb_results/2026-09-15/V0$", "copy", "V0", "EB report of the V0 verification (recomputed arXiv files); no training"),
    (r"/transfer/eb_results/2026-09-15$", "copy", "I06-I07", "EB report of 2026-09-15 (T2, T5b runs)"),
    (r"/transfer/eb_results/2026-09-16/P4$", "copy", "S07", "EB report of the P4 draws 3-5"),
    (r"/transfer/eb_results/2026-09-16/(G|G1aI|G1aI2)$", "copy", "analysis", "EB report of the gates and of G1a on Instacart (analyses of I01)"),
    (r"/transfer/eb_results/2026-09-19_instacart_w0$", "copy", "I09", "EB report of the Instacart W0 arms"),
    (r"/transfer/eb_results/2026-09-24_capsel_analysis$", "copy", "I08", "EB report of the registered Instacart draw analysis"),
    (r"/transfer/eb_results/inventory_eb$", "copy", "EBL", "the EB mechanical listing itself"),
    (r"/transfer/instacart_processed$", "oos", "infrastructure", "Instacart processed features (input data)"),
    (r"C:/dev/msc-thesis/outputs/aw$", "oos", "infrastructure", "AW job-chain logs of 2026-09-08 (aw_chain_summary.json lists exports, no result)"),
    (r"C:/dev/msc-thesis/_archive/experiments/cikm_v3_xgboost_w_witness/", "smoke", "S-cikm", "CIKM v3 witness smoke outputs (unweighted XGBoost)"),
    (r"/scratchpad/(eb_phase2|smoke_e2_results|smoke_e3|smoke_g1a_sat|smoke_g3a|verifyB_results|smoke_fx/cache|smoke_fx_xgb/cache|synth/arr_(flat|lead)_customer_ids|prov_test)", "smoke", "S-tooling", "smoke or verification outputs of analysis scripts (no training)"),
    (r"C:/dev/corpdocs/|c--dev-corpdocs", "oos", "other projects", "corpdocs (document-processing project)"),
    (r"C:/dev/farm/", "oos", "other projects", "farm (Kaggle competitions)"),
    (r"C:/dev/nsamp-eval-workspace/", "oos", "other projects", "nsamp-eval-workspace (RAG evaluation)"),
    (r"/06_研究/old/code/", "oos", "other projects", "old unrelated code (svi_mssm) data"),
    (r"/06_研究/L3/outputs_l3_eda$", "oos", "thesis binary tasks", "securities L3 EDA"),
    (r"/06_研究/00_msc_Thesis/06_", "oos", "thesis binary tasks", "Bank Marketing recovery record"),
]


def main() -> None:
    sweep = json.loads((EXT / "extended_sweep.json").read_text(encoding="utf-8"))
    aw = json.loads((INV / "inventory_aw_mech/inventory_aw.json").read_text(encoding="utf-8"))
    eb = json.loads((INV / "inventory_eb/inventory_eb.json").read_text(encoding="utf-8"))
    aw_json, aw_cg, eb_cg = {}, {}, {}
    for r in aw["runs"]:
        m = load(ROOT + r["folder"] + "/run_meta.json")
        tgt = (ROOT + r["folder"], cov.classify(r["folder"]))
        aw_json.setdefault(canon(m), tgt)
        aw_cg.setdefault((m.get("config", leaf(r["folder"])), str(m.get("generated_at", ""))[:19]), tgt)
    for r in eb["runs"]:
        eb_cg.setdefault((r.get("config") or leaf(r["folder"]), str(r.get("generated_at", ""))[:19]), ("EB:" + ROOT + r["folder"], cov.classify(r["folder"])))

    # ---- run_meta, one decision per distinct sha1 (the first copy decides; all copies must agree)
    by_sha = OrderedDict()
    for r in sweep["run_meta"]:
        d = norm(r["dir"])
        if "factorial" in d.lower():
            continue
        by_sha.setdefault(r["sha1"], []).append(d)
    decided = {}
    for sha, dirs in by_sha.items():
        verdicts = []
        for d in dirs:
            if d.startswith(ROOT):
                kind, target, reason = cov.classify(d[len(ROOT):])
                verdicts.append(("row" if kind == "row" else "oos", target, "AW listing (section A2 first pass): " + reason, d))
                continue
            m = load(d + "/run_meta.json")
            key = (m.get("config", leaf(d)), str(m.get("generated_at", ""))[:19])
            if canon(m) in aw_json:
                src, (k, t, rs) = aw_json[canon(m)]
                verdicts.append(("copy" if k == "row" else "oos", t, "JSON-equal copy", src))
            elif key in aw_cg:
                src, (k, t, rs) = aw_cg[key]
                verdicts.append(("copy" if k == "row" else "oos", t, "same config and generated_at (field 'dataset' renamed)", src))
            elif key in eb_cg:
                src, (k, t, rs) = eb_cg[key]
                verdicts.append(("copy", t, "same config and generated_at as the EB original", src))
            else:
                for rx, k, t, rs in NONE_RULES:
                    if re.search(rx, d):
                        verdicts.append((k, t, rs, d))
                        break
                else:
                    verdicts.append(("unexplained", "", "", d))
        # canonical copy: the listing original if any, else the first path
        kinds = {v[0] for v in verdicts}
        v = next((x for x in verdicts if x[0] in ("row",)), None) or next((x for x in verdicts if x[0] == "copy"), None) or verdicts[0]
        decided[sha] = {"kind": v[0] if len(kinds) == 1 or v[0] in ("row", "copy") else v[0], "target": v[1], "reason": v[2], "canonical": v[3], "n_copies": len(dirs), "dirs": dirs, "kinds": sorted(kinds)}
    # unreadable run_meta
    errors = []
    for e in sweep["errors"]:
        e = norm(e)
        if "run_meta.json" not in e:
            continue
        for rx, k, t, rs in ERROR_RULES:
            if re.search(rx, e):
                errors.append((k, t, rs, e.split(": Expecting")[0]))
                break
        else:
            errors.append(("unexplained", "", "", e))

    # ---- evidence directories without run_meta
    dirs_nr = []
    for x in sweep["dirs"]:
        if x["run_meta"]:
            continue
        d = norm(x["dir"])
        for rx, k, t, rs in DIR_RULES:
            mm = re.search(rx, d)
            if mm:
                if k == "listing":
                    rel = mm.group(1)
                    parts = rel.split("/")
                    kind = "unexplained"
                    for depth in range(min(3, len(parts)), 0, -1):
                        kk, tt, rr = cov.classify("/".join(parts[:depth]))
                        if kk != "unexplained":
                            kind, t, rs = ("row" if kk == "row" else "oos"), tt, "AW listing: " + rr
                            break
                    dirs_nr.append((kind, t, rs, d))
                else:
                    dirs_nr.append((k, t, rs, d))
                break
        else:
            dirs_nr.append(("unexplained", "", "", d))

    # ---- report
    L = ["# Extended coverage (generated by extended_coverage.py)", ""]
    ck = Counter(v["kind"] for v in decided.values())
    ck_all = Counter()
    for v in decided.values():
        ck_all[v["kind"]] += v["n_copies"]
    ce = Counter(k for k, *_ in errors)
    cd = Counter(k for k, *_ in dirs_nr)
    L += [f"run_meta.json files: {sum(ck_all.values())} readable ({len(decided)} distinct by content) + {len(errors)} unreadable.", ""]
    L += ["| class | distinct run_meta | files incl. copies |", "|---|---|---|"]
    for k in ("row", "copy", "earlier", "smoke", "missing", "oos", "unexplained"):
        L.append(f"| {k} | {ck.get(k, 0)} | {ck_all.get(k, 0)} |")
    L.append(f"| unreadable (classified by path) | {len(errors)} | {len(errors)} |")
    L += ["", f"Evidence directories without a run_meta: {len(dirs_nr)}: " + ", ".join(f"{k} {n}" for k, n in sorted(cd.items())), ""]
    # copies per target row, with canonical copy
    L += ["## Copies and listing rows, by row of A1", "", "| row | distinct run_meta | files | canonical copy (example) |", "|---|---|---|---|"]
    g = defaultdict(list)
    for v in decided.values():
        if v["kind"] in ("row", "copy"):
            g[v["target"]].append(v)
    for t in sorted(g):
        vs = g[t]
        L.append(f"| {t} | {len(vs)} | {sum(x['n_copies'] for x in vs)} | {vs[0]['canonical'].replace(ROOT, 'EXP/')} |")
    L += ["", "## Smoke tests, tooling checks, earlier versions and out of scope (run_meta)", "", "| class | group | distinct | files | configuration names | reason |", "|---|---|---|---|---|---|"]
    g = defaultdict(list)
    for v in decided.values():
        if v["kind"] not in ("row", "copy"):
            g[(v["kind"], v["target"], v["reason"])].append(v)
    for (k, t, rs), vs in sorted(g.items()):
        names = Counter(re.sub(r"_(full|h\d)$", "_{full,h*}", leaf(x["canonical"])) for x in vs)
        nm = ", ".join(sorted(names))[:300]
        L.append(f"| {k} | {t} | {len(vs)} | {sum(x['n_copies'] for x in vs)} | {nm} | {rs} |")
    L += ["", "## Unreadable run_meta (empty files on the Drive)", "", "| class | row | path | reason |", "|---|---|---|---|"]
    for k, t, rs, e in errors:
        L.append(f"| {k} | {t} | {e} | {rs} |")
    L += ["", "## Evidence directories without a run_meta", "", "| class | group | directories | reason | examples |", "|---|---|---|---|---|"]
    g = defaultdict(list)
    for k, t, rs, d in dirs_nr:
        g[(k, t, rs)].append(d)
    for (k, t, rs), ds in sorted(g.items(), key=lambda z: (z[0][0], str(z[0][1]), z[0][2])):
        ex = "; ".join(ds[:2])
        L.append(f"| {k} | {t} | {len(ds)} | {rs} | {ex}{' ...' if len(ds) > 2 else ''} |")
    un = [v for v in decided.values() if v["kind"] == "unexplained"] + [e for e in errors if e[0] == "unexplained"] + [d for d in dirs_nr if d[0] == "unexplained"]
    L += ["", "Unexplained: " + (str(len(un)) if un else "none"), ""]
    (INV / "extended_coverage.md").write_text("\n".join(L), encoding="utf-8")
    mixed = [v for v in decided.values() if len(v["kinds"]) > 1]
    print("run_meta distinct:", dict(ck), "files:", dict(ck_all), "unreadable:", dict(ce))
    print("dirs without run_meta:", dict(cd))
    print("distinct contents whose copies got different classes:", len(mixed), [m["kinds"] for m in mixed[:5]])
    print("unexplained:", len(un))


if __name__ == "__main__":
    main()
