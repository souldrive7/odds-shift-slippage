# W2-15 "Mechanism-first Architect": design notes for P.md

Agent W2-15, Stage 1, Wave 2, written 2026-09-26. Output: `P.md` (the outline in the mandatory template) and this file.
**Header: no sealed content was exposed while this report was prepared. No incident file was written.**
Isolation kept: I did not open any other `fable_stage1/agents/w2_*` folder (none existed when I listed `agents/` at the start) and did not open `fable_stage1/packs/P_draft13.md` (its name and size appeared in one directory listing only). The candidate label in `P.md` is left as "P?" for the integrator.

Abbreviations: M = `C:/dev/oss-d13/publications/ecir/main.tex`; FXT = `C:/dev/oss-d13/publications/ecir/fx_text.tex`; AN = `agents/w0_04_prereg/ANCHORS.md`; TH = `agents/w1_07_theory/THEORY.md`; CL = `agents/w1_06_claim_evidence/CLAIMS.md`; AU = `agents/w1_05_draft_audit/AUDIT.md`; FG = `agents/w1_11_figures/FIGURES.md`; NV = `agents/w1_09_literature/NOVELTY.md`; EC = `agents/w1_10_ecir_corpus/ECIR_CORPUS.md`; ST = `agents/w1_08_experiment_stats/STATS.md`; EP = `packs/EVIDENCE_PACK.md` (all agent paths under `C:/dev/capsel_run_2026-09-24/fable_stage1/`).

---

## 1. Design rationale

### 1.1 Why lead with the mechanism, and what "mechanism" may honestly mean here

- The two evidence-level reject reasons (the start thesis rests on one Instacart cell; start is confounded with weight on 6 of 7 settings) are amplified by a layout that makes the start the headline and states the scope only after the result (AU:22-24, AU:277-319, AU:639-643). A mechanism-first paper can demote the start from thesis to arithmetic: at score level the start is an initial condition of slippage and the step budget is a reachability radius (TH:205-215, "the start sets slippage's initial value and the step budget bounds how far training can move it"). That meaning is exact and non-causal, so it satisfies the terminology rule (COMMON_RULES.md:40) without under-claiming.
- What the mechanism can carry is outcome-independent and already opened: existence and measurability of slippage, the bound, partial remedies (CL:49-53, CB-01, CB-02, CB-04, CB-07c, CB-07d at CL:780-796, 826-833, 937-953). Everything the factorial decides is sealed (CL:762-777). Leading with the parts that do not depend on the sealed results means sections 1-4 of the outline survive all five scenarios unchanged, and only the registered slots and the scenario-conditional Discussion paragraph move (P.md section 10).
- The venue evidence supports the order: both Best Papers in the deep survey put a mechanism or worked example first, four on page 2 (EC:29, EC:363-366); answer-bearing headings (EC:359-362); contributions separated from findings (EC:367-369); an out-of-scope sentence after the contributions (EC:370-372); a short theory block paired with its check (EC:379-382); related work of at least half a page (EC:385-388). The outline adopts all six.

### 1.2 Theory: restated, demoted in name, not oversold

- Theorem 1 is correct and fully proved (TH:36-43, TH:263). Its useful core is part (b) in slippage form, |s(T) - (ln w_j - a_j)| <= 2Tηc; (a) is a lemma and (c) a corollary (TH:271-296). The outline names them Lemma 1, Proposition 2 ("step-budget feasibility bound") and Corollary 1, and maps the registrations' "Theorem 1 (a), (b), (c)" in the C55 (7) mapping clause (registered texts quote "Theorem 1(c)": PREREG_v3 and its addendum, AN:163-164).
- "Predictions confirmed, not discoveries": the theory audit shows that "a cap removes the saturation" is guaranteed for the released 60-tree pairs by (b) plus float32 (TH:331-334) and that W0's near-realization is mostly its start (TH:347-351). P.md P2.7 therefore labels each prediction as guaranteed (P1, P4), BUILT-IN (P2, P3) or heuristic (P5), and lists what the bound does not predict (N1-N3; TH:296, TH:344-346, TH:187). Section 3's run-in heads repeat the labels, so no built-in consequence is sold as a finding.
- Corollary 1 is phrased as the "prior counted twice" identity (TH:285-289, TH:410-413); "as Theorem 1(c) implies" for the list-level popularity metrics becomes "as Corollary 1 predicts for label pairs beyond the step budget" (TH:407-420). The r^e generalization (TH:285-287) is left as an author decision because it needs a written proof.
- XGBoost start wording follows TH:389-405 and FABLE_NOTES N-01 (the 3.2 intercept equals the weighted prior only for w = n-/n+).
- Slippage is defined at score level with the sign "positive = shortfall" (TH:21-34, TH:131-136, TH:425-433); the old metric quantities become "ranking consequence" and "predicted cost" (TH:427-429). Single-precision censoring is stated where the measure is defined and the saturated share is printed beside every share (TH:363-368, TH:546-550).

