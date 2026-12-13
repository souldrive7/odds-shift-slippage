# Handoff — 2026-09-19, state before the paper-quality planning session

**Start here.** This file is written for the next session, which plans how to raise the quality of the ECIR 2027
paper. It records the verified state of the code, the machines, the Drive transfer folder, the pre-registered
replication that is still running, the double-blind status, what four read-only audits found on 2026-09-19 and
what was fixed, and the decisions that are still open. Earlier context: `docs/handoff_2026-09-18_capsel.md`
(replication design), `docs/ecir_capsel_analysis_runbook.md` (what runs on 09-24), `docs/ecir_final_audit_plan.md`
(audits between 09-24 and 09-26), `prereg/PREREG_v2_capsel.md` (the registered plan), `prereg/deviations.md`
(C1-C40).

## 1. Snapshot (2026-09-19 morning JST)

| Item | State |
|---|---|
| Branch | `ecir27`, pushed to the private `dev` remote only; the public `origin` has no `ecir27` and must not get one before 2026-12-07 |
| CI | green on every pushed commit (`gh run list -R souldrive7/odds-shift-slippage-dev --branch ecir27 --limit 3`) |
| Paper | title "When Weighted Odds Fail: Class Weights, Their Start and Textbook Inverse in Boosted One-vs-Rest Top-K Ranking"; body ends on page 12; supplement 21 pages; abstract 224 words, outcome-invariant (no result numbers); seven outcome placeholders plus the mirror slug `wtslip-anon-src-XXXX` remain by design until 09-24 |
| Build | `ALLOW_PLACEHOLDER=1 bash publications/ecir/make_ecir.sh` passes; without the flag it fails on purpose until the placeholders and the slug are filled |
| Gates | `pytest tests` (18 incl. `tests/test_pipeline_names.py`), `verify_numbers.py`, `check_release_safety.py` (0 matches), `check_result_provenance.py`, `build_primary_arrays.py --check`, CRLF 0, v0.4.1 macros 0 deletions — all pass |
| Worktrees | `C:\dev\capsel-aw` (d070f8b, AW training), `C:\dev\capsel-extra` (134b078, descriptive arms); do not check them out to another commit while anything trains from them. On EB: `C:\dev\capsel-wt` (d070f8b, training) and a second checker worktree |
| Drive | `G:\マイドライブ\06_研究\00_msc_Thesis\` — `transfer/eb_reports/capsel_2026-09-18/` (EB status, checks, run_meta), `transfer/aw_to_eb/` (AW instructions), `ecir27_pdf/` (PDFs by commit; `submission_archive_2026-09-19/` holds the old submission copies moved out of `publications/ecir/submission/`) |

## 2. Machines and the replication (PREREG_v2_capsel)

Workstation B = AW (this PC, the only machine that commits). Workstation A = EB (laptop; its own Claude Code
session in `C:\dev\odds-shift-slippage-dev`; returns results through Drive; never pushes). EB's session did not
appear as a Remote Control peer on 09-19 morning (two unidentified local peers were listed); its written status on
Drive is the source of truth.

| Arm | Machine | Computations | State (09-19) |
|---|---|---|---|
| S1 Santander LightGBM W/N c=2, draws 0-4 | B | 2 | done; identical (checked 09-19, see 4) |
| S1 W0 c=2, draws 0-4 | B | 2 | done; identical (checked 09-19, see 4) |
| S1 full data W, N, W0 (uncapped, c=2) | B | 2 | done |
| S1 Experiment B / own-cap, 4 caps x 5 draws x 2 arms (40) | B | 1 -> 2 | second computation 2026-09-19 08:08-09:55 JST (section 9 requires two): 40 of 40 identical |
| S2 Santander XGBoost W/N c=2, draws 0-4; full-data N c=2, W0 | B | 2 | done |
| Square-root weight arm (C34) | B | 2 | done; descriptive |
| S3 Instacart W/N c=5, draws 0-4 | A | 1 (allowed) | done 09-19 05:07 JST; early array check OK (no metric) |
| Instacart W0 c=5 and uncapped | A | 1 | queued/running after draw 4 (about 3.3 h each); not registered (C40c) |
| Santander draw-0 pair (machine sensitivity) | A | 1 | queued; not registered (C40c); must start before 09-22 12:00 JST |
| C37 descriptive: N0 (twin at weighted prior), round budget T=300/600, sqrt pair, XGBoost N0 | B | 1-2 | done and analysed on 09-18 (`capsel_extra.json`) |

Deadlines: analysis freeze T_a = 2026-09-24 03:00 UTC (12:00 JST; the author confirmed it is not moved);
results generated after 2026-09-24 14:59:59 UTC are not reported; numbers freeze 09-26; mirror refresh about 10-01;
final build 10-02; upload 10-03 (paper deadline 2026-10-06 08:59 JST); EasyChair abstract field by
2026-09-22 08:59 JST (outcome-invariant; EasyChair already holds the 09-18 text per C35).

## 3. What the four audits of 2026-09-19 found (read-only, then refuted or confirmed here)

**A — numbers (all 106 macros of main.tex re-derived from the JSON: 106 pass).** Wording errors confirmed and
fixed: the same-start comparison at c=1 was called a weighted lead although its deployment interval contains zero;
the protocol of the c=5 values was not named; only T=300 of the round budget was quoted (T=600 lead +0.0021 now
quoted, and the raw gap grows); the W0 contrast was called unregistered. Notes left for the planning session:
(i) the decomposition mixes `map7_te` (\nNraw, \nSraw) with all-row what-if values (\nSprom, \nSslip) — no printed
digit changes, but one row set would be cleaner; (ii) Table 1's in-sample reference row is on all rows while the
caption says 70%; (iii) Fig. 3's caption takes `\nbootB` from the row-bootstrap file (same value 2000 as the
registered cluster bootstrap) — read it from the capsel JSON after 09-24; (iv) the registered full-data
contrast Delta0 = N - W0 (about +0.003, twin ahead) is not printed, while the text quotes N0 - W0 (-0.0023, both
arms at the weighted prior); Fig. 3's cross marker will plot N - W0. Decide how to present both.

**B — registration, freeze and machines.** Confirmed and handled: (1) `capsel_extra.py` computed full-data
deployment gaps and W0 contrasts on 09-18 before T_a, outside the analysis log — not a rule breach (full data is
not a draw) but prior information, now disclosed as C40a; (2) the 40 Experiment B / own-cap arms had one
computation although section 9 requires two — second computation run 09-19 (C40b); (3) the post-freeze pipeline
used two names for the Santander LightGBM result file, so `fill_case_sentences.py` and `make_tables.py` would have
skipped it silently — unified to `santander_lgbm_capsel_draws.json` and guarded by `tests/test_pipeline_names.py`;
(4) the double-computation evidence was only in a temporary file — now recorded in `docs/audits/`; (5) LightGBM
run_meta lacks thread count and input hashes (C40d); (6) EB runs two unregistered arm sets (C40c); (7) two full-data
c=2 weighted references exist (released vs retrained; C40e); (8) stale pointers fixed. Checked OK: registration
pushed before the first governed array on both machines; no draw metric computed; EB run_meta masks, seeds, commit
and configuration consistent with the plan.

**C — double blind.** No blocker. Fixed: the PDF metadata title and the mirror README title lagged the printed title
(now one title everywhere, guarded by the new test). Risks the author has accepted or must act on: public tags
v0.4.0/v0.4.1 and the Zenodo record name "ECIR 2027 submission" and cannot be withdrawn; the mirror ships 107 files
byte-identical to the public repository (decision of 09-18: declare the preprint at submission); Table S-P row P01
matches a public commit to the minute and says "public code snapshot" (optional neutral wording). PDF metadata,
full text, public-hash cross-check and title/abstract overlap with the arXiv version are clean.

**D — an ECIR reviewer read (overall 2.5, weak reject).** Strongest points: the twin what-if as a reference computable
before training; the calibration-contract lesson; open provenance. Most damaging: (1) the paper's own same-start
control shows the weighted arm ahead when both arms start at the weighted prior, which undercuts a decision story
that ends in "keep the unweighted twin" and Recipe (1)'s unweighted default; (2) the weight regime (w up to 8.2M)
reads as a straw man; (3) effects at the decision point are small and capped settings single runs; (4) dense,
hedged prose (the abstract sentence "At a selected cap a comparison sees the weight with the start and the budget
it was given" does not parse on first read); (5) thin IR framing and weak Instacart learners. Specific text issues:
Theorem 1(c) conditions dropped in the Conclusion; "WGB" undefined in the body; a "so ... so" sentence about stored
margins; the sign convention for "leads" stated nowhere once; Fig. 1 draws calibrated twins while decomposing from raw.

## 4. Double computation record

`docs/audits/2026-09-19_capsel_double_computation.md`: LightGBM Experiment A, controls, W0 draws and the square-root
arm 22 of 22 identical; XGBoost Experiment A and controls 13 of 13; Experiment B and own-cap 40 of 40 (second
computation 2026-09-19). Earlier records: the C37 N0 arms 7 of 7 (09-18). No double computation on AW has ever
differed. The workstation still logs corrected hardware errors (WHEA: 4 on 09-18, 8 on 09-19) and restarted
unexpectedly at 06:40 JST on 09-19, outside any training window.

## 5. Open decisions for the planning session (none changes a registered rule)

1. Headline under the start control (audit D1): present the result as "the comparison measures the weight together
   with its start and budget" and move Recipe (1) away from an unweighted default, or keep the current framing.
   Registered case sentences and the Recipe (2) mapping of plan section 11 cannot change; the surrounding text can.
2. How to show Delta0 = N - W0 (registered) next to N0 - W0 (added), consistently with Fig. 3.
3. Which full-data c=2 reference the body quotes (released pair, as the runbook and the analysis use, or the
   retrained pair of `capsel_extra.json`), and label the other.
4. Title length and the abstract's last pass (EasyChair field by 09-22 08:59 JST; outcome-invariant).
5. Clarity items of audit D and the row-set notes of audit A.
6. Optional anonymity polish: P01 wording, "early public commit" and "v0.4.1" in shipped records.
7. Author actions, unchanged: declare the preprint at submission; create the new 4open repository and put its slug
   into `main.tex`; paste the EasyChair fields.

## 6. Rules the planning session must keep

- No metric on any capped draw before T_a; `code/capsel_draws.py` refuses and logs. Do not run it early.
- Registered sentences, categories, margins and the Recipe (2) mapping are fixed (plan sections 10-12); a change
  becomes a deviation and the item exploratory.
- Every result number is a macro from `make_tables.py`; v0.4.1 macros unchanged; body exactly 12 pages; no new
  training beyond the registered queue (training cutoff 2026-09-24 14:59:59 UTC).
- Commit order: edits -> build -> gates -> `export_public_release.py` alone -> commit -> push to `dev`.
- The submission checksums (`publications/ecir/submission/SHA256SUMS.txt`) must be committed **in a separate commit
  after** the last source commit: the PDF date is pinned to the last commit touching the sources, so checksums
  committed together with a source edit are stale the moment the commit exists (seen again on 09-19).
- Shell heredocs mangle backslashes on this machine: write edit scripts to a file first.
- Audit findings are refuted or confirmed against the artifacts before anything is edited.
