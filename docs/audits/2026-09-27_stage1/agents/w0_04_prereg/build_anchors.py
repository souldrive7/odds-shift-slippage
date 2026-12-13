"""Anchor map of W0-04 (Preregistration Guardian): the single source for ANCHORS.md section 2 and anchors.json.
Read-only work: every location was read from the files named in ANCHORS.md; nothing sealed was opened.
Abbreviations: M = C:/dev/oss-d13/publications/ecir/main.tex (draft 13, 627d2d7); SX = .../supplement_extra.tex
(S8 text; the built supplement.tex carries the same S8 lines at +322); FXT = .../fx_text.tex; GEN =
C:/dev/oss-d13/scripts/make_factorial_display.py; E27 = C:/dev/odds-shift-slippage/publications/ecir/main.tex (ecir27
816b81a, the filed 09-24 baseline with the PREREG_v2 fills); DEV = prereg/deviations.md; FCS =
code/fill_case_sentences.py; S11Q = code/apply_section11_qualifier.py; PSR = C:/dev/capsel_run_2026-09-24/pf/patch_startrec.py;
PLAN = docs/ecir_plan.md (T1-T7, 189925a); CASE = docs/ecir_capsel_case_sentences.md; HAND = docs/ecir_capsel_hand_wording.md.
Run: python build_anchors.py  (writes anchors.json and anchors_table.md next to this file)
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
K = ("id", "text", "registered_by", "prints_when", "result_dependence", "location_d13", "status",
     "verbatim_required", "can_move", "depends_on", "fill", "deviation_to_move")

A = []


def a(*v):
    assert len(v) == len(K), v[0]
    A.append(dict(zip(K, v)))


SEALED = "sealed (Santander, bookmarks, Instacart of PREREG_v4-v6); the four PREREG_v4 benchmarks are opened"
OPENED = "opened"
INDEP = "result-independent"

# ------------------------------------------------------------------------------------------------ abstract
a("AB-01",
  "\"On MAP@7, \" + {C46 (4) budget sentence, first letter lower-cased, final period dropped} + \", and \" + {C46 (4) start sentence, "
  "first sentence, lower-cased}[; on Instacart it {p'}] + \".\"  [+ AB-02 when its condition holds]",
  "DEV:86 C50 (a); DEV:82 C46 (4); DEV:83 C47 (5); PREREG_v6_factorial.md:78-85 6 (c); DEV:90 C54 (1)",
  "Always (one budget form x one start form); the N0 clause only when Instacart is in the start sentence's P list and PREREG_v6 (b) was analysed",
  SEALED, "M:71 Abstract (\\FxAbstractInterp; placeholder FXT:43)", "OK (slot present, placeholder text)",
  "yes: registered forms; C47 (4) never shortens a registered sentence", "body-only obligation (abstract)",
  "After the unregistered opening (M:71, about 115 words, the only compressible text); before AB-03/AB-04; shares the 250-word budget (AB-07)",
  "GEN abstract_interp() over interpretive() (INTERP_* constants) and ic_n0_clause() -> \\nFxAbstractInterp",
  "New deviation superseding C50 (a) and 6 (c)'s 'prints wherever the start sentence prints', filed before any sealed result is opened")
a("AB-02", "\"Whether a class weight pays therefore depends on where the booster starts.\"",
  "DEV:82 C46 (4); DEV:87 C51 (2); PREREG_v6_factorial.md:83-85 6 (c) second bullet; DEV:86 C50 (a) keeps it",
  "P list non-empty AND at least one P setting whose default-start comparison (W at B*; Instacart: PREREG_v5's W cell, C51 (2)) is H (R1/R4); "
  "Instacart counts only if W0 vs N0 on MAP@7 is R2",
  SEALED, "Inside M:71 (abstract), M:84 (Introduction) and M:276 (Conclusion), via \\FxAbstractInterp / \\FxInterpStart",
  "OK in its slots; LIVE RISK R12: Instacart W's analysis output is not read by the display, so Instacart can never meet the condition",
  "yes (registered wording; 'depends on' is registered, not the withdrawn causal wording of C41 (i))",
  "body-only obligation (abstract, Introduction, Conclusion)",
  "Second sentence of the start sentence; needs PREREG_v5 Instacart W (running on EB) analysed AND merged; C56 (1): its condition consumes Instacart W's category",
  "GEN interpretive(): INTERP_START_DEPENDS, ic_counts", "C55-type deviation before opening; cannot be dropped after opening")
a("AB-03", "\"On {settings} the weighted arm led its twin when started at its weighted prior.\"",
  "PREREG_v4_factorial.md:93-95 section 6 (override); DEV:81 C45; DEV:83 C47 (3); DEV:86 C50 (b)",
  "Settings where W0 is R2 at B60 but not at B* on MAP@7 (never Instacart); empty otherwise", SEALED,
  "M:71 (\\FxAbstractOverride; FXT:44 empty)", "OK", "yes", "body-only obligation (abstract; 'whatever the rest shows')",
  "Between AB-01 and AB-04", "GEN abstract_override() -> \\nFxAbstractOverride",
  "Deviation superseding PREREG_v4 section 6's override and C50 (b)")
a("AB-04",
  "\"Under the registered rule (lead on MAP@7 or rare-label recall, and lead or stay within the margin on the other), from the default start the rule {X}; "
  "from the weighted prior it {Y}.\" with {X}/{Y} in C53's forms: \"keeps the twin in every setting\" | \"keeps the weight in every setting\" | "
  "\"keeps the weight on {K} and the twin elsewhere\" | \"keeps the weight on {K} and the twin on {T}, and it is undecided on {U}\" (an empty part left out) | "
  "\"is undecided in every setting\"; \"the rule\" reads \"it\" in the second clause",
  "DEV:85 C49 (1); DEV:86 C50 (corrected gloss, (c)); DEV:87 C51 (4); DEV:89 C53; rule DEV:82 C46 (5)",
  "Always; Instacart counts from both starts (C51 (2), C53), which needs Instacart W merged", SEALED,
  "M:71 Abstract; M:251 Section 6; M:276 Conclusion (all \\FxKeepVerdict; the FXT:45 placeholder is the SUPERSEDED one-clause C49 form)",
  "OK (three slots)", "yes", "body-only obligation in three places (abstract, Section 6, Conclusion: C49 (1))",
  "In Section 6 it precedes S6-09 (the milder weight's sentence prints 'without repeating its gloss')",
  "GEN keep_sentences() / keep_clauses() / keep_verdict() -> \\nFxKeepVerdict", "New deviation superseding C49 (1)'s locations")
a("AB-05",
  "\"The milder weight $\\sqrt{n_-/n_+}$, run on five of these settings, gave the same verdicts there.\" when every Wh/W0h verdict is decided and equals W/W0's; "
  "otherwise \"With the milder weight $\\sqrt{n_-/n_+}$ (five settings), from the default start the rule {X}; from the weighted prior it {Y}.\" (C53's forms)",
  "PREREG_v6_factorial.md:86-90 6 (d) and :94-95; DEV:90 C54 (2)",
  "When PREREG_v6 (a) is analysed; replaces AB-06; if the abstract still exceeds 250 words after the C47 (4) cuts it moves to the Conclusion only (C54 (2))",
  SEALED, "M:71 (\\FxAbstractMild; FXT:51). Conclusion fallback slot: MISSING at M:276",
  "PARTIAL: no Conclusion slot for the registered fallback (v7_check/report.md:23, C3)", "yes",
  "abstract -> Conclusion only through the registered fallback", "Follows AB-04",
  "GEN v6_sentences(): ABSTRACT_MILD_SAME / ABSTRACT_MILD_DIFF -> \\nFxAbstractMild", "Fallback is registered; any other move needs a deviation")
a("AB-06", "\"Every primary factorial comparison is tabulated in the paper.\"", "DEV:86 C50 (d); PREREG_v6_factorial.md:89-90",
  "When AB-05 does not print in the abstract", "result-independent (its presence depends on whether PREREG_v6 output exists)",
  "M:71 (\\FxAbstractPointer; FXT:26 default; FXT:52 \\unskip in placeholder mode)", "OK", "yes", "abstract only",
  "Its truth needs a category table in the paper (S6-04); if that table left the body, 'the paper' would have to include the supplement",
  "GEN sentences(): ABSTRACT_TAIL -> \\nFxAbstractPointer", "-")
a("AB-07",
  "\"The abstract stays within 250 words: first by C47 (4) (only unregistered text is shortened); if it still exceeds 250 words, the sentence of (d) moves to "
  "Section 6 and the Conclusion.\" (C54 (2): the Conclusion only)",
  "PREREG_v6_factorial.md:94-95; DEV:83 C47 (4); DEV:90 C54 (2)", "Always", SEALED + " (length of the fills)", "M:71 (rule over the whole abstract)",
  "RISK: applied by hand, no gate; edge mocks reach 261-306 words (C57 REPORT.txt:266-279; R9 at :346-348)", "n/a (rule)", "n/a",
  "The unregistered opening is the only compressible text", "GEN count_words() (no gate in make_ecir.sh)", "-")
a("AB-08",
  "\"Abstract | confirmatory outcomes only, stated as supported / equivalent / inconclusive; numbers seen before registration are labelled exploratory in "
  "Supp. Table S-P\" (\"indeterminate\" for G3a, C25; C24: the rule constrains wording, not inclusion); P4: \"The abstract uses a range or 'about one fifth', "
  "not a point value.\"",
  "PREREG_v1.md:43 and :123-124; DEV:60 C24; DEV:61 C25", "Only if a PREREG_v1 outcome or the P4 share enters the abstract", OPENED,
  "Not used in M:71", "OK (not used)", "wording rule", "n/a", "-", "-", "-")
a("AB-09",
  "EasyChair record: title \"Class Weights, Start Rule, and Textbook Inverse\" and the 269-word abstract frozen 2026-09-21 "
  "(C35 calls the review-site abstract \"registered at the review site\")",
  "DEV:71 C35; DEV:77 C41 (l), (p); publications/ecir/submission/abstract.txt (ecir27)", "-", INDEP,
  "Not in draft 13: M:63 title and M:71 abstract differ", "DIVERGENT (the author must update EasyChair; handoff_2026-09-26_next_session.md:35)",
  "n/a", "free for the PDF; the EasyChair change is an author action", "-", "-",
  "Not a plan deviation; a dated record of the EasyChair update is advisable")

# ------------------------------------------------------------------------------------------------ introduction
a("IN-01",
  "C46 (4) budget sentence: all H -> \"Choosing each arm's cap and training budget on validation did not remove the default-start weight's cost.\"; "
  "none H and none incomplete -> \"With its cap and training budget chosen on validation, the default-start weight trailed its twin by more than the margin at "
  "the median in no setting, so its cost at 60 trees depends on the budget.\"; otherwise -> \"With its cap and training budget chosen on validation, the "
  "default-start weight still trailed its twin by more than the margin at the median on {H settings}, and not on {the others}.\" "
  "[+ \", and was analysed in too few draws on {settings}\"]; no analysed H with some incomplete -> \"... in no analysed setting, and was analysed in too few "
  "draws on {settings}.\"",
  "DEV:82 C46 (4); DEV:83 C47 (5); DEV:90 C54 (3)", "Always, over the seven factorial settings (never Instacart)", SEALED,
  "M:84 Introduction, paragraph before the Contributions (\\FxInterpBudget; FXT:39); also inside AB-01. NOT in the Conclusion (M:276)",
  "OK in the Introduction; the Conclusion copy is MISSING (C46 (4) and C51 (3) still require it) -> PENDING-C55 (3)", "yes",
  "body-only obligation (C54 (3) fixes the paragraph that precedes the list)",
  "Precedes IN-02 in the same paragraph. Known defect: 'so its cost at 60 trees depends on the budget' prints even when W also leads at B60 (C57 REPORT.txt:346-348)",
  "GEN interpretive(): INTERP_BUDGET_* -> \\nFxInterpBudget", "C55 (3) for the Conclusion; any other move a new deviation")
a("IN-02",
  "C46 (4) start sentence: any P -> \"From its weighted prior the weight led its twin on {P settings}[; on Instacart it {p'}].\" [+ AB-02]; no P, all E -> "
  "\"From its weighted prior the weight neither led nor trailed its twin by more than the margin in any setting.\"; no P, all H -> \"Even from its weighted "
  "prior the weight trailed its twin by more than the margin at the median in every setting.\"; otherwise -> \"From its weighted prior the weight led its twin "
  "in no setting, and the outcome varied by setting.\"; {p'} = C45's predicate with \"its twin\" -> \"a twin also started at that prior\"; incomplete: "
  "\"; on Instacart its comparison with a twin also started at that prior was analysed in too few draws\"",
  "DEV:82 C46 (4); PREREG_v6_factorial.md:78-85 6 (c); DEV:90 C54 (1), (3); DEV:83 C47 (5)", "Always", SEALED,
  "M:84 Introduction; M:276 Conclusion; inside M:71 (\\FxInterpStart; FXT:40)", "OK", "yes",
  "body-only obligation (abstract, Introduction, Conclusion)", "Follows IN-01 in the Introduction; follows AB-04 in the Conclusion",
  "GEN interpretive(), ic_n0_clause(), IC_N0_START / IC_N0_INCOMPLETE -> \\nFxInterpStart", "New deviation superseding C46 (4) and 6 (c)")
a("IN-03",
  "C46 (4) utilities sentences: \"On {settings}, from its weighted prior, the weight trailed its twin by more than the margin at the median on rare-tercile "
  "recall@7 but not on MAP@7.\" / \"... on MAP@7 but not on rare-tercile recall@7.\"; no such setting -> no sentence",
  "DEV:82 C46 (4); DEV:90 C54 (3) (Introduction, once); DEV:87 C51 (3) (Conclusion)", "Settings where W0 at B* is H on exactly one utility", SEALED,
  "M:251 Section 6 only (\\FxInterpUtility; FXT:41); not at M:84 or M:276",
  "PENDING-C55: violates filed C54 (3) (Introduction) and C51 (3) (Conclusion) until C55 (2)-(3) is filed", "yes",
  "to Section 6 only through C55 (2)", "In Section 6 after AB-04",
  "GEN interpretive(): INTERP_UTIL_* -> \\nFxInterpUtility (wrapped in \\FxOpt)",
  "C55, naming C54 (3) and C51 (3) as superseded (v7_check/report.md:21, C1)")

# ------------------------------------------------------------------------------------------------ Section 6, the factorial
a("S6-01",
  "Categories R1-R5 and the meaning of \"trailed (led) its twin in every draw\" (R1 or R4; R2), stated once where the categories are defined; C51 (5)'s "
  "phrase \"every draw's point estimate below (above) zero and the median beyond the margin\"",
  "DEV:82 C46 (2); DEV:87 C51 (5); PREREG_v4_factorial.md:74-79 section 5; PREREG_v2_capsel.md:85-99 (categorize)", "Always", INDEP,
  "M:224 Section 6 ('How a registered comparison decides')", "OK", "C51 (5)'s phrase yes; the rest content",
  "body-only while the category table is in the body ('where the categories are defined')",
  "Must precede the first body use of led/trailed in fills (Table 3, M:226, the Section 6 statements)", "static text", "-")
a("S6-02",
  "Reachability: on the smaller benchmarks \"a draw's 90% interval can be wider than the MAP@7 margin, so the benchmarks can show a lead but rarely R3; a "
  "near-zero benchmark comparison is therefore expected to print as R5\", stated before the results; PREREG_v5: C46 (3) \"names bookmarks as the benchmark "
  "whose test set can resolve the margins\"",
  "DEV:82 C46 (3); PREREG_v5_factorial.md:57", "Always", INDEP,
  "M:224 (four smaller benchmarks, 'we stated this before the results'); bookmarks appears only through its size rule at M:235",
  "PARTIAL: PREREG_v5 section 6's bookmarks clause not printed", "content", "body text; place not fixed", "-", "static text",
  "none needed; add the bookmarks clause")
a("S6-03",
  "C46 (3): \"The realized mean within-draw standard error of each setting is reported beside its category.\" -> C54 (4): printed in Supp. Table S-I "
  "\"which has the category table's layout\", with a pointer from Section 6",
  "DEV:82 C46 (3); DEV:90 C54 (4)", "Always", SEALED, "M:224 pointer '(standard errors: Supp. Table S-I)'; SX:528-534 Table S-I",
  "OK (C54 (4)'s layout claim becomes false if Table 3 becomes the numeric V1: adversarial_v1.md:119)", "n/a", "Supp by C54 (4); the pointer stays in the body",
  "Layout tied to S6-04's form", "GEN write_se_table(), se_macros() -> tab_factorial_se_supp.tex", "A C55 clause if Table 3's form changes")
a("S6-04",
  "Body category table: \"every registered category of the primary comparisons (both utilities, B60 and B*, each start, Instacart's cell)\"; a kept column per "
  "start marking \"W\"/\"W0\" (weight kept), \"N\" (twin), \"?\" (undecided), an en dash (no comparison), for n-/n+ and for sqrt(n-/n+); a W0-against-N0 row with "
  "an en dash in both kept columns; \"the category table prints the code beside the sentence\"; the rare-label categories \"per category, in the category table\"",
  "DEV:85 C49 (1); DEV:87 C51 (4); DEV:82 C46 (2); PREREG_v5_factorial.md:53-54; PREREG_v6_factorial.md:72-73 (a) and :76-77 (b); DEV:83-84 C47 (2), C48; "
  "C55_draft.md (1)",
  "Always; the sqrt column and the N0 row when PREREG_v6 is analysed", SEALED,
  "M:228-233 Table 3 = fig_factorial_verdicts_ecir.pdf (placeholder fbox at M:232)",
  "PARTIAL: the matrix prints words (twin / approx / weight / mixed / few) and the verdict as keep / drop / ? (GEN:344-361), not C51 (4)'s W / W0 / N marks, and "
  "not the code beside the sentence (C46 (2)); Table S-F (SX:503-509) does print W / W0 / N",
  "marks and codes as registered",
  "body-only obligation ('the body's category table': PREREG_v5, PREREG_v6 6 (a), (b)); a diagnostic table cannot replace it",
  "AB-06 'tabulated in the paper'; S6-01 definitions; Figure 3 carries the R5 signs if one R5 mark is used (V1)",
  "GEN draw_verdicts(), verdict_rows(), GLYPH, KEEP_GLYPH; numeric alternative docs/audits/2026-09-26_table3/patch_v1.py (prototype only, not reusable: "
  "adversarial_v1.md:108, :183)",
  "C55 (1), worded for the chosen form (ANCHORS.md section 4)")
a("S6-05",
  "Headline (PREREG_v4 section 6 with C45): \"From the default start with a fixed 60-tree budget the weighted arm {p}; with its cap and budget chosen on "
  "validation it {p}. Started at its weighted prior it {p}.\" ({p}: C45 predicates, C46 (1) group names, \"(n = k)\")",
  "PREREG_v4_factorial.md:87-91; DEV:81 C45; DEV:82 C46 (1); DEV:85 C49 (2) (Section 6); DEV:86 C50 (left the abstract); DEV:87 C51 (3) (left the Conclusion)",
  "Always", SEALED, "SX:495 (S8 only, \\nFxThesis); absent from M", "PENDING-C55 (filed C49 (2) still puts it in Section 6)", "yes (verbatim in S8)",
  "may move to Supp verbatim under C55 (2); the registered 'thesis sentence of the abstract and conclusion' then leaves the main text, which C55 must say "
  "(v7_check/report.md:24, :100)",
  "Label at SX:494-495", "GEN sentences(): PART_TEMPLATE, predicate_statement() -> \\nFxThesis", "C55 (2)")
a("S6-06", "Full rare-label statement: \"On rare-tercile recall@7, \" + the headline's form on the rare-label utility",
  "PREREG_v4_factorial.md:93 ('reported in the same form beside each'); DEV:81 C45; DEV:84 C48; DEV:85 C49 (2); DEV:86 C50", "Always", SEALED,
  "SX:496 (\\nFxThesisRareLead), labelled '(C45, C48)'", "PENDING-C55; the label should read '(PREREG_v4 section 6, C45)' (v7_check/report.md:107, C8)",
  "yes", "may move to Supp verbatim under C55 (2)", "Beside S6-05", "GEN sentences(): RARE_LEAD -> \\nFxThesisRareLead", "C55 (2)")
a("S6-07",
  "Instacart sentences (PREREG_v5): \"On Instacart, uncapped with 60 trees, from the default start the weighted arm {p}; started at its weighted prior it "
  "{p}.\" and \"On rare-tercile recall@7 on Instacart, uncapped with 60 trees, from the default start the weighted arm {p}; started at its weighted prior it {p}.\"",
  "PREREG_v5_factorial.md:55-56; DEV:85 C49 (2); DEV:87 C51 (3); superseded form PREREG_v4_factorial.md:92-93",
  "Needs PREREG_v5 (b) W analysed AND merged into the Instacart input; otherwise GEN prints PREREG_v4's W0-only form", SEALED,
  "SX:497 (\\nFxThesisIc, \\nFxThesisRareIcLead)", "PENDING-C55; LIVE RISK R12 (merge gap)", "yes", "may move to Supp verbatim under C55 (2)",
  "PREREG_v6 6 (b) prints 'after PREREG_v5's Instacart sentences' (S6-08)",
  "GEN ic_sentence(): INSTACART_V5_TEMPLATE; layout_of() decides by an arm 'w' in the Instacart file's summaries (GEN:172-176)",
  "C55 (2), and a merge step committed before opening")
a("S6-08",
  "N0 sentences (PREREG_v6 6 (b)): \"On Instacart, with both arms started at the weighted arm's prior, the weighted arm {p}.\" and \"On Instacart's rare-tercile "
  "recall@7, with both arms started at the weighted arm's prior, the weighted arm {p}.\"",
  "PREREG_v6_factorial.md:74-77", "When PREREG_v6 (b) is analysed", SEALED, "SX:498 (\\nFxIcNzero, \\nFxIcNzeroRare)",
  "PENDING-C55 (6 (b) says Section 6, after the Instacart sentences)", "yes", "may move to Supp verbatim under C55 (2)", "After S6-07",
  "GEN v6_sentences(): IC_N0_TEMPLATE / IC_N0_RARE_TEMPLATE", "C55 (2)")
a("S6-09",
  "Milder weight's keep-weight sentence (PREREG_v6 6 (a)): \"With the milder weight sqrt(n_neg/n_pos) (Santander LightGBM and the four benchmarks), from the "
  "default start the rule keeps {X}; from the weighted prior it keeps {Y}.\" (C53's forms; after AB-04, without repeating its gloss)",
  "PREREG_v6_factorial.md:66-68", "When PREREG_v6 (a) is analysed", SEALED, "SX:499 (\\nFxMildKeepVerdict)", "PENDING-C55", "yes",
  "may move to Supp verbatim under C55 (2)", "Written to follow AB-04 in Section 6", "GEN v6_sentences(): MILD_KEEP", "C55 (2)")
a("S6-10",
  "Milder weight's leads (PREREG_v6 6 (a)): \"With the milder weight the weighted arm led its twin in every draw on {utility} {from the default start | from its "
  "weighted prior} at {budget} on {S}\", further groups \"; on {utility} ...\", ending with a period",
  "PREREG_v6_factorial.md:68-71", "Any R2 of Wh or W0h, either utility, either budget", SEALED, "SX:499 (second argument, \\nFxMildLeads)",
  "PENDING-C55", "yes", "may move to Supp verbatim under C55 (2)", "After S6-09", "GEN v6_sentences(): MILD_LEAD_HEAD, MILD_LEAD", "C55 (2)")
a("S6-11", "Milder weight's headline and rare-label statements in C45's forms, and every category of (a), in the supplement",
  "PREREG_v6_factorial.md:71-72", "When (a) is analysed", SEALED,
  "SX:500 (\\nFxMildThesis, \\nFxMildThesisRareLead); Table S-H SX:519-526", "OK (supplement by registration)", "yes", "Supp by registration", "-",
  "GEN v6_sentences(), write_mild_table()", "-")
a("S6-12",
  "\"Keep the weight only if it beats its twin on one utility fixed in advance and is within the margin or ahead on the other; otherwise keep the twin.\"",
  "DEV:82 C46 (5)", "Always", INDEP, "M:255 Recipe step (2) (\\FxRecipeRule; FXT:53 lower-case fallback)", "OK", "yes",
  "body (Recipe); the C55 re-wording in v7_check/report.md:100 names 'its Recipe C46 (5)'s rule'",
  "If the Recipe disappears in a restructure, C46 (5) needs a named new place", "GEN RECIPE_RULE -> \\nFxRecipeRule", "New deviation if there is no Recipe")
a("S6-13",
  "C46 (6) descriptive diagnostic: \"the within-label AUC of W, W0 and N at their B* selections on the full-data fits (test rows), per prevalence tercile, and "
  "the within-label AUC of the released Santander pair at c = 2\"",
  "DEV:82 C46 (6)", "Registered as descriptive; decides nothing", SEALED + " (full-data fits of PREREG_v4)", "No slot in M, SX or GEN",
  "MISSING (no code, no slot)", "content", "Supp (place not fixed)", "-",
  "none; write and commit the code before opening, so the reading is not chosen after the results", "none to place it in Supp")
a("S6-14", "PREREG_v4 section 5 secondary comparison: \"the twin at the same configuration as the weighted arm (as in PREREG_v2)\" - its categories",
  "PREREG_v4_factorial.md:73", "Always", SEALED, "No table prints it (GEN computes the same_config cells)",
  "MISSING (v7_check/report.md:25, C5; a Table S-J is proposed at :100)", "categories", "Supp (place not fixed)", "-",
  "GEN CMPS = ('own', 'same_config'); \\nFx...Same... macros", "none to place it in Supp")
a("S6-15", "PREREG_v4 section 4 secondary metrics (MAP@3/5/10, NDCG@K, P@K, PSP@K), descriptive, per-draw point differences",
  "PREREG_v4_factorial.md:63-67", "Always", SEALED, "SX:511-517 Table S-G", "OK", "n/a", "Supp", "-", "GEN write_secondary_table()", "-")
a("S6-16", "PREREG_v4 section 7: G3a and the rare-label utility are different comparisons; \"the paper says so where both appear\"",
  "PREREG_v4_factorial.md:101-104", "Wherever both appear", INDEP, "M:253 ('Registered in PREREG_v1, a different tail test compared ...')", "OK",
  "content", "moves with the passage", "-", "static", "-")
a("S6-17",
  "C46 (7): Instacart's fixed cell \"is named in the text as 'the one registered cell on the 4,000-label data', with the note that its full-data result was "
  "known at filing, so its draws check stability\"",
  "DEV:82 C46 (7)", "Always", INDEP,
  "M:267 Scope ('reaches the \\nInLabels-label Instacart only through one registered cell, whose W and W0 draws recheck known full-data results'); M:71 "
  "'one Instacart cell'",
  "PARAPHRASED (content present, the quoted name not used)", "advisable (C46 (7) quotes the name)", "body text (place free)", "-", "static", "-")
a("S6-18",
  "Per-comparison sentences R1/R4 \"the twin led in every draw\", R3 \"the two stayed within the margin in every draw\", R2 \"the weighted arm led in every "
  "draw\", R5 \"the direction depended on the draw\", incomplete \"too few draws were analysed\"; C45's predicates and R5 sign forms; \"(n = k)\" after the "
  "sentence; \"in every setting\" only if all share it; groups named (C46 (1)); no \"at least one setting\"; R3's name never in prose",
  "PREREG_v4_factorial.md:81-86; DEV:81 C45; DEV:82 C46 (1); DEV:83 C47 (5)",
  "Inside every assembled statement (AB-01..05, IN-01..03, S6-05..10)", SEALED, "Through GEN only", "OK", "yes (forms)", "n/a (form rules)", "-",
  "GEN SENTENCE, PREDICATE, wording(), group_names(), across_statement(), predicate_statement()", "-")
a("S6-19",
  "Banned words: PREREG_v4 section 6 (\"causes\", \"explains\", \"is responsible for\" for the start or the budget, \"fails\" without \"from the default "
  "start\", \"never\", \"free\", \"harmful\" without its margin, \"replication\" for these draws); PREREG_v4 section 5 and PREREG_v2 section 10 "
  "(\"significant\", \"confirmed\"; \"equivalent\" for R3); C41 (i): no causal start wording; no \"odds-shift\"",
  "PREREG_v4_factorial.md:78-79, :96-97; PREREG_v2_capsel.md:98-99; DEV:77 C41 (i); DEV:81 C45", "All outcome text, generated or hand-written", INDEP,
  "All of M and SX", "OK (a scan of M and SX found no banned use in outcome text)", "n/a", "n/a", "-",
  "GEN check_words() guards generated sentences only; hand-written text is unguarded", "-")

# ------------------------------------------------------------------------------------------------ PREREG_v2
a("V2-01", "Categories of the replication and the start control: \"(R1)\", \"(R3)\" with ranges; cross-setting rule; \"(n = k)\"; no \"significant\"/\"confirmed\"",
  "PREREG_v2_capsel.md:85-102 section 10; DEV:79 C43 (a)", "R1 in all three settings, Delta0 R3 (C43)", OPENED + " (2026-09-24 05:23 UTC, Table S-P P39)",
  "M:226 Section 6 ('Repeated draws at the selected caps (PREREG_v2)'); SX:372 (category macros); Table S-D SX:351-370", "OK (codes printed)",
  "codes yes", "body mention free; categories in Supp by C43", "-", "numbers.tex \\nCapsel*Category (make_tables.py)", "-")
a("V2-02",
  "Section 12 R1 sentence as filled: \"In the pre-registered replication, on Santander LightGBM the twin exceeded the identically calibrated weighted arm by "
  "more than $0.005$ $\\mapseven$ in every draw (\\nCapselSlgbmMin{} to \\nCapselSlgbmMax{}); on Santander XGBoost ...; on Instacart .... The full-data runs "
  "are a reference, not draws.\" (plan text: \"In each of five 90% training-row draws, the unweighted twin at the validation-selected cap exceeded the "
  "identically calibrated weighted ranker by more than 0.005 MAP@7 (difference a to b).\")",
  "PREREG_v2_capsel.md:114-115 section 12; CASE:6-7, :27, :34-35; FCS repl_result() (fill_case_sentences.py:45-67); DEV:79 C43 (b) ('printed as written')",
  "Category R1 in all three settings", OPENED,
  "PARAPHRASED at M:226 ('the twin led in all five 90% training-row draws (R1): by ...'; 'led' is section 12's R4 wording; no reference sentence). E27:209 "
  "printed the fill verbatim. Removed in d13 commit 176b104 (2026-09-24 15:40 UTC), after the results; no deviation",
  "PARAPHRASED (unrecorded post-result change)",
  "yes: CASE:6-7 'Do not reword a sentence to fit the outcome; if a sentence has to change, record the change in prereg/deviations.md'",
  "restore in the body, or move verbatim to Supp (the S8 paragraph at SX:372) under a post-result deviation",
  "\\nCapsel{Slgbm,Sxgb,Ic}{Min,Max}", "FCS [REPL-RESULT] (the placeholder is no longer in M)", "New post-result deviation (proposed C59), or restore")
a("V2-03",
  "Start control (Delta0 R3) as filled: body \"Started at its own weighted prior the same weight comes within the margin of its twin (\\Supp{S8}), so the "
  "initial score is part of what the comparison measures.\" and decision \"Started at its own weighted prior the weighted arm was within $0.005$ $\\mapseven$ "
  "of the twin (\\nCapselSlgbmWzeroMin{} to \\nCapselSlgbmWzeroMax{}), so the weight and its initial score have to be reported together.\" (section 12 R3: "
  "\"The two arms differed by less than 0.005 MAP@7 in every draw.\")",
  "PREREG_v2_capsel.md:48-49, :117; CASE:39-45; HAND:58-75 (option A); FCS start_control() :92-110; DEV:79 C43 (b)", "Delta0 R3", OPENED,
  "PARAPHRASED at M:226 ('W0 stayed within the margin in every draw (R3, ...), the twin ahead in each'); E27:166 and E27:209 printed the fill",
  "PARAPHRASED (unrecorded)", "yes (as V2-02)", "restore, or move verbatim to Supp under a post-result deviation", "-",
  "FCS [START-CONTROL], [START-CONTROL-DECISION]", "As V2-02")
a("V2-04",
  "Section 11 mapping for R1: \"for MAP@7 at the validation-selected cap, keep the unweighted twin\"; filled form \"In our replication the twin met that bar "
  "in every draw of every setting, so we would not keep the weight for this utility\"",
  "PREREG_v2_capsel.md:104-108 section 11 ('Recipe step 2'); CASE:51-58; FCS recipe_verdict() :70-78; HAND:43-44", "Category R1/R4", OPENED,
  "MISSING at M:255 (Recipe (2) now holds C46 (5)); E27:229 printed it. Removed in d13 commit a0e54b8 (2026-09-24 14:24 UTC), after the results",
  "MISSING (unrecorded)", "yes", "registered for Recipe step 2 -> body obligation; a move needs a post-result deviation",
  "A single-utility (MAP@7) verdict beside C46 (5)'s two-utility rule: must be scoped 'for MAP@7 at the validation-selected cap' to coexist",
  "FCS [RECIPE-VERDICT]", "Restore, or post-result deviation (proposed C59)")
a("V2-05",
  "Section 11 W0 qualifier appended to V2-04: \"..., for the weight as LightGBM applies it by default; started at its weighted prior the weight was not worse.\"",
  "PREREG_v2_capsel.md:109-111; CASE:76-83; S11Q; DEV:77 C41 (d); DEV:79 C43 (b)", "Delta0 R2/R3 while Delta R1/R4 (met: R3 and R1)", OPENED,
  "MISSING (E27:229 printed it)", "MISSING (unrecorded)", "yes ('the registered wording')", "moves with V2-04", "Appended to V2-04", "S11Q", "As V2-04")
a("V2-06", "Conclusion verdict: \"and in the pre-registered replication the twin led in every draw.\"",
  "CASE:68-74; FCS conclusion_verdict() :81-89; DEV:77 C41 (e)", "All settings R1/R4", OPENED, "MISSING at M:276 (E27:252 printed it)",
  "MISSING (fixed before T_a in the case document; not a plan sentence)", "author-approved wording", "Conclusion per CASE; a move needs a record", "-",
  "FCS [CONCLUSION-VERDICT]", "Record in the post-result print deviation")
a("V2-07", "Figure 3 title: \"At the validation-selected caps the unweighted twin led its weighted arm in every training draw.\"",
  "FCS fig3_title(); HAND:41", "All settings R1/R4", OPENED,
  "M:237-249: the PREREG_v2 figure is only the fallback (M:247 caption '[FX placeholder ...]') and leaves the body once fig_factorial_map_ecir.pdf exists; "
  "SX:372 'Figure~3 of the main text draws every draw' then becomes false. E27:215 printed the title",
  "AT RISK", "author-approved wording", "the figure may move to Supp (every draw is in Table S-D) if SX:372 is corrected", "-",
  "FCS [FIG3-TITLE]; publications/shared/make_fig_capsel.py", "Record")
a("V2-08",
  "Step 3d sentences (approved 2026-09-22): Section 6 \"and the two stayed inside the registered margin in every draw of the control\"; Conclusion \"though "
  "on the full data the Instacart twin still leads (single runs)\"",
  "docs/ecir_capsel_analysis_runbook.md:424-449 (2i); PSR; DEV:79 C43 (b)", "Delta0 R3", OPENED,
  "MISSING in Section 6 and the Conclusion (M:226 has 'the twin ahead in each'; M:155 says 'at c=5 the twin still leads W0' in Section 3); E27:223, E27:252",
  "MISSING (unregistered, fixed before T_a to separate single runs from the registered verdict)", "author-approved wording",
  "free (unregistered), but the removal should be recorded with V2-02..07", "-", "PSR", "Record")
a("V2-09",
  "Section 7 secondary metrics (direction only): \"raw MAP@7 of both arms, P@7, R@7, NDCG@7, recall@7 on the rarest-prevalence third of labels, share of "
  "cells stored at exactly 1.0, the 2x2 calibration interaction (W_cal - W_raw) - (N_cal - N_raw), the one-sided comparison W_cal - N_raw, and tie-rule "
  "sensitivity\"",
  "PREREG_v2_capsel.md:62-65; DEV:78 C42 (k)", "Always", OPENED,
  "SX:372 labels P@7, R@7, NDCG@7 and rare recall 'Not registered (dated 2026-09-21)'; the tie sensitivity is printed; the per-draw raw MAP@7, share at "
  "1.0, interaction and one-sided contrast are NOT printed; make_fig_capsel.py:12-13 says the one-sided contrast 'stays in Supp. Table S-D' (false)",
  "MISLABELLED + MISSING (RECONCILED.md:722 D1.1; refutation_claude.md:47, :159-161)", "direction only", "Supp", "-",
  "capsel_draws.py outputs (/draws/*/interaction, /one_sided_Wcal_minus_Nraw)", "Correction deviation (proposed C58)")
a("V2-10",
  "Sections 8 and 10 descriptives: SD of Delta over draws, mean within-draw SE, draws below -eps, Experiment B and own-cap categories (descriptive), "
  "eps = 0.0015 sensitivity, test-split categories",
  "PREREG_v2_capsel.md:67-74, :100-102; HAND:81-90", "Always", OPENED, "SX:372", "OK", "n/a", "Supp", "-", "numbers.tex macros", "-")
a("V2-11", "Section 8: \"all Delta_s values, median, min, max, number > 0, number > eps, number < -eps\"", "PREREG_v2_capsel.md:68", "Always", OPENED,
  "Table S-D SX:351-370 (tab_capsel_body.tex)", "OK", "n/a", "Supp", "-", "capsel_draws.py table bodies, make_fig_capsel.py merge", "-")
a("V2-12",
  "Section 5 full-data W0 contrasts (S1, S2; uncapped and c = 2): Delta0 = N - W0, DeltaStart = W0 - W, raw MAP@7, share at 1.0 (secondary, descriptive)",
  "PREREG_v2_capsel.md:48-49; DEV:77 C41 (a)", "Always", OPENED, "M:145-150 (Table 1, Santander LightGBM W0 columns), M:155 (XGBoost W0 uncapped), SX:278-282",
  "OK (M:155 'outside any plan except the start control')", "n/a", "Supp or body", "-", "capsel_extra.py start_control_full blocks -> numbers.tex", "-")
a("V2-13",
  "\"No deployment-protocol twin value, no capped draw, no Santander XGBoost c=2 twin value and no W0 (start-at-weighted-prior) value had been computed.\"",
  "PREREG_v2_capsel.md:8-11", "-", INDEP, "SX:349 repeats it", "MISSTATEMENT (RECONCILED.md:563 B1; refutation_claude.md:33 adds CatBoost Balanced)",
  "n/a", "Supp text", "-", "static", "Correction deviation (proposed C58)")
a("V2-14", "\"Results generated after 2026-09-24T14:59:59Z are not reported.\"", "PREREG_v2_capsel.md:83", "Always", INDEP,
  "Constraint on any PREREG_v2-governed number", "OK (C43 (d): the descriptives were computed on 2026-09-24)", "n/a", "n/a", "-", "-", "-")

# ------------------------------------------------------------------------------------------------ PREREG_v1 and T1-T7
a("V1-01",
  "\"Before computing the corresponding results, we committed written analysis plans (hypotheses, primary contrast, margin, decision rule) to our development "
  "repository; each plan's commit precedes the result files it governs. The review mirror is a single anonymous snapshot, so Supp. Table S-P lists every plan "
  "file with its SHA-256 and the commit order. The plans were self-registered rather than filed with a third-party registry. Results seen before registration "
  "are labelled exploratory in Supp. Table S-P, and deviations are listed there.\"",
  "PREREG_v1.md:127-133 section 6 ('Paper wording (fixed)')", "Always", INDEP,
  "Not printed verbatim anywhere (d13 or E27); its substance partly at M:205 (Table 2 caption), M:271, SX:546 (S-P caption); 'self-registered ... "
  "third-party registry' absent",
  "MISSING (pre-existing, no deviation)", "yes ('fixed')", "place not fixed (the Registration paragraph is natural)", "-", "static",
  "Print it, or a post-result deviation (proposed C59)")
a("V1-02", "G1a sentences: C4 supported, C2 supported (Santander); Instacart equivalent", "PREREG_v1.md:89-94; DEV:60 C24", "As the outcomes printed", OPENED,
  "SX:430, SX:432", "OK", "yes", "Supp by C24", "-", "numbers.tex", "-")
a("V1-03", "G3a outcome word \"indeterminate\"", "PREREG_v1.md:110-114; DEV:61 C25", "Outcome indeterminate", OPENED, "M:253; SX:448", "OK",
  "yes (the registered word)", "place free", "-", "numbers.tex \\nTail*", "-")
a("V1-04",
  "\"Descriptive: PSP_w@7 ..., tail recall@7, coverage@7, exposure Gini (Santander tail = 8 labels), the full frontier with intervals. Threats stated: the "
  "critique of the Jain propensity model (Schultheis et al. 2022); the Instacart top-4,000 labels are the tail of the head; ties in S.\"",
  "PREREG_v1.md:115-118", "Always", OPENED,
  "SX:448 prints tail recall and coverage; Gini, PSP_w and the frontier are not printed; no Schultheis 2022 entry in the bibliography",
  "PARTIAL (RECONCILED.md:728 D1.7)", "content", "Supp", "-", "santander_tail_utility.json /descriptive", "Correction deviation, or print")
a("V1-05",
  "XGB-default: reading D \"robust to library defaults\"; \"min_child_weight is a hessian sum, scaled by w in the weighted arm\"; \"the booster parameters "
  "of one label are dumped to the supplement\"",
  "PREREG_v1.md:60-65; DEV:62 C26; DEV:78 C42 (f)", "Always", OPENED, "SX:450 (reading and the hessian statement); the booster dump is absent",
  "PARTIAL (dump open since C42 (f))", "content", "Supp", "-", "-", "-")
a("V1-06",
  "P4: the share over draws 0-5 \"as a range\"; label \"a stability replication whose expectation was informed by draws 0-2\"",
  "PREREG_v1.md:120-125; DEV:63 C27", "Always", OPENED,
  "M:128 (range, Section 3); M:124 (Figure 1 caption, slippage range, C41 (q)); SX:466 (label)", "OK", "label yes", "range free; label Supp", "-",
  "numbers.tex \\nOddsShareDraw*", "-")
a("V1-07", "Power at twice the margin, and the five-permutation tie-rule sensitivity, for each primary contrast", "PREREG_v1.md:34, :37; DEV:46 C19",
  "Always", OPENED, "SX:430, SX:432, SX:448", "OK", "n/a", "Supp", "-", "numbers.tex", "-")
a("V1-08", "T5b \"prior information seen (smoke test)\"", "PREREG_v1.md:24; DEV:18 row 11", "Always", OPENED, "SX:410; Table S-P P15 (SX:568)", "OK",
  "content", "Supp", "-", "-", "-")
a("T-01",
  "\"(b) Otherwise the released pair stays and the text states that prior initialization and lr 3e-4 also fail. Santander MLP: the same flag at the released "
  "lr, supplement only.\"",
  "PLAN:337-344 (189925a); DEV:59 C23", "Outcome (b)", OPENED, "SX:374; M:130 ('whose unweighted MLP fails to learn')", "OK", "content", "Supp by C23",
  "-", "numbers.tex", "-")
a("T-02", "T2: \"the Instacart share stays in the abstract with its tie note\" -> C35: \"stated in the body instead (Section 3)\"",
  "PLAN:345-350; DEV:57 C21; DEV:71 C35", "Condition held (C35)", OPENED,
  "M:128 Section 3 ('On Instacart the promised shift accounts for \\nIoddsShare\\% of the drop' and '\\nIStieCellsExactOne\\% ... stored at exactly $1.0$, "
  "at least $K$ in every Instacart row'); SX:376 quotes the rule",
  "OK", "content (the share and the tie note)", "body-only (C35 names Section 3)", "-", "numbers.tex", "Post-result deviation to move it to Supp")
a("T-03", "T3: \"If the grouped repair is within 0.010 of the released value, one sentence with the number goes to Limitations\"",
  "PLAN:351-355; DEV:77 C41 (n)", "Change <= 0.01 (held)", OPENED, "M:269 (Strength of the evidence); SX:378", "OK", "content",
  "body-only (Limitations)", "-", "numbers.tex \\nScustDiff", "Post-result deviation")
a("T-04",
  "T4: \"Fig. 2B uses this axis and the 'pays only where' statement stays\" -> C20: \"The reconstruction states the necessary condition in the body\"; "
  "C41 (q): Section 6 states it as \"the inverse does not pay below a realized share of one half\"",
  "PLAN:356-360; DEV:56 C20; DEV:74 C38; DEV:77 C41 (q)", "Rule held (94eac34)", OPENED,
  "MISSING from M (removed in a0e54b8, 2026-09-24 14:24 UTC; E27:205 had it); SX:394 says 'the statement stands in Section~6 of the main text' (false); "
  "the figure is in Supp (SX:380-385)",
  "MISSING (unrecorded)", "content (the necessary-condition reading, in the direction C41 (q) fixed)", "body (C20)", "-",
  "numbers.tex \\nnInvHelped, \\nnTwinPoints", "Restore one clause, or post-result deviation and fix SX:394")
a("T-05", "T5: \"If more than 1% of cells saturate, Recipe (1) notes that a common weight also saturates.\"", "PLAN:361-363", "Held (Santander)", OPENED,
  "M:128 Section 3 has the common-weight sentence; Recipe (1) at M:255 does not (E27:229 had it there); SX:410 says 'Recipe (1) of the main text notes that a "
  "common weight saturates too'",
  "MISLOCATED", "content", "Recipe (1) by registration", "-", "numbers.tex \\nScommonSatOnePct", "Restore in Recipe (1), or deviation and fix SX:410")
a("T-06",
  "T6: \"Recipe (2) states this rule; if the selected arm is below its twin beyond the paired interval, Recipe (2) recommends the unweighted twin.\"",
  "PLAN:364-367", "Held (the twin ahead)", OPENED,
  "M:255 Recipe (2) states the factorial's selection (each arm's cap and budget) and C46 (5), without T6's twin recommendation; SX:412 says 'Recipe (2) of "
  "the main text recommends the twin'",
  "MISSING (unrecorded)", "content", "Recipe (2) by registration", "Shares Recipe (2) with V2-04 and S6-12", "-",
  "Restore (merged with V2-04), or deviation and fix SX:412")
a("T-07", "T7 optional, not run; no result exists and none is cited", "PLAN:368-369; DEV:44 C17", "-", INDEP, "Nothing cites T7", "OK", "n/a", "n/a",
  "-", "-", "-")

# ------------------------------------------------------------------------------------------------ PREREG_v3
a("V3-01",
  "P1 consequence as relocated by C44: report and Table S-R in the supplement; the main text carries one Conclusion clause, \"a popularity bias that a "
  "registered check confirms on Santander\", citing Abdollahpouri et al. 2017; no Related Work sentence",
  "PREREG_v3_rpop.md:130-134 section 8; DEV:80 C44", "P1 on Santander", OPENED,
  "Changed in d13: M:253 Section 6 now carries 'a registered check (PREREG_v3) measured ... \\nRpopSArpGainPct\\% above the twin's ...'; M:276 Conclusion "
  "'a small popularity effect (PREREG_v3)' without the citation; SX:468 and Table S-R (SX:470-483) as C44 placed them",
  "CHANGED (unrecorded against C44); check_claims.py:246-266 passes vacuously because 'registered check confirms' is absent", "content",
  "free within C44's scope once recorded", "-", "numbers.tex \\nRpop*", "Record (amend C44), post-result")
a("V3-02",
  "Addendum: \"Every Instacart number is therefore reported as an out-of-domain probe, never as a test of the theorem.\"; Case A: \"reported in the same "
  "table as Santander, labelled out-of-domain\"; \"No Instacart number is described as confirming or refuting Theorem 1(c).\"",
  "PREREG_v3_rpop_ADDENDUM_instacart.md:12-28, :51-59", "Wherever an Instacart R-POP number appears", OPENED,
  "SX:468; Table S-R caption SX:472; the body names no Instacart R-POP value", "OK", "content", "moves with any Instacart R-POP number", "-", "-", "-")
a("V3-03", "Categories P1-P3, and the filing-record correction of 2026-09-23", "PREREG_v3_rpop.md:115-119, :149-172", "-", OPENED,
  "SX:468 ('Inputs seen before filing ...'); Table S-P P36-P38 (SX:603-605)", "OK", "n/a", "Supp", "-", "-", "-")

# ------------------------------------------------------------------------------------------------ Limitations and Conclusion
a("L-01",
  "\"In the factorial only Instacart has a twin started at the weighted arm's prior; elsewhere a lead from the weighted prior does not separate the weight from "
  "the start.\"",
  "PREREG_v6_factorial.md:91-92 6 (e)", "Always", INDEP, "M:267 Scope (verbatim); a paraphrase also at M:251",
  "OK (the correction proposes a sentence after it: RECONCILED.md:570 B8)", "yes", "body-only obligation (Limitations)", "-", "static", "New deviation")
a("L-02",
  "Timing statement: C45-C47 before any factorial result; C48-C51 after the four smaller benchmarks and before any Santander, bookmarks or Instacart result; "
  "the printing rules (C45, C46) written while PREREG_v4 trained; \"PREREG_v6, C52 and C53 were filed after the four smaller benchmarks' results and before "
  "any other\"; the abstract's composition fixed by C47-C50 before the primary results",
  "DEV:87 C51 (1); PREREG_v6_factorial.md:92-93 6 (e); DEV:86 C50", "Always", INDEP, "M:271 Registration",
  "OK with RISK: it cites the unfiled C55 ('C45--C55', 'C48--C55')", "content", "body-only obligation (Limitations)",
  "Must list every print-rule deviation filed before opening (C55, and C58/C59 if filed)", "static", "-")
a("CO-01", "The Conclusion prints the keep-weight sentence (AB-04) and the start sentence (IN-02)", "DEV:85 C49 (1)-(2); DEV:87 C51 (3); C55_draft.md (3)",
  "Always", SEALED, "M:276 (\\FxKeepVerdict \\FxInterpStart)", "OK", "yes", "body-only obligation", "-", "GEN", "-")
a("CO-02", "The Conclusion prints the budget and utilities sentences (IN-01, IN-03)", "DEV:82 C46 (4); DEV:87 C51 (3)", "Always", SEALED,
  "Absent at M:276", "PENDING-C55 (3)", "yes", "removable only by C55 (3)", "-", "GEN", "C55 (3)")
a("CO-03", "A Conclusion slot for PREREG_v6 6 (d) when it leaves the abstract (C54 (2))", "PREREG_v6_factorial.md:94-95; DEV:90 C54 (2)",
  "Abstract over 250 words after the C47 (4) cuts", SEALED, "No slot at M:276", "MISSING (v7_check/report.md:103, C3: \\FxOpt{\\nFxConclMild})", "yes",
  "registered fallback", "-", "GEN would need a Conclusion macro", "-")

# ------------------------------------------------------------------------------------------------ ledger and global
a("SP-01",
  "\"Supp. Table S-P lists every plan file with its SHA-256 and the commit order\"; three categories: registered / not registered (dated) / chosen after the results",
  "PREREG_v1.md:131-133; DEV:64 C28", "Always", INDEP, "SX:544-636, rows P01-P53 (to C54); SX:485 'P41 to P53'",
  "PARTIAL: no rows for C55, C56, the correction deviation and the withdrawal note", "n/a", "Supp (registered location)", "-", "static", "-")
a("SP-02", "\"The registered sentences, verbatim (deviation C55)\" block: its label paragraph and labelled items", "C55_draft.md (unfiled)",
  "When factorial_numbers.tex exists", SEALED, "SX:494 label; SX:495-500 items; SX:487 skips an empty item silently", "UNREGISTERED (C55 unfiled)",
  "yes (items)", "Supp", "-", "SX \\SuppFxItem over GEN macros", "C55")
a("G-01", "Principle: \"no registered sentence leaves the paper and its supplement\"", "C55_draft.md; handoff_2026-09-26_next_session.md:37-38",
  "Always", INDEP, "All", "Broken today for V1-01, V2-02..07, T-04..06 (ANCHORS.md section 6)", "n/a", "n/a", "-", "-", "-")
a("G-02",
  "Cut-offs and forms: \"a setting with fewer than five draws by then is analysed with '(n = k)' or reported incomplete; nothing is retrained after the "
  "cut-off\" (PREREG_v4: 2026-10-01 12:00 JST; PREREG_v5/v6: 2026-10-02 12:00 JST)",
  "PREREG_v4_factorial.md:118-119; PREREG_v5_factorial.md:70-71; PREREG_v6_factorial.md:112-114", "Always", SEALED, "Through GEN forms", "OK", "forms yes",
  "n/a", "-", "GEN n_note()", "-")
a("G-03",
  "Section and object names inside registered texts: \"Section 6\" (C49 (2), C51 (3), C54 (4), PREREG_v6 6 (a), (b), (d), C41 (q)), \"Section 3\" (C35), "
  "\"Section 4\" (PREREG_v3 section 8), \"Recipe (1)/(2)\" (T5, T6, PREREG_v2 section 11), \"Supp. S8\", \"Table S-F/S-I/S-P\", \"the Introduction, the "
  "Contributions and the Conclusion\" (C46 (4), C54 (3))",
  "as listed", "Always", INDEP, "M section numbering as in draft 13", "OK while the numbering is unchanged", "n/a",
  "a restructure that renumbers or removes these objects must map them in a filed deviation", "-", "-", "A mapping clause in C55 / C59")

(HERE / "anchors.json").write_text(json.dumps(A, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
HEAD = ("| ID | Text / template (verbatim) | Registered by | Prints when | Result | Location in draft 13 | Status | Verbatim? | May move? | "
        "Depends on | Fill (script -> macro) | Deviation needed to move |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n")


def esc(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ")


(HERE / "anchors_table.md").write_text(HEAD + "".join("| " + " | ".join(esc(r[k]) for k in K) + " |\n" for r in A), encoding="utf-8")
print(len(A), "anchors")
