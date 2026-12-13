# Double computation of the workstation-B replication arms (2026-09-19)

PREREG_v2_capsel section 9 admits a workstation-B run to the analysis only when its two computations are
byte-identical. `code/capsel_draws.py` compares the two computations itself only for the fixed-cap W and N arms,
so the other arms are checked here with `scripts/check_capsel_arrays.py --run2` before the analysis freeze. The
checker compares the SHA-256 of the stored test and validation prediction arrays and the array structure; it
computes no metric. XGBoost margin files are not compared (predictions only). Deviation C40 (b).

Arrays: `/c/dev/msc-thesis/experiments/santander_product_proxy` (`outputs_capsel_draws*`). Training commit d070f8b (worktree `C:\dev\capsel-aw`).
First computations 2026-09-17; the second computation of the Experiment B / own-cap arms ran 2026-09-19.

## Experiment A, controls, W0 draws, square-root arm (LightGBM) and Experiment A (XGBoost)

```
## LightGBM Experiment A + controls + W0 draws + sqrt
[check_capsel_arrays] 22 configs checked in C:\dev\msc-thesis\experiments\santander_product_proxy\outputs_capsel_draws
[check_capsel_arrays] second computation: 22 identical, 0 differing
[check_capsel_arrays] OK (no metric was computed)
rc=0
## XGBoost Experiment A + controls
[check_capsel_arrays] 13 configs checked in C:\dev\msc-thesis\experiments\santander_product_proxy\outputs_capsel_draws_xgb
[check_capsel_arrays] second computation: 13 identical, 0 differing
[check_capsel_arrays] OK (no metric was computed)
rc=0
```

## Experiment B and own-cap arms (LightGBM, caps 0.3, 0.7, 1, 5; draws 0-4; W and N)

```
[check_capsel_arrays] 40 configs checked in C:\dev\msc-thesis\experiments\santander_product_proxy\outputs_capsel_draws
[check_capsel_arrays] second computation: 40 identical, 0 differing
[check_capsel_arrays] OK (no metric was computed)
rc=0
```

## Uncapped full-data arms W, N, W0 (LightGBM) and W0 (XGBoost), checked 2026-09-19 before the start-control computation of C41

```
## LightGBM uncapped W, N, W0
[check_capsel_arrays] 3 configs checked in C:\dev\msc-thesis\experiments\santander_product_proxy\outputs_capsel_draws
[check_capsel_arrays] second computation: 3 identical, 0 differing
[check_capsel_arrays] OK (no metric was computed)
## XGBoost uncapped W0
[check_capsel_arrays] 1 configs checked in C:\dev\msc-thesis\experiments\santander_product_proxy\outputs_capsel_draws_xgb
[check_capsel_arrays] second computation: 1 identical, 0 differing
[check_capsel_arrays] OK (no metric was computed)
```
