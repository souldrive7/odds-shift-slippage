
# W1-12 Reproducibility Audit — draft 13 (ECIR 2027)

Scope: traceability of data, code and protocol from draft 13's claims to the released artefacts, judged as
an ECIR reviewer (and the ECIR reproducibility criterion) would judge it, and as the anonymous mirror
(`https://anonymous.4open.science/r/wtslip-anon-src-B771`) will expose it. All claims below cite file:line
or page. No sealed result was opened; no script was executed except read-only listing.

## 1. Claim → artefact trace table

| Display / claim family | Script | Inputs | Macro (numbers.tex) | Seed / split | Mirror-regeneratable? |
|---|---|---|---|---|---|
| Fig. 1 (decomposition), Santander bars, MAP 0.808→0.117 | `code/run_experiment.py --dataset santander --part ladder` | `santander/outputs_matched_pair/{unweighted,weighted}/predictions.npz` (not shipped, hash-pinned) | `\nSraw`, `\nNraw`, `\nSplIsoPrior` etc. (`REPRODUCE.md:121`) | test-split calib., seed 42, 30/70 (`REPRODUCE.md:248-256`) | **PARTIAL** — script and result JSON ship (`artifacts/results/canonical/santander_ladder.json`, `code/` under mirror `ALLOW_PREFIXES`, `scripts/export_anonymous_mirror.py:39`); the Kaggle CSV and the prediction arrays do not (`DATA.md:34-49`). A reader can verify the shipped numbers against the shipped JSON but cannot regenerate the arrays without Kaggle access + retraining (`code/santander_train/train_matched_pair.py`). |
| Fig. 1, Instacart bars, MAP 0.131→0.001 | `run_experiment.py --dataset instacart --part ladder` | `instacart/outputs_matched_pair/*/predictions.npz` | `\nI...`, `\nIS...` (`REPRODUCE.md:131`) | within-user chronological split, order n-2/n-1/n (`DATA.md:92-96`) | **PARTIAL**, same reasoning; Instacart CSVs redistributed only via a third-party Kaggle mirror (`DATA.md:84-91`), one step further from the original than Santander. |
| "23%"/"32%" odds-shift-share (what-if decomposition) | `--part whatif` | `santander_whatif.json`, `instacart_whatif.json` | `\noddsShare`, `\nIoddsShare` (`REPRODUCE.md:122,132`) | same splits | **PARTIAL** (arrays needed for a from-scratch run; **YES** for checking the shipped JSON against `numbers.tex`, which `verify_numbers.py` does mechanically — `README.md:101-107`). |
| Fig. 2 (regime / inversion), leaf-step cap sweep, T·η·c bound | `code/run_experiment.py --part capsweep`, `make_fig_regime.py` / ECIR: `make_fig_mechanism.py`, `make_fig_regime_twin.py` | `{santander,instacart}_capsweep.json`, `twin_realized_shift*.json` | `\ncap...`, `\nSmds...TEtaC` | cap grid {0.3,0.7,1,2,5}, T=60, η=0.05 (`REPRODUCE.md:288-289`) | **PARTIAL**, arrays needed; figure-generation step itself is fully reproducible from the shipped JSON (`publications/shared/make_fig_mechanism.py` ships under `publications/shared/figures/` prefix? — actually the **script** ships explicitly via `ALLOW_FILES`? **NOT LISTED** — see gap G1 below). |
| Fig. 3 (MULAN collapse), "8 of 55 learner cells" | `run_experiment.py --part mulan`, `make_fig_mulan.py` | `mulan_dose_response.json` (fetched ARFF/XML at run time, hash-pinned `fetch_provenance`) | `\nnCollapseCells`, `\ndel...`, `\ncorel...` (`REPRODUCE.md:144`) | seed 42, calib. split `max(0.3*n_train,50)` (`DATA.md:209-212`); weight grid `w∈{1,√r,r,10r}` (`DATA.md:216-220`) | **YES** — no local data, no array; fetched over network and pinned by content SHA-256; `code/mulan_dose.py` ships (under `code/`). Fully regeneratable with network access only. |
| Worked example / recipe steps | prose, `\nRecipe...` (design constants) | none (hand-typed constants) | listed in the numbers-gate whitelist (`RELEASE_CHECKLIST.md:65-66`) | n/a | **YES** trivially (no computation; but see gap G4 — hand-typed numbers bypass the gate by construction). |
| Capped intervals (Supp. slippage-CI tables) | `code/slippage_bootstrap.py`, `code/twins_bootstrap.py` | `*_slippage_bootstrap.json`, `*_capsweep_twins_bootstrap.json` | `\n{S,XS,IS}mds<Cap>slipCi` (`REPRODUCE.md:160-161`) | per-row/per-customer bootstrap B=2000, seed 42 (`REPRODUCE.md:271-275`) | **PARTIAL** — scripts ship (`code/`), arrays needed. "Not registered, dated 2026-09-20/21" per `REPRODUCE.md:160`. |
| W0 leads / start-control (Fig. 3 of ECIR main, "the twin leads by ...") | `code/capsel_draws.py`, `docs/ecir_capsel_analysis_runbook.md` §2b-bis | `{santander_lgbm,santander_xgb,instacart}_capsel_draws.json` | `\nCapsel...`, `\nStartWzero...` | PREREG_v2_capsel.md; 5 draws of 90% train rows, deployment protocol primary, margin 0.005 MAP@7, cluster bootstrap over customer/user (`REPRODUCE.md:173-179`; `supplement_extra.tex:544-566`) | **PARTIAL** — `code/capsel_draws.py` ships (mirror `code/` prefix); the JSON result files ship (`artifacts/results/canonical/` prefix, always allowed); the training arrays and the *runbook* that walks a human through the training-side commands (`docs/ecir_capsel_analysis_runbook.md`) do **not** ship — `docs/` is excluded from the mirror except one explicit file (`scripts/export_anonymous_mirror.py:71,85-87`; see gap G2). A reviewer gets the analysis script and its output, not the step-by-step operational recipe. |
| PREREG_v2 draws (Table S-D) | `code/capsel_draws.py` + `code/capsel_draw_slippage.py` (descriptive) | same as above | `\nCapselSlgbm...` | as above | **PARTIAL**, same as above. |
| R-POP (popularity of the inverse, "ARP/APLT") | `code/rpop.py` | `artifacts/results/regpop/*.json` | `\nRpopS...` (main.tex:253) | PREREG_v3_rpop.md, PREREG_v3_rpop_ADDENDUM_instacart.md | **PARTIAL** — `artifacts/results/regpop/` is explicitly mirror-allowed (`export_anonymous_mirror.py:45`); `code/rpop.py` ships too (`code/` prefix); arrays needed for a from-scratch rerun. |
| IR-normalization "0.521" (`\nSirNormBestW`) | `code/ir_normalization.py` | `{santander,instacart}_ir_normalization.json` | `\n{S,IS}irNormBestW` (`REPRODUCE.md:159`) | "not registered, dated 2026-09-21" (`REPRODUCE.md:159`) | **PARTIAL**, arrays needed; script ships. |
| T=300/600 (round-budget rows) | `code/tuned_curve.py`, `run_experiment.py --dataset instacart_t200` | `instacart_tuned_curve.json`, `instacart_t200_*.json` | `\ntunedTstar`, `\ntuned...` (`REPRODUCE.md:164`) | "the pre-registered T* ... docs/ecir_plan.md" | **PARTIAL**; the training step alone took 15.1h/21.1h (`REPRODUCE.md:164`) — a genuine compute barrier beyond data access, worth flagging separately from the Kaggle-access barrier. |
| MLP arms (Santander/Instacart) | `code/instacart_train/train_mlp_posweight.py`, `run_experiment.py --dataset {santander,instacart}_mlp` | `outputs_mlp/<w1\|wr>/predictions.npz`, all-product `.npy` memmaps via `code/chunked.py` | `\nM...`, `\nIM...`, `\nIMA...` | seed 42 default; seeds 43/44 replicated on a university GPU server (`REPRODUCE.md:162`) | **PARTIAL**, arrays needed; the all-product arm additionally needs `chunked.py --outputs-dir` (`README.md:67-68`). |
| Factorial display generator (`scripts/make_factorial_display.py`) | reads `<setting>_factorial.json` outputs of `code/factorial_analysis.py` | sealed / not-yet-open per COMMON_RULES | `\nFx...` | PREREG_v4/v5/v6_factorial.md | **NO for this reviewer to check now (sealed)**; separately, **NOT SHIPPED** in the current mirror allowlist at all — `scripts/` is not a full-prefix mirror inclusion, and only four specific files under `scripts/` are allowlisted (`check_capsel_arrays.py`, `check_claims.py`, `build_primary_arrays.py`, `check_result_provenance.py`; `export_anonymous_mirror.py:47-75`). `make_factorial_display.py` is absent from that list, so as the exporter is written today the factorial's own display/number generator would not travel to the mirror even after the factorial freezes — a Stage-2 item, see gap G3. |

