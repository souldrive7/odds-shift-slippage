# Axis search (Cowork, 2026-09-15 JST) — leads, refutations, pre-registration draft. Not instructions; recompute before use.

## Verdicts
| lead | verdict | defensible wording |
|---|---|---|
| C2 label-free prevalence-matching correction + saturation routing | NOT main axis | "On saturated weighted boosters a label-free intercept shift to training prevalence returns 72–91% of the loss (inversion 5–33%), 0.03–0.07 below per-label isotonic; fails on MLP (24%)." Transductive on test covariates in tabular ladders; contradicts main.tex l.110 / supp l.311 if worded as "identifiable". Routing rules lose to always-pm (tabular) / always-inv (MULAN). |
| C1 per-label negative downsampling + He 2014 recalibration | SUPPORT (pre-register) | Population: DS+recal == weight+analytic inversion (returns marginal). Prediction: no saturation, near LGBM-0 ("same population shift, opposite finite fate"). Fills the untrained common-weight arm. |
| (a) inversion works for convex, not boosters (MULAN) | NARROWED | "Known-w inversion recovers most of the loss wherever the weighted model does not saturate (median 0.72, 70 cells, any learner); fails where scores saturate (median 0.003, 6 cells, mostly default LightGBM)." Learner-level gap not significant (logreg−lgbm_default CI [−0.33, 0.86]). |
| (b) weight never beats same-cap twin | NARROWED | "No cap-matched unweighted twin was beaten beyond row-bootstrap noise after the same calibration (9/11 ahead, 2 ties at c=5)." Raw 11/11 is uninformative. MULAN: weight improved best rung by >0.005 in 11/55 cells, max +0.066. "11/55, 0/11 lgbm_strong" not reproducible. Row bootstrap only (models fixed). |
| (c) tie rule > learner spread | REFUTED for body | Label-free tie rules move MAP@7 ≤0.009 (< learner spread). Model-assisted orders recover 0.03–0.07 = order lost to float saturation. Instacart reversal only under model-assisted rule. Margins DO resolve ties. Prior art: McSherry&Najork 2008, Cabanac 2010, Lin&Yang SIGIR 2019, arXiv 2508.03306. Supp sentence only. |
| (d) dead-label occupancy law, loss ~ min(m,K)/K, weighted only | NARROWED | Law is elementary; fits (hypergeometric) with evaluation prevalence within 5%, but train prevalence underestimates 2× under Santander prior shift. R² driven by extremes. "Weighted only" false (WGB unweighted 48–70%; Instacart N 23%); condition is dead raw score > calibrated range (Remark 2). Supp sentence. |
| (e) unweighted Instacart MLP | fit failure (see README.md) | pending T1 |

## Recommended framing (corrected after refutation)
Headline: odds-shift slippage = gap between the promised shift ln w_j and the shift a finite learner realizes, measured against a same-cap unweighted twin (T4).
Supporting: (1) inversion exact only where realized and unsaturated — replicated across 5 learners on MULAN (wording (a)); (2) matched-regularization control under the same repair (wording (b)); (3) repair limits: per-label isotonic + prior fallback; dead-label condition (Remark 2). C1 as pre-registered contrast.
Does it clearly exceed current claims? Moderate, not clear. Mostly re-organisation + cross-learner replication + T4 + C1. Decisive evidence = T4 and C1 outcomes.

## C1 pre-registration draft (fix before any result)
Arms (Santander LightGBM 60 trees lr 0.05 31 leaves, 3 sampling seeds): LGBM-0; DS-r (keep negatives at 1/r_j); DS-sqrt r; DS-median (common rate); each recalibrated with realized rate ŵ_j: p=q/(q+(1−q)/ŵ_j).
H_safe: DS-r+recal MAP@7 within 0.02 of LGBM-0 and ≤0.1% cells at 1.0. H_slip: gap >0.02 or saturation >0.1%.
Primary: MAP@7(DS-r+recal) − LGBM-0. Secondary: raw MAP@7, saturation, within-label AUC, realized shift vs ln r_j, per-label iso (prior).
Inference: paired row bootstrap B=2000, 95% CI pooled over seeds, Holm over 3 DS arms. CI within ±0.02 & sat ≤0.1% → H_safe; CI below −0.02 → H_slip; else inconclusive.
Sensitivity: negative floor F ∈ {1k, 10k}; if result depends on F, not headlined.
Secondary: MULAN all datasets, lgbm_default/strong, xgb, logreg; count cells.
Fixed: r_j from train counts; seeds; split, K=7, MAP def, tie rule (stable argsort by column); margins 0.02 / 0.1%; F grid; prior fallback; MULAN cell list; analysis script commit hash; no per-arm tuning.