### 1.3 Section numbers kept where registered texts name them

Registered texts name "Section 3" (C35, T-02), "Section 4" (PREREG_v3 section 8, relocated by C44), "Section 6" (C49 (2), C51 (3), C54 (4), PREREG_v6 6 (a)(b)(d), C41 (q)), "Recipe (1)/(2)", "the Introduction ... the Conclusion" and "the Limitations" (AN:175; AN:390-416). The outline is built so that these objects keep their names and numbers: Section 3 = RQ1 results (T-02 prints there), Section 4 = RQ2 (popularity), Section 6 = the audit's results; the categories are defined in Section 5 (S6-01's registered place is "where the categories are defined", AN:115), the Recipe keeps its steps inside Section 7, and a Limitations section remains. Only T-04 (C41 (q) said "Section 6") needs a post-result relocation, recorded in C59 (f), because the necessary-condition statement belongs next to the inverse (AN:159).

### 1.4 The registered start sentence: accompanied, not moved

- IN-02 (with AB-02) is a body-only obligation in the abstract, the Introduction and the Conclusion (AN:104, AN:113; AN:385-398). Moving it would need a new deviation after four benchmark results were opened (AN:104 "cannot be dropped after opening"), which would look self-serving. The outline accompanies it instead: the confound is stated in free text immediately before each print (abstract last free sentence; the Introduction's registered paragraph; the Conclusion's lead), and a free boundary-condition sentence follows it in the Conclusion. This follows CL:680-687 and CL:1180-1192. In the Conclusion the free sentence goes after IN-02, not between AB-04 and IN-02, because AN:113 records that IN-02 "follows AB-04 in the Conclusion".
- The Introduction paragraph that carries IN-01 and IN-02 must immediately precede the Contributions list (C54 (3), AN:112, AN:390); P1.3 is that paragraph, framed as the RQ paragraph whose RQ3 answer the registered sentences preview.
- The C55 policy is treated as decided (EP:30): the enumerations go to S8, the body keeps the category table, the keep-weight sentence (Section 6, abstract, Conclusion), the utilities sentence (Section 6), the Introduction's budget and start sentences, and the Conclusion's keep-weight and start sentences. The clause wording follows AN:286-304.

### 1.5 Opened registrations restored rather than moved