**Reading the "regeneratable" column.** "YES" = no external data/arrays needed, only the shipped repo +
network for MULAN. "PARTIAL" = the computation is fully specified and the intermediate/result JSON ships
and is checkable against `numbers.tex` by `verify_numbers.py`, but reproducing it *from raw data* needs (a)
independently obtained Kaggle files under Kaggle's own terms and (b) retraining, which is explicitly out of
scope for a reviewer during the review period — this is disclosed prominently in `README.md`'s "What you
can and cannot re-run" section and in `DATA.md` §0, not hidden. "NO" = blocked for this auditor by
COMMON_RULES (sealed factorial results), not a paper defect.

## 2. Protocol traceability

Precisely specified, with a citable location, and re-implementable without guessing:
- **Calibration split.** Literal code quoted (`REPRODUCE.md:248-252`); Santander 30% of test rows, seed
  `np.random.default_rng(42)`; MULAN carves 30% of the *training* file with a floor of 50 rows
  (`REPRODUCE.md:258-260`).
- **Metric.** MAP@7, Kaggle definition, stable argsort tie-break by label index (`REPRODUCE.md:262-264`).
- **Dead-label policy.** Three named policies, explicit argument, no silent fallback (`REPRODUCE.md:266-269`,
  `src/oddslip/core.py` per README:246-251).
