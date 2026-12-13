# Addendum to PREREG_v3_rpop: reading of the Instacart out-of-domain probe

Filed: 2026-09-23 (JST), before the Instacart measurement was run and before
any Instacart ARP, APLT or Gini value was computed or seen.
The Instacart W0 predictions had not yet been transferred to this machine at
filing time.

This addendum fixes how the Instacart result is read. It does not change the
pass criterion, and it does not affect the Santander verdict (P1, recorded in
artifacts/results/regpop/rpop_santander_mds2.json).

## Standing fact, to be stated wherever an Instacart number appears

At Instacart LightGBM c = 5, the step budget T*eta*c = 15 exceeds the ln w
spread of 5.92. Theorem 1(c) is vacuous at this cap: it guarantees nothing for
any label pair. Every Instacart number is therefore reported as an
out-of-domain probe, never as a test of the theorem.

## Cases and readings, fixed in advance

Let (1) be ARP(INV) > ARP(N) and (2) be APLT(INV) < APLT(N), both strict,
as defined in PREREG_v3_rpop.

Case A -- both (1) and (2) hold.
  Reading: the direction predicted by Theorem 1(c) survives outside the
  theorem's domain at this cap. This is descriptive: it is not evidence that
  the theorem holds here, because the theorem asserts nothing here.
  Paper: reported in the same table as Santander, labelled out-of-domain.

Case B -- both (1) and (2) are reversed.
  Reading: the direction does not survive outside the theorem's domain. This
  is consistent with the theorem, which guarantees nothing at this cap, and it
  marks the boundary of the theorem's domain as real rather than nominal.
  Paper: reported in the same table, labelled out-of-domain, with one sentence
  noting that the direction is confined to the setting where the budget binds.

Case C -- exactly one of (1), (2) holds (the other reversed or tied).
  Reading: mixed. No interpretation is offered beyond the vacuity of the
  theorem at this cap and the observation that the two metrics disagree.
  Paper: reported in the same table, labelled out-of-domain and mixed. No
  sentence is written about the direction.

Case D -- one or both comparisons are exact ties, or a metric is undefined
  (for example, APLT is 0 in both arms).
  Reading: the comparison is not resolved at this cap. The raw values are
  reported as measured, with the tie or the undefined quantity stated
  explicitly.
  Paper: reported in the same table with the tie stated. No sentence is
  written about the direction.

## What this addendum forbids, in all four cases

- The Santander verdict is not revisited, re-run, or re-scored.
- The tail rule, the metric definitions, the arms, the cap and the evaluation
  rows are not revised.
- No additional Instacart cap, learner or metric is measured in order to
  obtain a different outcome.
- No Instacart number is described as confirming or refuting Theorem 1(c).
- The Instacart run is executed once, as fixed in PREREG_v3_rpop.

## Scope

This addendum governs reading only. The decision on what enters the paper
belongs to the paper session and is made after the measurement is reported.
