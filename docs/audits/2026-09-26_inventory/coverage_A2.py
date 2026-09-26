"""Coverage check for RECONCILED.md section A2 (2026-09-26).

Crosses every folder (depth <= 3) and every run_meta.json of the two mechanical listings against the row ids of
RECONCILED.md section A (A1 table). Reads only the two listing JSONs in this folder; opens no experiment folder, no
array, nothing sealed. Writes coverage_A2.md (the tables pasted into section A2) and prints the counts.

usage: python coverage_A2.py
"""
import json
import re
from collections import OrderedDict, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
LISTINGS = {"AW (workstation B)": HERE / "inventory_aw_mech/inventory_aw.json", "EB (workstation A)": HERE / "inventory_eb/inventory_eb.json"}

SPP = r"santander_product_proxy/"
IP = r"instacart_product/"
# (regex, kind, target, reason). kind: "row" = maps to a row of table A1; "oos" = out of scope (family = target).
# First match wins, so specific rules come before general ones.
RULES = [
    # ---------- Santander LightGBM, ECIR era ----------
    (SPP + r"outputs_matched_pair$", "row", "S01-S08", "container of rows S01-S08"),
    (SPP + r"outputs_matched_pair/(weighted|unweighted)$", "row", "S01", "released uncapped pair"),
    (SPP + r"outputs_matched_pair/weighted_mds(0\.3|0\.7|1|2|5)$", "row", "S02", "W at the five caps"),
    (SPP + r"outputs_matched_pair/unweighted_mds(0\.3|0\.7|1|2|5)$", "row", "S03", "same-cap twins"),
    (SPP + r"outputs_matched_pair/weighted_(sqrt|10r)$", "row", "S04", "dose arms sqrt(r), 10r"),
    (SPP + r"outputs_matched_pair/weighted_common$", "row", "S05", "common weight (T5)"),
    (SPP + r"outputs_matched_pair_verifyB(/weighted_common)?$", "row", "S05", "second computation of S05"),
    (SPP + r"outputs_matched_pair/(un)?weighted_sub[012]$", "row", "S06", "uncapped 90% draws 0-2"),
    (SPP + r"outputs_matched_pair/(un)?weighted_sub[345]$", "row", "S07", "uncapped 90% draws 3-5 (P4)"),
    (SPP + r"outputs_matched_pair_margin(/(un)?weighted)?$", "row", "S08", "margin retrain (E6)"),
    (SPP + r"outputs_capsel_draws(_run2)?$", "row", "S09-S12,S17", "container (and its second computation) of rows S09-S12, S17"),
    (SPP + r"outputs_capsel_draws(_run2)?/(un)?weighted_mds2(_sub[0-4])?$", "row", "S09", "PREREG_v2 Exp. A draws at c=2 and the full-data reference (run2 = second computation)"),
    (SPP + r"outputs_capsel_draws(_run2)?/(un)?weighted_mds(0\.3|0\.7|1|5)_sub[0-4]$", "row", "S10", "PREREG_v2 Exp. B / own-cap arms (run2 = second computation)"),
    (SPP + r"outputs_capsel_draws(_run2)?/(weighted_bfa0|weighted_bfa0_mds2|weighted|unweighted)$", "row", "S11", "full-data W0 uncapped / c=2 and the retrained full-data W, N (run2 = second computation)"),
    (SPP + r"outputs_capsel_draws(_run2)?/weighted_bfa0_mds2_sub[0-4]$", "row", "S12", "registered W0 draws at c=2 (run2 = second computation)"),
    (SPP + r"outputs_capsel_draws(_run2)?/weighted_sqrt$", "row", "S17", "sqrt(r) uncapped retrain, C34 (run2 = second computation)"),
    (SPP + r"outputs_capsel_extra(_run2)?$", "row", "S13-S16", "container (and its second computation) of rows S13-S16"),
    (SPP + r"outputs_capsel_extra/(un)?weighted_bfa0_mds[125]$", "row", "S13", "same-start 2x2 arms at c=1, 2, 5"),
    (SPP + r"outputs_capsel_extra_run2/unweighted_bfa0_mds2$", "row", "S13", "second computation of the N0 c=2 arm"),
    (SPP + r"outputs_capsel_extra(_run2)?/unweighted_bfa0$", "row", "S14", "N0 uncapped, never scored (run2 = second computation)"),
    (SPP + r"outputs_capsel_extra(_run2)?/unweighted_bfa0_mds2_sub[0-4]$", "row", "S15", "N0 c=2 draws, never scored (run2 = second computation)"),
    (SPP + r"outputs_capsel_extra/weighted_sqrt(_bfa0)?_mds2$", "row", "S16", "sqrt(r) at c=2, default start and margin 0"),
    (SPP + r"outputs_rounds_t(300|600)(/(un)?weighted_mds2)?$", "row", "S18", "round budget T=300/600 at c=2"),
    (SPP + r"outputs_capsel_draws_A(/(un)?weighted_mds2_sub0)?$", "row", "S19", "machine-sensitivity pair on workstation A, never scored"),
    (SPP + r"outputs_lgbm_baseline$", "row", "S20", "earlier unweighted 100-tree baseline (Nh of the ladder)"),
    # ---------- Santander XGBoost ----------
    (SPP + r"outputs_matched_pair_xgb(/(un)?weighted(_mds(0\.3|0\.7|1|2|5))?)?$", "row", "X01", "XGBoost pair and cap sweep"),
    (SPP + r"outputs_matched_pair_xgb_clamped(/.*)?$", "row", "X02", "superseded clamped-base_score run, never scored"),
    (SPP + r"outputs_matched_pair_xgb_default(/(un)?weighted)?$", "row", "X03", "XGBoost library defaults"),
    (SPP + r"outputs_capsel_draws_xgb(_run2)?$", "row", "X04-X05", "container (and its second computation) of rows X04, X05"),
    (SPP + r"outputs_capsel_draws_xgb(_run2)?/(un)?weighted_mds2(_sub[0-4])?$", "row", "X04", "PREREG_v2 XGBoost draws and full-data twin (run2 = second computation)"),
    (SPP + r"outputs_capsel_draws_xgb(_run2)?/weighted_bfa0(_mds2)?$", "row", "X05", "XGBoost W0 uncapped / c=2 (run2 = second computation)"),
    (SPP + r"outputs_capsel_extra_xgb$", "row", "X06-X07", "container of rows X06, X07"),
    (SPP + r"outputs_capsel_extra_xgb/unweighted_bfa0_mds2$", "row", "X06", "XGBoost 'N0' at c=2 (starts at logit(pi): the twin's start)"),
    (SPP + r"outputs_capsel_extra_xgb/unweighted_bfa0$", "row", "X07", "XGBoost 'N0' uncapped, never scored"),
    # ---------- Santander MLP ----------
    (SPP + r"outputs_mlp(/w1|/wr)?$", "row", "M01", "shared-trunk MLP pair"),
    (SPP + r"outputs_mlp_prior_lr0\.001(/w1p|/wrp)?$", "row", "M02", "MLP prior-initialized (T1)"),
    (SPP + r"outputs_mlp_seed43(/w1)?$", "row", "M03", "aborted local seed-43 run (empty); seeds ran on the pod"),
    # ---------- Instacart ----------
    (IP + r"outputs_matched_pair$", "row", "I01-I07", "container of rows I01-I07"),
    (IP + r"outputs_matched_pair/(weighted|unweighted)$", "row", "I01", "released uncapped pair"),
    (IP + r"outputs_matched_pair/weighted_mds(0\.3|0\.7|1|2|5)$", "row", "I02", "W at the five caps"),
    (IP + r"outputs_matched_pair/unweighted_mds(0\.3|1|5)$", "row", "I03", "capped twins (E4)"),
    (IP + r"outputs_matched_pair/(un)?weighted_sub[012]$", "row", "I04", "uncapped 90% draws 0-2"),
    (IP + r"outputs_matched_pair/(un)?weighted_t(200|400|600)$", "row", "I05", "600-tree pair, checkpoints 200/400/600 (E7)"),
    (IP + r"outputs_matched_pair/weighted_common$", "row", "I06", "common weight (T5b)"),
    (IP + r"outputs_matched_pair_margin(/(un)?weighted)?$", "row", "I07", "margin retrain (T2)"),
    (IP + r"outputs_capsel_draws$", "row", "I08-I09", "container of rows I08, I09"),
    (IP + r"outputs_capsel_draws/(un)?weighted_mds5_sub[0-4]$", "row", "I08", "PREREG_v2 Instacart draws at c=5"),
    (IP + r"outputs_capsel_draws/weighted_bfa0(_mds5)?$", "row", "I09", "Instacart W0 uncapped / c=5 (dated, descriptive)"),
    (IP + r"outputs_mlp(/w1|/wr)?$", "row", "M01", "shared-trunk MLP pair (Instacart side)"),
    (IP + r"outputs_mlp_prior_lr0\.0*1(_verifyB)?(/w1p|/wrp)?$", "row", "M02", "MLP prior-initialized, lr 1e-3 (verifyB = second computation)"),
    (IP + r"outputs_mlp_prior_lr0\.0003(_verifyB)?(/w1p|/wrp)?$", "row", "M02", "MLP prior-initialized, lr 3e-4 (validation only; verifyB = second computation)"),
    # ---------- thesis class-weight arms ----------
    (SPP + r"outputs_(real_full|real_2M|real_2M_v2|enhanced|smoke_calib)(/figures)?$", "row", "H01", "thesis OvR LightGBM: unweighted / class_weight='balanced' / scale_pos_weight, 100 trees"),
    (SPP + r"outputs_(combined|real_combined|real_full_combined)$", "row", "H01", "tables combining the H01 variants (no training)"),
    (SPP + r"outputs_uq(_enhanced|_real_2M|_real_2M_h_pilot|_real_full_signfix|_regen)?(/figures|/dirichlet_decision)?$", "row", "H02", "thesis WGBoost + per-label spw LightGBM (60 trees); uq_regen feeds S_orig and W_wgboost of the ladder"),
    (SPP + r"outputs_cc(_enhanced|_real_2M)?(/figures)?$", "row", "H03", "thesis classifier chains with per-label spw"),
    (r"pooled_iso_reproduction(/figures|/outputs_scene|/outputs_synthetic|/outputs_synthetic_extreme)?$", "row", "H05", "thesis pooled-isotonic reproduction: per-label spw LightGBM (200 trees) on MULAN scene and synthetic data"),
    (r"instacart_aisle(/outputs_cal_extra(_nobal)?)?$", "row", "H04", "thesis Instacart aisles: LightGBM with and without spw (frozen 2026-09-07)"),
    # ---------- out of scope: analyses of mapped arrays, no training ----------
    (SPP + r"outputs_(cal_extra|cal_extra_br|cal_extra_extended|cal_extra_L24_lgbm|cal_extra_L24_lgbm_spw|cal_extra_L24_wg_signfix|cal_extra_lgbm|cal_compare_full|cal_map7_analysis)(/figures)?$", "oos", "analysis of thesis arrays (H01/H02)", "calibrator comparisons on existing thesis arrays; no model trained"),
    (SPP + r"outputs_regen(/N|/S|/W)?$", "oos", "analysis of thesis arrays (H01/H02)", "calibrator comparison per regenerated arm (N, S, W); no model trained"),
    (SPP + r"outputs_(bootstrap_ci|prev_var_sweep|prev_var_sweep_smoke)$", "oos", "analysis of thesis arrays (H01/H02)", "bootstrap / prevalence-dispersion re-analysis; no model trained"),
    (SPP + r"outputs_report(/figures)?$", "oos", "analysis of thesis arrays (H01/H02)", "thesis report figures"),
    (r"slate_max_bias(/results)?$", "oos", "analysis of thesis arrays (H01/H02)", "top-K selection-bias analysis of the S and N arrays; no model trained"),
    # ---------- out of scope: thesis studies without a class-weight arm ----------
    (SPP + r"outputs_(eda_2M|eda_full)(/figures)?$", "oos", "thesis EDA / data", "exploratory data analysis, no model"),
    (SPP + r"outputs_(shrinkage_l2|shrinkage_pilot)$", "oos", "thesis UQ / WGBoost studies", "L2 shrinkage study of WGBoost, not a class-weight arm"),
    (r"(shrinkage_audit|wgboost_audit)(/figures)?$", "oos", "thesis UQ / WGBoost studies", "WGBoost sign-bug and shrinkage audits, not a class-weight arm"),
    (r"uncertainty_gate_refinement(/slides)?$", "oos", "thesis UQ / WGBoost studies", "uncertainty-gate policies, not a class-weight arm"),
    (r"bank_marketing_ab_experiment(/.*)?$", "oos", "thesis binary tasks", "UCI Bank Marketing (binary), not one-vs-rest top-K"),
    (r"bank_marketing_tabular_baseline$", "oos", "thesis binary tasks", "UCI Bank Marketing tabular baselines (binary)"),
    (r"open_data_sales_allocation(/.*)?$", "oos", "thesis binary tasks", "contact-budget allocation on Bank Marketing (binary)"),
    (r"hm_personalized_proxy$", "oos", "thesis binary tasks", "H&M customer-article pair proxy (binary)"),
    (r"securities_real(/.*)?$", "oos", "thesis binary tasks", "securities L3 design / EDA; no class-weight arm"),
    (r"action_change$", "oos", "thesis figures and summaries", "action-change tables of the thesis"),
    (r"retail_proxy_charts$", "oos", "thesis figures and summaries", "plotting script only"),
    (r"instacart_calibration(/outputs_cal_extra)?$", "oos", "thesis calibration witnesses (no class-weight arm trained)", "unweighted department-level LightGBM (run_meta is_unbalance False) and its calibrator comparison"),
    (r"instacart_w_witness(/outputs)?$", "oos", "thesis calibration witnesses (no class-weight arm trained)", "witness analysis of the H04 aisle spw predictions (no model trained); frozen and deprecated"),
    (r"w_regime_generality(/outputs)?$", "oos", "thesis calibration witnesses (no class-weight arm trained)", "regime-generality analysis (synthetic, MLP witness, MEKA); reuses calibrator outputs, trains no class-weight arm"),
    (r"mulan_fallback_check$", "oos", "thesis calibration witnesses (no class-weight arm trained)", "per-label vs pooled isotonic on MULAN medical"),
    (r"synthetic_regime_sweep(/.*)?$", "oos", "thesis calibration witnesses (no class-weight arm trained)", "synthetic score-distortion sweep (W/N/S regimes); no trained class-weight arm"),
    # ---------- out of scope: infrastructure ----------
    (r"\.$", "oos", "infrastructure", "experiments root"),
    (r"(.*/)?__pycache__$", "oos", "infrastructure", "Python bytecode cache"),
    (r"(santander_product_proxy|instacart_product)$", "oos", "infrastructure", "project folder (scripts); its outputs are mapped"),
    (r"(santander_product_proxy|instacart_product)/data(/raw|/processed)?$", "oos", "infrastructure", "input data (Kaggle CSV, processed features)"),
    (SPP + r"outputs_matched_pair/features_cache$", "oos", "infrastructure", "preprocessed feature matrices (input of every Santander arm; no model)"),
    (SPP + r"customer_ids$", "oos", "infrastructure", "customer ids of the test rows (input of T3 and the cluster bootstraps)"),
    (SPP + r"capsel_logs$", "oos", "infrastructure", "training logs of rows S09-S18, X04-X07"),
    (r"logs_ecir27$", "oos", "infrastructure", "training logs of the T1/G3a runs"),
    (IP + r"results$", "oos", "infrastructure", "eda.json (init-score check, dataset EDA)"),
    (r"(securities_real|synthetic_regime_sweep)/configs$", "oos", "infrastructure", "configuration files"),
    (r"arxiv_v[23]_rederive(/.*)?$", "oos", "infrastructure", "arXiv v2/v3 re-derivation snapshot (code and results duplicating the canonical files)"),
]