- **Bootstrap.** B=2000, seed 42, per-row (or per-customer/user for the capsel/slippage families), 95%
  percentile intervals (`REPRODUCE.md:271-275`).
- **Leaf-step cap sweep.** `max_delta_step ∈ {0.3,0.7,1,2,5}`, T=60, η=0.05 (`REPRODUCE.md:288-289`).
- **Rare-tercile definition.** Precisely coded: "micro recall@K over the positives of the L // 3 labels
  with the lowest prevalence n_pos/n_train" (`code/factorial_analysis.py:122-125`), and the same threshold
  is used for the registered factorial's rare-label margin (`main.tex:235`, 0.02 recall@7).
- **90%/50% draw overlap.** "any two [draws] share a quarter of the rows" for the 50% factorial draws
  (`main.tex:235`); the capsel 90% draws are simple row subsamples of one training period, not independent
  windows, disclosed as a Limitation (`main.tex`, Limitations paragraph "Strength of the evidence").
- **Tie order.** Stable argsort by label index; tie attribution is a named, separately computed quantity
  (`santander_tie.json`, `REPRODUCE.md:127`), and the paper states what re-ordering only the tied cells
  would change (`README.md:91-99`, `DATA.md` §4).
- **float32 storage / "exactly 1.0" threshold.** Fully derived from the format (`\nsatMarginF`,
  `\nsatMarginD`, computed in code, `README.md:126-131`), with the exact nat thresholds given
  (`DATA.md:146-194`).

Gaps or under-specification found:
- **The "90% overlap ≈ 81%" figure named in the task is not found verbatim anywhere in `REPRODUCE.md`,
  `DATA.md` or draft 13's body/supplement** in the files read (`REPRODUCE.md` gives no overlap percentage
  for the *capsel* 90% draws — only the 50%-draw factorial states "share a quarter", i.e. 25%, not 81%).
  Possible reading: 0.9² = 0.81 is the *expected* pairwise overlap of two independent 90% subsamples of the
  same population, which is arithmetic, not a stated design choice; if the paper or supplement asserts 81%
  as measured, that location was not located in the files read for this audit and should be checked in
  Stage 2 against the actual overlap of the seeded draws (`code/santander_train/train_matched_pair.py`
  `--configs ..._sub{s}` seeds).
- **The anonymous mirror ships the analysis *scripts* but not the human-readable runbook that sequences
  them** (`docs/ecir_capsel_analysis_runbook.md` is not in `ALLOW_FILES`/`ALLOW_PREFIXES`/`ALLOW_GLOBS` of
  `scripts/export_anonymous_mirror.py:38-76`, and `docs/` generally is excluded — only
  `docs/dead_label_survey.md` is allowlisted at line 71). A reviewer with only the mirror must reconstruct
  the operational sequence (which draws feed which script with which flags) from `REPRODUCE.md`'s table
  alone; that table *is* shipped (`ALLOW_FILES` line 56) and is detailed enough for the scripted parts
  (commands are given per row), but the multi-machine choreography (workstation A/B split, second-computation
  cross-check, cutoff handling) in the runbook is not.
