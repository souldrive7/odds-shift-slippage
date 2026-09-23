# PREREG_v3_rpop

Plain-text registration of R-POP, the popularity metrics of the analytic inverse. Measurement only; this file
governs only the output of `code/rpop.py` written after this file's commit.

```text
PREREG_v3_rpop — Popularity metrics for the inverse (R-POP)
Filed: 2026-09-23 (JST), before any of the metrics below were computed for any arm at either setting.

0. Inputs seen at filing time (disclosed in full)
(i)   The MAP@7 results already reported in the paper.
(ii)  Santander UNCAPPED W (isotonic-calibrated) and N (isotonic-calibrated): exposure Gini, catalog
      coverage@7 and tail recall@7 over the 8 labels with the fewest training positives, on the 70%
      evaluation rows of the test-split protocol (artifacts/results/canonical/santander_tail_utility.json,
      generated 2026-09-15). These are a different cap, different scores (calibrated) and different rows
      from the ones registered here, but Gini is the same metric family; Gini is therefore treated as
      EXPLORATORY in this registration (it was never part of the criterion).
(iii) rare_tercile_recall7 (recall@7 of the positives of the rarest-prevalence third of labels) of W, N and
      W0 at Santander c=2 and Instacart c=5 exists in capsel_extra.json and
      instacart_start_control_c5.json. The rare-tercile rule is not chosen for this registration: it was
      registered in PREREG_v2 section 7 and is already implemented in code/capsel_draws.py (lines 232-233)
      and code/tail_utility.py, both of which predate this filing. Its use here is inherited, not selected.
(iv)  MAP@7 of the analytic inversion applied to W and W0 (inversion_W, inversion_W0;
      code/capsel_extra.py:86) exists in the same two files.
(v)   Computed on 2026-09-23 for this filing, from training metadata only (run_meta.json: n_pos,
      scale_pos_weight, n_trees, learning_rate, max_delta_step), no prediction array read:
        Santander c=2: T*eta*c = 60*0.05*2 = 6; ln w_j ranges 4.36..15.93 (spread 11.56);
                       19.6% of label pairs differ by more than T*eta*c, 0% by more than 2*T*eta*c.
        Instacart c=5: T*eta*c = 60*0.05*5 = 15; ln w_j ranges 1.82..7.74 (spread 5.92);
                       0% of label pairs differ by more than T*eta*c.
      scale_pos_weight = (n_train - n_pos)/n_pos for every label, and W and N carry identical n_pos.
The session that files this registration did not open the values of (ii)-(iv). No ARP, no APLT, and no
metric of any kind for the INV arm's ranked list at c=2 or c=5 had been computed at filing time.

Scoping revision before filing. The draft criterion handed to this session required the direction on BOTH
datasets. Item (v) shows that at Instacart c=5 Theorem 1(c) guarantees nothing for any label pair, so a
both-datasets criterion could not tell "the theorem is wrong" from "the setting is outside its domain".
The criterion below was therefore scoped to Santander before filing, from the step budget and the
log-weight spread alone; no outcome metric was consulted. The draft was never committed.

1. Motivation
Theorem 1(c) states that for w_j = n_{-,j}/n_{+,j} under the shared start, subtracting ln w_j places any two
labels whose log-weights differ by more than the step budget T*eta*c into training-prevalence order in every
row, against a threshold twice as far for either arm alone. This registration tests the ranked-list
consequence that the theorem predicts. The prediction precedes the measurement; the metrics are new, the
claim is not.
All four arms are ranked on raw scores. Theorem 1(c) is a statement about logits, and per-label isotonic
regression absorbs any per-label monotone transform, so a calibrated INV coincides with a calibrated W: INV
exists only on raw scores.

2. Metric definitions (fixed at filing; not revised after measurement)
Popularity:       pi_j = n_pos,j / n_train from the W arm's run_meta.json (asserted equal to N's).
Ranked list:      top7 = numpy.argsort(-s, axis=1, kind="stable")[:, :7] on each arm's raw score s
                  (ties resolved by label column index, the paper's tie rule).
ARP:              per row, the mean of pi_j over the 7 listed labels; averaged over the evaluation rows.
Tail:             the rarest third of labels by training prevalence,
                  tail = numpy.argsort(pi, kind="stable")[: L // 3]  (Santander 8 of 24; Instacart 1,333
                  of 4,000). The same proportional rule on both datasets; 24/3 is an integer, so no
                  rounding choice arises at Santander. Inherited from PREREG_v2 section 7 (see 0(iii)).
APLT:             average percentage of long-tail items: per row, |top7 ∩ tail| / 7; averaged over the
                  evaluation rows. (Catalog coverage of the tail is not used: at Santander it moves in
                  steps of 1/8 and can tie or saturate for reasons unrelated to the mechanism.)
Gini:             over the exposure counts x_j = number of evaluation rows whose top7 contains j, for all L
                  labels including zero exposure; with x sorted ascending,
                  G = sum_i (2i - L - 1) x_(i) / (L * sum_i x_(i)), as in code/tail_utility.py
                  (descriptive()). Reported; exploratory (0(ii)); not part of the criterion.
Evaluation rows:  every test row with at least one positive (Y_te.sum(1) > 0), the row set of the
                  deployment protocol.

3. Arms (full-data runs; no draw is read)
  W    weighted, as trained (raw p_te).
  INV  W after subtracting ln w_j: s = logit(float64(p_te_W)) - ln w_j, w_j = scale_pos_weight of W's
       run_meta.json; logit as code/run_experiment.py:98 (clip at 1e-15). Not stored; computed in the run.
       The number of cells of p_te_W exactly equal to 0 or 1 is reported.
  N    unweighted twin at the same cap (raw p_te).
  W0   weighted, started at its weighted prior (LightGBM boost_from_average = False) (raw p_te).
Input arrays, pinned by SHA-256 (from data/PRIMARY_ARRAYS.sha256 and the _meta.inputs of released results):
  Santander (C:\dev\msc-thesis\experiments\santander_product_proxy\)
    W   outputs_matched_pair\weighted_mds2\predictions.npz        f152f305f7f056fc62ad59c5cbde5e2ed920a9002b2f8ed83c4af1243c480d10
    N   outputs_matched_pair\unweighted_mds2\predictions.npz      ff84caa78fb548c82cf7c0a25a22ab63460c226d07401c943a0a60c0262d5828
    W0  outputs_capsel_draws\weighted_bfa0_mds2\predictions.npz   fe42c584ddd8e7aaed847df6896a97cecf5bca11050cafe539def4b9fe5b4d42
  Instacart (C:\dev\msc-thesis\experiments\instacart_product\)
    W   outputs_matched_pair\weighted_mds5\predictions.npz        490893e195987308c6f4ec91bbcc384aa895f06a80c16d54902b4dd8e16d9007
    N   outputs_matched_pair\unweighted_mds5\predictions.npz      07788e8d60885d8b18661480d7770aa944e4b10413dd36f15a31fb4530077f2b
    W0  copied read-only from workstation A to C:\dev\regpop_inputs\instacart_weighted_bfa0_mds5\
        (source outputs_capsel_draws\weighted_bfa0_mds5\predictions.npz on A)
                                                                  d1795d3673708ce2052e4ff9840476c37bd840cfc470d47a7b84aebf4e2732da
A hash mismatch, a Y_te that differs between arms, or ln w_j that differs between W and W0 stops the run for
that setting; nothing is substituted and no arm is retrained.

4. Settings
Santander, LightGBM, c = 2 (the validation-selected cap).
Instacart, LightGBM, c = 5 (the validation-selected cap).
No other cap, learner or dataset is measured under this registration.

5. Pass criterion (direction only)
Primary (confirmatory) setting: Santander, LightGBM, c = 2.
  Here T*eta*c = 6 and the ln w spread is 11.56; 19.6% of label pairs exceed T*eta*c, so Theorem 1(c)
  binds for those pairs.
The prediction is confirmed if BOTH hold on Santander, strictly:
  (1) ARP(INV) > ARP(N)
  (2) APLT(INV) < APLT(N)
Ties count as failure. Gini is reported but is not part of the criterion.
No effect-size threshold is set: Theorem 1(c) predicts a direction, not a magnitude. Observed values are
reported as measured, whatever their size.

Secondary (out-of-domain probe) setting: Instacart, LightGBM, c = 5.
  Here T*eta*c = 15 exceeds the ln w spread of 5.92, so Theorem 1(c) is vacuous: it guarantees nothing for
  any label pair at this cap. This setting is measured and reported in full, with the same metrics and
  arms, as a probe of whether the direction survives outside the theorem's domain.
  Its outcome has NO bearing on the pass criterion. It is reported whatever the Santander outcome is.
  This scoping was fixed before measurement, from the step budget and the log-weight spread alone; no
  outcome metric was consulted.

6. Outcome categories (Santander only)
  P1  Both conditions hold           -> confirmed
  P2  Exactly one condition holds    -> partial
  P3  Neither condition holds        -> not confirmed
The Instacart direction is reported alongside, labelled out-of-domain.

7. Single shot
Each setting is measured once. Metric definitions, tail boundary, arms, caps and evaluation rows are not
revised after any value is seen. No additional popularity metric is added after this filing.
Order: Santander c=2 is run first; Instacart c=5 is run once its W0 array has been copied and its SHA-256
verified. The Instacart result is reported whatever the Santander result is, so the split order leaves no
room for selection. code/rpop.py keeps one completion record per setting (santander_mds2, instacart_mds5)
in artifacts/results/regpop/rpop_invocations.log and refuses a second measurement of a completed setting.

8. Consequence
P1 -> a table and 3-4 sentences enter Section 4 as quantification of the prevalence-order claim the
      Abstract already states, reported as holding in the setting where Theorem 1(c) binds, with the
      Instacart result reported alongside as out-of-domain. One sentence in Related Work and one in the
      Conclusion note that this is the same failure mode as popularity bias [Abd17], phrased as an
      interpretation, not as a new empirical claim. The Abstract, title and Contributions are not changed.
P2 -> reported as partial, naming which condition held; no Related Work or Conclusion sentence.
P3 -> the layer is discarded. The result is recorded here and used to decide whether the popularity
      framing is pursued in a later version.

9. Provenance
This file's commit precedes the first invocation of code/rpop.py on real arrays (its --selftest reads
synthetic arrays only and also runs after this commit). Every result records the code commit, the
uncommitted-changes flag (a run with uncommitted changes is refused), this file's commit, the input
SHA-256 values, python/numpy versions and the machine code (B). Outputs go only to
artifacts/results/regpop/; the prediction arrays are opened read-only and no existing file is written.
Any change to a rule after this commit makes the affected item exploratory and is logged in this file
under a dated "Deviations" heading.
```

