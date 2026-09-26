# Handoff 2026-09-26: for the next session (plan comparison, Fable grill, finishing the paper)

Written 2026-09-26 (morning). Start here in the next session. Replies to the author are in Japanese; repository files stay in English.

## 1. What the next session does (the author's instruction)
1. **Compare two plans independently.**
   - The first is the current paper, draft 13.
   - The second is the author's own paper plan, drafted with GPT.
   - Choose a final plan that can be finished before the deadline.
   - **Ask the author for the GPT-drafted plan file first.** It is not in the repository.
2. **Grill the chosen plan with Fable 5.1**, then finish the paper.
3. **Keep the experiments running until the plan is fully decided.** Do not cancel or change a queue before then.

### Suggested procedure
- **Put both plans at the same level before assessing them.** A finished paper against an outline is not a fair comparison.
  - Reduce draft 13 to a plan-level outline. The reverse outline in capsel_run_2026-09-24/panel3_2026-09-25/ helps: claims, contributions, displays, evidence, page budget.
  - Assess each outline blind, on the calibrated ECIR form (capsel_run_2026-09-24/panel_2026-09-25/rubric.md).
  - Then assess draft 13's PDF as it stands.
  - Skill: paper-blind-review-panel.
- **Test feasibility against the hard constraints (section 2).** Most important:
  - every registered sentence must print (main text or Supp. S8, deviation C55 pending);
  - results stay sealed until the registrations are done;
  - the body ends on page 12. The full-layout mocks already make draft 13 tight (section 5);
  - the deadline.
- **Grill.** An adversarial Q&A of the chosen plan, Fable-centred, with a written list of the questions that remain open.
- **Then a day-by-day plan to 10-06**, with the author's approval units: C55, the correction deviation, the E3 withdrawal note, the EasyChair title and abstract, the mirror, and the upload.

## 2. Hard constraints
- **Deadlines.**
  - Paper: 5 Oct 23:59 AoE = 2026-10-06 20:59 JST. Target upload: 2026-10-06 12:00 JST.
  - Training cut-offs: PREREG_v4 **2026-10-01 12:00 JST** (PREREG_v4:118); PREREG_v5/v6 2026-10-02 12:00 JST.
- **Format.** LNCS, 12 pages of body plus references. The supplement is a separate PDF behind the anonymous mirror.
- **Abstract.** About 230 words, never more than 250.
  - The title is T2, tentative: "Does a Class Weight Pay? A Matched-Twin Audit of Start Rule and Step Budget in Boosted One-vs-Rest Top-K Ranking".
  - EasyChair still holds the old title and a 269-word abstract. The author must update both.
- **Registration rules.**
  - A registered sentence changes only through a dated deviation.
  - Nothing is hidden: enumerations may move verbatim to Supp. S8 (C55 policy, approved).
  - No fabrication, no overclaim, and the start is never phrased causally.
- **Process rules.**
  - Confirm before every git push, deletion or write under prereg/.
  - Branch ecir27 is private (remote `dev`) and is never pushed to the public remote before 12/7.
  - No country or time-zone names in shipped text; no "odds-shift" phrase in the paper.
  - Every request to the author goes in a "▶ お願い" block with place, full code, success sign and reply.
  - Every choice carries a marked recommendation.
