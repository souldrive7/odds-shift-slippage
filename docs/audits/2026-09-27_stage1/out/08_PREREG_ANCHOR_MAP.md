# 08 Preregistration anchor map

Stage 1 deliverable (Fable 5.1, integrator), 2026-09-26. Internal, not for sharing: contains local paths. Nothing in this file was derived from a sealed result.

**Source:** W0-04 Preregistration Guardian (`agents/w0_04_prereg/ANCHORS.md`, `anchors.json` 73 anchors, `build_anchors.py`). Registered documents unchanged (hashes in 01).

**Integrator digest**
- Ledger: PREREG_v1-v6 and C1-C54, C56 registered; C55 draft (print-location policy); C57 draft withdrawn; PREREG_v7 (E3) withdrawn, never to be registered; a dated withdrawal note and a correction deviation are pending.
- Draft 13 already breaks registrations for OPENED results: PREREG_v2 section 12's R1 and start-control R3 sentences paraphrased at main.tex:226 ("led" = R4 wording) in commits a0e54b8/176b104 after the PREREG_v2 results were opened; Recipe step 2's registered verdict and W0 qualifier deleted; T4 and T5/T6 Recipe consequences removed; supplement_extra.tex:372, :394, :410, :412 still claim the main text prints them -> restore or file C59.
- Draft 13's factorial layout breaks filed rules until C55 is filed (C54 (3) Introduction utilities sentence; C51 (3) Conclusion budget and utilities sentences; C49 (2)/PREREG_v6 6 (a)(b) statements in Section 6; Table 3 marks W/W0/N per C51 (4) and codes per C46 (2)); main.tex:219, :271 cite C55 as filed.
- A diagnostic table cannot replace the body's category table (PREREG_v5, PREREG_v6 6 (a)(b), C49 (1)).
- Code gap before opening: make_factorial_display.py:172-176 reads Instacart's weighted arm only from instacart_factorial.json; PREREG_v5 writes instacart_w_factorial.json; without a merge the Instacart two-start sentence, C51 (2)'s condition and the default-start keep verdict silently fall back.
- C54 (3) is inexact twice (timestamp after the opening; the utilities sentence never printed in the Introduction).
- Proposed pre-opening order: C57 withdrawal note -> C58 corrections (K1-K24) -> Grill -> C55 worded for the chosen Table 3 form -> C59 or restore -> code fixes (Instacart merge; [FX]/placeholder build gate; empty-S8 gate; Conclusion slot for 6 (d); abstract length gate; C46 (6) diagnostic) -> Supp. Table S-P rows -> SHA256SUMS alone.
- Section 5: 15 hard constraints for any restructure with anchor IDs; section 6: 24 risks with file:line.

---

## Full report (verbatim, w0_04_prereg/ANCHORS.md)

# W0-04 Preregistration Guardian: the prereg anchor map (Stage 1, 2026-09-26)

Outcome blindness held: no sealed file was opened, listed, grepped or previewed (see "Forbidden areas"). Every claim below
cites `path:line`. This map is read-only work; nothing outside this folder was written, and no fill, analysis or build
script was run. The only script run is `build_anchors.py` in this folder, which writes `anchors.json` and the table in
section 2 from one list.

Abbreviations used throughout:
- **M** = `C:/dev/oss-d13/publications/ecir/main.tex` (draft 13, branch d13, 627d2d7).
- **SX** = `C:/dev/oss-d13/publications/ecir/supplement_extra.tex`. This is the S8 text; the built `supplement.tex` carries the same S8 lines at +322 (e.g. SX:372 = supplement.tex:694).
- **FXT** = `C:/dev/oss-d13/publications/ecir/fx_text.tex`.
- **GEN** = `C:/dev/oss-d13/scripts/make_factorial_display.py`.
- **E27** = `C:/dev/odds-shift-slippage/publications/ecir/main.tex` (ecir27 816b81a, the filed 09-24 baseline that printed the PREREG_v2 fills).
- **DEV** = `C:/dev/odds-shift-slippage/prereg/deviations.md`.
- **PLAN** = `docs/ecir_plan.md:334-385` (the T1-T7 registration, 189925a).
- **CASE** = `docs/ecir_capsel_case_sentences.md`; **HAND** = `docs/ecir_capsel_hand_wording.md`.
- **FCS** = `code/fill_case_sentences.py`; **S11Q** = `code/apply_section11_qualifier.py`.
- **PSR** = `C:/dev/capsel_run_2026-09-24/pf/patch_startrec.py`.

Four findings the integrator must see first:
1. Draft 13 already drops registered PREREG_v2 print obligations (the section 12 sentences, the section 11 Recipe verdict and its W0 qualifier) and three T-series consequences (T4, T5, T6). It did so after those results were opened and **without any deviation** (risks R1-R4).
2. Draft 13 already violates filed C54 (3), C51 (3), C49 (2) and PREREG_v6 6 (a)/(b). Only the unfiled C55 would legalise its layout (risk R6).
3. The display generator never reads PREREG_v5's Instacart W analysis output. Unless a merge step is committed before opening, the Instacart two-start sentence, C51 (2)'s condition and Instacart's default-start verdict silently fall back (risk R12).
4. C54 (3) itself is inexact on two counts (risk R13). New item for the correction deviation.

---

## 1. Registration ledger

Times are UTC commit times as printed in Supp. Table S-P (SX:554-633) unless marked "local" (file mtime).

Result-opening timeline, used in the last column:
- T4/T6 results 09-15 11:07; T1 14:11; T5 14:47; T2/T3 16:54; G3a 16:57; G1a and XGB-default 17:17; T5b 18:42.
- P4 09-16 06:59; Instacart G1a (F2) 09-16 07:41.
- R-POP Santander 09-23 07:54; R-POP Instacart 09-24 10:04.
- PREREG_v2 replication 09-24 05:23.
- **PREREG_v4 four benchmarks opened 09-24 22:00 (P46).**
- Santander, bookmarks and Instacart factorial results: **sealed**.

| ID | date | what it fixes (one line) | status | filed relative to results |
|---|---|---|---|---|
| T1-T7 (PLAN:334-369, 189925a) | 09-15 09:03 (P04) | decision rules and registered text consequences of T1-T7 (MLP prior init, Instacart margins, customer split, realized shift, common weight, cap rule, booster dump) | registered | before any T result |
| Amendment (cdb6844) | 09-15 10:16 (P05) | subnormal flush (T1), double computation on AW, T2 on EB, T1b, T5b | registered | before any T result |
| T3 guard (93e6d09) | 09-15 10:31 | stricter T3 guard | registered (strengthening) | before the T3 result |
| PREREG_v1 (f4cc12e1) | 09-15 15:11 (P09) | G1a, G3a, XGB-default, P4; margins; decision words; abstract rule; fixed paper wording (section 6) | registered | after T4/T6/T1/T5; before G1a, G3a, XGB-default, P4 |
| Rows 1-12 (DEV:8-19) | 09-15/16 | execution differences of T1-T7 (flush, AW hardware, relaxed double computation, T2 move, T3 guard, T6 tie, T4 definitions, chain stop, T1 tie, T1b not run, T5b smoke test, V0) | registered records | mostly after the T results they describe |
| C1-C8 | 09-15 16:50 (P10) | G3a clarifications; XGB-default implementation | registered | before G3a and XGB-default |
| C9-C16 | 09-15 17:08 (P13) | G1a clarifications | registered | before G1a |
| C17-C18 | 09-16 03:41 (P18); C18 rewritten 06:59 (P20) | T7 not run; P4 conditional, then its run | registered | C18 rewrite after P4 |
| C19 | 09-16 07:07 (P22); extended 07:41, 09:55 (P24, P26) | tie-rule sensitivity and power reporting (G1a, Instacart) | registered | after the G1a primary result |
| C20-C30 | 09-16 21:59 (P28) | re-audit: registered consequences restored or disclosed (C20 T4, C21 T2, C22 T6, C23 T1, C24 G1a, C25 G3a word, C26 XGB-default, C27 P4, C28 S-P categories, C29 counts, C30 machines) | registered | after all T and PREREG_v1 results |
| PREREG_v2_capsel (75c75c50) + C32 | 09-17 15:12 (P29, P30) | selected-cap replication, W0 control, deployment protocol, margin 0.005, R1-R5, section 11 Recipe mapping, section 12 sentences | registered | after the full-data gaps (C22); before any governed output |
| C33-C35 | 09-17/18 (P30) | pre-run checks; sqrt retrain; the review-site abstract carries no numbers, so the T2 sentence goes to Section 3 | registered | before PREREG_v2 outputs |
| C36-C39 | 09-18 (P31) | rehearsal on the references; descriptive arms (N0, round budget); figure placement; audit corrections | registered | before T_a |
| C31 | 09-19 (P32a) | macros for the rewritten text (decomposition, AUC association, sqrt weight) | registered record | after results (chosen after) |
| C40 | 09-19 (P32) | prior information, second computation, off-list arms (Instacart W0 unregistered), provenance | registered | before T_a |
| C41 (a)-(k) | 09-19 (P33) | full-data W0 contrasts; start-control reading fixed before the draws; (d) section 11 qualifier; (e) conclusion wording; (i) causal wording withdrawn | registered | before T_a |
| C41 (l)-(q) | 09-20/21 (P34) | title and abstract freeze (EasyChair); presentation; (n) T3 sentence; (q) T4 reading | registered | before T_a |
| C42 | 09-21 (P35) | tooling; (e)/(g) hand wording approved; (j)/(k) descriptive statistics fixed | registered | before T_a |
| CASE and HAND | 09-18 and 09-21 (OpenTimestamps 09-21, C42 (i)) | the printed sentences of PREREG_v2 per category, and the hand forms | registered adjuncts (C41 (d), C42 (g)) | before T_a |
| PREREG_v3_rpop (ea272792) | 09-23 07:49 (P36) | R-POP criterion P1-P3 on Santander; Instacart out of domain; section 8 consequence | registered | after the capped decomposition; before any R-POP metric |
| PREREG_v3 addendum (5a3dd655) + filing-record note | 09-23 08:15 / 08:24 (P38) | reading of the Instacart probe (cases A-D); correction of section 0 | registered | after Santander R-POP, before Instacart |
| C43 | 09-24 05:23 (P39) | the analysis day: categories, fills printed as written, layers, qualifier | registered record | after the PREREG_v2 results |
| C44 | 09-24 10:04 (P40) | R-POP placement: supplement plus one Conclusion clause | registered | after both R-POP results |
| PREREG_v4_factorial (b8d81adc) | 09-24 13:59 (P41) | weight x start x budget factorial; categories; margins 0.005 / 0.02; section 6 sentences | registered | after PREREG_v2 and R-POP; before any factorial training |
| C45 | 09-24 14:55 (P42) | printed predicates, R5 sign forms, grouping, R3 name ban | registered | before any factorial result |
| C46 | 09-24 15:20 (P43) | group names; led/trailed meaning; reachability; interpretive sentences; recipe rule; diagnostic; Instacart naming | registered | before any factorial result |
| C47 | 09-24 21:53 (P44) | abstract composition (partly superseded by C48, C50) | registered | before any factorial result |
| PREREG_v5_factorial (fe408c48) | 09-24 21:55 (P45) | bookmarks; Instacart W from the default start; the two-start Instacart sentence | registered | before any factorial result |
| C48 | 09-25 00:14 (P47) | abstract pointer; rare statement to the Conclusion (superseded by C50) | registered | after the four benchmarks, before the rest |
| C49 | 09-25 00:53 (P48) | keep-weight rule applied; kept column; the verdict in the abstract, Section 6 and the Conclusion | registered | same |
| C50 | 09-25 01:15 (P49) | abstract composition (a)-(d); gloss corrected | registered | same |
| C51 | 09-25 02:13 (P50) | (1) Limitations timing, (2) Instacart W counts, (3) Conclusion contents, (4) two-clause verdict and marks, (5) R2/R4 wording | registered | same |
| C52, C53 | 09-25 03:55 (P51) | thread counts as executed; keep-verdict clause forms | registered | same |
| PREREG_v6_factorial (6afb702f) | 09-25 03:56 (P52) | milder weight (Wh, W0h); Instacart N0; sentences 6 (a)-(e) | registered | same |
| C54 | 09-25 06:19 (P53) | N0 clause wording; the 6 (d) fallback; interpretive sentences in the Introduction; S-I | registered (two inexact statements, risk R13) | same |
| **C55** | draft file 2026-09-25 18:58 local | print locations: the enumerations go verbatim to Supp. S8 | **unregistered draft**; number reserved by C56 (DEV:91) | written after the four benchmarks |
| C56 (2bff950) | 09-26 00:34 | interruptions, restarts, EB order; v5 W cancelled and the cancellation withdrawn | registered | after the four benchmarks, before the rest |
| C57 draft | 2026-09-26 09:18 local; archived at `docs/audits/2026-09-26_c57_withdrawn/` (816b81a) | cancellation of PREREG_v5 (b) | **withdrawn, never filed** | - |
| PREREG_v7 (E3) draft | 2026-09-25 20:09 local; code branch v7code (8cfb0cd) pushed to dev | N0 on Santander LightGBM and the four benchmarks | **withdrawn; will never be registered**; the dated note is pending | - |
| Correction deviation | - | RECONCILED.md section B as refuted, plus this map's R13 | **pending** | must precede opening |

