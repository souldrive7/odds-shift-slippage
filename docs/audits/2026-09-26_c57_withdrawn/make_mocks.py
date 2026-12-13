"""C57 check (2026-09-26): HYPOTHETICAL synthetic outcomes of the factorial display with the full PREREG_v5/v6 layout
(bookmarks, the milder weight, N0) but WITHOUT Instacart's weighted arm from the default start (PREREG_v5 (b),
cancelled). No real analysis output is read: every input is planted by make_factorial_display.py's mock machinery.

usage: python make_mocks.py <worktree> <out dir> [case ...]
Writes <out>/<case>/ (factorial_numbers.tex, figures, tables, factorial_display.json, inputs/) and <out>/<case>.log.
"""
from __future__ import annotations

import contextlib
import io
import sys
from pathlib import Path

WT = Path(sys.argv[1])
OUT = Path(sys.argv[2])
sys.path.insert(0, str(WT / "scripts"))
import make_factorial_display as m  # noqa: E402

F, B = m.FIXED, m.BUDGETS
MK = m.METRIC_KEYS
MILD, N0 = m.MILD_KEY, m.N0_KEY


def no_ic_w(spec: dict) -> dict:
    """The case without Instacart's W: the Instacart spec loses "ic_w" and its W cells (a W0-only analysis file)."""
    out = dict(spec)
    ic = {k: v for k, v in spec["instacart"].items() if k != "ic_w" and not (isinstance(k, tuple) and k[0] == "w")}
    out["instacart"] = ic
    return out


C = m.MOCK_CASES
EXTRA = {
    # the hybrid outcome of the display tests (Santander W R1 / W0 R3, benchmarks W R1 / W0 R5, bookmarks W0 R3,
    # Instacart W0 R2), without Instacart's W; no PREREG_v6 file
    "c57_hybrid": no_ic_w(C["hybrid"]),
    # the same with PREREG_v6: the milder weight keeps what n_neg/n_pos keeps; W0 leads N0 (R2)
    "c57_v6_same": no_ic_w(C["v6_same"]),
    # W0h kept on corel5k and bibtex; W0 trails N0 (R1)
    "c57_v6_diff": no_ic_w(C["v6_diff"]),
    # the edge case the default-start clause must survive: W at B* R2 on both utilities in all seven factorial
    # settings (the weight kept from the default start everywhere it was trained); Instacart W0 R2, N0 R2
    "c57_w_kept_all": {
        **{s: {("w", b, mm): "R2" for b in B for mm in MK} for s in [*(x.key for x in m.SETTINGS), "mulan_bookmarks"]},
        "instacart": {("w0", F, mm): "R2" for mm in MK},
        MILD: {k: {} for k in m.MILD_SETTINGS},
        N0: {("w0", F, mm): "R2" for mm in MK},
    },
    # the default-start weight kept on two benchmarks, the twin elsewhere ("elsewhere" = the six other factorial
    # settings); Instacart W0 R2 with N0 R2
    "c57_w_kept_some": {
        **no_ic_w(C["v6_same"]),
        "mulan_corel5k": {("w", "Bstar", mm): "R2" for mm in MK} | {("w0", b, mm): "R5" for b in B for mm in MK},
        "mulan_bibtex": {("w", "Bstar", "map"): "R2", ("w", "Bstar", "rare"): "R3"} | {("w0", b, mm): "R5" for b in B for mm in MK},
    },
    # a factorial P setting with W at B* H (Santander LightGBM: W R1, W0 R2 at B*) beside Instacart's W0 R2: the
    # second start sentence rests on Santander; N0 R3 (the clause prints, Instacart does not count either way)
    "c57_p_sant": {
        **no_ic_w(C["v6_same"]),
        "santander_lgbm": {("w0", "Bstar", mm): "R2" for mm in MK} | {("w0", "B60", mm): "R3" for mm in MK},
        N0: {("w0", F, mm): "R3" for mm in MK},
    },
    # undecided parts: bookmarks analysed in two draws (incomplete), Instacart W0 in two draws (incomplete) and N0 in four
    "c57_undecided": {
        **no_ic_w(C["v6_same"]),
        "mulan_bookmarks": {"draws": 2},
        "instacart": {"draws": 2},
        N0: {"draws": 4, **{("w0", F, mm): "R2" for mm in MK}},
    },
}
C.update(EXTRA)

cases = sys.argv[3:] or list(EXTRA)
for case in cases:
    d = OUT / case
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        m.main(["--mock", case, "--out", str(d)])
    (OUT / f"{case}.log").write_text(buf.getvalue(), encoding="utf-8")
    print(f"== {case}")
    print("\n".join(ln for ln in buf.getvalue().splitlines() if not ln.startswith("[")))