- **Table S-P (`supplement_extra.tex:544-620`) records only a 16-hex-digit SHA-256 prefix of each *plan
  file's content* and a UTC timestamp, not the actual git commit hash** ("the commits themselves are
  listed in the repository released on de-anonymization", `supplement_extra.tex:546`). Because the
  anonymous mirror is exported as a **single squashed commit by "Anonymous"** (`export_anonymous_mirror.py`
  docstring line 6, "one commit"; `RELEASE_CHECKLIST.md:339` "one commit by 'Anonymous'"), a reviewer
  working only from the mirror cannot use `git log` to verify that a plan commit actually precedes a result
  commit — they must trust the table's assertion until de-anonymization. This is disclosed (the caption
  says so explicitly) rather than hidden, but it means the pre-registration claim is **not independently
  git-verifiable during review**, only content-hash-verifiable (a reader can hash the plan file shipped in
  `prereg/` and match the S-P prefix, but that only proves the file's content, not when it was committed
  relative to a result).

## 3. Registration traceability

**Table S-P.** 40+ rows (P01–P40+ seen; P41 onward continues for the factorial, `supplement_extra.tex:621`
and following, not fully read here since it enters factorial territory) in strict commit order, three
categories used consistently (registered / not registered (dated) / chosen after the results), each row
naming the plan file and a content-hash prefix. This is a materially stronger registration ledger than a
bare "we pre-registered" sentence — it is falsifiable in the sense that a reviewer can hash-check
`prereg/PREREG_v1.md` etc. (shipped, `ALLOW_PREFIXES` includes `prereg/`, `export_anonymous_mirror.py:40`)
against the S-P prefixes. Its residual weakness is the commit-order-not-git-verifiable point in §2 above.

**What the mirror contains, from the export script actually on disk today**
(`scripts/export_anonymous_mirror.py:38-101`, read directly, not from memory or older docs):
- Full directories: `code/`, `prereg/` (all of PREREG_v1–v6 and `deviations.md`), `src/`, `tests/`,
  `publications/shared/figures/`, `artifacts/results/canonical/`, `artifacts/results/regpop/`.
- Named individual files: `README.md`, `DATA.md`, `REPRODUCE.md`, `LICENSE`, `requirements.txt`,
  `pyproject.toml`, several `publications/shared/make_*.py` scripts, the array/provenance ledgers,
  `docs/dead_label_survey.md`, the customer-ID guard report, plus `scripts/check_capsel_arrays.py`,
  `scripts/check_claims.py`, `scripts/build_primary_arrays.py`, `scripts/check_result_provenance.py`.
  `run_meta.json` files via a glob.
- Explicitly excluded (`NEVER`, line 78-101): `CITATION.cff`, `.zenodo.json`, `RELEASE_CHECKLIST.md`,
  `REPORT.md`, `SHA256SUMS.txt` (mirror writes its own), `.github/*`, `docs/audit_response*`,
  `docs/ecir_plan.md`, `docs/handoff*`, `publications/README.md`, `publications/{arxiv,full-paper}/*`,
  `publications/ecir/*.{tex,py,sh}`, `publications/ecir/submission/*`, `scripts/export_*`,
  `scripts/check_release_safety.py`, and several array-transfer scripts.
- So: **yes**, the mirror carries `prereg/` in full (PREREG_v1–v6, `deviations.md`) and the factorial
  analysis code under `code/` — but **not** `docs/ecir_capsel_analysis_runbook.md`, `docs/ecir_plan.md`, or
  `scripts/make_factorial_display.py` (see §2 gap and the trace-table row above).

**Anonymity leak check — patterns actually run against the ALLOWED files** (not against sealed content):

```
grep -rn "JST" prereg/*.md docs/ecir_plan.md docs/ecir_capsel_analysis_runbook.md docs/audit_response_ecir_2026-09.md README.md
grep -rn "odds-shift" prereg/*.md docs/*.md publications/ecir/*.tex publications/ecir/*.py README.md
grep -rn "souldrive" prereg/ docs/*.md publications/ecir/*.tex publications/ecir/*.py README.md
grep -rn "Goto" prereg/ docs/*.md publications/ecir/*.tex publications/ecir/*.py
```

Results (counts, not the surrounding sentence, and never the author's name — written here as "author name"):

- **"JST" (a time-zone name): 10 occurrences**, all inside files that ship wholesale into the anonymous
  mirror via `prereg/`: `PREREG_v1.md` (2, at lines 9 and 41), `PREREG_v3_rpop.md` (1, line 8),
  `PREREG_v3_rpop_ADDENDUM_instacart.md` (1, line 3), `PREREG_v4_factorial.md` (2, lines 10 and 118),
  `PREREG_v5_factorial.md` (2, lines 9 and 70), `PREREG_v6_factorial.md` (2, lines 9 and 112). **This is a
  live, currently undetected anonymity leak path**: `scripts/check_release_safety.py`'s `PATTERNS` (lines
  37-44) and `ANON_PATTERNS` (lines 101-120), read directly, contain no rule matching "JST", a country
  name, or any time-zone token, so the mirror's own safety scan (`check_release_safety.py --anonymous`,
  invoked by the exporter per `RELEASE_CHECKLIST.md:339`) would **not** catch these and would let them
  ship. Also present in two files that do NOT ship (`docs/ecir_plan.md:2` occurrences,
  `docs/ecir_capsel_analysis_runbook.md:2` occurrences) — harmless, since `docs/` (other than the one
  allowlisted survey file) is excluded from the mirror.
