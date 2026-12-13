# The registered rules T1 to T7 and their amendment: an excerpt of the working record

This file quotes, word for word, two entries of the authors' working record `docs/ecir_plan.md`:

- the pre-registration of the checks T1 to T7 with their decision rules, as commit 189925a added it to that record
  (2026-09-15 09:03 UTC; the supplement's Table S-P, row P04);
- the amendment to it, as commit cdb6844 added it (2026-09-15 10:16 UTC; Table S-P, row P05).

Other files of this repository cite these rules as "`docs/ecir_plan.md` (T1-T7: 189925a, amendment cdb6844)".

The working record itself is not part of the anonymous mirror. It is a dated log of the whole project that names
people, tools and identifiers, so it is kept in the development repository and released on de-anonymization. For rows
P02, P04, P05, P19, P21, P23, P25 and P27, Table S-P prints the first 16 hexadecimal digits of the SHA-256 of that
whole record at the row's commit (5ab95785745efa5c for P04, 4c54dfa58096f657 for P05). Those are digests of the
whole file. This excerpt cannot reproduce them and does not try to; it gives the text of the rules themselves.

The quoted text is unchanged except for one replacement made here: in the amendment's item on T2, the local path of
a Python environment is replaced by the words "its virtual environment". In the anonymous mirror the copy of this
file is redacted further, like every other registered file (workstation names, a release name);
`prereg/prereg_redaction.txt` lists those replacements with the hashes of this file and of the shipped copy.

Each entry is one item of a list in the record, so it begins with "- " and its sub-items are indented.

## Entry added by commit 189925a: the pre-registration of T1 to T7

```text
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
```

## Entry added by commit cdb6844: the amendment

```text
- 2026-09-15 AMENDMENT TO THE PRE-REGISTRATION (author approval; no T1, T2 or T5 result exists yet):
  - T1 configs w1p/wrp run with torch.set_flush_denormal(True); released w1/wr are unchanged. Reason: on the full
    Instacart data the w1p epoch time rose from 61 s to 932 s by epoch 5 because of transient subnormal float32 values;
    with the flag it stays at 63-64 s (benchmark 2026-09-15; stored parameters and Adam states held no subnormal
    value). The flag sets values below 1.2e-38 to zero and changes no hyperparameter.
  - Double computation on AW (hardware instability found 2026-09-15): every training configuration and every
    analysis runs twice and must be identical; a mismatch is investigated before any number is used.
  - T2 moves to EB, the machine that trained the released Instacart pair on 2026-09-07, with the environment used
    then (its virtual environment, Python 3.12.10, pinned packages) and the released settings (n_jobs 8,
    num_threads 1, block_size 50). If both retrained predictions.npz files hash-equal the released arrays, the stored
    margins belong to the released pair and the margin control is reported for the headline pair; otherwise the pair
    is a second run reported with its retrain_check, as for Santander. The T2 decision rule is unchanged.
  - T1b (EB): seeds 43 and 44 of the prior-initialized pair at the learning rate selected in T1. The T1 outcome is
    decided on seed 42 alone; seeds 43-44 only give the seed range printed with the pair (supplement under outcome b).
  - T5b (EB): the Instacart common-weight arm (one scale_pos_weight, exp of the median ln(n_-/n_+) over labels with
    positives); same rule as T5.
```
