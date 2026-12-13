# Handoff 2026-10-03 (evening): ECIR 2027 Submission 75 — revision ZERO submitted as Z12

Written for the next Claude Code session (plan mode, Fable 5.1 High). Read this first, then the memory file
`ecir27-zero-base-2026-10-03.md` and the session log `C:/dev/odds-shift-reviews/2026-10-03_zero/LOG.md` (times from the clock;
the 12:0x–16:00 entries were corrected at 16:15).

## 1. State at hand-off (verified 2026-10-03 20:45 JST)

| What | Where | Value |
|---|---|---|
| Submitted text | EasyChair Submission 75, paper version 4 (uploaded 2026-10-03 11:33 EasyChair time = 20:33 JST) | = Z12: main.pdf SHA-256 `b8d7f94c…` (16 pages: body 12 + references), abstract 207 words = `publications/ecir/submission/abstract.txt` word for word, title and six keywords unchanged |
| Git | branch `zero-base` = `release-b6` = **aa90af1** (worktree `C:/dev/oss-zero`; `C:/dev/oss-release-b6`), both pushed to `dev` | tags `release-z11-2026-10-03` (b7c8325), `release-z12-2026-10-03` (aa90af1), pushed |
| Supplement | `publications/ecir/supplement.pdf` | `ca67ba06…` (59 pages; Table S-P through P110) |
| Anonymous mirror | `C:/dev/mirror_v15_export` (commit 6c195cb), force-pushed to `wtslip-anon-src` main; 4open `wtslip-anon-src-B771` refreshed by the author and checked through the API 20:24 JST | main `b8d7f94c`, supplement `ca67ba06`, deviations.md with C128, 651 manifest lines |
| Registration | `prereg/deviations.md` rows C125 (revision ZERO), C126 (opening of PREREG_v16), C127 (zero-length record of the line-level passes), C128 (zero-length record of the display/citation pass); Table S-P rows P107–P110 | append-only; the next row is C129 / P111 (`analysis/apply_deviation.py <worktree> <draft> 129 128 111 110`) |
| Deadline | ECIR 2027 full papers | **2026-10-06 20:59 JST** (EasyChair shows UTC: 11:59) |

The withdrawal page was only displayed by the author; the submission is live ("Last update Oct 03, 11:31").

Workstation A (EB) may release its worktree `fx-run-eb-v16` and outputs: the PREREG_v16 results are committed and hash-verified
(C126).

## 2. What was done today (chronological; details in LOG.md)

1. Z5 (revision ZERO text) confirmed, C125 filed, mirror v13 as the floor.
2. Line-by-line passes with the ruler v2 (sentence ledger, 6 reads per version, paired judges) and read-only verification audits before
   adoption: Z6C (positioning), Z7b (Introduction), Z8b (Section 3), Z9b (rest of the paper). Pass rate flat at 0.64–0.70; the official
   form −1 / clarity 2 / Findings yes in every read of every version. Sentence edits were declared closed after Z9b.
3. a1 = PREREG_v16 (5×2 re-partitioned replicates on the four benchmarks) run on two workstations, opened by C126, displayed per the
   plan's section 7: one sentence in 3.2, one in Limitations, Supp. Table S-RS. 11 of 12 keep verdicts stood; the one change is bibtex W0
   vs twin (weight ahead → unresolved → the rule reads the twin).
