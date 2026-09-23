# Runbook for the selected-cap analysis (2026-09-24, after T_a = 03:00 UTC = 12:00 JST)

Everything below is fixed by `prereg/PREREG_v2_capsel.md`. Nothing here chooses a number, a rule or a sentence:
the script refuses to run before T_a, logs every invocation to `artifacts/results/capsel_invocations.log`, and
prints the category from the registered rule. Do not edit the rule, the margin or the case sentences.

Paths: `E` = `C:\dev\msc-thesis\experiments\santander_product_proxy`, `I` = `…\instacart_product`,
`PY` = `C:\dev\odds-shift-slippage\.venv\Scripts\python.exe`.

## 1. Before the analysis (both machines)

- [ ] Both queues finished and show no failed config. Where the files are: EB's report on the project drive,
      `transfer/eb_reports/capsel_2026-09-18/status.md` (not inside the experiment tree), and AW's
      `C:\dev\msc-thesis\experiments\santander_product_proxy\capsel_queue.out`. Checked on 2026-09-23: AW 7 jobs, every
      `rc=0`; EB "queue finished. skipped/incomplete draws: none", every `rc=0` of 19, and its array checker reports
      10 then 12 then 2 Instacart configs "OK (no metric was computed)". The two lines that read
      `lgbm_c5 ... 'arrays missing, skipped'` are EXPECTED and closed: the Instacart full-data twin
      `unweighted_mds5` was trained on AW and was absent on EB, so the capped block of the W0 contrast was skipped
      on 2026-09-19; the arm was then received over the drive (`transfer/aw_to_eb/arrays/instacart_unweighted_mds5/`,
      SHA-256 07788e8d...) and placed in `outputs_matched_pair/unweighted_mds5`, and EB's handoff of 2026-09-20
      confirms it is usable as `--ref-twin`. Do not read those lines as a failed configuration on the day.
- [ ] Workstation A holds the Instacart full-data reference pair: `outputs_matched_pair/weighted_mds5` (trained there) and
      `outputs_matched_pair/unweighted_mds5` (trained on workstation B; found missing on A on 2026-09-19 and copied from
      Drive `transfer/aw_to_eb/arrays/instacart_unweighted_mds5/`, SHA-256 07788e8d60885d8b18661480d7770aa944e4b10413dd36f15a31fb4530077f2b,
      the hash `instacart_capsweep_twins.json` records). Without it the `--ref-*` arguments must be dropped and the reference row
      computed on workstation B from a copy of `weighted_mds5`.
- [ ] For every draw arm the arrays load, have the expected shape, are finite and in [0,1] and carry no NUL bytes;
      the analysis asserts the label arrays and the content hashes itself and refuses a draw that fails.
- [ ] AW only: the two computations of every Experiment A arm have identical content hashes. The analysis does
      this itself through `--run2-arrays`; a differing arm excludes that draw (plan section 9).
- [ ] When checking arrays with `scripts/check_capsel_arrays.py --run2`, pass `--configs` with the arms that
      were computed twice (Experiment A, the controls and the full-data pair). Experiment B and the own-cap
      twins are computed once by design, so a bare `--run2` reports them as missing second computations.
- [ ] The descriptive arms of deviation C37 live outside the governed directories (`outputs_capsel_extra`,
      `outputs_rounds_t300`, `outputs_rounds_t600`); never write an unregistered arm into a governed one.
- [ ] The working tree is clean and pushed; the analysis records the commit.
- [ ] BOTH machines run the analysis from the SAME commit of `ecir27` (the analysis writes `git_commit` into every
      result, and `code/run_provenance.py` refuses tracked changes). Workstation A does not commit or push, and its
      repository clone sat on an old `main` on 2026-09-20: before T_a it fetches the private remote and checks out the
      commit that workstation B reports (section 2a); its remote for the private repository is named `origin`,
      not `dev`. Compare `git rev-parse HEAD` on both machines before the first command. Checked on 2026-09-23:
      `origin/ecir27` on workstation A is dc0662d, the commit this repository is on.
- [ ] Inputs that can be checked the day before WITHOUT opening a draw directory: the three prior files
      (`$E/outputs_matched_pair/unweighted/run_meta.json`, `$E/outputs_matched_pair_xgb/unweighted/run_meta.json`,
      `$I/outputs_matched_pair/unweighted/run_meta.json`; each has `n_train` and `per_label[].n_pos`),
      `$E/customer_ids/customer_ids_te.npz`, the released reference pairs (`weighted_mds2`, `unweighted_mds2`, the XGBoost
      `weighted_mds2`, the Instacart `weighted_mds5` / `unweighted_mds5`). The XGBoost `--ref-twin` lives inside a draw
      directory: rely on `docs/audits/2026-09-19_capsel_double_computation.md`, do not list the directory.
      Completeness of the draws themselves comes from the training queues' status files, not from a listing.
