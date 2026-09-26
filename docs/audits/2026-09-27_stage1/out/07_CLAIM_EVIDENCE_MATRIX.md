# 07 Claim-evidence matrix

Stage 1 deliverable (Fable 5.1, integrator), 2026-09-26. Internal, not for sharing: contains local paths. Nothing in this file was derived from a sealed result.

**Source:** W1-06 Claim-Evidence Auditor (`agents/w1_06_claim_evidence/CLAIMS.md`; machine-readable `07_CLAIM_EVIDENCE_MATRIX.json` = `claims.json`, 86 rows: Matrix A 71 draft-13 claims, Matrix B 15 rows for the redesign's central claim). Evidence tiers T1-T4 as in packs/COMMON_RULES section 5.

**Integrator digest**
- Matrix A verdicts: 43 keep, 22 limit (limited wording given), 6 defer (registered templates), 0 remove.
- The start story outruns its own controls (every uncapped W0 lead is against the twin at its worst cap; W0 cap-invariant; W = W0 at c = 5; Santander N0 flips with the protocol). main.tex:82 is unregistered and should be rewritten; the registered start sentence (C46 (4)) can only be moved or accompanied.
- Slippage changes sign between the metric-level (draft 13) and score-level (redesign) definitions; the uncapped score-level measure is float32-censored.
- Scored evidence unused: calibration interaction; raw twin beats calibrated W in 30 of 30 cells; per-draw slippage at c = 2; G1a stacker; T = 300/600 rare gap; test-split start control (W0 ahead 4 of 5).
- Undelivered/misstated registration items: C55 cited as filed; C46 (6) AUC diagnostic not implemented; C54 (2) Conclusion slot missing; S8:372 and main.tex:253 mislabel registered secondaries; PREREG_v4/v6 0(iv) inexact.
- Matrix B: parts (1)(2)(4)(7) supported now at T2/T3 (+ R-POP T1); parts (3)(5)(6) need the sealed factorial; closable without training only by printing stored values or author-approved unregistered analyses of stored arrays.
- Top 5 gaps and the biggest concern (the registered start sentence prints under S-A/S-C and cannot be reworded after unsealing) are carried to 16_RISK_REGISTER and 17_DECISION_REQUESTS.

---

## Full report (verbatim, w1_06_claim_evidence/CLAIMS.md)

# CLAIMS: claim-evidence matrix of draft 13 and of the redesign's central claim (Stage 1, agent W1-06)

Agent W1-06 "Claim-Evidence Auditor". Written 2026-09-26. Feeds `07_CLAIM_EVIDENCE_MATRIX.md`; machine-readable rows in
`claims.json` (field `matrix` = "A" for draft 13, "B" for the redesign target).

**Header: no sealed content was exposed while this report was prepared. No incident file was written.**
Facts about the four opened PREREG_v4 benchmarks come only from draft-13 text (main.tex:229, supplement_extra.tex:485).
The only result files opened are PREREG_v2's (`capsel_run_2026-09-24/run1_*.json`) and the canonical pre-factorial JSONs
in `odds-shift-slippage/artifacts/results/canonical/` (all CONTENT_ALLOWED, BOUNDARY.md A3, A8). Nothing was computed from
a prediction array; a few numbers are read-offs or differences of stored values, marked where used.

Draft 13 = `C:/dev/oss-d13/publications/ecir/main.tex` at 627d2d7 (branch d13). Line numbers below are main.tex lines
unless another file is named. Supp. S8 = `supplement_extra.tex`. "Macro" = a value in
`C:/dev/oss-d13/publications/shared/figures/numbers.tex` (line given). The W0-04 anchor file
(`agents/w0_04_prereg/ANCHORS.md`) does not exist, so registrations are cited as file:line.

## 0. Summary (one screen)

1. **Draft 13 makes 71 checkable claims** in the abstract, the Introduction's framing and last paragraphs, the
   Contributions, section openings and results paragraphs, Related Work positioning, Limitations and Conclusion
   (Matrix A). 43 can stay as written (some with a presentation note), 22 need limited wording (given verbatim in
   each row), and 6 rows are registered templates whose text the sealed factorial decides (defer). None needs removal.
2. **The start-rule story outruns its own controls.** Every uncapped weighted-prior (W0) lead in the body is measured
   against the twin at its worst cap. Calibrated W0 is cap-invariant (0.8236-0.8244 on Santander; 0.2818/0.2816 on
   Instacart). The twin gains 0.009 (Santander) and 0.041 (Instacart) from a cap. At c = 1, 2 and 5 the Santander pair
   stays within the margin. The only same-start evidence outside the sealed Instacart N0 depends on the protocol. N0
   against W0 is within the margin under the deployment protocol, but W0 leads beyond it under the test-split protocol
   at c = 2 and 5. The registered sentence "Whether a class weight pays therefore depends on where the booster starts."
   (C46 (4)) can only be moved or accompanied. The unregistered sentence at main.tex:82 can and should be rewritten.
3. **The central term changes sign between the draft and the redesign.** Draft 13 defines slippage at metric level
   (Definition 1). On every capped Santander run that value is negative (-0.217 to -0.026), while at score level the
   same runs realize only 19-75% of ln w_j, which is positive slippage in the redesign's sense. Uncapped, the
   score-level measure is censored by float32 saturation.
4. **Stored, already-scored evidence is missing from the body.** Some of it would strengthen the paper:
   - two registered PREREG_v2 secondaries (calibration interaction +0.0145 to +0.0366; the raw twin beats the
     calibrated weighted arm in all 30 draw x protocol cells, verified here);
   - per-draw slippage at the selected caps (-0.152 to -0.148 at Santander c = 2 in every draw);
   - the registered G1a stacker result.

   Other stored evidence would honestly weaken body claims:
   - the rare-label gap left after T = 300/600 (0.040/0.027);
   - the test-split direction of the start control (W0 ahead in four of five draws);
   - the cap asymmetry above.
5. **Four registered items are not delivered** and would be visible to a checking reviewer:
   - C55 is cited as filed (main.tex:219, 271; S8:485, 494) but exists only as a draft;
   - C46 (6)'s within-label AUC diagnostic has no code on any branch;
   - C54 (2)'s Conclusion slot for the moved 6(d) sentence is missing;
   - S8:372 labels registered direction-only secondaries "Not registered".
6. **The redesign's central claim (Matrix B)** is supported now for its result-independent parts (1), (2), (4) and
   (7): existence and measurability of slippage, the feasibility bound, and partial remedies. That support is T2/T3,
   with one T1 check (R-POP). Parts (3), (5) and (6) (boundary conditions, ranking consequences, the per-configuration
   verdict) need the sealed factorial to become T1. Without training, their gaps close only by printing stored values
   or by new unregistered analyses of stored arrays, which need the author's approval.


## 1. Matrix A: claims of draft 13

Columns of the summary table: claim ID; sentence-guide unit (units_1-4.json); location; novelty type; evidence tier; registration status; dependence on sealed results; verdict. The full row (verbatim claim, support with macro or result file, stated scope, weakening evidence, limited wording) follows the table and is in `claims.json`.

| ID | unit | location | novelty | tier | registration | depends on | verdict |
|---|---|---|---|---|---|---|---|
| CA-01 | U02 s1 | main.tex:71 | known restated | n/a (literature) | unregistered | independent | **keep** |
| CA-02 | U02 s2 | main.tex:71 | new bound + new empirical finding | T1 (R-POP, Santander c=2 only) + T3 (saturation, single full-data runs) + theorem | unregistered text (R-POP result registered, PREREG_v3_rpop.md:96-119) | independent | **limit** |
| CA-03 | U02 s3 | main.tex:71 | new measurement (implementation fact) | T3 (deterministic code check) | unregistered | independent | **keep** |
| CA-04 | U02 s4 | main.tex:71 | procedural (design) | T1 (registered design) | registered design; sentence unregistered | independent (design); results sealed | **keep** |
| CA-05 | U02 s5-s6 | main.tex:71 | new empirical finding (pending) | T1 (sealed) | registered sentence (C50 (a) = C46 (4) budget + start sentences; PREREG_v6 6(c); C54 (1)) | sealed | **defer** |
| CA-06 | U02 (override slot) | main.tex:71 | new empirical finding (pending) | T1 (sealed) | registered sentence (C50 (b); PREREG_v4 section 6 override; C45 form) | sealed | **defer** |
| CA-07 | U02 s7; U39 s3; U47 s4 | main.tex:71, 251, 276 | new empirical finding (pending) | T1 (sealed) | registered sentence (C49 (1), C50 gloss, C51 (4), C53) | sealed | **defer** |
| CA-08 | U02 s8 | main.tex:71 | new empirical finding (pending) | T1 (sealed) | registered sentence (PREREG_v6 6(d); C54 (2); C50 (d)) | sealed | **defer** |
| CA-09 | U06 s3 | main.tex:82 | new bound (interpretation of Theorem 1(b)) | theorem + T3 | unregistered | independent | **limit** |
| CA-10 | U06 s4 | main.tex:82 | new concept (procedural) | T1/T2 (W vs W0 at c=2) + T3 | unregistered | independent | **keep** |
| CA-11 | U06 s5 | main.tex:82 | positioning (novelty claim) | n/a (literature) | unregistered | independent | **keep** |
| CA-12 | U07 s1 | main.tex:84 | procedural | n/a | unregistered | independent | **keep** |
| CA-13 | U07 s2 | main.tex:84 | new concept (metric-level) | n/a (definition) | unregistered | independent | **limit** |
| CA-14 | U07 s3 | main.tex:84 | new empirical finding | T3 (single runs; per-draw values descriptive) + T1 (R-POP) | unregistered | independent | **keep** |
| CA-15 | U07 s4 | main.tex:84 | new empirical finding | T3 (the Santander full-data W0 contrasts are registered secondaries, PREREG_v2_capsel.md:48-49, single runs) | unregistered | independent | **keep** |
| CA-16 | U07 s5 | main.tex:84 | procedural | T1 (design; answer sealed) | registered design | independent | **keep** |
| CA-17 | U07 s6-s8; U47 s5-s6 | main.tex:84, 276 | new empirical finding (pending) | T1 (sealed) | registered sentences (C46 (4); C47 (5); C51 (2); PREREG_v6 6(c); C54 (1), (3)) | sealed | **defer** |
| CA-18 | U08 | main.tex:88 | new concept | n/a (definition) | unregistered | independent | **limit** |
| CA-19 | U09 | main.tex:89 | new bound (elementary) | theorem + T1 (R-POP) | unregistered | independent | **keep** |
| CA-20 | U10 (Contributions) | main.tex:90 | procedural (design) | T1 (design) | registered design | independent (decision sealed) | **limit** |
| CA-21 | U11 | main.tex:98-101 | known restated | n/a (known result) | unregistered | independent | **keep** |
| CA-22 | U12 | main.tex:105-110 | new concept (accounting identity) | n/a (definition) | unregistered | independent | **limit** |
| CA-23 | U13 s1 | main.tex:112 | new concept (framing) | n/a | unregistered | independent | **keep** |
| CA-24 | U15 s4 | main.tex:116 | new measurement (implementation fact) | T3 | unregistered | independent | **keep** |
| CA-25 | U16 heading | main.tex:118 | new empirical finding | T3 | unregistered | independent | **limit** |
| CA-26 | U17 s1 | main.tex:124 | new empirical finding | T3 (+ registered descriptive P4 share) | unregistered | independent | **keep** |
| CA-27 | U16 s1 | main.tex:128 | new empirical finding | T3 | unregistered | independent | **keep** |
| CA-28 | U16 s2 | main.tex:128 | new measurement | T3 (single run) + T2 (P4, registered descriptive; written after three of six draws were seen, main.tex:271) | P4 registered (PREREG_v1.md:120-125) | independent | **limit** |
| CA-29 | U16 s6-s7 | main.tex:128 | new measurement | T3 + T2 (T5 registered check) | T5 registered (docs/ecir_plan.md, 189925a) | independent | **keep** |
| CA-30 | U18 s1-s3 | main.tex:130 | new empirical finding (metric level) | T3 | unregistered | independent | **limit** |
| CA-31 | U18 s4 | main.tex:130 | new empirical finding + bound | theorem + T3 | unregistered | independent | **limit** |
| CA-32 | U18 s5 | main.tex:130 | new measurement | T3 | unregistered | independent | **keep** |
| CA-33 | U18 s6 | main.tex:130 | new measurement | T3 | unregistered (T1 check governs the Instacart MLP) | independent | **keep** |
| CA-34 | U20 s4 | main.tex:133 | procedural (definition) | n/a | unregistered | independent | **keep** |
| CA-35 | U19 s1-s2 | main.tex:155 | new measurement | T3 (code test) | unregistered | independent | **keep** |
| CA-36 | U19 s3 | main.tex:155 | new empirical finding | T2 (registered full-data secondary contrast, PREREG_v2_capsel.md:48-49; one run, descriptive) + T3 | registered secondary contrast (descriptive) | independent | **limit** |
| CA-37 | U19 s4 | main.tex:155 | new measurement | T2 (registered full-data secondary, one run) | registered secondary contrast | independent | **keep** |
| CA-38 | U19 s5 | main.tex:155 | new empirical finding | T3 (dated, unregistered) | unregistered (dated) | independent | **limit** |
| CA-39 | U19 s6 | main.tex:155 | new empirical finding | T3 (deviation C37 (b)) | unregistered | independent | **limit** |
| CA-40 | U19 s7 | main.tex:155 | procedural | n/a | - | independent | **limit** |
| CA-41 | U21-U22 | main.tex:160-167 | new bound (elementary) | theorem | unregistered | independent | **keep** |
| CA-42 | U24 s1 | main.tex:173 | new empirical finding | T3 | unregistered | independent | **keep** |
| CA-43 | U23 s3 | main.tex:183 | new measurement | theorem + T3 | unregistered | independent | **keep** |
| CA-44 | U23 s4 | main.tex:183 | new measurement (theorem consequence) | theorem | unregistered | independent | **keep** |
| CA-45 | U23 s8 | main.tex:183 | new empirical finding | T3 (counts after the results) | unregistered (T4 rule registered) | independent | **keep** |
| CA-46 | U25-U26 | main.tex:185-193 | new bound (elementary) | theorem | unregistered (G1a registered, reported in Supp. S8:430-432) | independent | **keep** |
| CA-47 | U27 s1-s2 | main.tex:195 | new empirical finding | T3 | unregistered (C46 (6) registered, undelivered) | independent | **keep** |
| CA-48 | U27 s3 | main.tex:195 | new measurement | T3 | unregistered | independent | **keep** |
| CA-49 | U28 s1-s3 | main.tex:197 | new empirical finding | T3 | unregistered | independent | **keep** |
| CA-50 | U28 s4 | main.tex:197 | new measurement (disclosure) | T3 | unregistered | independent | **keep** |
| CA-51 | U30 | main.tex:202 | new empirical finding | T3 (two single runs) | unregistered (the secondaries are registered, PREREG_v2_capsel.md:62-64, and unprinted) | independent | **limit** |
| CA-52 | U31-U32 | main.tex:205-221 | procedural (registration record) | n/a | registration statement | independent | **limit** |
| CA-53 | U33 | main.tex:224 | procedural | T1 (rules) | registered rules | independent | **keep** |
| CA-54 | U36 s2 | main.tex:226 | registered result | T1 (opened) | registered result | opened | **keep** |
| CA-55 | U36 s3 | main.tex:226 | registered result | T2 (registered secondary) | registered result | opened | **limit** |
| CA-56 | U34 s5 | main.tex:229 | registered result (opened) | T1 (opened) | registered result | opened | **keep** |
| CA-57 | U37 | main.tex:235 | procedural | T1 (design) | registered design | independent | **keep** |
| CA-58 | U39 s2-s4 | main.tex:251 | registered sentences + framing | T1 (sealed) | registered sentences | sealed | **defer** |
| CA-59 | U40 s2 | main.tex:253 | registered result (direction only) | T2 (PREREG_v2_capsel.md:62-63 registers the direction of rare-tercile recall as a secondary) | registered secondary (direction only) | opened | **limit** |
| CA-60 | U40 s3 | main.tex:253 | procedural disclosure | n/a | - | independent | **keep** |
| CA-61 | U40 s4 | main.tex:253 | registered result | T1 (opened) | registered result | opened | **keep** |
| CA-62 | U40 s5 | main.tex:253 | registered result | T1 (P1, opened) | registered result | opened | **keep** |
| CA-63 | U41 | main.tex:255 | procedural (recommendation) | T1 (rule) + T3 | \FxRecipeRule registered (C46 (5)); the rest unregistered | independent | **limit** |
| CA-64 | U42 s2-s3 | main.tex:260 | positioning | n/a (literature) | unregistered | independent | **keep** |
| CA-65 | U43 s2, s4 | main.tex:262 | positioning + new measurement | T3 | unregistered | independent | **keep** |
| CA-66 | U44 | main.tex:267 | limitation | n/a | registered sentence (6(e)) + unregistered | independent | **keep** |
| CA-67 | U45 | main.tex:269 | limitation | n/a | unregistered | independent | **keep** |
| CA-68 | U46 | main.tex:271 | procedural (registration claim) | n/a | registration statement | independent | **limit** |
| CA-69 | U47 s1 | main.tex:276 | new empirical finding (general) | T3 + T1 (R-POP) | unregistered | independent | **limit** |
| CA-70 | U47 s2 | main.tex:276 | new empirical finding | T3 | unregistered | independent | **limit** |
| CA-71 | U47 s3 | main.tex:276 | procedural (normative) | T1/T2 + T3 | unregistered | independent | **keep** |

Verdict counts: defer 6, keep 43, limit 22 (of 71 rows).

### 1.1 Matrix A rows in full

**CA-01** (U02 s1; main.tex:71). Verdict: **keep**.
- Claim: "Class weights w_j commonly counter label imbalance in one-vs-rest top-K rankers; subtracting ln w_j at serving is assumed to undo them."
- Novelty: known restated. Tier: n/a (literature). Registration: unregistered. Depends on: independent.
- Support: Literature cited at main.tex:80 (Elkan 2001; Saerens 2002; King 2001; He 2014; XGBoost docs).
- Scope stated: 'commonly', 'assumed'
- Weakening or contradicting evidence: None.

**CA-02** (U02 s2; main.tex:71). Verdict: **limit**.
- Claim: "A booster realizes the promised shift only as far as its start and step budget allow: from LightGBM's default start it can saturate uncapped, and capped its inverse favours prevalent labels."
- Novelty: new bound + new empirical finding. Tier: T1 (R-POP, Santander c=2 only) + T3 (saturation, single full-data runs) + theorem. Registration: unregistered text (R-POP result registered, PREREG_v3_rpop.md:96-119). Depends on: independent.
- Support: Theorem 1(b),(c) (main.tex:160-167; proof Supp. S9). Saturation: \nSsatOne 16.6%, \nIStieCellsExactOne 19.4% (numbers.tex:20, 1026), Table 1 (main.tex:145). Prevalence: PREREG_v3 R-POP category P1 at Santander c=2 (\nRpopSCategory, \nRpopSArpGainPct 1.7, numbers.tex:2851-2853; artifacts/results/regpop/); 83% of Santander label pairs beyond T*eta*c at c=0.3 (\nSmdsPointThreePairsBeyondBudgetPct, numbers.tex:2614).
- Scope stated: 'LightGBM's default start', 'can'
- Weakening or contradicting evidence: Theorem 1(b) is an upper bound only: at Santander c=5 no label is excluded, yet the realized share is 0.75 and metric slippage -0.086 (twin_realized_shift.json; numbers.tex:2551). Uncapped the bound is vacuous; the draft's own mechanism there is the Newton-step overshoot (main.tex:128). The prevalence effect is small where the theorem binds (ARP +1.7%, Santander c=2) and the theorem is vacuous at Instacart c=5 (PREREG_v3_rpop_ADDENDUM_instacart.md:14-18). lgbm_default saturates on only 4 of 11 MULAN sets (RECONCILED.md D1.5).
- Limited wording or note: A booster moves each label's score at most its step budget from its start (Theorem 1): from LightGBM's default start our uncapped weighted rankers stored 16.6% (Santander) and 19.4% (Instacart) of scores at exactly 1.0, and under a cap subtracting ln w_j ranked labels by prevalence where the budget binds (a small effect in a registered check).

**CA-03** (U02 s3; main.tex:71). Verdict: **keep**.
- Claim: "LightGBM starts a weight passed as scale_pos_weight at the training prevalence, and as sample weights at its weighted prior, the best constant of its weighted loss."
- Novelty: new measurement (implementation fact). Tier: T3 (deterministic code check). Registration: unregistered. Depends on: independent.
- Support: tests/test_lightgbm_start_rule.py (cited by PREREG_v6_factorial.md:45-48; RECONCILED.md A3 #5); Supp. S8:216 'The shared initial score'; data/instacart/results/eda.json init_score_check.
- Scope stated: LightGBM
- Weakening or contradicting evidence: None against. PREREG_v4's W0 used boost_from_average=False (margin 0), equal to sample weights for w=n-/n+ only (PREREG_v6_factorial.md:44-48). Weighted-prior starts existed earlier without being recognised (thesis class_weight='balanced', CatBoost auto_class_weights, MULAN XGBoost at w=r; RECONCILED.md B1, refutation_claude.md section 7 C-1): relevant only if the paper implies first observation.

**CA-04** (U02 s4; main.tex:71). Verdict: **keep**.
- Claim: "A registered factorial crossing start and budget compares each weighted arm with its twin, the same learner without the weight, calibrated alike, over five draws on Santander (LightGBM, XGBoost), five multi-label benchmarks and one Instacart cell, on MAP@7 and rare-label recall."
- Novelty: procedural (design). Tier: T1 (registered design). Registration: registered design; sentence unregistered. Depends on: independent (design); results sealed.
- Support: PREREG_v4_factorial.md:31-79; PREREG_v5_factorial.md:30-46; PREREG_v6_factorial.md:41-61.
- Scope stated: 'one Instacart cell'
- Weakening or contradicting evidence: The twin has only the default start except Instacart's N0 (PREREG_v6 2(b)), so 'crossing start' is the weighted arm's start; Instacart has no selection or budget (PREREG_v4_factorial.md:55); XGBoost draws only at the selected cells (:108-110); the Santander full-fit 60-tree cells repeat configurations trained and scored before filing (RECONCILED.md B2; refutation: 'inexact'); Instacart's full-data result was known (C46 (7)); the rare-label co-primary was chosen after PREREG_v2's rare recall was seen (PREREG_v4_factorial.md:18-20). The last three are disclosed (main.tex:217, 253, 267).
- Limited wording or note: Optional precision: 'crossing the weighted arm's start and budget'.

**CA-05** (U02 s5-s6; main.tex:71). Verdict: **defer**.
- Claim: "\FxAbstractInterp (registered template; its text depends on sealed categories)"
- Novelty: new empirical finding (pending). Tier: T1 (sealed). Registration: registered sentence (C50 (a) = C46 (4) budget + start sentences; PREREG_v6 6(c); C54 (1)). Depends on: sealed.
- Support: Factorial categories of W at B* and W0 at B* on MAP@7 (sealed); Instacart N0 (sealed).
- Scope stated: as the printed form
- Weakening or contradicting evidence: If the start sentence's second sentence prints ('Whether a class weight pays therefore depends on where the booster starts.'), the same-start evidence outside Instacart is weak: Santander full-data N0 vs W0 is within the margin under the deployment protocol but W0 leads beyond it under the test-split protocol at c=2 and c=5 (-0.0069, -0.0072; capsel_extra.json /initial_score_2x2, /initial_score_variants/lgbm_c5; Supp. S8:282); N0 itself starts ln w_j from its own best constant (N0-N -0.0058; RECONCILED.md B8, D1.6); Instacart's uncapped twin gains 0.041 from a cap while W0 is flat (refutation_claude.md C5).
- Limited wording or note: Registered: text cannot be reworded without a deviation; accompany it (see overclaim audit (a)).

**CA-06** (U02 (override slot); main.tex:71). Verdict: **defer**.
- Claim: "\FxAbstractOverride (registered; empty unless W0 is R2 at B60 but not at B*)"
- Novelty: new empirical finding (pending). Tier: T1 (sealed). Registration: registered sentence (C50 (b); PREREG_v4 section 6 override; C45 form). Depends on: sealed.
- Support: Factorial W0 categories at B60 and B* (sealed).
- Scope stated: as printed
- Weakening or contradicting evidence: None known.

**CA-07** (U02 s7; U39 s3; U47 s4; main.tex:71, 251, 276). Verdict: **defer**.
- Claim: "\FxKeepVerdict: 'Under the registered rule (lead on MAP@7 or rare-label recall, and lead or stay within the margin on the other), from the default start the rule keeps {...}; from the weighted prior it keeps {...}.'"
- Novelty: new empirical finding (pending). Tier: T1 (sealed). Registration: registered sentence (C49 (1), C50 gloss, C51 (4), C53). Depends on: sealed.
- Support: Categories of the primary comparisons at B* and Instacart's cell, both utilities (sealed); rule C46 (5) filed before any factorial result.
- Scope stated: 'registered rule', per start
- Weakening or contradicting evidence: The rule keeps the twin whenever the weight is only within the margin (R3 is not a lead; C49 (1)), so a 'twin kept' verdict does not show that the weight hurts. The rule's mechanical application (C49) and its gloss (C50) were filed after the four benchmark results were opened (deviations.md:85-86).

**CA-08** (U02 s8; main.tex:71). Verdict: **defer**.
- Claim: "\FxAbstractMild and \FxAbstractPointer (PREREG_v6 6(d) sentence, or C50 (d) 'Every primary factorial comparison is tabulated in the paper.')"
- Novelty: new empirical finding (pending). Tier: T1 (sealed). Registration: registered sentence (PREREG_v6 6(d); C54 (2); C50 (d)). Depends on: sealed.
- Support: Wh/W0h verdicts on five settings (sealed).
- Scope stated: 'five of these settings'
- Weakening or contradicting evidence: Registration gap: C54 (2) says the 6(d) sentence, when it leaves the abstract, prints in the Conclusion; draft 13 has no Conclusion slot for it (v7_check/report.md C3).
- Limited wording or note: Add the Conclusion slot before unsealing.

**CA-09** (U06 s3; main.tex:82). Verdict: **limit**.
- Claim: "So whether the shift is realized, and whether subtracting it undoes the weight, depends on where the booster starts and how far it may go, and the API fixes the start rule: LightGBM starts a weight passed as scale_pos_weight at the training prevalence, ln w_j short of the best constant of its weighted loss (its weighted prior), and the same weight passed as sample weights at that prior."
- Novelty: new bound (interpretation of Theorem 1(b)). Tier: theorem + T3. Registration: unregistered. Depends on: independent.
- Support: Theorem 1(b); start-rule test (as U02 s3).
- Scope stated: none
- Weakening or contradicting evidence: Theorem 1(b) bounds the move; it does not fix the realized amount (Santander c=5: nothing excluded, share 0.75). 'depends on where the booster starts' is unregistered causal-sounding wording beside the registered start sentence.
- Limited wording or note: So the shift a booster can realize, and what subtracting it can undo, is bounded by where it starts and how far it may go, and the API fixes the start rule: ...

**CA-10** (U06 s4; main.tex:82). Verdict: **keep**.
- Claim: "The inverse is thus a promise that a finite booster keeps only as far as its start and step budget allow, and whether a class weight pays cannot be read off the weight: it has to be decided per configuration, against a twin tuned and calibrated the same way."
- Novelty: new concept (procedural). Tier: T1/T2 (W vs W0 at c=2) + T3. Registration: unregistered. Depends on: independent.
- Support: Theorem 1(b); PREREG_v2: same weight, W R1 vs W0 R3 at Santander LightGBM c=2 (run1_santander_lgbm.json /decision, /summary_W0); full-data W at c=5 within the margin (+0.0037, capsel_extra.json /initial_score_variants/lgbm_c5).
- Scope stated: 'per configuration'
- Weakening or contradicting evidence: None; the paper's safest general claim.

**CA-11** (U06 s5; main.tex:82). Verdict: **keep**.
- Claim: "Like audits that test common practice against a reference, we test a shortcut; unlike Caplin et al., who repair a binary classifier's probabilities by modelling the learner, and Byrd and Lipton, whose importance weights fade as a network trains, we bound a booster's shortfall by its start and step budget, on a list ranked across labels."
- Novelty: positioning (novelty claim). Tier: n/a (literature). Registration: unregistered. Depends on: independent.
- Support: Related work (literature agent W1-09 checks).
- Scope stated: -
- Weakening or contradicting evidence: The bound is elementary and bounds the shortfall only from one side.

**CA-12** (U07 s1; main.tex:84). Verdict: **keep**.
- Claim: "We separate three questions: what ranking the textbook shift predicts for a finite scorer (Section 2), whether a trained weighted ranker realizes it (Sections 3 and 4), and whether, calibrated the same way, the weighted configuration beats its unweighted twin on the shipped utilities (Sections 5 and 6)."
- Novelty: procedural. Tier: n/a. Registration: unregistered. Depends on: independent.
- Support: -
- Scope stated: -
- Weakening or contradicting evidence: None.

**CA-13** (U07 s2; main.tex:84). Verdict: **limit**.
- Claim: "For the first, the logits of an unweighted twin with the same configuration plus ln w_j give the shifted-twin prediction, and its signed top-K gap to the trained weighted ranker is class-weight slippage, an audit residual (Definition 1)."
- Novelty: new concept (metric-level). Tier: n/a (definition). Registration: unregistered. Depends on: independent.
- Support: Definition 1 (main.tex:103-111); Proposition 1(b).
- Scope stated: 'audit residual'
- Weakening or contradicting evidence: The redesign defines slippage at score level (EVIDENCE_PACK A3). On every capped Santander run the two levels disagree in sign: metric-level slippage -0.217 to -0.026 (\nSslipCapMin/Max, numbers.tex:2564-2565), score-level realized share 0.19-0.75 < 1 (twin_realized_shift.json). The shifted twin is the twin under post-hoc logit adjustment (Menon et al. 2021), a known construction (main.tex:112 says so).
- Limited wording or note: For the first, adding ln w_j to the logits of an unweighted twin with the same configuration gives the shifted twin; the per-label difference between ln w_j and the shift the trained weighted ranker realizes over that twin is class-weight slippage, and the gap between their top-K lists is its ranking consequence (Definition 1).

**CA-14** (U07 s3; main.tex:84). Verdict: **keep**.
- Claim: "From the default start our boosted pairs miss that prediction: uncapped, their scores saturate and the weighted arm loses more than predicted; capped, the shift is only partly realized, and subtracting the full ln w_j over-corrects toward prevalence (Theorem 1)."
- Novelty: new empirical finding. Tier: T3 (single runs; per-draw values descriptive) + T1 (R-POP). Registration: unregistered. Depends on: independent.
- Support: Fig. 1, Table 1 (single full-data runs); six uncapped draws, slippage +0.49 to +0.64 (\nOddsShareDrawSlipMin/Max, numbers.tex:2487-2488; santander_odds_share_draws.json); realized share 0.02-0.75 capped (twin_realized_shift.json; check T4 of the 189925a registration); PREREG_v2 draws at c=2, slippage -0.152 to -0.148 in every draw (numbers.tex:2827-2828; Supp. S8:372); R-POP P1.
- Scope stated: 'our boosted pairs', 'default start'
- Weakening or contradicting evidence: Instacart c=5 slippage is near zero and changes sign between the full data (-0.0016) and the five draws (+0.0011 to +0.0014) (numbers.tex:2843-2850); 'over-corrects toward prevalence' is guaranteed only where T*eta*c is below the ln w spread (Santander c<=2) and is small there.
- Limited wording or note: If room: 'on Santander and Instacart'.

**CA-15** (U07 s4; main.tex:84). Verdict: **keep**.
- Claim: "Started at its weighted prior, the same booster keeps every probability below 1.0 and on Santander nearly realizes the shift (single runs)."
- Novelty: new empirical finding. Tier: T3 (the Santander full-data W0 contrasts are registered secondaries, PREREG_v2_capsel.md:48-49, single runs). Registration: unregistered. Depends on: independent.
- Support: Table 1: 0.0% at 1.0 (numbers.tex:2646, 2706); realized share 0.93 for LightGBM and XGBoost, uncapped and c=2 (numbers.tex:2651-2696); PREREG_v2 W0 draws at c=2, slippage -0.020 to -0.018 (numbers.tex:2834-2835).
- Scope stated: 'single runs', 'on Santander'
- Weakening or contradicting evidence: Instacart W0 realizes 0.89 uncapped and 0.82 at c=5 (numbers.tex:2711, 2726): correctly outside the scope. 'every probability below 1.0' was checked on two datasets and two libraries; MULAN XGBoost at w=r (weighted-prior start) also has no saturated cell, confounded by learner (RECONCILED.md D1.5).

**CA-16** (U07 s5; main.tex:84). Verdict: **keep**.
- Claim: "A registered factorial answers the third question (Section 6)."
- Novelty: procedural. Tier: T1 (design; answer sealed). Registration: registered design. Depends on: independent.
- Support: PREREG_v4-v6.
- Scope stated: -
- Weakening or contradicting evidence: None.

**CA-17** (U07 s6-s8; U47 s5-s6; main.tex:84, 276). Verdict: **defer**.
- Claim: "\FxInterpBudget and \FxInterpStart (Introduction); \FxInterpStart (Conclusion). Start form with a lead: 'From its weighted prior the weight led its twin on {P}.' [+ '; on Instacart it {p'}'] + 'Whether a class weight pays therefore depends on where the booster starts.' (conditional)."
- Novelty: new empirical finding (pending). Tier: T1 (sealed). Registration: registered sentences (C46 (4); C47 (5); C51 (2); PREREG_v6 6(c); C54 (1), (3)). Depends on: sealed.
- Support: Factorial categories (sealed).
- Scope stated: as printed
- Weakening or contradicting evidence: As the abstract row: the 'therefore depends on where the booster starts' sentence reads causally (overclaim (a)); the evidence that would separate start from weight exists only on Instacart (sealed N0) and in protocol-dependent Santander single runs.
- Limited wording or note: Registered: move (by a C55-type deviation filed before unsealing) or accompany; never reword.

**CA-18** (U08; main.tex:88). Verdict: **limit**.
- Claim: "An audit instrument, the shifted twin and class-weight slippage (Sections 2 and 3). It needs one unweighted fit and the shift an intervention promises; nothing in it is specific to class weights."
- Novelty: new concept. Tier: n/a (definition). Registration: unregistered. Depends on: independent.
- Support: Definition 1; Proposition 1(b).
- Scope stated: none
- Weakening or contradicting evidence: 'nothing in it is specific to class weights' is untested: no intervention other than a class weight is audited (consistency_audit.md:53). The shifted twin is a logit-adjusted twin (known); the definition is metric-level (see U07 s2).
- Limited wording or note: It needs one unweighted fit and the shift the weight promises; the same construction applies to any intervention that promises a logit shift, which we do not test.

**CA-19** (U09; main.tex:89). Verdict: **keep**.
- Claim: "A finite-training bound (Theorem 1). With a shared start the step budget T*eta*c bounds what the inverse can recover, and for w_j = n-,j/n+,j subtracting ln w_j puts labels more than T*eta*c apart in ln w_j into prevalence order in every row."
- Novelty: new bound (elementary). Tier: theorem + T1 (R-POP). Registration: unregistered. Depends on: independent.
- Support: Theorem 1(b),(c); proof Supp. S9; list-level check R-POP P1 (Santander c=2).
- Scope stated: 'shared start', 'w = n-/n+'
- Weakening or contradicting evidence: Elementary (cap x rounds x rate); vacuous uncapped and wherever T*eta*c exceeds the ln w spread (Instacart c=5); predicts infeasibility, not the realized amount.
- Limited wording or note: Reframe as a step-budget feasibility bound (EVIDENCE_PACK A2).

**CA-20** (U10 (Contributions); main.tex:90). Verdict: **limit**.
- Claim: "A registered decision (Section 6). Each weighted arm tested against its twin, each tuned on its own and calibrated separately under one protocol, in a registered weight x start x budget factorial over seven settings, two weights and both starts."
- Novelty: procedural (design). Tier: T1 (design). Registration: registered design. Depends on: independent (decision sealed).
- Support: PREREG_v4-v6.
- Scope stated: -
- Weakening or contradicting evidence: 'two weights': the milder weight covers five of seven settings (PREREG_v6_factorial.md:42-51); 'both starts': the weighted arm's, the twin has a second start only on Instacart; Instacart is not 'tuned on its own' (no selection, PREREG_v4_factorial.md:55; consistency_audit.md:57); not a full cross.
- Limited wording or note: ... in a registered factorial over seven settings (the milder weight on five), with the weighted arm from both starts (the twin from both only on Instacart) and Instacart at one fixed cell.

**CA-21** (U11; main.tex:98-101). Verdict: **keep**.
- Claim: "Proposition 1 (after Elkan): the w_j-weighted risk minimizer has logit q_ij = logit p_ij + ln w_j; (a) a common weight never changes the within-row order of the population minimizer; (b) adding ln w_j to any base scorer's logits reverses exactly the pairs whose base logit gap is smaller than the log-weight gap."
- Novelty: known restated. Tier: n/a (known result). Registration: unregistered. Depends on: independent.
- Support: Elkan 2001; Saerens 2002.
- Scope stated: population, strictly proper loss
- Weakening or contradicting evidence: None.

**CA-22** (U12; main.tex:105-110). Verdict: **limit**.
- Claim: "Definition 1: M_0 - M_w [total effect] = (M_0 - M_shift) [promised shift] + (M_shift - M_w) [class-weight slippage]. Slippage is positive when the trained ranker loses more than the promise predicts and negative when it loses less."
- Novelty: new concept (accounting identity). Tier: n/a (definition). Registration: unregistered. Depends on: independent.
- Support: Definition.
- Scope stated: fixed rows, K, tie order
- Weakening or contradicting evidence: 'total effect' is causal vocabulary for a single-run difference between two trained models (overclaim (e)); the identity holds for any M_shift (main.tex:112: 'The identity is trivial'); metric-level sign disagrees with the score-level shortfall on capped runs.
- Limited wording or note: Rename the left side 'total gap'; in the redesign keep this identity as the ranking consequence and define slippage at score level.

**CA-23** (U13 s1; main.tex:112). Verdict: **keep**.
- Claim: "The identity is trivial; its reference point is not: M_shift, the shifted-twin prediction (the twin under post-hoc logit adjustment), is the ranking that the inverse assumes the weighted learner produced, and it inherits the twin's cross-label miscalibration."
- Novelty: new concept (framing). Tier: n/a. Registration: unregistered. Depends on: independent.
- Support: -
- Scope stated: -
- Weakening or contradicting evidence: None.

**CA-24** (U15 s4; main.tex:116). Verdict: **keep**.
- Claim: "Our XGBoost runs set the default start as a base margin; XGBoost's own automatic intercept starts a weighted arm at its weighted prior and so runs W0."
- Novelty: new measurement (implementation fact). Tier: T3. Registration: unregistered. Depends on: independent.
- Support: SXG code; X05 run_meta intercept_logit 0.0 for all 24 labels (RECONCILED.md A1 X05).
- Scope stated: 'our XGBoost runs'
- Weakening or contradicting evidence: True for the Santander XGBoost pairs; the public-benchmark XGBoost learner keeps the automatic intercept, so its w=r cells start at the weighted prior (RECONCILED.md B15; refutation: ambiguous rather than false in the body; false at Supp. S8:216); 4 of the 13 'lose more than predicted' booster cells (S8:341) are such weighted-prior cells.
- Limited wording or note: Fix Supp. S8:216 and S8:341 (B15 correction).

**CA-25** (U16 heading; main.tex:118). Verdict: **limit**.
- Claim: "From the Default Start, Trained Rankers Miss the Prediction"
- Novelty: new empirical finding. Tier: T3. Registration: unregistered. Depends on: independent.
- Support: Section 3.
- Scope stated: 'default start'
- Weakening or contradicting evidence: The MLP pairs are trained rankers and their metric slippage is near zero (+0.016 Santander, -0.006 Instacart; numbers.tex:2539, 2541; main.tex:130).
- Limited wording or note: From the Default Start, Boosted Rankers Miss the Prediction

**CA-26** (U17 s1; main.tex:124). Verdict: **keep**.
- Claim: "Fig. 1: Without a leaf-step cap a default-start weighted LightGBM ranker loses far more raw MAP@7 against its raw twin than the promised shift predicts, and subtracting ln w_j returns little."
- Novelty: new empirical finding. Tier: T3 (+ registered descriptive P4 share). Registration: unregistered. Depends on: independent.
- Support: santander_whatif.json; six draws (P4 file).
- Scope stated: 'Santander, single full-data runs'
- Weakening or contradicting evidence: Blind readers misread Fig. 1 (EVIDENCE_PACK A6); none against the claim.

**CA-27** (U16 s1; main.tex:128). Verdict: **keep**.
- Claim: "Uncapped, the weighted arm saturates and loses more than predicted (Figure 1)."
- Novelty: new empirical finding. Tier: T3. Registration: unregistered. Depends on: independent.
- Support: Fig. 1; Table 1.
- Scope stated: section heading 'default start'
- Weakening or contradicting evidence: None on the two datasets.

**CA-28** (U16 s2; main.tex:128). Verdict: **limit**.
- Claim: "Against its twin the Santander ranker falls from 0.808 to 0.117: the promised shift accounts for 0.162 of that drop and slippage for the other 0.529 (the prediction explains 18% to 23% of the drop over six draws)."
- Novelty: new measurement. Tier: T3 (single run) + T2 (P4, registered descriptive; written after three of six draws were seen, main.tex:271). Registration: P4 registered (PREREG_v1.md:120-125). Depends on: independent.
- Support: \nwhatifN, \nwhatifS, \nSprom, \nSslip (numbers.tex:149, 152, 2532-2533); \nOddsShareDrawMin/Max (numbers.tex:2484-2485; santander_odds_share_draws.json).
- Scope stated: 'six draws'
- Weakening or contradicting evidence: 'explains' reads causally (overclaim (e)); the six draws are 90% subsamples sharing about 81% of rows (deviation C41 (q)).
- Limited wording or note: Replace 'explains' by 'accounts for'.

**CA-29** (U16 s6-s7; main.tex:128). Verdict: **keep**.
- Claim: "16.6% of the Santander and 19.4% of the Instacart scores are stored at exactly 1.0, at least K in every Instacart row. A weight shared by all labels, which cannot change the population ranking (Proposition 1(a)), still stores 11% of the Santander scores at 1.0."
- Novelty: new measurement. Tier: T3 + T2 (T5 registered check). Registration: T5 registered (docs/ecir_plan.md, 189925a). Depends on: independent.
- Support: numbers.tex:20, 1026, 2421; santander_common_ladder.json (check T5).
- Scope stated: -
- Weakening or contradicting evidence: None.

**CA-30** (U18 s1-s3; main.tex:130). Verdict: **limit**.
- Claim: "Capped, the weight costs less than the shifted twin predicts on Santander. ... the LightGBM and XGBoost arms then realize a median of only 0.19 to 0.75 of ln w_j (Figure 2), and on the 70% evaluation split the weighted arm loses less than predicted in all 8 Santander runs with a twin, by 0.026 to 0.217 (every slippage interval below zero)."
- Novelty: new empirical finding (metric level). Tier: T3. Registration: unregistered. Depends on: independent.
- Support: santander_slippage_bootstrap.json, santander_xgb_slippage_bootstrap.json (C41 (o), dated unregistered); PREREG_v2 draws at c=2: -0.152 to -0.148 in every draw, negative at every cap of the draw grid (5 of 5) (numbers.tex:2827-2833; run1_santander_lgbm_draw_slippage.json).
- Scope stated: 'on Santander'; counts chosen after the results (main.tex:130)
- Weakening or contradicting evidence: At score level the same runs realize only 19-75% of ln w_j, i.e. positive slippage in the redesign's sense: the sign of 'slippage' flips with the definition.
- Limited wording or note: Capped, the weighted arm realizes only 19-75% of ln w_j at score level, yet on Santander it ranks better than the shifted twin predicts (every interval, and every PREREG_v2 draw at c = 2).

**CA-31** (U18 s4; main.tex:130). Verdict: **limit**.
- Claim: "The step budget accounts for part of that (at c <= 0.7 all 24 labels have ln w_j > 2T*eta*c; Theorem 1(b)), not all: at c = 5 no label is excluded, yet 0.086 less is lost than predicted."
- Novelty: new empirical finding + bound. Tier: theorem + T3. Registration: unregistered. Depends on: independent.
- Support: Theorem 1(b); numbers.tex:2615, 2551.
- Scope stated: -
- Weakening or contradicting evidence: Attributes part of a single-run difference to the budget from a bound (overclaims (a)/(e)).
- Limited wording or note: The step budget bounds part of that (...), not all: ...

**CA-32** (U18 s5; main.tex:130). Verdict: **keep**.
- Claim: "The capped Instacart arms realize a median of 0.02 to 0.35 of ln w_j, yet at c = 0.3 and 1 lose more than predicted (slippage +0.007 and +0.064, intervals above zero)."
- Novelty: new measurement. Tier: T3. Registration: unregistered. Depends on: independent.
- Support: numbers.tex:2611, 2447, 2559, 2561; instacart_slippage_bootstrap.json.
- Scope stated: 'c = 0.3 and 1'
- Weakening or contradicting evidence: At c=5 the sign flips between the full data and the draws (numbers.tex:2843-2850).

**CA-33** (U18 s6; main.tex:130). Verdict: **keep**.
- Claim: "For the MLP pairs it is near zero (+0.016 on Santander; -0.006 on Instacart, whose unweighted MLP fails to learn)."
- Novelty: new measurement. Tier: T3. Registration: unregistered (T1 check governs the Instacart MLP). Depends on: independent.
- Support: numbers.tex:2539, 2541.
- Scope stated: -
- Weakening or contradicting evidence: Contradicts the Section 3 heading's 'Trained Rankers'.

**CA-34** (U20 s4; main.tex:133). Verdict: **keep**.
- Claim: "Table 1 caption: Realized share: median over labels of the logit shift over ln w_j (a logit-level reading); slippage is metric-level (test-split protocol when capped), so the two can disagree."
- Novelty: procedural (definition). Tier: n/a. Registration: unregistered. Depends on: independent.
- Support: -
- Scope stated: -
- Weakening or contradicting evidence: The disagreement is systematic on capped runs (opposite signs), which is the central definitional issue of the redesign.
- Limited wording or note: In the redesign the realized share becomes the score-level measure and slippage is 1 - share times ln w_j.

**CA-35** (U19 s1-s2; main.tex:155). Verdict: **keep**.
- Claim: "The start is part of the configuration. Passed as per-row sample weights, the same weight enters LightGBM's initial score and trains the same model as W0, up to float rounding (a test in the released code checks this)."
- Novelty: new measurement. Tier: T3 (code test). Registration: unregistered. Depends on: independent.
- Support: tests/test_lightgbm_start_rule.py.
- Scope stated: LightGBM
- Weakening or contradicting evidence: None.

**CA-36** (U19 s3; main.tex:155). Verdict: **limit**.
- Claim: "Started at its weighted prior (Table 1), the Santander arm stores no score at 1.0 uncapped and its slippage all but vanishes; subtracting ln w_j then returns it to 0.814 raw MAP@7, above the twin's 0.808, and calibrated it leads its twin by 0.0058, just over the registered margin."
- Novelty: new empirical finding. Tier: T2 (registered full-data secondary contrast, PREREG_v2_capsel.md:48-49; one run, descriptive) + T3. Registration: registered secondary contrast (descriptive). Depends on: independent.
- Support: capsel_extra.json /start_control_full/lgbm_uncapped_released_pair: N-W0 -0.00578 [-0.00681, -0.00476] deployment, -0.00718 test split; \nStartWzeroSlipUncLgbm -0.009, \nStartWzeroInvUncLgbm 0.814 (numbers.tex:2640-2651).
- Scope stated: 'uncapped'; paragraph ends 'single full-data runs'
- Weakening or contradicting evidence: The uncapped twin is the twin at its worst cap: calibrated W0 is cap-invariant (0.8236/0.8242/0.8244/0.8242 at c=1, 2, 5, uncapped) while the twin scores 0.8184 uncapped, 0.8277 at c=2 and 0.8280 at c=5 (deployment; capsel_extra.json; RECONCILED.md D1.2); at c=1, 2 and 5 the two are within the margin, and in the five PREREG_v2 draws at c=2 W0 is R3. The uncapped twin's calibrated rare recall (0.147) is also far below the capped twin's (0.647). 'just over the registered margin' applies a draw-level margin to one run.
- Limited wording or note: ... and calibrated it leads its uncapped twin by 0.0058 (one run); the twin gains 0.009 from a cap that W0 does not need, and at c = 1, 2 and 5 the two stay within the margin.

**CA-37** (U19 s4; main.tex:155). Verdict: **keep**.
- Claim: "XGBoost's W0 (its own intercept) leads its twin uncapped by 0.0033, inside the margin."
- Novelty: new measurement. Tier: T2 (registered full-data secondary, one run). Registration: registered secondary contrast. Depends on: independent.
- Support: capsel_extra.json /start_control_full/xgb_uncapped: -0.00329 deployment, -0.00534 test split.
- Scope stated: 'inside the margin'
- Weakening or contradicting evidence: Under the test-split protocol the same contrast is -0.0053, just beyond the margin; the uncapped twin is again the twin's weakest configuration.

**CA-38** (U19 s5; main.tex:155). Verdict: **limit**.
- Claim: "On Instacart W0 stores no score at 1.0 and, uncapped and calibrated, leads its twin by 0.0253, five times the margin; at c = 5 the twin still leads W0."
- Novelty: new empirical finding. Tier: T3 (dated, unregistered). Registration: unregistered (dated). Depends on: independent.
- Support: instacart_start_control.json, instacart_start_control_c5.json (deviations C40 (c), C41 (a)).
- Scope stated: 'uncapped'
- Weakening or contradicting evidence: W0 is flat across caps (0.2818 / 0.2816) while the twin gains 0.041 from c=5 (0.2565 -> 0.2979); every model trails the repeat-purchase baseline 0.303 (numbers.tex:1659); the registered Instacart factorial cell is this uncapped 60-tree cell (PREREG_v4_factorial.md:38-40).
- Limited wording or note: On Instacart W0 stores no score at 1.0 and, uncapped and calibrated, leads its uncapped twin by 0.0253; the twin at c = 5, which gains 0.041 from the cap while W0 does not move, leads W0 by 0.0163 (one run each).

**CA-39** (U19 s6; main.tex:155). Verdict: **limit**.
- Claim: "Trained longer (T = 300 and 600) at the selected Santander cap, so that T*eta*c exceeds the largest ln w_j, the default-start arm comes within the margin of its twin, the twin still ahead."
- Novelty: new empirical finding. Tier: T3 (deviation C37 (b)). Registration: unregistered. Depends on: independent.
- Support: capsel_extra.json /round_budget: +0.0008, +0.0021 (numbers.tex:2630-2635).
- Scope stated: MAP@7 implicit
- Weakening or contradicting evidence: On rare-tercile recall@7 the twin still leads by 0.040 and 0.027 (0.680 vs 0.640 / 0.653), above the factorial's 0.02 margin (RECONCILED.md D1.3; not in the body).
- Limited wording or note: ... comes within the margin of its twin on MAP@7, the twin still ahead; on rare-tercile recall@7 the twin still leads by 0.03 to 0.04.

**CA-40** (U19 s7; main.tex:155). Verdict: **limit**.
- Claim: "These are single full-data runs, outside any plan except the start control (repeated W0 draws, Section 6)."
- Novelty: procedural. Tier: n/a. Registration: -. Depends on: independent.
- Support: -
- Scope stated: -
- Weakening or contradicting evidence: Inexact: the Santander full-data W0 contrasts (LightGBM, XGBoost; uncapped and c=2) are themselves registered secondaries (PREREG_v2_capsel.md:48-49; C41 (a)).
- Limited wording or note: These are single full-data runs; the Santander W0 contrasts are registered secondaries (PREREG_v2), the rest are dated and unregistered.

**CA-41** (U21-U22; main.tex:160-167). Verdict: **keep**.
- Claim: "Theorem 1 (a)-(c) and its sketch."
- Novelty: new bound (elementary). Tier: theorem. Registration: unregistered. Depends on: independent.
- Support: Proof Supp. S9 (theory agent W1-07 checks).
- Scope stated: conditions stated
- Weakening or contradicting evidence: (c) needs both arms at logit(pi_j) and w_j = (1-pi_j)/pi_j.

**CA-42** (U24 s1; main.tex:173). Verdict: **keep**.
- Claim: "Fig. 2: From the default start no boosted configuration realizes 1 +/- 0.1 of ln w_j; from the weighted prior the four Santander ones do."
- Novelty: new empirical finding. Tier: T3. Registration: unregistered. Depends on: independent.
- Support: fig_configmap_ecir.json; twin_realized_shift*.json; numbers.tex:2651-2696.
- Scope stated: 'one run each'
- Weakening or contradicting evidence: The +/-0.1 band is a display threshold chosen with the values known (overclaim (g), mild); the uncapped default-start shares are computed over unsaturated cells only (18 of 24 Santander labels; Instacart median -1.12; twin_realized_shift_uncapped.json), so uncapped 'realizes' is censored.
- Limited wording or note: State the censoring in the caption.

**CA-43** (U23 s3; main.tex:183). Verdict: **keep**.
- Claim: "Part (b) rules such a residual out once the log-weights spread beyond 4T*eta*c, as in 4 of the 11 capped runs with a twin (Section 3)."
- Novelty: new measurement. Tier: theorem + T3. Registration: unregistered. Depends on: independent.
- Support: numbers.tex:2623, 2452.
- Scope stated: -
- Weakening or contradicting evidence: Count chosen after the results (disclosed only at main.tex:271).
- Limited wording or note: Label '(counted after the results)' in place if room.

**CA-44** (U23 s4; main.tex:183). Verdict: **keep**.
- Claim: "Our default-start boosted runs meet part (c)'s conditions: of two labels whose ln w_j differ by more than T*eta*c, after subtracting the full ln w_j the more prevalent one outranks the other in every row, which holds for 83% of the Santander label pairs at c = 0.3."
- Novelty: new measurement (theorem consequence). Tier: theorem. Registration: unregistered. Depends on: independent.
- Support: Theorem 1(c); numbers.tex:2614 (training metadata).
- Scope stated: c = 0.3
- Weakening or contradicting evidence: The list-level effect measured at c=2 is small (R-POP ARP +1.7%).

**CA-45** (U23 s8; main.tex:183). Verdict: **keep**.
- Claim: "From the default start the inverse returned 5% of the uncapped Santander loss, and under caps it raised MAP@7 in only 2 of those 11 runs, both at the largest Santander cap; at c = 2, with no saturated score, it still lowers MAP@7."
- Novelty: new empirical finding. Tier: T3 (counts after the results). Registration: unregistered (T4 rule registered). Depends on: independent.
- Support: numbers.tex:63, 2519; twin_realized_shift.json inversion_map7_te.
- Scope stated: 'default start'
- Weakening or contradicting evidence: From the weighted prior the inverse returns 0.814 raw, above the raw twin (numbers.tex:2649): the inverse fails only where the shift was not realized, which the registered check T4 implication states (C41 (q)).

**CA-46** (U25-U26; main.tex:185-193). Verdict: **keep**.
- Claim: "Section 5 heading 'What Post-Hoc Maps Recover' and Proposition 2 (limits of separable maps)."
- Novelty: new bound (elementary). Tier: theorem. Registration: unregistered (G1a registered, reported in Supp. S8:430-432). Depends on: independent.
- Support: Proposition 2 (proof Supp. S9).
- Scope stated: separable maps
- Weakening or contradicting evidence: The registered test of the non-separable alternative (G1a, PREREG_v1.md:67-94: a row-dependent stacker gains +0.020 over a matched separable model on Santander, 'supported'; not on Instacart) is not cited in the body.
- Limited wording or note: Consider one clause citing G1a (T1).

**CA-47** (U27 s1-s2; main.tex:195). Verdict: **keep**.
- Claim: "Within-label order and ties bound every separable map. ... at c <= 1 the Santander arms reach a mean within-label AUC of 0.65 to 0.77 against 0.91 to 0.93 for their twins, and after per-label calibration they trail them by 0.08 to 0.20 MAP@7; at c = 5 the AUCs agree to two decimals and the gap is unresolved."
- Novelty: new empirical finding. Tier: T3. Registration: unregistered (C46 (6) registered, undelivered). Depends on: independent.
- Support: Proposition 2; numbers.tex:2589-2594.
- Scope stated: 'c <= 1', 'c = 5'
- Weakening or contradicting evidence: C46 (6) registers the same within-label AUC diagnostic for the factorial's B* fits, but no code implements it (none in code/factorial_analysis.py or scripts/make_factorial_display.py on any branch).

**CA-48** (U27 s3; main.tex:195). Verdict: **keep**.
- Claim: "Uncapped, per-label isotonic regression with the prior fallback lifts the Santander arm from 0.117 to 0.784, against 0.819 for the twin calibrated the same way (Figure 1); on Instacart it lifts the twin too, so the weight's cost there is the gap after calibration."
- Novelty: new measurement. Tier: T3. Registration: unregistered. Depends on: independent.
- Support: numbers.tex:15, 35.
- Scope stated: -
- Weakening or contradicting evidence: Supporting evidence left out of the body: in PREREG_v2's draws the raw twin beats the calibrated weighted arm in all 30 draw x protocol cells (W_cal - N_raw -0.0347 to -0.0083; run1_santander_lgbm.json, run1_santander_xgb.json, instacart_capsel_draws.json), a registered direction-only secondary (PREREG_v2_capsel.md:62-64).
- Limited wording or note: Add the registered secondary (T2).

**CA-49** (U28 s1-s3; main.tex:197). Verdict: **keep**.
- Claim: "The fallback decides between takeover and repair. ... With a pass-through fallback ... per-label isotonic regression yields 0.465 on the uncapped Santander arm, below popularity (0.535, ranking by training prevalence)."
- Novelty: new empirical finding. Tier: T3. Registration: unregistered. Depends on: independent.
- Support: Supp. S8:276; numbers.tex:12, 14.
- Scope stated: -
- Weakening or contradicting evidence: None.

**CA-50** (U28 s4; main.tex:197). Verdict: **keep**.
- Claim: "A repeat-purchase baseline built from the repeat counts every learner receives scores 0.303 on Instacart, above every model and map here; the pairs test the keep-weight decision, not the best recommender."
- Novelty: new measurement (disclosure). Tier: T3. Registration: unregistered. Depends on: independent.
- Support: instacart_ptopfreq.json; numbers.tex:1659.
- Scope stated: -
- Weakening or contradicting evidence: EVIDENCE_PACK A4.7 asks for the disclosure in a main table or caption and in the Limitations; the number appears only here (main.tex:267 omits the baseline).
- Limited wording or note: Repeat the number in the Limitations or the Table 1 caption.

**CA-51** (U30; main.tex:202). Verdict: **limit**.
- Claim: "Calibrating only the weighted arm credits it with the calibrator's gain, which lifts the twin too; in our runs that reversed two verdicts (-0.005 [-0.007, -0.004] at the largest Santander cap, -0.095 [-0.096, -0.093] uncapped on Instacart)."
- Novelty: new empirical finding. Tier: T3 (two single runs). Registration: unregistered (the secondaries are registered, PREREG_v2_capsel.md:62-64, and unprinted). Depends on: independent.
- Support: numbers.tex:2517, 589.
- Scope stated: 'in our runs'
- Weakening or contradicting evidence: The registered PREREG_v2 secondaries support the first half (calibration interaction positive in all 30 draw x protocol cells, +0.0145 to +0.0366) and bound the second: W_cal - N_raw is negative in all 30 cells, so at the selected caps calibrating only the weighted arm never reversed the registered verdict (verified in run1_*.json and instacart_capsel_draws.json).
- Limited wording or note: ...; in two full-data runs that reversed the verdict, and in every PREREG_v2 draw it narrowed the twin's lead without reversing it (registered secondaries).

**CA-52** (U31-U32; main.tex:205-221). Verdict: **limit**.
- Claim: "Table 2: the plans, when filed, what they fixed and what had been seen before filing (e.g. PREREG_v4: 'PREREG_v2's results and rare-label recall, PREREG_v3, the full-data runs of Table 1, earlier benchmark runs'; PREREG_v6: 'C48-C55')."
- Novelty: procedural (registration record). Tier: n/a. Registration: registration statement. Depends on: independent.
- Support: Supp. Table S-P; prereg/*.md.
- Scope stated: -
- Weakening or contradicting evidence: PREREG_v4 row omits the Santander full-fit 60-tree configurations and full-data rare recall by start at the selected caps (RECONCILED.md B2, B3) and the T=300/600 runs (not in Table 1); PREREG_v6 row cites C55, which is not filed, and omits the Santander N0 values (B5, B21).
- Limited wording or note: Correct after C55 and a correction deviation are filed.

**CA-53** (U33; main.tex:224). Verdict: **keep**.
- Claim: "How a registered comparison decides. ... The MAP@7 margin of 0.005 was set as the resolution a keep-weight decision needs, not derived from noise. On the four smaller benchmarks ... they can show a lead but rarely R3; we stated this before the results."
- Novelty: procedural. Tier: T1 (rules). Registration: registered rules. Depends on: independent.
- Support: PREREG_v2_capsel.md:85-99; C46 (2), (3); C51 (5).
- Scope stated: -
- Weakening or contradicting evidence: Margin not noise-derived (stated). R3 is reachable only on Santander and bookmarks, so 'within the margin' outcomes cannot occur on four of seven settings.

**CA-54** (U36 s2; main.tex:226). Verdict: **keep**.
- Claim: "At the cap a registered rule chose for W on validation (Table 1), the twin led in all five 90% training-row draws (R1): by +0.0164 to +0.0242 on Santander LightGBM, +0.0150 to +0.0176 on XGBoost and +0.0390 to +0.0395 on Instacart."
- Novelty: registered result. Tier: T1 (opened). Registration: registered result. Depends on: opened.
- Support: run1_santander_lgbm.json /summary_A, /decision (R1 under both protocols); run1_santander_xgb.json; instacart_capsel_draws.json.
- Scope stated: 'at the cap a registered rule chose for W'; 90% draws sharing 81% of rows
- Weakening or contradicting evidence: The full-data gaps at these caps were known before filing (PREREG_v2_capsel.md:8-11; Table 2). At the twin's own validation cap (c=5) the twin also leads (own-cap R1, +0.0162 to +0.0239, registered secondary).

**CA-55** (U36 s3; main.tex:226). Verdict: **limit**.
- Claim: "In the start control the Santander LightGBM W0 stayed within the margin in every draw (R3, +0.0032 to +0.0042), the twin ahead in each."
- Novelty: registered result. Tier: T2 (registered secondary). Registration: registered result. Depends on: opened.
- Support: run1_santander_lgbm.json /summary_W0 (R3 under both protocols).
- Scope stated: Santander LightGBM; 'The cap was chosen for W, not W0'
- Weakening or contradicting evidence: 'the twin ahead in each' holds under the deployment protocol only: under the registered test-split protocol W0 was ahead in four of five draws (N-W0 -0.0012 to +0.0003).
- Limited wording or note: In the start control the Santander LightGBM W0 stayed within the margin of its twin in every draw under both protocols (R3; deployment +0.0032 to +0.0042, the twin ahead in each; test split -0.0012 to +0.0003).

**CA-56** (U34 s5; main.tex:229). Verdict: **keep**.
- Claim: "On corel5k the calibrated twin, W and W0 recalled no rare positive in any draw."
- Novelty: registered result (opened). Tier: T1 (opened). Registration: registered result. Depends on: opened.
- Support: Opened PREREG_v4 benchmark result, fact taken from main.tex:229 and Supp. S8:485 only.
- Scope stated: corel5k
- Weakening or contradicting evidence: corel5k's rare-label categories are R3 without information (S8:485).

**CA-57** (U37; main.tex:235). Verdict: **keep**.
- Claim: "The factorial (PREREG_v4-v6): design. Arms W, W0 and N; caps ...; B60 and B*; each arm tuned on its own ...; settings ...; margins 0.005 MAP@7 and 0.02 rare-tercile recall@7."
- Novelty: procedural. Tier: T1 (design). Registration: registered design. Depends on: independent.
- Support: PREREG_v4-v6.
- Scope stated: -
- Weakening or contradicting evidence: The Santander full-fit 60-tree cells repeat configurations trained earlier (RECONCILED.md B2); B60 and B* select on raw validation MAP@7 (PREREG_v4_factorial.md:52-55), while at c=5 the calibrated default-start W is already within the margin of the calibrated twin (+0.0037, one run).

**CA-58** (U39 s2-s4; main.tex:251). Verdict: **defer**.
- Claim: "The factorial: result. The sentences below fill registered templates (...). \FxKeepVerdict{} \FxInterpUtility{} These verdicts are about configurations, a weight with its start; only Instacart has a twin at the weighted prior (N0)."
- Novelty: registered sentences + framing. Tier: T1 (sealed). Registration: registered sentences. Depends on: sealed.
- Support: C49/C51 (4)/C53; C46 (4) utilities sentence; placement by the C55 draft.
- Scope stated: 'configurations'
- Weakening or contradicting evidence: Printing only these two registered sentences in Section 6 relies on C55, which exists only as a draft (C:/dev/capsel_run_2026-09-24/C55_draft.md; deviations.md:91 reserves the number). Without it C49 (2) and C51 (3) require Section 6 to print the headline, the Instacart sentences and the full rare-label statement. 'only Instacart has a twin at the weighted prior' is true of the factorial; full-data Santander N0 runs exist (Supp. S8:278-282; RECONCILED.md B20).
- Limited wording or note: Framing sentence: keep. File C55 before any sealed result is opened.

**CA-59** (U40 s2; main.tex:253). Verdict: **limit**.
- Claim: "Descriptive, in PREREG_v2's Santander draws: the twin's calibrated rare-tercile recall@7 (0.647 to 0.667) exceeded W0's by 0.007 to 0.040 and W's by 0.033 to 0.053 in every draw; across draws W's and W0's MAP@7 gaps do not overlap, but their rare-label gaps do."
- Novelty: registered result (direction only). Tier: T2 (PREREG_v2_capsel.md:62-63 registers the direction of rare-tercile recall as a secondary). Registration: registered secondary (direction only). Depends on: opened.
- Support: numbers.tex:2861-2874; run1_santander_lgbm.json.
- Scope stated: PREREG_v2's Santander draws
- Weakening or contradicting evidence: The label 'Descriptive' understates; Supp. S8:372 labels these measures 'Not registered (dated 2026-09-21)', contradicting PREREG_v2_capsel.md:62-63 (refutation_claude.md section 2 item 7; ASSETS B-005).
- Limited wording or note: Registered as a direction-only secondary (PREREG_v2), in its Santander draws: ...

**CA-60** (U40 s3; main.tex:253). Verdict: **keep**.
- Claim: "The factorial registered this utility as co-primary after these values had been seen (Table 2)."
- Novelty: procedural disclosure. Tier: n/a. Registration: -. Depends on: independent.
- Support: PREREG_v4_factorial.md:18-20.
- Scope stated: -
- Weakening or contradicting evidence: Full-data rare recall by start at the selected caps was also known (RECONCILED.md B3).

**CA-61** (U40 s4; main.tex:253). Verdict: **keep**.
- Claim: "Registered in PREREG_v1, a different tail test compared ... the twin led by +0.0047 [+0.0034, +0.0062], indeterminate under its margin of 0.005."
- Novelty: registered result. Tier: T1 (opened). Registration: registered result. Depends on: opened.
- Support: santander_tail_utility.json; PREREG_v1.md:96-118.
- Scope stated: 'a different tail test'
- Weakening or contradicting evidence: None.

**CA-62** (U40 s5; main.tex:253). Verdict: **keep**.
- Claim: "Subtracting ln w_j moves the lists toward popular labels, as Theorem 1(c) implies: a registered check (PREREG_v3) measured the mean training prevalence of the inverse's listed labels 1.7% above the twin's on Santander at c = 2, with no slot left for the rarest third, a small effect, since the twin gives that third only 0.06% of its slots."
- Novelty: registered result. Tier: T1 (P1, opened). Registration: registered result. Depends on: opened.
- Support: artifacts/results/regpop/; numbers.tex:2851-2853.
- Scope stated: 'on Santander at c = 2', 'small effect'
- Weakening or contradicting evidence: Instacart c=5 (outside the theorem's domain) shows a large shift (ARP +85%, numbers.tex:2854; case A), reported in the supplement as the addendum requires.

**CA-63** (U41; main.tex:255). Verdict: **limit**.
- Claim: "Recipe. (1) Estimate marginals with an unweighted proper loss first ... (2) For label-specific weights, choose each arm's cap and budget on validation and compare with a twin tuned the same way and calibrated separately under the same protocol. [\FxRecipeRule] (3) Name the start in the verdict and run the weighted arm, and its twin, from the weighted prior too (LightGBM: pass the weight as sample weights, not as scale_pos_weight; XGBoost: the automatic intercept)."
- Novelty: procedural (recommendation). Tier: T1 (rule) + T3. Registration: \FxRecipeRule registered (C46 (5)); the rest unregistered. Depends on: independent.
- Support: C46 (5) (registered rule); PREREG_v2 section 11 qualification; Section 3.
- Scope stated: -
- Weakening or contradicting evidence: Step (3) recommends a twin started at the weighted prior (N0), whose reading is asymmetric: N0 starts ln w_j from its own best constant (N0-N -0.0058; RECONCILED.md B8, D1.6) and on Santander N0 vs W0 is protocol-dependent (Supp. S8:282). At c=5 the default-start W calibrates to 0.8242 against W0's 0.8244, so the start matters only at small caps and uncapped (refutation_claude.md D1.2).
- Limited wording or note: (3) Name the start in the verdict; if a weight is used, run it from the weighted prior too and compare it with the twin at the twin's own selected cap; a twin started at the weighted prior begins ln w_j from its own best constant.

**CA-64** (U42 s2-s3; main.tex:260). Verdict: **keep**.
- Claim: "Realization is studied less: weighting serves one binary decision, imbalance and its corrections distort probabilities, and class-balanced losses raise boosters' thresholded F1. We bound a booster's move from its start by its step budget and read the shift on a list across labels."
- Novelty: positioning. Tier: n/a (literature). Registration: unregistered. Depends on: independent.
- Support: Literature (W1-09).
- Scope stated: -
- Weakening or contradicting evidence: The bound is elementary.

**CA-65** (U43 s2, s4; main.tex:262). Verdict: **keep**.
- Claim: "We ask whether a training weight delivers that shift. ... On Santander's uncapped W the best per-label normalization (min-max, sum or z-score) gives 0.521, between the inverse (0.151) and that calibration (0.784)."
- Novelty: positioning + new measurement. Tier: T3. Registration: unregistered. Depends on: independent.
- Support: numbers.tex:2582; *_ir_normalization.json (dated, unregistered).
- Scope stated: 'Santander's uncapped W'
- Weakening or contradicting evidence: None.

**CA-66** (U44; main.tex:267). Verdict: **keep**.
- Claim: "Scope. The factorial covers seven settings ... In the factorial only Instacart has a twin started at the weighted arm's prior; elsewhere a lead from the weighted prior does not separate the weight from the start. The decision utilities are MAP@7 and rare-tercile recall@7; the pairs test the keep-weight decision, not the best recommender."
- Novelty: limitation. Tier: n/a. Registration: registered sentence (6(e)) + unregistered. Depends on: independent.
- Support: PREREG_v6_factorial.md:91-92 (registered sentence 6(e)).
- Scope stated: -
- Weakening or contradicting evidence: Incomplete: a twin started at the weighted prior itself starts ln w_j from its own best constant, and Instacart's uncapped twin is at its worst cap (RECONCILED.md B8; refutation_claude.md C5); the repeat-purchase baseline's number is absent.
- Limited wording or note: Accompany (do not reword 6(e)): 'A twin started at the weighted prior begins ln w_j away from the best constant of its own loss, as the weighted arm does at the default start (deviation C41 (b)), so W0 against N0 trades one start handicap for the other.'

**CA-67** (U45; main.tex:269). Verdict: **keep**.
- Claim: "Strength of the evidence. Outside the registered analyses each capped pair and each full-data W0 lead is one run. The factorial's draws are row subsamples of one period, not independent windows; each configuration was computed once; ..."
- Novelty: limitation. Tier: n/a. Registration: unregistered. Depends on: independent.
- Support: -
- Scope stated: -
- Weakening or contradicting evidence: Understates stored multi-draw descriptive evidence: per-draw slippage at the selected caps in three settings (Supp. S8:372) and six uncapped draws (P4).

**CA-68** (U46; main.tex:271). Verdict: **limit**.
- Claim: "Registration. Each plan was committed before the results it governs (Table 2), with three exceptions: ... The printed sentences and the abstract's composition follow PREREG_v4-v6 and deviations C45-C55, listed with the released code: C45-C47 were filed while PREREG_v4 trained, before any factorial result had been read, and C48-C55 and PREREG_v6 after the four smaller benchmarks' results and before any other; Section 6 and Supp. S8 print every statement."
- Novelty: procedural (registration claim). Tier: n/a. Registration: registration statement. Depends on: independent.
- Support: deviations.md:81-91; PREREG_v4-v6.
- Scope stated: -
- Weakening or contradicting evidence: C55 is not filed (draft only; deviations.md:91 reserves the number). PREREG_v4 0(iv) is inexact for the Santander full-fit 60-tree cells (RECONCILED.md B2); PREREG_v6 0(iv) omits Santander N0 at c=1, 5 and the test-split values (B5). Registered items not delivered: C46 (6) AUC diagnostic; PREREG_v4 section 5 secondary categories (v7_check/report.md C5); C54 (2) Conclusion slot.
- Limited wording or note: True only once C55 and a correction deviation (B2, B5, C46 (6), S8:372 label) are filed before any sealed result is opened; otherwise name C45-C54 and C56.

**CA-69** (U47 s1; main.tex:276). Verdict: **limit**.
- Claim: "From the default start a booster does not realize the shift its weight promises: uncapped, its scores saturate into ties no per-label map can order; capped, the inverse over-corrects toward prevalence (Theorem 1(c)), a small popularity effect (PREREG_v3)."
- Novelty: new empirical finding (general). Tier: T3 + T1 (R-POP). Registration: unregistered. Depends on: independent.
- Support: As U07 s3.
- Scope stated: 'default start'
- Weakening or contradicting evidence: Generalizes from LightGBM and XGBoost on Santander and Instacart (w up to 8.2 M) to 'a booster': lgbm_default saturates on 4 of 11 MULAN sets; the realized share reaches 0.75 at Santander c=5, partial rather than absent (overclaim (d)).
- Limited wording or note: From LightGBM's default start our boosted rankers did not realize the shift their weight promises: uncapped, 16.6% (Santander) and 19.4% (Instacart) of their scores saturated into ties no per-label map can order; capped, subtracting ln w_j pushed lists toward prevalent labels (Theorem 1(c)), a small effect (PREREG_v3).

**CA-70** (U47 s2; main.tex:276). Verdict: **limit**.
- Claim: "From its weighted prior, which LightGBM reaches when the weight is passed as sample weights, it nearly realizes the shift on Santander."
- Novelty: new empirical finding. Tier: T3. Registration: unregistered. Depends on: independent.
- Support: As U07 s4.
- Scope stated: 'on Santander'
- Weakening or contradicting evidence: Missing the '(single runs)' label the Introduction carries.
- Limited wording or note: Append '(single runs)'.

**CA-71** (U47 s3; main.tex:276). Verdict: **keep**.
- Claim: "Whether the weight pays is decided per configuration, against a twin tuned and calibrated on its own."
- Novelty: procedural (normative). Tier: T1/T2 + T3. Registration: unregistered. Depends on: independent.
- Support: As U06 s4.
- Scope stated: -
- Weakening or contradicting evidence: None.


## 2. Overclaim audit (draft 13, main.tex unless named)

Checked by reading every sentence of main.tex:70-276 and by grep for the risk words (decid*, depends on, cause*,
explain*, replicat*, equivalen*, registered, never, fail*, accounts for, total effect). "Registered" below means the
sentence's words are fixed by a plan or deviation and can be moved (by a dated deviation filed before any sealed result
is opened) or accompanied, not reworded.

### (a) The start phrased causally

| # | where | text | status | action |
|---|---|---|---|---|
| a1 | main.tex:82 | "So whether the shift is realized, and whether subtracting it undoes the weight, depends on where the booster starts and how far it may go" | unregistered; Theorem 1(b) supports a bound, not a dependence of the realized amount | rewrite: "is bounded by where it starts and how far it may go" |
| a2 | main.tex:84 (`\FxInterpStart`, Introduction) | "Whether a class weight pays therefore depends on where the booster starts." (prints only when a P setting also has W at B* in H; C46 (4), C51 (2); Instacart counts only if W0 vs N0 is R2, PREREG_v6 6(c)) | **registered** (deviations.md:82; PREREG_v6_factorial.md:78-85; C54 (1), (3)) | move or accompany only. Accompany it with the B8 sentence in the Limitations (N0 starts ln w_j from its own best constant) and with the cap asymmetry (CA-36, CA-38). Section 6's "These verdicts are about configurations, a weight with its start" (main.tex:251) already accompanies it |
| a3 | main.tex:276 (`\FxInterpStart`, Conclusion) | as a2 | registered (C51 (3); C55 draft (3)) | as a2 |
| a4 | main.tex:71 (`\FxAbstractInterp`) | the start sentence with its conditional second sentence (C50 (a)) | registered | as a2; the abstract has no room to accompany it, so the nearest unregistered abstract sentence (s2) should carry the boundary-condition framing |
| a5 | main.tex:128 | "from there a single-leaf Newton step is ... far above the ln w_j the inverse assumes, and positive-heavy leaves overshoot it further within a few rounds" | unregistered mechanism account; the first step is derived, the "few rounds" overshoot is not measured in the body | label as a sketch ("we expect ... to overshoot") or cite a per-round measurement |
| a6 | main.tex:130 | "The step budget accounts for part of that" | unregistered; attribution from a bound plus single runs | "The step budget bounds part of that" |
| a7 | main.tex:71 | "A booster realizes the promised shift only as far as its start and step budget allow" | unregistered; a bound stated so that it reads as sufficient | see CA-02's limited wording |

Not an issue: main.tex:197 "The fallback decides between takeover and repair" (a deterministic consequence of the
fallback, not the start); main.tex:224 "How a registered comparison decides"; main.tex:82 and 276 "decided per
configuration" (the decision procedure, not a cause).

### (b) A single run called a replication

None in main.tex: "replicat*" has 0 hits. Borderline: main.tex:128 "The XGBoost pair repeats the split." (one XGBoost
run). Suggest "shows the same split". The supplement uses "registered replication" only for PREREG_v2's five draws
(S8:8, 349), "stability replication" for P4's six draws (PREREG_v1's wording, S8:466), and "seed replications" for the
MLP seeds (S8:5, 182). None is a single run. PREREG_v4 bars "replication" for the factorial draws
(PREREG_v4_factorial.md:97); draft 13 complies.

### (c) Within-margin called "equivalence"

None in main.tex. main.tex:114 says "unresolved, not equivalent", and S8:130 and 164 say "which is not equivalence".
Two items remain:
- S8:432 prints the G1a Instacart outcome as "\emph{equivalent}". That is PREREG_v1's registered category word
  (PREREG_v1.md:37; C16), but it conflicts with the Stage 1 terminology rule. Print it as the criterion ("its 90%
  interval inside +/-0.0015, PREREG_v1's registered within-margin category").
- Near misses, where a margin is applied as if it decided a single run:
  - main.tex:155 "calibrated it leads its twin by 0.0058, just over the registered margin";
  - main.tex:155 "leads its twin uncapped by 0.0033, inside the margin".

  Registered categories need at least three draws (PREREG_v2_capsel.md:87-88). Say "(one run)".

### (d) Generalization beyond boosted one-vs-rest top-K

| # | where | text | problem |
|---|---|---|---|
| d1 | main.tex:88 (Contribution 1) | "nothing in it is specific to class weights" | untested: no other intervention is audited (consistency_audit.md:53) |
| d2 | main.tex:118 (Section 3 heading) | "From the Default Start, Trained Rankers Miss the Prediction" | the MLP pairs are trained rankers with near-zero slippage (main.tex:130) |
| d3 | main.tex:276 (Conclusion s1) | "From the default start a booster does not realize the shift its weight promises: uncapped, its scores saturate ..." | "a booster": evidence is LightGBM and XGBoost on two datasets with weights up to 8.2 M; lgbm_default saturates on 4 of 11 MULAN sets (RECONCILED.md D1.5) |
| d4 | S8:216, S8:341 (supplement) | "our runs override it with the per-label base margin"; 13 of 33 booster cells "lose more than predicted" | the MULAN XGBoost cells start at the weighted prior (RECONCILED.md B15), so a default-start count mixes starts |

### (e) The matched-twin comparison treated as a causal decomposition

| # | where | text | action |
|---|---|---|---|
| e1 | main.tex:108 (Definition 1) | "M_0 - M_w" labelled "total effect" | "total gap" (or "the twin's lead"); in the redesign this identity becomes the ranking consequence |
| e2 | main.tex:128 | "(the prediction explains 18% to 23% of the drop over six draws)" | "accounts for" |
| e3 | main.tex:130 | "The step budget accounts for part of that" | as a6 |
| e4 | main.tex:78 (supporting) | "at finite size a weight changes the trees a booster grows, so either arm can lead" | keep. It is the reason the twin is a reference, not a counterfactual (Matrix B CB-02 (b)); say so where slippage is defined |

### (f) "Registered" used as if it meant outcome-blind

| # | where | text | what was known or missing |
|---|---|---|---|
| f1 | main.tex:271 | "C45-C55 ... C48-C55 and PREREG_v6 after the four smaller benchmarks' results and before any other" | C55 is not filed: C:/dev/capsel_run_2026-09-24/C55_draft.md; deviations.md:91 says "C55 is reserved". The same claim is at main.tex:219 (Table 2), S8:485 and S8:494 |
| f2 | main.tex:271 | "Each plan was committed before the results it governs (Table 2), with three exceptions" | a fourth: PREREG_v4 0(iv) is inexact. The Santander full-fit 60-tree cells repeat configurations trained and scored before filing, so W's 60-tree cap (c = 2) and the twin's own-cap choice (c = 5 in 5 of 5 PREREG_v2 draws) were known (RECONCILED.md B2; refutation_claude.md: "inexact") |
| f3 | main.tex:217, 219 (Table 2, "seen before filing") | PREREG_v4: "... the full-data runs of Table 1, earlier benchmark runs"; PREREG_v6: "... earlier sqrt runs" | omits the full-data rare recall by start at the selected caps (B3), the T = 300/600 runs (they are not in Table 1), and the Santander N0 values at c = 1, 2, 5 with their test-split direction (B5) |
| f4 | main.tex:71, 90 | "A registered factorial ...", "A registered decision" | acceptable only if f1-f3 are fixed; nowhere does the paper claim outcome-blindness, and main.tex:253 and 267 disclose what was seen |
| f5 | S8:485 | "Registered in three plans before any of their configurations was trained" | inexact for the Santander 60-tree full-fit cells (f2) |
| f6 (inverse) | main.tex:253; S8:372 | "Descriptive" / "Not registered (dated 2026-09-21)" for P@7, R@7, NDCG@7 and rare-tercile recall of PREREG_v2's draws | under-claims: PREREG_v2_capsel.md:62-63 registers their direction as secondaries (refutation_claude.md section 2 item 7; ASSETS.md B-005). Relabel |

### (g) Counts chosen after the results stated as if pre-specified

| # | where | text | label present? |
|---|---|---|---|
| g1 | main.tex:130 | "in all 8 Santander runs with a twin ... (every slippage interval below zero)" | yes, at the paragraph's end ("these counts were chosen after the results") |
| g2 | main.tex:183 | "as in 4 of the 11 capped runs with a twin"; "raised MAP@7 in only 2 of those 11 runs" | only in the Limitations (main.tex:271); add "(counted after the results)" in place if room |
| g3 | main.tex:173 (Fig. 2 caption) | "no boosted configuration realizes 1 +/- 0.1 of ln w_j; ... the four Santander ones do" | no; the +/-0.1 band is a display threshold set with the values known |
| g4 | main.tex:124 (Fig. 1 caption) | "over six 90% training-row draws slippage ranges from +0.49 to +0.64" | no; computed after the results from the registered P4 file (C41 (q)(i)); P4 registered the share, not the slippage |
| g5 | main.tex:202 | "in our runs that reversed two verdicts" | no; two selected single runs, while the registered PREREG_v2 secondaries show no reversal in 30 of 30 cells (CA-51) |
| g6 | main.tex:195 | "at c <= 1 ... 0.65 to 0.77 against 0.91 to 0.93" | no; the c <= 1 grouping is descriptive. Minor |


## 3. Matrix B: the planned central claim of the redesign

Working central claim (EVIDENCE_PACK A2). Tiers: T1 registered primary; T2 registered secondary or control with its scope; T3 dated, unregistered, single run or descriptive; T4 exploratory. "Opened" = the result is known; "sealed" = PREREG_v4-v6 outputs other than the four opened benchmarks. Scenario wordings are unregistered prose unless marked as a registered form; registered forms are quoted from the plans and deviations, never invented.

| ID | part | evidence status | closable how |
|---|---|---|---|
| CB-01 | (1) existence of slippage | T2 (T4, T5 registered checks) + T3 (values, single runs, per-draw descriptives); all opened | From stored predictions, no training: per-label shares with a bootstrap on the released capped arrays (the T4 inputs); uncapped from the stored float32 margin retrains (Santander S08, Instacart I07; santander_margin.json, instacart_margin.json); per-draw shares from the PREREG_v2 draw arrays at c=2. |
| CB-02 | (2) measurable with a matched twin at score level | theory + T3; opened | (a) wording and presentation now; (b) not closable, state it as a property of the instrument; (c) from stored arrays (twins at c=2 and c=5, N0 at c=1, 2, 5 exist), unregistered T3; (d) margins exist for the uncapped released-configuration retrains only. |
| CB-03a | (3a) start rule as a boundary condition | T2/T3 opened; T1 sealed | Santander uncapped N0 and the N0 draws exist but are DO-NOT-SCORE (U1, U2; BOUNDARY.md section 5) unless the author registers them first; otherwise only the sealed Instacart N0. |
| CB-03b | (3b) step budget as a boundary condition | theory + T3 opened; T1 sealed | Realized share at T=300/600 from the stored S18 arrays (one computation each), unregistered T3; the rare-recall values are stored (print them). |
| CB-04 | (4) Theorem 1 as a step-budget feasibility bound | theory + T1 (opened) | Theory only (W1-07 checks correctness). |
| CB-05a | (5a) ranking consequence: MAP@7 | T1/T2 opened; T1 sealed | Presentation now (cite the per-draw values); factorial after unsealing. |
| CB-05b | (5b) ranking consequence: rare-label recall | T1/T2/T3 opened; T1 sealed | Relabel now (records); factorial categories after unsealing. |
| CB-05c | (5c) ranking consequence: ties and saturation | T1/T2/T3 opened | From the sealed arrays after unsealing (unregistered descriptive); not needed for the claim. |
| CB-05d | (5d) ranking consequence: prevalence order | T1 opened | Wording now. |
| CB-05e | (5e) ranking consequence: within-label order (AUC) | T3 opened; registered diagnostic undelivered | Only from the sealed full-data B* fits after unsealing. |
| CB-06 | (6) the matched-twin audit decides keep or drop per configuration | T1 opened (PREREG_v2); T1 sealed (factorial); T3/T4 | Sealed (factorial verdicts). |
| CB-07a | (7a) remediation: weighted-prior start | T2/T3 opened; T1 sealed | Sealed. |
| CB-07b | (7b) remediation: step budget | T3 opened; T1 sealed | Sealed. |
| CB-07c | (7c) remediation: inverse correction | T1/T2/T3 opened | Nothing to close. |
| CB-07d | (7d) remediation: calibration | T1/T2/T3 opened | Print now (no computation). |

### CB-01 (1) existence of slippage

- Claim: A class weight's population-promised score shift (ln w_j) need not equal the shift a finite boosted learner realizes against its matched twin.
- Existing evidence: Score level: realized share (median over labels of the logit shift over ln w_j, cells inside (0,1)) 0.19-0.75 on the 8 capped Santander runs (LightGBM, XGBoost) and 0.02-0.35 on the 3 capped Instacart runs; uncapped 0.71 on Santander (18 of 24 labels have unsaturated cells) and -1.12 on Instacart (twin_realized_shift.json, twin_realized_shift_uncapped.json; check T4 of the 189925a registration, whose implication rule held, C41 (q)). Saturation 16.6% / 19.4% uncapped; a common weight 11% / 21% (checks T5/T5b). Metric level: +0.529 uncapped (one run), +0.49 to +0.64 over six uncapped draws (P4 file), -0.152 to -0.148 in each of five PREREG_v2 draws at c=2. Counter-case that shows the gap is configuration-dependent: W0 realizes 0.93 on Santander (four runs), 0.82-0.89 on Instacart.
- Status: T2 (T4, T5 registered checks) + T3 (values, single runs, per-draw descriptives); all opened
- Gap: No score-level slippage per label or per cell with an interval; the uncapped measure is censored by float32 saturation (the cells with the largest overshoot are exactly the excluded ones); no score-level value on any draw.
- Closable: From stored predictions, no training: per-label shares with a bootstrap on the released capped arrays (the T4 inputs); uncapped from the stored float32 margin retrains (Santander S08, Instacart I07; santander_margin.json, instacart_margin.json); per-draw shares from the PREREG_v2 draw arrays at c=2. Each is a new unregistered descriptive analysis (T3) that needs the author's approval (U1-U10 stay unscored). The sealed factorial arrays would add per-draw score-level values after unsealing (factorial_analysis.py computes none), unregistered.
- Honest wording, all scenarios S-A to S-E (result-independent): 'In every default-start boosted configuration we measured, the weighted arm's logit shift over its twin fell short of ln w_j under a cap (2-75% realized) and overshot into saturation without one; from the weighted prior it came within 10% on Santander (single runs).'

### CB-02 (2) measurable with a matched twin at score level

- Claim: Given a matched twin, slippage_ij = ln w_j - (f^W_ij - f^N_ij) is measurable per label and row, and its top-K consequence is the gap between the shifted-twin ranking and the weighted ranking.
- Existing evidence: Proposition 1(b) (the shifted twin exists before weighted training); the T4 realized-share computation on 11 capped and 4 uncapped pairs (score level); Definition 1's identity (metric level); metric-level slippage intervals (C41 (o)) and customer-bootstrap check (C41 (q)(ii)).
- Status: theory + T3; opened
- Gap: (a) Draft 13's Definition 1 is metric-level; the score-level quantity appears only as 'realized share' (Table 1, Fig. 2), and on capped Santander runs the two disagree in sign. (b) The twin is a reference, not a counterfactual: 'at finite size a weight changes the trees a booster grows' (main.tex:78), so f^W - f^N mixes the realized shift with tree-structure differences. (c) The reference moves with the twin's cap (Santander twin 0.8184 uncapped vs 0.8277 at c=2) and start (N0-N -0.0058); score-level sensitivity to the choice of twin is unmeasured. (d) float32 censoring.
- Closable: (a) wording and presentation now; (b) not closable, state it as a property of the instrument; (c) from stored arrays (twins at c=2 and c=5, N0 at c=1, 2, 5 exist), unregistered T3; (d) margins exist for the uncapped released-configuration retrains only.
- Honest wording, all scenarios S-A to S-E (result-independent): 'With a matched twin, slippage is the per-label difference between ln w_j and the weighted arm's logit shift over the twin; it is measurable wherever both arms store an unsaturated score.'

### CB-03a (3a) start rule as a boundary condition

- Claim: The start rule (default start vs weighted prior) organizes when slippage and the weight's cost are large; it is a boundary condition, not a cause.
- Existing evidence: T2 opened: PREREG_v2 start control, Santander LightGBM c=2: W is R1 while W0 is R3 with the same weight (run1_santander_lgbm.json). T2 single runs: the Santander full-data W0 contrasts (PREREG_v2_capsel.md:48-49). T3: no saturation from the weighted prior (six runs), realized share 0.93 on Santander, Instacart uncapped W0 lead (dated), Santander N0 at c=1, 2, 5, calibrated W0 cap-invariance (re-aggregation). Sealed T1: factorial W0 vs twin on seven settings, two budgets, two utilities; Instacart N0 (PREREG_v6 2(b)).
- Status: T2/T3 opened; T1 sealed
- Gap: Start and weight are confounded on six of seven factorial settings. The Santander same-start evidence is protocol-dependent (N0-W0 within the margin under deployment, W0 ahead beyond it under test split at c=2 and 5) and N0 carries its own start handicap (N0-N -0.0058). The uncapped W0 leads compare against the twin at its worst cap (Santander twin +0.009 from a cap, Instacart +0.041; W0 flat). At c=5 the default-start W calibrates to 0.8242 against W0's 0.8244, so on calibrated MAP@7 the start matters only at small caps and uncapped; the validation rule picks W's cap on raw MAP@7 (c=2), where calibrated W is weakest among c>=2.
- Closable: Santander uncapped N0 and the N0 draws exist but are DO-NOT-SCORE (U1, U2; BOUNDARY.md section 5) unless the author registers them first; otherwise only the sealed Instacart N0. No other same-start twin before the deadline (E3 cancelled). The cap-asymmetry and cap-invariance facts are stored (T3) and can be printed now.
- Honest wording by outcome scenario:
  - S-A: 'From the weighted prior the weight led its twin on {settings} (registered categories); only on Instacart does a twin started at the same point exist, so elsewhere the lead belongs to the configuration, a weight with its start, not to the weight.' The registered start sentence prints under its condition (C46 (4), C51 (2), PREREG_v6 6(c)).
  - S-B: 'From the weighted prior the weight stayed within the margin of its twin where the margin can be resolved, while from the default start the twin led: the default start marks where the weight's cost appears; no setting shows a gain from the start.' (With R3 unreachable on four benchmarks, the registered start sentence will likely take C46 (4)'s 'otherwise' form, 'led its twin in no setting, and the outcome varied by setting'.)
  - S-C: 'The verdict from the weighted prior varied by setting and draw; the start is one axis along which the keep-or-drop verdict moves.'
  - S-D: 'Even from the weighted prior the twin led in every setting; the start removes saturation (single runs) but does not make the weight pay.'
  - S-E: 'On Instacart a twin also started at the weighted prior matched or beat W0, so the Instacart W0 lead over the default-start twin reflects the shared start, not the weight.' (Registered: the 6(c) clause prints '; on Instacart it {p'}' and Instacart no longer counts toward the 'therefore' sentence.)

### CB-03b (3b) step budget as a boundary condition

- Claim: The step budget T*eta*c organizes when the promised shift is feasible and when the weight's cost appears; it is a boundary condition, not a cause.
- Existing evidence: Theorem 1(b). T3 cap sweep: realized share rises with the budget (Santander 0.19 -> 0.75, Instacart 0.02 -> 0.35); at c<=0.7 every Santander label has ln w_j > 2T*eta*c. T3: T=300/600 at c=2 brings MAP@7 within the margin (+0.0008 / +0.0021) but not rare-tercile recall@7 (0.040 / 0.027 > 0.02; unprinted in the body). T3: at c=5 calibrated W is within the margin of the twin (+0.0037). Sealed T1: B60 vs B* categories.
- Status: theory + T3 opened; T1 sealed
- Gap: The draft's budget axis moves T and c together; no realized share at T=300/600; the rare-label side of the budget is unprinted; the B* selections are sealed.
- Closable: Realized share at T=300/600 from the stored S18 arrays (one computation each), unregistered T3; the rare-recall values are stored (print them). B* vs B60 only after unsealing.
- Honest wording by outcome scenario:
  - S-A: Registered budget sentence (C46 (4)) in whichever form the categories select; unregistered accompaniment: 'On Santander, longer training closed the MAP@7 gap but not the rare-label gap (single runs).'
  - S-B: Budget sentence 'Choosing each arm's cap and training budget on validation did not remove the default-start weight's cost.' if W at B* is H in all settings; accompaniment as S-A.
  - S-C: Budget sentence 'With its cap and training budget chosen on validation, the default-start weight still trailed its twin by more than the margin at the median on {H}, and not on {the others}.'
  - S-D: As S-B.
  - S-E: No change from N0 (the budget sentence reads W at B* and Instacart's default-start cell, C51 (2)).

### CB-04 (4) Theorem 1 as a step-budget feasibility bound

- Claim: Under a leaf-step cap, each arm lies within T*eta*c of its start, so full realization is infeasible where ln w_j > 2T*eta*c (shared start), and subtracting ln w_j orders labels more than T*eta*c apart by prevalence.
- Existing evidence: Proof (Supp. S9). R-POP P1 (T1): the list-level direction holds where the bound binds (Santander c=2; ARP +1.7%). 83% of Santander label pairs beyond T*eta*c at c=0.3; 4 of 11 capped runs with a log-weight spread beyond 4T*eta*c.
- Status: theory + T1 (opened)
- Gap: Necessary, not sufficient: realized shares fall short of 1 where no label is excluded (Santander c=5: 0.75). Vacuous uncapped (the Newton-step overshoot is a separate sketch with no per-round measurement). Elementary: a reviewer may see a restatement of max_delta_step. The Instacart R-POP probe (case A, ARP +85%) is outside the domain and cannot support the theorem.
- Closable: Theory only (W1-07 checks correctness). No data needed.
- Honest wording, all scenarios S-A to S-E (result-independent): 'Theorem 1 tells when full realization is infeasible (ln w_j > 2T*eta*c), not how much is realized.'

### CB-05a (5a) ranking consequence: MAP@7

- Claim: Slippage and the weight have measurable MAP@7 consequences against the twin.
- Existing evidence: T1 opened: PREREG_v2 R1 in three settings at the selected caps (twin ahead by 0.015-0.040); T2: own-cap R1, W0 R3 (Santander LightGBM). T3: single runs elsewhere. Sealed T1: factorial MAP@7 categories.
- Status: T1/T2 opened; T1 sealed
- Gap: The metric-level decomposition (promised shift vs slippage) exists for single runs and per draw at the selected caps (Supp. S8:372) only; it is not shown per configuration in the factorial.
- Closable: Presentation now (cite the per-draw values); factorial after unsealing.
- Honest wording by outcome scenario:
  - S-A: Registered categories (Table 3) and the registered sentences in Supp. S8; body wording: 'the weight's MAP@7 verdict against its twin depends on the configuration'.
  - S-B: 'On MAP@7 the weight never beat its twin; from the weighted prior it stayed within the margin where the margin can be resolved.'
  - S-C: 'On MAP@7 the outcome varied by setting and draw.'
  - S-D: 'On MAP@7 the twin led from both starts.'
  - S-E: As the scenario for W0 vs N on the other settings; N0 enters the category table only.

### CB-05b (5b) ranking consequence: rare-label recall

- Claim: The weight's rare-label consequence (rare-tercile recall@7) is measurable and can diverge from its MAP@7 consequence.
- Existing evidence: T2 (direction only; PREREG_v2_capsel.md:62-63): in every PREREG_v2 Santander draw the twin's calibrated rare-tercile recall@7 (0.647-0.667) exceeds W0's by 0.007-0.040 and W's by 0.033-0.053. T3 full data: uncapped W0 0.627 vs twin 0.147 (the uncapped twin is anomalous: capped twin 0.647); Instacart c=5 twin 0.168 vs W0 0.143; T=300/600 rare gap persists. T1: PREREG_v1 G3a indeterminate (a different test). Sealed T1: factorial co-primary (chosen after the PREREG_v2 values were seen).
- Status: T1/T2/T3 opened; T1 sealed
- Gap: The rare margin 0.02 is about three Santander test positives (coarse); corel5k's rare categories are R3 without information (Supp. S8:485); draft 13 labels the PREREG_v2 values 'Descriptive' and Supp. S8:372 'Not registered', both inconsistent with PREREG_v2_capsel.md:62-63.
- Closable: Relabel now (records); factorial categories after unsealing.
- Honest wording by outcome scenario:
  - S-A: \FxInterpUtility and the S8 rare-label statement print by rule; body: 'Where MAP@7 and rare-label recall disagree, the registered rule needs both.'
  - S-B: If W0 is H on rare recall but not on MAP@7: registered utilities sentence 'On {settings}, from its weighted prior, the weight trailed its twin by more than the margin at the median on rare-tercile recall@7 but not on MAP@7.'
  - S-C: Utilities sentence for the settings where it applies; otherwise no sentence (C46 (4)).
  - S-D: 'The twin led on both utilities from both starts' (if so); no utilities sentence when both are H.
  - S-E: \FxNzeroRare prints in Supp. S8 (PREREG_v6 6(b)); no body change.

### CB-05c (5c) ranking consequence: ties and saturation

- Claim: Uncapped default-start slippage produces scores stored at exactly 1.0 that no per-label map can order.
- Existing evidence: T3: 16.6% / 19.4% of scores at 1.0, at least K per Instacart row; T2: common weight 11% / 21% (T5/T5b); Proposition 2(ii); G1a (T1): a row-dependent stacker orders them on Santander (+0.020, supported) but not usefully on Instacart.
- Status: T1/T2/T3 opened
- Gap: Saturation shares per start in the factorial arms are not computed (factorial_analysis.py computes none).
- Closable: From the sealed arrays after unsealing (unregistered descriptive); not needed for the claim.
- Honest wording, all scenarios S-A to S-E (result-independent): 'From the default start and without a cap, 16.6% (Santander) and 19.4% (Instacart) of the weighted arm's scores were stored at exactly 1.0, ties that no per-label map can order (single runs).'

### CB-05d (5d) ranking consequence: prevalence order

- Claim: Where the step budget binds, subtracting ln w_j pushes lists toward prevalent labels.
- Existing evidence: T1: R-POP P1 on Santander c=2 (ARP +1.7%, the rarest third's slots 0.06% -> 0); Theorem 1(c). Out-of-domain probe: Instacart c=5 case A (ARP +85%).
- Status: T1 opened
- Gap: Small where the theorem binds and large where it does not, so the theorem is not what produces the Instacart effect; its MAP@7 cost is not separated from the rest.
- Closable: Wording now.
- Honest wording, all scenarios S-A to S-E (result-independent): 'A registered check confirms the direction where the bound binds; the effect is small there.'

### CB-05e (5e) ranking consequence: within-label order (AUC)

- Claim: Under a tight budget the weight costs within-label order that no separable map restores.
- Existing evidence: Proposition 2; T3: at c<=1 the Santander weighted arms reach within-label AUC 0.65-0.77 against 0.91-0.93 for their twins and trail by 0.08-0.20 MAP@7 after calibration; at c=5 the AUCs agree.
- Status: T3 opened; registered diagnostic undelivered
- Gap: C46 (6) registers a descriptive within-label AUC of W, W0 and N at their B* selections per prevalence tercile, and of the released Santander pair at c=2; no code implements it on any branch.
- Closable: Only from the sealed full-data B* fits after unsealing. Write and commit the code before unsealing, and record in a deviation that it was not implemented earlier.
- Honest wording by outcome scenario:
  - S-A: Registered descriptive diagnostic prints whatever it shows.
  - S-B: As S-A.
  - S-C: As S-A.
  - S-D: As S-A.
  - S-E: As S-A.

### CB-06 (6) the matched-twin audit decides keep or drop per configuration

- Claim: A per-configuration matched-twin audit under a fixed rule decides whether a weighted configuration is kept.
- Existing evidence: T1 opened: PREREG_v2 R1 in three settings (twin kept at the selected caps, default start) with section 11's W0 qualification (R3). Registered rule C46 (5) filed before any factorial result; applied by C49/C53 after the four benchmark results were opened. T3 configuration-dependence: uncapped W0 leads, c=5 and T=300/600 within the margin. T4: MULAN w=r cells, twin ahead 20, weighted 8, within 27 of 55 (one calibration draw). Sealed T1: factorial keep verdicts.
- Status: T1 opened (PREREG_v2); T1 sealed (factorial); T3/T4
- Gap: 'Decides' is procedural. Verdicts that differ across configurations under a registered rule are shown only for W vs W0 at c=2 until unsealing. The rule keeps the twin when the weight is within the margin (R3), so 'twin kept' is a policy outcome, not evidence of harm; the margin is not noise-derived.
- Closable: Sealed (factorial verdicts).
- Honest wording by outcome scenario:
  - S-A: \FxKeepVerdict: 'from the weighted prior it keeps the weight on {K} and the twin elsewhere' (C53) where rare recall is R2 or R3 there; body: 'the audit keeps the weight only in the configurations where it beat its twin'.
  - S-B: \FxKeepVerdict: 'the rule keeps the twin in every setting' from both starts (R3 keeps the twin); body: 'the audit drops the weight everywhere; from the weighted prior it costs no more than the margin where the margin can be resolved'.
  - S-C: \FxKeepVerdict with K, T and U parts ('..., and it is undecided on {U}'); body: 'the verdict is configuration- and draw-dependent'.
  - S-D: 'the rule keeps the twin in every setting' from both starts.
  - S-E: No verdict change: the keep verdict uses PREREG_v4's twin (PREREG_v6_factorial.md:100-102); N0 adds a category-table row with an en dash in both kept columns.

### CB-07a (7a) remediation: weighted-prior start

- Claim: Starting the weighted arm at its weighted prior is a partial remedy.
- Existing evidence: T2: R3 at Santander LightGBM c=2 (within the margin, not a lead). T3: no saturation, realized share 0.93, the inverse returns 0.814 (> raw twin 0.808). Partial: the twin still leads on rare recall at c=2 (T2 direction); Instacart c=5 twin leads by 0.0163 (T3); against the twin at its own best cap W0 is within the margin (T3). Sealed T1: factorial W0 categories.
- Status: T2/T3 opened; T1 sealed
- Gap: Outside Santander LightGBM c=2, every W0 value is one run; the factorial is the only multi-setting test.
- Closable: Sealed.
- Honest wording by outcome scenario:
  - S-A: 'A remedy under which the weight was kept on {K}.'
  - S-B: 'Removes saturation and most of the shortfall; the weight still does not beat its twin.'
  - S-C: 'Helps on some settings and draws, not others.'
  - S-D: 'Removes saturation but not the cost.'
  - S-E: 'On Instacart the same start helps the unweighted twin as much, so the remedy there is the start, not the weight.'

### CB-07b (7b) remediation: step budget

- Claim: A larger step budget (cap or trees) is a partial remedy.
- Existing evidence: T3: T=300/600 closes MAP@7 to within the margin, not rare recall; c=5 calibrated W within the margin of the twin. Sealed T1: B* categories.
- Status: T3 opened; T1 sealed
- Gap: Single runs; the B* choice is made on raw validation MAP@7 (PREREG_v4_factorial.md:52-55).
- Closable: Sealed.
- Honest wording by outcome scenario:
  - S-A: As the budget sentence selects.
  - S-B: As S-A.
  - S-C: As S-A.
  - S-D: 'Tuning cap and trees did not remove the default-start cost.'
  - S-E: No change.

### CB-07c (7c) remediation: inverse correction

- Claim: Subtracting ln w_j is a partial remedy that works only where the shift was realized.
- Existing evidence: T3: returns 5% of the uncapped Santander loss; lowers MAP@7 in 9 of 11 capped runs (counts after the results); from W0 it returns 0.814, above the raw twin. T2: the registered T4 implication (the inverse pays only above a realized share of one half) held. T1: R-POP, the inverse moves lists toward prevalent labels.
- Status: T1/T2/T3 opened
- Gap: None material for 'partial'.
- Closable: Nothing to close.
- Honest wording, all scenarios S-A to S-E (result-independent): 'Subtracting ln w_j returned 5% of the uncapped Santander loss and lowered MAP@7 in 9 of 11 capped runs (counted after the results); it helps only where the shift was realized, as from the weighted prior.'

### CB-07d (7d) remediation: calibration

- Claim: Post-hoc calibration applied to both arms repairs part of the slippage and never the within-label order.
- Existing evidence: T3: per-label isotonic lifts uncapped W 0.117 -> 0.784 against the twin's 0.819. T2 (registered, unprinted): calibration interaction +0.0145 to +0.0366 in all 30 PREREG_v2 draw x protocol cells, and the raw twin beats the calibrated W in all 30 (W_cal - N_raw -0.0347 to -0.0083). T1 (G1a, unprinted in the body): a row-dependent stacker gains +0.020 over a matched separable model on Santander (supported); on Instacart it met PREREG_v1's registered within-margin criterion. Proposition 2. T3: the fallback choice (prior vs pass-through) decides takeover.
- Status: T1/T2/T3 opened
- Gap: The strongest evidence (registered PREREG_v2 secondaries, G1a) is not in the body.
- Closable: Print now (no computation).
- Honest wording, all scenarios S-A to S-E (result-independent): 'Calibrated alike, the weighted arm gains more from calibration than its twin in every draw, yet the uncalibrated twin still beats it at the selected caps.'


## 4. Claims that depend on the sealed results

Every sentence below prints a registered form chosen by the categories (C45 predicates: R1/R4 "trailed its twin in
every draw"; R3 "stayed within the margin of its twin in every draw"; R2 "led its twin in every draw"; R5 by sign;
incomplete "was analysed in too few draws"; deviations.md:81). The forms are quoted from the registrations. None is new
wording. The [FX] text in `fx_text.tex` is a length placeholder of one hypothetical outcome, not a result.

### 4.1 Where each result-dependent sentence prints in draft 13

| macro | prints at | rule that fixes the words | rule that fixes the place |
|---|---|---|---|
| `\FxAbstractInterp` | main.tex:71 | C46 (4) budget + start sentences joined by "On MAP@7," (C50 (a)); PREREG_v6 6(c); C54 (1) | C50 (a) |
| `\FxAbstractOverride` | main.tex:71 | PREREG_v4 section 6 override in C45's form | C50 (b) (only for W0 R2 at B60 and not at B*) |
| `\FxKeepVerdict` | main.tex:71, 251, 276 | C49 (1), C50 gloss, C51 (4), C53 | C49 (1), C51 (3) |
| `\FxAbstractMild` / `\FxAbstractPointer` | main.tex:71 | PREREG_v6 6(d); C50 (d) | PREREG_v6 6(d), C54 (2). **Gap:** the moved 6(d) sentence has no Conclusion slot |
| `\FxInterpBudget`, `\FxInterpStart` | main.tex:84 (Introduction); `\FxInterpStart` also main.tex:276 | C46 (4), C47 (5), C51 (2), PREREG_v6 6(c), C54 (1) | C54 (3); C55 draft (3) for the Conclusion |
| `\FxInterpUtility` | main.tex:251 | C46 (4) utilities | **C55 draft (2) only**; C54 (3) puts the interpretive sentences in the Introduction |
| `\FxRecipeRule` | main.tex:255 | C46 (5) (fixed text, outcome-independent) | - |
| `\nFxThesis`, rare-label statement, Instacart sentences, N0 sentences, milder-weight sentences | Supp. S8:495-500 | PREREG_v4 section 6 + C45, C48; PREREG_v5 section 6; PREREG_v6 6(a), 6(b) | **C55 draft (2) only**; filed rules C49 (2), C51 (3) put the headline, Instacart and full rare-label statements in Section 6 |
| Table 3 (categories, kept arms), Fig. 3 (draws), Supp. Tables S-F to S-I | main.tex:228-249; Supp. | C51 (4), C54 (4), C46 (3) | C55 draft (1) |

**Before any sealed result is opened**, four records must exist:
- C55 must be filed. Otherwise draft 13's placement violates C49 (2) and C51 (3).
- C54 (2)'s Conclusion slot for the moved 6(d) sentence must be added.
- The C46 (6) AUC diagnostic must be implemented, or recorded as not delivered.
- The S8:372 label and B2/B5 need a correction deviation.

### 4.2 Registered forms by outcome scenario (EVIDENCE_PACK A5)

Budget sentence (C46 (4), C47 (5)). It reads W at B*, and the Instacart default-start cell of PREREG_v5 counts as W at
B* (C51 (2)). The scenarios S-A to S-E are defined on W0, so the budget form follows from W:
- all H (S-B and S-D, where the twin leads from the default start): "Choosing each arm's cap and training budget on
  validation did not remove the default-start weight's cost."
- none H: "With its cap and training budget chosen on validation, the default-start weight trailed its twin by more
  than the margin at the median in no setting, so its cost at 60 trees depends on the budget."
- mixed (S-C): "With its cap and training budget chosen on validation, the default-start weight still trailed its twin
  by more than the margin at the median on {H settings}, and not on {the others}." C47 (5)'s incomplete clauses are
  appended where they apply.

Start sentence (C46 (4), C47 (5), PREREG_v6 6(c), C54 (1)):

| scenario | first sentence | Instacart clause (only if Instacart is in P) | "Whether a class weight pays therefore depends on where the booster starts." |
|---|---|---|---|
| S-A (W0 R2 on several settings) | "From its weighted prior the weight led its twin on {P settings}." | "; on Instacart it {p'}" (e.g. "led a twin also started at that prior in every draw") | prints if W at B* is H on at least one P setting; Instacart counts only if W0 vs N0 is R2 |
| S-B (W0 within the margin everywhere, twin leads from default) | "From its weighted prior the weight neither led nor trailed its twin by more than the margin in any setting." only if all seven are E. Because R3 is rarely reachable on the four benchmarks (C46 (3)), the likelier form is "From its weighted prior the weight led its twin in no setting, and the outcome varied by setting." | - | does not print |
| S-C (mixed) | "From its weighted prior the weight led its twin on {P settings}." if any P; else "... led its twin in no setting, and the outcome varied by setting." | as S-A if Instacart is in P | as S-A |
| S-D (twin leads everywhere, both starts) | "Even from its weighted prior the weight trailed its twin by more than the margin at the median in every setting." | - | does not print |
| S-E (N0 ties or beats W0 on Instacart) | as the other settings dictate | "; on Instacart it stayed within the margin of a twin also started at that prior in every draw" / "trailed a twin also started at that prior in every draw" / "trailed or led a twin also started at that prior depending on the draw" | Instacart does not count toward the condition (PREREG_v6 6(c) second bullet); prints only if another P setting has W at B* in H |

Utilities sentence (C46 (4); `\FxInterpUtility`):
- for settings where W0 is H on rare recall but not on MAP@7: "On {settings}, from its weighted prior, the weight
  trailed its twin by more than the margin at the median on rare-tercile recall@7 but not on MAP@7.";
- the converse sentence for the opposite pattern;
- otherwise nothing.

The first form is the one consistent with PREREG_v2's opened rare-recall pattern at c = 2 (T2, direction only);
whether it prints under any scenario is sealed.

Keep-weight sentence (C51 (4), C53): "Under the registered rule (lead on MAP@7 or rare-label recall, and lead or stay
within the margin on the other), from the default start the rule keeps {X}; from the weighted prior it keeps {Y}." Each
of X and Y takes one of these forms:
- "the twin in every setting";
- "the weight in every setting";
- "the weight on {K} and the twin elsewhere";
- "the weight on {K} and the twin on {T}, and it is undecided on {U}" (empty parts left out);
- "is undecided in every setting".

By scenario:
- S-A: Y names K where W0 is R2 on one utility and R2/R3 on the other.
- S-B and S-D: X = Y = "the twin in every setting", because R3 keeps the twin.
- S-C: may carry U.
- S-E: no change. The verdict uses PREREG_v4's twin (PREREG_v6_factorial.md:100-102), and N0 fills only a category-table
  row with en dashes in both kept columns.

Milder weight (PREREG_v6 6(d), 6(a)):
- If every Wh/W0h verdict is decided and equals W/W0's, the abstract prints "The milder weight sqrt(n_neg/n_pos), run on
  five of these settings, gave the same verdicts there."
- Otherwise it prints "With the milder weight sqrt(n_neg/n_pos) (five settings), from the default start the rule keeps
  {X}; from the weighted prior it keeps {Y}."
- If the abstract exceeds 250 words, C50 (d)'s "Every primary factorial comparison is tabulated in the paper." prints
  instead, and the moved sentence goes to the Conclusion (C54 (2)).

### 4.3 Unregistered sentences whose reading changes with the outcome (author re-reads after unsealing; none needs rewording now)
- main.tex:155 and Table 1, the uncapped W0 leads (single runs). Under S-D or S-E they will sit beside a registered
  result that points the other way. Print the cap asymmetry now (CA-36, CA-38) so that no sentence has to change later.
- main.tex:255, Recipe (3). Under S-E, "run ... its twin, from the weighted prior too" is the comparison that removed
  the Instacart lead. The limited wording of CA-63 is correct under all five scenarios.
- main.tex:251, "These verdicts are about configurations, a weight with its start". Correct under all five.
- Title question "Does a Class Weight Pay?". Answered "no" in every setting under S-D, and "only in configuration K"
  under S-A. Both stay consistent with the title.

## 5. Top 5 claim-evidence gaps, ranked by reviewer damage

1. **The start story against its own controls (fix: wording + presentation; no new evidence needed).** "Framing against the
   paper's own controls" is the reject reason recorded for the 2026-09-24 blind panel (session record; not re-read
   here), and draft 13 gives reviewers the pieces to repeat it:
   - The body's uncapped W0 leads are against the twin at its worst cap: calibrated W0 is flat across caps, the twin
     gains 0.009 (Santander) and 0.041 (Instacart) from a cap, and the pair stays within the margin at c = 1, 2, 5
     (capsel_extra.json; instacart_start_control*.json).
   - The only non-Instacart same-start evidence reverses its reading with the protocol (S8:282).
   - N0 carries its own start handicap (N0 - N -0.0058).
   - At c = 5 the default-start W already equals W0 once calibrated (0.8242 vs 0.8244).

   Fix:
   - rewrite main.tex:82 (a1);
   - add the B8 sentence (with the cap asymmetry) beside the registered 6(e) sentence in the Limitations;
   - print the twin's own-cap values in Table 1 or its caption;
   - keep the registered start sentence verbatim but never lean on it elsewhere.
2. **Slippage has two definitions with opposite signs (fix: wording + presentation; optional unregistered T3
   evidence).**
   - Definition 1 is metric-level. The redesign's is score-level. On every capped Santander run they disagree in sign
     (metric -0.217 to -0.026; score-level realized share 0.19-0.75).
   - "Capped, the weight costs less than the shifted twin predicts" becomes "the weight realizes only a fifth to
     three quarters of its promised shift" under the new definition.
   - Uncapped, the score-level measure excludes the saturated cells (18 of 24 Santander labels usable; Instacart
     median -1.12).

   Fix:
   - define slippage at score level;
   - keep the identity as the ranking consequence;
   - report the realized share as the score-level summary with its censoring stated.

   Uncapped score-level values can come from the stored margin retrains (S08, I07) without training. That would be a
   new unregistered analysis and needs the author's approval.
3. **Mechanism claims rest on single runs while multi-draw evidence sits unused (fix: presentation; the evidence is
   already scored).** Reviewers' most frequent quality complaint is "single runs behind the deciding differences"
   (C41 (n)). Three scored results would answer it:
   - the per-draw slippage at the selected caps: Santander LightGBM -0.152 to -0.148 in every draw, XGBoost -0.150 to
     -0.146 (S8:372);
   - the six uncapped draws;
   - the registered PREREG_v2 secondaries: interaction +0.0145 to +0.0366, and the raw twin beating the calibrated W in
     30 of 30 cells.

   The body cites none of them. The same draws also carry weakening facts the body should state:
   - the test-split direction of the start control (W0 ahead in four of five draws);
   - the Instacart c = 5 slippage, whose sign flips between the full data and the draws.
4. **Registration statements that a checking reviewer can falsify (fix: records before unsealing, then wording).**
   - C55 is cited as filed in four places but does not exist in deviations.md.
   - Table 2's "seen before filing" omits the known Santander 60-tree configurations (B2), the full-data rare recall by
     start (B3) and the Santander N0 values (B5).
   - C46 (6) (a registered diagnostic) has no code.
   - C54 (2)'s Conclusion slot is missing.
   - S8:372 calls registered direction-only secondaries "Not registered".
   - The main text calls the same PREREG_v2 rare-recall values "Descriptive".

   Each is small, but together they undercut the paper's strongest asset, its registration record.
5. **Scope and practical significance (fix: wording + presentation).**
   - The Conclusion's "a booster ... saturates" generalizes past the evidence (d3).
   - Contribution 1's "nothing in it is specific to class weights" is untested (d1).
   - The Section 3 heading "Trained Rankers" is contradicted by the MLP pairs (d2).
   - The Instacart repeat-purchase baseline (0.303, above every model) appears only in Section 5. EVIDENCE_PACK A4.7
     asks for it in a table or caption and in the Limitations.
   - The 0.005 margin is admitted not to be noise-derived (main.tex:224) but is still used for single runs ("just over
     the registered margin", main.tex:155).

## 6. Verification of the earlier matrix (docs/ecir_claim_matrix_2026-09-16.md)

| earlier claim | status in draft 13 | verdict now |
|---|---|---|
| A: trained learners do not deliver the promised shift | Scope has narrowed. W0 nearly delivers it on Santander (share 0.93). "six independent train-row draws" is wrong: the draws share about 81% of rows (C41 (q)) | keep only "from the default start"; drop "independent" |
| B: cap bound, prevalence order | Now Theorem 1 and Contribution 2; R-POP (T1) added the list-level check | keep as a feasibility bound (CB-04) |
| C: stacker orders saturated cells (G1a supported on Santander) | Absent from the body (Supp. S8:430-432 only); the Instacart result is the registered within-margin category | unused T1 evidence for CB-07d; one clause in Section 5 if room |
| D: prior vs identity fallback | Kept (main.tex:197) | keep |
| E: "under a matched cap the unweighted twin is never behind" | **No longer true as stated.** W0 leads its uncapped twin (Santander +0.0058, Instacart +0.0253; T2/T3); MULAN w = r cells have the weighted arm ahead in 8 of 55 (T4). "raw-vs-raw favours the twin in all 11 cells" still holds for the capped default-start point estimates (twin_realized_shift.json) | limit to "from the default start, at the same cap" |
| F: collapse on public benchmarks | Out of the body; the MULAN XGBoost cells are weighted-prior starts (B15), so the 13-of-33 count mixes starts | supplement only, with B15's correction |
| G: pre-registration and deviation record | Now PREREG_v1-v6, C1-C54, C56; C55 not filed; B2 and B5 inexact | keep, after the correction deviation |

## 7. Notes on the inputs
- The sentence guide gives the ID U10 to two units: Contribution 3 (units, p. 3) and the first paragraph of Section 2.
  U29 is not used. Matrix A cites "U10 (Contributions)" for the first.
- The guide's sentences for `\Fx...` slots print a hypothetical fill (for example U07 s6-s8, U39 s3, U47 s4-s6). They
  are not results, and this report treats them as placeholders.
- ANCHORS.md (W0-04) was absent when this report was written; registrations are cited by file:line.

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_02_boundary/BOUNDARY.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/EVIDENCE_PACK.md (Part A; Part B was "pending")
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_03_assets/ASSETS.md (section "Evidence draft 13 does not use", tails)
- C:/dev/oss-d13/publications/ecir/main.tex (all 282 lines)
- C:/dev/oss-d13/publications/ecir/fx_text.tex (all)
- C:/dev/oss-d13/publications/ecir/supplement_extra.tex:278-284, 372, 485, 487-500 (and grep for headings, replication, equivalence, G1a)
- C:/dev/oss-d13/publications/ecir/supplement.tex (grep only: \Fx, replication)
- C:/dev/oss-d13/publications/shared/figures/numbers.tex (the macros main.tex uses, plus start-control, draw-slippage and R-POP macros); fig_configmap_ecir.json (head)
- C:/dev/capsel_run_2026-09-24/briefing_2026-09-26/units_1.json to units_4.json
- C:/dev/odds-shift-slippage/prereg/PREREG_v1.md, PREREG_v2_capsel.md, PREREG_v3_rpop.md, PREREG_v3_rpop_ADDENDUM_instacart.md, PREREG_v4_factorial.md, PREREG_v5_factorial.md, PREREG_v6_factorial.md (all in full)
- C:/dev/odds-shift-slippage/prereg/deviations.md: C24, C25, C41, C43-C54, C56 in full; the other rows by their first 200 characters
- C:/dev/capsel_run_2026-09-24/C55_draft.md; C:/dev/capsel_run_2026-09-24/v7_check/report.md:1-30, 95-105
- C:/dev/capsel_run_2026-09-24/run1_santander_lgbm.json (decision, summary_A, summary_W0, experiment_B_and_own_cap, full_data_reference, draws), run1_santander_xgb.json (draws, decision)
- C:/dev/odds-shift-slippage/artifacts/results/canonical/capsel_extra.json, instacart_start_control.json, instacart_start_control_c5.json, instacart_capsel_draws.json, twin_realized_shift.json, twin_realized_shift_uncapped.json, santander_margin.json (keys only)
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_inventory/RECONCILED.md:1-162, 523-600, 716-765
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_inventory/refutation_claude.md (all)
- C:/dev/capsel_run_2026-09-24/panel_2026-09-25/consistency_audit.md (all)
- C:/dev/odds-shift-slippage/docs/ecir_claim_matrix_2026-09-16.md (all)
- C:/dev/odds-shift-slippage/code/factorial_analysis.py and scripts/make_factorial_display.py (grep for slippage, realized share, saturation, AUC); `git grep` on branches fx-analysis, c54code, c49code, v6code, d13, factorial for a C46 (6) implementation

## Sources NOT read
- C:/dev/capsel_run_2026-09-24/panel_2026-09-25/XY_compare.md: NOT ACCESSED (time; consistency_audit.md covered the claim checks of that panel)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_04_prereg/ANCHORS.md: NOT ACCESSED (does not exist)
- supplement_extra.tex outside the lines listed, and supplement.tex beyond grep: NOT ACCESSED (only used to locate where supplementary evidence sits)
- Mock PDFs main_v6same.pdf and main_v6diff.pdf: NOT ACCESSED (the guide's units carry their text)
- deviations.md rows C1-C23, C26-C40, C42 beyond their first 200 characters: NOT ACCESSED
- RECONCILED.md sections A2 and C (coverage and run decisions): NOT ACCESSED (not needed for claims)
- Every sealed path (below): NOT ACCESSED by rule

## Forbidden areas
None was opened, listed, grepped, hashed or previewed:
- `fx_results/`, `fx_display_real_partial/`, `fx_logs/`;
- the Drive `eb_results/factorial/`;
- any `*factorial*` experiment folder;
- workstation A.

The grep for generated factorial display files was a name-only `ls` of `C:/dev/oss-d13/publications/shared/figures/`
(allowed, A6). It found no `factorial_numbers.tex`, `tab_factorial_*` or `fig_factorial_*` file, so no build of draft 13
prints sealed values. The four opened benchmark facts were taken only from main.tex:229 and supplement_extra.tex:485.
No U1-U10 asset was touched. The helper scripts that assembled this report live in this session's scratchpad and read
only the files listed above.

## Confidence
High for Matrix A and the overclaim audit: every row cites main.tex:line, a macro line or a result-file key that I
opened, and the weakening numbers were read from canonical JSON or PREREG_v2 files. Medium for Matrix B's "closable"
column: it depends on author decisions (whether to run new unregistered analyses of stored arrays) and on the Theory
Auditor's ruling on the score-level definition.

## Biggest concern
The redesign wants the start rule as a boundary condition. The stored evidence supports that reading better than the
draft's own sentences do, because three routes each remove the calibrated MAP@7 cost on Santander in single runs: the
weighted-prior start, a larger cap (c = 5) and longer training. But one registered sentence still says "therefore
depends on where the booster starts" (C46 (4)), and it will print under exactly the outcomes (S-A, S-C) in which a
reviewer is most tempted to read it causally. It cannot be reworded after the results are opened. Before any sealed
result is opened, the author should decide one of two things:
- file a dated deviation that moves the sentence to the supplement, or accompanies it in place with the cap-asymmetry
  and N0-handicap facts;
- or accept it as printed, with the Limitations carrying those facts.

The same filing window must also close C55 and the other undelivered registered items. Otherwise the paper's
registration statements (main.tex:219, 271; S8:485) become false at the moment the sealed results are opened.

