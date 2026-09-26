# W3-19 Regression Guard: REGRESSION.md

Agent W3-19, Stage 1, Wave 3, written 2026-09-26. Read-only. **Header: no sealed content was exposed while this report was prepared. No incident file was written.** I did not open any Wave 3 reviewer, comparator or adversarial folder, and not the blind key.

Abbreviations:
- **PH** = `fable_stage1/agents/w2_13_phenomenon/P.md` (phenomenon-first candidate).
- **DG** = `fable_stage1/agents/w2_14_diagnostic/P.md` (diagnostic-method-first candidate).
- **MC** = `fable_stage1/agents/w2_15_mechanism/P.md` (mechanism-first candidate).
- **AN** = `fable_stage1/agents/w0_04_prereg/ANCHORS.md` (73 anchors). **CL** = `w1_06_claim_evidence/CLAIMS.md`. **TH** = `w1_07_theory/THEORY.md`. **ST** = `w1_08_experiment_stats/STATS.md`. **FG** = `w1_11_figures/FIGURES.md`. **EP** = `packs/EVIDENCE_PACK.md`.
- **E27** = `C:/dev/odds-shift-slippage/publications/ecir/main.tex` (the 09-24 filed print of the PREREG_v2 fills). **FXT** = `C:/dev/oss-d13/publications/ecir/fx_text.tex`.
- **DEV** = `C:/dev/odds-shift-slippage/prereg/deviations.md`; **V1..V6** = `prereg/PREREG_v1.md` .. `PREREG_v6_factorial.md`; **ADD** = `prereg/PREREG_v3_rpop_ADDENDUM_instacart.md`.
- **CASE** = `docs/ecir_capsel_case_sentences.md`; **HAND** = `docs/ecir_capsel_hand_wording.md`; **FCS** = `code/fill_case_sentences.py` (all in the development repo).
- All `fable_stage1` paths are under `C:/dev/capsel_run_2026-09-24/`.

---

## 0. Summary on one screen

| | PH | DG | MC |
|---|---|---|---|
| Anchors OK | 56 | 58 | 61 |
| MOVED (clause named, clause exists or is newly proposed) | 15 | 14 | 12 |
| REWORDED (registered wording not preserved) | 2 (V2-04, V2-05) | 1 (V2-04) | 0 |
| MISSING | 0 | 0 | 0 |
| Content partial (inside OK) | 1 (T-06) | 0 | 0 |
| Numbers checked: VERIFIED / WRONG / UNVERIFIED | 43 / 2 / 2 | 33 / 0 / 1 | 29 / 1 / 1 |
| Scope violations | 5 | 7 | 4 |
| Terminology violations | 2 | 4 | 5 |
| **Verdict** | **PASS WITH FIXES** | **PASS WITH FIXES** | **PASS WITH FIXES** |

No candidate drops a registered sentence, and every move names a deviation clause. MC is the cleanest on registrations: it restores the PREREG_v2 section 11-12 sentences verbatim in the body and needs no REWORDED fix. PH and DG each print a registered Recipe verdict in a form that is not the printed one. All three carry banned outcome words or counterfactual start phrasing in their pre-written scenario readings.

**Top 5 regressions (all candidates together):**
1. **The registered Recipe (2) verdict (V2-04/V2-05) is not in its printed form in two candidates.** PH:137 paraphrases it; DG:96 uses CASE:55's older table text ("at both selected caps with a twin") instead of the form actually printed on 09-24 (E27:229; FCS:73: "in every draw of every setting"). The project records themselves disagree (CASE:55 vs FCS:73), so C59 must say which form is restored.
2. **Banned outcome words and counterfactual start phrasing in the pre-written factorial readings.** PREREG_v4 section 6 bans "never", and "fails" without "from the default start", for any outcome (V4:96-97). PH:233 prints "yet it never led"; MC:121 "was never kept"; MC:123 and MC:209 "fails to shift scores"; DG:187 (commentary) "fails at scale, which confirms". PH:233, PH:235 and MC:209 also read the W0-vs-N contrast as an intervention on the start ("removing the start's part of slippage did not make the weight pay"), although start and weight are confounded on 6 of 7 settings.
3. **All three would file the correction deviation's item K5 as drafted, and that item is false.** AN:316 (K5) says the MULAN XGBoost sqrt(r) cells started "at that weighted prior" under XGBoost 3.2.0. TH:394-403 (finding F3) shows the 3.2.0 intercept equals the weighted prior only for w = n-/n+, so PREREG_v6:30-31 stays true and K5 must be dropped. PH adds K26 and MC relabels the fix as K11 (MC:289), but neither removes K5; DG takes "K1-K24" whole (DG:198).
4. **Scope and number errors in the statistics claims.** PH:154 "fixed-model intervals are two to five times narrower than the spread across training draws where both were measured" is false as stated (Instacart 0.4x, the W0 control 1.2x, XGBoost test split 0.7x; ST:14-21, :128-135). DG:107 ("narrower than training variation") and MC:135 ("on Santander ... about five times", which holds for LightGBM only) overgeneralize the same fact. PH:126 says "every fit to 600 trees", but XGBoost runs to 300 (V4:45). The calibration-interaction upper bound is printed as +0.034 (PH:117) or +0.0339 (DG:84) next to a two-protocol "30 of 30" clause, although two audits disagree (+0.0339 in ST:59, +0.0366 in CL:35, :520, :949).
5. **Theorem renaming and terminology maps.** DG and MC rename Theorem 1 as Proposition 2 / Corollary 1 (MC adds Lemma 1). But ADD:12-16 and ADD:58 (anchor V3-02) must be "stated wherever an Instacart number appears" in words that name "Theorem 1(c)". Both file the name map in C55, the factorial deviation (DG:201 (6); MC:290 (7)), not in C59, which covers opened registrations. MC has no reader-visible map. MC also has no map for the sign-flipping redefinition of "slippage" from metric to score level; PH (C58 K25, PH:298) and DG (Supp. map, DG:152) do. "Proposition 2" also changes referent from draft 13's separable-maps result to the bound.

Also for the integrator:
- PH and DG do not address the known false-clause defect of the registered none-H budget sentence (AN:254 D9, R22). PH's pre-written none-H reading repeats that false inference (PH:238). MC lists a pre-opening form fix (MC:236, :290 (8), :305).
- DG overreaches on remedies. Contribution 3, P2.5 and its S-D readings (DG:14, :64, :187) present every remediation candidate as audited "at scale". In the factorial, only the start, the budget and the milder weight are configurations.

---

## 1. Anchor coverage (all 73 anchors)

Class legend:
- **OK**: printed where the registrations require, or free.
- **MOVED**: printed elsewhere under a named deviation clause (I checked that the clause is in AN section 4.2/4.3/4.5 or is newly proposed).
- **REWORDED**: printed, but not in its registered words.
- **MISSING**: printed nowhere.
- **OK\***: placed correctly, but the content is partial or the placement needs a fix listed in section 8.

Clause provenance:
- **Existing proposals in AN.** C55 (1a)-(1g), (2), (3), (4), (5) and the "mapping (new)" row are proposed in AN:290-304. C59's items are the general proposal at AN:349-376. C58 K1-K24 are at AN:310-335.
- **Newly proposed by the candidates.**
  - PH: C55 (6) (optional factorial slippage diagnostic, cf. FG section 3.4), C55 (7) (Recipe map), C58 K25 (terminology) and K26 (XGBoost intercept).
  - DG: C55 (6) (naming map).
  - MC: C55 (6) (optional diagnostic), C55 (7) (structure and theorem map), C55 (8) (C46 (6) record, K20 timing, and the none-H form fix).
  - C59 letter items (a)-(h) are each candidate's own itemization of AN section 4.5.