- [ ] Run the analysis from this repository, not from a training worktree. EB trains from `C:\dev\capsel-wt`
      and AW's extra arms come from `C:\dev\capsel-aw` and `C:\dev\capsel-extra`, each at a detached commit;
      checking one of them out to something else mid-queue changes the provenance a running arm records, and
      running the analysis there would record that commit instead of the released one. Check with
      `git worktree list` and `git rev-parse HEAD` before the three commands.

## 2. The three commands

Santander LightGBM (workstation B, run twice and compare the two JSONs):

```
"$PY" code/capsel_draws.py --setting santander_lgbm \
  --draw-arrays $E/outputs_capsel_draws --run2-arrays $E/outputs_capsel_draws_run2 \
  --prior-meta $E/outputs_matched_pair/unweighted/run_meta.json \
  --customer-ids $E/customer_ids/customer_ids_te.npz \
  --ref-weighted $E/outputs_matched_pair/weighted_mds2 --ref-twin $E/outputs_matched_pair/unweighted_mds2 \
  --machine-code B --out artifacts/results/canonical/santander_lgbm_capsel_draws.json
```

Santander XGBoost (the full-data twin at c=2 is the one this replication added):

```
"$PY" code/capsel_draws.py --setting santander_xgb \
  --draw-arrays $E/outputs_capsel_draws_xgb --run2-arrays $E/outputs_capsel_draws_xgb_run2 \
  --prior-meta $E/outputs_matched_pair_xgb/unweighted/run_meta.json \
  --customer-ids $E/customer_ids/customer_ids_te.npz \
  --ref-weighted $E/outputs_matched_pair_xgb/weighted_mds2 --ref-twin $E/outputs_capsel_draws_xgb/unweighted_mds2 \
  --machine-code B --out artifacts/results/canonical/santander_xgb_capsel_draws.json
```

Instacart (workstation A; one computation, as the plan allows):

```
"$PY" code/capsel_draws.py --setting instacart \
  --draw-arrays $I/outputs_capsel_draws \
  --prior-meta $I/outputs_matched_pair/unweighted/run_meta.json \
  --ref-weighted $I/outputs_matched_pair/weighted_mds5 --ref-twin $I/outputs_matched_pair/unweighted_mds5 \
  --machine-code A --out artifacts/results/canonical/instacart_capsel_draws.json
```

Each run also writes `publications/shared/figures/tab_capsel_<setting>_body.tex`.

### 2a. Workstation A (Instacart): the full block

Workstation A has its own paths. `R` = its clone of the private repository (`C:\dev\odds-shift-slippage-dev`),
`PYA` = the Python of its training environment (`C:\dev\msc-thesis\.venv\Scripts\python.exe`), `I` as above.

```
cd $R
git fetch origin      # on workstation A the remote for the private repository is named origin, not dev (same URL)
git worktree add --detach C:/dev/capsel-analysis <the commit workstation B reports>   # a NEW worktree: the clone and the
cd C:/dev/capsel-analysis                                                         # training worktrees are left as they are
git status --porcelain --untracked-files=no                   # must print nothing; never commit or push from this machine
"$PYA" code/capsel_draws.py --setting instacart \
  --draw-arrays $I/outputs_capsel_draws \
  --prior-meta $I/outputs_matched_pair/unweighted/run_meta.json \
  --ref-weighted $I/outputs_matched_pair/weighted_mds5 --ref-twin $I/outputs_matched_pair/unweighted_mds5 \
  --machine-code A --out artifacts/results/canonical/instacart_capsel_draws.json
```

The author prefers not to touch workstation A before the analysis day (it holds the only copy of the Instacart draws), so
nothing is done there before T_a; the block above is the first thing run at T_a, before workstation B's two Santander
analyses, because the Instacart run time over 4,000 labels is the least known. No `--reference-only` rehearsal is made:
on 2026-09-19 the start-control wrapper already ran this script's `load` and `compare` on the full-data Instacart arms under
both protocols with the user bootstrap. Fallback if the fetch fails: the checker worktree of workstation A
(`C:\dev\capsel-check`, commit 508003e) holds a `code/capsel_draws.py` that differs from the released one in one line of
its usage text only (`git diff 508003e <commit> -- code/capsel_draws.py`); run the same command there and record the
commit difference in `prereg/deviations.md`.

Hand back through the Drive transfer folder, as LF text without a BOM: `instacart_capsel_draws.json`,
`publications/shared/figures/tab_capsel_instacart_body.tex` (without it the figure script builds Table S-D without
Instacart and says nothing), the console log, and the lines this run appended to workstation A's
`artifacts/results/capsel_invocations.log` (the log is per clone; workstation B appends them to its own log with a
note of their origin, so that the committed log shows every invocation).
Timing: the script has not yet run over Instacart's 4,000 labels. A `--reference-only` pass on workstation A before
T_a is allowed by the plan (a reference is not a draw), is logged like every invocation, and gives the run time.