- **"odds-shift" (the banned working-title phrase, Fixed Terminology rule): 2 occurrences**, both in
  `prereg/PREREG_v1.md` (lines 58 and 123, inside "odds-shift share"). This file also ships wholesale via
  `prereg/`. Unlike JST, this token **would be caught**: `check_release_safety.py`'s `ANON_PATTERNS`
  "identity" rule explicitly matches `odds-shift` case-insensitively (line 107, comment: "the arXiv title,
  its running head and the package name"). So this specific leak is a **blocker that fails the export
  closed**, not a silent leak — but it is a real defect sitting in a file that ships today: if the mirror
  is ever re-exported without first rewriting `prereg/PREREG_v1.md`'s "odds-shift share" phrasing (e.g. to
  "promised-shift share", consistent with the Fixed Terminology in `COMMON_RULES.md` §4: "promised shift"),
  the export will halt with a `[FORBIDDEN]` finding (`RELEASE_CHECKLIST.md:169`) rather than silently leak,
  but it will block Stage 2's export step until fixed.
- **"souldrive" (GitHub handle): 23 occurrences total** in the wider search, but **0 inside files that ship
  to the mirror** in the current allowlist — all 23 hits are in `docs/handoff_*.md`, `docs/ecir_plan.md`
  (all excluded, `NEVER` lines 85-87) and the two `publications/ecir/derive_*.py` scripts (excluded,
  `publications/ecir/*.py`, `NEVER` line 92) where the string appears only as the rewrite target the derive
  script itself deletes from the ECIR PDF sources. No occurrence found inside `prereg/`, `code/`, `src/`,
  or the other mirror-shipped paths.
- **"Goto" (author surname): 5 occurrences outside README.md** (which is expected to carry it — README.md
  is the *public, non-anonymous* repo's front door, not the mirror; the mirror's README is rewritten by the
  `EXACT` block at `export_anonymous_mirror.py:106-185`, which strips the byline). All 5 non-README hits
  are inside `publications/ecir/derive_from_arxiv.py` and `derive_supplement.py` — both excluded from the
  mirror (`NEVER`, `publications/ecir/*.py`) — and appear only as regex patterns / scrub-target tokens
  those scripts use to *remove* the name from the ECIR `.tex` sources, not as the name printed. No
  occurrence of "Goto" was found inside `prereg/`, `code/`, `src/`, `README.md`'s counterpart in the
  mirror-shipped set, or any other mirror-included path.

**Net reading.** Of the four probes, one ("odds-shift") is a real defect that the tooling already catches
(fail-closed, so it cannot ship silently, but it will halt Stage 2's export and needs a wording fix in
`prereg/PREREG_v1.md`), and one ("JST") is a real defect the tooling does **not** catch and could ship
silently on the next mirror refresh unless fixed by hand or by extending `check_release_safety.py`'s
pattern list. The other two ("souldrive", "Goto") are not leaks under the current allowlist — the hits
found are all in files the exporter already excludes.

## 4. Reproducibility score (ECIR form, 1–5)

**Score: 4/5** — "Code and/or data are available, and the paper describes how to reproduce results,
including relevant hyperparameters, hardware, etc." with one notch withheld rather than 5, because full
independent reproduction from nothing still requires (a) the reviewer's own Kaggle access under Kaggle's
terms for two of the three benchmark families, and (b) hours-to-days of retraining compute for the
Santander/Instacart parts (up to 21.1h for one training run, `REPRODUCE.md:164`), neither of which is a
paper defect but both of which are real barriers to a reviewer actually pressing "run" during the review
window. Every number that *is* checkable against a shipped result file is checkable in under a minute
(`README.md:101-107`, `RELEASE_CHECKLIST.md` step 1), and the registration ledger (Table S-P +
`prereg/deviations.md`, both mirror-shipped) is unusually thorough for a submission of this kind.

Three things that would raise it most:
1. **Fix the two undetected/blocking anonymity items before the next mirror export** (the JST occurrences,
   which need a `check_release_safety.py` pattern *and* a hand rewrite of the six prereg files since the
   pattern would then also need those rewritten to pass; the "odds-shift share" phrase in
   `PREREG_v1.md:58,123`, which needs a wording fix to the Fixed Terminology "promised shift"). Neither
   changes any number or registered sentence — pure terminology substitution.
