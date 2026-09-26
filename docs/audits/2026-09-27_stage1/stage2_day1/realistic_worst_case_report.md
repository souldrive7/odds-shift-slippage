# H-prime: page fit under the realistic worst cases (HYPOTHETICAL mocks, 2026-09-26 night)

Worktree `C:/dev/oss-stage2` (branch `stage2`, HEAD 3521b7f), nothing edited, no git write; `git status --short` empty and `ls publications/shared/figures | grep -ci factorial` = 0 after every build. Every factorial value below is synthetic: the four new cases are added to this worktree's `scripts/make_factorial_display.py` `MOCK_CASES` at run time by `hprime_mocks/rwc/make_mocks_rwc.py` and rendered through its `--mock` path (`--abstract-tex` = the current main.tex, design D, numeric Table 2, `\HVariantNumber` = 1). No sealed path was opened. Builds: `hprime_mocks/build_case.sh rwc/<case>` (the pass-2 script and copy list, unchanged); logs `rwc/log_<case>.txt`, PDFs `rwc/build_<case>/main.pdf`, section counts `rwc/sections_<case>.txt`, Table 2 height `rwc/measure_table2.py`. The fill-line count comes from a second build of each mock with every registered sentence macro emptied (`rwc/make_nofills.py`: 25 `\nFx...` sentence macros set to `{}`; numeric macros and the three caption keys kept), `rwc/<case>_nofills`.

## 1. The four mocks