### 2b. The second computation on workstation B (known hardware instability)

Run each Santander command twice and compare. Both runs must happen BEFORE section 3, because the figure script
rewrites the tracked `tab_capsel_body.tex` and the fill rewrites `main.tex`, after which the analysis refuses to run.
The result file and the per-setting table body are untracked, so they do not block a second run.

```
cp artifacts/results/canonical/santander_lgbm_capsel_draws.json ../run1_santander_lgbm.json     # after the first run
# ... the same command again, then:
"$PY" -c "import json; a=json.load(open('../run1_santander_lgbm.json')); b=json.load(open('artifacts/results/canonical/santander_lgbm_capsel_draws.json')); [r['_meta'].pop('generated_at', None) for r in (a, b)]; print('identical apart from the time stamp:', a == b)"
```

(the same two lines with `santander_xgb` for the second setting). Read the console lines of each run before using
its file: a wrong `--draw-arrays` path prints "arms missing" five times, writes a file whose category is
"incomplete" and still exits with code 0. Both invocations stay in the log.

### 2b-bis. The start control: is a W0 reading a result or a fault? (no extra computation, the result file only)

The body states the control's full-data reading: the twin leads the default-start arm by
$\nStartTwinGapTwoLgbmPoint$, leads the weighted-prior arm by $\nStartWzeroDeltaZeroTwoLgbmPoint$, and the
weighted-prior start gains $\nStartWzeroGainTwoLgbm$ on the default one, where $0.0156 - 0.0035 = 0.0121$ holds
exactly. If the registered draws return $\Delta_0$ about equal to $\Delta$, that is either a finding (the full-data
gain does not reproduce over draws - section 2i carries the sentence for it) or a fault (the W0 arm is the W arm).
These three checks separate the two, and all three read only the result file the analysis has just written.

1. Per draw, $\Delta_s - \Delta_{0,s}$ and the stored `W0_minus_W` must agree at the precision they are printed
   at. The analysis stores both readings per draw: `result["W0"][<protocol>][<s>]["N_minus_W0"]` and
   `["W0_minus_W"]`, and their summaries in `result["summary_W0"]`.
2. The two arms must be different arrays: in `inputs`, `weighted_mds<tag>_sub<s>` and
   `weighted_bfa0_mds<tag>_sub<s>` must carry different `content_sha256`.