def classify(folder: str):
    for rx, kind, target, reason in RULES:
        if re.fullmatch(rx, folder):
            return kind, target, reason
    return "unexplained", "", ""


def main() -> None:
    out = ["# A2 coverage (generated by coverage_A2.py)", ""]
    totals = {}
    for name, path in LISTINGS.items():
        d = json.loads(path.read_text(encoding="utf-8"))
        runs = {r["folder"] for r in d["runs"]}
        rows, oos, unexp = defaultdict(list), defaultdict(list), []
        n_map = n_oos = 0
        rm_map = rm_oos = rm_unexp = 0
        for f in d["folders"]:
            kind, target, reason = classify(f["folder"])
            has_rm = f["folder"] in runs
            if kind == "row":
                n_map += 1
                rm_map += has_rm
                rows[target].append((f["folder"], has_rm))
            elif kind == "oos":
                n_oos += 1
                rm_oos += has_rm
                oos[target].append((f["folder"], has_rm, reason))
            else:
                unexp.append(f["folder"])
                rm_unexp += has_rm
        totals[name] = (len(d["folders"]), n_map, n_oos, len(unexp), len(runs), rm_map, rm_oos, rm_unexp)
        out += [f"## {name}: {len(d['folders'])} folders, {len(runs)} run_meta.json", "",
                f"- folders mapped to a row: {n_map}; out of scope: {n_oos}; unexplained: {len(unexp)}",
                f"- run_meta mapped to a row: {rm_map}; out of scope: {rm_oos}; unexplained: {rm_unexp}", ""]
        out += ["| row | folders (run_meta) | examples |", "|---|---|---|"]
        for target in sorted(rows):
            fl = rows[target]
            ex = "; ".join(sorted(x[0] for x in fl)[:3])
            out.append(f"| {target} | {len(fl)} ({sum(x[1] for x in fl)}) | {ex}{' ...' if len(fl) > 3 else ''} |")
        out += ["", "| out-of-scope family | folders (run_meta) | folders and reason |", "|---|---|---|"]
        for fam in sorted(oos):
            fl = oos[fam]
            byreason = OrderedDict()
            for folder, _rm, reason in fl:
                byreason.setdefault(reason, []).append(folder)
            txt = " / ".join(f"{', '.join(sorted(v))}: {k}" for k, v in byreason.items())
            out.append(f"| {fam} | {len(fl)} ({sum(x[1] for x in fl)}) | {txt} |")
        out += ["", "Unexplained: " + (", ".join(unexp) if unexp else "none"), ""]
    (HERE / "coverage_A2.md").write_text("\n".join(out), encoding="utf-8")
    for name, t in totals.items():
        print(f"{name}: folders {t[0]} = mapped {t[1]} + out of scope {t[2]} + unexplained {t[3]}; run_meta {t[4]} = mapped {t[5]} + out of scope {t[6]} + unexplained {t[7]}")


if __name__ == "__main__":
    main()