| mock | definition (on top of pass 2's w0_leads_full unless said) |
|---|---|
| M1 `v6_santander_incomplete_w0leads` | PREREG_v6 (a): Santander LightGBM's milder-weight file in 3 draws (`"draws": 3`); everything else as w0_leads_full |
| M2 `v6_santander_incomplete_2draws` | the same file in 2 draws (incomplete) |
| M3 `long_verdicts` | every setting complete (7 factorial settings, Instacart W and W0, five milder-weight settings, W0 vs N0); categories chosen so that no C46 (1) group name merges: W at B* H on Santander LightGBM, corel5k, corel16k and not on Santander XGBoost, bibtex, enron, bookmarks; W kept (R2 at B*) on Santander XGBoost, enron, bookmarks; W0 at B* R2 on Santander LightGBM, corel5k, enron and Instacart (the start sentence's second sentence prints; the N0 clause prints); W0 R2 at B60 but not at B* on bibtex and bookmarks (the abstract's override prints); W0 rare-only H on bibtex, corel16k and MAP-only H on Santander XGBoost, bookmarks (both utilities sentences print); the rare parts differ from MAP@7 in every part (C47 (2)'s "except that" form; supplement only); the milder weight keeps differently (Wh on corel5k, corel16k; W0h on Santander LightGBM, bibtex: 6 (d)'s long form); W0 vs N0 R5 mixed |
| M4 `long_verdicts_mild3` | M3 with Santander LightGBM's milder-weight file in 3 draws |

What the reduced milder-weight file changes in print. Table 2's sqrt column prints the kept marks only (`keep_pair`: W/W0, N, ?), so M1 and M4 carry no "(3)" in the body; the "(3)" appears as `R1$_{3}$` subscripts in the supplement's milder-weight category table, and the "(n = 3)" note prints in a sentence only where Santander LightGBM is named (M4's MildKeepVerdict / ConclMild: "keeps the weight on Santander LightGBM (n = 3) and bibtex"; M1's clause is "keeps the twin in every setting", no note). M2 prints "incomplete" and `?/?` in the supplement's table and "and it is undecided on Santander LightGBM" in both clauses of the milder-weight sentence. PREREG_v6 6 (d)'s sentence falls back to the Conclusion (ConclMild) in all six mocks, the two of pass 2 included (83 free words + the registered block exceed 250 with it).

## 2. Measurements (12 pt baselines; the text block holds 45.6-45.9 of them; body end from `\label{end:body}`)

| | w0_leads_full (pass 2) | incomplete_full (pass 2) | M1 | M2 | M3 | M4 |
|---|---|---|---|---|---|---|
| pages (with references) | 16 | 17 | 16 | 17 | 17 | 17 |
| body end (page, text line) | p12, line 42 | p13, line 24 | p12, line 42 | p13, line 2 | p13, line 18 | p13, line 18 |
| free on page 12 / over | 3.4 free | ~24 over | 3.4 free | ~2.0 over (page 12 full, 47 lines) | ~15.8 over (page 12 full) | ~15.8 over |
| abstract words (D3, limit 250) | 248 OK (269 with 6 (d)) | 315 FAIL | 248 OK (269) | 248 OK (285) | 288 FAIL (325) | 288 FAIL (327) |
| gates D1 / D2 / D3 / D4 | 0/0/0/0 | 0/0/1/0 | 0/0/0/0 | 0/0/0/0 | 0/0/1/0 | 0/0/1/0 |
| Table 2 FXLAYOUT | size 8, sep 4 (339.8 of 347.1 pt) | size 8, sep 2 (335.9) | size 8, sep 4 | size 8, sep 4 | size 8, sep 3 (334.2) | size 8, sep 3 |
| Table 2 float height (caption top to tabular bottom, p9) | 253.7 pt = 21.1 | 21.1 | 21.1 | 21.1 | 21.1 | 21.1 |
| overfull hboxes / undefined refs | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| floats | Fig.1 p2, Fig.2 p6, T1 p7, T2 p9 | same | same | same | same | same |
| section starts | 6 p7, 7 p10, 8 p10, 9 p11, 10 p12 | 6 p8, 8 p11 | as w0_leads | 6 p7, 7 p10, 8 p10, 9 p11, 10 p12 | 6 p8, 7 p10, 8 p11, 9 p11, 10 p12 | as M3 |
| 10 pt text lines: S1 / S6 / S10 / total | 54 / 72 / 24 / 411 | 55 / 79 / 31 / 426 | 54 / 72 / 24 / 411 | 54 / 74 / 26 / 415 | 55 / 79 / 27 / 422 | 55 / 79 / 27 / 422 |
| abstract 9 pt lines (front matter) | 25 | 29 | 25 | 25 | 28 | 28 |

M1 is line-identical to w0_leads_full: its only change is inside the supplement's table. M4 is line-identical to M3: the two "(n = 3)" notes did not add a line.

## 3. Registered fills versus free text

The no-fills build is the same document for all four mocks: the free text alone ends on **page 12, text line 7 (38.7 free lines)**, abstract 11 lines of 9 pt (83 words), S1 47, S6 61, S10 12, 381 text lines in total (D2 then reports 5 findings for the emptied macros, expected; 0 overfull).

| | M1 (= w0_leads_full) | M2 | M3 / M4 |
|---|---|---|---|
| fill lines in the body, 10 pt (S1 + S6 + S10) | +30 (7 + 11 + 12) | +34 (7 + 13 + 14) | +41 (8 + 18 + 15) |
| fill lines in the abstract, 9 pt | +14 | +14 | +17 |
| total displacement of the body end against the no-fills build | 35.6 lines | 41.0 lines | 54.8 lines |
| of which beyond the counted text lines (abstract's page-1 shift + page-break slack around the float pages) | 5.6 | 7.0 | 13.8 |

So the free text is fixed at 381 lines in every outcome; every line that differs between the mocks is a registered fill. Against w0_leads_full, M2 adds 4 body lines (the "undecided" clauses in Section 6 and the Conclusion) and lands 2 lines over; M3 adds 11 body lines and 3 abstract lines and lands 15.8 lines over, the remainder (about 5 lines) being page-break slack: Section 6 moves from page 7 to page 8 and Section 8 from page 10 to page 11. The three sentences that carry the M3 growth are KeepVerdict (68 words against 52; it prints three times: abstract, Section 6, Conclusion), InterpStart with the N0 clause (twice: Section 1 and Conclusion) and InterpUtility (two sentences, 4 lines, Section 6 only; empty in w0_leads_full).

## 4. Judgement

Under the queue state described (all PREREG_v4 settings, bookmarks, Instacart W and N0 complete; only the Santander LightGBM milder-weight arms possibly short), H-prime closes: M1 is the pass-2 fit (page 12, 3.4 free lines) and M2, the 2-draw case, is about 2 lines over, which any one of the pass-2 levers (a), (b) or (d) covers (Theorem 1 part (c) to Supp. S9 about 4 lines; the Conclusion's first two free sentences to one line about 2; Section 7's remedies paragraph to one sentence about 2). The long-verdict outcome M3/M4 does not close as the text stands: it is about 16 lines over page 12 and, independently, fails D3 by 38 words (288), so under that outcome the abstract's 83 free words must lose at least 38 before anything else, which also gives back about 2 body lines on page 1 (two to three 9 pt lines). The pass-2 lever list (a)-(f) is measured at about 13-14 lines; with the forced abstract cut it reaches about 15-16 against the 15.8 needed, i.e. M3 closes only at the margin (a line either way), and only if every lever is applied; the safer reserve for that outcome is the lever the pass-2 report left to the author, printing the keep-weight verdict twice instead of three times (the Conclusion's `\FxKeepVerdict{}` after the abstract and Section 6 already print it), which is worth about 5 lines under M3 and 4 under M1. M4 costs nothing over M3.

## 5. Notes

- The Bash tool's heredoc collapses a doubled backslash, so the first `make_nofills.py` emptied 0 macros (its first four builds reproduced the full mocks and their logs were overwritten by the corrected run, 19:43-19:44); the corrected script builds the backslash with `chr(92)`. `make_mocks_rwc.py` has no backslashes and was unaffected.
- The Table 2 height measurer first looked for the tabular above the caption; llncs prints the caption above the tabular (fixed; the old 10.8-baseline figure was the caption alone).
- The mild-file draw count never reaches the body's Table 2 (marks only); if the author expects a "(3)" there, it needs a generator change, not a text one.
- RareShort, the Thesis sentences, MildLeads and IcNzero do not print in main.tex (supplement only), so C47 (2)'s "except that" form and the N0 category cost the body nothing beyond the N0 clause inside InterpStart.