- The PREREG_v2 section 12 sentences, the section 11 Recipe verdict with its W0 qualifier, and T4/T5/T6 consequences were removed or paraphrased after their results were opened, without a record (AN:21, AN:135-141, AN:156-161, AN:431-440). For a mechanism-first paper the PREREG_v2 start control is the only completed repeated-draw evidence at the start boundary, so the outline restores V2-02 and V2-03 verbatim (Section 6, plus V2-03's body form in Section 3), the Recipe items (V2-04, V2-05, T-05, T-06) and V2-06 in the Conclusion. Restoring needs no deviation; C59 records the earlier paraphrase. Only V2-07 (a figure title) and V2-08's Conclusion clause move to the supplement. This departs from AN:271's recommendation to move the section 12 sentences to S8; the cost is about +2 lines against the paraphrase they replace (AU:168 measured 6.8 lines).
- V1-01 (PREREG_v1's fixed wording including "self-registered rather than filed with a third-party registry") has never been printed (AN:148); the outline prints it in the Limitations, where it also replaces the in-body registration ledger (AU:163-164; FG:61).

### 1.6 Displays

- Four floats, following FG:429-463: Fig. 1 design C as the page-2 existence proof (FG:138-188), the diagnostic Table 1 (FG:256-309), the configuration map kept with fixes (FG:60, FG:435), the numeric category table with every adversarial fix and sign-specific R5 marks (FG:311-350). The ledger and the per-draw forest go to the supplement (FG:61-63).
- Two mechanism-first changes to the recommended displays: Fig. 2 draws the default-start frontier y <= 2x instead of only the x = 0.5 line (TH:306-309, F15) and drops the "1 +/- 0.1" title claim, whose band was set with the values known and would reverse at +/-0.05 (ST finding 9; CL:452); W0's markers are described as starting on the promise (BUILT-IN).
- Table 1 carries the cap asymmetry in its caption (the uncapped twin trails the capped twins; CL:406, CL:421; ST finding 5), so the W0 leads cannot be read as start wins.
- The Instacart repeat-purchase baseline: a reference row in Table 1 plus one Limitations sentence (FG:410-425, option A), satisfying EP:29.

### 1.7 Reused scored evidence (no new computation)

- MUST items from ST Part 3: M1 (PREREG_v2 secondaries: calibration interaction positive in every draw; the raw twin beats the calibrated weighted arm in 30 of 30 draw x protocol cells) is printed in Section 4 P4.4; M2 (per-draw capped decompositions, including the Instacart c = 5 sign reversal) in Section 4 P4.1 (ST finding 2, finding 3).
- The facts that weaken the start story are printed in the body, not hidden: T = 300/600 closes the MAP@7 gap but not the rare gap; calibrated W0 is flat across caps while the twin gains from a cap; the start control's test-split direction (CL:23-29, CL:401-430, CL:1049-1063; ST findings 4-5).
- Every number in P.md comes from the audit reports, which read them from opened files or `numbers.tex` (TH, CL, ST, FG, AU citations above). The outline introduces no new number; the Discussion carries none.

### 1.8 Page budget method

AU:57-69 measured draft 13 section by section (text area about 46-47 lines per page; title and abstract to p. 1 y 525, about 34 lines). My text estimates are per paragraph and include a 7% allowance for theorem, list and paragraph spacing, calibrated against the gap between AU's summed text lines and the full 12 pages. Float heights are FG's measured or mock heights (FG:431-439), with the category table raised from 17.1 to 21 lines for real setting names (FG:328). Two reserves are explicit: 22 lines for outcome-dependent registered text (AU:546-553 measured a 20-line swing across mocks) and 12 lines of float-placement slack (FG:448-449). All figures must be re-measured on the full-layout mocks (FG:450-451; AN:243-245).

---

## 2. What I rejected, and why

1. **The factorial first, or a category table on page 2.** Panel 4 found the verdict matrix on p. 2 lost because its terms were undefined (AU:503; FG:459-461); it also makes the sealed, start-confounded result the headline, the pattern AU:639-643 warns against.
2. **Moving IN-02 (the registered start sentence) to S8.** It is a body-only obligation in three places; a move filed after the four benchmarks were opened reads as outcome-driven (AN:104, AN:113). Accompaniment achieves the scoping at no deviation cost.
3. **Keeping the name "Theorem 1".** The reviewers call it elementary (AU:386-400); the theory audit recommends Lemma / Proposition / Corollary (TH:271-296). The mapping costs one clause in C55 (7).
4. **Writing "predictions" for the factorial's categories in Section 2.** The bound does not cover the own-tuned twin (TH:344-346) and population theory predicts no calibrated difference (TH:187, TH:441). Any such prediction written now would be unregistered and, once the paper is completed after opening, open to a HARKing charge. The outline lets the bound predict only score-level quantities and states N1-N3 explicitly.
5. **A separate "prediction ledger" table (prediction, derivation, check, outcome, tier).** About 12-14 lines and it duplicates Table 1; the enumerated list P1-P5 / N1-N3 in P2.7 with matching run-in heads in Section 3 gives the same device for about 9 lines.
6. **Merging Fig. 1 and Fig. 2 into one per-label strip (FG design B).** It would drop the configuration map, the display that moved the significance item (FG:131-133).
7. **Related Work right after the Introduction.** It would push Proposition 2 to p. 4 and the mechanism past the page-2/3 window. Late related work has a Best Paper precedent (EC:385-388); it is given 0.75 page to meet the corpus floor.
8. **An answer-bearing heading for RQ3.** The answer is a registered verdict; any heading written after opening would be an unregistered paraphrase of it. RQ1 and RQ2 carry their (opened) answers; RQ3's heading stays neutral.
9. **Scoring the Santander N0 assets or any new training** (ST Part 3 D1-D11: DO_NOT_RUN). The confound is limited in wording (L-01 verbatim plus the K7 accompaniment), as ST:280 advises.
10. **Results and Discussion combined.** Forbidden by the task; P6 prints only registered sentences, a pointer and factual accompaniments; all readings go to P7.1 as scenario-conditional sentences with no new numbers.
11. **Keeping the G3a tail test in the body.** It is a different comparison that needs its own separating clause (PREREG_v4 section 7, AN:130); moving it with that clause to S8 saves about 4 lines (AU:565) and removes a three-tier paragraph reviewers found opaque (AU:172).
12. **Dropping the MLP entirely.** Kept as one clause: pairs with neither a leaf cap nor a boosting start show near-zero gaps, which scopes the phenomenon to boosters (FG:397); the full MLP material stays in the supplement (T-01).

---

## 3. Top 3 risks of this architecture

1. **"Elementary theory plus built-in confirmations" becomes the headline.** Reviewers already call the bound a one-line consequence of leaf clipping (AU:386-400; CL:278); a mechanism-first paper puts that bound on p. 3 and says openly that two of its "confirmations" are true by construction. Originality and significance scores can fall. Mitigation in P.md: present the bound as a pre-training feasibility check from metadata (TH:281), keep the sketch to four lines, lean on the registered checks that tie mechanism to consequence (T4 necessary condition, T5 common-weight saturation, PREREG_v3 popularity, PREREG_v2 start control), and position against Caplin et al. accurately (NV:23-28, NV:265-269, NV:289-294).
2. **The tier gap between mechanism and verdict.** Score-level slippage lives only in dated single runs (T3); the registered audit measures ranking consequences and decisions, and `code/factorial_analysis.py` computes no slippage quantity (FG:42-47, FG:556-567). Under S-B or S-D the bound accounts for slippage but not for the verdict, which can read as two papers. Mitigation: the optional C55 (6) descriptive diagnostic filed before opening (FG:373-385), or a plain statement of the gap in P9.2; the Discussion's S-B/S-D branches say explicitly that slippage describes how the weight fails to shift scores, not why the twin wins.
3. **Page-2 Fig. 1 is untested, and the registration workload before opening is heavy.** Two earlier replacements of Fig. 1 lost readers (FG:29-30, FG:566-567); design C must win the blind paired test (FG:211-237), and its fallback (design D) shows slippage only through a metric, which weakens a mechanism-first story. Separately, the outline depends on filing C55 (with the mapping clause), C57, C58 and C59, plus the Instacart W merge and several gates, before any sealed file is opened (AN:259-304; AN:446); if those slip, the structure is non-compliant on the day the results arrive.

A fourth, smaller risk: IN-02's second sentence prints under S-A and S-C and still reads causally to a hurried reader despite the accompaniment (CL:1180-1192); the architecture reduces but cannot remove this.

---

## 4. Points for Stage 2 to check

- The calibration-interaction range differs between reports: +0.0145 to +0.0339 (ST finding 8; AN:333, K22) against +0.0145 to +0.0366 (CL:35, CL:520, CL:949). P.md prints only the direction ("positive in every draw"); reconcile before any number is printed.
- The abstract lengths in P0 are counted by hand (full opening 129 words, short 79; typical S-B tail about 95-99 words). The longest S-C tail needs the short opening and possibly the C54 (2) fallback; the build gate must count.
- The Fig. 2 frontier y <= 2x holds "up to numpy's even-count median averaging" (TH:307); state that in the caption or draw it per label in the supplement.
- V2-02's registered text contains "pre-registered replication" (AN:135); the factorial's draws must never be called replications (AN:133). P.md adds a Supp. S8 note.
- The budget sentence's "none H" form can print a false clause (AN:254; AN:456); a pre-opening form fix is listed among the C55 items.

---

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_02_boundary/BOUNDARY.md (lines 1-80: instruction block and boundary table)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/EVIDENCE_PACK.md (all)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/OUTLINE_TEMPLATE.md (all)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/RUBRIC_OUTLINE.md (all)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/FABLE_NOTES.md (all)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_04_prereg/ANCHORS.md (all 529 lines)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_07_theory/THEORY.md (all)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_06_claim_evidence/CLAIMS.md (all)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_05_draft_audit/AUDIT.md (all)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_11_figures/FIGURES.md (all)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_09_literature/NOVELTY.md (lines 1-499: verdict, lineages, ruling, term conflicts, known vs open, citations, IR framing)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_10_ecir_corpus/ECIR_CORPUS.md (summary lines 1-39; sections C.1, C.2, C.4, C.5; structural recommendations; Findings facts; confidence and biggest concern)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_08_experiment_stats/STATS.md (section 0, Part 2, Part 3, confidence, biggest concern)
- C:/dev/capsel_run_2026-09-24/C55_draft.md (all)
- C:/dev/oss-d13/publications/ecir/main.tex (all 283 lines)
- C:/dev/oss-d13/publications/ecir/fx_text.tex (all)

## Sources NOT read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/P_draft13.md: NOT ACCESSED (isolation rule of the task).
- Any C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_* folder other than my own: NOT ACCESSED (isolation rule; none existed at my first listing).
- agents/w0_01_preservation/BASELINE.md, agents/w0_03_assets/ASSETS.md, agents/w1_12_reproducibility/REPRO.md: NOT ACCESSED (not required by the task; their digests in EVIDENCE_PACK B1, B2, B7 were used).
- STATS.md Part 1 (constants audit) and constants.json; NOVELTY.md sources list (lines 500-612); ECIR_CORPUS.md parts A, B and the deep-survey table C.3; ecir_corpus.json; claims.json; anchors.json: NOT ACCESSED (the parts used were sufficient).
- The registration files themselves (prereg/PREREG_v1-v6, deviations.md): NOT ACCESSED directly; every registered text and location was taken from ANCHORS.md, which quotes them with file:line.
- supplement.tex, supplement_extra.tex, numbers.tex, the mock PDFs, FIGURES' mock PNGs, the briefing units, panel folders, FABLE_BRIEF.md, inventory audits: NOT ACCESSED (their content reached me through the audit reports).
- No web access was used.

## Forbidden areas
- I did not open, list, grep, preview or hash any FORBIDDEN path: nothing under `C:/dev/capsel_run_2026-09-24/fx_results/`, `fx_logs/`, `fx_display_real_partial/`, the Drive `transfer/eb_results/factorial/`, or any `msc-thesis/experiments/*factorial*` folder; no queue file; no workstation A resource.
- The only directory listings I ran were of `fable_stage1/packs/`, `fable_stage1/agents/` and the audit folders named in the task (file names, sizes, line counts). Near-miss: none. No script was run except `ls`, `wc`, `grep`, `sed` and `cat` on allowed files, and `mkdir` for my own folder.
- No sealed fact appears in P.md or here; the four opened benchmark facts were not used beyond what the audit reports quote from draft text.

## Confidence
Medium: the registration mapping and the evidence tiers are taken from audits that cite file:line and were cross-checked against the draft source; the line budget is an estimate from one measured mock and synthetic float mocks, and whether design C of Fig. 1 beats the current figure with readers is unknown.

## Biggest concern
A mechanism-first paper makes its own core look small: the bound is a few lines from leaf clipping, two of its "confirmations" are true by construction, and every score-level measurement of slippage is a dated single full-data run, while the registered, multi-draw evidence (the factorial) measures ranking consequences and keep-or-drop decisions that the bound explicitly does not predict. Written honestly, as P.md does, this invites the reviewer summary "a known pathology, an API note, and a separate audit", and under S-B or S-D the mechanism accounts for slippage but not for the verdict. The architecture only holds together if the link between mechanism and audit is made explicit in registered form (the optional C55 (6) descriptive slippage diagnostic of the factorial arms, filed with its code before any sealed file is opened) or, failing that, if the paper states the tier gap plainly and lets the registered checks it already has (the realized-share necessary condition, the common-weight saturation check, the popularity check and the PREREG_v2 start control) carry the bridge. That filing window is the same one that must close C55, C57, C58, C59 and the Instacart W merge, so the decision cannot wait for the results.
