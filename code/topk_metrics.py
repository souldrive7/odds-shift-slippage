"""Top-K metrics beside MAP@K, on the same rows and the same tie order.

Every function masks the rows without positives and ranks with ``np.argsort(-s, kind="stable")``,
exactly as ``run_experiment.map_at_k`` does, so the four metrics are read off one ranking:

  map    Kaggle AP@K per row (precision at each hit, summed, over min(n_pos, K))
  prec   hits in the top K / K
  rec    hits in the top K / n_pos
  ndcg   binary-gain DCG@K over the ideal DCG of min(n_pos, K) hits

``metrics_at_k(...)["map7"]`` equals ``map_at_k(...)`` to the last bit (tests/test_topk_metrics.py);
``map_at_k`` itself is left untouched so the canonical code path does not move.
"""

from __future__ import annotations

import numpy as np

K = 7


def _ranked_hits(y: np.ndarray, s: np.ndarray, k: int) -> tuple[np.ndarray, np.ndarray]:
    """(rel (n_kept, k) float64, n_pos (n_kept,)) on the rows with at least one positive."""
    keep = y.sum(1) > 0
    y = y[keep]
    s = s[keep]
    idx = np.argsort(-s, axis=1, kind="stable")[:, :k]
    rel = np.take_along_axis(y, idx, 1).astype(np.float64)
    return rel, y.sum(1).astype(np.float64)


def row_metrics(y: np.ndarray, s: np.ndarray, k: int = K) -> dict[str, np.ndarray]:
    """Per-row metrics on the rows with positives (for paired bootstraps)."""
    rel, n_pos = _ranked_hits(y, s, k)
    ranks = np.arange(1, k + 1, dtype=np.float64)
    prec_at = np.cumsum(rel, 1) / ranks
    hits = rel.sum(1)
    denom = np.minimum(n_pos, k)
    ap = (prec_at * rel).sum(1) / denom
    disc = 1.0 / np.log2(ranks + 1.0)
    dcg = (rel * disc).sum(1)
    idcg = np.cumsum(disc)[(denom - 1).astype(np.int64)]  # ideal: the first min(n_pos, k) slots hit
    return {"map": ap, "prec": hits / k, "rec": hits / n_pos, "ndcg": dcg / idcg}


def metrics_at_k(y: np.ndarray, s: np.ndarray, k: int = K) -> dict[str, float]:
    """{"map7", "prec7", "rec7", "ndcg7"} (the suffix is k) as floats."""
    r = row_metrics(y, s, k)
    return {f"{name}{k}": float(v.mean()) for name, v in r.items()}


def bootstrap_ci(rows_a: np.ndarray, rows_b: np.ndarray | None, idx: np.ndarray) -> dict:
    """Point and percentile 95% interval of mean(rows_a) (or mean(rows_a - rows_b), paired) over the
    resampled row indices ``idx`` of shape (B, n)."""
    v = rows_a if rows_b is None else rows_a - rows_b
    boots = v[idx].mean(1)
    return {"point": float(v.mean()), "ci95": [float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))]}
