# ECIR 2027 Full Paper — working record (branch `ecir27`)

Started 2026-09-12 from `main` = `4301866` (the arXiv v1 text, tag `v0.4.1` = `5ca000f`, frozen).
Deadlines: abstract 2026-09-21 23:59 GMT, paper 2026-10-05 23:59 GMT, notification 2026-12-07.
EasyChair `ecir27`, track "Full Paper Track". LNCS, 12 pages plus references, appendices inside the 12,
double-anonymous; the arXiv preprint may exist but is not cited.

## Rules

- `ecir27` is not pushed to the public `origin` before the notification; backup and CI run on the private
  remote `dev` (`souldrive7/odds-shift-slippage-dev`).
- New numbers live in **new** result files under `artifacts/results/canonical/`. Every file tracked at
  `v0.4.1` under `publications/shared/figures/` stays byte-identical; new macros are appended. Check:
  `git diff v0.4.1 --numstat -- publications/shared/figures/numbers.tex` shows 0 deletions
  (`publications/ecir/make_ecir.sh` runs it).
- Numbers frozen and version bumped to 0.5.0 on 2026-09-13 (all six experiments in); `date-released` in
  CITATION.cff stays the v0.4.1 date until a v0.5.0 record exists; no tag, release, Zenodo record or arXiv v2
  before 2026-12-07. At the v0.5.0 release: `date-released`, the v0.5.0 DOI in `identifiers`, `message` by
  arXiv id, `preferred-citation` as the ECIR paper once its DOI exists.
- The university GPU pod is used only after asking; nothing in this plan needs it.

## Experiments (new result files)

| # | Part / script | Result file | Answers | Status |
|---|---|---|---|---|
| E1 | `run_experiment.py --part metrics` (santander, instacart, santander_mlp, instacart_mlp) | `<dataset>_metrics.json` | P@7 / R@7 / NDCG@7 beside MAP@7 on every rung; deployment protocol; paired bootstrap | running |
| E1b | `--part mulan_metrics` | `mulan_metrics.json` | the same on the MULAN cells (retrained, drift vs the canonical MAP recorded) | running |
| E2 | `--part ptopfreq --dataset instacart --processed-dir <processed>` | `instacart_ptopfreq.json` | personal-frequency baselines (count / recency / popularity fallback) vs popularity and the model rungs | running |
| E3 | `--part mulan_tau_wide` | `mulan_tau_select_wide.json` | the selection rule on tau in {0,1,2,5,10,20,50,100}; the narrow-grid pick from the same OOF scores | running |
| E4 | `instacart_train/train_matched_pair.py --configs unweighted_mds0.3,unweighted_mds1,unweighted_mds5` then `capsweep_twins.py --dataset instacart --sidecar` | `instacart_capsweep_twins.json` | capped unweighted twins on Instacart (cap vs weight on both datasets) | training queued (night) |
| E5 | `santander_train/train_matched_pair_xgb.py` (10 configs) then `--dataset santander_xgb --part ladder/whatif/capsweep/tie/bootstrap/deploy/metrics` | `santander_xgb_*.json` | a second boosting library: step budget, ladder, inversion regime | training |
| E6 | `santander_train/train_matched_pair.py --features-cache … --save-margins` then `--dataset santander_margin --part margin` | `santander_margin.json` | float32 probability vs float64 vs raw margin: saturation, ties resolved, recovery (second-machine pair) | training |

Rejected after review of the Copilot/Gemini prompt (2026-09-12): tmc2007 / Corel16k (22 / 153 labels, no
scale beyond delicious 983), extra LightGBM seeds (deterministic without subsampling; the three train-row
draws exist), "universal mathematical limit" wording for float32 saturation, a serialization round-trip
control (npz is lossless; E6 covers p32 / p64 / margin). The global-popularity baseline and the
weight-magnitude sweep already exist in the paper.

## Arrays

Transferred from the training host through the shared transfer folder on 2026-09-12 (09:46–09:51) and
verified by `scripts/receive_arrays.py` (SHA-256 against `_meta.inputs`): the canonical Santander
`weighted`, the seven Instacart LightGBM arrays, the four MLP `predictions.npz` and the four all-product
MLP `.npy` memmaps. Three small `run_meta.json` files were still 0 bytes in the transfer folder (sync not
finished); the receiver skips 0-byte sources and the local copies are kept.

## Schedule