3. If every draw has `W0_minus_W` about zero, or any of those hash pairs is identical, **stop**: that is a fault
   and not a result. Fill no start-control sentence, record it in `prereg/deviations.md` (the write needs the
   author's OK), and let the fill script decide the registered comparison with the control excluded, as section 5
   prescribes for a missing arm.

The registered construction makes an accidental fault unlikely but not impossible: W0 is the weighted arm with its
initial score at the weighted prior $\operatorname{logit}\pi_j + \ln w_j$, which is $0$ for this weight
(`prereg/PREREG_v2_capsel.md`, the W0 line of section 5), and the arms live in their own directory
`weighted_bfa0_mds<tag>_sub<s>`, which `code/capsel_draws.py` reads separately and omits when it is absent. The
check therefore catches a mis-trained or mis-copied arm, not the script.

One thing not to re-open: the layout proofs print the same range for $\Delta$ and $\Delta_0$ because the mock's
dummy table reuses one tuple per category (the R1 row of `make_outcome_packages.py`), and the cross in the mock's
Figure 3 overlaps the circle for the same reason. That coincidence is an artefact of the dummies, not a
measurement; the per-draw W0 macros do not exist before the analysis day.

### 2c. Per-draw slippage (descriptive, not registered; the script is fixed before T_a)

After the registered analysis of a setting (and, on workstation B, after its second computation agreed), run the
descriptive script. It was written, self-tested on the released full-data pair (it reproduces the published
slippage of -0.153206 at c = 2) and committed before T_a with no draw read; it refuses to run before T_a; it uses
the draws the registered result kept; it writes a new file and touches no registered file, and it is not logged in
`capsel_invocations.log`, which belongs to the registered script.

```
"$PY" code/capsel_draw_slippage.py --setting santander_lgbm --draw-arrays $E/outputs_capsel_draws   --registered-result artifacts/results/canonical/santander_lgbm_capsel_draws.json
"$PY" code/capsel_draw_slippage.py --setting santander_xgb --draw-arrays $E/outputs_capsel_draws_xgb   --registered-result artifacts/results/canonical/santander_xgb_capsel_draws.json
"$PY" code/capsel_draw_slippage.py --setting instacart --draw-arrays $I/outputs_capsel_draws   --registered-result artifacts/results/canonical/instacart_capsel_draws.json          # workstation A
```

Before the first of these on each machine, run the self-test of that setting (`--self-test --ref-weighted <full-data weighted arm at the selected cap> --ref-twin <its twin>`, the two `--ref-...` directories of section 2): it reads no draw and must print "self-test passed". Before T_a it was run for Santander LightGBM only, because the other two full-data twins lie in directories that were not to be opened.

Output: `artifacts/results/canonical/<setting>_draw_slippage.json` (per draw and per cap of the registered grid at
which both arms of the draw were trained, the selected cap flagged: promised shift, slippage, raw gap, and the
slippage of W0 where that arm was trained; per cap over the draws: minimum, median, maximum and the number of draws
with negative and with positive slippage; no interval, no category). The capped rows of Table 1 and the sentence
"slippage is negative in all capped Santander settings" are single full-data runs; these ranges are the variation
between training draws that the rehearsal reviews asked for, from arms that already exist.
Use: Supp. S8 gets one sentence and, if it fits, the three ranges in the table of slippage intervals; the body may
replace "single runs" by the range over draws where Section 3 quotes the capped Santander slippage, only if the
page allows it. Whatever the values are, they are reported: the decision to report them was made before T_a.
It answers the most frequent objection of the rehearsal reviews (single runs carry no training variation) only for
the selected caps and only across 90% draws of one training set; say exactly that. On workstation B run it twice
and compare the two files with `generated_at` removed, as in 2b. Record it under deviation C42 (j).

### 2d. The other top-K measures per draw (descriptive, not registered; the reading is fixed before T_a)

The registered analysis decides on MAP@7 and nothing here changes that. Its result file also holds, per draw and
for both calibrated arms, precision@7, recall@7, NDCG@7 and the recall@7 of the rare-label tercile, which no
registered rule reads. What is reported from them was fixed before T_a with no draw read, so that it cannot be chosen
after the values are seen: per setting and protocol, the per-draw difference twin minus weighted, its minimum, median
and maximum, the number of draws in which it is positive and negative, and the number of draws in which its sign
agrees with the sign of that draw's MAP@7 difference. Point differences only; no interval, test, category or margin.
Whatever the counts are, they are reported: one sentence in Section 6 if a line is free, otherwise in Supp. S8.

```
"$PY" code/capsel_secondary_metrics.py --registered-result artifacts/results/canonical/santander_lgbm_capsel_draws.json
"$PY" code/capsel_secondary_metrics.py --registered-result artifacts/results/canonical/santander_xgb_capsel_draws.json
"$PY" code/capsel_secondary_metrics.py --registered-result artifacts/results/canonical/instacart_capsel_draws.json
```

It reads the registered result file only, after the second computation of 2b agreed; it writes
`<setting>_draw_secondary_metrics.json`; `--self-test` reads nothing. Record it under deviation C42 (k).

### 2e. The body layers prepared before T_a (apply BEFORE step 1 of section 3; author's decision of 2026-09-22)

Prepared and tested on layout mocks with hypothetical outcomes and dummy numbers; no draw was read. They change no
result, number, registered sentence or Recipe step. What each piece was measured to do, and what was measured and
left out, is in `docs/audits/2026-09-21_assessment_and_prepared_revision.md` (sections 4 to 10). The scripts are kept
with the project records, outside the repository (folder `prepared_for_09-24`; SHA-256 prefixes: patch_body_b
c5f09f29, b2 a81ba683, b3 c9002248, b4 d9aef600, b5 d0684ca9, b6 b3b2d43f, patch_narrative 02ef566d (the roadmap correction C4' of 2026-09-22; e0bdfc68 was the version whose pointer read
"Sections 3 to 5"),
patch_significance 26e658e2 (the overclaim fix saved at 01:15 on 2026-09-22, twenty minutes after the prefix
5ccfdcd4 was written here; the replaced version no longer exists), patch_scope 210b65fd, make_fig_scope e80e8110, apply_fig2_per_label 80402a78, apply_layers.sh, audit_function.patch 6f0d7cec).

Order, in a fresh worktree of the commit of the day (the first script restores `main.tex`, so the layers come
before the fills, never after; the driver refuses a tree whose three target files are modified):

```
git worktree add --detach C:/dev/ecir27-layers <commit>
bash <prepared_for_09-24>/apply_layers.sh C:/dev/ecir27-layers "<b skips>" "<b3 skips>" "<b6 skips>" "<significance skips>"
```

The driver applies the scope layer last, with its skips `SC2 SC3 CAPIC`; pass a sixth argument to change them, or
set `SCOPE=off` to leave the layer out.

Two further decisions of 2026-09-22, to be applied on the day after the fills and measured on the filled layout:

* `patch_bodyback.py` returns three sentences of registered material to the body, about six lines in total: the five
  categories the registered rule chooses between (one line), what the registered tail-utility test compared and why
  its outcome is indeterminate (about five lines), and one clause in the Conclusion saying that scores fitted per
  label are compared across labels in a row, which is the failure a binary metric would not show (free there; on
  page 2 the same clause costs about twelve lines). Four readers given the body alone named the first two as the
  only registered material they could not reach without the supplement.
* Section 6 is split into the registered decision and the diagnostics, and the mechanism figure moves next to
  Theorem 1. Both are reorderings of existing text and cost no page, but both must be measured after the fills,
  because the registered sentences land in that section. The author's decision of 2026-09-22 is to apply the scope layer with exactly
those skips: the synthetic-study sentences and Theorem 1(c) as a pre-training check stay out (about four lines each),
and the Instacart panel is not restored to Figure 1 (about six lines, and a caption pointer to it costs 5.2).

Layers: the presentation revision (b to b5: Figure 2 per label, Figure 1 with its denominators, Table 1 grouped with
the direction in each row label, the answers to the recurring objections), the evidence that already existed (b6),
the narrative layer (directions in words, the example after Definition 1, one claim per sentence) and the
significance layer (the instrument, the matched-twin audit in three tiers, the two assumptions of practice) and the
scope layer (the 55 public learner cells inside Figure 1, the weighted arm shipped three ways, the rewritten
external-validity paragraph, the Santander panel alone in the ECIR build of Figure 1).
Start from the row of the outcome; the last line of the body re-breaks with every fill, so the final choice among
E5, E6, E7, E9 of b6 and G5 of the significance layer is made on the filled layout, and the body ends on page 12.

| outcome | b skips | b3 skips | b6 skips | Conclusion |
|---|---|---|---|---|
| the start control still trails | B3cut | R3 R3fig CUT2 CUT3b | E5 E6 E7 E9 | as is |
| the twin leads everywhere, control within | B3cut | the same + R5 | E5 E6 E7 E9 E3 E8 | as is |
| all within the margin | B3cut | the same + R5 | E5 E6 E7 E9 E3 E8 | as is |
| mixed | B3cut B3 | the same + R5 | E5 E6 E7 E9 E3 | short clause of the hand wording |
| the weight leads on Instacart | B3cut | the same + R5 | E5 E6 E7 E9 E3 E8 E1 | short clause of the hand wording |

With the scope layer these rows need E1 dropped as well (it buys one line); the mocks then end between 0.1 and 2.6
lines over page 12, most over on "mixed", and the rest has to be found on the filled layout. The S5 row reaches
0.1 only when E3 and E8 are skipped as well, that is with S1's b6 list; with the list printed above it lands 1.2
lines over (dry run of 2026-09-22). The b4 group PTR is not a reserve of lines: it ADDS about eight lines because
it reflows two pages, which is why it is deliberately not applied, so nothing is gained by applying it.

Layout: pages 2 to 4 sit on a cliff (one extra line there moves a float and costs about eleven lines at the end of
the body); only cuts on the last two pages buy a line at the end. After the layers: gates (`check_claims`,
`verify_numbers`, `check_release_safety`), then section 3 on the same tree, then take the diff of that tree into
the main tree with `git diff --binary | git apply` (commits are made in the main tree only).

`audit_function.patch` (the library's `audit()` and `python -m oddslip.audit <twin dir> <weighted dir>`; 19 tests;
on the released selected-cap pair it returns twin minus weighted +0.0156 and 18 labels beyond the step budget) goes
in with the same source commit: `git apply audit_function.patch`, `pytest tests`, a row in `src/oddslip/README.md`.
It travels with the anonymous mirror: the exporter ships the package under its neutral name, so the new module needs no
extra rule; run the mirror's leak scan after adding it, as for every refresh.

Record on the day: one new deviation row for the body layers and the library function (what changed, that nothing
registered changed, where the measurements are); writing it needs the author's OK like every write to `prereg/`.

### 2e-bis. The roadmap correction of 2026-09-22 (approval C4')

Group N2 of `patch_narrative.py` pointed the Introduction's second question - whether a trained weighted ranker
realizes the shift under its start rule and step budget - at Sections 3 to 5. Section 5 answers what a post-hoc map
can recover (Proposition 2, and the per-label calibration that changes the order across labels), which is what
makes the third question's protocol necessary; it does not answer the realization question. The pointer now reads
"Sections 3 and 4" for the second question and "Sections 5 and 6" for the third. A wrong pointer corrected, no new
claim, printed length unchanged; manifest revision 6, stamped before T_a. Measured after the change: `check_rows.sh`
passes twice, the body ends on page 12 in all five rows, and the three gates return identical output in both rounds.

An external review of 2026-09-22 proposed eleven further body changes; the author adopted this one for the pre-freeze
window and scheduled the structural items (the start paragraph of Section 6 first) for 2026-09-25 to 10-02, because
the prepared chain holds about 160 exact-text anchors across every region those items touch and the body is exactly
full. Rejected on the record: replacing Figure 1 with a concept figure (two measured tests this week lost readers),
a new venue-fit paragraph in Section 1, promoting the external-validity material (the scope layer already did it),
moving the evidence-tier labels out of the body, and downgrading the name "matched-twin audit".

### 2f. What the dry run of 2026-09-22 established (before T_a; no draw was read)

The whole chain was run once in an isolated worktree of f31e005 on mock outcomes with dummy numbers, and the three
gates were run twice on the result. Records, tools and reference builds: project records folder
`dryrun_2026-09-22` (README, LADDER.txt, four builds, `ladder.sh`, `spill.py`, the two rounds of each gate).

* `apply_layers.sh` applies the whole stack and refuses a tree whose three target files are modified, as designed.
  The recovery is `git checkout --` of `publications/ecir/main.tex`, `publications/shared/make_fig1.py`,
  `make_fig_mechanism.py`, `make_tables.py`, `publications/shared/figures/numbers.tex`, plus
  `rm publications/shared/make_fig_scope.py`.
* `check_claims`, `verify_numbers` and `check_release_safety` gave byte-identical output in both rounds on the
  layered tree (8 claims hold; no hand-typed numbers, all macros defined; 0 matches across 382 files). The build
  with `ALLOW_URL_PLACEHOLDER=1` fails while any outcome placeholder is in and names each one, as C42 (b) records.
* `patch_bodyback.py` aborted in every row that keeps E8, because that group rewrites the phrase its BB1 anchor
  matched. The anchor was corrected the same day (it now starts after the margin phrase and is unique with and
  without E8; the sentence in the paper is unchanged), the canonical copy was replaced, and manifest revision 2
  was stamped (records folder `timestamps_2026-09-22b`). BB2 and BB3 were never affected.
* Two options recorded elsewhere are gone: `cutA` of the outcome mocks no longer matches anything once b6's CUTE
  group and the narrative layer have rewritten that sentence, and `G5` of the significance layer is inert under the
  scope layer (its target paragraph is rewritten; the group is optional, so skipping it changes nothing).
* Line budget on mock fills, counted as body lines landing on page 13 (the packages' "lines over page 12" is
  quantised, because the Conclusion block moves whole): S5 with the layers 4 lines, with `patch_bodyback` as well
  **8 lines**; the mixed row 6 and **12 lines**. `patch_bodyback` therefore costs about four lines, not six (BB1
  about two, BB2 none, BB3 about two). Once it is in, skipping E3, E8, `cutB` or `shortcon` buys nothing at the end
  of the body, and the scope layer is worth about four lines in the other direction (its `FIG1S` pays for the
  strip). What pays for the remaining lines has to be prepared before T_a, in Sections 5 to 6 or the Conclusion;
  none of the prepared groups reaches that far.

### 2g. The late cuts, decided on 2026-09-22 (author's decision (A)), applied after `patch_bodyback.py`

`patch_latecut.py` in the prepared folder, then the scope skips become `"SC2 SC3 CAPIC SC4"`. Measured twice on the
layout mocks: with the layers, the full `patch_bodyback.py` (BB1 BB2 BB3), these cuts and SC4 switched off, the body
ends on page 12 in **all five** outcome rows, and the three gates pass twice with identical output. Nothing
registered, no number and no Recipe step changes; the material that leaves the body is already in the supplement.

```
bash <prepared_for_09-24>/apply_layers.sh <tree> "<b skips>" "<b3 skips>" "<b6 skips>" "<sig skips>" "SC2 SC3 CAPIC SC4"
python <prepared_for_09-24>/patch_bodyback.py <tree>
python <prepared_for_09-24>/patch_latecut.py <tree>
```

| group | what leaves or changes | measured on the mocks |
|---|---|---|
| W1-W4 | wording only, in Related Work, Limitations and the Conclusion | nothing at the end of the body |
| C1 | the post-hoc calibration sentence, with its nine citations | 2 lines |
| C2 | the metasearch preamble; the three normalization numbers stay in the body | 1 line |
| C3 | the seed-stability clause of "Scope of the decision" | 1 line, and only where b6's E3 is applied |
| C4 | the cost-sensitive and decoupled-training sentence, with its eight citations | 2 lines |
| SC4 off | one clause of the scope layer, on what the twin costs | the 4 lines that decide it |

The alternative that also fits is to keep SC4 and drop BB3; the author chose to keep all three returned sentences.
Two warnings from the dry run: wording compression and the height of the scope strip buy nothing at the end,
because the Conclusion block moves whole; and three anchors exist in some outcome rows only (b's B3 carries the
IR-normalization numbers into the body, b6's E3 the seed-stability clause, b6's E8 the margin parenthesis), so
**run `check_rows.sh` after any change to any patch** — it applies the layers, `patch_bodyback.py` and
`patch_latecut.py` in each of the five rows and reports whether every anchor still matches.

Prepared-folder manifests, stamped before T_a: revision 1 `timestamps_2026-09-22`, revision 2 (the BB1 fix)
`timestamps_2026-09-22b`, revision 3 (these cuts) `timestamps_2026-09-22c`.

### 2h. The corrections of the adversarial audit, and the row-by-row page fit (approvals U-A, U-B of 2026-09-22)

An adversarial regression audit of the prepared chain against the primary sources (the plan, the supplement, the
macro definitions, the frozen hand wording, `check_claims.py`) found nine faults that the layers or the late cuts
had introduced, each verified before it was fixed. `patch_fixes.py` in the prepared folder applies the corrections
last in the chain; `patch_bodyback.py` carries BB2 in the supplement's own wording. Nothing registered, no number
and no Recipe step changes.

* Group R2 of `patch_body_b3.py` put a body sentence calling Experiment B "a registered secondary". The frozen
  hand wording of 2026-09-21 (section 4) makes Experiment B DESCRIPTIVE and says to print no sentence about it in
  the body; PREREG_v2 section 5 registers the selected cap only. F1 removes the clause.
* "The replication" had come to absorb the six uncapped Santander draws, the Instacart draws and the MLP seeds,
  which are descriptive. F3 separates them again.
* BB2 said the tail-utility leads "stayed inside the plan's margin". PREREG_v1's G3a is decided on P@7 and PSP@7
  with its own margin, and the supplement says only "not shown beyond the registered margin", which is what BB2
  now says; claiming equivalence there overstated the registration.
* The `Unsigned` macro wrapped four interval-valued macros, so the PDF printed "0.0121 [+0.0112, +0.0130]": the
  point value without its sign beside an interval that kept its signs. F7 unwraps those four; the direction stays
  in the prose.
* The Conclusion had lost "on Instacart the twin still leads", which generalizes a Santander reading (F8); the
  scope layer had dropped the result "the documented weight halves MAP@K in 8 of 55 learner cells" (F9); a
  supplement pointer to Santander features resolved to nothing (F4); an antecedent was lost with the metasearch
  preamble (F5); and a percentage and an absolute MAP@7 value were joined as complements on Instacart (F6).
* The two sentences the late cuts removed carried 17 citation keys, and 13 reference entries left with them. The
  call is "LNCS, 12 pages plus references", so those entries cost no body page: F5, FBL and FC put every key back
  (47 entries), FBL as a clause on the sentence already there.

Chain and the row's own skips (measured twice on the mocks; the body ends on page 12 in every row, and the three
gates pass twice with identical output):