- **SEALED until the registrations are done.** Do not open any Santander, bookmarks or Instacart result of PREREG_v4-v6:
  - C:/dev/capsel_run_2026-09-24/fx_results;
  - fx_logs/*.json;
  - Drive transfer/eb_results/factorial/*.json;
  - any msc-thesis/experiments/*factorial* output.

  Queue progress lines (queue_*.out) may be read.

## 3. The paper today
- **Draft 13.**
  - Branch d13 at 627d2d7, pushed to `dev` on 2026-09-26; worktree C:/dev/oss-d13.
  - Mock PDFs: C:/dev/capsel_run_2026-09-24/d13_2026-09-25/ (main_v6same.pdf, main_v6diff.pdf, supp_*.pdf); Drive ecir27_pdf/draft13_2026-09-25/.
- **Bilingual scored reading guide (artifact).** https://claude.ai/artifact/AN2weYF4AArx1TxGz96JDy, version 5. It has:
  - 47 units and 211 sentences, English and Japanese, with ECIR-criterion scores;
  - the registrations, runs and panels;
  - the 09-26 findings.

  Builder: capsel_run_2026-09-24/briefing_2026-09-26/build_briefing.py, which reads overview.json, figures.json and units_*.json.
- **Blind review so far** (hypothetical fills, calibrated form).
  - Independent reviews: overall -1, clarity 2.
  - Paragraph rewrites win paired tests (clarity 2 -> 3).
  - The shared content weakness is that the start is confounded with the weight on 6 of 7 settings.
  - The E3 fix is withdrawn (section 4); only Instacart gets a same-start twin (N0).
- **Known fixes for draft 14.**
  - About 8 blank lines on p. 2.
  - b_j is unused.
  - The 83% is computed, not observed.
  - State the direction of the §6 reversals.
  - §8 should say what C45-C56 changed.
  - Discuss the Instacart repeat-purchase baseline.
  - S8:372 wrongly calls PREREG_v2-registered metrics "not registered".
  - Table 2 and §8 cite C55, which is still unfiled.

## 4. Registrations and decisions (state after 2026-09-26)
- **Registered.** PREREG_v1-v6 and deviations C1-C54, plus **C56 (2bff950, pushed to dev)**. C56 records:
  - the interruptions on both workstations and the restarts;
  - the EB order: v6 (b) Instacart N0, then v6 (a) benchmarks with sqrt weight, then v5 Instacart W;
  - the cancellation of v5 W and its withdrawal.
- **Pending.**
  - **C55** (draft: capsel_run_2026-09-24/C55_draft.md). Print locations: enumerations go to Supp. S8; the body keeps the matrix or table, the verdict and the interpretive sentences. Its wording depends on the final plan. If Table 3 becomes the numeric V1, C55 (1) and C54 (4) change (section 7).
  - **A correction deviation** for the misstatements listed in docs/audits/2026-09-26_inventory/RECONCILED.md section B, as refuted in refutation_claude.md:
    - C37's "reported" N0 draws were never scored;
    - the XGBoost "N0" is the twin;
    - the MULAN XGBoost w=r cells start at the weighted prior (MAIN:116, S8:216, C31's 13/33);
    - PREREG_v2's "no W0 value had been computed" is inexact (three earlier weighted-prior starts, including a CatBoost Balanced pair on msc-thesis branch origin/cikm-v4-extended-baselines);
    - PREREG_v6 0(iv) omits N0 at c=1, 5 and uncapped, and the test-split W0 leads;
    - the EB draw-0 pair (S19) array check: the unweighted arm is identical to AW's, the weighted arm differs; not scored.
  - **A dated note that PREREG_v7 (E3) was drafted and withdrawn** before any result was opened.
- **Run decisions.**

  | Run | Decision |
  |---|---|
  | v4 Santander XGBoost | KEEP |
  | v5 bookmarks | KEEP |
  | v5 Instacart W | KEEP, after the cancellation was withdrawn |
  | v6 (a) sqrt(r) | as registered |
  | v6 (b) Instacart N0 | KEEP, first |
  | v7 E3 | CANCELLED, never registered |

- **Lesson.** Before cancelling a registered run, trace every registered sentence condition that consumes its category. Instacart W is the default-start half of C46 (4)'s start-sentence condition via C51 (2).

## 5. Runs (at 2026-09-26 09:30 JST) and how to watch them
| Machine | Job | State | ETA |
|---|---|---|---|
| AW (workstation B) | v4 Santander LightGBM draws | Restarted 08:24 at 78/90; the remaining 12 take ~18 min each | ~12:00 JST 09-26 |
| AW | v4 Santander XGBoost | Starts automatically after LightGBM, same queue (fx_queue_aw.sh) | 09-27 or 09-28 |
| AW | v5 bookmarks | 6 processes, restarted 08:24; about 7 configurations left each at ~2.3 h | ~09-27 early |
| AW | v6 Santander sqrt(r) | fx_queue_aw_v6.sh loop, waits for "AW queue end" | after v4 |
| EB (workstation A) | v4 Instacart | Analysis done 08:31 JST; "EB queue end" | done |
| EB | v6 (b) Instacart N0 | fx_resume_eb_2026-09-26.sh, started 08:31 JST | ~18:30 JST 09-26 |
| EB | v6 (a) MULAN sqrt(r) | fx_resume3_eb, waits for "EB v6 (b) done" | ~2 h later |
| EB | v5 Instacart W | fx_resume4_eb, waits for "EB v6 queue end"; **お願い 9 was pending: confirm it started** | ~09-27 morning |

- **AW restart.** The processes ended at about 07:40 JST 09-26, most likely because the terminal that started them was closed. They were restarted detached: Start-Process -WindowStyle Hidden with capsel_run_2026-09-24/resume_aw_2026-09-26.sh.
- **AW hardware.** Dell reported the repair complete, so if AW stops again, suspect other causes first.
- **EB stall.** The queue scripts ran from the Drive (G:) and bash failed to read the next line ("No such device"). **Always run EB scripts from a local copy, detached.**
- **Watcher.** `bash /c/dev/capsel_run_2026-09-24/watch_queues.sh`, run in the background. It exits on any queue milestone and must be re-armed after each event.
- The copies of every script C56 cites, with matching SHA-256, are in docs/audits/2026-09-26_execution/.

## 6. Inventory of all past experiments (docs/audits/2026-09-26_inventory/)
- **Method.** Two Claude passes (A, B), a Codex bundle audit, a Codex disk exploration, and mechanical listings of both workstations. Then an extended sweep: all of C:/dev, the local user folders, the Claude scratchpads, G:/マイドライブ/06_研究, and every Git repository's history. Then a reconciler (RECONCILED.md) and an independent Claude refuter (refutation_claude.md). Codex was unavailable on 09-26: its server returned 401 with a valid ChatGPT login, and the author accepted Claude-only.
- **Coverage.** 0 unexplained items: AW 396 folders, EB 192 folders, 1,108 distinct run_meta.
- **Scored but unused, no training needed.**
  - Two registered PREREG_v2 secondaries never printed: the raw twin beats the calibrated W in all 30 draw x protocol cells; the calibration interaction is +0.015 to +0.034.
  - Calibrated W0 is cap-invariant (0.8236-0.8244) while W is not (0.654-0.824).
  - T = 300/600 closes the MAP@7 gap but not the rare-recall gap (0.040/0.027, against a margin of 0.02).
  - MULAN XGBoost at w = r has no saturated cell.
- **Trained but unscored.** Score nothing, except possibly the Santander uncapped N0. It is not predictable: the twin drops 0.0097 uncapped while flat from c = 2 to c = 5. If used, register it first.

## 7. Table 3 ("図表 5") (docs/audits/2026-09-26_table3/)
- **The author's concern.** The word-coded verdict matrix is not an interesting paper display; the main result should look like accepted ECIR papers (a numeric main table with bold and significance marks, 13 of 19 surveyed papers).
- **Prototype V1.** Numeric main table: N, W and W0 means at B*, bold best, registered categories as ▼▽▲≈◇ marks, kept columns.
- **Blind paired readers.** 1-1: opus preferred V1, sonnet preferred d13. Both gave overall -1 either way.
- **Adversarial verdict.** ADOPT V1 AFTER FIXES, else KEEP d13. The marks are exact (449 of 449). Fixes:
  - trim at least 3 lines;
  - add a per-cell (k);
  - handle R5's signs;
  - make bold agree with the categories, or drop it;
  - drop the sd;
  - fix the N0 row;
  - reword C55 (1) and C54 (4);
  - make the generator read delta_map/delta_rare.
- **Page-fit gap.** On mocks that combine a long outcome with the full v5/v6 layout, d13 itself has only 2.2 free lines or spills to p. 13. **Measure draft 14 on full-layout mocks** (the adversarial report builds w0_leads_full and incomplete_full).

## 8. Where things are
- **Repository (dev, branch ecir27).**
  - prereg/: PREREG_v1-v6, deviations.md with C1-C54 and C56.
  - docs/audits/2026-09-26_*: inventory, table3, c57_withdrawn, execution, briefing (FABLE_BRIEF.md).
- **Draft branches pushed to dev on 2026-09-26:** d13, rewrites, displays, combined, trackw, trackw-*, c49code, c54code, v5code, v6code, v7code (E3 code, unused), factorial, fx-analysis, fx-mulan, ecir27-audit, ecir27-bcand.
- **Working folder (not in git):** C:/dev/capsel_run_2026-09-24/. It holds the panels, mocks, the briefing, the queues, and the sealed fx_results/fx_logs.
- **Drive:** ecir27_pdf/draft13_2026-09-25/ (PDFs and FABLE_BRIEF.md) and transfer/aw_to_eb/factorial/ (EB scripts).
- **Memory index:** the Claude memory file ecir27-handoff-2026-09-26 points here.