| Date | Milestone |
|---|---|
| 09-13–14 | EasyChair abstract registration (current abstract; `publications/ecir/submission/`) |
| 09-13–15 | overnight trainings (E4, E5, E6); arrays verified |
| 09-15–18 | E1 on all four datasets, E4 twins, E5 parts, E6 part; `make_tables.py` additions; ledger and docs |
| 09-21–25 | text integration on 12 body pages; supplement tables |
| **09-26** | numbers freeze; version 0.5.0 |
| 09-13 (done early) | two audit rounds (`docs/audit_response_ecir_2026-09.md`: round 1 Codex/R1/R2/AC, round 2 R3 stale/R4 recomputation/R5 references-mirror); a third round with fresh remits before 10-01 |
| 10-01 | anonymous mirror (separate scrubbed private repo → anonymous.4open.science); `\anonurl` set. `scripts/export_anonymous_mirror.py` (written 2026-09-13, tested: 185 of 227 tracked files + 2 PDFs, 188 manifest entries, scan clean, `verify_numbers.py` and `pytest` pass inside the mirror) implements the ALLOWLIST below, never a blocklist (audit round 2, R5): code/, src/, tests/, requirements.txt, README.md (lines 5-9 byline/ORCID/affiliation, the "Canonical (arXiv)" rows at 26 and 196, and 278-286 DOIs/CITATION/"the author" scrubbed; "arXiv" -> "first release"), DATA.md and REPRODUCE.md ("arXiv release/upload" -> "first release"), code/README.md, src/oddslip/README.md (never publications/README.md: its grep line spells the surname, affiliation, handle and ORCID prefix), publications/shared/{make_tables.py,verify_numbers.py,tex2txt.py,figures/*}, publications/ecir/{main,supplement}.pdf, the 52 run_meta.json, data/PRIMARY_ARRAYS.sha256, data/instacart/SHA256SUMS_raw.txt, artifacts/results/canonical/*.json, LICENSE with "Copyright (c) 2026 The Authors". Never: pyproject.toml, CITATION.cff, .zenodo.json, docs/, RELEASE_CHECKLIST.md, scripts/, .github/, publications/{arxiv,full-paper}/, publications/ecir/*.py and make_ecir.sh, .git. Then run the identity grep (goto, akifumi, shiga, souldrive7, s6025131, 0009-0004, 10.5281, 8069900, arxiv, anthropic, claude, codex, msc-thesis) over the WHOLE mirror tree; build the PDFs with SOURCE_DATE_EPOCH so the creation date is UTC |
| 10-02 | final `make_ecir.sh`; `submission/` frozen |
| **10-03** | EasyChair upload (PDF only) |

## Record

- 2026-09-12: branch, private dev remote, code for E1–E6, `make_ecir.sh` (all checks green with the
  placeholder), `make_abstract.py` (abstract 1,985 characters, 7 keywords). Submission copies:
  `submission/ecir27_full_2026-09-12.pdf` (16 pages, body to page 12) sha256 `bfbaa347…`,
  `submission/ecir27_supplement_2026-09-12.pdf` (9 pages) sha256 `e4b61e95…`.
- 2026-09-12 E2 result (`instacart_ptopfreq.json`, te split): P-TopFreq with recency tie-break and popularity fallback
  scores MAP@7 0.303 / NDCG@7 0.416, above the LightGBM unweighted raw (0.131) and the weighted+repaired (0.225)
  rungs; popularity 0.056. 6.1% of test rows have fewer than 7 previously bought label products; 63.6% of positive
  cells are repeats. Consequence for the text: the Instacart learners sit below the next-basket repeat baseline
  (they hold prod_cnt as a feature but do not exploit it with 60 trees over 4,000 labels); the matched-pair claims
  are within-pair and unaffected, and the Limitations must say so.
- 2026-09-12 E6 result (santander_margin.json, retrained pair, te split): the stored float32 probability leaves 17.6%
  of the weighted model's cells at 1.0 (89.3% of rows hold two or more); the raw margin orders every one of them
  (100% of tied cells resolved, max margin 4.7e8 nat) but ranking by the margin does not help (0.101 vs 0.111): the
  order it keeps is the cross-label scale of the weight. Per-label isotonic on the margin reaches 0.802 against
  0.785 on the probability, 0.006 below this pair's unweighted raw 0.808. Wording: representation and pipeline,
  not a limit of the learner; the margin pays only through the per-label map.
- 2026-09-12 E1 result (santander_metrics.json): the repaired weighted booster equals the unweighted raw on P@7
  (0.175 vs 0.175) and R@7 (0.972 vs 0.969) and trails it on MAP@7 (0.784 vs 0.808) and NDCG@7 (0.833 vs 0.850):
  membership of the top 7 is recovered, order is not. Sign agreement across the four metrics therefore fails for
  that one difference and the text must say so rather than claim uniform agreement.
- 2026-09-12 E5 finding: XGBoost 3.2 clamps base_score to [1e-6, 1-1e-6] (probed directly); on Santander two
  labels (1 and 3 training positives) have pi below 1e-6 and would start 2.1 nat above their log-prevalence.
  Relative to that effective intercept every capped configuration met the budget exactly (max |F-F0| = T*eta*c
  on all 24 labels). The pair was retrained with the intercept as a per-row base margin (exact logit(pi)) into
  outputs_matched_pair_xgb2; the first run is kept only until the second is verified.
- 2026-09-12 E5 (xgb2, base margin): every capped XGBoost configuration meets the budget on all 24 labels
  (max |F-F0| = T*eta*c exactly at c <= 2, 13.6 of 15 at c = 5, 11.3 of 15 for the unweighted twin at c = 5).
- 2026-09-12 E1b (mulan_metrics.json): 110 cells retrained; max MAP drift against the canonical dose-response
  file 0.002; the collapse (raw w=r below half of raw w=1) counts 8 cells under MAP and 7 under NDCG; delicious
  and Corel5k collapse and are repaired under P@7 and NDCG@7 as under MAP@7.
- 2026-09-12 E3 result (mulan_tau_select_wide.json, 3.8 h): on tau in {0,1,2,5,10,20,50,100} the rule picks per-label
  in 47 of 110 cells, 19 of them above 10 and none at 100; 19 cells change against the narrow grid re-read from the
  same OOF scores (14 better, 5 worse on test, mean gain 0.000); selection more than 0.01 below raw in 7 cells (6 on
  the narrow grid); no default-LightGBM w=1 dataset hurt with a CI excluding zero. The narrow re-pick equals the
  canonical pick in 108 of 110 cells (retrain drift). Limitations sentence on the grid boundary can go.
- 2026-09-12 E5 results (santander_xgb_*.json, base-margin pair; the clamped first run is kept as
  outputs_matched_pair_xgb_clamped and enters no result): weighted raw 0.133, unweighted 0.808, odds share 22%,
  per-label repair 0.784 (ceiling 0.786), 14.1% of cells at 1.0, inversion 0.173; every cap within budget with no
  saturation; the inversion pays only at c=5 (0.718 to 0.805); the capped unweighted twins are level at c=5
  (0.828 vs 0.828) and ahead at c=1 and c=0.3. XGBoost repeats the LightGBM ladder almost number for number.
- 2026-09-13 E1 Instacart (instacart_metrics.json 4,393 s; instacart_mlp_metrics.json 2,256 s): every headline difference
  keeps its sign under P/R/NDCG@7 on both learners; the repaired weighted booster is above the unweighted raw model on
  all four metrics (NDCG@7 0.328 vs 0.221), the unweighted model also gains from the calibrator (0.358).
- 2026-09-13 process note: TaskStop kills only the wrapper shell; pipeline_night.sh and pipeline3.sh kept running and
  pipeline3 started a duplicate Instacart metrics run; both were killed by PID. Chain A (twins training) is the only
  Instacart job left.
- 2026-09-13 main text integrated (publications/ecir/main.tex): P/R/NDCG clause in Contribution 3, the raw-margin
  sentence in Data, the repeat-purchase baseline in the Instacart paragraph, the XGBoost pair in a "Three learners"
  paragraph, the wide tau grid in Section 4, Recipe (2) reworded, Limitations rewritten (twins/metrics sentence
  gone, three learners, retrained pairs), Conclusion names two boosting libraries. Offsetting cuts: figure widths
  (.58/.36/.58), tighter float and caption skips, one Related-Work sentence (its four next-basket citations moved
  to the Data paragraph), the draws sentence (kept in Fig. 1 caption and Limitations), one Intro positioning
  sentence, the MULAN scale sentence, one abstract clause. Body ends on page 12; make_ecir.sh all green with the
  placeholder. The abstract changed by one clause (1,937 chars): update it on EasyChair at the paper upload.
  Still to add when the Instacart twins land: one clause in Contribution 2 / the cap-sweep paragraph.
- 2026-09-13 E4 result (instacart_capsweep_twins.json; training 03:44 / 06:48 / 09:53, about 3 h per cap at 8 workers;
  twins 777 s): at every cap the unweighted twin beats the calibrated capped weighted arm (per-label iso 0.202 vs
  0.075 at c=0.3, 0.259 vs 0.132 at c=1, 0.289 vs 0.253 at c=5); no twin cell saturates; retrain_check: the
  canonical Instacart weighted/unweighted arrays are identical to the local ones. "The cap, not the weight" now
  holds on both datasets and both libraries.
- EasyChair: Submission 75 (Full papers track), registered 2026-09-12 11:17 EasyChair time with the then-current abstract, no PDF; topics: Machine Learning and LLMs for IR, Recommender systems; student paper yes; the GenAI question is a radio button ("GenAI use" chosen, no text field); it matches the camera-ready sentence (Claude and Codex as coding, language-editing and manuscript-review tools; all content by the author), which the review PDF omits. GPUs: no at registration (all trainers CPU-only then); CHANGE TO YES at the 10-03 upload (the MLP seed replications 43/44 were trained with --device cuda on the pod). Abstract on EasyChair is the 09-12 text; replace it at the upload.
- 2026-09-13 audit round 2 applied (commit after 8a31756): mirror allowlist, ceiling-formatted bounds after "within" (drift 0.003, XGBoost gap 0.003), |twin gap| macros, residue wording, S7 caption without "canonical", online-supplement wording everywhere, run_meta counts 52/37, repository documents brought current (paths, numbering, build instructions, file lists). Body still on page 12.
- 2026-09-13 round 3 (ChatGPT zero-based audit, 77/100, + the author's legibility finding): the main-text figures were
  rendered at 2.0-3.6 pt (arXiv two-column figures scaled to .33-.55 of the LNCS text width). New ECIR variants
  (`make_fig*.py --ecir`, new files only): Fig. 1 = the decomposition alone at text width, Fig. 2 = step budget (A)
  beside the inversion regime (B), Fig. 3 at text width; 6.9-7.8 pt at print size. Wording: priority claim scoped to
  cross-label top-K under label-specific weights; Prop. 2's last sentence is about b_j, not a pointwise bound, with a
  two-line proof sketch; "fallback decides the sign" -> "decides between dead-label takeover and repair" (3 places);
  Contribution 3 heading names its failure cases; intervals "resample rows with the trained models fixed";
  Instacart scope (fixed, capacity-limited learners) in Limitations and Conclusion. Offsetting cuts kept the body on
  page 12 (main 15 pages). Open decisions for the author: a tuned Instacart pair above P-TopFreq; Qwen/gpt-oss
  auditors on the university pod.
- 2026-09-13 round 4 (Codex + R1 consistency + R2 IR reviewer + AC compliance/mirror): the body text had been set in
  bitmap Type 3 fonts ([T1]{fontenc} without cm-super) -> cm-super installed, make_ecir.sh now fails on Type 3 text
  fonts; the Conclusion no longer extends the "minor part" claim to the MLP pairs (98%/113%); paired row-bootstrap
  intervals for every capped twin (code/twins_bootstrap.py, three new result files, Supp. Table S27: Santander twin
  ahead at c=0.3/0.7/1/2, tie at 5; Instacart 3 of 3 ahead; XGBoost 2 of 3, tie at 5); RQ1-RQ3, the recommender
  bridge (Hu 2008, Abdollahpouri 2017), Steck 2018 + Sato 2024 for "calibration", NDCG@7 in the body, the
  repeat-purchase row in Table 1 and reference ticks in Fig. 1, Limitations as a defence from the paper's own controls;
  Lemma 1 / Cor. 2 restated to what S9 proves. Body on page 12, main 15 pages. Record: audit_response round 4.
- 2026-09-14 (23:30) AUDIT ROUND 9 (readability at print size): one Claude reviewer read every body page as an image;
  three Claude agents fixed Figures 1, 3 and S1 in git worktrees (ECIR-only changes, printed heights unchanged), merged
  after review. Text: the four number-dense sentences split, Table 1 caption leads with its claim and the ceiling row
  sits under the bold row, one vocabulary, pi-hat defined (round 7 had refuted that wrongly), Conclusion rewritten.
  Figure 3's ECIR caption had described a segment the code did not draw; the arXiv caption does not describe it.
  Body on page 12. Record: audit_response round 9.
- 2026-09-14 (21:30) FORCED REBOOT recovered: seven generated table bodies (tab_capsweep_instacart_twins, tab_capsweep_santander_xgb,
  tab_ladder_tuned, tab_ladder_xgb, tab_margin, tab_metrics_compact, tab_tuned_curve) were NUL-filled at their old length
  (write in progress at the crash) and were restored from HEAD; supplement.log likewise; all scripts parsed; a scan of every
  text/build file found no other NUL damage. FIGURE 2 LEGIBILITY (author request): both panels had been placed at 0.89 and
  0.93 of natural size, so 7.5 pt type printed at 6.7-7.0 pt and panel A cap labels collided. Now: both panels designed at
  8.3 pt and placed at the same 0.90 scale (7.5 pt printed), equal printed height (139 pt); panel A labels 4 of its 6 caps;
  panel B legend inside, x label on two lines, in-plot notes trimmed, and the caption carries the dashed line, the shaded
  band and the saturation shares. The larger type is scoped to panel A, so Figure 1 is byte-identical to its approved
  version, and every change is ECIR-only (the arXiv figure scripts produce what they did). make_ecir.sh now repeats
  pdflatex until the labels settle (a fourth pass was needed).
- 2026-09-14 (16:45) CI had been RED since 2026-09-13 18:53 and nobody noticed: `export_public_release.py --check`
  reported 'SHA256SUMS.txt is stale'. Two causes, both fixed (commits 2215182, 527080e): the manifest had not been
  regenerated since the ECIR revision began, and audit_public_surface.py carried one CRLF in the working tree while
  .gitattributes normalises to LF, so the manifest (which hashes working-tree bytes) matched locally and not on a
  Linux checkout. All four CI jobs green at run 34819073136. Watch this after every push.
- 2026-09-14 (16:50) arXiv v1 CHECK (author's question): the submitted MAIN pdf is intact (all four figures).
  The defect is in the ancillary file only: ./anc/supplement.pdf inside publications/arxiv/arxiv_upload.tar.gz is
  byte-identical to publications/arxiv/supplement.pdf (sha256 8c2b36fd...), 9 pages, zero form XObjects, and the
  caption text is absent, while main.pdf page 5 cites 'Supplement Fig. S1'. Fix at v2: publications/arxiv/supplement.tex
  line 88, [H] -> [t].
- 2026-09-14 (19:30) round 8 second half (copy-editing, notation, bibliography, LNCS source): the reference list
  printed 'Xgboost', 'Lightgbm' and 'Mulan: A java library' because splncs04 sentence-cases titles - seven entries
  brace-protected; the PDF was US LETTER and is now A4 (a4paper; pagination unchanged); two comma splices, a
  dangling participle, a singular verb on a compound subject and Figure 2's caption fixed; delta_j defined in the
  Corollary 2 proof; the 21.4 pt and 48.8 pt overfull boxes fixed (main.log now has none); Table S32's caption no
  longer borrows the MLP gloss; \Supp now prints 'Supp. S<n>' with one sentence at first use saying it is the
  online supplement and not an appendix (this paid for the round's additions). Record: audit_response round 8.
- 2026-09-14 (18:10) FORMAT COMPLIANCE settled (author's decision A, conditional on this check): the ECIR 2027 call
  requires Springer's LNCS template and desk-rejects only over-length papers; Springer's instructions name the
  typing area (122x193 mm), 10 pt text, single line spacing and about 45 lines on a full-text page, and say the
  class/style files and the template must not be modified. This submission uses the stock llncs.cls from the TeX
  installation, changes no margin, type area, font size or leading, and its full-text pages carry 42-45 lines
  (page 12: 45). The only deviation is the white space around floats (	extfloatsep 4pt, loatsep 6pt, caption
  skips 2pt/0pt) set in the preamble. Measured alternatives: 10/8/6 pt textfloatsep all push the body to page 13,
  as do the llncs defaults, so 4 pt is the softest setting that fits. KEPT.
- 2026-09-14 (18:10) the build is now byte-reproducible: SOURCE_DATE_EPOCH was the build time, so two builds of the
  same tree differed in bytes (identical text); it is pinned to the last commit's timestamp. Two consecutive runs
  of make_ecir.sh now give the same sha256.
- 2026-09-14 (17:10) audit round 8 (whole paper, Claude F1 numbers/consistency + F2 adversarial IR, re-run after
  the rate limit). Twelve accepted items. The serious one: Figure S1 was in NO build of the supplement because
  egin{figure*}[H] is a starred float with the float package's [H], which acmart drops silently - the ARXIV
  SUPPLEMENT HAS THE SAME DEFECT and must be fixed in v2 (change [H] to [t] in publications/arxiv/supplement.tex
  line 88 when v2 is prepared). Others: selective reporting of the two MLP odds shares (98% quoted, 113% not),
  the abstract's definition of slippage did not match the body's, Recipe (1)'s common-weight advice is an ideal-case
  claim, the Santander dose (sqrt r, 10r) was computed and quoted nowhere and is now in the Limitations, the
  deployment-protocol bound and the dead-label share were scoped, 'within 0.000' became 'within 0.001'.
  MEASURED for the author's decision: with the llncs default float spacing (and with half-way values) the body
  runs to page 13; the tight 	extfloatsep=4pt in main.tex lines 40-43 is what keeps it on 12. Margins, class,
  font size and leading are untouched. Record: audit_response round 8.
- 2026-09-14 (15:40) audit round 7 (WHOLE paper, supplement and repository documents; gpt-oss IR+theory, Qwen IR,
  one Claude agent on the documents; the three Claude whole-paper reviewers were cut off by a model rate limit and
  are re-run in round 8). Ten accepted items, the four that mattered: three REPRODUCE.md rows were broken by a
  literal-newline bug and shipped in the mirror; build_primary_arrays.py --check FAILED (the tuned ladder is an
  eighth *_ladder*.json: ledger now 46 lines); the three figure scripts said 'the arXiv figure is not rewritten'
  inside the mirror and the scanner missed it (pattern now figures?); make_ecir.sh did not regenerate supplement.tex
  (it now does, as its first step). Also: Corollary 1 proof added to S9, 'the author' -> 'the authors' in two
  shipped documents, doc counts 54 run_meta / 46 ledger / S17-S18 / four figure scripts. Record: audit_response
  round 7.
- 2026-09-14 (14:20) audit round 6 on the changed passages (Claude R1/R2/AC; Codex quota exhausted until 09-17 so
  Codex ran in OSS mode on the pod's gpt-oss; gpt-oss and Qwen directly): 20 accepted wording/table items (Corel16k at
  all four doses, machine-effect bounds as ceilings, 'machine' not 'device', 'consistent with Lemma 1', T* rule domain,
  the four-metric pointer, 'not yet comparable', 'repairs the loss', doc table numbers S22/S32, the t600 run_meta
  shipped), every local-model numeric dispute refuted by recomputation; old-title submission copies deleted; the live
  mirror was found stale (Update not clicked after the E7 push). Body on page 12. Record: audit_response round 6.
- 2026-09-14 (14:30) E7 RESULT (type b, reported as pre-registered): weighted arm 15.1 h, unweighted 21.1 h at 10 workers;
  T* = 200 by the pre-registered rule. The unweighted arm's raw MAP@7 FALLS with the rounds (validation 0.097 at 200,
  0.081 at 400/600; test-split raw 0.078 at 200 against 0.131 at the released 60 rounds) while its per-label repair
  holds (0.249 against 0.250); the weighted arm saturates more (22.2% -> 25.1% of cells at 1.0 against 19.4%) and its
  repair holds (0.222 against 0.225); every rung stays below P-TopFreq 0.303. Integrated as Supp. S8 'Longer training
  on Instacart' (curve table beside the released pair + ladder at T*) and as the third under-fitting control in
  Limitations. Not run: caps at T* (no time), AW CPU seeds 43/44 (dropped by the author's decision 2026-09-14).
- 2026-09-14 (01:00) TITLE (author decision between two candidates; the assessment preferred the question form:
  it matches RQ1-3 and the Japanese IBIS title, covers the MLP regime where the shift IS realized, and is not the
  arXiv title or its running head): "When Weighted Odds Fail: Diagnosing and Repairing Class-Weight Slippage in One-vs-Rest Top-K Ranking";
  running head "When Weighted Odds Fail". Applied to main.tex (title, running head, pdftitle), the supplement title
  (derive_supplement.py), the mirror README (exporter), submission/title.txt. The EasyChair title of Submission 75
  must be replaced at the 10-03 upload. The arXiv title is unchanged; the body keeps the term odds-shift slippage,
  the abstract ties it to the class weight.
- 2026-09-14 (00:20): MLP seed replications integrated (code/mlp_seeds.py; instacart_mlp_seeds.json with seeds 42/43/44
  and the released seed retrained on the pod CPU, santander_mlp_seeds.json with 42/43/44; Supp. Tables S28-S29;
  Limitations quotes the repaired-arm range 0.032 / 0.002 with the rung order kept on every seed). Corel16k001
  verification run integrated (mulan_dose_response_corel16k.json, 18 min / 984 MB on the pod; Supp. Table S30: no
  collapse cell, per-label repair returns all five learners to the unweighted level, the pooled map none;
  Limitations names it). Offsets: 'Five steps.' cut, the Conclusion's restated MLP shares and the reproducibility
  clause shortened, two Limitations clauses tightened. Body on page 12, main 15 pages, supplement 14 pages.
- 2026-09-13 decisions (author): the tuned Instacart pair is run; the university pod is used for work not related
  to it (MLP seed replications, Qwen/gpt-oss auditors); paper completion has priority over the EasyChair update.
- PRE-REGISTERED (before any result exists), tuned Instacart pair (E7): `train_matched_pair.py --configs
  unweighted_t600,weighted_t600` (same features, labels, within-user split, learning rate 0.05, 31 leaves, no
  subsampling, seed 42; 600 rounds trained once, predictions taken at 200/400/600 rounds from the same run and
  written as unweighted_t200 ... weighted_t600). T* = the smallest checkpoint whose validation-period raw MAP@7 of
  the UNWEIGHTED arm is within 0.005 of the best checkpoint's; both arms are read at T* (ladder, whatif, bootstrap,
  metrics, tie); the other checkpoints go to S8 as a curve. Success = tuned unweighted raw >= P-TopFreq (0.303 on
  the test rows) with the weighted arm's collapse, saturation share and repair reproducing the 60-round pattern; a
  plateau below 0.303 is reported as such (the features carry prod_cnt/prod_since; the learner does not exploit
  them at this depth). Cost: about 0.42 s per label-round -> about 17 h per arm at 12 workers; both arms in
  parallel on AW (12 workers each, num_threads 1). Caps at T* (c=5 twins) only if time remains.
- Mirror source repository: https://github.com/souldrive7/oddslip-anon-src (private, one commit by "Anonymous",
  pushed 2026-09-13 from the exporter's output). Re-export and force-push at every milestone; the author anonymises
  it on anonymous.4open.science and clicks Update after each push.
- Anonymous mirror URL: https://anonymous.4open.science/r/oddslip-anon-src-6419 (issued 2026-09-13 by the author
  from the private source repository souldrive7/oddslip-anon-src; expiry as set on anonymous.4open.science).
  `\anonurl` set in main.tex and derive_from_arxiv.py; make_ecir.sh runs without ALLOW_PLACEHOLDER. Logged-out
  fetch of README.md and publications/ecir/supplement.pdf verified. After every re-export + force-push the
  author clicks Update on the anonymization (unless automatic update is on).
- 2026-09-24, the neutral mirror (the old slug carried the package name): source repository
  https://github.com/souldrive7/wtslip-anon-src (private, one commit by "Anonymous"), anonymised by the author as
  https://anonymous.4open.science/r/wtslip-anon-src-B771; `\anonurl` and derive_from_arxiv.py point there. Before
  every push the export gets `git fsck --full --strict` (a first export on AW held a corrupt loose object). The
  6419 mirror stays until the EasyChair PDF is replaced on 10-03, then is disabled.
- 2026-09-15 FIGURE 2 STACKED (d114bed, author request "widen the figure"): both panels at the full text width,
  one above the other (`\begin{figure}[!t]`; a `[t]` float this tall was deferred to the end and held Figure 3
  back), all six cap labels in panel A, legends outside on the right, panel B's two notes restored; Figure 1
  slightly taller. This supersedes the side-by-side layout and "panel A labels 4 of its 6 caps" above.
  About 1,200 characters of restatements were cut to keep the body on page 12.
- 2026-09-15 AUDIT ROUND 10 (cuts impact, adversarial ECIR review, cross-artifact sync; reports in
  docs/audits/round10/, record in audit_response round 10). Four qualifiers the cuts had removed restored; claims
  narrowed to the evidence: train-row-draw spread of the Santander raw collapse in Limitations, the unweighted
  Instacart MLP described as a failed fit (AUC below 0.5, not "the popularity level"), MULAN harm and collapse given
  as counts (new macros nLossCells, nLossDatasets, tauSelWorstLoss), Contribution 2 "bounds the realized shift",
  Contribution 3 repair scoped to delicious and Corel5k; Figure 2 caption (Instacart MLP above 100%), Table S18
  caption, README and REPRODUCE wording, figure docstrings. Body on page 12. The abstract changed again: replace it
  on EasyChair at the upload (submission/abstract.txt).
- 2026-09-14 AUDIT ROUND 11 (submission package: abstract evidence, arXiv v1 continuity, EasyChair/CFP, supplement
  and mirror, bidding-time reviewer, copy-edit; 13-agent workflow with a refutation pass; record in audit_response
  round 11). Abstract: "only if ... prior" corrected (exclusion also repairs), repair scoped to the default
  LightGBM, odds shares scoped to the LightGBM pairs, three long sentences split, "nat" gone, term bridge "odds-shift
  or class-weight slippage" (1,947 characters, 324 words). Body: the 16-cell loss count now in Section 4 (i),
  Contribution 1 and 3 wording, Figure 3 title scoped. Supplement: "this section", the typed S7 count named. README
  TL;DR and the inversion sentence narrowed; mirror-only verify instructions corrected. Body on page 12. The CFP
  (checked 2026-09-14) allows arXiv preprints if not cited. RECOMMENDED EASYCHAIR EDIT NOW: the registered title is the
  arXiv v1 title word for word; replace title, abstract and keywords from submission/ and set GPUs = yes before
  09-21, then re-paste the abstract at 10-03.
- 2026-09-14 EASYCHAIR SUBMISSION 75 UPDATED by the author (last update Sep 14, 13:45 EasyChair time; screenshot
  checked against submission/): title, abstract (1,947 characters) and keywords identical to submission/*.txt;
  topics unchanged (Machine Learning and Large Language Models for IR; Recommender systems); student paper yes;
  participation yes; open-source libraries yes: LightGBM, XGBoost, scikit-learn, PyTorch, NumPy, SciPy, pandas;
  public data yes: Santander Product Recommendation (Kaggle), Instacart Online Grocery Shopping Dataset 2017
  (Kaggle), MULAN emotions, scene, flags, yeast, birds, genbase, medical, enron, bibtex, Corel5k, delicious,
  Corel16k001; own dataset no / does not apply; source code yes; developed models NO (no model files are released;
  prediction arrays only where the Kaggle terms allow, DATA.md §3); GPUs YES; plagiarism check yes; GenAI use;
  author conflicts none. Paper field empty until the 10-03 upload. At 10-03: upload the frozen main PDF and
  re-paste the abstract only if submission/abstract.txt changed after this date.
- 2026-09-14 PDF uploaded to Submission 75 by the author (Sep 14, 13:50); EasyChair's stored copy is re-written
  (metadata stripped) with identical page text. ROUND 11B (main PDF read alone) then fixed a wrong pointer (p.3
  "Section 6" -> Supp. S9), the Santander MLP inversion omitted from Figure 2B, undefined "110 cells" and T*, "that
  learner" in the abstract (now "the default LightGBM", 1,955 characters), and added a recipe pointer on p.2. Body on
  page 12. THE EASYCHAIR ABSTRACT AND THE UPLOADED PDF ARE SUPERSEDED: replace both.
- 2026-09-15 AUDIT ROUND 12 (integrated audit against the GPT Think Deeper and Gemini Pro assessments; all P0-P2
  units approved by the author; record in audit_response round 12). Main text: slippage stated as a measured residual,
  headline interval beside the train-row-draw spread (new macro seedNminusSplIsoPrior), the 600-round pair reported
  as missing its pre-registered target, Proposition 2 and Lemma 1 wording, float64 saturation share in the body,
  abstract with the deployment value (P1-7 b, arXiv v1 wording, 2,015 characters), P2 wording; ECIR-only bib entry for
  the Instacart data (competition URL 404). Mirror: PDFs described as shipped, reviewer quick links, artifact wording.
  Code comments translated. CI: pre-commit manifest hook (.githooks, core.hooksPath), checkout v5 / setup-python v6.
  Body on page 12. EASYCHAIR PLAN (author decision): replace the abstract once by 09-21 from submission/abstract.txt;
  replace the PDF after the 10-02 final build, at the 10-03 upload.
- 2026-09-15 SESSION CLOSE: mirror re-exported (a first export's .git had a corrupt loose object; re-exported, git fsck
  clean, pushed df51787); author clicked Update; live main.pdf e546fbd0 verified. Superseded 09-14 submission copies
  removed (ignored build outputs). The author reports arXiv v1 public as 2609.13810; public origin/main is fe70752.
  Next session: arXiv metadata on public main and the anonymity-scanner guard for the new identifiers; see
  docs/handoff_2026-09-15_close.md.
- 2026-09-15 ARXIV IDENTIFIER GUARD (author approval of the P0-P2 units): the abs page and the export API
  confirm 2609.13810 (v1 2026-09-12 08:45:57 UTC, cs.IR, cross-list cs.LG); doi.org does not resolve
  10.48550/arXiv.2609.13810 yet (DataCite 404), which affects no paper text: the arXiv PDF prints only the
  repository URL and the ECIR sources and mirror carry no arXiv DOI. `check_release_safety.py --anonymous` now
  matches `2609\.13810` and `10\.48550/arxiv`; `make_ecir.sh` adds `2609\.13810` to the anonymity and link
  patterns (`10\.48550` was there). The commit moves the pinned PDF date, so the submission copies and the
  mirror are rebuilt with unchanged page text. Public main (separate worktree, nothing from ecir27): stale
  manifest after fe70752 refreshed (CI had failed since 2026-09-13), arXiv id in CITATION.cff, README (links to
  the abs page and PDF only until the DOI resolves; BibTeX), RELEASE_CHECKLIST.md and .zenodo.json.
- 2026-09-15 DOUBLE-ANONYMITY SWEEP (author approval of P0-2, P1-1, P1-2): public main no longer carries
  `publications/ecir/` or any venue-specific wording (directory, LNCS, page limit, review mode, publisher,
  deadlines), also in its two dated 2026-09-12 records; restore the conference sources there after the
  notification as planned. Mirror export: gate_check.py's console-encoding comment rewritten, anonymous commit
  dated in UTC. Residual, cannot change: tags v0.4.0/v0.4.1, their Zenodo zips and the git history still hold
  the old `publications/ecir/`. Author action: Zenodo descriptions of records 22719149 and 22721960 said
  "(arXiv, ECIR and archived long versions)" (edit on zenodo.org, no new version). Not changed (author choice):
  embedded figure dates +09'00 in the ECIR PDFs; the library name oddslip in the mirror URL and package.
- 2026-09-15 REVIEW ROUND 13 (assessment only, author paused decisions): two independent-lens workflows with
  adversarial verification, on the 09-15 build and on the package reviewers get today (EasyChair round-11 PDF +
  mirror). Both weak-reject-leaning borderline; reports in docs/audits/round13/, summary and hand-checked numbers in
  docs/handoff_2026-09-15_session2.md. Mirror e4bbcd1 live after Force update (expiry 2027-06-30). The Downloads
  files named 2026-09-14 are the stale round-8 build; EasyChair holds round 11 (ae85d2cb).
- 2026-09-15 PRE-REGISTRATION OF THE PRE-FREEZE EXPERIMENTS (author approval of unit E0; written before any
  run). Each result goes to a new sidecar JSON; canonical files and the v0.4.1 macros stay unchanged. Cutoff for
  any trained result 2026-09-24 (a result that misses it is not reported); freeze 2026-09-26.
  - T1 Instacart MLP, output bias initialized at the logit of the train prevalence (`--bias-init prior`, configs
    w1p/wrp), lr in {1e-3, 3e-4}, both arms at the same lr, everything else as released (CPU, seed 42, 20 epochs).
    Motivation: the released w1 ends at train loss 0.00217, above the prevalence-only loss 0.00150. The lr is chosen
    by the unweighted arm's validation-period raw MAP@7 (tie: 1e-3). (a) If the unweighted test raw MAP@7 is at least
    popularity (0.056) + 0.010 and its within-label AUC exceeds 0.5, the main-text Instacart MLP pair becomes the
    prior-initialized pair, the released pair is reported in the supplement as an untuned failure, and the
    AUC <= 0.5 trigger of Recipe (1) is removed. (b) Otherwise the released pair stays and the text states that
    prior initialization and lr 3e-4 also fail. Santander MLP: the same flag at the released lr, supplement only.
  - T2 Instacart LightGBM pair (released uncapped configuration) retrained on this machine with float32 raw
    margins stored (`--save-margins`), with a retrain_check against the released arrays. Reported: raw MAP@7, odds
    share and per-label isotonic regression (prior fallback), ranked by stored probability and by margin. If the
    margin-ranked weighted raw MAP@7 stays below half of the unweighted raw, the collapse is not a tie artefact and
    the Instacart share stays in the abstract with its tie note; otherwise the abstract cites the Santander share
    only and calls Instacart a tie-saturation case.
  - T3 Santander customer-grouped calibration split: calibration = the test-period rows of 30% of the distinct
    ncodpers (numpy default_rng(42)), evaluation = the rows of the other customers; customer-cluster bootstrap
    (1,000 draws, seed 42) of the repair minus raw. Guard: the reconstructed test labels must hash-equal
    predictions.npz Y_te, or the analysis stops. If the grouped repair is within 0.010 of the released value, one
    sentence with the number goes to Limitations; otherwise both values are printed in Sec. 3.
  - T4 Twin-referenced realized shift: for each capped pair with a same-cap unweighted twin, the median over
    labels of the median over cells strictly inside (0,1) in both arms of logit p^w - logit p^0, divided by
    ln w_j. If every point whose twin-referenced inversion share is at least 50% has a ratio of at least 0.5 and
    no saturation, Fig. 2B uses this axis and the "pays only where" statement stays; otherwise it is removed from
    the abstract and Contribution 2.
  - T5 Santander common-weight arm: one scale_pos_weight for all 24 labels, exp(median ln w_j), otherwise the
    released weighted configuration. Reported: fraction of cells at exactly 1.0, raw and repaired MAP@7. If more
    than 1% of cells saturate, Recipe (1) notes that a common weight also saturates.
  - T6 Cap selection rule: c in {0.3, 0.7, 1, 2, 5} chosen by the weighted arm's validation-period raw MAP@7
    (Santander LightGBM, Santander XGBoost, Instacart). Reported: the selected c, its test raw and repaired MAP@7,
    and the same-cap twin difference where a twin exists. Recipe (2) states this rule; if the selected arm is
    below its twin beyond the paired interval, Recipe (2) recommends the unweighted twin.
  - T7 (optional) One Santander label with the booster saved; leaf values per round (Newton step size against
    1/p0). Supplement only, no rule.
- 2026-09-15 AMENDMENT TO THE PRE-REGISTRATION (author approval; no T1, T2 or T5 result exists yet):
  - T1 configs w1p/wrp run with torch.set_flush_denormal(True); released w1/wr are unchanged. Reason: on the full
    Instacart data the w1p epoch time rose from 61 s to 932 s by epoch 5 because of transient subnormal float32 values;
    with the flag it stays at 63-64 s (benchmark 2026-09-15; stored parameters and Adam states held no subnormal
    value). The flag sets values below 1.2e-38 to zero and changes no hyperparameter.
  - Double computation on AW (hardware instability found 2026-09-15): every training configuration and every
    analysis runs twice and must be identical; a mismatch is investigated before any number is used.
  - T2 moves to EB, the machine that trained the released Instacart pair on 2026-09-07, with the environment used
    then (C:\dev\msc-thesis\.venv, Python 3.12.10, pinned packages) and the released settings (n_jobs 8,
    num_threads 1, block_size 50). If both retrained predictions.npz files hash-equal the released arrays, the stored
    margins belong to the released pair and the margin control is reported for the headline pair; otherwise the pair
    is a second run reported with its retrain_check, as for Santander. The T2 decision rule is unchanged.
  - T1b (EB): seeds 43 and 44 of the prior-initialized pair at the learning rate selected in T1. The T1 outcome is
    decided on seed 42 alone; seeds 43-44 only give the seed range printed with the pair (supplement under outcome b).
  - T5b (EB): the Instacart common-weight arm (one scale_pos_weight, exp of the median ln(n_-/n_+) over labels with
    positives); same rule as T5.
- 2026-09-15 RESULTS T4 AND T6 (computed twice on AW, both runs identical; artifacts/results/canonical/
  twin_realized_shift.json and cap_select_validation.json; code/twin_shift.py, code/cap_select.py):
  - T4: the pairs whose twin-referenced inversion share reaches 50% are Santander LightGBM c=5 (share 0.836, ratio
    0.749, no saturated cell) and Santander XGBoost c=5 (0.827, 0.752, none). The rule holds: Figure 2B moves to the
    twin-referenced ratio and the "pays only where" statement stays, worded as a necessary condition only, because
    Santander c=2 has ratio 0.688 and no saturated cell yet the inversion loses (share -0.483). Every Instacart cap has
    a negative share (ratios 0.016-0.353).
  - T6: the validation rule selects c=2 for Santander LightGBM (validation raw MAP@7 0.7870), c=2 for Santander
    XGBoost (0.7847) and c=5 for Instacart (0.2225). At the selected cap the same-cap unweighted twin beats the
    calibrated weighted arm on Santander (+0.0146, paired interval [0.0132, 0.0158]) and Instacart (+0.0363,
    [0.0353, 0.0374]); XGBoost has no twin at c=2. Recipe (2) therefore recommends the unweighted twin at the
    validation-selected cap.
- 2026-09-15 RESULT T1 (training, selection and ladder computed twice on AW, all identical;
  artifacts/results/canonical/instacart_mlp_prior_select.json and instacart_mlp_prior_ladder.json): outcome (b).
  - Selection: the unweighted prior-initialized arm reaches the same validation raw MAP@7 at lr 1e-3 and lr 3e-4
    (0.05534593961487538 both); the tie rule selects 1e-3.
  - Evaluation rows: its raw MAP@7 equals popularity exactly (0.05597) and its within-label AUC is 0.500, i.e. it
    outputs a per-label constant. Prior initialization replaces the released failure (AUC 0.424, row effect
    anti-correlated with basket size) by a constant-output failure; the training loss ends at 0.0132 (lr 1e-3) and
    0.00186 (lr 3e-4), both above the prevalence-only loss 0.00150.
  - The weighted prior-initialized arm: raw 0.0138, within-label AUC 0.851, per-label isotonic (prior) 0.0843
    (released: 0.0075, 0.836, 0.0813).
  - Per the rule the main text keeps the released pair and states that prior-initialized output biases and a lower
    learning rate (3e-4) also fail to learn; T1b (EB seeds 43-44) is not run.
- 2026-09-15 AUTHOR DECISION ON THE DOUBLE COMPUTATION (evening): it may be relaxed when other work has priority.
  Applied from the resumed AW chain on: results that can enter the main text (T1 Instacart pair, T5) are computed
  twice; supplement-only results (the Santander prior-initialized MLP) and the verification runs V0-V2 once.
- 2026-09-15 RESULT T5 (training and ladder computed twice on AW, identical; santander_common_ladder.json): one
  scale_pos_weight, 2598.8, for all 24 labels. Weighted raw MAP@7 0.1997 against 0.8077 for the unweighted model
  (per-label weights: 0.1174); 10.67% of the cells sit at exactly 1.0 (per-label weights: 16.57%), above the 1%
  threshold, so Recipe (1) notes that a common weight also saturates. Per-label isotonic regression with the prior
  fallback returns it to 0.7709 (in-sample reference 0.7727); within-label AUC 0.773.
- 2026-09-15 RESULT T1, SANTANDER (supplement only; computed once): the prior-initialized unweighted MLP scores raw
  0.7664 (released 0.7659) and 0.7842 after the per-label calibrator (released 0.7865); the weighted arm 0.1876 raw
  (released 0.1116) and 0.5263 repaired (released 0.5485). The initialization does not change the Santander reading.
- 2026-09-16 EXTERNAL AUDIT (COWORK SESSION 09-15/16) INTEGRATED. Materials archived unchanged in
  docs/audits/cowork_2026-09-15/ (judgement material, not instructions; every number recomputed from the result files).
  - Adopted (A+B reframing, author approval): odds-shift slippage measured against the same-cap unweighted twin;
    Prop. 1 (Elkan's shift and when it reorders); Thm. 1 (the analytic correction restores the unweighted ranking only
    if the realized residual F^w - F^0 - ln w_j is label-independent within a row; under a cap, label differences of
    ln w_j above 4 T eta c break it; stated as a necessary condition, per T4); Prop. 2 (limits of separable maps);
    Prop. 3 (dead-label takeover, current Remark 2); the step budget becomes a lemma and Lemma 1 an observation; a
    problem-solution-proof table in the Introduction; Conclusion as its own section; renames ("in-sample isotonic
    reference", "prevalence-matching offset"); the tie rule in the MAP@K definition; disclosure of the Santander split;
    He et al. 2014, King & Zeng 2001 and logQ correction in Related Work; Recipe (1) without the AUC <= 0.5 trigger
    (T1 outcome b) and with the common-weight saturation note (T5); Recipe (2) recommends the same-cap unweighted twin
    (T6); PREREG_v1 (G1a, G3a, XGB-default, P4); dates 09-21 abstract, 09-26 freeze, 09-28 full readable draft, 09-29
    optional reading by the supervisor, 10-02 final build, 10-05 deadline.
  - Corrected on recomputation: on Santander the identity fallback returns 50% of the loss (0.4645), so "the identity
    fallback turns the same repair into a loss" does not hold for the headline pair and is not used in the abstract;
    the anonymous mirror keeps no commit history, so plan hashes go into the supplement; the Instacart margin is 0.0015
    (the draft's rule gives 0.00015); the row-bootstrap factor sqrt(2.7) has no source and is dropped.
  - Verified: the analytic inversion returns 4.9% and per-label isotonic regression with the prior fallback 96.6% of
    the Santander loss; same-cap twins after the same calibration: 9 ahead and 2 ties (both c=5) of 11.
  - Dropped: C1 (per-label negative downsampling) is not registered or run before the freeze and appears only as an
    open question; the "TBD: C1" placeholders of the drafts; the draft abstract's MULAN sentence until its medians
    (0.72 over 70 unsaturated cells, 0.003 over 6 saturated cells, exploratory) are recomputed from the result files.
- 2026-09-16 RESULT T2 (EB, the machine that trained the released pair, environment C:\dev\msc-thesis\.venv; analysis
  computed twice, identical; verified again on AW; artifacts/results/canonical/instacart_margin.json): both retrained
  predictions.npz files are byte-identical to the released arrays (retrain_check identical_file true), so the stored
  float32 margins belong to the released headline pair. Ranking the weighted model by its margin separates 99.9995%
  of its tied saturated cells (19.36% of all cells sit at 1.0) yet leaves raw MAP@7 at 0.000441 (stored probability
  0.001268), far below half of the unweighted raw (0.1307 / 2). Per the rule the Instacart collapse is not a tie
  artefact, and the Instacart share stays in the abstract with its tie note. Per-label isotonic regression on the
  margin reaches 0.2297 against 0.2254 on the stored probability.
- 2026-09-16 RESULT T3 (EB; customer ids from code/santander_train/customer_ids.py with both guards passed: labels
  equal, the retrained ind_recibo_ult1 test column byte-identical; 928,512 customers in the test period, at most three
  rows each; analysis computed twice, identical; verified again on AW; artifacts/results/canonical/santander_custsplit.json):
  calibrating on the rows of 30% of the customers gives 0.7843 for the weighted model against 0.7839 with the released
  row split (difference 0.0004 <= 0.010), so one sentence with the number goes to Limitations. In the released split
  46.9% of the evaluation rows belong to a customer who also has calibration rows; the unweighted model moves by
  +0.0008.
- 2026-09-16 RESULT G3a, SANTANDER (prereg/PREREG_v1.md section 4, F1; computed twice on AW, identical;
  artifacts/results/canonical/santander_tail_utility.json; prereg_commit aca0c96, prereg_dir_commit de0a1bb, no
  uncommitted changes at run time; customer-cluster bootstrap with the T3 ids): alpha* = 0 (on the calibration rows
  the P@7 constraint holds up to alpha 0.5 and PSP@7 is highest at alpha 0). N+iso minus W on the evaluation rows:
  dP@7 = +0.00107 [0.00084, 0.00130] (non-inferior, not equivalent within 0.001) and dPSP@7 = +0.00475
  [0.00336, 0.00616] (above zero, not beyond the 0.005 margin; p = 0.62). Registered outcome: indeterminate. The Holm
  step over F1 waits for G1a; the Instacart G3a (F2) is exploratory because F1 is not supported or equivalent.
  Descriptive only: the weighted model puts the 8 rarest labels in the top 7 far more often (tail recall@7 0.687
  against 0.101) and covers fewer labels (coverage@7 0.667 against 0.875); the five tie-rule permutations leave both
  contrasts unchanged.
- 2026-09-16 RESULT G1a, SANTANDER (prereg/PREREG_v1.md section 3, F1; computed twice on AW, identical;
  artifacts/results/canonical/santander_nonseparable_repair.json; prereg_commit aca0c96, prereg_dir_commit 7b911d5, no
  uncommitted changes at run time; customer-cluster bootstrap with the T3 ids). C4 = S+stacker - S+sepLR = +0.0202
  [0.0189, 0.0215]. Holm over F1: C4 rejected (p < 0.001 against 0.025), G3a not rejected (p = 0.62 against 0.05), so
  C4 is supported and G3a stays indeterminate. Registered sentence: "a row-dependent stacker adds 0.020 [0.019, 0.022]
  MAP@7 over a separable model fitted the same way: part of the slippage is order stored across labels that only a
  non-separable map reaches." F2 (interpreted because C4 is supported): C1 = S+stacker - S+iso +0.0208 [0.0194,
  0.0222]; C2 = N+stacker - S+stacker +0.0206 [0.0191, 0.0219], supported, registered sentence "given the same
  stacker, LGBM-0 stays ahead by 0.021 [0.019, 0.022]; this loss is not recoverable by a per-label logistic stacker
  with row context"; C3 = N+stacker - N+iso +0.0058 [0.0048, 0.0068], not beyond 0.005 (p = 0.062). MAP@7: S raw
  0.1174, S+iso 0.7839, S+sepLR 0.7845, S+stacker 0.8047, N+iso 0.8195, N+stacker 0.8253. Descriptive: over 1.49e9
  tied positive-negative pairs at p = 1.0 the separable arm's AUC is exactly 0.5 and the stacker's 0.751; the stacker
  reorders 33.4% of the 15.8M saturated within-row pairs. Fits: C* = 1 (S stacker), 10 (S sepLR, N stacker); in every
  family 3 labels without calibration positives use the prior and 6 labels with 1-19 positives use isotonic regression.
- 2026-09-16 RESULT XGB-default (prereg/PREREG_v1.md section 2, descriptive; summary computed twice on AW, identical;
  artifacts/results/canonical/santander_xgb_default_summary.json): library defaults reg_lambda = 1, min_child_weight
  = 1, xgboost 3.2.0. Weighted cells at 1.0: 18.54% (released settings 14.09%), unweighted 0; R_inv 0.069 [0.066,
  0.071]; reading D, robust to library defaults, not borderline. MAP@7 (released settings in brackets): N raw 0.8222
  (0.8079), S raw 0.0552 (0.1335), inversion 0.1078 (0.1728), per-label isotonic with prior fallback 0.7876 (0.7836);
  odds-shift share 0.275; rho median 0.53; within-label AUC S 0.815, N 0.932; 13 of 24 labels at the b search bound.
- 2026-09-16 RESULT T5b, INSTACART (registered in the amendment cdb6844 with the T5 rule; trained on EB 00:59-02:59
  JST, ladder computed twice on EB, identical, and compared again on AW; artifacts/results/canonical/
  instacart_common_ladder.json; flag "prior information seen": a 20-label smoke test was seen before the run,
  prereg/deviations.md row 11). One scale_pos_weight, 1101.6 (ln 7.005), for all 4,000 labels; the unweighted input
  is the released array (sha256 0c576041...). Weighted raw MAP@7 0.00087 against 0.1307 for the unweighted model
  (per-label weights: 0.00127); 21.11% of the cells sit at exactly 1.0 (per-label weights: 19.36%), above the 1%
  threshold, so Recipe (1) notes that a common weight also saturates, on both datasets. Per-label isotonic regression
  with the prior fallback returns it to 0.1999 (in-sample reference 0.2036; per-label weights 0.2254; unweighted
  0.2500); within-label AUC 0.633 (per-label weights 0.636, unweighted 0.670). The common weight is no milder than the
  per-label weights on Instacart: it saturates more cells and repairs to a lower value.
- 2026-09-16 ABSTRACT REPLACEMENT (unit A-abs; the author approved "after an audit, if it passes"). Draft v1 (from the
  Cowork reframing) was recomputed and audited by an independent read-only reviewer pass; v2 applies every P0-P1
  finding. Corrections: "it does not" -> "it often does not" (the inversion works at Santander c=5 and in most
  unsaturated MULAN cells); the cap statement now says what prop:budget implies (scores within T eta c of the start;
  a label-independent residual needs log-weights within 4 T eta c), not "beyond the step budget"; no same-cap claim
  for the uncapped and MLP pairs; the title term "class-weight slippage" returns; the saturation statement is the
  separable-map limit on cells stored at 1.0 (not a cause of the collapse, T2); the stacker sentence carries the
  unweighted gain (C3 0.006) and N ahead (C2 0.021); the deployment share (96%) returns; the MULAN medians are 84%
  (10 cells) and 25% (6 cells; v1 said 26%, a rounding slip) at Figure 2B's threshold (share of cells within 1e-9 of
  one below 1e-4) -- an exploratory split chosen after the results, reported as descriptive (threshold 0: 94% of 9,
  38% of 7; 5 of the 6 saturated cells are LightGBM); the twin count is the cap sweep (9 of 11 ahead, 2 level at
  c=5); the common weight's collapse (Santander raw 0.200) is stated. Dropped from the abstract: Instacart 32%,
  the CV selection rule, the calibration-hurts-unweighted result (all stay in the body). New macros only
  (make_tables.py section "ECIR abstract"), 0 released macro lines removed.
  Body obligations for B-body created by this abstract: Thm. 1 with (a) constant residual sufficient, (b) if
  |ln w_j - ln w_k| > 4 T eta c no label-independent residual exists and the corrected gap is bounded, (c) with
  w = r and both arms started at logit pi_j, pairs more than T eta c apart in ln r are ranked by frequency in every
  row after the correction; scope: uncapped models not covered. Prop. 2(iii) numbered (cells stored at 1.0 stay tied
  within a label under any separable map). G1a paragraph with its registered sentence and CI. MULAN medians with the
  exploratory flag and the Santander c=2 / Instacart counter-examples. Recipe (1) must drop "we trained no such arm"
  (T5/T5b). The deployment value 0.780 enters Table 1's caption.
- 2026-09-16 BODY REWRITE (unit B-body, the A+B reframing approved by the author on 09-16 via the Cowork integration).
  publications/ecir/main.tex: Table 1 maps RQ1-RQ4 to answers and evidence; Theorem 1 (a) constant residual
  sufficient, (b) step bound and the 4 T eta c spread condition, (c) with the prior start |b_j| <= T eta c and, for
  w = n_-/n_+, frequency order for labels more than T eta c apart; Proposition 2 separable limits (stored ties);
  Proposition 3 dead-label takeover; Lemma 1 demoted to a Newton-step heuristic; Section 4 "What post-hoc repair
  recovers" (fallback, ties and row context with G1a, cap sweep and twins with T4/T6, common weight T5/T5b); T1, T2,
  T3, G3a, XGB-default in the text; Related Work adds King and Zeng 2001, He et al. 2014, Yi et al. 2019 (Crossref
  verified); Recipe (1) and (2) rewritten; independent Conclusion; references on a new page. Figure 2 is redrawn on
  the twin-referenced axis (make_fig_regime_twin.py): the T4 capped pairs plus a descriptive extension to the uncapped
  LightGBM and MLP pairs (code/twin_shift_uncapped.py, twin_realized_shift_uncapped.json, computed twice on AW,
  identical; input hashes checked against the ladders): Santander uncapped ratio 0.71, 16.6% saturated, share 5%;
  Instacart -1.12, 19.4%, 12%; Santander MLP -2.33, 23.3%, 21%; Instacart MLP 0.80, unsaturated, 129% (its twin
  fails to learn). The budget panel (old Fig. 2A, true by construction) leaves the body. ECIR-only label
  "in-sample isotonic reference" in Table 2 and Figure 1 (tables tracked at v0.4.1 keep "oracle per-label ceiling").
  An independent read-only audit found 3 P0 (b_j bound needs the prior start; MLP odds shares are not a minority;
  the stacker's 0.006 is over isotonic, not over the separable LR) and 9 P1; all were verified and applied, and the
  abstract drops the mismatched "(0.006 on the unweighted model)". Supplement obligations (unit D-pkg): proofs of
  Theorem 1 and Propositions 2-3 in S9; renumbered references (Table 1 -> Table 2, Remark 2, Corollary 2, Lemma 1 as
  a cause at three places, the old Figure 2 note); Supp. Table S-P (plans, SHA-256, commit order); S8 material for
  T1-T6, G1a, G3a, XGB-default and the uncapped extension; the Santander margin value; sqrt(r) and 10r numbers in S7.
- 2026-09-16 SUPPLEMENT UPDATE (unit D-pkg, part 1): derive_supplement.py now writes S9 in the new numbering
  (Proposition 1, Corollary 1, Theorem 1 (a)-(c), Proposition 2 (i)-(ii), Proposition 3, the single-tree leaf optimum
  and the Newton-step heuristic) and replaces the stale references of the arXiv-derived text (Remark 2 -> Proposition
  3, Lemma 1 as a cause -> the leaf optimum of S9, Proposition 2 -> Theorem 1, the T2 wording of the Instacart tie
  paragraph, "two conditions of Corollary 2" removed, Table 1 -> Table 2 and Section 4 -> Section 5 of the main text,
  a note that the "ceiling" rows are the in-sample isotonic reference). supplement_extra.tex adds the Santander dose
  sentence (sqrt(r), 10r; the main text now cites S8) and the pre-registered checks T1-T6, G1a, G3a and XGB-default
  with four generated table bodies (tab_twin_shift, tab_cap_select, tab_nonseparable, tab_xgb_default) and Table S-P
  (plan files with the first 16 hex digits of their SHA-256, commit order, times in UTC so that no time zone is
  given). The supplement has 17 pages; all build checks pass. Still open for D-pkg: REPRODUCE.md rows for the new
  results, the mirror README wording, and a round-14 blind audit on the final build.
- 2026-09-16 RESULT V0 (recomputation of the arXiv v1 results against commit 5ca000f, EB, finished 11:14 JST; EB
  report transfer/eb_reports/eb_phase2b_2026-09-15.md, comparison files compare_summary.json and
  compare_summary_C.json). 28 result files recomputed in three stages (Santander 10 parts 73 min; Instacart and
  MULAN 15 parts 7 h 39 min; plus T5b). Outcome: 20 files IDENTICAL, 5 with differences, none of which changes a
  number the paper prints.
  - santander_capsweep.json: the twin blocks and retrain_check exist only in the committed file, because EB has no
    unweighted_mds* arrays (prereg/deviations.md row 12; the twin blocks were verified on AW in V1). All common
    numbers identical, input hashes 15/15.
  - mulan_dose_response.json, mulan_tau_select.json, leaf_check.json, synthetic_check.json: 29 differences, of which
    26 are elapsed_sec (EB is faster throughout) and one is the key /narrow_taus, which only the current code writes
    (code/mulan_dose.py) and which make_tables.py reads from the wide-grid file only.
  - The two differences that are results: enron, the mean number of distinct scores per label, in
    mulan_dose_response (lgbm_default, w=10r: 498.22642 against 498.24528) and in leaf_check (lgbm, min_child=20,
    w=100r: 462.7358 against 462.7170). Both print unchanged (498.2 and 463); the inputs are identical
    (the MULAN fetch_provenance of all 33 files matches 5ca000f), so the cause is LightGBM's run-to-run
    non-determinism on another machine. Every MAP, share, interval and saturation number is identical.
  - Verified independently on AW with scripts/compare_results.py --rev 5ca000f for the Instacart files, the MULAN
    files, leaf_check and synthetic_check; the AW comparison reproduces EB's outcome file by file.
  - Reading: the arXiv v1 numbers reproduce from the released arrays on a second machine, so the ECIR submission
    rests on numbers that survive an independent recomputation.
- 2026-09-16 MULAN AUDIT (23 read-only agents, report docs/audits/round14_mulan_2026-09-16.md; run after V0 so the
  MULAN numbers were verified first). 47 findings filed, 15 tested against a refuter, 11 survived; mean lens score
  3.8/5; no confirmed P0. Verdict: the MULAN evidence supports "the collapse is not an artefact of the two Kaggle
  benchmarks and the same repair undoes it", and does not support breadth (5 of the 8 collapse cells are delicious,
  2 Corel5k, 1 genbase/XGBoost), the null half (the four max r < 100 datasets were unnamed) or transfer of scale
  (largest MULAN weight 3,149 against Santander's 8,248,932). Recommendation: keep Section 5, restructure in place.
  Applied after re-deriving every load-bearing number myself: (1) Recipe (5) now says "a shared map chosen outright
  is not" and Section 5 records that two of the rule's six failures, including the worst (0.134, genbase/XGBoost),
  are cells where the rule itself selected the shared map (verified: choices over the 110 cells are per-label 45 /
  raw 36 / shared 29); (2) the collapse concentration is printed from macros that existed but were never used
  (delicious 5, Corel5k 2, genbase 1); (3) the modest set is named (emotions, flags, scene, yeast; K=L on the first
  three) -- the audit's claim that none of them saturates was NOT reproduced (scene saturates 2.2% at w=r) and was
  therefore not written; (4) the abstract's MULAN clause gains its group sizes and an explicit "a split chosen after
  the results"; (5) the saturation-threshold macro is declared code-set in REPRODUCE.md, README.md and DATA.md
  (it is hard-coded in make_tables.py, not read from mulan_dose_response.json); (6) the Corel16k reassurance is
  stated against its threshold (worst learner keeps 53%); (7a) supplement S6 now states the five learner
  configurations, the 30% calibration split with its 50-row floor, and the tie-break (per-label, then shared, then
  raw); (8a) the what-if count is scoped to the default LightGBM. Offsetting cuts: Figure 3 and Figure 1 shrunk,
  Table 1 lost its evidence column, and eight sentences were tightened; body back to 12 pages.
- 2026-09-16 CODE FOR THE REMAINING REGISTERED WORK. code/nonseparable_repair.py gains the Instacart variant (F2 of
  PREREG_v1 section 3): row context = rank-32 randomized PCA of the clipped logits fitted on calibration rows, C
  chosen over 400 eligible labels, margin 0.0015, user bootstrap; the Santander path is unchanged and was
  smoke-verified to reproduce santander_nonseparable_repair.json (only the new metadata fields differ).
  P4 (section 5): train_matched_pair.py gains weighted/unweighted_sub{3,4,5}, datasets.py enumerates six draws, and
  code/odds_share_draws.py writes a NEW file santander_odds_share_draws.json with the per-draw odds-shift share and
  its range -- santander_seeds.json is frozen at v0.4.1 and is not recomputed. Both are for EB to run.
- 2026-09-16 ROUND 15 (32 read-only agents, MULAN in scope, against the build at 73532b2/d2608b9) AND ITS APPLICATION.
  Mean lens score 3.72 (round 14: 3.50); 38 findings filed, 18 tested against the sources, 5 survived. Three were
  ranked P0 and I re-verified each myself before touching a file: (1) scripts/export_anonymous_mirror.py anchored on
  the pre-fix README sentence "six macros", so the counted EXACT rewrite found 0 occurrences and the exporter failed
  closed -- the anonymous review mirror could not be produced at all; both the `old` AND the `new` string said "six",
  so both were corrected (the agent's proposed fix left `new` stale, which would have shipped the wrong count in the
  mirror). (2) A 36.74pt overfull line on page 8 (main.log, lines 182--183), created by this morning's own MULAN trim:
  73532b2 shortened "Re-training the weighted configuration with" to "Re-training with", which removed the only break
  point before the unbreakable run \texttt{max\_delta\_step}$=c\in\{...\}$; a space between the name and the formula
  restores it. (3) The Conclusion said the promised shift explained "all of it or more" for the MLP pairs, which is
  false for the Santander MLP (ModdsShare = 98 with MsatShare = 2 unexplained); it now reads "nearly all of it or
  more". The same finding also claimed "was never ahead" is falsified by the Instacart MLP pair -- REFUTED on
  recomputation: the clause is scoped by its own subject ("Against same-cap unweighted twins"), the MLP pairs are not
  twin comparisons, and nTwinWeightedLead = 0 over the 11 that are. The scope is now stated explicitly anyway.
  Also applied: the initialization hypothesis of Theorem 1(c) is no longer a bare assertion (LightGBM averages the
  labels without the weight; XGBoost sets the same per-label base margin; the numerical check is
  data/instacart/results/eda.json /timing_benchmark/init_score_check, which ships in the mirror); the regularization
  clause at main.tex:203 is re-scoped to "on most datasets" -- I recomputed all 11 lgbm_strong w=r cells and the
  what-if over-predicts the loss on 8 but UNDER-predicts on delicious (0.2456 predicted against 0.3449), bibtex and
  birds, and 73532b2 had deleted the "(enron, strongly regularized)" scope that made the old sentence true; the twin
  verdict names MAP@7 at the two sites round 14 missed; the Introduction no longer promises evidence pointers that
  the removed Table 1 column used to carry; Figure 3's caption says "Shaded cells" (make_fig_mulan.py shades one
  (dataset, learner) cell per panel with axhspan, and 73532b2 had removed the words "are the ... cells"); the common-
  weight saturation shares print at one precision; four stale counts in DATA.md and REPRODUCE.md are corrected from
  measurement (70 run_meta files, 54 ledger lines, twelve ladder files, 21 of 70 carrying label_set); the mirror now
  ships publications/shared/make_fig_regime_twin.py, which REPRODUCE.md tells reviewers to run; and
  RELEASE_CHECKLIST.md gains step 7c, the counted-anchor check that would have caught the exporter break in the
  commit that caused it.
- 2026-09-16 RESULT P4 (prereg/PREREG_v1.md section 5, descriptive; run on the second machine, chain log
  _p4_g_chain.log). Six train-row draws: training 1,578 s at --n-jobs 8, aggregation 20 s. The share of the top-K
  loss that the promised shift explains is 18% to 23% over the six draws (mean 21%, sd 2.0), so the headline share is
  not an artefact of one training draw. Draws 0-2 are the three draws of the frozen santander_seeds.json and
  reproduce its shares to the last digit (0.17573997552524076 / 0.21700347131895825 / 0.21530984508020046), and the
  six pinned input hashes of sub0-2 match the canonical pins exactly, so check_result_provenance.py stays consistent.
  deviations.md C18 is rewritten from "not run" to the result; Supp. S8 gains a paragraph.
- 2026-09-16 VERIFICATION (c): G1a and G3a recomputed on the second machine at d2608b9 (HEAD recorded before and
  after the run). santander_tail_utility.json is byte-identical to the canonical file. santander_nonseparable_repair
  .json differs in 16 leaves only: 12 out-of-fold log-losses at up to 4.16e-08 (summation order across machines) and
  the four fields only the current code writes (row_context, three labels_eligible). decision.holm_F1, C4
  (+0.020240, 95% [0.018885, 0.021533], p = 0.0, supported) and every selected C agree exactly.
- 2026-09-16 REGISTER LAG (standing note): Table S-P lists a plan file by its SHA-256 AS COMMITTED, so a commit's own
  row can only be written in a later commit. Rows for a02a7a3 (prereg/deviations.md c2d2c1c4..., docs/ecir_plan.md
  ba7344d9...) are added in the commit after it. Take the hash from `git show <commit>:<path> | sha256sum`, never
  from a PowerShell redirection, which rewrites the bytes. PENDING: the commit that adds deviation C19 still needs
  its own row; add it with the Instacart stacker result.
- 2026-09-16 REGISTERED REPORTING (PREREG_v1 section 1). The plan fixes, per primary contrast, a five-permutation
  tie-rule sensitivity and the achieved power at twice the margin; neither appeared in either PDF. Both now print in
  Supp. S8 from the existing result files: power is 1.00 for C4 and for dPSP@7, and the five permutations of the G3a
  contrast return the same dP@7 and dPSP@7 (spread exactly zero). The five-permutation sensitivity of the G1a C4
  contrast was never computed and is recorded as deviation C19 rather than run now that the result is known -- it is
  not vacuous there, because the separable comparator keeps the cells stored at 1.0 tied. Running it before the
  09-24 cutoff remains possible: it is a re-score of stored predictions under five tie orders, minutes of CPU, but it
  would rewrite santander_nonseparable_repair.json and so needs its own commit-then-run cycle.
- 2026-09-16 RESULT G1a ON INSTACART (PREREG_v1 section 3, the F2 secondary; second machine, commit d2608b9, 5,785 s).
  C4 = -0.000611 (se 0.000287, 95% [-0.001146, -0.000049], 90% [-0.001069, -0.000132], delta 0.0015) -> **equivalent**:
  the row-dependent stacker does NOT reproduce the Santander gain (+0.0202, supported) on the 4,000-label set. The
  Holm block is empty by construction (F1 is the Santander pair alone), F2 is interpreted because C4 is equivalent,
  and C2 = +0.017318 [0.016245, 0.018337] keeps the unweighted arm with the same stacker ahead. C1 = +0.000414
  (interval crosses zero), C3 = -0.006879, i.e. on Instacart the stacker HURTS the unweighted arm relative to its own
  isotonic map. MAP@7 on the evaluation rows: S_raw 0.001268, S_iso 0.225396, S_sepLR 0.226420, S_stacker 0.225810,
  N_iso 0.250007, N_stacker 0.243128. C* = 0.1 for all three families; 3,432 eligible labels, 400 in the C selection,
  568 labels on the isotonic few-positives fallback, none unconverged; PCA rank 32 explains 0.271 of the variance for
  S_stacker and 0.116 for N_stacker. Descriptively the stacker DOES order the ties (AUC 0.7171 over 3.41e9 tied
  positive-negative pairs, against 0.5 for every separable map; it reorders 0.5002 of 2.79e10 saturated within-row
  pairs) -- the order inside the ties is real and buys no MAP@7. Input hashes match instacart_ladder.json exactly
  (weighted 9802c185..., unweighted 0c576041...). Reading: the fitted advantage is real in log-loss (OOF 183,804 for
  the stacker against 190,210 for the separable model) but does not reach the top-7 ranking. This is the honest
  second dataset for RQ3 and is now stated in S8; deviations C14 records the run.
- 2026-09-16 CI FAILURE AND ITS CAUSE (a02a7a3, 6503ae2, 04da52a all red before this was found). The six run_meta.json
  files copied from the second machine carried CRLF. Git normalises them to LF in the index (.gitattributes
  `* text=auto eol=lf`), but scripts/export_public_release.py hashes WORKING-TREE bytes, so the manifest recorded the
  CRLF hashes and `--check` failed on the Linux runner with "SHA256SUMS.txt is stale" while passing on this machine.
  RELEASE_CHECKLIST step 7 names exactly this trap. Fix: rewrite the six files to LF, regenerate the manifest, and
  from now on run `git ls-files --eol | grep w/crlf` before regenerating it after importing any file from Drive.
- 2026-09-16 TIE-RULE SENSITIVITY ON THE INSTACART F2 CONTRAST (optional; the plan fixes the check for primary
  contrasts and this one is secondary). Second machine at f2954be, 5,376 s. Two results. First, the run reproduced
  the earlier Instacart result with ZERO differing leaves outside the metadata and the new field, so the F2 outcome
  (C4 = -0.000611, equivalent) is deterministic on that machine across two commits. Second, the contrast is identical
  under all five permutations of the label order (spread 0.000000) and so is the separable comparator's MAP@7
  (0.226420 every time), while the control -- the collapsed weighted raw arm -- ranges over 0.000732 to 0.001243,
  a factor of 1.7 on its own scale. Both datasets therefore give the same reading: the tie rule moves the arm whose
  cells are tied and leaves the registered contrast untouched, because the separable comparator scores each label
  through its own cross-fitted isotonic map and cells stored at 1.0 in different labels are never tied with one
  another. S8 states it, deviations C19 records it as the optional run it was.
- 2026-09-17 DRAFTS C''' TO C8 AND THE EASYCHAIR TEXT. After the re-audit (unit U1, 327ae42) the paper was rewritten
  in drafts C''' (4ee1b21, f1e97e3), C4-C7 and C8 (188f728), each followed by a claim-by-claim fact check against the
  canonical JSON and a blind simulated review (docs/audits/version_ranking_2026-09-17/review_points.md, rounds 1-7).
  No model was trained; every new number is a re-aggregation of existing canonical JSON recorded in deviation C31.
  C8: title "When Weighted Odds Fail: Diagnosing Class-Weight Slippage in One-vs-Rest Top-K Ranking"; thesis that
  trained boosters break the textbook inverse in both directions (uncapped: more than promised, also at w=sqrt(r);
  capped Santander: less, and Theorem 1(c) orders labels by prevalence); questions table dropped (ladder is Table 1);
  T4 stated as registered; Recipe (2) recommends the twin (T6); abstract ends on the evaluation contract and the
  selected-cap twin lead in single runs; Instacart share with its tie note kept in the abstract (T2). The author
  approved C8 for EasyChair (paste by 2026-09-21 23:59 GMT from publications/ecir/submission/). Round 7 ranked C8
  first (3.06) among the eleven ECIR versions since 09-13. Draft branches ecir27-c3-draft and ecir27-c4-merge were
  fast-forwarded into ecir27 and deleted; handoff docs/handoff_2026-09-17_session_close.md.
- 2026-09-19/20 START CONTROL, FREEZE TEXT AND PRESENTATION REVISION. Handoffs: docs/handoff_2026-09-19_start_control.md
  and docs/handoff_2026-09-20_presentation_revision.md (read the latter first). Source cd985c2 carries the author's
  title ("Class Weights, Start Rule, and Textbook Inverse") and abstract (262 words); source d9e227f is a presentation
  revision of the body (deviation C41 (m)) with the same title, abstract and numbers.
- 2026-09-20 EASYCHAIR SUBMISSION 75 UPDATED by the author for the abstract deadline (last update Sep 20, 03:31
  EasyChair time; screenshot checked against publications/ecir/submission/ at cd985c2 = d9e227f for these files):
  title, abstract (262 words) and the six keywords identical to title.txt, abstract.txt and keywords.txt; track
  "ECIR'27 - Full papers"; topics unchanged (Machine Learning and Large Language Models for IR; Recommender systems);
  student paper yes; participation yes; open-source libraries yes (LightGBM, XGBoost, scikit-learn, PyTorch, NumPy,
  SciPy, pandas); public data yes (the two Kaggle datasets and the twelve MULAN sets as listed on 09-14); own dataset
  no / does not apply; source code yes; developed models no; GPUs yes; plagiarism check yes; GenAI use; author
  conflicts none. The title no longer repeats the first public version's title. The Paper field still holds the PDF
  uploaded on Sep 14, 13:50, which is superseded: replace it at the 10-03 upload.
  FREEZE RECORD: the EasyChair title, abstract and keywords are frozen as registered. They change only together with
  the body after the analysis freeze (T_a = 2026-09-24T03:00Z), if the registered outcome requires it (the
  outcome-dependent sentences are listed in the 09-20 handoff, open item 5) and if EasyChair still accepts edits;
  any change is recorded in prereg/deviations.md. Working label of the current build: V2 = source d9e227f with
  submission checksums 959453d (V1 = cd985c2 with 0073d13).
- 2026-09-20 V3 IS THE OFFICIAL WORKING VERSION. Source 1176443 (sentence-level round, deviation C41 (n)), submission
  checksums d293433, body on page 12, supplement 22 pages, title / abstract / keywords identical to EasyChair
  Submission 75 (262 words). Tags: `ecir27-v3-baseline-2026-09-20` (3fb5c91) and `ecir27-v3-official-2026-09-20` (this
  entry), both on the private remote only. The author's copies are in the Drive folders `V3_1176443_2026-09-20/` and
  `current/`; the two older PDFs that still lay in `publications/ecir/submission/` (the V1 build, archived) were removed
  so that only the official build can be uploaded. The day's findings, the outcome table and the open items are in
  `docs/audits/2026-09-20_review_rounds.md`; start from `docs/handoff_2026-09-20_presentation_revision.md`. The title and
  the abstract are frozen by the author on 2026-09-21 (abstract deadline 23:59 GMT); until then they may still be
  revised, and any revision has to hold under every registered outcome, because the draws are analysed only on 09-24.
- 2026-09-20 V4: source 9ba86a6 (deviation C41 (o)), submission checksums 83d4912. Intervals for the capped slippage
  (code/slippage_bootstrap.py, three new result files, a new table in Supp. S8; all 11 intervals exclude zero,
  Instacart at c = 5 only just), the sign conventions of Table 1 in its row labels, "step budget" in Figure 2, the two
  draw sets named, two fallbacks named at first use. Body on page 12 in the filled layout proof, supplement 22 pages,
  anonymous-mirror export passes. Title, abstract and keywords are unchanged and still identical to EasyChair
  Submission 75. Open for the author before the abstract deadline (2026-09-21 23:59 GMT): the frozen abstract with four
  small edits (it won a blind pair against the frozen text, slightly; text in the Drive folder `V4_9ba86a6_2026-09-20/`)
  and the keyword question (an audit advises against dropping "probability calibration" and "score normalization",
  the paper's calibration and IR bidding signals). V3 stays tagged as the fallback.
- 2026-09-21 V5 = THE TEXT FOR THE FREEZE: source 759bf66 (deviation C41 (p)), submission checksums in the commit that
  follows it. The author chose the frozen abstract with four edits (269 words: "training budget" twice, "in single
  full-data runs" at the head of the start clause, "whose outcome the paper reports") and kept the title and the
  keywords. Body on page 12 in the filled layout proof, supplement 22 pages. The author pastes the abstract into
  EasyChair Submission 75 before 2026-09-21 23:59 GMT; `publications/ecir/submission/abstract.txt` is the text to paste.
  The scratch worktrees and test branches of 2026-09-20 were removed after their patches were archived on Drive.
- 2026-09-21 V6: source 2a73e6a (deviation C41 (q)), submission checksums 9f8c86b. Thirty independent blind reviews of V1
  to V5 (six readers per version, one version per reader) found no version better than another within reader noise
  (overall 5.4 to 5.7) and the same defects in all five; V6 fixes the factual ones and adds two pieces of evidence from
  existing files (the range of the uncapped slippage over the six registered draws; a customer bootstrap of the capped
  Santander twin comparisons, 24 of 24 verdicts unchanged). Body on page 12 in the filled layout proof, supplement 23
  pages. Title, abstract (269 words, the text for the freeze) and keywords unchanged. V5 stays tagged as the fallback.
- 2026-09-22 BODY REVISION, PHASES (author's approvals of 2026-09-22). An external review of the v2 layout proof
  proposed twelve body changes (C1 to C12). Phase 0, before T_a: C4' only, the roadmap pointer correction in group
  N2 of `patch_narrative.py` (runbook section 2e-bis, manifest revision 6). Phase 1: the analysis day, no structural
  change. Phase 2, 2026-09-25 to 10-02, with the real numbers and the real page budget, in this order:
  (1) C3', the start paragraph of Section 6 - the item every reader has named since V6 - as a small table or a tight
  subsection, keeping the Section 3 start paragraph's ending intact (a registered fill contradicts it otherwise);
  (2) C2', compressing the Contributions without undoing the significance layer; (3) C5, Related Work forward with
  three sub-headings and no new citations, its cost on pages 1-3 paid for on pages 11-12; (4) C10-lite, a notation
  table in the supplement with one pointer from the body; (5) C12, the anonymous URL as a first-page footnote, only
  if the measured cost is not positive; (6) the plain-language parts of C11 (`dead label`, `realized share`, `N0`).
  One measurement decides the medium of (1): a compressed configuration map with the start among its axes, measured
  against the real page budget - at 12 lines or less it becomes C3's medium, otherwise C3' is the small table and the
  map is dropped.
  Rejected on the record, with reasons: C1, replacing Figure 1 with a concept figure (two measured tests this week
  lost readers; the float already carries the scope strip and Figure 2 carries the mechanism); C6, a new venue-fit
  paragraph in Section 1 (the first paragraph already frames the problem as cross-collection score comparability
  with the same citations, and a line there costs about six at the end); C7, promoting the external-validity
  material (the scope layer did it); C8, moving the evidence-tier labels into captions and footnotes (the tier
  travels with the number) and consolidating four Limitations headings into three (no measured gain); the part of
  C11 that would downgrade "matched-twin audit" (the deliverable's name, preferred by 9 of 9 paired readers);
  and the hedge purge (the registered word "indeterminate" is in the frozen abstract).
  Closed, not deferred: subordinating Section 5 under the abstract's protocol sentence by demoting the section. The
  review's premise was that Section 5 has no anchor in the abstract; it does, through the sentence "calibrating only
  the weighted ranker can reverse a verdict", which Proposition 2 and the per-label calibration result ground. With
  the premise gone the demotion carries risk and no motive (author's ruling, 2026-09-22).
- 2026-09-21 V6.1 = CURRENT: source d9acf23, submission checksums 2f0f144. Six blind reviews of V6 with the rubric of the
  version comparison: overall 5.82 (sd 0.34; V1 to V5 pooled 5.52, V5 5.55), clarity 4.97 (V5 4.40), five of six weak
  accept, and none of the three defects every earlier version shared was reported again. Their new findings are in
  this commit (the unit of the low-cap calibrated gap in Section 5; the vocabulary and the evidence tiers of the T4
  paragraph). What every reader still names, and what needs page space after the analysis freeze: the start paragraph
  of Section 6 (four start configurations, signed gaps under two conventions, no table), several names for the
  shifted-twin quantities, 25 pointers to "(Supp. S8)", single runs.
- 2026-09-21 V6.2 = CURRENT: source 7fcf042 (supplement only: ledger row P34 and the S8 index), checksums f85c99b; the main
  PDF text is that of V6.1. Re-review of V6.1: six independent blind readers 5.75 (sd 0.50; V6 5.82, V1 to V5 pooled
  5.52), no verified error; four blind paired comparisons against V5 with the newer version hidden, all four for V6.1
  (one moderate, three slight). Readers' remaining regressions of V6.1 against V5 are matters of taste that cost
  nothing to leave ("Rows 2 and 3", "the prediction") and the density of Section 3; the open structural items are
  unchanged (start paragraph of Section 6, names of the shifted-twin quantities, pointers to S8, single runs).
- 2026-09-21 FINAL CHECK BEFORE THE ABSTRACT FREEZE (V6.2, no source change). (1) Reader variance: the main text of V6,
  V6.1 and V6.2 differs by one word, so three rounds of six blind readers are a test-retest of one manuscript: overall
  5.82 / 5.75 / 5.63, clarity 4.97 / 4.57 / 5.08; the standard deviation between round means is 0.10 (overall) and 0.27
  (clarity), so the 4.97 of the first round was not an outlier and the 4.57 of the second was the low draw. Pooled 18
  reads against the 30 reads of V1 to V5: clarity +0.53 (3.2 standard errors), soundness +0.36 (3.4), coherence +0.34
  (2.8), overall +0.21 (1.4, not resolved); the gain sits with the opus and sonnet readers (clarity +0.8 each), the other
  vendor's model does not move. 11 of 18 weak accept, 3 borderline, 4 weak reject. (2) Title, abstract, keywords: three
  sentence-by-sentence audits against the body (two models and the other vendor's): every sentence supported, none
  dependent on the outcome of the replication, the start never causal, 269 words. Their proposals, not applied: the
  plain-text minus sign in "n-/n+" (EasyChair displayed the same character correctly on 09-20), "tail-utility test" for
  "rare-label test" (one auditor for, one against, blind bidders read "rare-label" more easily), and the scope of "each
  weighted configuration" (the replication covers the three settings at the selected caps; defensible as written).
  Blind bidders still give the abstract a clarity of 3.8 to 3.9 for its density; every rewrite of the theorem sentence
  lost a blind pair on 09-20, so it stays. (3) Mechanical: abstract.txt equals a fresh derivation from main.tex, title
  tests pass, PDFs carry no author metadata or identifying string, all fonts embedded, checksums verify.
- 2026-09-21 EASYCHAIR SUBMISSION 75 UPDATED BY THE AUTHOR AND FROZEN (last update Sep 21, 02:15 EasyChair time;
  screenshot read against publications/ecir/submission/ at 7fcf042): the abstract is the 269-word text of
  abstract.txt ("training budget" at both mentions, "in single full-data runs from its weighted prior", "on Instacart,
  the capped twin still leads.", "That comparison, whose outcome the paper reports, governs", "a registered rare-label
  test was indeterminate"; the minus sign of "n-/n+" displays correctly); title and the six keywords identical to
  title.txt and keywords.txt; track "ECIR'27 - Full papers"; topics Machine Learning and Large Language Models for IR,
  Recommender systems; student paper yes; participation yes; open-source libraries yes (LightGBM, XGBoost,
  scikit-learn, PyTorch, NumPy, SciPy, pandas); public data yes (Santander, Instacart, the twelve MULAN sets); own
  dataset no / does not apply; source code yes; developed models no; GPUs yes; plagiarism software yes; GenAI use;
  author conflicts none. The Paper field still holds the PDF of Sep 14, 13:50, which is superseded: replace it at the
  10-03 upload (EasyChair's automatic keyphrases are computed from that old PDF and will change with it).
  FREEZE RECORD: title, abstract and keywords are frozen as registered on 2026-09-21. The check was made by reading a
  screenshot, so it covers the wording, not every character. After the abstract deadline they change only if the
  registered outcome makes a sentence false, if EasyChair still accepts the edit, and with a record in
  prereg/deviations.md; the abstract audits of 09-21 found no sentence that depends on the outcome.
- 2026-09-21 AFTER THE FREEZE, UNTIL THE ANALYSIS: no rewriting of the body; upkeep only (deviation C42). Done the same day
  after a read-only audit of four areas: (1) tooling, 596054a: the provenance check and the build's placeholder
  switch, both certain to fail on 2026-09-24, repaired and tested; a pre-push hook that refuses the review branch on
  the public remote; (2) 4c33b5e: the analysis-day runbook completed and `docs/ecir_capsel_hand_wording.md` PROPOSED
  (the fill script, which must not be modified, prints a wrong cross-setting sentence for combinations such as R1,
  R1, R3; the author's ruling on it and on two causal start-control clauses is needed BEFORE T_a); (3) V6.3 =
  source 8af3f16, checksums 259614b: supplement only, 24 pages, wording and ledger corrected, no number changed, main
  PDF text identical to V6.2; (4) housekeeping: two local tags and main pushed to the private remote, a merged
  branch deleted, the Drive folder indexed and its stale 262-word abstract moved to an archive folder.
  STILL OPEN before T_a: the author's ruling on the hand wording; a `--reference-only` timing pass on workstation A;
  both machines on one commit. After T_a: Delta0 and category columns for Table S-D, the plan's section 8 and 10
  outputs that have no slot yet, evidence labels on a dozen older supplement paragraphs.
- 2026-09-21 (evening) V6.4 = source 99779e5, checksums 3f898b0: supplement only (25 pages; main PDF text identical to
  V6.3), deviation C42 (h). An external mock review and idea list were fact-checked against the repository: the
  measurement / explanation / decision hierarchy it proposes has been in the paper since V2; its valid points were
  the arm names across sections, the ledger placement and the ledger's process wording. Done: names paragraph, ledger
  before the proofs, and a new descriptive result (classical score normalizations of metasearch: far below the
  label-fitted map, and harmful on the twins and the capped arms). Prepared outside the repository, in the author's
  Drive folder `narrative_plan_2026-09-21/`: five outcome-conditional packages (fills by the approved hand wording
  plus one replacement of Contribution 3's last sentence), each measured on the filled layout (three fit as they are,
  two need one named cut); a per-label mock of Figure 2 from released files; a neutral rewording of four ledger rows
  (proposal). By the author's decision the body is changed only together with the fills on the analysis day, and
  every push is confirmed with the author first.
- 2026-09-21 (night) V6.5 = source 8690b28 (supplement ledger wording and row order; deviation C42 (i)), checksums
  c8c276a; main PDF text unchanged. READY FOR THE ANALYSIS DAY, prepared in the author's Drive folder
  `narrative_plan_2026-09-21/` and NOT applied to the repository (the body changes only together with the fills):
  (1) `apply_fig2_per_label.py`: Figure 2 becomes a per-label plot at the same size (x = ln w_j, y = realized share at
  the selected cap for W and W0, from the released-pair block of capsel_extra.json) with its caption; the author
  chose this version; (2) `make_outcome_packages.py` and `outcome_packages_with_new_fig2/`: for five hypothetical
  outcomes the six fills by the approved hand wording plus one replacement of Contribution 3's last sentence (at most
  about 30 words: page 3 has no spare line), each measured on the filled layout with the new figure: all five end on
  page 12, the reversal and the mixed outcome with the Conclusion cut "like longer training on Santander" and the
  short Conclusion clause of the hand-wording file; (3) one clause for the body on the classical score normalizations
  (Supp. S8) if a line is free. Third-party timestamps (OpenTimestamps) of the plan, the hand wording, the deviation
  log and the manifest were made at ad11237; files changed since then are stamped again after the next push.
- 2026-09-21 (late night) Assessment under the official ECIR form and the revision prepared for the analysis day:
  `docs/audits/2026-09-21_assessment_and_prepared_revision.md`. In short: 25 independent reviews of five
  hypothetical outcome packages all land at weak reject with Findings supported (acceptance probability 0.23,
  clarity 2.2 of 5); the outcome does not decide the verdict; ten recurring objections were checked against the
  repository and each is only partly right; a revision of wording, Figure 1 and Table 1 was prepared, page-measured
  for all five outcomes and preferred by 10 of 10 paired readers, while absolute scores did not move; reordering the
  contributions was measured to be worse and is not applied. The descriptive per-draw slippage script
  (`code/capsel_draw_slippage.py`, commits 2cad700 and c75f3e6, deviation C42 (j) at ec5afb9) is the evidence that
  can still be added without new training. Nothing is applied to `main.tex` before 2026-09-24; the author decides
  then what to apply and whether to register an extension.
