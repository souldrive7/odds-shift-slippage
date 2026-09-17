# Handoff — 2026-09-17 session close (ECIR 2027 drafts C4-C8)

**Start here next session.** Branch `ecir27` was fast-forwarded to the C8 line and, with the author's approval, pushed
to `dev` together with this handoff (never to `origin` before 2026-12-07); check the CI run on `dev` first. EasyChair has **not** been updated by the assistant: the author
pastes the C8 title, abstract and keywords (`publications/ecir/submission/{title,abstract,keywords}.txt`, generated
at 188f728) before 2026-09-21 23:59 GMT.

| | |
|---|---|
| Paper version | C8, commit 188f728 (text), title "When Weighted Odds Fail: Diagnosing Class-Weight Slippage in One-vs-Rest Top-K Ranking" |
| Build | `make_ecir.sh` passes: body ends on page 12, v0.4.1 macros unchanged, abstract 263 words, longest run shared with the arXiv abstract 4 tokens, no overfull boxes |
| Checks at close | `check_release_safety`, `check_result_provenance`, `build_primary_arrays --check`, `export_anonymous_mirror` (scratchpad) pass; no CRLF files |
| PDFs | Drive `ecir27_pdf/ecir27_{full,supplement}_2026-09-17_188f728_c8.pdf`; ranking `ecir27_pdf/ranking_2026-09-17_with_c8/` |
| Records | `docs/audits/version_ranking_2026-09-17/review_points.md` sections 1-10 (all blind rounds) |

## 1. What changed from the reconstruction plan (C'' / U1) to C8

- Thesis: the textbook inverse of a per-label weight assumes the promised log-odds shift; trained boosters break it in
  both directions (uncapped: lose more than promised, also at w=sqrt(r) with few saturated cells; capped Santander:
  less, and subtracting ln w_j provably pushes labels far apart in ln w_j into prevalence order, Theorem 1(c)).
- Measurement: Definition 1, signed slippage against the twin what-if; the what-if inherits the twin's cross-label
  miscalibration.
- Limits: Proposition 2(ii) (no per-label monotone map orders saturated ties row by row), Proposition 3 (dead-label
  takeover under the identity fallback only), T4 as registered (half the lead only where half the shift was realized).
- Decision: an evaluation contract (same cap and calibration protocol, fitted separately per arm); calibrating only
  the weighted arm credited the weight; at validation-selected caps with a twin the twin led (+0.015 Santander
  LightGBM, +0.036 Instacart, single runs); Recipe (2) recommends the twin (T6).
- Questions table dropped; ladder is Table 1, diagnosis Table 2 (tier 2, within-label AUC, contradicted at sqrt(r)).
- New re-aggregation macros (deviation C31, all from existing JSON, no training): signed decomposition for all pairs and
  capped settings, Theorem 1 reach, AUC association, sqrt(r) decomposition, MULAN sqrt(r) counts, MULAN uncapped
  booster positive-slippage count (13 of 33).

## 2. Blind evaluation history (simulated reviews; differences of 0.25-0.5 are noise)

Round 1 (ten versions) f1e97e3 3.06 first; rounds 2-6 each put the newest draft first or near first; full reads never
left 2.5-3.0. Round 7 (C8 added to the round-1 set): C8 3.06 first, f1e97e3 and 4ee1b21 2.94, 09-15 build 2.75.

## 3. Attacks that wording cannot fix

1. Headline collapse is an uncapped stress case (w up to 8.2M, 60 trees), which library documentation warns about.
2. Capped comparisons are single runs on the test split; counts chosen after the results; the test-split gaps were
   known before the T6 rule was registered.
3. Novelty: the identity is trivial; same-protocol comparison reads as ordinary practice; no joint rankers.
4. Instacart learners score below the repeat-purchase baseline (0.303).
5. Density of the text and abstract.

## 4. Residual risks to track

- The Santander w=sqrt(r) arrays were trained on AW on 2026-09-08 during its hardware instability; no second identical
  run is recorded. Re-training is new training (not allowed without the author's approval; cutoff 2026-09-24).
- The last scope edits (188f728) were checked against macros and the T6 registration by the assistant, not by a
  separate fact-check agent.
- `publications/ecir/submission/SHA256SUMS.txt` now matches the C8 build (commit 8de813c; two builds gave identical
  bytes because the PDF date is pinned to the last source commit, 188f728). Any later source commit changes the
  PDF bytes; rebuild and commit the sums alone before the 10-03 upload.

## 5. Open items for the author

- Q1 Paste the C8 title/abstract/keywords into EasyChair (deadline 2026-09-21 23:59 GMT).
- Q2 Done: `ecir27` pushed to `dev` on 2026-09-17; confirm CI with `gh run list -R souldrive7/odds-shift-slippage-dev --branch ecir27 --limit 1`.
- Q3 Optional before 2026-09-26 freeze: move tier 2 of Table 2 to the supplement (area-chair suggestion, not applied);
  shorten the abstract (263 words).
- Q4 Done: the local draft branches `ecir27-c3-draft` and `ecir27-c4-merge` were merged into `ecir27` and deleted (never pushed);
  the scratch worktree of the 09-13 rebuild was removed. Tags `ecir27-c3-draft-base-2026-09-17` and
  `ecir27-pre-reconstruction-2026-09-17` stay local.

## 6. Consistency sweep at close (2026-09-17)

Fixed: REPRODUCE.md table numbers (the ladder is Table 1 again), publications/README.md figure list (ECIR Fig. 2 is
`make_fig_regime_twin.py`), deviation C31 named drafts instead of deleted branches, docs/ecir_plan.md entry for the
drafts and the EasyChair text, stale submission checksums. Checked and consistent: title across main.tex,
derive_supplement.py, submission/title.txt and the mirror exporter anchor; abstract.txt generated from main.tex;
no stale main-text table references in the supplement; v0.4.1 macros unchanged; manifest, provenance, primary
arrays, release safety, anonymous mirror export and CRLF gates pass. Left as is (historical or deliberate): arXiv
and Zenodo record titles containing "Diagnosing and Repairing"; section numbers in REPRODUCE.md that follow the
arXiv version; earlier handoff files, which describe their own dates.
