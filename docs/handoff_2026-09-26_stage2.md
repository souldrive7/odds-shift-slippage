# Handoff 2026-09-26 (evening): Stage 2, day 1 done; start here

Written 2026-09-26 by the Stage 2 integrator. Replies to the author are in Japanese; repository files stay in English. Nothing sealed was opened; the queues were not touched.

## 1. State
- **Records (ecir27, pushed to dev at 1067c21):** C57 (e55c10c), C58 (f5cb446), C55 (d5a9564), C59 (1067c21); the Stage 1 record (62bfe56); this handoff and docs/audits/2026-09-27_stage1/stage2_day1/ (the day's verification files, rows, scripts, ledger). All four pre-opening records of kickoff section 2 are filed. Table S-P rows: P54-P57 (hashes in stage2_day1/README.md).
- **Manuscript base: branch `stage2` (worktree C:/dev/oss-stage2), 1988db1** = draft 13 (627d2d7, never edited) + the ecir27 records + branch stage2-code (worktree C:/dev/oss-stage2-code). It holds: the C55 (6) diagnostic, the C55 (7) margin table, the C46 (6) AUC diagnostic, the Instacart W merge, the C55 (8) budget-sentence form, the 6 (d) Conclusion slot, scripts/check_build_gates.py hooked into make_ecir.sh, the mirror redaction of prereg/ with prereg_redaction.txt, the S-P rows, and the Fig. 1 design C candidate (publications/shared/figures/fig1_slippage_ecir.pdf; adopted only if it wins the reader test, D-2). Not pushed yet.
- **Tests:** display 60 (-k "not compile"), gates+mirror 13, fig1 2, slippage 10, margin+AUC 19; full suite 181 passed with one pre-existing unrelated failure (tests/test_pipeline_names.py: the exporter's README rewrite still carries the first version's title). check_release_safety OK on every worktree.
- **Queues (metadata only, 16:00 JST):** AW: v4 LightGBM done, v4 XGBoost full training, v5 bookmarks 6 processes, v6 waits; EB per the 09-26 morning handoff (v6 (b) tonight, v6 (a) then v5 W by 09-27 morning). Cut-offs unchanged: v4 2026-10-01 12:00, v5/v6 2026-10-02 12:00 (local).

## 2. Rulings the author still owes (asked on 2026-09-26)
1. C55 (8) placement in C47 (5)'s form: the code prints "... in no analysed setting, so its cost at 60 trees depends on the budget, and was analysed in too few draws on {settings}." (clause before the too-few-draws clause). OK or the other order.
2. C58 (10)'s parenthetical is inexact for PREREG_v3_rpop.md (see stage2_day1/README.md): fold the correction into the opening record (recommended) or file it alone.
3. Title test: run with Claude readers only now, or wait for Codex (external send needs an approval).
4. Fig. 1 reader test (design C vs draft 13's Fig. 1): run with Claude readers (protocol in stage2_day1/fig1_design_c_report.md).
5. Opening 1 on 09-28 morning after the records and code are pushed (plan file), or the kickoff's 10-01/10-02 openings.
6. Push of stage2 and stage2-code to dev.

## 3. Next steps (09-27)
- Push stage2 and stage2-code (after approval). Run the title test and the Fig. 1 reader test (Claude readers) in the background; apply their pre-specified decision rules.
- H-prime skeleton on the two full-layout mocks (w0_leads_full, incomplete_full: docs/audits/2026-09-26_table3/ and the adversarial report build them); measure the page; tag ~15 cut-first lines. Body wording items the gate found in draft 13 (main.tex:100 "never" in the theorem, :114 "not equivalent", :130 "MLP fails to learn") are rewrite items: reword or allowlist.
- Numeric category table writer (Table 2; 12_FIGURE_TABLE_PLAN section 3.2; make_factorial_display.py must read delta_map/delta_rare, adversarial_v1.md:158-183 asserts) and the Supp. Table S-J writer: not yet written.
- Opening record (proposed C60) template: the time each sealed file is opened, the order, the queue milestones, the C58 (10) correction, the XGBoost selection line (D-6) time if seen.
- CLIs for the operational session after opening (placeholders for the sealed roots): see the agents' reports in stage2_day1/README.md's referenced commits; in short, per setting: `code/factorial_slippage_diagnostic.py --analysis <FX>/<setting>_factorial.json --arrays <R> --prior-meta <R>/fx_n_cinf_full/run_meta.json --setting <setting> --arms w,w0 --out ...` (mild: `--arms wh,w0h --twin-arrays <R4>`; Instacart: `--flat-layout`); `scripts/make_margin_sensitivity_table.py --in <FX>/*_factorial.json --prereg-v2 artifacts/results/canonical/{santander_lgbm,santander_xgb,instacart}_capsel_draws.json --out-dir <OUT>`; `code/factorial_auc_diagnostic.py --analysis ... --arrays ... --prior-meta ... [--released-weighted <canon>/weighted_mds2 --released-twin <canon>/unweighted_mds2]`; `scripts/make_factorial_display.py ... --file instacart_w=<FX>/instacart_w_factorial.json`.

## 4. Rules that held today
Every prereg write, push and deletion was approved first; the root SHA256SUMS.txt is committed with its content (the pre-commit hook enforces it); times in UTC; no country or time-zone name, no "odds-shift" in any new text; no sealed path opened (the sealed folders' mtimes: fx_results 09-25 07:00, fx_display_real_partial 09-25 07:27; fx_logs is written by the queues).

## 5. Author rulings of 2026-09-26 evening (binding)
1. C55 (8) in C47 (5)'s form: keep the implemented order (the cost clause before the too-few-draws clause).
2. C58 (10)'s inexactness for PREREG_v3_rpop.md: one correcting sentence in the opening record (C60); Supp. Table S-P's mirror table lists both hashes (as registered, ea27279241f23422; as amended, bcab5c190961f8e3).
3. Title test: run with Claude readers (opus x2, sonnet x2, opus x2 with the second prompt) and add Codex; the candidate set may go beyond the combinations (better titles allowed).
4. Fig. 1 reader test: run; if design C loses, design D.
5. Opening 1: first lay out when each setting becomes available, then ask for the go; no opening without it.
6. Push approved and done (ecir27 8d5a645, stage2 1988db1, stage2-code bae17c3 on dev).
The 09-27 work is brought forward to the evening of 09-26.

## 6. Rulings of the late evening (2026-09-26) and the test outcomes
- Fig. 1: design C lost the first pre-specified reader test (paired 6-0 for C; accuracy 34/36 vs 36/36; read-twice 12 vs 11); design D is current. The author allowed ONE pre-declared re-test of a revised C' (label placement in panel (c), per-label axis wording in (b), the reach line scoped to the default start, the "k of L" count printed, annotation collisions removed); if C' fails any criterion, D is final. Records: docs/audits/2026-09-27_stage1/stage2_day1/fig1_test/ (first test); the second test's pre-declaration and result go to fig1_test2/.
- Title: TT-04 "Does a Class Weight Pay? A Matched-Twin Audit of Class-Weight Slippage in Boosted One-vs-Rest Top-K Ranking" adopted under D-14 (8-0 over T2, misreadings 0 vs 4; Codex ran as reviewer C). To do: change \title in stage2's main.tex and publications/ecir/submission/title.txt; the author updates EasyChair before 10-06. Record: stage2_day1/title_test/.
- Opening 1: 2026-09-27 morning, after the operational session reports Instacart W (PREREG_v5 (b))'s analysis end; then the author's go. Groups: Santander LightGBM v4, Instacart v4, Instacart N0 v6 (b), the four benchmarks v6 (a), Instacart W v5. Opening 2: Santander XGBoost v4 + bookmarks v5 at their analysis end. Opening 3: Santander v6 at the 2026-10-02 12:00 cut-off (local). C60 template: stage2_day1/C60_template.md (needs the author's approval as a prereg write before it is filed).

## 7. Night of 2026-09-26: outcomes and state at close
- **Fig. 1: design D is final.** Design C lost the first test; the revised C' lost the second, pre-declared test on the direction/sign criterion (14 vs 8; paired preference 6-0 for C', accuracy 36 = 36). No third test. C' script and figures stay in stage2 as a candidate record; the body switch is `\FigOneDesignCfalse`. D is more than a caption relabel (the decomposition's dots/arrows); the printed figure is draft 13's decomposition with the D caption; TODO-H 7 asks to rename its row label "promised odds shift" before submission (the coined phrase must not ship).
- **Title TT-04** in stage2's main.tex (781b73b; the title line was broken by a sed `\t` in that commit and repaired in 3521b7f). submission/title.txt still holds the EasyChair text; update it when the author updates EasyChair.
- **Rulings:** (k) marks once per comparison (code default; C60 item (6)); abstract edge case = (A) no change (C60 item (8)); C58 (10) correction (C60 item (7)); opening 1 on 09-27 morning after Instacart W v5's analysis end, then the author's go.
- **Page fit (stage2 3521b7f, HYPOTHETICAL mocks):** w0_leads_full ends on page 12 with 3.4 free lines (D, numeric Table 2, cut-first applied, Sections 1/2/4/6/9 condensed); incomplete_full about 24 lines over, of which 22 are registered fills. A realistic-worst-case measurement (only Santander v6 incomplete; long-verdict outcomes) runs tonight: scratchpad/hprime_mocks/realistic_worst_case_report.md. Flip condition 3 is judged on it before opening 1.
- **Branches:** ecir27 (records; local commits after 8d5a645: 6869cb0, a4077b6, 0b9c8c2 and this handoff), stage2 (781b73b, b29d3b2, d7bf365, 3521b7f), stage2-code (38f894d, merged into stage2). Push pending.
- **Morning sequence (09-27):** operational session reports "Instacart W ... analysis end" -> author's go -> C60 filled from the template (opening 1 times) and approved as a prereg write -> open group 1 in the fixed order, recording each file's time and SHA-256 -> run the display, the C55 (6)/(7) and C46 (6) scripts -> fill, select the variant, rebuild, measure -> blind review prep.
- **Realistic worst case (measured 2026-09-26 night, stage2 3521b7f):** Santander v6 at 3 draws = 3.4 free lines; at 2 draws = 2 lines over (one pass-2 lever covers it); long-verdict outcomes (settings named one by one, W0 R2, rare differing, milder weight differing) = about 16 lines over and a 288-word abstract (C47 (4)'s free-text cut to a 44-word opening reaches 250); closes only with every free-text lever. Flip condition 3 is NOT met: H-prime stays. Reserve lever (dropping the Conclusion's third copy of the keep-weight sentence, about 5 lines) is a registered print location (C49 (2), C51 (3), C55 (3)) and would need a deviation before opening; not filed. Report: stage2_day1/realistic_worst_case_report.md.

## 8. FAR-Trans and synthetic experiments: shelved until the submission (author's ruling, 2026-09-26 night)
The author's two-stage plan (FAR-Trans financial-asset recommendation experiments E1/E2/E5/E8 and synthetic experiments S1-S3, with a rejection-risk audit, an AW/EB environment audit and Git-frozen plans) is shelved until the ECIR submission is complete (2026-10-06). Until then: no FAR-Trans or synthetic run, no plan document, no reading of the local FAR-Trans material (C:/dev/corpdocs/data_open/far_trans, downloaded 2026-09-23; its cache/ of 2026-09-24 may hold pilot numbers and is treated as unopened). Stage 2 continues as planned, starting with opening 1 on 2026-09-27, with no mixing of information. After the submission the author assesses; only if time allows and the work is expected to raise the acceptance chance is the plan taken up, in a new session, with two amendments: Stage A = the frozen ECIR submission (tag it as the baseline), and no training on AW/EB while registered queues run.

## 9. Schedule update (author's request, 2026-09-26 night): shorter freeze
Fixed points: training cut-offs v4 2026-10-01 12:00 and v5/v6 2026-10-02 12:00 (registered, local time); upload deadline 2026-10-06 20:59 (target 12:00). Everything else moves forward by about three days.

| day (local) | work | author |
|---|---|---|
| 09-27 | Opening 1 after the operational session reports Instacart W's analysis end: C60 filed, group 1 opened in the fixed order (times, SHA-256), display + C55 (6)/(7) + C46 (6) run, fills into the skeleton, variant selected mechanically, page measured; sections finished against real fills | go for opening 1; C60 prereg write |
| 09-28 | Opening 2 when Santander XGBoost v4 and bookmarks v5 report analysis end; fills; supplement S8/S-F/S-I/S-J updated; first full internal PDF with only the Santander v6 slots pending; full-layout page check | go for opening 2 |
| 09-29 | Blind review round 1 on that PDF (opus, sonnet, Codex; calibrated form); presentation-only fixes prepared (no registered sentence, no number) | — |
| 09-30 | Fixes applied; page-fit reserve used if needed; RELEASE_CHECKLIST dry run; mirror export dry run with the redacted prereg copies and prereg_redaction.txt; fresh-clone dry run | — |
| 10-01 | 12:00 v4 cut-off (no v4 setting should remain); if Santander v6 (a) is complete, opening 3 early -> fill -> freeze-candidate PDF the same evening (track B) | go for an early opening 3 |
| 10-02 | 12:00 v5/v6 cut-off -> opening 3 (track A) -> fill -> final build -> short blind round 2 (two readers, presentation only) -> **FREEZE by 22:00** (track B: freeze on 10-01 evening) | opening 3; freeze |
| 10-03 | Mirror export, fresh-clone verification, submission checksums (their own commit), author updates the EasyChair title (TT-04) and abstract; **upload target 10-03** | push, mirror, EasyChair, upload |
| 10-04 to 10-06 | Buffer only (nothing scheduled); the deadline stays 10-06 20:59 | — |

Risks to the shortened plan: AW's queue timing for XGBoost v4 draws and bookmarks (opening 2 may slip to 09-29); review turnaround; the long-verdict outcome (M3) needing every free-text lever. If opening 2 slips, round 1 runs on the 09-28 PDF with the affected cells pending and round 2 covers them.