```
bash <prepared>/apply_layers.sh <tree> "<b>" "<b3>" "<b6>" "<sig>" "SC2 SC3 CAPIC SC4"
python <prepared>/patch_bodyback.py <tree> BB3          # S4: BB3 BB1
python <prepared>/patch_latecut.py <tree>
python <prepared>/patch_fixes.py <tree> FB              # FB is the long citation clause; FBL is what was measured
bash <prepared>/check_rows.sh                           # after ANY change to any patch
```

| outcome row | extra skips beyond the above | page |
|---|---|---|
| the start control still trails (S5) | none | 12 |
| all within the margin (S2) | none | 12 |
| the twin leads everywhere (S1) | significance `G6` | 12 |
| mixed (S3) | significance `G6` | 12 |
| the weight leads on Instacart (S4) | significance `G6`; body-back `BB3 BB1` | 12 |

Reserves measured: `G6` (the audit's name in Section 6's heading and in the Recipe) 2 lines, `BB3` 2, `F9` 1, and
the lean citation form `FBL` about 1.7 against `FB`. `TIERTRIM` buys nothing, and b3's `CUT2`/`CUT3b` cannot be
applied at all: they rewrite the sentence b6's `E4` needs, which then aborts. Two sentences stay outcome-dependent
and are decided on the day under section 3d: F8's Instacart clause (true of the full-data runs in every outcome,
but it sits beside the registered verdict) and the reading of the weighted-prior start against the registered
draws.

