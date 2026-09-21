# 2026-09-20: review rounds on the ECIR body, what they found and what they decide for 2026-09-24

Read after `docs/handoff_2026-09-20_presentation_revision.md`. This file keeps the findings of one working day so that
they survive the session: the scores, the reject reasons that wording cannot move, the rules learned, and what each
registered outcome will require of the text. Reports, proofs and patches are archived outside the repository in the
author's Drive folder `ecir27_pdf/` (sub-folders named below); nothing here depends on them.

No result of the registered replication is known or used anywhere in this file. Every "outcome" below is hypothetical.

## Versions

| label | source | checksums | what |
|---|---|---|---|
| V1 | cd985c2 | 0073d13 | the author's title and abstract for the freeze; registered on EasyChair 2026-09-20 |
| V2 | d9e227f | 959453d | presentation revision of the body (deviation C41 (m)) |
| V3 | 1176443 | d293433 | sentence-level round (deviation C41 (n)); official working version (tag) |
| V6.5 | 8690b28 | c8c276a | supplement ledger wording and row order, short Conclusion clause in the hand-wording file (C42 (i)); main PDF text unchanged; current |
| V6.4 | 99779e5 | 3f898b0 | supplement only (C42 (h)): arm names, ledger placement, classical score normalizations; 25 pages; main PDF text as V6.3; current |
| V6.3 | 8af3f16 | 259614b | supplement only (C42 (f)): wording, ledger, names and labels; 24 pages; main PDF text as V6.2; current |
| V6.2 | 7fcf042 | f85c99b | supplement only: ledger row P34 lists the added numbers, S8 index wording; current |
| V6.1 | d9acf23 | 2f0f144 | unit of the low-cap gap; vocabulary and evidence tiers of the T4 paragraph; current |
| V6 | 2a73e6a | 9f8c86b | defects shared by every version fixed; two additions from existing files (deviation C41 (q)); title, abstract, keywords unchanged |
| V5 | 759bf66 | the commit after it | the abstract for the freeze: four edits to the registered text (deviation C41 (p)); title and keywords unchanged |
| V4 | 9ba86a6 | 83d4912 | intervals for the capped slippage and presentation fixes (deviation C41 (o)); title, abstract, keywords unchanged |

Title, abstract and keywords are identical in V1-V4 and on EasyChair (Submission 75) as of 2026-09-20; V5 changes the abstract in four places, V5 to V6.2 share that text, and the author put it on EasyChair on 2026-09-21 (02:15 EasyChair time), where it is frozen. They change only together with
the body after the analysis freeze, if the registered outcome requires it.

## Review rounds (scale: 5 = borderline ECIR full paper, 7 = clear accept; overall is holistic)

