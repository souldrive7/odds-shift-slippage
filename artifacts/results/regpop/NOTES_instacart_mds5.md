# Instacart c = 5, the out-of-domain probe (read under the addendum)

Recorded 2026-09-24, after the single registered measurement (`rpop_instacart_mds5.json`, code at 939dc4d,
machine code B). At this cap T*eta*c = 15 exceeds the ln w spread of 5.92: Theorem 1(c) is vacuous here, and every
number below is an out-of-domain probe, never a test of the theorem.

## Reading, as fixed in PREREG_v3_rpop_ADDENDUM_instacart.md

Case A: both comparisons hold, strictly. (1) ARP(INV) 0.040744 > ARP(N) 0.022083; (2) APLT(INV) 0.000103 <
APLT(N) 0.060261. The direction predicted by Theorem 1(c) survives outside the theorem's domain at this cap. This
is descriptive; it is not evidence that the theorem holds here, because the theorem asserts nothing here. It has
no bearing on the pass criterion (Santander, P1).

## Observations (not registered)

1. ARP orders as W (0.009880) < N (0.022083) < INV (0.040744), the Santander order, with a larger spread: here
   INV nearly doubles the twin's ARP.
2. Labels exposed in the top 7 at least once: INV 1,859, W 3,960, N 4,000, W0 3,982 of 4,000.
3. W0 is again the least popularity-skewed arm (ARP 0.002249, APLT 0.255292, Gini 0.346445).
4. Top-7 boundary ties, resolved by the registered stable rule: W 1 row, W0 3 rows, INV and N none. No cell of any
   arm is exactly 0 or 1. Evaluation rows 127,877, as expected.

## Verification of both settings (the double-computation rule for this workstation, deviations row 2)

On 2026-09-24 the metrics and diagnostics of both settings were recomputed with `rpop.measure()` on the same pinned
inputs, outside the repository and without an entry in `rpop_invocations.log`; both recomputations are identical
to the registered result files (Santander c = 2 and Instacart c = 5). This checks the machine; it is not a second
measurement, and the registered outcome is the file written by the single run.

## Input transfer

The W0 arm (`weighted_bfa0_mds5`) was copied from workstation A over the project drive and then to
`C:\dev\regpop_inputs\instacart_weighted_bfa0_mds5\`, marked read-only; its SHA-256 (d1795d36...) was verified on the
drive and after the local copy, and the script verified it again before measuring. The session transcript snapshot
of 2026-09-23 is kept with the project records; its four files match `TRANSCRIPTS_SHA256.txt`.