### 2i. The two outcome-dependent sentences of step 3d, per category (author's ruling of 2026-09-22: APPROVED as written)

`patch_startrec.py <tree> <R1|R2|R3|R4|R5|incomplete>` in the prepared folder (manifest revision 5, stamped before
T_a) writes them, after the fills and after `patch_fixes.py`. The author approved this wording on 2026-09-22, so on
the day the category is passed to the script and nothing is re-worded; what is applied is recorded under deviation
C41 (d). A sentence is changed only if it turns out to be false for the categories obtained, as section 3a requires.

Why they are needed. The body prints the start control's full-data reading twice, in Section 6 ("the twin leads by
..., inside the margin; W0 gains ... on W") and in the Conclusion ("the weighted-prior start covers most of that
lead"), and both are single runs, while the registered control is decided on repeated draws. A reader of the S5
layout proof took the two readings as a contradiction the paper never confronts, and the frozen hand wording of
2026-09-21 (section 3) names exactly these two sentences as the ones to decide on the day.

* Section 6: the bare pointer to the per-draw figure becomes the draws' reading in the category's own words.
  R1 and R4 "and the twin led it in every draw of the control"; R3 "and the two stayed inside the registered
  margin in every draw of the control"; R2 "and W0 led its twin in every draw of the control"; R5 "and the
  direction depended on the draw in the control"; incomplete "and the control's draws did not resolve the
  direction". The clause says "the control", because the start control is registered for the Santander LightGBM
  pair alone.