## 2. Anchor map (73 anchors; the same rows as `anchors.json`)

Status vocabulary:
- **OK**: printed as registered.
- **PARAPHRASED**: printed, but not in the registered words.
- **MISSING**: registered to print, and absent.
- **MISLOCATED**: printed, but not where registered.
- **MISLABELLED**: wrong evidence label.
- **PARTIAL**: part of the obligation met.
- **PENDING-C55**: legal only once C55 is filed.
- **CHANGED**: differs from the last filed placement, without a record.

"May move" vocabulary:
- **body-only obligation**: a filed text names a body location.
- **may move to Supp verbatim under C55 (2)**: the C55 draft already plans the move.
- **Supp**: supplement by registration, or place free within the paper and supplement.
- **free**: unregistered.

| ID | Text / template (verbatim) | Registered by | Prints when | Result | Location in draft 13 | Status | Verbatim? | May move? | Depends on | Fill (script -> macro) | Deviation needed to move |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AB-01 | "On MAP@7, " + {C46 (4) budget sentence, first letter lower-cased, final period dropped} + ", and " + {C46 (4) start sentence, first sentence, lower-cased}[; on Instacart it {p'}] + "."  [+ AB-02 when its condition holds] | DEV:86 C50 (a); DEV:82 C46 (4); DEV:83 C47 (5); PREREG_v6_factorial.md:78-85 6 (c); DEV:90 C54 (1) | Always (one budget form x one start form); the N0 clause only when Instacart is in the start sentence's P list and PREREG_v6 (b) was analysed | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | M:71 Abstract (\FxAbstractInterp; placeholder FXT:43) | OK (slot present, placeholder text) | yes: registered forms; C47 (4) never shortens a registered sentence | body-only obligation (abstract) | After the unregistered opening (M:71, about 115 words, the only compressible text); before AB-03/AB-04; shares the 250-word budget (AB-07) | GEN abstract_interp() over interpretive() (INTERP_* constants) and ic_n0_clause() -> \nFxAbstractInterp | New deviation superseding C50 (a) and 6 (c)'s 'prints wherever the start sentence prints', filed before any sealed result is opened |
| AB-02 | "Whether a class weight pays therefore depends on where the booster starts." | DEV:82 C46 (4); DEV:87 C51 (2); PREREG_v6_factorial.md:83-85 6 (c) second bullet; DEV:86 C50 (a) keeps it | P list non-empty AND at least one P setting whose default-start comparison (W at B*; Instacart: PREREG_v5's W cell, C51 (2)) is H (R1/R4); Instacart counts only if W0 vs N0 on MAP@7 is R2 | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | Inside M:71 (abstract), M:84 (Introduction) and M:276 (Conclusion), via \FxAbstractInterp / \FxInterpStart | OK in its slots; LIVE RISK R12: Instacart W's analysis output is not read by the display, so Instacart can never meet the condition | yes (registered wording; 'depends on' is registered, not the withdrawn causal wording of C41 (i)) | body-only obligation (abstract, Introduction, Conclusion) | Second sentence of the start sentence; needs PREREG_v5 Instacart W (running on EB) analysed AND merged; C56 (1): its condition consumes Instacart W's category | GEN interpretive(): INTERP_START_DEPENDS, ic_counts | C55-type deviation before opening; cannot be dropped after opening |
| AB-03 | "On {settings} the weighted arm led its twin when started at its weighted prior." | PREREG_v4_factorial.md:93-95 section 6 (override); DEV:81 C45; DEV:83 C47 (3); DEV:86 C50 (b) | Settings where W0 is R2 at B60 but not at B* on MAP@7 (never Instacart); empty otherwise | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | M:71 (\FxAbstractOverride; FXT:44 empty) | OK | yes | body-only obligation (abstract; 'whatever the rest shows') | Between AB-01 and AB-04 | GEN abstract_override() -> \nFxAbstractOverride | Deviation superseding PREREG_v4 section 6's override and C50 (b) |
| AB-04 | "Under the registered rule (lead on MAP@7 or rare-label recall, and lead or stay within the margin on the other), from the default start the rule {X}; from the weighted prior it {Y}." with {X}/{Y} in C53's forms: "keeps the twin in every setting" \| "keeps the weight in every setting" \| "keeps the weight on {K} and the twin elsewhere" \| "keeps the weight on {K} and the twin on {T}, and it is undecided on {U}" (an empty part left out) \| "is undecided in every setting"; "the rule" reads "it" in the second clause | DEV:85 C49 (1); DEV:86 C50 (corrected gloss, (c)); DEV:87 C51 (4); DEV:89 C53; rule DEV:82 C46 (5) | Always; Instacart counts from both starts (C51 (2), C53), which needs Instacart W merged | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | M:71 Abstract; M:251 Section 6; M:276 Conclusion (all \FxKeepVerdict; the FXT:45 placeholder is the SUPERSEDED one-clause C49 form) | OK (three slots) | yes | body-only obligation in three places (abstract, Section 6, Conclusion: C49 (1)) | In Section 6 it precedes S6-09 (the milder weight's sentence prints 'without repeating its gloss') | GEN keep_sentences() / keep_clauses() / keep_verdict() -> \nFxKeepVerdict | New deviation superseding C49 (1)'s locations |
| AB-05 | "The milder weight $\sqrt{n_-/n_+}$, run on five of these settings, gave the same verdicts there." when every Wh/W0h verdict is decided and equals W/W0's; otherwise "With the milder weight $\sqrt{n_-/n_+}$ (five settings), from the default start the rule {X}; from the weighted prior it {Y}." (C53's forms) | PREREG_v6_factorial.md:86-90 6 (d) and :94-95; DEV:90 C54 (2) | When PREREG_v6 (a) is analysed; replaces AB-06; if the abstract still exceeds 250 words after the C47 (4) cuts it moves to the Conclusion only (C54 (2)) | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | M:71 (\FxAbstractMild; FXT:51). Conclusion fallback slot: MISSING at M:276 | PARTIAL: no Conclusion slot for the registered fallback (v7_check/report.md:23, C3) | yes | abstract -> Conclusion only through the registered fallback | Follows AB-04 | GEN v6_sentences(): ABSTRACT_MILD_SAME / ABSTRACT_MILD_DIFF -> \nFxAbstractMild | Fallback is registered; any other move needs a deviation |
| AB-06 | "Every primary factorial comparison is tabulated in the paper." | DEV:86 C50 (d); PREREG_v6_factorial.md:89-90 | When AB-05 does not print in the abstract | result-independent (its presence depends on whether PREREG_v6 output exists) | M:71 (\FxAbstractPointer; FXT:26 default; FXT:52 \unskip in placeholder mode) | OK | yes | abstract only | Its truth needs a category table in the paper (S6-04); if that table left the body, 'the paper' would have to include the supplement | GEN sentences(): ABSTRACT_TAIL -> \nFxAbstractPointer | - |
| AB-07 | "The abstract stays within 250 words: first by C47 (4) (only unregistered text is shortened); if it still exceeds 250 words, the sentence of (d) moves to Section 6 and the Conclusion." (C54 (2): the Conclusion only) | PREREG_v6_factorial.md:94-95; DEV:83 C47 (4); DEV:90 C54 (2) | Always | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened (length of the fills) | M:71 (rule over the whole abstract) | RISK: applied by hand, no gate; edge mocks reach 261-306 words (C57 REPORT.txt:266-279; R9 at :346-348) | n/a (rule) | n/a | The unregistered opening is the only compressible text | GEN count_words() (no gate in make_ecir.sh) | - |
| AB-08 | "Abstract \| confirmatory outcomes only, stated as supported / equivalent / inconclusive; numbers seen before registration are labelled exploratory in Supp. Table S-P" ("indeterminate" for G3a, C25; C24: the rule constrains wording, not inclusion); P4: "The abstract uses a range or 'about one fifth', not a point value." | PREREG_v1.md:43 and :123-124; DEV:60 C24; DEV:61 C25 | Only if a PREREG_v1 outcome or the P4 share enters the abstract | opened | Not used in M:71 | OK (not used) | wording rule | n/a | - | - | - |
| AB-09 | EasyChair record: title "Class Weights, Start Rule, and Textbook Inverse" and the 269-word abstract frozen 2026-09-21 (C35 calls the review-site abstract "registered at the review site") | DEV:71 C35; DEV:77 C41 (l), (p); publications/ecir/submission/abstract.txt (ecir27) | - | result-independent | Not in draft 13: M:63 title and M:71 abstract differ | DIVERGENT (the author must update EasyChair; handoff_2026-09-26_next_session.md:35) | n/a | free for the PDF; the EasyChair change is an author action | - | - | Not a plan deviation; a dated record of the EasyChair update is advisable |
| IN-01 | C46 (4) budget sentence: all H -> "Choosing each arm's cap and training budget on validation did not remove the default-start weight's cost."; none H and none incomplete -> "With its cap and training budget chosen on validation, the default-start weight trailed its twin by more than the margin at the median in no setting, so its cost at 60 trees depends on the budget."; otherwise -> "With its cap and training budget chosen on validation, the default-start weight still trailed its twin by more than the margin at the median on {H settings}, and not on {the others}." [+ ", and was analysed in too few draws on {settings}"]; no analysed H with some incomplete -> "... in no analysed setting, and was analysed in too few draws on {settings}." | DEV:82 C46 (4); DEV:83 C47 (5); DEV:90 C54 (3) | Always, over the seven factorial settings (never Instacart) | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | M:84 Introduction, paragraph before the Contributions (\FxInterpBudget; FXT:39); also inside AB-01. NOT in the Conclusion (M:276) | OK in the Introduction; the Conclusion copy is MISSING (C46 (4) and C51 (3) still require it) -> PENDING-C55 (3) | yes | body-only obligation (C54 (3) fixes the paragraph that precedes the list) | Precedes IN-02 in the same paragraph. Known defect: 'so its cost at 60 trees depends on the budget' prints even when W also leads at B60 (C57 REPORT.txt:346-348) | GEN interpretive(): INTERP_BUDGET_* -> \nFxInterpBudget | C55 (3) for the Conclusion; any other move a new deviation |
| IN-02 | C46 (4) start sentence: any P -> "From its weighted prior the weight led its twin on {P settings}[; on Instacart it {p'}]." [+ AB-02]; no P, all E -> "From its weighted prior the weight neither led nor trailed its twin by more than the margin in any setting."; no P, all H -> "Even from its weighted prior the weight trailed its twin by more than the margin at the median in every setting."; otherwise -> "From its weighted prior the weight led its twin in no setting, and the outcome varied by setting."; {p'} = C45's predicate with "its twin" -> "a twin also started at that prior"; incomplete: "; on Instacart its comparison with a twin also started at that prior was analysed in too few draws" | DEV:82 C46 (4); PREREG_v6_factorial.md:78-85 6 (c); DEV:90 C54 (1), (3); DEV:83 C47 (5) | Always | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | M:84 Introduction; M:276 Conclusion; inside M:71 (\FxInterpStart; FXT:40) | OK | yes | body-only obligation (abstract, Introduction, Conclusion) | Follows IN-01 in the Introduction; follows AB-04 in the Conclusion | GEN interpretive(), ic_n0_clause(), IC_N0_START / IC_N0_INCOMPLETE -> \nFxInterpStart | New deviation superseding C46 (4) and 6 (c) |
| IN-03 | C46 (4) utilities sentences: "On {settings}, from its weighted prior, the weight trailed its twin by more than the margin at the median on rare-tercile recall@7 but not on MAP@7." / "... on MAP@7 but not on rare-tercile recall@7."; no such setting -> no sentence | DEV:82 C46 (4); DEV:90 C54 (3) (Introduction, once); DEV:87 C51 (3) (Conclusion) | Settings where W0 at B* is H on exactly one utility | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | M:251 Section 6 only (\FxInterpUtility; FXT:41); not at M:84 or M:276 | PENDING-C55: violates filed C54 (3) (Introduction) and C51 (3) (Conclusion) until C55 (2)-(3) is filed | yes | to Section 6 only through C55 (2) | In Section 6 after AB-04 | GEN interpretive(): INTERP_UTIL_* -> \nFxInterpUtility (wrapped in \FxOpt) | C55, naming C54 (3) and C51 (3) as superseded (v7_check/report.md:21, C1) |
| S6-01 | Categories R1-R5 and the meaning of "trailed (led) its twin in every draw" (R1 or R4; R2), stated once where the categories are defined; C51 (5)'s phrase "every draw's point estimate below (above) zero and the median beyond the margin" | DEV:82 C46 (2); DEV:87 C51 (5); PREREG_v4_factorial.md:74-79 section 5; PREREG_v2_capsel.md:85-99 (categorize) | Always | result-independent | M:224 Section 6 ('How a registered comparison decides') | OK | C51 (5)'s phrase yes; the rest content | body-only while the category table is in the body ('where the categories are defined') | Must precede the first body use of led/trailed in fills (Table 3, M:226, the Section 6 statements) | static text | - |
| S6-02 | Reachability: on the smaller benchmarks "a draw's 90% interval can be wider than the MAP@7 margin, so the benchmarks can show a lead but rarely R3; a near-zero benchmark comparison is therefore expected to print as R5", stated before the results; PREREG_v5: C46 (3) "names bookmarks as the benchmark whose test set can resolve the margins" | DEV:82 C46 (3); PREREG_v5_factorial.md:57 | Always | result-independent | M:224 (four smaller benchmarks, 'we stated this before the results'); bookmarks appears only through its size rule at M:235 | PARTIAL: PREREG_v5 section 6's bookmarks clause not printed | content | body text; place not fixed | - | static text | none needed; add the bookmarks clause |
| S6-03 | C46 (3): "The realized mean within-draw standard error of each setting is reported beside its category." -> C54 (4): printed in Supp. Table S-I "which has the category table's layout", with a pointer from Section 6 | DEV:82 C46 (3); DEV:90 C54 (4) | Always | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | M:224 pointer '(standard errors: Supp. Table S-I)'; SX:528-534 Table S-I | OK (C54 (4)'s layout claim becomes false if Table 3 becomes the numeric V1: adversarial_v1.md:119) | n/a | Supp by C54 (4); the pointer stays in the body | Layout tied to S6-04's form | GEN write_se_table(), se_macros() -> tab_factorial_se_supp.tex | A C55 clause if Table 3's form changes |
| S6-04 | Body category table: "every registered category of the primary comparisons (both utilities, B60 and B*, each start, Instacart's cell)"; a kept column per start marking "W"/"W0" (weight kept), "N" (twin), "?" (undecided), an en dash (no comparison), for n-/n+ and for sqrt(n-/n+); a W0-against-N0 row with an en dash in both kept columns; "the category table prints the code beside the sentence"; the rare-label categories "per category, in the category table" | DEV:85 C49 (1); DEV:87 C51 (4); DEV:82 C46 (2); PREREG_v5_factorial.md:53-54; PREREG_v6_factorial.md:72-73 (a) and :76-77 (b); DEV:83-84 C47 (2), C48; C55_draft.md (1) | Always; the sqrt column and the N0 row when PREREG_v6 is analysed | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | M:228-233 Table 3 = fig_factorial_verdicts_ecir.pdf (placeholder fbox at M:232) | PARTIAL: the matrix prints words (twin / approx / weight / mixed / few) and the verdict as keep / drop / ? (GEN:344-361), not C51 (4)'s W / W0 / N marks, and not the code beside the sentence (C46 (2)); Table S-F (SX:503-509) does print W / W0 / N | marks and codes as registered | body-only obligation ('the body's category table': PREREG_v5, PREREG_v6 6 (a), (b)); a diagnostic table cannot replace it | AB-06 'tabulated in the paper'; S6-01 definitions; Figure 3 carries the R5 signs if one R5 mark is used (V1) | GEN draw_verdicts(), verdict_rows(), GLYPH, KEEP_GLYPH; numeric alternative docs/audits/2026-09-26_table3/patch_v1.py (prototype only, not reusable: adversarial_v1.md:108, :183) | C55 (1), worded for the chosen form (ANCHORS.md section 4) |
| S6-05 | Headline (PREREG_v4 section 6 with C45): "From the default start with a fixed 60-tree budget the weighted arm {p}; with its cap and budget chosen on validation it {p}. Started at its weighted prior it {p}." ({p}: C45 predicates, C46 (1) group names, "(n = k)") | PREREG_v4_factorial.md:87-91; DEV:81 C45; DEV:82 C46 (1); DEV:85 C49 (2) (Section 6); DEV:86 C50 (left the abstract); DEV:87 C51 (3) (left the Conclusion) | Always | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | SX:495 (S8 only, \nFxThesis); absent from M | PENDING-C55 (filed C49 (2) still puts it in Section 6) | yes (verbatim in S8) | may move to Supp verbatim under C55 (2); the registered 'thesis sentence of the abstract and conclusion' then leaves the main text, which C55 must say (v7_check/report.md:24, :100) | Label at SX:494-495 | GEN sentences(): PART_TEMPLATE, predicate_statement() -> \nFxThesis | C55 (2) |
| S6-06 | Full rare-label statement: "On rare-tercile recall@7, " + the headline's form on the rare-label utility | PREREG_v4_factorial.md:93 ('reported in the same form beside each'); DEV:81 C45; DEV:84 C48; DEV:85 C49 (2); DEV:86 C50 | Always | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | SX:496 (\nFxThesisRareLead), labelled '(C45, C48)' | PENDING-C55; the label should read '(PREREG_v4 section 6, C45)' (v7_check/report.md:107, C8) | yes | may move to Supp verbatim under C55 (2) | Beside S6-05 | GEN sentences(): RARE_LEAD -> \nFxThesisRareLead | C55 (2) |
| S6-07 | Instacart sentences (PREREG_v5): "On Instacart, uncapped with 60 trees, from the default start the weighted arm {p}; started at its weighted prior it {p}." and "On rare-tercile recall@7 on Instacart, uncapped with 60 trees, from the default start the weighted arm {p}; started at its weighted prior it {p}." | PREREG_v5_factorial.md:55-56; DEV:85 C49 (2); DEV:87 C51 (3); superseded form PREREG_v4_factorial.md:92-93 | Needs PREREG_v5 (b) W analysed AND merged into the Instacart input; otherwise GEN prints PREREG_v4's W0-only form | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | SX:497 (\nFxThesisIc, \nFxThesisRareIcLead) | PENDING-C55; LIVE RISK R12 (merge gap) | yes | may move to Supp verbatim under C55 (2) | PREREG_v6 6 (b) prints 'after PREREG_v5's Instacart sentences' (S6-08) | GEN ic_sentence(): INSTACART_V5_TEMPLATE; layout_of() decides by an arm 'w' in the Instacart file's summaries (GEN:172-176) | C55 (2), and a merge step committed before opening |
| S6-08 | N0 sentences (PREREG_v6 6 (b)): "On Instacart, with both arms started at the weighted arm's prior, the weighted arm {p}." and "On Instacart's rare-tercile recall@7, with both arms started at the weighted arm's prior, the weighted arm {p}." | PREREG_v6_factorial.md:74-77 | When PREREG_v6 (b) is analysed | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | SX:498 (\nFxIcNzero, \nFxIcNzeroRare) | PENDING-C55 (6 (b) says Section 6, after the Instacart sentences) | yes | may move to Supp verbatim under C55 (2) | After S6-07 | GEN v6_sentences(): IC_N0_TEMPLATE / IC_N0_RARE_TEMPLATE | C55 (2) |
| S6-09 | Milder weight's keep-weight sentence (PREREG_v6 6 (a)): "With the milder weight sqrt(n_neg/n_pos) (Santander LightGBM and the four benchmarks), from the default start the rule keeps {X}; from the weighted prior it keeps {Y}." (C53's forms; after AB-04, without repeating its gloss) | PREREG_v6_factorial.md:66-68 | When PREREG_v6 (a) is analysed | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | SX:499 (\nFxMildKeepVerdict) | PENDING-C55 | yes | may move to Supp verbatim under C55 (2) | Written to follow AB-04 in Section 6 | GEN v6_sentences(): MILD_KEEP | C55 (2) |
| S6-10 | Milder weight's leads (PREREG_v6 6 (a)): "With the milder weight the weighted arm led its twin in every draw on {utility} {from the default start \| from its weighted prior} at {budget} on {S}", further groups "; on {utility} ...", ending with a period | PREREG_v6_factorial.md:68-71 | Any R2 of Wh or W0h, either utility, either budget | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | SX:499 (second argument, \nFxMildLeads) | PENDING-C55 | yes | may move to Supp verbatim under C55 (2) | After S6-09 | GEN v6_sentences(): MILD_LEAD_HEAD, MILD_LEAD | C55 (2) |
| S6-11 | Milder weight's headline and rare-label statements in C45's forms, and every category of (a), in the supplement | PREREG_v6_factorial.md:71-72 | When (a) is analysed | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | SX:500 (\nFxMildThesis, \nFxMildThesisRareLead); Table S-H SX:519-526 | OK (supplement by registration) | yes | Supp by registration | - | GEN v6_sentences(), write_mild_table() | - |
| S6-12 | "Keep the weight only if it beats its twin on one utility fixed in advance and is within the margin or ahead on the other; otherwise keep the twin." | DEV:82 C46 (5) | Always | result-independent | M:255 Recipe step (2) (\FxRecipeRule; FXT:53 lower-case fallback) | OK | yes | body (Recipe); the C55 re-wording in v7_check/report.md:100 names 'its Recipe C46 (5)'s rule' | If the Recipe disappears in a restructure, C46 (5) needs a named new place | GEN RECIPE_RULE -> \nFxRecipeRule | New deviation if there is no Recipe |
| S6-13 | C46 (6) descriptive diagnostic: "the within-label AUC of W, W0 and N at their B* selections on the full-data fits (test rows), per prevalence tercile, and the within-label AUC of the released Santander pair at c = 2" | DEV:82 C46 (6) | Registered as descriptive; decides nothing | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened (full-data fits of PREREG_v4) | No slot in M, SX or GEN | MISSING (no code, no slot) | content | Supp (place not fixed) | - | none; write and commit the code before opening, so the reading is not chosen after the results | none to place it in Supp |
| S6-14 | PREREG_v4 section 5 secondary comparison: "the twin at the same configuration as the weighted arm (as in PREREG_v2)" - its categories | PREREG_v4_factorial.md:73 | Always | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | No table prints it (GEN computes the same_config cells) | MISSING (v7_check/report.md:25, C5; a Table S-J is proposed at :100) | categories | Supp (place not fixed) | - | GEN CMPS = ('own', 'same_config'); \nFx...Same... macros | none to place it in Supp |
| S6-15 | PREREG_v4 section 4 secondary metrics (MAP@3/5/10, NDCG@K, P@K, PSP@K), descriptive, per-draw point differences | PREREG_v4_factorial.md:63-67 | Always | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | SX:511-517 Table S-G | OK | n/a | Supp | - | GEN write_secondary_table() | - |
| S6-16 | PREREG_v4 section 7: G3a and the rare-label utility are different comparisons; "the paper says so where both appear" | PREREG_v4_factorial.md:101-104 | Wherever both appear | result-independent | M:253 ('Registered in PREREG_v1, a different tail test compared ...') | OK | content | moves with the passage | - | static | - |
| S6-17 | C46 (7): Instacart's fixed cell "is named in the text as 'the one registered cell on the 4,000-label data', with the note that its full-data result was known at filing, so its draws check stability" | DEV:82 C46 (7) | Always | result-independent | M:267 Scope ('reaches the \nInLabels-label Instacart only through one registered cell, whose W and W0 draws recheck known full-data results'); M:71 'one Instacart cell' | PARAPHRASED (content present, the quoted name not used) | advisable (C46 (7) quotes the name) | body text (place free) | - | static | - |
| S6-18 | Per-comparison sentences R1/R4 "the twin led in every draw", R3 "the two stayed within the margin in every draw", R2 "the weighted arm led in every draw", R5 "the direction depended on the draw", incomplete "too few draws were analysed"; C45's predicates and R5 sign forms; "(n = k)" after the sentence; "in every setting" only if all share it; groups named (C46 (1)); no "at least one setting"; R3's name never in prose | PREREG_v4_factorial.md:81-86; DEV:81 C45; DEV:82 C46 (1); DEV:83 C47 (5) | Inside every assembled statement (AB-01..05, IN-01..03, S6-05..10) | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | Through GEN only | OK | yes (forms) | n/a (form rules) | - | GEN SENTENCE, PREDICATE, wording(), group_names(), across_statement(), predicate_statement() | - |
| S6-19 | Banned words: PREREG_v4 section 6 ("causes", "explains", "is responsible for" for the start or the budget, "fails" without "from the default start", "never", "free", "harmful" without its margin, "replication" for these draws); PREREG_v4 section 5 and PREREG_v2 section 10 ("significant", "confirmed"; "equivalent" for R3); C41 (i): no causal start wording; no "odds-shift" | PREREG_v4_factorial.md:78-79, :96-97; PREREG_v2_capsel.md:98-99; DEV:77 C41 (i); DEV:81 C45 | All outcome text, generated or hand-written | result-independent | All of M and SX | OK (a scan of M and SX found no banned use in outcome text) | n/a | n/a | - | GEN check_words() guards generated sentences only; hand-written text is unguarded | - |
| V2-01 | Categories of the replication and the start control: "(R1)", "(R3)" with ranges; cross-setting rule; "(n = k)"; no "significant"/"confirmed" | PREREG_v2_capsel.md:85-102 section 10; DEV:79 C43 (a) | R1 in all three settings, Delta0 R3 (C43) | opened (2026-09-24 05:23 UTC, Table S-P P39) | M:226 Section 6 ('Repeated draws at the selected caps (PREREG_v2)'); SX:372 (category macros); Table S-D SX:351-370 | OK (codes printed) | codes yes | body mention free; categories in Supp by C43 | - | numbers.tex \nCapsel*Category (make_tables.py) | - |
| V2-02 | Section 12 R1 sentence as filled: "In the pre-registered replication, on Santander LightGBM the twin exceeded the identically calibrated weighted arm by more than $0.005$ $\mapseven$ in every draw (\nCapselSlgbmMin{} to \nCapselSlgbmMax{}); on Santander XGBoost ...; on Instacart .... The full-data runs are a reference, not draws." (plan text: "In each of five 90% training-row draws, the unweighted twin at the validation-selected cap exceeded the identically calibrated weighted ranker by more than 0.005 MAP@7 (difference a to b).") | PREREG_v2_capsel.md:114-115 section 12; CASE:6-7, :27, :34-35; FCS repl_result() (fill_case_sentences.py:45-67); DEV:79 C43 (b) ('printed as written') | Category R1 in all three settings | opened | PARAPHRASED at M:226 ('the twin led in all five 90% training-row draws (R1): by ...'; 'led' is section 12's R4 wording; no reference sentence). E27:209 printed the fill verbatim. Removed in d13 commit 176b104 (2026-09-24 15:40 UTC), after the results; no deviation | PARAPHRASED (unrecorded post-result change) | yes: CASE:6-7 'Do not reword a sentence to fit the outcome; if a sentence has to change, record the change in prereg/deviations.md' | restore in the body, or move verbatim to Supp (the S8 paragraph at SX:372) under a post-result deviation | \nCapsel{Slgbm,Sxgb,Ic}{Min,Max} | FCS [REPL-RESULT] (the placeholder is no longer in M) | New post-result deviation (proposed C59), or restore |
| V2-03 | Start control (Delta0 R3) as filled: body "Started at its own weighted prior the same weight comes within the margin of its twin (\Supp{S8}), so the initial score is part of what the comparison measures." and decision "Started at its own weighted prior the weighted arm was within $0.005$ $\mapseven$ of the twin (\nCapselSlgbmWzeroMin{} to \nCapselSlgbmWzeroMax{}), so the weight and its initial score have to be reported together." (section 12 R3: "The two arms differed by less than 0.005 MAP@7 in every draw.") | PREREG_v2_capsel.md:48-49, :117; CASE:39-45; HAND:58-75 (option A); FCS start_control() :92-110; DEV:79 C43 (b) | Delta0 R3 | opened | PARAPHRASED at M:226 ('W0 stayed within the margin in every draw (R3, ...), the twin ahead in each'); E27:166 and E27:209 printed the fill | PARAPHRASED (unrecorded) | yes (as V2-02) | restore, or move verbatim to Supp under a post-result deviation | - | FCS [START-CONTROL], [START-CONTROL-DECISION] | As V2-02 |
| V2-04 | Section 11 mapping for R1: "for MAP@7 at the validation-selected cap, keep the unweighted twin"; filled form "In our replication the twin met that bar in every draw of every setting, so we would not keep the weight for this utility" | PREREG_v2_capsel.md:104-108 section 11 ('Recipe step 2'); CASE:51-58; FCS recipe_verdict() :70-78; HAND:43-44 | Category R1/R4 | opened | MISSING at M:255 (Recipe (2) now holds C46 (5)); E27:229 printed it. Removed in d13 commit a0e54b8 (2026-09-24 14:24 UTC), after the results | MISSING (unrecorded) | yes | registered for Recipe step 2 -> body obligation; a move needs a post-result deviation | A single-utility (MAP@7) verdict beside C46 (5)'s two-utility rule: must be scoped 'for MAP@7 at the validation-selected cap' to coexist | FCS [RECIPE-VERDICT] | Restore, or post-result deviation (proposed C59) |
| V2-05 | Section 11 W0 qualifier appended to V2-04: "..., for the weight as LightGBM applies it by default; started at its weighted prior the weight was not worse." | PREREG_v2_capsel.md:109-111; CASE:76-83; S11Q; DEV:77 C41 (d); DEV:79 C43 (b) | Delta0 R2/R3 while Delta R1/R4 (met: R3 and R1) | opened | MISSING (E27:229 printed it) | MISSING (unrecorded) | yes ('the registered wording') | moves with V2-04 | Appended to V2-04 | S11Q | As V2-04 |
| V2-06 | Conclusion verdict: "and in the pre-registered replication the twin led in every draw." | CASE:68-74; FCS conclusion_verdict() :81-89; DEV:77 C41 (e) | All settings R1/R4 | opened | MISSING at M:276 (E27:252 printed it) | MISSING (fixed before T_a in the case document; not a plan sentence) | author-approved wording | Conclusion per CASE; a move needs a record | - | FCS [CONCLUSION-VERDICT] | Record in the post-result print deviation |
| V2-07 | Figure 3 title: "At the validation-selected caps the unweighted twin led its weighted arm in every training draw." | FCS fig3_title(); HAND:41 | All settings R1/R4 | opened | M:237-249: the PREREG_v2 figure is only the fallback (M:247 caption '[FX placeholder ...]') and leaves the body once fig_factorial_map_ecir.pdf exists; SX:372 'Figure~3 of the main text draws every draw' then becomes false. E27:215 printed the title | AT RISK | author-approved wording | the figure may move to Supp (every draw is in Table S-D) if SX:372 is corrected | - | FCS [FIG3-TITLE]; publications/shared/make_fig_capsel.py | Record |
| V2-08 | Step 3d sentences (approved 2026-09-22): Section 6 "and the two stayed inside the registered margin in every draw of the control"; Conclusion "though on the full data the Instacart twin still leads (single runs)" | docs/ecir_capsel_analysis_runbook.md:424-449 (2i); PSR; DEV:79 C43 (b) | Delta0 R3 | opened | MISSING in Section 6 and the Conclusion (M:226 has 'the twin ahead in each'; M:155 says 'at c=5 the twin still leads W0' in Section 3); E27:223, E27:252 | MISSING (unregistered, fixed before T_a to separate single runs from the registered verdict) | author-approved wording | free (unregistered), but the removal should be recorded with V2-02..07 | - | PSR | Record |
| V2-09 | Section 7 secondary metrics (direction only): "raw MAP@7 of both arms, P@7, R@7, NDCG@7, recall@7 on the rarest-prevalence third of labels, share of cells stored at exactly 1.0, the 2x2 calibration interaction (W_cal - W_raw) - (N_cal - N_raw), the one-sided comparison W_cal - N_raw, and tie-rule sensitivity" | PREREG_v2_capsel.md:62-65; DEV:78 C42 (k) | Always | opened | SX:372 labels P@7, R@7, NDCG@7 and rare recall 'Not registered (dated 2026-09-21)'; the tie sensitivity is printed; the per-draw raw MAP@7, share at 1.0, interaction and one-sided contrast are NOT printed; make_fig_capsel.py:12-13 says the one-sided contrast 'stays in Supp. Table S-D' (false) | MISLABELLED + MISSING (RECONCILED.md:722 D1.1; refutation_claude.md:47, :159-161) | direction only | Supp | - | capsel_draws.py outputs (/draws/*/interaction, /one_sided_Wcal_minus_Nraw) | Correction deviation (proposed C58) |
| V2-10 | Sections 8 and 10 descriptives: SD of Delta over draws, mean within-draw SE, draws below -eps, Experiment B and own-cap categories (descriptive), eps = 0.0015 sensitivity, test-split categories | PREREG_v2_capsel.md:67-74, :100-102; HAND:81-90 | Always | opened | SX:372 | OK | n/a | Supp | - | numbers.tex macros | - |
| V2-11 | Section 8: "all Delta_s values, median, min, max, number > 0, number > eps, number < -eps" | PREREG_v2_capsel.md:68 | Always | opened | Table S-D SX:351-370 (tab_capsel_body.tex) | OK | n/a | Supp | - | capsel_draws.py table bodies, make_fig_capsel.py merge | - |
| V2-12 | Section 5 full-data W0 contrasts (S1, S2; uncapped and c = 2): Delta0 = N - W0, DeltaStart = W0 - W, raw MAP@7, share at 1.0 (secondary, descriptive) | PREREG_v2_capsel.md:48-49; DEV:77 C41 (a) | Always | opened | M:145-150 (Table 1, Santander LightGBM W0 columns), M:155 (XGBoost W0 uncapped), SX:278-282 | OK (M:155 'outside any plan except the start control') | n/a | Supp or body | - | capsel_extra.py start_control_full blocks -> numbers.tex | - |
| V2-13 | "No deployment-protocol twin value, no capped draw, no Santander XGBoost c=2 twin value and no W0 (start-at-weighted-prior) value had been computed." | PREREG_v2_capsel.md:8-11 | - | result-independent | SX:349 repeats it | MISSTATEMENT (RECONCILED.md:563 B1; refutation_claude.md:33 adds CatBoost Balanced) | n/a | Supp text | - | static | Correction deviation (proposed C58) |
| V2-14 | "Results generated after 2026-09-24T14:59:59Z are not reported." | PREREG_v2_capsel.md:83 | Always | result-independent | Constraint on any PREREG_v2-governed number | OK (C43 (d): the descriptives were computed on 2026-09-24) | n/a | n/a | - | - | - |
| V1-01 | "Before computing the corresponding results, we committed written analysis plans (hypotheses, primary contrast, margin, decision rule) to our development repository; each plan's commit precedes the result files it governs. The review mirror is a single anonymous snapshot, so Supp. Table S-P lists every plan file with its SHA-256 and the commit order. The plans were self-registered rather than filed with a third-party registry. Results seen before registration are labelled exploratory in Supp. Table S-P, and deviations are listed there." | PREREG_v1.md:127-133 section 6 ('Paper wording (fixed)') | Always | result-independent | Not printed verbatim anywhere (d13 or E27); its substance partly at M:205 (Table 2 caption), M:271, SX:546 (S-P caption); 'self-registered ... third-party registry' absent | MISSING (pre-existing, no deviation) | yes ('fixed') | place not fixed (the Registration paragraph is natural) | - | static | Print it, or a post-result deviation (proposed C59) |
| V1-02 | G1a sentences: C4 supported, C2 supported (Santander); Instacart equivalent | PREREG_v1.md:89-94; DEV:60 C24 | As the outcomes printed | opened | SX:430, SX:432 | OK | yes | Supp by C24 | - | numbers.tex | - |
| V1-03 | G3a outcome word "indeterminate" | PREREG_v1.md:110-114; DEV:61 C25 | Outcome indeterminate | opened | M:253; SX:448 | OK | yes (the registered word) | place free | - | numbers.tex \nTail* | - |
| V1-04 | "Descriptive: PSP_w@7 ..., tail recall@7, coverage@7, exposure Gini (Santander tail = 8 labels), the full frontier with intervals. Threats stated: the critique of the Jain propensity model (Schultheis et al. 2022); the Instacart top-4,000 labels are the tail of the head; ties in S." | PREREG_v1.md:115-118 | Always | opened | SX:448 prints tail recall and coverage; Gini, PSP_w and the frontier are not printed; no Schultheis 2022 entry in the bibliography | PARTIAL (RECONCILED.md:728 D1.7) | content | Supp | - | santander_tail_utility.json /descriptive | Correction deviation, or print |
| V1-05 | XGB-default: reading D "robust to library defaults"; "min_child_weight is a hessian sum, scaled by w in the weighted arm"; "the booster parameters of one label are dumped to the supplement" | PREREG_v1.md:60-65; DEV:62 C26; DEV:78 C42 (f) | Always | opened | SX:450 (reading and the hessian statement); the booster dump is absent | PARTIAL (dump open since C42 (f)) | content | Supp | - | - | - |
| V1-06 | P4: the share over draws 0-5 "as a range"; label "a stability replication whose expectation was informed by draws 0-2" | PREREG_v1.md:120-125; DEV:63 C27 | Always | opened | M:128 (range, Section 3); M:124 (Figure 1 caption, slippage range, C41 (q)); SX:466 (label) | OK | label yes | range free; label Supp | - | numbers.tex \nOddsShareDraw* | - |
| V1-07 | Power at twice the margin, and the five-permutation tie-rule sensitivity, for each primary contrast | PREREG_v1.md:34, :37; DEV:46 C19 | Always | opened | SX:430, SX:432, SX:448 | OK | n/a | Supp | - | numbers.tex | - |
| V1-08 | T5b "prior information seen (smoke test)" | PREREG_v1.md:24; DEV:18 row 11 | Always | opened | SX:410; Table S-P P15 (SX:568) | OK | content | Supp | - | - | - |
| T-01 | "(b) Otherwise the released pair stays and the text states that prior initialization and lr 3e-4 also fail. Santander MLP: the same flag at the released lr, supplement only." | PLAN:337-344 (189925a); DEV:59 C23 | Outcome (b) | opened | SX:374; M:130 ('whose unweighted MLP fails to learn') | OK | content | Supp by C23 | - | numbers.tex | - |
| T-02 | T2: "the Instacart share stays in the abstract with its tie note" -> C35: "stated in the body instead (Section 3)" | PLAN:345-350; DEV:57 C21; DEV:71 C35 | Condition held (C35) | opened | M:128 Section 3 ('On Instacart the promised shift accounts for \nIoddsShare\% of the drop' and '\nIStieCellsExactOne\% ... stored at exactly $1.0$, at least $K$ in every Instacart row'); SX:376 quotes the rule | OK | content (the share and the tie note) | body-only (C35 names Section 3) | - | numbers.tex | Post-result deviation to move it to Supp |
| T-03 | T3: "If the grouped repair is within 0.010 of the released value, one sentence with the number goes to Limitations" | PLAN:351-355; DEV:77 C41 (n) | Change <= 0.01 (held) | opened | M:269 (Strength of the evidence); SX:378 | OK | content | body-only (Limitations) | - | numbers.tex \nScustDiff | Post-result deviation |
| T-04 | T4: "Fig. 2B uses this axis and the 'pays only where' statement stays" -> C20: "The reconstruction states the necessary condition in the body"; C41 (q): Section 6 states it as "the inverse does not pay below a realized share of one half" | PLAN:356-360; DEV:56 C20; DEV:74 C38; DEV:77 C41 (q) | Rule held (94eac34) | opened | MISSING from M (removed in a0e54b8, 2026-09-24 14:24 UTC; E27:205 had it); SX:394 says 'the statement stands in Section~6 of the main text' (false); the figure is in Supp (SX:380-385) | MISSING (unrecorded) | content (the necessary-condition reading, in the direction C41 (q) fixed) | body (C20) | - | numbers.tex \nnInvHelped, \nnTwinPoints | Restore one clause, or post-result deviation and fix SX:394 |
| T-05 | T5: "If more than 1% of cells saturate, Recipe (1) notes that a common weight also saturates." | PLAN:361-363 | Held (Santander) | opened | M:128 Section 3 has the common-weight sentence; Recipe (1) at M:255 does not (E27:229 had it there); SX:410 says 'Recipe (1) of the main text notes that a common weight saturates too' | MISLOCATED | content | Recipe (1) by registration | - | numbers.tex \nScommonSatOnePct | Restore in Recipe (1), or deviation and fix SX:410 |
| T-06 | T6: "Recipe (2) states this rule; if the selected arm is below its twin beyond the paired interval, Recipe (2) recommends the unweighted twin." | PLAN:364-367 | Held (the twin ahead) | opened | M:255 Recipe (2) states the factorial's selection (each arm's cap and budget) and C46 (5), without T6's twin recommendation; SX:412 says 'Recipe (2) of the main text recommends the twin' | MISSING (unrecorded) | content | Recipe (2) by registration | Shares Recipe (2) with V2-04 and S6-12 | - | Restore (merged with V2-04), or deviation and fix SX:412 |
| T-07 | T7 optional, not run; no result exists and none is cited | PLAN:368-369; DEV:44 C17 | - | result-independent | Nothing cites T7 | OK | n/a | n/a | - | - | - |
| V3-01 | P1 consequence as relocated by C44: report and Table S-R in the supplement; the main text carries one Conclusion clause, "a popularity bias that a registered check confirms on Santander", citing Abdollahpouri et al. 2017; no Related Work sentence | PREREG_v3_rpop.md:130-134 section 8; DEV:80 C44 | P1 on Santander | opened | Changed in d13: M:253 Section 6 now carries 'a registered check (PREREG_v3) measured ... \nRpopSArpGainPct\% above the twin's ...'; M:276 Conclusion 'a small popularity effect (PREREG_v3)' without the citation; SX:468 and Table S-R (SX:470-483) as C44 placed them | CHANGED (unrecorded against C44); check_claims.py:246-266 passes vacuously because 'registered check confirms' is absent | content | free within C44's scope once recorded | - | numbers.tex \nRpop* | Record (amend C44), post-result |
| V3-02 | Addendum: "Every Instacart number is therefore reported as an out-of-domain probe, never as a test of the theorem."; Case A: "reported in the same table as Santander, labelled out-of-domain"; "No Instacart number is described as confirming or refuting Theorem 1(c)." | PREREG_v3_rpop_ADDENDUM_instacart.md:12-28, :51-59 | Wherever an Instacart R-POP number appears | opened | SX:468; Table S-R caption SX:472; the body names no Instacart R-POP value | OK | content | moves with any Instacart R-POP number | - | - | - |
| V3-03 | Categories P1-P3, and the filing-record correction of 2026-09-23 | PREREG_v3_rpop.md:115-119, :149-172 | - | opened | SX:468 ('Inputs seen before filing ...'); Table S-P P36-P38 (SX:603-605) | OK | n/a | Supp | - | - | - |
| L-01 | "In the factorial only Instacart has a twin started at the weighted arm's prior; elsewhere a lead from the weighted prior does not separate the weight from the start." | PREREG_v6_factorial.md:91-92 6 (e) | Always | result-independent | M:267 Scope (verbatim); a paraphrase also at M:251 | OK (the correction proposes a sentence after it: RECONCILED.md:570 B8) | yes | body-only obligation (Limitations) | - | static | New deviation |
| L-02 | Timing statement: C45-C47 before any factorial result; C48-C51 after the four smaller benchmarks and before any Santander, bookmarks or Instacart result; the printing rules (C45, C46) written while PREREG_v4 trained; "PREREG_v6, C52 and C53 were filed after the four smaller benchmarks' results and before any other"; the abstract's composition fixed by C47-C50 before the primary results | DEV:87 C51 (1); PREREG_v6_factorial.md:92-93 6 (e); DEV:86 C50 | Always | result-independent | M:271 Registration | OK with RISK: it cites the unfiled C55 ('C45--C55', 'C48--C55') | content | body-only obligation (Limitations) | Must list every print-rule deviation filed before opening (C55, and C58/C59 if filed) | static | - |
| CO-01 | The Conclusion prints the keep-weight sentence (AB-04) and the start sentence (IN-02) | DEV:85 C49 (1)-(2); DEV:87 C51 (3); C55_draft.md (3) | Always | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | M:276 (\FxKeepVerdict \FxInterpStart) | OK | yes | body-only obligation | - | GEN | - |
| CO-02 | The Conclusion prints the budget and utilities sentences (IN-01, IN-03) | DEV:82 C46 (4); DEV:87 C51 (3) | Always | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | Absent at M:276 | PENDING-C55 (3) | yes | removable only by C55 (3) | - | GEN | C55 (3) |
| CO-03 | A Conclusion slot for PREREG_v6 6 (d) when it leaves the abstract (C54 (2)) | PREREG_v6_factorial.md:94-95; DEV:90 C54 (2) | Abstract over 250 words after the C47 (4) cuts | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | No slot at M:276 | MISSING (v7_check/report.md:103, C3: \FxOpt{\nFxConclMild}) | yes | registered fallback | - | GEN would need a Conclusion macro | - |
| SP-01 | "Supp. Table S-P lists every plan file with its SHA-256 and the commit order"; three categories: registered / not registered (dated) / chosen after the results | PREREG_v1.md:131-133; DEV:64 C28 | Always | result-independent | SX:544-636, rows P01-P53 (to C54); SX:485 'P41 to P53' | PARTIAL: no rows for C55, C56, the correction deviation and the withdrawal note | n/a | Supp (registered location) | - | static | - |
| SP-02 | "The registered sentences, verbatim (deviation C55)" block: its label paragraph and labelled items | C55_draft.md (unfiled) | When factorial_numbers.tex exists | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | SX:494 label; SX:495-500 items; SX:487 skips an empty item silently | UNREGISTERED (C55 unfiled) | yes (items) | Supp | - | SX \SuppFxItem over GEN macros | C55 |
| G-01 | Principle: "no registered sentence leaves the paper and its supplement" | C55_draft.md; handoff_2026-09-26_next_session.md:37-38 | Always | result-independent | All | Broken today for V1-01, V2-02..07, T-04..06 (ANCHORS.md section 6) | n/a | n/a | - | - | - |
| G-02 | Cut-offs and forms: "a setting with fewer than five draws by then is analysed with '(n = k)' or reported incomplete; nothing is retrained after the cut-off" (PREREG_v4: 2026-10-01 12:00 JST; PREREG_v5/v6: 2026-10-02 12:00 JST) | PREREG_v4_factorial.md:118-119; PREREG_v5_factorial.md:70-71; PREREG_v6_factorial.md:112-114 | Always | sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened | Through GEN forms | OK | forms yes | n/a | - | GEN n_note() | - |
| G-03 | Section and object names inside registered texts: "Section 6" (C49 (2), C51 (3), C54 (4), PREREG_v6 6 (a), (b), (d), C41 (q)), "Section 3" (C35), "Section 4" (PREREG_v3 section 8), "Recipe (1)/(2)" (T5, T6, PREREG_v2 section 11), "Supp. S8", "Table S-F/S-I/S-P", "the Introduction, the Contributions and the Conclusion" (C46 (4), C54 (3)) | as listed | Always | result-independent | M section numbering as in draft 13 | OK while the numbering is unchanged | n/a | a restructure that renumbers or removes these objects must map them in a filed deviation | - | - | A mapping clause in C55 / C59 |

## 3. Placeholder and fill-script inventory

### 3.1 Placeholders in draft 13

The factorial macros come from `factorial_numbers.tex`, which GEN writes; it does not exist in `publications/shared/figures/` today. So every `\Fx*` below currently prints its FXT placeholder. Every entry depends on sealed results unless marked.

**main.tex**

| location | placeholder | defined / fallback | script -> function | danger |
|---|---|---|---|---|
| M:31 | input of `factorial_numbers.tex` (`\IfFileExists`) | absent -> FXT placeholders | GEN write_macros() | none gated (D5) |
| M:71 | `\FxAbstractInterp` | FXT:19 / FXT:43 | GEN abstract_interp() <- interpretive(), ic_n0_clause() | AB-02's condition needs Instacart W merged (D7) |
| M:71 | `\FxAbstractOverride` | FXT:20 / FXT:44 (empty) | GEN abstract_override() | - |
| M:71, M:251, M:276 | `\FxKeepVerdict` | FXT:21 / FXT:45 | GEN keep_sentences() -> keep_clauses(), keep_verdict() | FXT:45 is the superseded one-clause C49 form (D8) |
| M:71 | `\FxAbstractMild` | FXT:31, FXT:25 empty / FXT:51 | GEN v6_sentences() | no Conclusion fallback slot (CO-03) |
| M:71 | `\FxAbstractPointer` | FXT:32, FXT:26 default text / FXT:52 `\unskip` | GEN sentences() (empty when AbstractMild prints) | depends only on whether v6 output exists |
| M:84, M:276 | `\FxInterpStart` | FXT:15 / FXT:40 | GEN interpretive(), ic_n0_clause() | D7 |
| M:84 | `\FxInterpBudget` | FXT:14 / FXT:39 | GEN interpretive() | D9 |
| M:251 | `\FxInterpUtility` | FXT:16 / FXT:41 | GEN interpretive() | placed against C54 (3) (R6) |
| M:255 | `\FxRecipeRule` | FXT:17 / FXT:53 | GEN RECIPE_RULE constant | result-independent |
| M:232 | Table 3 image `fig_factorial_verdicts_ecir.pdf` | fbox "[FX placeholder: the verdict matrix ...]" | GEN draw_verdicts(), verdict_rows() | fbox not gated (D5); keep/drop words instead of C51 (4) marks (D11) |
| M:237-249 | Fig. 3 `fig_factorial_map_ecir.pdf` | fallback `fig3_capsel_ecir.pdf`, caption "[FX placeholder ...]" (M:247) | GEN draw_figure() | the PREREG_v2 figure leaves the body; SX:372 then misprints (R5) |
| M:53 | `\anonurl` | set (slug B771) | - | result-independent |

- **Defined in FXT but unused in M:** `\FxThesis`, `\FxInstacart`, `\FxRare`, `\FxRareIc`, `\FxOverride`, `\FxRareShort`, `\FxKeepVerdictShort`, `\FxMild`, `\FxMildLeads`, `\FxNzero`, `\FxNzeroRare` (FXT:9-13, 18, 22, 27-30). The S8 block uses the `\nFx*` macros directly.
- **Not placeholders:** `numbers.tex` macros from `publications/shared/make_tables.py`. They hold opened results (`\nCapsel*`, `\nStart*`, `\nRpop*`, `\nOddsShareDraw*`, ...) and are already filled.

**supplement_extra.tex**

| location | placeholder | defined / fallback | script -> function | danger |
|---|---|---|---|---|
| SX:488-493 | input of `factorial_numbers.tex` and `\providecommand` guards | the whole block is skipped if the file is absent; SX:542 prints the fallback sentence | GEN | - |
| SX:495-500 | S8 items: `\nFxThesis`, `\nFxThesisRareLead`, `\nFxThesisIc` + `\nFxThesisRareIcLead`, `\nFxIcNzero` + `\nFxIcNzeroRare`, `\nFxMildKeepVerdict` + `\nFxMildLeads`, `\nFxMildThesis` + `\nFxMildThesisRareLead` | `\SuppFxItem` (SX:487) skips an item whose first macro is empty | GEN sentences(), v6_sentences() | silent skip (D6); label at SX:496 (R19) |
| SX:508 | `tab_factorial_body.tex` (Table S-F) | - | GEN write_body_table() | - |
| SX:516 | `tab_factorial_secondary_body.tex` (Table S-G) | - | GEN write_secondary_table() | - |
| SX:519-526 | `tab_factorial_mild_categories_supp.tex` (Table S-H) | whole table skipped if absent | GEN write_mild_table() | - |
| SX:533 | `tab_factorial_se_supp.tex` (Table S-I) | - | GEN write_se_table(), se_macros() | C54 (4) layout claim (S6-03) |
| SX:538 | `fig_factorial_rare_ecir.pdf` | - | GEN draw_figure(rare) | - |

**Opened fills, already present** (all depend on opened results):
- SX:367: `tab_capsel_body.tex` (Table S-D), from `code/capsel_draws.py` and the merge in `publications/shared/make_fig_capsel.py`.
- SX:405, SX:425, SX:443, SX:461, SX:480: the twin-shift, cap-select, stacker, XGB-default and R-POP table bodies, from `make_tables.py` and the result files.

### 3.2 PREREG_v2 fills (present in E27, absent from draft 13)

| placeholder | E27 location | script -> function |
|---|---|---|
| `[REPL-RESULT]` | E27:209 | FCS repl_result() |
| `[START-CONTROL]` | E27:166 | FCS start_control() |
| `[START-CONTROL-DECISION]` | E27:209 | FCS start_control() |
| `[RECIPE-VERDICT]` | E27:229 | FCS recipe_verdict(), plus S11Q for the section 11 qualifier |
| `[CONCLUSION-VERDICT]` | E27:252 | FCS conclusion_verdict() |
| `[FIG3-TITLE]` | E27:215 | FCS fig3_title() |
| step 3d sentences | E27:223, E27:252 | PSR (category R3) |

- All were run on 2026-09-24 (DEV:79 C43 (b)), and the sentences were printed as written.
- Draft 13 has neither the placeholders nor the filled text. `make_ecir.sh:85` therefore cannot notice the loss.

### 3.3 Dangers recorded by past audits (read, not re-run)

- **D1 Cross-setting sentences (FCS).** The fill script's cross-setting sentences are wrong for mixtures of categories (DEV:78 C42 (e); HAND:29-56). The hand wording governs them.
  - For PREREG_v2 the categories are uniform (R1, R1, R1; start control R3), so the script's sentences stand (HAND:43-44).
  - A restructure that reprints them must not modify FCS (HAND:9-10).
- **D2 `check_rows.sh` targets the old body.** `C:/dev/capsel_run_2026-09-24/pf/check_rows.sh` applies the prepared layers in the five outcome rows S1-S5 and reports stale anchors (runbook:365-366, :406). It targets the E27 body.
  - There is no anchor check for draft 13's factorial fills.
  - A restructure needs its own check that every macro slot of section 2 appears once, with its registered punctuation (C41 (m) did this for the old six placeholders).
- **D3 Per-row page fit.** The body must end on page 12 in every outcome row (runbook:398-415). For the factorial this is measured on mocks by `displays_2026-09-25/fit_mocks_displays.py` and `trackw_build.sh` (clean, mixed, w0_leads, incomplete, hybrid, v6_same, v6_diff).
  - The full-layout mocks are missing from that set.
  - On them, d13 has 2.2 free lines (w0_leads_full) and spills to page 13 (incomplete_full) (`docs/audits/2026-09-26_table3/adversarial_v1.md:46-56`).
- **D4 Abstract length.** Edge outcomes reach 261-306 words (`docs/audits/2026-09-26_c57_withdrawn/REPORT.txt:266-279`). GEN has count_words(), but no gate uses it.
- **D5 Placeholders are not gated.** `publications/ecir/make_ecir.sh:85` greps `\[[A-Z][A-Z0-9-]{3,}\]` in main.tex, supplement_extra.tex and tab_capsel_body.tex only. Neither `[FX]` (two letters) nor the fbox text "[FX placeholder: ...]" matches, and fx_text.tex is not scanned. A build with every factorial placeholder in place passes the gate.
- **D6 Empty S8 items disappear.** `\SuppFxItem` (SX:487) drops an empty item silently; v7_check/report.md:106 (C9) asks for a gate.
- **D7 Instacart W is never read (live gap).**
  - GEN reads Instacart W only when `instacart_factorial.json` holds an arm `w` (GEN:172-176, 469-494).
  - PREREG_v5's Instacart W analysis writes a separate `instacart_w_factorial.json` (`--setting instacart_w`; REPORT.txt:223-226). It runs from the commands of fx_queue_eb_v5.sh lines 28-35 (DEV:91 C56 (1)). I did not open the queue scripts.
  - The C57 report called this "latent ... now moot". The withdrawal of the cancellation made it live again.
- **D8 Superseded placeholder.** FXT:45 is the superseded C49 one-clause verdict. Page-fit mocks that fall back print a registered-looking sentence in the wrong form.
- **D9 A registered budget sentence can be false.** Its none-H form says "so its cost at 60 trees depends on the budget", which is false when W also leads at B60 (REPORT.txt:346-348). Any fix has to be filed before opening.
- **D10 The V1 prototype is not code for the analysis day.** Its levels are constructed and it crashes (KeyError 3) when N0's draws are not a subset of W0's (adversarial_v1.md:108, :183).
- **D11 The body table uses the wrong marks.** GEN KEEP_GLYPH (GEN:357-361) prints keep / drop / ?. C51 (4)'s W / W0 / N marks appear only in S-F and S-H.
- **D12 A claim check now passes by default.** `scripts/check_claims.py:246-266` returns None when "registered check confirms" is absent. Draft 13's rewording of the R-POP clause therefore escapes it; the check passes because its text window is gone.

## 4. Pending registrations before any sealed result is opened

### 4.1 Proposed order, and what each step needs from the author

The results arrive 09-26 to 09-28; the training cut-offs are 10-01 12:00 JST (PREREG_v4) and 10-02 12:00 JST (PREREG_v5/v6). Every step below comes before any Santander, bookmarks or Instacart factorial file is opened.

| # | item | depends on the final plan? | author needs to | recommendation |
|---|---|---|---|---|
| 1 | **C57 = dated withdrawal note** covering the C57 draft and PREREG_v7 (E3) (text in 4.4) | no | approve the text; approve the write under prereg/ and the push to dev | **Recommended: file now**. Using number C57 for the note keeps the ledger gapless and explains the archived C57 draft. |
| 2 | **C58 = correction deviation** (items in 4.3) | no | approve each correction sentence and the paper edits they imply (M:96, :116, :219, :267; SX:216, :274, :282, :341, :349, :372) | **Recommended: file now**; it is records-only and does not depend on Grill |
| 3 | Grill decides the architecture | - | decide Table 3's form (d13 matrix / numeric V1 with fixes F1-F9 / other); whether the S8-only supplement behind the anonymous repository is enough (ADDENDUM section 5, item 1) | - |
| 4 | **C55 = print locations of the factorial** (clauses in 4.2) | **yes** | approve the final wording | file right after Grill, before opening |
| 5 | **C59 = print locations of the opened registrations** (PREREG_v1 section 6; PREREG_v2 sections 11-12 and the case/hand sentences; T4, T5, T6; C44) (4.5) | yes | choose "restore in body" or "move verbatim to S8" per item | **Recommended: restore the short Recipe items (V2-04, V2-05, T-05, T-06, T-04 clause) in the body, and move the section 12 sentences (V2-02, V2-03, V2-06, V2-07) verbatim to S8 under C59**. The Recipe items are body obligations; the section 12 sentences are long. |
| 6 | Code before opening | yes (layout) | approve the commits | see the list after this table |
| 7 | Ledger | no | approve | Table S-P rows for C55-C59 (with hashes), update "P41 to P53" (SX:485), fix Table 2 (M:219) and the Limitations (M:271); then `SHA256SUMS.txt` in its own commit (project rule: regenerated alone, in its own commit) |
| 8 | EasyChair record (optional) | no | update the title and abstract on EasyChair | one dated line in the ledger when done |

Code needed before opening (step 6):
- the Instacart W merge (D7);
- the `[FX]` / fbox build gate (D5);
- the empty-S8-item gate (D6);
- a Conclusion slot for 6 (d) (CO-03);
- the abstract-length gate (D4);
- the code for the C46 (6) diagnostic (S6-13);
- a writer for the secondary comparison, Table S-J (S6-14), if the author wants it;
- for V1: the table writer with per-cell "(k)" and the asserts of adversarial_v1.md:158-183.

### 4.2 C55: the clauses whose wording depends on the final plan

The source text is `C:/dev/capsel_run_2026-09-24/C55_draft.md`. The fuller replacement row is `v7_check/report.md:100`. The Table 3 evidence is `docs/audits/2026-09-26_table3/REPORT.md:115-127` and `adversarial_v1.md:110-129`.

| clause | d13 word-coded matrix (keep) | numeric V1 main table | "diagnostic table" instead of a category table |
|---|---|---|---|
| (1a) "The body's category table prints every registered category of the primary comparisons (both utilities, B60 and B*, each start, Instacart's cell) and the arm the keep-weight rule keeps per start ..., and ... the milder weight's kept arm and W0 against N0." | stays | stays | **cannot stand**. PREREG_v5:53-54, PREREG_v6:72-73, :76-77 and C49 (1) require a body category table. Moving it to Supp would mean superseding three registered texts after the four benchmarks were opened. Not recommended; keep a category table and add the diagnostic beside it. |
| (1b) "It is a word-coded matrix whose key maps every word and fill to its code (R1 and R4 by fill, R5 by its sign pattern, incomplete and '(n = k)' marked)." | stays; add "a cell analysed in fewer than five draws by a corner mark, its count in Supp. Table S-F" (v7_check:100) | replace with "Each category is a mark that the caption maps to its code: R1 and R4 by different marks, one mark for R5, whose draws' signs Figure 3 and Supp. S8 show, and incomplete and each cell's '(n = k)' marked" (adversarial_v1.md:127); or sign-specific R5 marks (then re-measure the width) | n/a |
| (1c) "The numeric table stays in Supp. Table S-F." | stays | replace with "Beside the marks it prints each arm's calibrated mean over the analysed draws at B* (Instacart: its cell). The means are descriptive and enter no rule. The median differences stay in Supp. Table S-F." Also say whether bold and sd are printed (adversarial F4/F5 recommend neither). | n/a |
| (1d) not in the draft: "This replaces C46 (2)'s 'the category table prints the code beside the sentence'; the sentences print in Supp. S8." | **must add** (d13 prints no code beside a sentence) | **must add** (adversarial_v1.md:116) | n/a |
| (1e) not in the draft: "the verdict prints 'keep' ..., 'drop' ..., '?' ... and an en dash ... This replaces ... the marks W, W0 and N of C51 (4) and PREREG_v6 6 (a)." (v7_check:100) | **must add** (GEN:357-361 prints words) | not needed (V1 prints W / W0 / N; adversarial_v1.md:20, :117) | n/a |
| (1f) C54 (4)'s "Supp. Table S-I, which has the category table's layout" | true (S-I shares the settings x start x budget layout) | **add** "Supp. Table S-I keeps the settings x start x budget layout that C54 (4) calls the category table's layout" (adversarial_v1.md:119) | n/a |
| (1g) the N0 row | as drawn | "W0 vs N0" label, W0's mark only, "N0" in the N column (adversarial F6); otherwise C54 (1)'s "led ... trailed" misreading returns | n/a |
| (2) Section 6 prints the keep-weight sentence and C46 (4)'s utilities sentence; the headline, the full rare-label statement, the Instacart sentences, the N0 sentences and the milder weight's sentence and leads print verbatim in S8 | same in all forms. It must name the superseded rules: C49 (2), C50's "printed verbatim in Section 6", C51 (3), PREREG_v6 6 (a) and (b). It must say that PREREG_v4 section 6's headline, "the thesis sentence of the abstract and the Conclusion", then leaves the main text (v7_check:21-24). Add "and its Recipe C46 (5)'s rule" (v7_check:100). | same | same |
| (3) the Introduction prints the budget and start sentences (with 6 (c), C54 (1)); the Conclusion the keep-weight and start sentences | same. Must say the utilities sentence moves from the Introduction to Section 6, superseding C54 (3) (it never printed in the Introduction: R13). Must say the Conclusion drops the budget and utilities sentences (C46 (4), C51 (3)) and gains the 6 (d) fallback slot (C54 (2); v7_check:23). | same | same |
| (4) the abstract is unchanged | stays | stays | stays |
| (5) not in the draft: the secondary comparison's categories in Supp. Table S-J (v7_check:25, :100) | optional; **recommended** (otherwise S6-14 stays unprinted) | same | same |
| timing | replace "Filed before any Santander, bookmarks or Instacart result was opened" with "Filed after the four PREREG_v4 benchmark results had been opened and before any Santander, bookmarks or Instacart result was opened" (RECONCILED.md:572 B10) | same | same |
| mapping (new) | only if the restructure renumbers sections or drops the Recipe. Map "Section 6", "the Introduction ... Conclusion" and "Recipe" to their new names (G-03). | same | same |

### 4.3 The correction deviation (proposed C58)

Sources: `docs/audits/2026-09-26_inventory/RECONCILED.md:556-588` (section B) and `refutation_claude.md:21-50, :232-248`. The DEV line numbers are verified against the current `prereg/deviations.md`.

| # | where | misstatement (short) | correction (short) | source |
|---|---|---|---|---|
| K1 | PREREG_v2_capsel.md:10-11, printed at SX:349 | "no deployment-protocol twin value ... no W0 value had been computed" | Uncapped deployment twin values existed (09-09). There were three earlier weighted-prior starts: the MULAN XGBoost cells at w = r, the thesis LightGBM 'balanced' arm, and CatBoost Balanced. | B1; refutation:33 |
| K2 | PREREG_v4_factorial.md:22-23 | 0 (iv) "Nothing about any configuration of section 2 ..." | **Inexact**, not false. The Santander full-fit 60-tree cells repeat earlier runs; W's B60 cap (c = 2) and the twin's (c = 5 in 5 of 5 draws) were known. | B2; refutation:34 |
| K3 | PREREG_v4_factorial.md:18-20 | 0 (ii) rare-tercile recall seen only in the draws | The full-data c = 2 / c = 5 macros existed unprinted (numbers.tex:2667-2668, 2697-2698, 2727-2728) | B3 (narrowed); refutation:35 |
| K4 | PREREG_v6_factorial.md:28-29 | N0 exists "at c = 2" | N0 also exists at c = 1 and 5, uncapped, and on the draws (never scored). The test-split values (-0.0043 / -0.0069 / -0.0072) favour the weight beyond the margin at c = 2 and 5. | B5 |
| K5 | PREREG_v6_factorial.md:30-31 | "nothing started at logit(pi_j) + ln w_j for this weight" | The MULAN XGBoost sqrt(r) cells used the automatic intercept, which under the pinned version 3.2.0 is that weighted prior; the runtime version is not recorded | B6 |
| K6 | PREREG_v6_factorial.md:26-27 | "weighted_sqrt in PREREG_v2's draw directories" | It is a full-data retrain (C34), not a draw | B7 |
| K7 | PREREG_v6_factorial.md:91-92, printed at M:267 (and M:251) | 6 (e) sentence incomplete | Keep the registered sentence. Add: "A twin started at the weighted prior begins ln w_j away from the best constant of its own loss ... (C41 (b))". Add the Instacart cap asymmetry (uncapped N 0.2565 against c = 5 0.2979; W0 flat). | B8; refutation:29, :40 |
| K8 | DEV:73 C37 (a) and DEV:75 C39 | "N0 ... in the five draws ... reported"; XGBoost "N0" | The N0 draws and the uncapped N0 were trained twice and never scored. The XGBoost "N0" starts at logit(pi_j), the twin's start. The N0 arms were first written into the governed `outputs_capsel_draws/` and moved later (n0_run1.log:125), which "kept apart" omits. | B11, B12; refutation:119, :151, :248 |
| K9 | DEV:76 C40 (c) | the draw-0 pair "descriptive" | Trained on workstation A 09-19 and never scored. The array check: the unweighted arm is identical to AW's and the weighted arm differs (handoff_2026-09-26_next_session.md:92). | B13 |
| K10 | DEV:77 C41 (i) | "a single full-data intervention per setting" | Except the five registered Santander LightGBM W0 draws | B14 |
| K11 | M:116; SX:216; DEV:67 C31 with SX:341 | "Our XGBoost runs set the default start ..."; the count "of their cells" | Santander XGBoost only; the MULAN and synthetic XGBoost keep the automatic intercept. The 13 cells are 9 default-start LightGBM (of 22) and 4 weighted-prior XGBoost (of 11). M:116 is a clarification, not a falsehood. | B15; refutation:45 |
| K12 | DEV:69 C33 (a); SX:216 | XGBoost 3.2 stops at logit -2.0 | Seen on synthetic data only; every recorded Santander W0 intercept is 0 | B16 |
| K13 | DEV:70 C34; SX:274 | the retrain values | Computed outside the canonical result files; unpinned | B17 |
| K14 | SX:282 | "computed twice for the initial-score arms and once for the round-budget arms" | Twice for the uncapped and c = 2 arms and for XGBoost W0; once for c = 1 and c = 5, the sqrt arms, XGBoost N0 and the round budget | B18; refutation:238 |
| K15 | SX:282 (`\nStartLgbmCOneShared`) | the c = 1 same-start value read as unresolved | At c < 2 an N0 first tree may be replaced by the prior constant; reported without a reading | B19 |
| K16 | M:96 | "N0, a twin from W0's start (Instacart, Section 6)" | "(in the factorial on Instacart; full-data Santander runs in Supp. S8)" | B20 |
| K17 | M:219 (Table 2), M:271, SX:485, SX:494 | cite the unfiled C55; the seen-before column | File C55 first; add "the Santander N0 runs" | B21 |
| K18 | SX:372 | P@7, R@7, NDCG@7 and rare recall "Not registered (dated 2026-09-21)" | Registered as direction-only secondaries (PREREG_v2_capsel.md:62-63); only the sign-agreement count is C42 (k)'s. DEV:78 C42 (k)'s "which no registered rule reads" holds for decisions only. | refutation:47, :159-161 |
| K19 | publications/shared/make_fig_capsel.py:12-13 | the one-sided contrast "stays in Supp. Table S-D" | No column carries it | refutation:127, :247 |
| K20 | DEV:88-90 (C52-C54), C55_draft.md | "Filed before any Santander, bookmarks or Instacart result was opened" | True but incomplete: add "after the four PREREG_v4 benchmark results had been opened" | B10; refutation:42 |
| K21 | **DEV:90 C54 (3)** (found by this map) | "the interpretive sentences (budget, start, utilities) print once there ..., as they have since 2026-09-24 23:55 UTC (before any factorial result)" | (i) The budget and start sentences have been in that paragraph since 2026-09-24 15:40 UTC (d13 commit 176b104, before any result). 05f1508 at 23:55:07 UTC only removed a duplicate from the Contributions item, and that was after the four benchmarks had been opened at 22:00 UTC (Table S-P P46, SX:626). (ii) The utilities sentence never printed in the Introduction: at 176b104, 05f1508 and 627d2d7 it is only in Section 6 (M:251). | this map (`git show 176b104/05f1508:publications/ecir/main.tex`) |
| K22 | PREREG_v2 section 7 secondaries | never printed | Print per draw in S8: raw MAP@7 of both arms, share at 1.0, the calibration interaction (+0.0145 to +0.0339), the one-sided W_cal - N_raw (negative in 30 of 30). Label them registered, direction only, printed after the results. | RECONCILED D1.1; refutation:159 |
| K23 | PREREG_v1.md:115-118 (G3a descriptives, threats) | Gini, PSP_w and coverage partly unprinted; the Schultheis 2022 critique uncited | Print them in the G3a paragraph (SX:448) or record the omission | RECONCILED D1.7 |
| K24 | inventory records | the `eda.json /timing_benchmark` pilot pair (100 Instacart labels, 09-07) that SX:216 uses; the Instacart MLP seed-42 pod CPU rerun | records note (P) | refutation:145-150 |

Dropped:
- B4: not upheld (refutation:36).
- B9: moot once E3 is withdrawn. If it is kept, fix the line reference to draft:68 (refutation:41).

### 4.4 Dated withdrawal note (proposed C57)

Proposed row, in the style of C52-C56, with no time-zone names:

> C57 | Drafts withdrawn before filing (2026-09-26) | Two drafts were written and withdrawn before registration, and before any Santander, bookmarks or Instacart result was opened; both are kept in the project records so that their existence is visible. (1) PREREG_v7_factorial (E3): an unweighted twin started at the weighted prior (N0) on Santander LightGBM and the four PREREG_v4 benchmarks, caps {2, 5, uncapped}. It was drafted on 2026-09-25, with code on the branch v7code (8cfb0cd). An adversarial check (v7_check/report.md) found two P0 and ten P1 defects. Among them, its cap set was fixed after the Santander N0 values had been read, and W0's side was already known on four of its five settings. It was withdrawn on 2026-09-26 and will not be registered. Its queues refuse to run without a committed plan and were never started, and no configuration was trained. (2) A deviation drafted under this number, cancelling PREREG_v5 (b) (Instacart's weighted arm from the default start). It was withdrawn with the cancellation (C56 (1)), because without that arm the condition of C46 (4)'s second start sentence (C51 (2)) could not be met. The draft is archived at docs/audits/2026-09-26_c57_withdrawn. No configuration, arm, draw, metric, margin, category, rule, setting, sentence form or condition changes.

Author decision: file it under C57 (recommended), or as an unnumbered note.

### 4.5 Print locations of the opened registrations (proposed C59), if not restored

Draft 13 removed or changed these after their results were opened, with no record:

| anchor | removed / changed in | first filed placement |
|---|---|---|
| V2-02, V2-03 | 176b104, 2026-09-24 15:40 UTC | E27:166, :209 |
| V2-04, V2-05, T-04 | a0e54b8, 2026-09-24 14:24 UTC | E27:229, :205 |
| V2-06, V2-08 | a0e54b8 / later drafts | E27:252, :223 |
| V2-07 | when the factorial figure is generated | E27:215 |
| T-05, T-06 | Recipe rewrite | E27:229 |
| V1-01 | pre-existing | never printed |
| V3-01 | d13 drafts | C44's single Conclusion clause |

The results were:
- PREREG_v2: R1 in all three settings, Delta0 R3.
- T4, T5, T6: held.
- R-POP: P1.

None of these outcomes is unfavourable to the paper's reading. Moving them therefore does not look self-serving, but it is a post-result change and must say so.

C59 must:
1. List each sentence, its old and new place, and "moved after the results were opened (2026-09-24 ...)".
2. Keep every sentence verbatim in S8 under a label.
3. Correct SX:372 ("Figure~3 of the main text draws every draw"), SX:394 (T4), SX:410 (T5) and SX:412 (T6), which describe the E27 body.
4. Amend C44 for the R-POP clause (M:253, M:276) and restore or adapt `check_claims.py` (D12).

**Recommended alternative:** restore V2-04 + V2-05 (one sentence scoped "for MAP@7 at the validation-selected cap"), T-05 (one clause in Recipe (1)), T-06 (merged with V2-04) and the T-04 clause in the body. They cost about 3-4 lines. Move only V2-02, V2-03, V2-06 and V2-07 verbatim to S8.

## 5. Restructuring constraints

### 5.1 Hard constraints (a new architecture must respect all of these, or file a deviation before opening)

1. **Nothing registered leaves the paper and its supplement** (G-01).
   - The move to S8 is legal only through a filed C55/C59.
   - The supplement reaches reviewers only through the anonymous repository, because EasyChair has no supplement field (ADDENDUM section 4). The author must confirm this counts.
2. **The abstract's structure is registered** (AB-01 to AB-07).
   - Order: unregistered opening; "On MAP@7, {budget}, and {start}[; on Instacart it {p'}]." [+ "Whether a class weight pays therefore depends on where the booster starts."]; [override]; keep-weight sentence; then either the milder-weight sentence or "Every primary factorial comparison is tabulated in the paper.".
   - 250 words at most. Only the unregistered opening may be shortened (C47 (4)). If still over, the 6 (d) sentence moves to the Conclusion (C54 (2)).
   - C50, C49 (1), C51 (4), C53, PREREG_v6 6 (c), (d), PREREG_v4 section 6 override.
   - The abstract states no PREREG_v1 outcome except in its registered words (AB-08).
3. **The Introduction prints the budget and start sentences** in the paragraph that precedes the contributions (IN-01, IN-02; C46 (4), C54 (3)).
   - Until C55 is filed, the utilities sentence (IN-03) is also registered there.
4. **Section 6, the results section, prints the keep-weight sentence (AB-04)**, the category definitions with C51 (5)'s phrase (S6-01), the reachability statement (S6-02) and the S-I pointer (S6-03).
   - Until C55, it must also print S6-05 to S6-10 (the headline, the rare-label, Instacart, N0 and milder-weight statements).
   - If sections are renumbered, the deviation maps "Section 6" (G-03).
5. **A body category table with every registered category** of the primary comparisons: both utilities, B60 and B*, each start, Instacart's cell, the kept columns for both weights, and the W0-vs-N0 row (S6-04).
   - Its form (matrix or numeric) is fixed by C55 (1). A diagnostic table cannot replace it.
6. **The Conclusion prints the keep-weight sentence and the start sentence** (CO-01).
   - Until C55, also the budget and utilities sentences (CO-02).
   - It needs a slot for the 6 (d) fallback (CO-03).
7. **The Limitations** print:
   - the PREREG_v6 6 (e) sentence verbatim (L-01);
   - the C51 (1) / 6 (e) / C50 timing statement, listing every print-rule deviation actually filed (L-02);
   - the T3 sentence with its number (T-03).
8. **The Recipe** carries:
   - C46 (5)'s rule (S6-12);
   - T5's common-weight note in step (1) (T-05);
   - T6's rule and twin recommendation in step (2) (T-06);
   - PREREG_v2 section 11's mapping and W0 qualifier in step 2 (V2-04, V2-05).
   - If a restructure removes the Recipe, all of these need a named new home in a filed deviation.
9. **Section 3 (or its successor) prints T2's Instacart share and tie note** (T-02, C35). The body states **T4's necessary condition** (T-04, C20, C41 (q)).
10. **The PREREG_v2 section 12 sentences print verbatim**, in the body or S8 (V2-02, V2-03, V2-06, V2-07). Today they are nowhere: a C59 decision is needed.
11. **PREREG_v1 section 6's fixed paper wording**, including "self-registered rather than filed with a third-party registry", prints somewhere (V1-01). Otherwise it needs a deviation.
12. **R-POP follows C44** (V3-01), or a recorded amendment. Every Instacart R-POP number carries the out-of-domain standing fact (V3-02).
13. **Words.** The banned lists of PREREG_v4 section 6 and PREREG_v2 section 10 apply; R3 is never called "equivalent"; the start is never causal (C41 (i)); no "odds-shift"; no "replication" for the factorial draws (S6-19). This applies to hand-written text too, where GEN's guard does not reach.
14. **Names.** C46 (1) group names. C46 (7): "the one registered cell on the 4,000-label data" (S6-17). PREREG_v5: bookmarks named as the benchmark that can resolve the margins (S6-02).
15. **Order of work.** C57, C58, C55 and C59, plus the code items of 4.1, all before opening. Nothing is retrained after the cut-offs (G-02).

### 5.2 Not constrained (free to move or rewrite)

- The title. It is not registered; it only has to match EasyChair once the author updates it (AB-09).
- The unregistered opening of the abstract, within the word budget.
- Section order and titles, provided G-03's mapping is filed when a registered text names a section.
- Related Work.
- Figures 1 and 2. C20's "any change to Figure 2 is recorded" concerns the T4 figure, now Supp. fig:regime (SX:380-385).
- The per-draw factorial Figure 3. It is unregistered, unless C55 (1b)'s V1 wording relies on it for R5 signs.
- Table 1 and Table 2. Unregistered, but Table 2 must be accurate (R7).
- All unregistered prose and single-run descriptive paragraphs, provided their evidence labels (T3/T4 tiers) stay correct.
- The order and content of the supplement's non-registered sections.
- The placement of Supp-only registered items (S6-11, S6-15, V1-02, V1-05, V1-07, V2-10 to V2-12, V3-02, V3-03), as long as they remain in the supplement.

## 6. Risks: where draft 13 already misprints or mislabels a registration

| # | where | what | severity |
|---|---|---|---|
| R1 | M:226 | PREREG_v2 section 12 R1 and R3 sentences paraphrased. "led" is section 12's R4 wording; the reference sentence is gone. Removed in 176b104 (09-24 15:40 UTC) after the results, with no deviation, although CASE:6-7 requires one. (V2-02, V2-03) | high |
| R2 | M:255 | Recipe (2) lacks PREREG_v2 section 11's R1 verdict and its registered W0 qualifier. Removed in a0e54b8 (09-24 14:24 UTC); E27:229 had them. (V2-04, V2-05) | high |
| R3 | M:255 vs SX:410, SX:412 | T5's note is not in Recipe (1) (it sits at M:128), and T6's twin recommendation is not in Recipe (2). The supplement says the main text's Recipe does both. (T-05, T-06) | high |
| R4 | M (nowhere) vs SX:394 | The T4 necessary-condition statement is absent from the body (E27:205 had it). SX:394 says "the statement stands in Section~6 of the main text". (T-04) | high |
| R5 | SX:372 | "Figure~3 of the main text draws every draw": false once `fig_factorial_map_ecir.pdf` replaces the PREREG_v2 figure (M:237-249); the Figure 3 title (V2-07) is lost. The same line labels PREREG_v2's registered secondaries "Not registered (dated 2026-09-21)" (V2-09). | high |
| R6 | M:84, M:251, M:276 | Filed rules violated until C55 is filed. The utilities sentence is in Section 6, not the Introduction (C54 (3)) or the Conclusion (C51 (3)). The Conclusion lacks the budget and utilities sentences (C46 (4), C51 (3)). Section 6 lacks the headline, the rare-label, Instacart, N0 and milder-weight statements (C49 (2), C51 (3), PREREG_v6 6 (a), (b)). | high (legal only via C55) |
| R7 | M:219, M:271, SX:485, SX:494; comment M:9 | The unfiled C55 is cited as filed ("C48--C55", "C45--C55", "deviation C55"). Table S-P (SX:612-636) stops at P53 (C54); no rows for C55 or C56. | high until C55 is filed |
| R8 | M:228-233 (GEN:344-361) | Table 3 prints keep/drop words, not C51 (4)'s W / W0 / N marks, and no code "beside the sentence" (C46 (2)). C55_draft (1) does not name either rule as superseded (v7_check/report.md:21). | medium |
| R9 | M:276 | No Conclusion slot for the 6 (d) fallback (C54 (2)); edge abstracts reach 306 words (D4). | medium |
| R10 | M:253, M:276 | R-POP moved from C44's placement (supplement plus one Conclusion clause "a popularity bias that a registered check confirms on Santander", citing Abd17) into a Section 6 passage with numbers, and a Conclusion clause "a small popularity effect (PREREG_v3)" without the citation. Unrecorded; `check_claims.py:246-266` now passes by default. (V3-01) | medium |
| R11 | M (nowhere) | PREREG_v1 section 6 fixed wording, including the self-registration disclosure, is not printed (pre-existing in E27 too). (V1-01) | medium |
| R12 | GEN:172-176, :469-494 | The display never reads PREREG_v5's `instacart_w_factorial.json`. Without a merge step, S6-07, AB-02's Instacart condition and the Instacart default-start verdict (AB-04, C51 (2), C53) silently take PREREG_v4's W0-only forms. (D7) | high (live) |
| R13 | DEV:90 C54 (3) | Registered text inexact: "(before any factorial result)" attached to 23:55 UTC, after the 22:00 UTC opening. The utilities sentence never printed in the Introduction (176b104, 05f1508, 627d2d7). (K21) | medium |
| R14 | none | The C46 (6) diagnostic (S6-13) and PREREG_v4 section 5's secondary-comparison categories (S6-14) have no code or print slot. | medium |
| R15 | M:224 | PREREG_v5 section 6's "C46 (3) names bookmarks as the benchmark whose test set can resolve the margins" is not printed. (S6-02) | low |
| R16 | M:267, M:71 | C46 (7)'s quoted name "the one registered cell on the 4,000-label data" is paraphrased. (S6-17) | low |
| R17 | SX:448, SX:450 | G3a descriptives (Gini, PSP_w, frontier) and the Schultheis 2022 threat are not printed. The XGB-default booster dump (PREREG_v1 section 2) is still missing (C42 (f)). (V1-04, V1-05) | low |
| R18 | M:96, M:116, M:219, M:267; SX:216, :274, :282, :341, :349 | Text statements the correction deviation corrects (K1, K7, K11-K17). | low-medium |
| R19 | SX:496; M:251 | S8 label "The rare-label statement (C45, C48)" should cite PREREG_v4 section 6 (v7_check C8). M:251's "every registered sentence, verbatim: Supp. S8" is false for the PREREG_v2 and T-series sentences. | low |
| R20 | FXT:45 | The placeholder verdict is the superseded C49 form; mock PDFs and reader tests that fall back see a wrong registered-looking sentence. (D8) | low |
| R21 | make_ecir.sh:85 | `[FX]` and the Table 3 fbox pass the placeholder gate. (D5) | medium |
| R22 | GEN interpretive() | The budget sentence's none-H form can print a false clause when W also leads at B60 (REPORT.txt:346-348). A registered-text risk that only a pre-opening deviation can fix. (D9) | medium |
| R23 | M:63, M:71 vs EasyChair | The PDF title and abstract differ from the frozen EasyChair record (C41 (p)). (AB-09) | low (author action) |
| R24 | `briefing_2026-09-26/units_*.json` | The "registered" flags mark only U02, U07, U35, U39, U41, U44 and U47. They miss U16 (T-02), U33 (S6-01..03), U36 (V2-01..03), U40 (V1-03, V3-01, S6-16), U45 (T-03) and U46 (L-02). A reader relying on the guide undercounts the anchors. | low |

## Sources read
C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
C:/dev/capsel_run_2026-09-24/fable_stage1/ADDENDUM_CLAUDE_2026-09-26.md
C:/dev/odds-shift-slippage/prereg/PREREG_v1.md
C:/dev/odds-shift-slippage/prereg/PREREG_v2_capsel.md
C:/dev/odds-shift-slippage/prereg/PREREG_v3_rpop.md
C:/dev/odds-shift-slippage/prereg/PREREG_v3_rpop_ADDENDUM_instacart.md
C:/dev/odds-shift-slippage/prereg/PREREG_v4_factorial.md
C:/dev/odds-shift-slippage/prereg/PREREG_v5_factorial.md
C:/dev/odds-shift-slippage/prereg/PREREG_v6_factorial.md
C:/dev/odds-shift-slippage/prereg/deviations.md (rows 1-12, C1-C54, C56)
C:/dev/odds-shift-slippage/docs/ecir_plan.md:334-393 (T1-T7 registration, amendment, T4/T6 results)
C:/dev/capsel_run_2026-09-24/C55_draft.md
C:/dev/capsel_run_2026-09-24/C57_draft.md
C:/dev/capsel_run_2026-09-24/PREREG_v7_factorial_DRAFT.md
C:/dev/odds-shift-slippage/docs/audits/2026-09-26_c57_withdrawn/REPORT.txt
C:/dev/odds-shift-slippage/docs/audits/2026-09-26_inventory/RECONCILED.md:556-765 (sections B-E)
C:/dev/odds-shift-slippage/docs/audits/2026-09-26_inventory/refutation_claude.md:1-252
C:/dev/odds-shift-slippage/docs/audits/2026-09-26_table3/REPORT.md
C:/dev/odds-shift-slippage/docs/audits/2026-09-26_table3/adversarial_v1.md
C:/dev/capsel_run_2026-09-24/v7_check/report.md
C:/dev/capsel_run_2026-09-24/v6_check/report.md
C:/dev/oss-d13/publications/ecir/main.tex (whole)
C:/dev/oss-d13/publications/ecir/fx_text.tex (whole)
C:/dev/oss-d13/publications/ecir/supplement_extra.tex (lines 5, 8, 216, 274, 278-286, 303, 322, 339-636)
C:/dev/oss-d13/publications/ecir/supplement.tex (grep for section and S8 anchors only)
C:/dev/oss-d13/publications/ecir/make_ecir.sh (placeholder gate lines)
C:/dev/oss-d13/scripts/make_factorial_display.py (docstring, constants, lines 150-316, 340-372, 469-531, 700-1016, function list)
C:/dev/oss-d13/scripts/check_claims.py:246-268
C:/dev/oss-d13/publications/shared/make_fig_capsel.py:12-13
C:/dev/odds-shift-slippage/publications/ecir/main.tex (E27; lines 66, 166, 205, 209, 215, 223, 229, 245, 252)
C:/dev/odds-shift-slippage/code/fill_case_sentences.py:1-152
C:/dev/odds-shift-slippage/docs/ecir_capsel_case_sentences.md
C:/dev/odds-shift-slippage/docs/ecir_capsel_hand_wording.md
C:/dev/odds-shift-slippage/docs/ecir_capsel_analysis_runbook.md:360-499
C:/dev/odds-shift-slippage/docs/handoff_2026-09-26_next_session.md:15-154
C:/dev/capsel_run_2026-09-24/pf/check_rows.sh (header)
C:/dev/capsel_run_2026-09-24/pf/patch_startrec.py (docstring)
C:/dev/capsel_run_2026-09-24/displays_2026-09-25/fit_mocks_displays.py (header)
C:/dev/capsel_run_2026-09-24/briefing_2026-09-26/units_1.json .. units_4.json (unit ids, sections, registered flags, first sentences)
git metadata only: git log / git show of main.tex at 176b104, 05f1508, a0e54b8 and 627d2d7 on branch d13; commit times of 2bff950, 71c0f89, 3de57f2 and 816b81a; git worktree list

## Sources NOT read
- NOT ACCESSED (FORBIDDEN): C:/dev/capsel_run_2026-09-24/fx_results/, fx_logs/*.json and analysis_*.log, fx_display_real_partial/, G:/.../transfer/eb_results/factorial/, msc-thesis/experiments/*factorial*.
- NOT ACCESSED (not needed, queue scripts are not to be touched): fx_queue_eb_v5.sh, fx_resume*_eb_2026-09-26.sh, resume_aw_2026-09-26.sh. The Instacart W analysis command is taken from C56 (DEV:91) and REPORT.txt:223-226.
- NOT READ: code/apply_section11_qualifier.py beyond its role in CASE:76-83; code/factorial_analysis.py; tests/test_factorial_display.py; the prepared patch chain other than the two headers (apply_layers.sh, patch_fixes.py and the others); the C43-C54 drafts in capsel_run (their filed text in DEV was read instead); FABLE_BRIEF.md; the panel and rubric folders; the Table 3 blind-reader answers; the v7code branch; the mock and draft-13 PDFs; numbers.tex.
- NOT READ: RECONCILED.md sections A1-A3 and refutation_claude.md beyond line 252. Only section B and the verdicts were needed.

## Forbidden areas
No forbidden path was opened, listed, grepped, previewed or hashed. `ls publications/shared/figures | grep factorial` in the d13 worktree only showed that no `factorial_numbers.tex` or factorial figure exists there. That folder is draft source, not a sealed tree.

Near-miss: none. The queue scripts that name the sealed analysis outputs were deliberately left unopened.

## Confidence
Medium-high. Every anchor was checked against the registered file and the d13 source line by line, and the E27 comparison and git history pin when prints disappeared. Lower confidence on:
- whether PREREG_v2's CASE/HAND sentences count as "registered" (I treat them as registered adjuncts through C41 (d) and C42 (g));
- the completeness of old PREREG_v1-era obligations that I read from summaries (C1-C19).

## Biggest concern
The rule "a registered sentence changes only through a dated deviation" is already broken in draft 13, and not only for the factorial.
- Between 14:24 and 15:40 UTC on 2026-09-24, hours after the PREREG_v2 results were opened, the Track W restructure paraphrased or deleted:
  - PREREG_v2's section 12 sentences;
  - its section 11 Recipe verdict and registered W0 qualifier;
  - T4's necessary-condition statement;
  - T5's and T6's Recipe consequences.
- No deviation records any of this, and the supplement still asserts that the main text prints them (SX:372, :394, :410, :412).
- Every restructure that starts from draft 13 inherits these silent removals.
- These must be restored or moved verbatim by a filed deviation that states it was written after the results. The factorial-only C55 does not cover them.
- In the same window, the live Instacart W merge gap (R12) would silently rewrite three registered sentences on the analysis day. It must be fixed in code before any sealed file is opened.