4. Final no-harm panel of Z10 (6 reads): −1 ×6, clarity 2 ×6, Findings 6/6, no new misreading. Z11: lock 6 reworded ("This default kept
   the twin on …", paired 5/6 clearer, no fact changed). C127 filed.
5. Author's checks before the pushes: figures were too small (they are drawn for the full text width; .70/.60 made 4.9/4.2-pt fonts) →
   Z12 prints both at full width, Table 1 re-set (symbol first), paid by llncs float spacing (`\textfloatsep` 14pt, `\floatsep` 8pt,
   caption skips 5/6pt in `main.tex`'s preamble) and word trims. Citation audit (CITE_AUDIT.md): Caplin 2022 was misattributed and the
   Related Work sentence corrected; other fixes listed in C128. Mirror audit (MIRROR_V14_AUDIT.md): 0 blocker; the exporter now gives
   the remaining local clock times in UTC only, PREREG_v16's workstations by letter, a correct halves command and REPRODUCE pointers;
   a Japanese quotation in `scripts/make_verdict_ladder_table.py` translated. C128 filed. Mirror v15, pushes, 4open, EasyChair.

## 3. Rules that bind the next session (unchanged)

- Numbers and verdicts never change; numbers only through the generated macros (`publications/shared/figures/*.tex`).
- Registered wording is reworded only with the S8 verbatim print and a deviation row (append-only, author approval first). Eight locks
  verbatim: `C:/dev/odds-shift-reviews/2026-10-03_zero/analysis/locks_zero.txt`; lock 6 by content (check_zero 1b). Registered
  consequences stay in the body. PREREG_v4 §6 bans "fails". The four OpenTimestamps files are never touched.
- The abstract is frozen as C125 (2) quotes it; title and keywords fixed (EasyChair). Causal start wording banned; Instacart W0 unregistered.
- 12 pages + references; page 12 is full (`page_report.py`: 663.4, "full" = 663.0). Every added line must be paid.
- `scripts/export_public_release.py` as its own step before each commit (the manifest; never in the same step as an edit). No amend, no
  skipped hooks. Ask first: push, deletion, prereg writes, mirror force-push, new experiments; the author does 4open and EasyChair.
- Replies in Japanese; お願い blocks in full form (実行場所 / コード / 成功の目印 / 返答); every choice carries a marked recommendation; the
  clock from PowerShell `Get-Date`; PDFs for the author as Drive links (`G:/マイドライブ/06_研究/00_msc_Thesis/ecir27_Z5_2026-10-03/`) plus local paths.
- The mirror exporter refuses uncommitted changes in shipped files: commit first, then export.

## 4. The release chain (≈ 1 h after a text freeze; run twice if a numeric gate flakes)

```
# text: edit C:/dev/odds-shift-reviews/2026-10-03_zero/body_zero.tex, splice with analysis/splice.py (main.tex preamble is kept)
bash C:/dev/odds-shift-reviews/2026-10-03_zero/analysis/build_measure.sh            # pages; body must end on page 12
PYTHONIOENCODING=utf-8 python C:/dev/odds-shift-reviews/2026-10-03_zero/analysis/check_zero.py C:/dev/oss-zero   # locks, content, macros
cd C:/dev/oss-zero/publications/ecir && PATH=<MiKTeX bin dir>:$PATH \
  PYTHON=C:/dev/odds-shift-slippage/.venv/Scripts/python.exe SOURCE_DATE_EPOCH=1790633926 bash make_ecir.sh    # "all checks passed"
python -m pytest -q -p no:cacheprovider tests/test_factorial_display.py tests/test_keep_facts_macros.py tests/test_resplit.py tests/test_anonymous_mirror.py
python -m pytest -q -p no:cacheprovider                                             # full suite, ≈ 13 min (392 passed at aa90af1)
python scripts/export_public_release.py && git add ... && git commit                 # approval first
python scripts/export_anonymous_mirror.py --out C:/dev/mirror_v16_export --anon-url https://anonymous.4open.science/r/wtslip-anon-src-B771 --with-pdfs
python scripts/export_anonymous_mirror.py --verify C:/dev/mirror_v16_export
bash <records>/mirror_v16/fresh_final.sh   # copy mirror_v15/fresh_final.sh and change the version; README commands, sha256sum, pytest ≈ 15 min
git -C C:/dev/mirror_v16_export push --force <the anonymous mirror's remote URL, in the memory file> HEAD:main   # approval first
# author: 4open "Update"; then curl -s https://anonymous.4open.science/api/repo/wtslip-anon-src-B771/file/publications/ecir/main.pdf | sha256sum
# author: EasyChair Update file (+ Update information if the abstract changed)
```

Test pins follow the text ("locations moved, not loosened"): the `update_tests_z*.py` scripts in the records folder show the pattern.
Write scripts with the Write tool, never through Bash heredocs (backslashes and `\n` are mangled).

## 5. The author's directive for the next session, with assessments

The author (2026-10-03 20:5x): search for new prior work up to today and for additions to originality / novelty / significance;
handle mandatory fixes reliably; re-check the web and Git so that reviewers see a well-run, reproducible, clear paper; aim at least
for the Findings track; run an independent multi-agent review again.

1. **GPT's "mandatory fix" ("one utility fixed in advance").** Assessed: the rule sentence in Section 3 is the registered wording of
   C46 (5) (2026-09-25, before any factorial result), printed through `\nFxRecipeRule`; it must not be reworded (registered text). The
   paper already states the fact GPT asks for, right after it: "No verdict depends on which utility counts as the one fixed in advance:
   both weighted-prior keeps win on both utilities. The plan did not say which; that either may serve was settled after the four smaller
   benchmarks' results and before any other result of the audit was opened" (C49's timing). The abstract and the Introduction use the
   softer form ("on one utility (MAP@7 or rare-tercile recall@7) and within the margin or ahead on the other"). Recommendation: no change;
   if the author insists, the only admissible route is a deviation row plus the S8 verbatim print, and the gain is nil.
2. **Prior work.** Today's method: a read-only opus agent with WebSearch/WebFetch verifies each entry against its source
   (`analysis/CITE_AUDIT.md`); three entries were added (Menon 2013, Cui 2019, LightGBM docs) after a paired positioning test (Z6C).
   Leftovers judged optional: no textbook behind "textbook inverse"; NDCG uncited; the MULAN datasets' original papers uncited. Bib
   orphans that may be worth a look as recent work: `Wang2026BeyondLA`, `Thies2026LabelRankingCalib`, `Ullah2025XMLCCalib`,
   `Abdelrahman2025SmartCal` (in `tex/bibliography/references.bib`, never cited). Related Work sits on pages 11–12 with page 12 full:
   each added sentence needs a pay; measure before proposing.
3. **Significance / Findings.** Every panel since B5 (10-01) is −1 with Findings yes; the shared reject reasons are content (overlapping
   draws, untuned Instacart twin, extensions filed after the results) and density. PREREG_v16's replicates answer the first reason but
   print, by the plan's section 7, only one sentence in 3.2, one in Limitations and Table S-RS; printing them more prominently (e.g. in
   the Introduction or Conclusion) is a deviation from the plan's display rule and needs a C129 (zero-length, "display beyond section 7")
   with the author's approval. Recommendation: measure a variant with one Introduction clause first (paired judges), then decide.