* The Conclusion: "though **on the full data** the Instacart twin still leads (single runs)", so a single-run
  reading cannot be taken for the registered verdict.

No causal wording about the start (C41 (i)), no new number, no registered sentence changed. Page fit measured, and
twice for the R1 row: the body ends on page 12 in every row - S5 with no extra skip, S1, S2 and S3 with the
significance group `G6`, S4 with `G6` and body-back `BB3 BB1`; the reference list holds 47 entries and the three
gates return identical output in both rounds.

## 3. Paper

1. `python publications/shared/make_fig_capsel.py` — writes `figures/fig3_capsel_ecir.pdf`; the float in
   `main.tex` picks it up automatically.
2. Nothing to edit for Supp. Table S-D: each analysis writes `figures/tab_capsel_<setting>_body.tex`, and the figure script merges them into `figures/tab_capsel_body.tex`, which the supplement already includes.
3. `python code/fill_case_sentences.py --dry-run`, read the sentences it chose, then run it without the flag.
   It selects among the sentences fixed on 2026-09-18 by the category each JSON reports and writes them into
   `main.tex`; every number in them is a `\nCapsel...` macro.
   The abstract is frozen on EasyChair since 2026-09-21 and states no outcome ("whose outcome the paper reports");
   no result sentence is added to it unless the author decides so and EasyChair still accepts the edit.