2. **Ship `docs/ecir_capsel_analysis_runbook.md` (or a redacted, machine-path-free version of it) in the
   mirror**, or fold its operational sequencing into `REPRODUCE.md`'s existing per-row commands, so a
   reviewer without the training arrays can still see *how* the registered analysis was actually run
   end-to-end (currently only the individual commands are traceable via `REPRODUCE.md`, not the
   multi-machine, second-computation choreography that backs the "committed before the result" claims in
   Table S-P for the capsel family).
3. **State the reproducibility scope explicitly in the paper's own reproducibility sentence.** Draft 13's
   entire reproducibility statement is one clause: "\emph{Reproducibility}: \url{\anonurl}."
   (`main.tex:276`, the same sentence repeated verbatim in the Conclusion, `main.tex:282`). Given how much
   the shipped `README.md`/`DATA.md`/`REPRODUCE.md` already document (and will document in the mirror,
   since those three files are explicitly mirror-shipped, `ALLOW_FILES` lines 55-56), the in-paper sentence
   itself says nothing about scope. Recommended wording, adapted to what is actually true and mirror-shipped:
   *"Code, results and the registered plans are in the anonymous repository; Santander and Instacart are
   public Kaggle datasets under their own terms, not redistributed, but every prediction array is
   SHA-256-pinned (`DATA.md`) and the training scripts that regenerate them are included; every number in
   this paper is a macro checked against a result file by `verify_numbers.py` in under a minute."* This adds
   no new claim and needs no new registration — it only states, inside the paper, facts the repository
   already documents.

## 5. Release-day risks (Stage 2 checklist, not executed now)

From `RELEASE_CHECKLIST.md`, `docs/ecir_capsel_analysis_runbook.md`, and the memory of past traps named in
the task:

- [ ] **Do not regenerate `SHA256SUMS.txt` in the same turn as a content edit.** `RELEASE_CHECKLIST.md`
      step 7 explicitly requires "Regenerate and commit the manifest **in the same commit** as any content
      change" — the trap is the opposite failure mode (regenerating it *alone*, drifting from a later
      edit); confirm the commit that ships the manifest is the same commit as the last content change,
      nothing after it.
