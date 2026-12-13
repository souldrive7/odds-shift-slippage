# Handoff — 2026-09-19 (evening JST), after the start-control session

**Start here.** Superseded for the body's presentation by `docs/handoff_2026-09-20_presentation_revision.md` (deviation C41 (m), commit d9e227f); read that file first and this one for the machine, Drive and start-control state. This file supersedes `docs/handoff_2026-09-19_fable.md` for the paper's state; that file still holds
the machine and Drive layout, the audit findings of the morning and the rules, which are unchanged. The session plan
(approved by the author, with every decision recorded) is the user plan file
`please-start-in-plan-fizzy-unicorn.md`; deviation C41 in `prereg/deviations.md` records what was done and why.

## 1. What changed today (all committed on `ecir27`, pushed to `dev` only)

1. **The registered uncapped W0 contrast now exists.** PREREG_v2_capsel section 5 registers full-data W0 contrasts
   uncapped and at c = 2; no code computed the uncapped one. `code/capsel_extra.py --merge-start-control` adds the
   block `start_control_full` to `capsel_extra.json` (LightGBM and XGBoost, uncapped and c = 2; every other key of the
   file is unchanged, checked by diff). Full-data arms only; no draw read; both computations of the uncapped arms are
   byte-identical (`docs/audits/2026-09-19_capsel_double_computation.md`). The block also reproduces the released
   decomposition macros from the released arrays to the printed digit (regression check).