## Deviations — 2026-09-23 (correction of the filing record; no rule changed)

Recorded after the Santander measurement (commit 796286c) and before the Instacart measurement. It changes no
definition, arm, cap, row set, criterion or category; it corrects what section 0 says was seen before filing.

1. Section 0 states "The session that files this registration did not open the values of (ii)-(iv)". That is
   wrong for (ii). Before filing, this session printed the `descriptive` block of
   artifacts/results/canonical/santander_tail_utility.json, i.e. for Santander UNCAPPED isotonic-calibrated
   W and N on the test-split evaluation rows: catalog coverage@7, exposure Gini and tail recall@7. For (iii)
   and (iv) only key names and their counts were listed; no value was printed. Gini was already exploratory
   under section 0(ii); ARP and APLT at c=2 or c=5, and any metric of the INV arm's ranked list, had not been
   computed or seen, so the criterion is unaffected.
2. Not disclosed in section 0: before filing, a read-only search agent of this session listed the key names of
   the Santander and Instacart prediction files (numpy.load, key list only) and computed the SHA-256 of the
   Santander files; no array value was read or summarised. This session also printed the MAP@7/P@7/R@7/NDCG@7
   of the Instacart popularity baselines in artifacts/results/canonical/instacart_ptopfreq.json (ranking
   metrics of released baselines, not the metrics registered here).
3. The full record of what was run and seen, with timestamps, is the session transcript. A snapshot taken
   2026-09-23T17:22:50+09:00 is hashed in artifacts/results/regpop/TRANSCRIPTS_SHA256.txt; the snapshot
   itself is kept with the project records, not in this repository (it contains local paths).
4. Evidence of order: the Santander registration and result exist only as local commits (147063e before
   796286c); no external timestamp precedes the Santander measurement, and none can be obtained after it.
   The branch is pushed to the private development remote after this entry and before the Instacart
   measurement, so the Instacart addendum (2d02676) and this entry carry the remote's receipt time.