| round | what was read | reviewers | overall | note |
|---|---|---|---|---|
| abstract-only ranking | title + abstract among 20 accepted ECIR 2026 / CIKM 2025 abstracts | 5 roles x 2 venues | rank 2-3 of 21 | strong on rigor and transparency, weak on clarity; abstract-only |
| abstract pairwise | frozen abstract vs a version with terms defined in apposition | 6 + 4 | 4-1-1, then 4-0 | the defining version wins only if every scope qualifier stays |
| blind full read, V1 vs restructured draft | whole paper, replication treated as a placeholder | 2 + 2 | 4.6 / 5.6 vs 4.4 / 5.1 | difference inside reviewer noise |
| blind full read, V2 vs V3 candidate | same | 1 + 1 | 4.7 vs 4.9 | R5 3.5 -> 4.0, R6 5.0 -> 5.5; no axis down by more than 0.1 |
| paired comparison V2 / V3 | both, not told which is newer | 1 | slight preference for V3 | copy-edit level, not decision level |
| outcome reassessment | V2 with five hypothetical outcomes filled in, reviewer told it is hypothetical and asked what must change | 5 | 5.9-6.6 | main line survives every outcome |
| blind full read, V3 with outcomes S2 and S4 filled in | fills treated as the real result; outcome-dependent sentences NOT rewritten; Figure 3 drawn from synthetic values | 2 + 2 | S2: 4.3 / 5.6; S4: 4.8 / 5.6 | fill-only is not enough under a null or a reversal |
| panel on the official V3 | whole paper (2), abstract only (2), consistency, outcome robustness | 6 | 5.4 / 5.6 | clarity 4.2 / 4.3; asked for intervals on the capped slippage, sign conventions in Table 1, the two draw sets named |
| abstract, blind: frozen text vs a 256-word rewrite vs a hybrid | abstract only | 2 + 2 | frozen text first with both readers | the rewrite dropped the unfavourable Instacart run and was read as selective |
| abstract, blind: frozen text vs frozen text with four small edits | abstract only | 2 | the edited text, slightly, with both | the gain is disclosure ("single full-data runs" scoped to both datasets), not clarity |
| thirty independent blind reviews, V1 to V5 | whole paper, one version per reader, common rubric with a coherence axis | 6 per version (2 + 2 + 2 runs of another vendor's model) | 5.45 / 5.65 / 5.38 / 5.58 / 5.55 | no version better within reader noise (sd 0.5-0.7); the same defects in all five; experiments axis 5.32 -> 5.88 |
| six blind reviews of V6 | same rubric as the version comparison | 2 + 2 + 2 | 5.82 (sd 0.34) | clarity 4.97 against 4.40 for V5; five of six weak accept; the three shared defects not reported again; every reader names the start paragraph of Section 6 |
| re-review of V6.1 | six independent blind reviews (common rubric) and four blind paired comparisons with V5 | 2 + 2 + 2, and 1 + 1 + 2 | 5.75 (sd 0.50); 4 of 4 prefer V6.1 | no verified error in V6.1; paired readers list five errors of V5 that V6.1 removed |
| final check before the abstract freeze | V6.2: six more independent blind reviews (test-retest with V6 and V6.1), three abstract-versus-body audits, two blind abstract reads | 6 + 3 + 2 | 5.63; pooled 18 reads 5.73, clarity 4.87 | between-round sd 0.10 overall, 0.27 clarity; abstract: every sentence supported and outcome-robust, no edit applied |

An external review that scored V1 and the restructured draft 8.39 and 8.63 was not reproduced by any calibrated reader.

## Reject reasons that every blind reader gave and that wording does not move

1. The deciding differences are single full-data runs with one seed; the bootstraps hold both trained models fixed.
2. The five draws are 90% subsamples of one training set (about 81% overlap); "replication" reads stronger than the
   design. The margin of 0.005 MAP@7 is not justified from cost or noise in the body.
3. The headline collapse needs three things at once: no cap or a small cap, the default start, and T = 60. The paper's
   own runs close the gap with any one fix (weighted-prior start, T = 300 / 600).
4. The cap-selection rule was registered after its output on the full data was known (disclosed; reviewers still count it).
5. The 11 public benchmarks point both ways and appear only in the Limitations.
6. All Instacart models lose to a repeat-purchase baseline.
Only the registered fills can raise R3; a new-seed or registered longer-training run was the most frequent request and
is outside what the plan allows before the freeze.

## What the theorem and the numbers survived

Every blind reader who checked the mathematics found it correct: Proposition 1, Corollary 1, Definition 1, Theorem
1(a)(b)(c) with the thresholds T*eta*c, 2*T*eta*c, 4*T*eta*c, the sketch of (c), the arithmetic of Figure 1 and
Table 1, the budget lines of Figure 2. An evidence map of 118 claims traced 53 macros to their result-file keys without
a mismatch in value, sign, protocol or row set.

## Rules learned (keep)

- Page cost is lumpy: floats move. One added line on pages 1-3 or 8 can push six lines past page 12; cuts near the
  start help only together with cuts on pages 11-12. Measure with the filled layout proof; never estimate.
- The Recipe keeps its step numbers (plan section 11 anchors the verdict to "Recipe step 2"); step (2) is untouchable.
- The Section 3 start paragraph must end with the Instacart sentence before `[START-CONTROL]`: every registered fill
  contradicts the Santander LightGBM sentence if it follows that one.
- "deployable" in the repeat-purchase sentence is load-bearing (an in-sample ceiling of the Instacart twin, 0.316,
  exceeds the baseline's 0.303).
- The registered word for the tail-utility outcome is "indeterminate" (C25), never "inconclusive"; its achieved
  power of 1.00 belongs to the PSP@7 contrast only.
- Supplement S7 = material the body refers to (cap sweeps, incl. the inversion at the selected cap); S8 = additional
  results (single-precision statement, raw-margin arm, start control, T3, G3a); S9 = proofs. S9 calls the step cap,
  not the overshoot of positive-heavy leaves, a heuristic.
- Theorem 1(a) is a sufficient condition. The start is "a major boundary condition", never a cause; no sentence of
  the form "the start explains X% of the gap". Saturation is "not by the float32 cast", never "not by rounding".
- The coined compound of the first public title must not appear in a heading or a prominent sentence; the anonymity
  check screens only its two-word form.
- The Instacart start control is "not registered (dated)".
- Figure 1's first row prints "raw ... (o calibrated twin ...)"; the older label was read as the bar value by two readers.

## What each registered outcome will require (hypothetical; chosen only after the freeze)

Outcome-dependent sentences in V3: the abstract's start sentence ("... on Instacart, the capped twin still leads in the
full-data run") and its last-but-one sentence; the last sentence of Contribution 3; Section 6 "the twin's full-data lead
is +0.0035, inside the margin"; the Conclusion's "on Instacart the twin still leads (single full-data runs)".

| hypothetical outcome | main line | what must change besides the fills |
|---|---|---|
| S1: twin beyond the margin everywhere, registered start control inside it | stronger | state the registered result in the abstract and Contribution 3; scope the control to Santander LightGBM next to each fill |
| S2: every setting inside the margin | survives; the mechanism is untouched | put the null up front (abstract, Introduction, Conclusion); explain or withdraw the full-data gaps that sit 3-10 times outside the margin; say what five draws can and cannot detect |
| S3: mixed (R1, R4, R5) | survives | one line too long on page 12 (cut the Conclusion's restatement); one scope sentence against the title |
| S4: the weighted arm leads on Instacart and the registered control leads | the comparison layer is stronger, the "fail" rhetoric weaker | abstract must change in two places; Section 6's "+0.0035, inside the margin" becomes false; say in the Introduction that "fail" means the shift is not realized, not that a weight cannot pay; report the Santander null beside the Instacart reversal |
| S5: the registered control still trails | decisively stronger on the verdict | the abstract's "major boundary condition" sentence must change (the start changes the mechanism, not the verdict) |

In every case each number keeps its regime (capped or uncapped) and its evidence tier (one full-data run or registered
draws) in the same clause. Under S2 and S4 a fill-only revision was read as weak reject by the stricter reader: the
outcome-specific rewrite is mandatory, not optional.

## Open items

1. `code/fill_case_sentences.py`: four branches say "at least one setting" (plan section 10 excludes it) and the R1/R4
   branch makes a cross-setting statement; resolve by the plan's wording at the dry run and record it.
2. RESOLVED 2026-09-21 (deviation C41 (q)): the registered T4 rule is an implication and held for the 2 qualifying
   pairs; the median share is below one half in 8 of the 11 capped settings (a count made after the results). Section 6
   now states the reading in the registered direction and the supplement carries the count.
3. The abstract says "budget" where the body now separates "training budget" and "step budget"; the abstract's terms
   appear before their definitions (every blind reader). Both wait for the unfrozen abstract.
4. Evidence the body does not use (needs macros or lines): quartiles of W0's realized share (0.91 to 0.97, 24 of 24
   labels), the tie-rule sensitivity of the collapse, the twin's own gain from a cap, a definition of Delta at first
   use, a two-decimal float32 saturation share.
5. Citations whose content should be checked against the source, first of all the XGBoost documentation (weight
   n-/n+ for ranking metrics; a finite `max_delta_step` when probabilities matter).
6. Anonymous mirror: the export works again (e0d4e61); the refresh with a new repository and slug is the author's step
   at about 10-01. The supplement's paragraph P4 still names the registered share with the coined compound.
7. EasyChair: the Paper field holds the superseded PDF of 09-14; replace at the upload. Whether title and abstract can
   still be edited after the abstract deadline has to be checked then.

## Where the material is (author's Drive, `ecir27_pdf/`)

`blind_rank_2026-09-20/`, `revtest_2026-09-20/`, `independent_eval_2026-09-20/`, `recommended_C_2026-09-20/`,
`outcome_scenarios_2026-09-20/`, `V2_d9e227f_2026-09-20/` (with `external_mock/`, `copyedit_candidate/`,
`sentence_round_R4/`), `V3_1176443_2026-09-20/` (with `test_S2_S4_filled/`), `session_archive_2026-09-20/` (patch
scripts, the outcome-proof builder, logs). `current/` and `VERSIONS.md` name the current build.

## Plan A ("finite-model audit" narrative), examined the same day: not applied

An external proposal asked for a narrative candidate on the line measurement, diagnosis, decision. Most of it is
already in V3 (three questions in the Introduction, Contribution 1 as an audit, the sketch of Theorem 1(c), the audit
sub-steps in Recipe (1), a Conclusion ordered contribution, finding, procedure). Baseline protected by the tag
`ecir27-v3-baseline-2026-09-20` (3fb5c91). The remaining elements were measured one at a time on the filled layout
proof of V3, in an isolated worktree:

| element | lines past page 12 when added alone |
|---|---|
| lead-in before Theorem 1 | 6.2 |
| start sentence inside the reading of parts (a), (b) | 6.2 |
| role sentence at the head of Section 5 | 3.0 |
| summary sentence at the end of Section 3 | 6.2 |
| rewritten Contribution 2 | 6.2 |
| Conclusion in three paragraphs | 0.6 |
| one paragraph heading of Section 6 as a question | 0.9 |

Removing the MLP near-zero sentence, compressing the milder-weight paragraph and the cost-sensitive sentence of Related
Work (about 3.5 lines) admits the Theorem 1 lead-in and nothing else. The rest needs about ten lines, which only
evidence can pay (a negative result, a registered check's numbers, citations). Narrative-only revisions measured
+0.2 overall inside reviewer noise on this paper, and every adversarial audit vetoed cuts of that kind, so the
elements are not applied. They belong to the revision after the analysis freeze, when the outcome-dependent sentences
are rewritten and page space has to be reallocated anyway. Two items of the proposal are rejected on the record:
the lead-in "restores the twin's ordering only if ..." (Theorem 1(a) is a sufficient condition) and the abstract it
quotes as frozen ("training budget", "n_{-,j}/n_{+,j}", "remained inconclusive"), which is not the text in the source or
on EasyChair; "inconclusive" is not the registered word (C25). An eight-step numbered Recipe stays rejected because
the plan anchors the verdict to "Recipe step 2".
