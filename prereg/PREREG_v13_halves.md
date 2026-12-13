# PREREG_v13_halves

Plain-text plan of two further post-result extensions, filed on 2026-09-30 (JST) after PREREG_v11's benchmark and
Santander LightGBM groups and PREREG_v12 (b) were opened (C73, C76, C77), before any configuration listed here was
trained. Self-registered; nothing here is confirmatory or replaces a registered verdict. Code committed first.

```text
PREREG_v13_halves - (a) the four benchmarks on two complementary training halves; (b) Santander XGBoost's same-start
twin tuned like every other arm
Filed: 2026-09-30 (JST), before any configuration below was trained.

0. What was known at filing
(i)   Everything PREREG_v11/v12 section 0 list, C1-C77, and the opened results of C73 (benchmarks: the tuned N0 kept over
      W0 everywhere; on bibtex N0 led N at B*), C76 (Santander LightGBM: N0 kept; W0 within the margin of N0 on MAP@7) and
      C77 (Santander LightGBM halves: every contrast of one sign in both halves). The author authorized (a) as a
      supplement-only descriptive sensitivity, and (b) after a pilot and feasibility check (done at filing: the registered
      XGBoost W0 starts at margin 0 on every label of fx_w0_cinf_full, intercept_logit 0.0; same machine, environment and
      cache as W, W0 and N). No outcome is predicted.

1. (a) Benchmarks on two complementary halves (workstation A)
Halves k0, k1 = permutation(n_fit, seed 20)[k::2] of each benchmark's fit rows (PREREG_v4 split). Every arm is retrained
at its registered cell (W, W0, N: PREREG_v4's B60 and B* selections) and N0 at its PREREG_v11 selections:
  corel5k  W c1/60, c2/600; W0 cinf/60, c5/600; N c2/60 (both); N0 c1/60 (both)
  bibtex   W c5/60, c0.7/300; W0 c1/60, c0.7/180; N c5/60, c0.7/480; N0 cinf/60, cinf/120
  corel16k W c1/60, c5/600; W0 cinf/60, c1/600; N c2/60 (both); N0 c2/60 (both)
  enron    W c5/60, c0.7/180; W0 c5/60, c0.7/300; N c2/60 (both); N0 c2/60 (both)
600 trees with checkpoints every 60 (the cells read the checkpoint above). Fixed-mode analyses per budget: W and W0
against N; W0 against N0; N0 against N (draws k0, k1). Reported per half with the 95% row-resampled interval and whether
the halves' signs agree; no category (two halves), no decision; "complementary training halves with a shared evaluation
set", never independent replications. Display: scripts/make_halves_display.py (--prefix per dataset).

2. (b) Santander XGBoost N0 tuned like every other arm (workstation B, the machine of W, W0 and N)
N0: no weight, base_score 0.5 and a zero base margin (margin 0), everything else as PREREG_v4's XGBoost twin (300 rounds,
checkpoints every 60, nthread recorded). Stage 1: the six full-data configurations. Stage 2: factorial_analysis.py
--selection-only with --roles "w=w,w0=w0,n=n0" names the draw configurations (N0's own B60 and B* caps and N0 at W's and
W0's caps); those are trained on h0..h4. Analyses as PREREG_v11 section 4 (i) and (ii) (--roles, customers resampled).
Cells that were never trained (N at N0's cap where PREREG_v4 has no N draw) make those comparisons incomplete; they are
reported as such. Pilot gate: after fx_n0_cinf_full, every label's run_meta must record intercept_rule "base margin 0
(N0)" and intercept_logit 0.0, otherwise nothing further runs. Kill: stage 2 not finished by 2026-10-01 06:00 JST, or an
Instacart configuration of PREREG_v11 taking 25% longer than the first W0_c5 configuration while (b) runs.

3. Missing runs and opening
A group enters the supplement only complete (by 2026-10-01 21:00 UTC for (a) and 2026-10-01 06:00 JST for (b)); each is
opened once, after a deviation that records its files' SHA-256 is committed. Results that are partial, unaudited or
unexplained are not used.
```