4. **Reproducibility and clarity for reviewers.** The mirror's reviewer's path reproduces every display byte for byte (MIRROR_V14_AUDIT.md,
   "What checked clean"). Minor leftovers: the README says 9 tests skip in a download, 11 do (`TESTS_NOTE` in the exporter; the two
   extra skips are not from `GIT_TESTS`: find them with `pytest -rs` in a fresh copy); REPRODUCE.md:141–142 writes `--out-dir results`
   where the canonical folder is meant; "the author" (singular) appears 86 times in shipped records (weak hint, left).
   Residual anonymity risks accepted by the author (19:4x): `odds_shift` identifiers in the library API, tests and hash-pinned result keys;
   98 files byte-identical to the public repository and REDACTIONS.txt's committed hashes.
5. **Independent review.** Instrument: `analysis/prepare_candidate_reads.py <CODE> <pdf>` writes six briefs under
   `reads/full/<CODE>/`; the Workflow script pattern is `workflows/scripts/z10-noharm-panel-*.js` (3 roles × 2 runs; ir/seniorpc opus,
   ml sonnet); tally with `analysis/z10_result.py` (adapt CODES) and `analysis/sentence_map.py <CODE> 4`. Paired tests: the
   `z11-lock6-paired-*.js` script (passages inline, 3 roles × 2 orders, `meaning_changed` as the verification). Use the calibrated
   rubric (memory `assessment-calibration-not-severe`); the official-form series is a no-harm instrument only.

## 6. Where things are

- Records: `C:/dev/odds-shift-reviews/2026-10-03_zero/` — LOG.md, body_zero.tex (= Z12), body_z*_final.tex (every adopted version),
  C125–C128 drafts, analysis/ (scripts, audits: CITE_AUDIT.md, MIRROR_V14_AUDIT.md, VERIFY_Z7/8/9.md, Z10_RESULT.md, sentence maps, DIFF_*.md),
  reads/, briefs/, texts/, mirror_v13/v14/v15 logs, Z*_main.pdf copies.
- Drive: `G:/マイドライブ/06_研究/00_msc_Thesis/ecir27_Z5_2026-10-03/` (Z5…Z12 PDFs); EB prompt under `transfer/aw_to_eb/`.
- Memory: the project's Claude memory folder (`c--dev-odds-shift-slippage`), file `ecir27-zero-base-2026-10-03.md` (+ MEMORY.md index).
- Older handoffs: `C:/dev/odds-shift-reviews/SESSION_HANDOFF_2026-10-03_B9.0.md` and the docs/handoff_* files before it.