2. **The paper's construction is now "the start, not the weight, is what the inverse gets wrong" (construction A of
   the plan).** Evidence, Santander full data, both libraries: started at its weighted prior (W0) the booster leaves
   0.0% of cells at 1.0 uncapped (W: 16.6%), realizes 0.93 of ln w_j, has slippage -0.009 uncapped and -0.019 at c = 2
   (W: +0.529 and -0.153), and the textbook inverse returns 0.814 against the twin's raw 0.808 (uncapped) and 0.823
   (c = 2). Calibrated, W0 is ahead of the twin uncapped (twin minus weighted -0.0059 [-0.0069, -0.0049] deployment,
   -0.0072 test split) and behind it at c = 2 (+0.0035 [+0.0027, +0.0042]; +0.0005 test split). The abstract,
   Contribution 3, Section 3 ("The start is part of the configuration"), Section 6 ("A start and a budget"), the Recipe
   (new step: start the booster at its weighted prior if a weight is used) and the Conclusion say this; the registered
   sentences, categories, margins and the Recipe (2) mapping are untouched. Recipe (1) keeps the unweighted default,
   with both values printed (the author's decision).
3. **Fig. 3's grey diamond had the wrong sign** (`W_cal - N_raw` on a twin-minus-weighted axis); the figure script now
   draws `N_raw - W_cal`. No metric was computed; the figure is generated on 09-24.
4. **Page budget.** With the six placeholders filled (R1 x 3, the G2 start sentence, the section-11 qualifier, the
   R1 conclusion) and a dummy Fig. 3 of the real size, the body ends on page 12 with about one line to spare
   (measured with a layout mock; the mock files are not in the repository). About 20 lines were cut to make room
   (C41 (f) lists them; no evidence left the paper). If the 09-24 fill overflows, the reserve cuts are: the
   "shares above 100%" clause is already gone, so next are `main.tex` "Over six draws ..." (keep, registered),
   the Fig. 1 caption's interval sentence (-0.3), Table 1's caption "(a reference, not a bound)" (-0.3), the Limitations
   "Registration" paragraph's second sentence (-1), and the Related Work clause on cost-sensitive boosting (-1).
5. **Clarity items of audit D** applied: Theorem 1(c)'s conditions restored in the Conclusion, the corrected score
   defined in the theorem, WGB expanded with its citation, the sign convention stated once (Section 2), the "so ... so"
   sentence split, Fig. 1's caption says raw, Table 1's caption names the in-sample row's row set, the decomposition
   sentence uses the all-row macros `\nwhatifN`/`\nwhatifS`. References added (all already in the bib): Tsoumakas 2011
   (MULAN, was uncited), Lipton 2018 and Alexandari 2020 (label shift), Dembczynski 2012, Rahimi 2020, Matsubara 2024.
6. **Abstract** rewritten around construction A: 237 words after the night audits, no number, no direction of the replication; the last
   sentence now says "a registered tail-utility test is indeterminate" (the case-sentence template said "untested";
   C41 (e)). The title is unchanged. `publications/ecir/submission/abstract.txt` holds the text for EasyChair.
7. **Supplement S8**: the start paragraph names W, N, W0, N0, the two full-data c = 2 references (released pair,
   weighted arm trained on workstation A; the replication's retrain on workstation B, `\nStartTwinGapTs` +0.014 against
   +0.015), the W0 reading and the uncapped values, and one descriptive sentence on rare-label recall (W0 0.63 against
   the twin's 0.15 uncapped). Table S-P: row P33 (C41); the "this version" row now sits last.
8. **Records**: C41 in `prereg/deviations.md`; `REPRODUCE.md` row for the merge command; `scripts/check_claims.py`
   gained the claim `started-right-keeps-the-promise` (7 claims).
9. **Evening audits (four read-only agents: claims, numbers, three-reviewer read, copy-editing), refuted or confirmed
   against the artifacts, confirmed items applied (C41 (g)).** Numbers: all 46 new macros re-derived independently,
   the nine regression macros reproduce, the diamond sign is right. Applied: the abstract and introduction scope the
   start reading to Santander and say the inverse "returns close to the twin's score" (0.814 vs 0.808 / 0.823, no
   ranking statistic); Contribution 3, Section 3 and Recipe (1) state both sides of the calibrated W0 contrast
   (inside the margin at c = 2, slightly beyond it in the weight's favour uncapped: -0.0058 deployment, -0.0072 test
   split); the LightGBM W0 macros now read the blocks that set W0 against the released pair (`\nSsatOne`, `\nSslip`,
   `\nSmdsTwoslip` come from that twin), so no sentence mixes machines; the Recipe keeps the registered comparison in
   step (2) and puts the weighted-prior start in step (3); "by more on the test split" names c = 2 and c = 5 (c = 1 is
   inside the margin); the round budget is stated as covering the distance from the start; the Registration paragraph
   discloses when the start reading was fixed; "default-start" qualifies the old sentences that W0 now contradicts;
   the comma before [CONCLUSION-VERDICT] fits the lowercase "and in the pre-registered replication ..." the fill
   script inserts; M_shift is named as the twin under post-hoc logit adjustment; the Byrd-Lipton sentence states the
   boosted mechanism; the supplement's start paragraph is three paragraphs with the arms named (W0 - W, N0 - N) and
   the released pair's number attributed to Table S-D's test-split column, and `derive_supplement.py` no longer writes
   the stale "Figure 2 of the main text" into the Instacart cap-sweep caption. Refuted: "the open marker is a
   test-split value" (it is the deployment reference, `make_fig_capsel.py:55`); "the numbers gate skips
   supplement_extra.tex" (supplement.tex inlines it); "0.0% may be rounding" (exactly zero).
   **Page budget after this round: with the six placeholders filled the body ends on page 12 with about one line to
   spare** (mock rebuilt after every cut). The abstract is 237 words after the night audits; with the R1 result sentence (17 words) it stays
   under 250.
10. **Clarity and significance set (author's choice from a ranked list)**: W, N, W0 defined once in Section 2 and used
    in Sections 3 and 6; the step budget and the start defined as terms; the price stated in the introduction
    (`\nScapSelTwinGapPoint` at the selected cap, `\nwhatifN` to `\nwhatifS` uncapped, W0 raw `\nStartWzeroRawUncLgbm`);
    the label-shift clause names the order the comparison keeps; the conclusion closes with the practical sentence
    ("set the start when a weight is used, compare with the twin under one contract, and name the start in the
    verdict"). Not applied (offered, declined for now): a mechanism figure in place of Table 1, the rare-label recall
    in the body, a Q&A table, a re-read of the fixed version by the three reviewer roles. Mock after this set: page
    12, about one line to spare.

## 1b. Evening: variant B' (source 0731735, checksums 06fc85a, both on `dev`)

Two layouts were built and read blind (record: `docs/audits/version_ranking_2026-09-19/README.md`): A kept the repair ladder as Table 1, B replaced it by a mechanism figure. Final choice B': the figure keeps only its left panel (Fig. 2: each Santander label's ln w_j against the step budget T*eta*c of each cap; `publications/shared/make_fig_mechanism.py`, from `santander_ladder.json`), and the W/W0 contrast is a real LaTeX table (Table 1, `tab:start`; both datasets, six rows, macros only; new `StartTwinGap{tag}Point` in `make_tables.py`). The repair ladder is Supp. Table S-L (`tab:ladder_ecir`, head of S8; `derive_supplement.py` rewrites the arXiv-derived references). Common fixes applied: budget framing in the Limitations, XGBoost as shipped = W0 in Section 3, abstract last-but-one sentence ("still did not beat the twin at the selected cap"), Section 6 numbers from the released pair (N - W = \nStartTwinGapTwoLgbmPoint, W0 - W = \nStartWzeroGainTwoLgbm; N0 - W0 stays the retrained pair, labelled), MLP scope, MLP slippage sentence restored. Page budget: the filled mock ends on page 12 with about 3 spare lines (cuts: table-duplicated numbers left Section 3, Section 6, the Recipe and Contribution 3; the Limitations bootstrap sentence and the Conclusion's closing sentence). Deviation C41 (h) records it. PDFs: Drive `ecir27_pdf/0731735_start_table/` and `current/`.

Recheck agents (AC comparative read against 3f83ad0, copy-edit) ran after the commit; the confirmed items (Supp. Table S-L as a `table*` float, Contribution 3 scoped and phrased by the margin rule, the S8 sentence naming the released pair the body quotes, the intro's deployment value, Table 1's self-contained caption, the bootstrap limitation restored, abstract punctuation and "either selected cap") are in the next commit; the table of items is in `docs/audits/version_ranking_2026-09-19/README.md`. The abstract to paste is the text of that commit (237 words).

## 1c. Night: the causal reading withdrawn (deviation C41 (i))

An external assessment (GPT) of 1766882 and a nine-point follow-up were verified against the result files (`docs/audits/version_ranking_2026-09-19/README.md`, section "Causal wording audit"). Verdict: the construction-A wording of 86f3020 ("the cause is the start, not the weight", "started right", "keeps the promise", "the unweighted model stays the default") overstated a single full-data intervention and contradicted Table 1 on the same page (Instacart c = 5: W0 slippage +0.051, twin lead +0.0163). No git rollback: the B' layout and all numbers stay; the wording was rewritten. The start is now "a major boundary condition"; the abstract (237 words) states the population condition, the twin's shared elements, Theorem 1(c)'s conditions and the selected-cap control result by the registered margin; the contributions are the operational measurement, the finite-training limitation and the matched evaluation contract, with saturation and the dead-label fallback as supporting findings. Rejected review items (with reasons in the record): "same configuration" for the twin (released pairs mix machines), "determines which configuration to retain" (wider than the registered rule), dropping "pre-registered" (the plan governs only runs generated after its commit; the body discloses the known full-data gaps), a title change. Page budget: the filled mock ends on page 12 with about 3 spare lines. The EasyChair abstract is the text of this commit.

## 1d. Night, second audit: registration scope of the control (deviation C41 (j))

A second nine-point audit of 869ad51 was verified against PREREG_v2_capsel.md (section 5: W0 contrasts are registered for the S1 draws at c = 2 and the full-data S1/S2 arms) and the result files. Accepted: the abstract and Contribution 3 had generalized "a registered control" over all three replication settings; they now say "registered for Santander LightGBM"; the abstract names the estimand, the shared start in the theorem clause, the weighted arm as the subject of the uncapped loss, "a metric-level audit residual" (also in the intro and Contribution 1), and "whether the weighted configuration is kept"; the Limitations name the five draws as 90% subsamples of one training set. Rejected with evidence (record: `docs/audits/version_ranking_2026-09-19/README.md`): weakening "major boundary condition", "closely realizes the nominal shift", "no probability at exactly 1.0 on either dataset", "pre-registered replication", "the capped shortfall remains"; "same configuration"; a title change. P2 applied: the supplement's lettered tables no longer consume a number (S19 and S34 exist again), "ceiling" prose reads "in-sample reference" (column names kept, with the note in the supplement abstract), "Registered checks and their status", two within-pair sentences. Abstract: 237 words. The EasyChair abstract is the text of this commit.

## 1e. Night: ten-agent audit (deviation C41 (k))

Nine read-only agents plus a change controller audited 705af21; the verified items and the rejected ones are in `docs/audits/version_ranking_2026-09-19/README.md` (section "Ten-agent audit"). Applied: the S8 Instacart start-control paragraph (protocol of the compared gap, evidence label, placement, the cap-selection disclosure with the calibrated scores), the abstract's Instacart clause ("the capped twin still leads"), Contribution 1 and the Limitations scoped to the boosted / Santander MLP pairs, the Conclusion's "uncapped", Figure 1's unsigned decrements and evidence level, the Figure 3 script redesign (W0 cross only for Santander LightGBM; grey reference row; no diamond; shared x; legend; dry-tested on synthetic scratch input, nothing written into the repository), the three sentences that pointed at Table S-D for per-draw Delta0 / categories, the supplement layout (raggedbottom, Table S-L natural width, S2/S3 sizes), TrueType fonts, REPRODUCE.md's ECIR map, and a dozen language items. For 09-24: the filled mock now has about one spare line on page 12; check the page after Fig. 3 lands; the five script-vs-plan discrepancies of `fill_case_sentences.py` (mixed categories fall through to the R5 wording; "at least one setting"; the caveat's "(median m')"; the shortened reference sentence; the G branch by Delta0 alone) are compared with the plan at the dry run and any hand correction is recorded here and in `prereg/deviations.md`; `\nbootB` in the Fig. 3 and Table S-D captions becomes `\nCapselBootB` once `make_tables.py` emits it.

## 1f. 2026-09-20: the author's title and abstract (deviation C41 (l))

A four-agent difference audit of 6d7d2c1 (scientific consistency, language, a skeptical reviewer, freeze regression) found no scientific error in the title or abstract and two unrecorded word cuts ('exactly', '(full-data runs)'), both restored. The author then supplied a rewritten title ("When Weighted Odds Fail: Class Weights, Start Rule, and Textbook Inverse in Boosted One-vs-Rest Top-K Ranking") and abstract (265 words); it was checked against the body and the result files, three terms were aligned with the body ('at exactly 1.0', 'budget', 'kept'), and it is the text of this commit (`submission/title.txt`, `abstract.txt`). No documented hard word limit exists for the EasyChair abstract (LNCS suggests 150-250); with the registered result sentence (12-21 words, hand-written, added after 2026-09-24T03:00Z) the abstract will be about 280 words. `tests/test_pipeline_names.py` checks that the printed title, the PDF title and `title.txt` agree.

## 2. Open items, in order

| When | Item |
|---|---|
| now | EB runs `transfer/aw_to_eb/aw_instacart_w0_2026-09-19.md` (the wrapper `eb_instacart_w0.py` imports from EB's checker worktree 508003e; full-data Instacart arms at c = 5 and uncapped, both protocols, user bootstrap). When `transfer/eb_results/2026-09-19_instacart_w0/instacart_start_control.json` appears: verify the input hashes against `status.md`, copy it to `artifacts/results/canonical/instacart_start_control.json`, add its macros in `make_tables.py` (same names with an `Ic` tag), one sentence in S8 and the Instacart values in C41, commit |
| now | EB reported (15:44 JST) that `outputs_matched_pair/unweighted_mds5` does not exist on workstation A (the Instacart capped twins were trained on B, C30), so its c = 5 W0 block was skipped and the 09-24 runbook's `--ref-twin` would have failed. The array (3.8 GB, released twin, hash 07788e8d...) is on Drive `transfer/aw_to_eb/arrays/instacart_unweighted_mds5/` with `aw_instacart_twin_2026-09-19.md`; EB verifies the hash, places it, reruns the c = 5 block (`--skip-uncapped`, output `instacart_start_control_c5.json`). The runbook's pre-check now lists it |
| done 16:03 JST | EB's uncapped Instacart W0 block arrived and was verified (input hashes = status.md and instacart_whatif.json; code 508003e clean): W0 saturates 0.0% (W 19.4%), raw 0.163 against the twin's 0.131 and the what-if's 0.090 (slippage -0.073), the inverse returns 0.238, and calibrated W0 leads the twin by 0.025 (deployment) / 0.027 (test split), rare-tercile recall 0.14 vs 0.06. Imported as `artifacts/results/canonical/instacart_start_control.json`; macros `
StartWzero*UncIc` (and `*FiveIc` once the c = 5 file `instacart_start_control_c5.json` arrives). Not yet in the body: the author decided to add uncapped and c = 5 together if the c = 5 block lands by 2026-09-20, otherwise to finalize with the "On Santander" scope |
| done 17:37 JST | EB's c = 5 block arrived after the twin transfer (hash 07788e8d... verified on both sides): at c = 5 the twin leads W0 by +0.0163 [+0.0156, +0.0171] (test split +0.0122) against +0.036 at the default start; W0's raw 0.162 falls short of the what-if 0.213 (slippage +0.051), realized share 0.82, inverse 0.238. Imported as `instacart_start_control_c5.json`, macros `\\nStartWzero*FiveIc`. Author's decision: both Instacart blocks go into the body and the abstract now names both datasets ("saturates no cell on either dataset; on Santander it keeps the promise ..., while on Instacart the capped shortfall remains"). Applied in Section 3, Contribution 3, Recipe (1), Limitations, the Conclusion and Supp. S8 (paragraph "Instacart"); C41 records the values. Page 12 has about ten spare lines with the placeholders filled (measured with the mock after restoring sentences cut in the two rounds before) |
| by 2026-09-21 23:59 UTC | Paste `publications/ecir/submission/abstract.txt` (237 words, the 0731735 text; the last sentence changed from the 3f83ad0 text) into EasyChair; the title and keywords are unchanged |
| 2026-09-24 12:00 JST | `docs/ecir_capsel_analysis_runbook.md` unchanged. Then: `fill_case_sentences.py --dry-run`; compare the start-control sentence it chooses (by the category of Delta0 alone) with the G1-G3 table of `docs/ecir_capsel_case_sentences.md`; if Delta0 is R2 or R3 while Delta is R1 or R4, append the plan's section 11 qualification to the Recipe (2) verdict sentence by hand, in the registered wording; replace `\nbootB` in Fig. 3's caption by a macro from the capsel JSON's `_meta.bootstrap.B` (add it to `make_tables.py`); build without `ALLOW_PLACEHOLDER`; if the body overflows, use the reserve cuts above; then the audits of `docs/ecir_final_audit_plan.md` |
| after 09-24 | Fig. 3: confirm the grey diamond of the full-data row sits on the twin's side (N_raw - W_cal = +0.0115 at c = 2) |

## 3. Rules (unchanged)

No metric on any capped draw before T_a (EB and AW); registered sentences, categories, margins and the Recipe (2)
mapping fixed; numbers only as macros; v0.4.1 macros unchanged; body exactly 12 pages; no new training; do not modify
`code/capsel_draws.py` or `code/fill_case_sentences.py`; never check out the training worktrees; manifest regenerated
alone as the last step; submission checksums in a separate commit after the source commit; push only to `dev`.
Shell heredocs mangle backslashes on this machine: write edit scripts to a file (the Write tool) and run them.