| ID | PH | DG | MC |
|---|---|---|---|
| AB-01 | abstract tail after opening L/S/M (PH:60) — OK | abstract after F4 (DG:21) — OK | P0.6 (MC:54) — OK |
| AB-02 | inside AB-01, IN-02 (P1.5), CO-01 (P10.2), under its condition (PH:60, :77, :162) — OK | P0.5, P1.5, P10.2 (DG:21, :55, :112) — OK | P0.6, P1.3, P10.2 (MC:54, :65, :141) — OK |
| AB-03 | abstract (PH:60) — OK | abstract (DG:21) — OK | P0.7 (MC:55) — OK |
| AB-04 | abstract, P6.5, P10.2 (PH:60, :127, :162) — OK | abstract, P6.4, P10.2 (DG:21, :91, :112) — OK | P0.8, P6.2, P10.2 (MC:56, :114, :141) — OK |
| AB-05 | abstract, or the Conclusion slot (PH:54, :162) — OK (code owed) | abstract, or `\FxConclMild` (DG:24, :112) — OK (code owed) | P0.9, or P10.3 (MC:57, :142) — OK (code owed) |
| AB-06 | abstract; true because Table 2 is in the body — OK | same — OK | same — OK |
| AB-07 | three openings (133/105/82 words) + gate (PH:54) — OK | shortening order F3→F1 + gate (DG:24) — OK | two openings + gate (MC:50-58) — OK |
| AB-08 | not triggered — OK | not triggered — OK | not triggered (MC:234) — OK |
| AB-09 | new title proposed (PH:25, :302) — OK\* (EasyChair update; reopens the author's "title T2" decision, EP:30) | title kept — OK | title kept — OK |
| IN-01 | P1.5, directly before the Contributions (PH:73) — OK | P1.5 and P10.2 (DG:55, :112) — OK | P1.3, directly before the list (MC:65) — OK |
| IN-02 | P1.5, P10.2 — OK | P1.5, P10.2 — OK | P1.3, P10.2 — OK |
| IN-03 | §6 P6.5 — MOVED (C55 (2)-(3), AN:300) | §6 P6.4 and Conclusion; leaves the Introduction — MOVED (C55 (3)) | §6 P6.2 — MOVED (C55 (2)-(3)) |
| S6-01 | §6 P6.2 — OK | §6 P6.1 — OK | §5 P5.4 — OK (C46 (2) says only "where the categories are defined", DEV:82; C55 (7) records §5) |
| S6-02 | P6.2, with PREREG_v5's bookmarks clause — OK | P6.1 and P6.3 — OK | P5.5 — OK |
| S6-03 | pointer and S-I; C55 (1f) — OK | pointer and S-I; C55 (1) — OK | pointer in P6.2 and S-I; C55 (1f) — OK |
| S6-04 | Table 2 (numeric, W/W0/N marks, sign-specific R5, (k), W0-vs-N0 row) — MOVED (form, C55 (1a)-(1g); PH:260) | Table 2 — MOVED (form, C55 (1); DG:201) | Table 2 — MOVED (form, C55 (1a)-(1g); MC:244) |
| S6-05 | S8 — MOVED (C55 (2)) | S8 — MOVED (C55 (2)) | S8 — MOVED (C55 (2)) |
| S6-06 | S8, label corrected to "PREREG_v4 section 6, C45" — MOVED (C55 (2)) | same — MOVED | S8 — MOVED |
| S6-07 | S8 (needs the Instacart W merge) — MOVED (C55 (2)) | same — MOVED | same — MOVED |
| S6-08 | S8 — MOVED (C55 (2)) | S8 — MOVED | S8 — MOVED |
| S6-09 | S8 — MOVED (C55 (2)) | S8 — MOVED | S8 — MOVED |
| S6-10 | S8 — MOVED (C55 (2)) | S8 — MOVED | S8 — MOVED |
| S6-11 | Supp. S-H — OK | Supp. — OK | Supp. S-H — OK |
| S6-12 | Recipe (2), now in §7 (PH:137) — OK (PH also files C55 (7); no registered text places the Recipe by section number) | P7.3 (DG:96) — OK | P7.2 (MC:126) — OK |
| S6-13 | Supp. slot; code owed, or non-delivery recorded — OK | Supp. table and one body sentence on its sealed direction (DG:91) — OK\* (the body sentence is post-hoc, §4) | Supp.; code or C55 (8) record — OK |
| S6-14 | S-J, C55 (5) — OK | S-J, C55 (5) — OK | S-J, C55 (5) — OK |
| S6-15 | S-G — OK | S-G — OK | S-G — OK |
| S6-16 | moves with G3a to S8 — OK | P6.2 clause — OK | S8 — OK |
| S6-17 | P6.4 and P9.1, name verbatim (PH:126, :153) — OK | P6.3 and P9.1 (DG:89, :106) — OK | P5.2 and P9.1 (MC:105, :134) — OK |
| S6-18 | generator forms — OK | same — OK | same — OK |
| S6-19 | OK as placement; **breach** "never led" (PH:233), see §5 | OK; breach in outline commentary (DG:187) | OK; **breaches** "never kept" (MC:121), "fails" (MC:123, :209) |
| V2-01 | P6.3 and Table 1 — OK | P6.2 and Table 1 — OK | P6.1 and Table 1 — OK |
| V2-02 | S8 verbatim — MOVED (C59 (a)); the body keeps a "led ... (R1)" paraphrase (PH:125) | S8 verbatim — MOVED (C59); body paraphrase "led" (DG:88) | §6 P6.1, restored verbatim (MC:113) — OK (C59 (a) records the old paraphrase) |
| V2-03 | S8 verbatim — MOVED (C59 (a)) | decision form restored verbatim in §6 (DG:88); body form to S8 — MOVED (C59) | body form §3 P3.4 (MC:89) and decision form §6 P6.1 (MC:113), both verbatim — OK |
| V2-04 | Recipe (2) P7.3, **paraphrased** (PH:137) — REWORDED | Recipe (2) P7.3, CASE:55 text rather than the printed E27:229/FCS:73 form (DG:96) — REWORDED | P7.2 = E27:229 verbatim (MC:126) — OK |
| V2-05 | P7.3 reads "..., while started at its weighted prior ..." for the registered "...; started at its weighted prior ..." (PH:137) — REWORDED | verbatim (DG:96) — OK | verbatim (MC:126) — OK |
| V2-06 | S8 — MOVED (C59 (a)) | S8 — MOVED (C59) | P10.1 verbatim (MC:140) — OK |
| V2-07 | S8 — MOVED (C59 (a)); SX:372's "Figure 3 of the main text" correction not listed | Supp. Fig. S-a with its title — MOVED (C59; corrects SX:372) | Supp. figure title — MOVED (C59 (d); corrects the Figure 3 statement) |
| V2-08 | §6 clause restored (PH:125); removal of the Conclusion clause recorded (C59 (h)) — OK (unregistered) | §6 phrase; removal recorded — OK | §6 clause; Conclusion clause to S8 (C59 (e)) — OK |
| V2-09 | body cites; S8 relabelled (C58 K18, K22) — OK | P5.4 and S8 (K18, K22) — OK | P4.4, P6.3 and S8 — OK |
| V2-10 | Supp. — OK | Supp. — OK | Supp. — OK |
| V2-11 | Supp. — OK | Supp. — OK | Supp. — OK |
| V2-12 | Table 1, P3.3 and Supp. — OK | Table 1, P5.1 — OK | Table 1, P3.4 — OK |
| V2-13 | Supp. text corrected (C58 K1) — OK | same — OK | same — OK |
| V2-14 | respected — OK | respected — OK | respected — OK |
| V1-01 | P9.3 verbatim (PH:155) — OK | P9.3, quoted verbatim (DG:108) — OK | P9.3, quoted verbatim (MC:136) — OK |
| V1-02 | S8 — OK | Supp. — OK | S8 — OK |
| V1-03 | S8 — OK | P6.2 clause and Supp. — OK | S8 — OK |
| V1-04 | S8, C58 K23 — OK | Supp., K23 — OK | S8, print or record — OK |
| V1-05 | Supp. (booster dump still owed) — OK | same — OK | same — OK |
| V1-06 | P3.2 range; label in Supp. — OK | P3.3 — OK | P4.1 — OK |
| V1-07 | Supp. — OK | Supp. — OK | Supp. — OK |
| V1-08 | Supp. — OK | Supp. — OK | Supp. — OK |
| T-01 | P3.4 clause and Supp. — OK | P3.5 — OK | P3.2 clause and Supp. — OK |
| T-02 | §3 P3.2 — OK | §3 P3.2-P3.3 — OK | §3 P3.3 — OK |
| T-03 | §9 P9.2 with its number — OK | §9 P9.2 (number first printed in P2.6) — OK | §9 P9.2 — OK |
| T-04 | §5 P5.2 — MOVED (C59 (c): C41 (q)'s "Section 6" becomes §5) | §5 P5.3 — MOVED (C59) | §4 P4.2 — MOVED (C59 (f)) |
| T-05 | Recipe (1) (PH:137) — OK | Recipe (1) (DG:96) — OK | Recipe (1) (MC:126) — OK |
| T-06 | Recipe (2): the conditional twin recommendation is not written out (PH:137) — OK\* (partial) | explicit (DG:96) — OK | explicit (MC:126) — OK |
| T-07 | n/a — OK | n/a — OK | n/a — OK |
| V3-01 | P5.3 numbers and P10.1 C44 clause — MOVED (C59 (e), amends C44) | P4.3 and P10.1 — MOVED (C59, amends C44) | P4.3 and P10.1 — MOVED (C59 (g)) |
| V3-02 | Supp.; no Instacart R-POP number in the body — OK | Supp.; "Theorem 1(c)" in ADD needs the name map — OK\* | Supp. — OK\* (name map only in C55 (7), not visible to readers) |
| V3-03 | Supp. — OK | Supp. — OK | Supp. — OK |
| L-01 | P9.1 verbatim and K7 accompaniment — OK | P9.1 (DG:106) — OK | P9.1, quoted verbatim (MC:134) — OK |
| L-02 | P9.3, listing C45-C59 — OK | P9.3 (DG:108) — OK (see §2 on C59's timing words) | P9.3 (MC:136) — OK |
| CO-01 | P10.2 after a scope clause — OK | P10.2 — OK | P10.2 — OK |
| CO-02 | dropped — MOVED (C55 (3), AN:300) | printed in P10.2, as C51 (3) requires — OK | dropped — MOVED (C55 (3)) |
| CO-03 | P10.2 slot — OK (code) | P10.2 slot — OK (code) | P10.3 slot — OK (code) |
| SP-01 | S-P rows through C59 — OK | same — OK | same — OK |
| SP-02 | S8 block under C55 — OK | same — OK | same — OK |
| G-01 | kept — OK | kept — OK | kept — OK |
| G-02 | kept — OK | kept — OK | kept — OK |
| G-03 | §3 and §6 kept; Recipe to §7 (C55 (7)); T-04 map (C59 (c)) — OK | §3 and §6 kept; T-04 map; Theorem → Prop. 2/Cor. 1 map in C55 (6) — OK\* (belongs in C59) | §3, §4 and §6 kept; §5 definitions; Recipe §7; theorem names in C55 (7) — OK\* (belongs in C59) |

Counts:
- PH: OK 56 (T-06, AB-09 carry fixes); MOVED 15 (IN-03, S6-04..S6-10, V2-02, V2-03, V2-06, V2-07, T-04, V3-01, CO-02); REWORDED 2; MISSING 0.
- DG: OK 58; MOVED 14 (IN-03, S6-04..S6-10, V2-02, V2-03, V2-06, V2-07, T-04, V3-01); REWORDED 1; MISSING 0.
- MC: OK 61; MOVED 12 (IN-03, S6-04..S6-10, V2-07, T-04, V3-01, CO-02); REWORDED 0; MISSING 0.

Each candidate's own claim that it placed all 73 anchors holds (PH NOTES "checked by script"; DG:258 "Every item above has a named place"; MC:223-285).

---

## 2. Registered wording preserved

Reference texts checked:
- the section 11-12 sentences at V2:104-121;
- the filled forms at E27:166, :209, :215, :223, :229, :252;
- CASE:55-83 and FCS:73, :84;
- V1:127-133 (V1-01);
- V6:66-95 (6 (a)-(e));
- C45, C46 (4), (5), (7), C50, C51 (4)-(5), C53 and C54 (1)-(4) at DEV:81-90;
- FXT:34-53.

**PH**
1. **V2-04/V2-05 paraphrased (REWORDED).**
   - PH:137 reads: "for MAP@7 at the validation-selected cap keep the unweighted twin, as the registered draws did, for the weight as LightGBM applies it by default, while started at its weighted prior the weight was not worse."
   - The printed form (E27:229; FCS:73 plus the section 11 qualifier, CASE:80-81) is: "In our replication the twin met that bar in every draw of every setting, so we would not keep the weight for this utility, for the weight as LightGBM applies it by default; started at its weighted prior the weight was not worse."
   - PH mixes the plan's mapping phrase (V2:105) with the filled sentence, inserts "as the registered draws did", and turns ";" into ", while". Fix: print the E27:229 sentence verbatim. Put the AN-recommended scoping ("for MAP@7 at the validation-selected cap") in the free text around it, not inside it.
2. **V2-02 is paraphrased in the body while its verbatim form goes to S8 (PH:125).**
   - "the twin led in all five 90% draws ... (R1 ...)" uses section 12's R4 verb for an R1 outcome (V2:114-117; AN:135, risk R1).
   - This is legal only if C59 (a) records that the body keeps a paraphrase. Better: use R1's verb ("exceeded ... by more than 0.005 MAP@7 in every draw").
3. **T-06's content is partial (PH:137).** Recipe (2) never states the rule "if the selected arm is below its twin beyond the paired interval, Recipe (2) recommends the unweighted twin" (plan T6, `docs/ecir_plan.md:364-367`).
4. **Correct.**
   - Registered tail forms (PH:60-63).
   - C46 (4) budget and start forms, with AB-02's condition (PH:77).
   - C53 verdict forms (PH:129).
   - C54 (1)'s {p'} (PH:63).
   - L-01 and S6-17 quoted verbatim.
   - C44 clause (PH:161).
   - Table 2 marks (C51 (4) W/W0/N; sign-specific R5 per C45's R5 forms, DEV:81).
5. **The none-H budget form is printed as registered (PH:77), but its known false clause (AN:254 D9) is not addressed.** The pre-written reading "the default-start cost appears at 60 trees and not at the budget chosen on validation" (PH:238) repeats the false inference.

**DG**
1. **V2-04 (REWORDED against the print).**
   - DG:96 quotes "In our replication the twin met that bar in every draw **at both selected caps with a twin**, so we would not keep the weight for this utility ...".
   - That is CASE:55's table text of 09-18. The fill script prints "in every draw **of every setting**" (FCS:73), and that is what E27:229 printed on 09-24 (C43 (b), "printed as written", DEV:79). HAND:43-44 also names the script's form.
   - DG calls its text "restored verbatim" (DG:233). Fix: restore FCS:73's form, and have C59 record that CASE:55 and FCS:73 disagree.
   - V2-05 (qualifier), V2-03 (decision form, DG:88), V1-01 (DG:108) and L-01 (DG:106) match their registered texts exactly.
2. **Body paraphrase of V2-02 with R4's verb** (DG:88 "the twin led W in all five 90% draws ... R1"). Same fix as PH item 2.
3. **Unregistered post-hoc body sentence.** DG:91 plans "one sentence on its direction {sealed}" for the C46 (6) AUC diagnostic. No registered form exists, so that sentence would be written after opening. Pre-write its forms before opening, or keep the diagnostic in the Supplement only.
4. **L-02's timing wording (DG:108).** "C48-C55, C57-C59 ... after the four smaller benchmarks' results and before any other" is true for the factorial. But C59 moves sentences whose results (PREREG_v2, T-series, R-POP) were opened on 09-15..09-24. The Limitations sentence should say that C59 postdates those results (AN:368-371 requires C59 to say so).
5. The none-H budget-sentence defect (D9) is not addressed.

**MC**
1. Restored verbatim, each checked word for word against E27:
   - V2-02 (MC:113, with the verified fill values);
   - V2-03, both forms (MC:89, :113);
   - V2-04 + V2-05 (MC:126, identical to E27:229);
   - V2-06 (MC:140, identical to FCS:84 / E27:252);
   - V2-08 (MC:113, identical to E27:223).
2. **A form outside the registered set (legitimate only if filed first).** MC proposes a "form fix" for the none-H budget clause (MC:236, :290 (8), :305). That creates a sentence form not in C46 (4)/C47 (5). It is legitimate only as a deviation filed before opening, and MC says so.
3. The accompaniment sentences are free and do not alter registered text: P0 last sentence, P1.3 scope, P10.2 lead, P10.3 "Here the start is a boundary condition ..." (but see §4 on P10.3's wording).

---

## 3. Numbers

### 3.1 The seven named checks

| Value | PH | DG | MC | Status and source |
|---|---|---|---|---|
| ln w_j = 15.93 (rarest Santander label; w = 8,248,932) | "15.9 nat" (PH:70, :192) | 15.93 (DG:76); 8,248,932 (DG:66) | 8,248,932 (MC:86) | **VERIFIED** (TH:103, from numbers.tex:10; TH:329) |
| 2Tηc = 12 at c = 2 | PH:70, :192 ("reachable at most 12") | "ln w_j > 12 at c = 2" (DG:76) | via P1 (MC:77) | **VERIFIED** (2·60·0.05·2 = 12; TH:330; ST:76) |
| realized share 0.19-0.75 | PH:95 | DG:69 | MC:87 | **VERIFIED** (TH:134; CL:783) |
| W0 0.8236-0.8244 | PH:116 | DG:81 | MC:99 | **VERIFIED** (CL:24, :406; ST:43) |
| calibration interaction upper bound | "+0.0145 to +0.034" (PH:117) | "+0.0145 to +0.0339" (DG:84) | direction only (MC:98) | **UNVERIFIED for PH and DG; MC safe.** See the note below. |
| 0.303 repeat-purchase baseline | PH:116, :194 | DG:72 ("test-split rows") | MC:134, :173 | **VERIFIED** (FG:412; numbers.tex:1659, on the test-split evaluation rows) |
| about 150 rare-tercile test positives | PH:116, :124 | DG:65, :82, :88 | MC:105, :115 | **VERIFIED** (ST:47-49: every deployment value is k/150; margin 0.02 = 3 positives) |

Note on the calibration-interaction bound:
- The audits disagree: ST:59 and AN K22 say +0.0339; CL:35, :520 and :949 say +0.0366 "in all 30 draw x protocol cells".
- My own read of the opened files gives the lower bound (+0.01451, `run1_santander_lgbm.json` /draws/deployment[3]/interaction). The Santander maximum over both learners and both protocols is +0.02753 (`run1_santander_xgb.json` /draws/test_split[4]). So both upper bounds come from the Instacart draws, whose file is not among the run1 files and was not opened here.
- Likely reconciliation, unconfirmed: +0.0339 is the deployment maximum and +0.0366 the two-protocol maximum.
- PH and DG put the range next to "30 of 30 draw × protocol cells", i.e. under the two-protocol scope, where CL's +0.0366 would apply. Resolve before printing.

### 3.2 Values I re-read from the opened PREREG_v2 files (run1_*.json)

These values were read, not recomputed:
- **PREREG_v2 twin minus W, deployment.**
  - Santander LightGBM +0.01639 to +0.02424, category R1; SD over draws 0.00299, mean SE 0.00058.
  - Santander XGBoost +0.01504 to +0.01762, R1.
  - Instacart +0.03903 to +0.03952 (`run1_instacart_draw_secondary_metrics.json` /protocols/deployment/map7_twin_minus_weighted_per_draw).
  - These match DG:88 and MC:113.
- **Start control N minus W0.**
  - Deployment +0.00315 to +0.00423 (R3). This matches MC:113's "+0.0032 to +0.0042".
  - Test split -0.00125 to +0.00026, W0 ahead in 4 of 5. This matches PH:125, DG:88 and MC:113.
- **Per-draw metric-level slippage (the redesign's "ranking consequence").** Negative in 5 of 5 draws at each of the five LightGBM caps (25 of 25), and 5 of 5 for XGBoost at c = 2; LightGBM c = 2 is -0.1518 to -0.1481. This matches PH:98 and MC:95.
- **Rare-tercile recall, twin minus W (Santander LightGBM, deployment).** +0.0333 to +0.0533, i.e. 5 to 8 of about 150 positives. This matches DG:88 and MC:115.
- **One-sided W_cal - N_raw.** Negative in all 20 Santander draw × protocol cells (-0.0193 to -0.0083). This is consistent with "30 of 30"; the Instacart 10 cells are taken from CL:520.

### 3.3 Per-candidate number checks (other than §3.1)

**PH (47 values: 43 VERIFIED, 2 WRONG, 2 UNVERIFIED)**
- **VERIFIED.**
  - Saturation and the uncapped decomposition: 16.6% / 19.4% at 1.0 (CL:148); common weight 11% (CL:350); 0.808 → 0.117, 0.162 + 0.529 (CL:342); 18-23% over six draws (CL:342; ST:116).
  - Realized shares and starts: Instacart 0.02-0.35 (CL:783); W0 0.93 and 0.82-0.89, no score at 1.0 (CL:246, :248, :783).
  - Small-sample and draw facts: MLP +0.016 / -0.006 (CL:380); 25/25 and 5/5 draw signs (§3.2); Instacart c = 5 -0.002 against +0.0011..+0.0014 (ST:25-27).
  - Feasibility arithmetic: c ≤ 0.7 (4.2 < 4.36); c = 5 (30 > 15.93); Instacart c ≥ 2 (12 > 7.74) (TH:328-330); share 0.75 at c = 5; 18 of 24 readable labels; 8 runs with every interval below zero (ST:117).
  - The inverse and popularity: 5% and 9 of 11 (CL:940); 0.814 vs 0.808 (CL:402); 83% at c = 0.3 and 19.6% at c = 2 (ST:201; V3:98); R-POP +1.7% and 0.06% (CL:598).
  - The start contrasts: 0.0058 / 0.0253 leads; cap gains 0.009 / 0.041; W at c = 5 0.8242; Instacart c = 5 lead 0.0163 (CL:406, :421, :609; ST:43-44).
  - Longer budgets and calibration: T = 300/600 +0.0008/+0.0021 and 0.040/0.027 = 6/4 positives (ST:121); 0.117 → 0.784 vs 0.819; AUC 0.65-0.77 vs 0.91-0.93 and gaps 0.08-0.20 (CL:486, :884, :949); 30 of 30; stacker +0.020; fallback 0.465 vs 0.535 (CL:501).
  - Margins and design: 0.005 ≈ 0.6% and ≈ 2× the training SD (ST:81, :161); 0.02 ≈ 3 of 150; 81% shared rows; five 50% draws; Tηc = 6 / 15; 73,495 rows and 24 labels (ST:99; these are rows with a positive, so the Fig. 1 caption at PH:192 should say so); float32 threshold 17.33; "a sixth to a fifth"; "at most a few hundred labels" (corel5k 374).
- **WRONG.**
  1. PH:126 "every fit to 600 trees with scores stored every 60". XGBoost T_max is 300 (V4:45; ST:78). DG:89 and MC:105 have it right.
  2. PH:154 "fixed-model intervals are two to five times narrower than the spread across training draws where both were measured". Measured ratios (SD over draws / mean SE) are 5.2 (Santander LightGBM), 2.0 (XGBoost), 1.2 (W0 control), 0.4 (Instacart), 0.7 (XGBoost test split) and 1.1 (W0 test split) (ST:14-21, :128-135). Fix: "up to five times (Santander LightGBM 5.2x, XGBoost 2.0x); not on Instacart (0.4x)".
- **UNVERIFIED.**
  1. The interaction bound (§3.1).
  2. PH:104 "later releases compute a class-weighted intercept". TH:535 says the release that ships PR #12549 is not verified. Say "a merged change (PR #12549)".
- **Wording on a number.** PH:70 "a shortfall of at least 3.9 nat is certain before any data are seen". w_j is computed from the training label counts. Say "before any weighted training, from the label counts" (DG and MC say "from metadata").

**DG (34 values: 33 VERIFIED, 0 WRONG, 1 UNVERIFIED)**
- **VERIFIED.**
  - Setup: 8,248,932; LightGBM 4.6.0 / XGBoost 3.2.0 (TH:382-389); 47% customer overlap and +0.0004 (ST:86).
  - Numbers shared with PH: shares 0.19-0.75 / 0.02-0.35; saturation 16.6 / 19.4 / 11%; 18 of 24 and -1.12 (CL:452); 0.808 → 0.117 with 0.162 / 0.529, 18-23% and 32% (ST:184); the Instacart c = 0.3 and 1 values +0.007 / +0.064 (CL:373); 0.303 on the test-split rows; MLP; the feasibility arithmetic, including "2Tηc ≤ 4.2 < 4.36" and "30 > 15.93"; the Remark "Tηc ≤ 15 < 17.33" (TH:331-334).
  - Start and remedies: W0 0.93 / 0.89 / 0.82 and six runs without a 1.0; 83%; R-POP; W0 flat values and Instacart 0.2818/0.2816; the cap gains; 0.0058 [0.0048, 0.0068] (CL:404); 0.0253; 0.0163; T = 300/600 with Tηc 30/60; c = 5 0.8242 vs 0.8244; inverse 5% and 9 of 11; 0.814; normalization 0.521 / 0.151 / 0.784 (CL:620); the calibration values.
  - Calibrating one arm: -0.095 Instacart and the Santander c = 5 reversal (CL:516).
  - Registered draws: stacker +0.020; the PREREG_v2 ranges (§3.2); own-cap R1 at c = 5 in every draw (ST:77); test-split 4 of 5; 81% and 5.2x; rare-recall 1-6 / 5-8 positives (ST:120-121).
  - Factorial design: 600 (XGBoost 300) and "a quarter of the full rows" (V4:45, :48; ST:84); "roughly 100 cells" (ST:120).
  - DG:95 "2Tηc reaches 18 nat at c = 0.3 with 600 trees" is VERIFIED for LightGBM only; see §4.
- **UNVERIFIED.** The interaction bound (§3.1).

**MC (31 values: 29 VERIFIED, 1 WRONG, 1 UNVERIFIED)**
- **VERIFIED.**
  - Everything MC shares with PH and DG above.
  - The shifted twin 0.646 (0.808 - 0.162).
  - +0.49 to +0.64 over six draws (ST:116).
  - "raised MAP@7 in 2 of 11 capped runs, both at the largest Santander cap" (CL:471).
  - The one-round lemma threshold "prevalence below about 0.002" (TH:316-317).
  - The V2-02 and V2-03 fill values (§3.2).
  - Twin rare recall 0.647-0.667 and gaps 0.007-0.040 / 0.033-0.053 (CL:576, :852; §3.2).
  - "50% draws a quarter".
- **WRONG (minor).** MC:135 "on Santander such intervals are about five times narrower than the spread over training draws". That holds for Santander LightGBM (5.2x) only; XGBoost is 2.0x and the W0 control 1.2x (ST:14-21). Say "on Santander LightGBM".
- **UNVERIFIED.** MC:73 "later releases compute it exactly" (as PH).

---

## 4. Scope

Rules checked:
- no generalization beyond boosted OvR top-K with per-label weights;
- no causal phrasing of the start;
- "replication" only in PREREG_v2's registered sentences;
- no "equivalence" for within-margin results;
- no "outcome-blind";
- label spread never called uncertainty;
- a fixed-model bootstrap never called training uncertainty.

What all three get right:
- None calls label spread uncertainty (PH:192-193; DG:150; MC:174), and none calls a fixed-model interval training uncertainty (PH:88; DG:65; MC:86).
- None uses "equivalence" for within-margin results. DG:65 says "not an equivalence bound".
- None uses "outcome-blind".
- "Replication" appears only inside PREREG_v2's registered sentences (MC:113, :140; DG:96). MC:306 adds an S8 note that the factorial's draws are never called replications.

**PH (5 violations)**
1. **Counterfactual reading of the start in pre-written variants.**
   - PH:233 (V-B): "removing the start's part of slippage did not make the weight pay".
   - PH:235 (V-D): "Even with the promise inserted at the start ... removing saturation did not make the weight pay".
   - W0 against N changes start and weight together on 6 of 7 settings (V6:91-92, L-01). Reword: "from the weighted prior, where slippage starts at zero, the weight still did not lead its twin".
2. **PH:238's none-H reading** ("the default-start cost appears at 60 trees and not at the budget chosen on validation") is false when W also leads at B60 (AN:254, D9).
3. **PH:162's scope clause mixes the factorial cell with a full-data run.** "Only on the Instacart cell does a twin also start at the weighted prior, and there, at the cap chosen on validation, the twin leads W0 (single runs)." The factorial cell is uncapped with no selection (V4:37-38); the c = 5 lead is a full-data T3 run. Name it: "in the full-data runs at c = 5".
4. **PH:88** says "fixed-model paired bootstrap intervals ... are narrower than the spread across training draws" in general. That is false on Instacart (0.4x). This is the same fact as the §3 WRONG item at PH:154.
5. **PH:70's worked example** is "certain before any data are seen", but the weight is computed from label counts (see §3).

Low, outline commentary: PH:233's "Central value" column reads "made the weight harmless, not useful". If printed, this is the "harmful without its margin" family (V4:96-97).

**DG (7 violations)**
1. **Remediation "at scale".**
   - Contribution 3: "with each remediation candidate audited as one more configuration" (DG:14).
   - P2.5 (DG:64); §10 S-D: "every remediation candidate fails at scale, which confirms 'none universal'" (DG:187); the P7.2 S-D variant "including each remediation candidate at scale" (DG:187).
   - The registered factorial varies only the start, the budget and the weight's dose (V4:30-45, V6). The inverse, per-label normalization and the calibrator are not factorial configurations; calibration is applied to both arms by protocol.
2. **"Each closed part of the gap."** The central claim says the remedies "each closed part of the gap in the released runs, none both utilities" (DG:9); P1.4 has "each remedy closes part of the gap" (DG:54); the §5 heading reads "Each Only in Part" (DG:36). But from the default start the inverse lowered MAP@7 in 9 of 11 capped runs (CL:940). Say "each helped only in part, and the inverse only where the shift was realized".
3. **DG:95 "B* can make the promise feasible (2Tηc reaches 18 nat at c = 0.3 with 600 trees)".** This holds for LightGBM only. XGBoost's T_max of 300 gives 9 nat, below 15.93 (ST:78).
4. **DG:107 "fixed-model intervals are narrower than training variation"** is false on Instacart (0.4x).
5. **DG:97 "Cor. 1 names a popularity bias of the textbook inverse wherever the step budget binds"** drops the conditions (default start, w = r^e). A pairwise lock does not imply the list-level effect (TH:407-420).
6. **DG:91's body sentence on the sealed C46 (6) direction** is a free sentence about a factorial result, chosen after opening.
7. **DG:94 "what it explains ... Prop. 2 explains infeasibility".** "Explains" is next to the start/budget coordinates. PREREG_v4 bans "explains" for the start or the budget in outcome text (V4:96). Low; say "accounts for".

**MC (4 violations)**
1. **MC:127** "the instrument applies to any intervention that promises a known logit shift (sampling corrections, prior or propensity rescaling), which we do not test". This generalizes beyond per-label class weights. CL flagged the same pattern in draft 13 (main.tex:88, "nothing in it is specific to class weights", untested). Drop it, or say "could be applied to ...; untested".
2. **MC:209 (§10 S-D) and MC:123 (P7.1 S-D)** give a counterfactual reading of the start: "removing the start's share of slippage does not make the weight pay".
3. **MC:142 "Here the start is a boundary condition of the configuration, not a cause separated from the weight"** implies the configuration is a cause. Say "not a cause of the verdict".
4. **MC:51 (abstract opening) "Where the budget binds, subtracting ln w_j favours prevalent labels."** It carries neither the corollary's conditions nor "a small effect in a registered check" (CL:151, the limited wording of CA-02).

---

## 5. Terminology

Fixed terms and meanings: EP:18-20; COMMON_RULES:40.

**Common to all three**
- None contains "odds-shift" or a country or time-zone name (grep of P.md for JST, UTC, AoE, Japan, Tokyo), or an author name.
- All rename Proposition 1 away from the forbidden term (PH:85; DG:61; MC:71).
- All define slippage at score level with positive = shortfall.
- All three use "same-configuration" and "own-tuned" twins. These are new sub-names of "matched twin", which TH:221-229 recommends; they are not banned synonyms.

**PH (2 violations)**
1. "never led" in the pre-written reading V-B (PH:233). PREREG_v4 section 6 bans "never" for any outcome (V4:96-97).
2. "harmless" (PH:233, commentary; low).
- PH also introduces the codes RC-T2..RC-T6 (PH:5) to avoid the clash between the T-series checks and the tiers T1-T4. This is not a violation, but the paper would carry one more code family (panel records counted 53 codes).
- PH keeps "Theorem 1" (PH:105; PH:305). That is consistent with V3:131, ADD:12-16 and ADD:58, the registered texts that name "Theorem 1(c)".

**DG (4 violations)**
1. **"The promise" = the shifted twin.** DG:9 ("add ln w_j to form the shifted twin, the promise"), DG:53 ("form the promise") and DG:64 ("(2) form the promise f^N + ln w_j"). The fixed meaning of promised shift is ln w_j; the shifted twin is the twin plus that shift. DG merges two fixed terms.
2. **"The inverse's promise"** (DG:111) is a third sense.
3. **"fails at scale, which confirms"** (DG:187, commentary). This uses "fails" without "from the default start" (V4:96-97) and "confirms" (barred for PREREG_v2 outcomes, V2:99).
4. **Renaming Theorem 1 as Proposition 2 / Corollary 1** (DG:63, :269).
   - ADD:12-16 and ADD:58 (anchor V3-02) name "Theorem 1(c)" in text that must be "stated wherever an Instacart number appears".
   - The map is filed in C55 (6) (DG:201), but C55 is the factorial deviation; PREREG_v3 is an opened registration, so the map belongs in C59.
   - "Proposition 2" changes referent: in draft 13 it is the separable-maps result (CL CA-46), here it is the bound.
   - DG does print a reader-visible Supplement naming map (DG:152), which also maps the records' metric-level "slippage".

**MC (5 violations)**
1. "was never kept" (MC:121). Banned "never".
2. "slippage describes how the weight fails to shift scores" (MC:123, and MC:209). Banned "fails" without "from the default start".
3. **The prediction labels P1-P5 and N1-N3 are printed as run-in heads** (MC:76-82, :87-90).
   - They collide with PREREG_v1's P4 (the six-draw share), PREREG_v3's categories P1-P3 (MC itself cites the R-POP check next to its P4), C46 (4)'s "P" group (R2), and the arm names N/N0.
   - Rename them (e.g. "B1-B5 / X1-X3").
4. **No terminology map for the redefinition of "slippage" from metric level to score level.** Registered texts use the metric sense: PREREG_v1 P4's share (V1:120-125), C41 (q)'s six-draw slippage range and C42 (j)'s per-draw slippage (DEV:77-78). Signs flip in both Santander regimes (TH:29-34). Add PH's C58 K25 or DG's Supplement map.
5. **The theorem renaming** (Lemma 1 / Proposition 2 / Corollary 1, MC:74) is mapped only in C55 (7) (MC:290). There is no map visible to readers, and the vehicle should be C59 (as for DG).

MC also mislabels the XGBoost intercept correction as "K11" (MC:289). AN's K11 (AN:322) is the Santander-only scope and 13-cell count; the n-/n+ restriction is TH F3. This is a new item, and it contradicts K5 (see §8, regression 3).

---

## 6. Evidence existence

Sources for what exists: FG:71-92 (section 2.1) and CL Matrix B.

| Claimed item | PH | DG | MC | Exists? |
|---|---|---|---|---|
| Fig. 1 (a) per-label ln w_j against the realized shift at c = 2, W and W0; (b) uncapped share at 1.0 per label; (c) raw MAP@7 after the inverse | yes (PH:192) | yes (DG:148) | yes (MC:172) | **Yes, Santander only**: capsel_extra `lgbm_c2_released_pair` / `lgbm_uncapped_released_pair` realized_share ratio_per_label, santander_ladder ln_w and frac_exact_1_per_label, decomposition blocks (FG:75-83, :171-174) |
| Fig. 1 worked label ("realized {y}") and "{k} of 24 below the line" | PH:95, :192 | DG:69 | – | **Yes** (ratio_per_label; DG's own note says it must still be read) |
| Fig. 2 configuration map with the y ≤ 2x frontier | yes | yes | yes | **Yes** (fig_configmap_ecir.json). The frontier holds "up to numpy's even-count median averaging" (TH:307); only MC's notes mention this. |
| Table 1 (diagnostic): Santander and Instacart W and W0 at the selected cap and uncapped; median share; % at 1.0; calibrated gaps; registered draw ranges | yes | yes (+ "readable labels" column) | yes | **Yes**, with one gap: a per-label Instacart readable-label count is not stored. Only the median and quartiles are (FG:78-79). A "readable labels" cell for Instacart uncapped needs re-aggregation. |
| Registered-draws column | R1 for W, R3 for the W0 control | same | same | **Yes** for Santander W and W0 at c = 2 and Instacart W at c = 5. No registered draws exist for the uncapped rows or Instacart W0: the Instacart W0 uncapped 60-tree cell **is the sealed factorial cell** and must stay empty. |
| Supp. "per-label slippage strips for every released configuration" | PH:46, :198 | DG:152 (Fig. S-e) | MC:176 | **Santander yes; Instacart no.** Instacart per-label values need re-aggregation of stored predictions: a new unregistered analysis that needs author approval (FG:92; CL:786). |
| XGBoost mirror of Fig. 1 | yes | yes | yes | **Yes** (capsel_extra xgb_c2 / xgb_uncapped) |
| Santander same-start full-data values | – | P9.1 | MC:91, :176 | **Yes for the scored ones** (c = 1, 2, 5; CL:173). The uncapped Santander N0 was trained and **never scored**; it must not appear (ST:45). |
| PREREG_v2 secondaries (interaction, one-sided, rare recall per draw) | yes | yes | yes | **Yes** (run1 files; the Instacart interaction file is outside my set) |
| Table 2 numeric category table with per-cell (k) and sign-specific R5 marks | yes | yes | yes | **Sealed, and needs new code.** The V1 prototype is not reusable (AN:255 D10). |
| C55 (6) optional score-level slippage diagnostic of the factorial arms | PH:298 | DG:91, :264 | MC:290 | **Needs sealed arrays and new code.** factorial_analysis.py computes no slippage (FG:87); float32 censoring at 600 trees. Honest in all three: optional and filed before opening. |
| C46 (6) within-label AUC diagnostic | Supp. | Supp. + body sentence | Supp. | **Sealed; no code on any branch** (AN:127; CL:46). |
| S-J same-configuration categories; S1 margin sensitivity | yes | yes | yes | **Sealed + code** (GEN computes same_config cells; no writer yet) |
| Instacart W merge for S6-07, AB-02 and the verdict | named (PH:298) | named (DG:198) | named (MC:227, :292) | **Code gap** (AN:446, R12). All three list it. |

No candidate claims a sealed value as available. The only overstated "available from opened data" item is the Instacart part of the per-label strips (all three), plus the Instacart readable-label count if printed.

---

## 7. Section-number dependencies

| Name in a registered text | Where registered | PH | DG | MC |
|---|---|---|---|---|
| "Section 3" (T-02) | DEV:71 C35 | §3 = RQ1; T-02 in P3.2. Kept. | §3 = RQ1; kept | §3 = RQ1; kept |
| "Section 4" (R-POP table and sentences) | V3:130, superseded by C44 (DEV:80) | R-POP numbers in §5 P5.3; C44 amended by C59 (e) | §4 P4.3; C59 amends C44 "to Section 4 (where PREREG_v3 section 8 first placed it)" (DG:202) | §4 P4.3; C59 (g) |
| "Section 6" (results: keep-weight, utilities, S-I pointer; the headline, Instacart, N0 and milder-weight placements; the 6 (d) fallback) | DEV:85 C49 (2), :86 C50, :87 C51 (3), :90 C54 (2)/(4); V6:66, :74, :95 | §6 = the audit. Kept. | §6 = RQ4. Kept. | §6 = audit results. Kept; design and categories in §5 (C55 (7)) |
| "Section 6" for T-04 | DEV:77 C41 (q) | → §5, mapped in C59 (c) | → §5, mapped in C59 | → §4, mapped in C59 (f) |
| "Recipe (1)/(2)", "Recipe step 2" | plan T5/T6 (`docs/ecir_plan.md:361-367`); V2:104; DEV:82 C46 (5) | Recipe in §7, steps kept; C55 (7) files the move (not strictly needed) | Recipe in §7, steps kept; no clause (correct: no registered section number) | Recipe in §7; C55 (7) |
| "Table 3" | no registered text (C55_draft says "the body's category table") | → Table 2; no map needed | same | same |
| "Figure 3" (per-draw figure) | SX:372 (paper text); HAND [FIG3-TITLE] (V2-07); AN's C55 (1b) V1 wording | forest plots to Supp.; C55 (1b) uses sign-specific marks, so it does not rely on Figure 3. **But the SX:372 correction is not listed.** | C55 (1): "every 'Figure 3' reference becomes the supplement figure"; C59 corrects SX:372 | C55 (7) maps "Figure 3"; C59 (d) corrects SX:372 |
| "Theorem 1(c)" | V3:131; ADD:12-16, :58 (V3-02) | kept | renamed; map in C55 (6) and in Supp. (**vehicle: C59**) | renamed; map in C55 (7) only (**vehicle: C59; add a Supp. map**) |
| "the Introduction, the Contributions and the Conclusion" | DEV:82 C46 (4); DEV:90 C54 (3); V6:81-83 | the paragraph before the list; Conclusion slot | same | same |
| "the Limitations" | V6:91 6 (e); DEV:87 C51 (1); plan T3 | §9 Limitations | §9 "Limitations and Registration" | §9 Limitations |

Every candidate keeps §3 and §6, which is the cheapest structure against G-03 (AN:175). The only mapping all three need is T-04's. The avoidable extra maps are:
- DG's and MC's theorem renaming;
- MC's §5 for the category definitions (legal: C46 (2) fixes no section).

---

## 8. Verdicts

**PH: PASS WITH FIXES.**
1. Print V2-04 + V2-05 verbatim (E27:229 form); make T-06's conditional explicit in Recipe (2).
2. Replace the body paraphrase "led ... (R1)" with R1's verb, or have C59 (a) record it.
3. Fix PH:126 (XGBoost 300) and PH:154 / PH:88 (the ratio of training spread to fixed-model error).
4. Remove "never led" and the counterfactual start phrasing from V-B and V-D; fix the none-H reading (PH:238) and file the D9 form fix before opening.
5. Resolve the interaction bound; add the SX:372 Figure 3 correction to C59.
6. Clarify P10.2's full-data c = 5 clause; reword "before any data are seen".
7. The title change needs an EasyChair update and reopens a closed author decision (EP:30).

**DG: PASS WITH FIXES.**
1. Restore V2-04 in FCS:73's printed form (not CASE:55's), and have C59 record the CASE/FCS discrepancy.
2. Stop calling the shifted twin "the promise".
3. Remove "remediation candidates audited at scale" and "each closed part of the gap".
4. Scope P7.2's 18 nat to LightGBM; scope P9.2's training-spread claim; restate P7.4 with Cor. 1's conditions.
5. Drop or pre-write P6.4's sealed-direction sentence.
6. Move the theorem naming map to C59.
7. File the D9 form fix; resolve the interaction bound; correct L-02's C59 timing words.

**MC: PASS WITH FIXES.**
1. Remove "never kept" and "fails" from the P7.1 variants; reword the S-D counterfactual and the P10.3 "not a cause separated from the weight".
2. Add a terminology map for metric-level vs score-level slippage (C58 K25 as in PH) and a reader-visible theorem naming map; file both maps in C59, not C55 (7).
3. Rename the P1-P5 / N1-N3 labels.
4. Drop or hedge P7.3's "any intervention" sentence; add "(small; registered check)" to the abstract's popularity clause.
5. Scope P9.2 to Santander LightGBM; fix the K11 label.

No candidate FAILS: no registered sentence is dropped, every move is named, and every WRONG number is local and fixable. MC needs the fewest registration fixes (0 REWORDED, 12 MOVED). Its fixes are wording and maps.

**Top 5 regressions overall** (ranked; details in section 0):
1. V2-04/V2-05 printed in a form other than the filed print (PH paraphrase; DG CASE:55 variant). The records disagree (CASE:55 vs FCS:73).
2. Banned outcome words and counterfactual start readings in the pre-written scenario sentences (PH:233, :235; MC:121, :123, :209; DG:187 commentary).
3. C58 item K5 as drafted (AN:316) is false per TH F3, and all three would file C58 with it.
4. Statistics scope and number errors: PH:126 (600 trees for all), PH:154 and PH:88 / DG:107 / MC:135 (the fixed-model vs training-spread ratio), the interaction bound (PH:117, DG:84), DG's remediation-at-scale and "each closed part of the gap".
5. Theorem renaming vs the registered "Theorem 1(c)" (V3-02) with the map in the wrong deviation (DG, MC); MC's missing terminology map for the score-level redefinition; the "Proposition 2" referent change.

Also: the none-H budget-sentence false clause (D9) is unhandled by PH and DG, and PH's reading repeats it.

---

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/EVIDENCE_PACK.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_02_boundary/BOUNDARY.md (lines 1-45, rulings and table head)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_04_prereg/ANCHORS.md (full, 529 lines)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_04_prereg/anchors.json (IDs and fields; search for "Theorem")
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_06_claim_evidence/CLAIMS.md (lines 1-200 in full; the rest by targeted search of numbers and rows CA-28, CA-45, CA-49..CA-51, CB rows)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_07_theory/THEORY.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_08_experiment_stats/STATS.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_11_figures/FIGURES.md (headings; section 2.1-2.4; line 412)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_03_assets/ASSETS.md, w1_05_draft_audit/AUDIT.md (targeted search only: W0 saturation, 0.303)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_13_phenomenon/P.md and NOTES.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_14_diagnostic/P.md and NOTES.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_15_mechanism/P.md and NOTES.md (full)
- C:/dev/oss-d13/publications/ecir/fx_text.tex (full)
- C:/dev/odds-shift-slippage/prereg/PREREG_v1.md (118-140), PREREG_v2_capsel.md (40-130), PREREG_v3_rpop.md (124-140 and grep), PREREG_v3_rpop_ADDENDUM_instacart.md (10-30, 50-60), PREREG_v4_factorial.md (30-120), PREREG_v5_factorial.md (48-60), PREREG_v6_factorial.md (60-100), deviations.md (rows C44-C54, C56; grep for section, Recipe, Theorem, Proposition names)
- C:/dev/capsel_run_2026-09-24/C55_draft.md (full, one line)
- C:/dev/odds-shift-slippage/publications/ecir/main.tex (E27; lines 166, 205, 209, 215, 223, 229, 252)
- C:/dev/odds-shift-slippage/docs/ecir_capsel_case_sentences.md (1-20, 48-90), docs/ecir_capsel_hand_wording.md (25-50), code/fill_case_sentences.py (grep of lines 73-84), docs/ecir_plan.md (334-370)
- C:/dev/capsel_run_2026-09-24/run1_santander_lgbm.json, run1_santander_xgb.json, run1_santander_lgbm_draw_slippage.json, run1_santander_xgb_draw_slippage.json, run1_santander_lgbm_draw_secondary_metrics.json, run1_instacart_draw_secondary_metrics.json (opened PREREG_v2 results; stored values read, nothing recomputed beyond min/max)
- C:/dev/oss-d13/publications/shared/figures/numbers.tex (one grep: `\nIptfBestMap`)

## Sources NOT read
- Wave 3 reviewer, comparator and adversarial folders, `packs/w3_blind/`, and the blind key: NOT ACCESSED (task instruction).
- `packs/P_draft13.md`: NOT ACCESSED (not needed; the three candidates are the object).
- `instacart_capsel_draws.json` (Instacart PREREG_v2 primary file with the Instacart interaction values): NOT ACCESSED. It is not among the run1 files the task allows, so the interaction upper bound stays UNVERIFIED.
- The rest of CLAIMS.md beyond targeted rows, NOVELTY.md, ECIR_CORPUS.md, REPRO.md, BASELINE.md, the full FIGURES.md and ASSETS.md: NOT READ in full (not needed for regression checks).
- supplement.tex / supplement_extra.tex, main.tex of draft 13, the mock PDFs: NOT ACCESSED (their lines are cited through ANCHORS, CLAIMS and STATS).

## Forbidden areas
- Not opened, listed, grepped, previewed or hashed:
  - `fx_results/`;
  - `fx_logs/` (any file);
  - `fx_display_real_partial/`;
  - the Drive `eb_results/factorial/` tree;
  - any `msc-thesis/experiments/*factorial*` folder;
  - any sealed PREREG_v4/v5/v6 output;
  - the PREREG_v6 (a) benchmark runs.
- The only directory listings were `fable_stage1/`, `fable_stage1/agents/`, `fable_stage1/packs/`, the w0_04, w1_06-08 and w2_13-15 folders, `prereg/`, and a glob of `C:/dev/capsel_run_2026-09-24/run1_*.json`. The `packs/` listing showed the folder name `w3_blind`, which I did not open.
- Near-miss: none. No incident file was written.

## Confidence
Medium-high. Every registered sentence the candidates quote was compared word for word with the filed print (E27), the registrations and the fill script. The key PREREG_v2 values were re-read from the opened run1 files.

Lower confidence on:
- the Instacart interaction bound (its file was outside my allowed set);
- my classification of pre-written Discussion variants and outline commentary as "printed outcome text" for the banned-word rule;
- whether CASE:55 or FCS:73 is the authoritative V2-04 form. I treat the 09-24 print (FCS:73 / E27:229) as authoritative, per C43 (b).

## Biggest concern
The registrations are safest in MC and weakest where candidates restate a registered sentence from memory of its intent rather than from the filed print. PH's Recipe verdict and DG's CASE-table variant look faithful but would print a sentence that no filed text contains, after the PREREG_v2 results were opened. That repeats the unrecorded paraphrase that ANCHORS already found in draft 13 (R1-R2).

The same risk sits in the pre-written scenario readings, which are drafted now and printed mechanically after opening. Several already contain words PREREG_v4 section 6 bans for any outcome ("never", "fails"), and read the confounded W0-vs-N contrast as an intervention on the start.

Before any architecture is adopted:
- a mechanical check should diff every "verbatim" sentence in the chosen outline against E27, FCS, CASE and the registrations;
- the banned-word list should be run over the scenario variants;
- C58's item K5 (false per the theory audit) should be dropped.

All three must happen before C55, C58 and C59 are filed, because none of these defects can be repaired after a sealed result is opened.