3a. The cross-setting sentences (Recipe verdict, Conclusion verdict, the title of Figure 3): plan section 10 allows a
   statement "across the three settings" only if all three share a category and forbids "at least one setting".
   The fill script (not to be modified) does not follow that for every combination: compare what `--dry-run` prints
   with `docs/ecir_capsel_hand_wording.md`, which is fixed before T_a, and where they differ write the sentence of
   that document by hand and record it under deviation C41 (d).
3b. `python code/apply_section11_qualifier.py --dry-run`, then without the flag: it appends the registered section-11
   qualification to the Recipe (2) verdict when Delta0 is R2 or R3 while Delta is R1 or R4, and changes nothing otherwise.
3c. The bootstrap count of the registered analysis: replace `\nbootB` by `\nCapselBootB` in the caption of Figure 3
   (`main.tex`) and in the Table S-D paragraph (`supplement_extra.tex`), once `make_tables.py` defines it from the new files.
3d. Sentences of the body that depend on the outcome and are NOT touched by the fill (decide each against the
   categories, record the change): Contribution 3's last sentence; Section 6 "the twin's full-data lead is ..., inside
   the margin (per draw: ...)"; the Conclusion's "covers most of the twin's calibrated lead" and "on Instacart the
   twin still leads". The mixed case is one line over on page 12: the reserve cuts are in
   `docs/handoff_2026-09-20_presentation_revision.md`.
4. New macros (from the new JSONs only) via `publications/shared/make_tables.py`; v0.4.1 macros stay unchanged. The
   script continues past a missing result file: require all three settings in its output and "3 blocks" from the
   figure script.
5. Build with `ALLOW_URL_PLACEHOLDER=1 bash publications/ecir/make_ecir.sh` until the mirror URL is issued (about
   2026-10-01): that switch excuses only the XXXX slug, and the build still fails while any outcome placeholder or
   `[CAPSEL-TABLE]` remains (deviation C42 (b)). `ALLOW_PLACEHOLDER` must NOT be set.

## 4. Commit order (the manifest last)

result JSONs and table bodies → `make_tables` → `verify_numbers.py` → `check_release_safety.py` →
`check_result_provenance.py` (it scopes the keys of the three replication files by file name, deviation C42 (a)) →
`build_primary_arrays.py --check` → `pytest tests` → `scripts/check_claims.py` → the build of section 3.5 →
`export_public_release.py` alone, as its own step → source commit → rebuild → a separate commit for
`publications/ecir/submission/SHA256SUMS.txt` → push to the PRIVATE remote only (the pre-push hook refuses the
public one). JSON from EB must be LF with no BOM before it is committed.
The cutoff (2026-09-24 14:59:59 UTC = 23:59:59 JST) is recorded in each result (`after_cutoff`) but nothing enforces
it: finish the three analyses before it and say so in the commit message.

## 5. If something is off

- A draw is missing or its two computations differ: the category carries `(n = k)`; record it in
  `prereg/deviations.md`. Do not retrain after the cutoff (2026-09-24 14:59:59 UTC).
- The secondary protocol points the other way: print the caveat sentence of the plan, keep the primary category.
- The rule returns R2 or R5: use the matching case sentences; do not soften the registered wording, and update
  Recipe (2) through the mapping in plan section 11.