- [ ] **Gate flakiness ~1 in 6** (recorded in the acting agent's operating memory, not verified here): run
      every numeric gate (`verify_numbers.py`, `check_claims.py`, `check_release_safety.py`) **twice** and
      require identical output both times before treating a pass as real, exactly as the analysis runbook
      already does for its own gates (`docs/ecir_capsel_analysis_runbook.md` §2f-2h: "the three gates
      return identical output in both rounds", repeated at every stage).
- [ ] **`check_rows.sh` after any change to any prepared patch** — the runbook names this explicitly
      (`docs/ecir_capsel_analysis_runbook.md:365-366`): "run `check_rows.sh` after ANY change to any patch —
      it applies the layers, `patch_bodyback.py` and `patch_latecut.py` in each of the five outcome rows
      and reports whether every anchor still matches." Several anchors are noted as existing "in some
      outcome rows only" (line 363), so a change validated on one outcome row is not validated on all five.
- [ ] **The fill script's cross-setting sentences and mixtures.** The runbook flags that
      `code/fill_case_sentences.py`'s cross-setting logic ("across the three settings") "does not follow"
      the plan's rule "for every combination" (`docs/ecir_capsel_analysis_runbook.md:462-465`): compare its
      `--dry-run` output against `docs/ecir_capsel_hand_wording.md` before trusting an auto-filled
      cross-setting sentence, and hand-write + deviation-log any mismatch. This generalizes directly to the
      factorial's cross-setting sentences once real results exist (`scripts/make_factorial_display.py`'s
      docstring documents an analogous, even more elaborate, grouping-name and sign-splitting logic —
      C45–C51 in its own docstring — which is exactly the kind of auto-generated prose that needs a
      hand-check against a frozen wording document before it is trusted for "every setting"/"any setting"
      language).
- [ ] **Re-run the anonymity scan after adding the audit library function** (`docs/
      ecir_capsel_analysis_runbook.md:288-289`: "It travels with the anonymous mirror ... run the mirror's
      leak scan after adding it, as for every refresh") — generalize: any code addition under `code/` or
      `src/` ships to the mirror automatically (full-prefix allow), so the anonymity/safety scan must be
      re-run on **every** such addition, not only at a scheduled checkpoint.
- [ ] **Fix `prereg/PREREG_v1.md`'s "odds-shift share" wording and the six files' "JST" occurrences before
      the next `export_anonymous_mirror.py` run** (see §3); the first will fail the export closed if not
      fixed, the second will not and needs a deliberate check, not just a green gate.
- [ ] **Confirm `scripts/make_factorial_display.py` is added to the mirror allowlist if the factorial's own
      generated tables/figures are meant to be reviewer-checkable** — it is not in `ALLOW_FILES` today
      (§1, §2); if this is intentional (e.g., because the factorial numbers travel through
      `publications/shared/figures/` instead, which *is* mirror-shipped in full), confirm that pathway
      actually carries every `\nFx...` macro's provenance, not just its numeric value.
- [ ] **Table S-P rows P41 onward** (the factorial's own registration entries) were not fully read in this
      audit (sealed-adjacent; stopped after confirming the table's format and category discipline continue
      correctly through P41). Re-verify the full P41+ block once the factorial freezes, under the same
      three-category discipline.
- [ ] **Fresh-clone verification (`RELEASE_CHECKLIST.md` step 8)** is the only check that catches a stale
      push; confirm it is run after the *mirror* is pushed too (the checklist's step 8 language is written
      for the public GitHub remote — extend the same clone-and-diff discipline to the anonymous mirror
      before telling anyone the mirror URL is live).

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/odds-shift-slippage/README.md
- C:/dev/odds-shift-slippage/REPRODUCE.md
- C:/dev/odds-shift-slippage/DATA.md
- C:/dev/odds-shift-slippage/RELEASE_CHECKLIST.md
- C:/dev/odds-shift-slippage/CITATION.cff
- C:/dev/odds-shift-slippage/pyproject.toml
- C:/dev/odds-shift-slippage/requirements.txt
- C:/dev/odds-shift-slippage/audit_public_surface.py
- C:/dev/odds-shift-slippage/scripts/export_anonymous_mirror.py (lines 1-200 of the file)
- C:/dev/odds-shift-slippage/scripts/check_release_safety.py (lines 1-160 of the file)
- C:/dev/odds-shift-slippage/scripts/make_factorial_display.py (docstring, lines 1-80)
- C:/dev/odds-shift-slippage/docs/handoff_2026-09-26_next_session.md
- C:/dev/odds-shift-slippage/docs/ecir_capsel_analysis_runbook.md
- C:/dev/odds-shift-slippage/publications/ecir/make_ecir.sh
- Directory listings: code/, code/santander_train/, code/instacart_train/, scripts/, tools/, tests/,
  src/oddslip/, publications/ecir/, prereg/, docs/, docs/audits/
- C:/dev/odds-shift-slippage/publications/shared/figures/numbers.tex (head, 40 lines; line count 2858)
- C:/dev/oss-d13/publications/ecir/main.tex (grep hits + lines 260-282)
- C:/dev/oss-d13/publications/ecir/supplement_extra.tex (grep hits + lines 340-360, 540-620)
- Directory listing C:/dev/oss-d13/publications/ecir/ (file sizes/dates only)
- grep across prereg/, docs/*.md, publications/ecir/*.tex, publications/ecir/*.py, README.md for
  "JST", "odds-shift", "souldrive", "Goto" (counts and locations reported in §3)
- C:/dev/odds-shift-slippage/code/factorial_analysis.py (grep hits: rare-tercile definition)
- C:/dev/odds-shift-slippage/code/capsel_draws.py, code/capsel_secondary_metrics.py (grep hits)

## Sources NOT read
- `SHA256SUMS.txt` — NOT ACCESSED (not opened; existence/format assumed from `RELEASE_CHECKLIST.md`'s
  description, not independently verified by hashing).
- `docs/audit_response_2026-09.md`, `docs/audit_response_ecir_2026-09.md`,
  `docs/ecir_claim_matrix_2026-09-16.md`, `docs/ecir_final_audit_plan.md`, `docs/ecir_plan.md` in full,
  `docs/ecir_capsel_case_sentences.md`, `docs/ecir_capsel_hand_wording.md`, `docs/dead_label_survey.md` —
  NOT ACCESSED (out of the explicit read list and not needed for the trace table's conclusions; flagged
  where relevant, e.g. `docs/ecir_plan.md`'s and `docs/ecir_capsel_hand_wording.md`'s roles).
- `C:/dev/odds-shift-slippage/docs/audits/2026-09-22_external_review_audit.md` — NOT ACCESSED (task listed
  as conditional "if it covers the mirror"; skipped for budget; the mirror-content question was answered
  directly from the current `export_anonymous_mirror.py` instead, which is the authoritative source).
- `prereg/deviations.md` in full — grepped for "JST"/"odds-shift" only (both absent), not read end-to-end
  for other mirror/hash mentions; PARTIAL.
- `docs/audits/2026-09-26_execution/*` contents — NOT ACCESSED beyond the directory listing (file names
  only); these are the scripts C56 cites, listed as CONTENT_ALLOWED, but not needed for this specific
  reproducibility trace and skipped for budget.
- Full text of `main.tex` (282 lines) and `supplement.tex` (977 lines) of draft 13 — read via targeted
  grep + line ranges only, not end to end; PARTIAL. The Contributions/Introduction/Fig.1-3 captions and
  Table 1-3 bodies were not individually re-read against every macro name.
- `publications/shared/figures/numbers.tex` — read only the first 40 of 2858 lines (header + Santander
  block); PARTIAL, sufficient to confirm the macro-naming convention, not exhaustive.
- Draft 13's Supp. Table S-P rows P41 onward (the factorial's own registration rows) — NOT ACCESSED beyond
  confirming the table format continues (adjacent to sealed factorial territory; stopped deliberately).
- `code/gate_check.py`, `code/run_provenance.py`, `code/fill_case_sentences.py` full source — NOT ACCESSED
  beyond what the runbook and README describe them as doing; PARTIAL.
- Any file under `C:/dev/capsel_run_2026-09-24/` other than `packs/COMMON_RULES.md` — NOT ACCESSED (not
  needed for this task's file list; the briefing/panel/table3 folders were not opened since this audit's
  brief did not require them and they are adjacent to result-bearing material).
- The live anonymous mirror URL itself (`https://anonymous.4open.science/...`) — NOT ACCESSED (no web
  fetch performed; all mirror-content conclusions are derived from reading the current
  `export_anonymous_mirror.py` source, which is authoritative for what *would* ship, not from inspecting
  what has already shipped to that URL historically).

## Forbidden areas
No FORBIDDEN path was opened, listed, grepped, hashed or inferred from. Specifically avoided:
`C:/dev/capsel_run_2026-09-24/fx_results/`, `fx_logs/*.json` and `analysis_*.log`,
`fx_display_real_partial/`, the Drive `eb_results/factorial/` tree, any `C:/dev/msc-thesis/experiments/**`
folder with "factorial" in its name, and any Santander/bookmarks/Instacart result file of PREREG_v4-v6. The
factorial analysis *code* (`code/factorial_analysis.py`, `scripts/make_factorial_display.py`) was read only
for its docstring/definitions (schema and rules, no values), which is explicitly permitted ("Reading
scripts is fine; running them is not", COMMON_RULES §3) and does not itself reveal a result. No near-miss
to report.

## Confidence
**Medium-high** on the documentation-based claims (mirror allowlist contents, anonymity-grep counts, the
registration ledger's structure) since these were read directly from the current source files rather than
recalled from memory or older docs, and grep counts were independently cross-checked (e.g. the JST and
odds-shift line numbers were read twice, once via grep -n and once via targeted sed). **Lower** on
end-to-end executability claims (e.g. "runs in under a minute", exact wall-clock times) since those are
copied from `REPRODUCE.md`'s own self-reported timings and were not independently timed. **Lowest** on
anything about draft 13's page-13-onward supplement content (S9 proofs, full Table S-P rows past P40, the
exact wording every registered sentence takes under each outcome category), which was sampled rather than
read exhaustively, per the stated budget for this single-agent audit.

## Biggest concern
The paper's own in-body reproducibility statement is a single URL with no scope sentence, while the
repository behind that URL is unusually well-instrumented for registration (Table S-P, `deviations.md`,
per-part commands in `REPRODUCE.md`) — so the gap between what a reviewer *could* verify and what the paper
*tells them to expect* is currently all downside: a skeptical reviewer who clicks the link and finds "only"
a private single-commit mirror with no obvious entry point beyond a terse README could easily under-credit
the reproducibility work already done, while a reviewer who does not click through at all gives no credit
for any of it. Separately, and more operationally: the "JST" leak is the kind of defect that survives
precisely because every other anonymity check in this pipeline (the `check_release_safety.py` patterns, the
`make_ecir.sh` anonymity grep at line 97, the `audit_public_surface.py` HIGH/INFO patterns) is built as an
enumerated token list rather than a category rule, so a new, never-anticipated identity signal (a
time-zone abbreviation, in this case) can sit in six shipped files simultaneously without any gate noticing,
right up until a human reader of the mirror notices it. The fix is cheap (add a pattern, rewrite six lines),
but the *class* of risk — enumerated-list anonymity scanning missing a category it never enumerated — is
worth a standing Stage-2 item rather than a one-off patch.
