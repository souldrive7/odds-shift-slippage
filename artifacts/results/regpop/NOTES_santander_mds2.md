# Descriptive observations, Santander c = 2 (not registered)

Recorded 2026-09-23, after the registered Santander measurement and before the
Instacart measurement. These are observations, not registered claims.

1. ARP orders as W (0.004282) < N (0.004626) < INV (0.004704). The weight moves
   the list away from the prevalent labels; subtracting ln w_j moves it past
   the twin. This is the quantity behind the sentence already in the body of
   the paper stating that subtracting the full ln w_j over-corrects toward
   popularity.

2. The absolute magnitudes sit near the floor. APLT(N) = 0.000599 is about 308
   tail slots out of 73,495 x 7 = 514,465. INV removes those 308. The twin's
   own list is already close to prevalence order, so the INV-N gap is small
   (ARP differs by about 1.7% relative).

3. Labels exposed in the top-7 at least once: INV 15, W 21, N 22, W0 24 of 24.

4. W0 is the least popularity-skewed arm on every metric (ARP 0.003219,
   APLT 0.056770, Gini 0.404917). W0 does not start from the prior logit, so it
   carries no component pulling scores back toward prevalence. The inverse of
   W0 was not measured; it is outside PREREG_v3_rpop and is not measured in
   this cycle.
