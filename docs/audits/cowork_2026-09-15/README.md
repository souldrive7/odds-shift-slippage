# Unweighted Instacart MLP diagnosis (2026-09-15, not committed)

Inputs: C:\dev\msc-thesis\experiments\instacart_product\outputs_mlp\{w1,wr}\predictions.npz (test split, top-4,000 columns), run_meta.json.
Scripts: diag.py (streams all 131,209 test rows; 40,000-row subsample for AUC/variance, seed 0), analyze.py.

| quantity | w1 (unweighted) | wr (weighted) |
|---|---|---|
| train BCE, last epoch (all 49,688 outputs) | 0.00217 (flat from epoch 2) | 0.288 (weighted loss) |
| train BCE of a per-label prior constant | 0.00150 | - |
| test BCE, top-4,000 (model / prior constant) | 0.01425 / 0.01288 | 0.503 / 0.01288 |
| labels where model BCE > prior constant | 99.95% | 100% |
| logit variance: row / label / interaction | 50.7% / 48.2% / 1.0% | 16.4% / 14.5% / 69.2% |
| mean within-label AUC (subsample) | 0.4229 | 0.8358 |
| AUC of the row-mean logit alone | 0.4229 | 0.566 |
| AUC of logit minus row mean | 0.495 | 0.815 |
| labels with AUC < 0.5 | 89.9% | 0% |
| corr(row-mean logit, positives in row), all test rows | -0.346 | +0.255 |

Reading: the unweighted MLP's score is additive (row effect + label bias, 1% interaction). Its training loss never
reaches a per-label prior constant; the within-label order is entirely the row effect, which is anti-correlated with
basket size, hence AUC < 0.5; without the row effect no label-specific signal remains (0.495). Not a pipeline bug
(weighted arm, same path, 0.836). Consistent with an optimization failure of the output biases (zero init, Adam
lr 1e-3, 20 epochs, 49,688 outputs), not with evidence that the task needs a weight.
