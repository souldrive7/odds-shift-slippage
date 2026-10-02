#!/usr/bin/env python3
"""A ledger of the paper's checkable claims, evaluated against the result files.

The build already checks that every number is a macro and that every macro matches its result file.
That is not enough: a sentence can quote a macro whose value is right and still say something the
artifacts contradict. Two classes of that happened on 2026-09-18 (deviation C39):

  a bound stated over every column of a table, quoted from one column's macro, with a counter-example
  printed two rows below it; and

  two macros drawn from different runs, set beside each other as if they described one run.

Neither is visible to a macro checker, because each macro is individually correct. So each such claim
is written down here as an assertion over artifacts/results/canonical/*.json and the generated macros,
next to the sentence it governs. A claim that stops being true fails the build.

This file is not a substitute for reading the paper. It holds the claims that are mechanical enough to
state as an assertion; the rest are checked by the audits in docs/audits/.

  python scripts/check_claims.py            # all claims
  python scripts/check_claims.py --list     # what is checked

Six of the claims read the paper's LaTeX source (publications/ecir/main.tex). A tree without that file (the review
mirror ships the compiled PDFs only) cannot evaluate their sentence part: each is then reported as "skipped: the
paper source is not shipped", after the part of it that reads only result files has been checked, and the exit code
is 0 when every other claim holds.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "artifacts" / "results" / "canonical"
FIG = ROOT / "publications" / "shared" / "figures"
BODY = ROOT / "publications" / "ecir" / "main.tex"

FAILURES: list[str] = []
CHECKED: list[str] = []
SKIPPED: list[str] = []


class PaperSourceAbsent(Exception):
    """publications/ecir/main.tex is not part of this tree: a claim about one of its sentences cannot be evaluated."""


def claim(name: str):
    """Register one claim; the function returns None when it holds, or the reason it does not."""
    def wrap(fn):
        CHECKED.append(f"{name}: {fn.__doc__.strip().splitlines()[0]}")
        try:
            why = fn()
        except PaperSourceAbsent:  # not a failure and not a pass: said as such (the checks before the sentence passed)
            SKIPPED.append(name)
            why = None
        except Exception as exc:  # a claim that cannot be evaluated is a failure, not a pass
            why = f"could not be evaluated: {exc!r}"
        if why:
            FAILURES.append(f"{name}: {why}")
        return fn
    return wrap


def _json(name: str) -> dict:
    return json.loads((RES / name).read_text(encoding="utf-8"))


def _numbers() -> dict:
    return json.loads((FIG / "numbers.json").read_text(encoding="utf-8"))


def _body() -> str:
    if not BODY.exists():
        raise PaperSourceAbsent(str(BODY))
    return BODY.read_text(encoding="utf-8")


def _cells(prefix: str) -> list[float]:
    """The numeric cells of one row of the ECIR ladder body, as the table prints them."""
    rows = [l for l in (FIG / "tab_ladder_ecir_body.tex").read_text(encoding="utf-8").splitlines()
            if l.startswith(prefix)]
    if len(rows) != 1:
        raise AssertionError(f"{prefix!r} matches {len(rows)} rows")
    out = []
    for c in rows[0].split("&")[1:]:
        c = c.strip().rstrip("\\").strip().replace("\\textbf{", "").rstrip("}")
        if c not in ("--", ""):
            out.append(float(c))
    return out


@claim("ladder-ceiling-bound")
def ladder_ceiling_bound():
    """Table 1's caption bounds every column by the largest gap the table prints.

    Audit 2026-09-18 P0-1: the caption quoted the weighted arm's gap (0.005) as a bound on every
    model while the Instacart twin's column showed 0.019, printed two rows below it.
    """
    bold = _cells("per-label isotonic, prior fallback")
    ref = _cells("in-sample isotonic reference")
    if len(bold) != len(ref):
        return f"the two rows have {len(bold)} and {len(ref)} numeric cells"
    worst = max(r - b for b, r in zip(bold, ref))
    stated = _numbers().get("LadderMaxCeilGap")
    if stated is None:
        return "LadderMaxCeilGap is not generated"
    if abs(float(stated) - worst) > 5e-4:
        return f"the caption states {stated} but the table's largest gap is {worst:.4f}"
    if "nISplIsoPriorCeilGap" in _body():
        return ("the caption is back to a single arm's macro (nISplIsoPriorCeilGap); it must quote "
                "nLadderMaxCeilGap, which is computed from the printed rows")
    return None


@claim("mulan-cell-denominator")
def mulan_cell_denominator():
    """The MULAN twin/weighted counts are stated with the population they were computed over.

    Audit 2026-09-18 P0-2: counts over all 55 learner cells were attributed to the 33 uncapped
    booster cells, where they are 13 and 5.
    """
    d = _json("mulan_twin_decision.json")
    n = d["n_twin_ahead"] + d["n_weighted_ahead"] + d["n_within_eps"]
    if n != d["n_cells"]:
        return f"the three counts sum to {n}, not n_cells = {d['n_cells']}"
    body = _body()
    hits = [m.start() for m in re.finditer(r"\\nnMulanTwinAhead", body)]
    for i in hits:
        window = body[max(0, i - 700): i + 700]
        if "nnMulanTwinCells" not in window:
            return ("a sentence quotes nnMulanTwinAhead without naming nnMulanTwinCells, the "
                    "population the count was computed over")
        if "nnMulanTwinWithinEps" not in window:
            return ("a sentence quotes the twin/weighted counts without the cells that fall inside "
                    "the margin (nnMulanTwinWithinEps)")
    return None


@claim("same-start-direction")
def same_start_direction():
    """No reversal is claimed between two protocols that point the same way.

    Audit 2026-09-18 P1-1: the body said the test-split protocol put the weighted arm ahead
    "instead", while the deployment protocol already did.
    """
    x = _json("capsel_extra.json")["initial_score_2x2"]["N0_minus_W0"]
    dep = x["deployment"]["delta"]["point"]
    ts = x["test_split"]["delta"]["point"]
    body = _body()
    i = body.find(r"\nStartSharedTsMax")
    if i < 0:
        # Track W (2026-09-25): the body no longer reports the shared-start contrast at all; a claim it does not make
        # cannot point the wrong way. If either macro of that contrast comes back, the check applies again.
        if r"\nStartSameStartPoint" in body or r"\nStartTwinGapSameStart" in body:
            return "the shared-start contrast is back in the body without nStartSharedTsMax; this claim needs rewriting"
        return None
    window = body[max(0, i - 900): i + 200]
    same_sign = (dep > 0) == (ts > 0)
    if same_sign and re.search(r"\binstead\b|\breverse[sd]?\b|\bthe other way\b", window):
        return (f"the paragraph claims a reversal, but both protocols agree "
                f"(deployment {dep:+.4f}, test split {ts:+.4f})")
    if not same_sign and not re.search(r"\binstead\b|\breverse[sd]?\b", window):
        return (f"the protocols disagree (deployment {dep:+.4f}, test split {ts:+.4f}) and the "
                f"paragraph does not say so")
    return None


@claim("saturation-same-pair")
def saturation_same_pair():
    """A float32 and a float64 saturation share are only compared within one pair.

    Audit 2026-09-18 P1-4: 16.6% (released pair, float32) was set against 17.57% (retrained margin
    pair, float64) with the word "still", which cannot happen inside one pair.
    """
    m = _json("santander_margin.json")["arms"]["S"]["saturation"]
    if m["frac_p64_exact_1"] > m["frac_p32_exact_1"]:
        return ("float64 saturates more than float32 in santander_margin.json; the sentence in the "
                "body assumes the opposite")
    body = _body()
    i = body.find(r"\nSmarginSatProbD")
    if i < 0:
        return None
    window = body[max(0, i - 400): i + 400]
    if r"\nSsatOne" in window and r"\nSmarginSatProbF" not in window:
        return ("the released pair's share (nSsatOne) and the retrained pair's float64 share "
                "(nSmarginSatProbD) sit in one sentence without the retrained pair's own float32 "
                "share (nSmarginSatProbF); they are different runs")
    return None


@claim("favours-needs-an-interval")
def favours_needs_an_interval():
    """"favours" is reserved for comparisons that carry an interval.

    The body defines it that way: "A comparison of twin minus weighted favours an arm when its
    interval excludes zero". The MULAN cells are single-run point differences.
    """
    body = _body()
    for m in re.finditer(r"favours", body):
        window = body[max(0, m.start() - 400): m.start() + 400]
        if "Mulan" in window or "MULAN" in window:
            return ("a MULAN sentence uses \"favours\", which the body defines by an interval; the "
                    "MULAN cells are point differences without intervals")
    return None


@claim("weighted-prior-start-realizes-the-shift")
def started_right_keeps_the_promise():
    """The weighted arm started at its weighted prior saturates less and slips less than the default-start arm.

    Section 3 and Section 6 (construction A, deviation C41) say that started at its weighted prior the booster
    keeps the promise: no saturated cell uncapped, and slippage against the twin's what-if far below the
    default-start arm's, at c = 2 and uncapped, on both libraries.
    """
    x = _json("capsel_extra.json").get("start_control_full", {})
    if not x:
        return "capsel_extra.json has no start_control_full block"
    for name in ("lgbm_uncapped", "lgbm_c2", "xgb_uncapped", "xgb_c2"):
        b = x.get(name)
        if not b:
            return f"{name} missing"
        sat = b["saturation_frac_exact_1"]
        if sat["W0"] > 0.0001:
            return f"{name}: W0 saturates {100 * sat['W0']:.2f}% of its cells; the body says it does not"
        if "uncapped" in name and sat["W"] < 0.1:
            return f"{name}: the default-start arm saturates only {100 * sat['W']:.1f}%"
        rows = "all" if "uncapped" in name else "te70"
        d = b["decomposition"][rows]
        if not abs(d["slippage_W0"]) < 0.25 * abs(d["slippage_W"]):
            return f"{name}: W0 slippage {d['slippage_W0']:+.3f} is not far below W's {d['slippage_W']:+.3f}"
        if abs(d["slippage_W0"]) > 0.03:
            return f"{name}: W0 slippage {d['slippage_W0']:+.3f} exceeds 0.03"
    return None


@claim("instacart-weighted-prior-start-does-not-saturate")
def instacart_started_right_does_not_saturate():
    """On Instacart the weighted arm started at its weighted prior saturates no cell and beats the twin's what-if.

    Workstation A result (instacart_start_control.json, C41): the body may say that saturation is a start effect on
    both datasets only while W0's share of cells at 1.0 is zero and its raw score is above the promised ranking.
    """
    f = RES / "instacart_start_control.json"
    if not f.exists():
        return None  # not yet reported
    b = json.loads(f.read_text(encoding="utf-8"))["start_control_full"].get("lgbm_uncapped")
    if not b:
        return "instacart_start_control.json has no lgbm_uncapped block"
    if b["saturation_frac_exact_1"]["W0"] > 0.0001:
        return f"Instacart W0 saturates {100 * b['saturation_frac_exact_1']['W0']:.2f}% of its cells"
    d = b["decomposition"]["all"]
    if not d["W0_raw"] > d["whatif_N_plus_lnw"]:
        return f"Instacart W0 raw {d['W0_raw']:.3f} is not above the what-if {d['whatif_N_plus_lnw']:.3f}"
    return None


@claim("popularity-bias-confirmed-on-santander")
def popularity_bias_confirmed_on_santander():
    """The Conclusion's registered popularity check is confirmed on Santander, and only claimed there.

    PREREG_v3_rpop (R-POP): the body may say that a registered check confirms the over-correction toward prevalence
    as popularity bias on Santander only while the Santander result is category P1 with both conditions strict; the
    Instacart probe is out of the theorem's domain and must not be named as a confirmation.
    """
    body = _body()
    if "registered check confirms" not in body:
        return None  # the sentence is not in the body
    if "registered check confirms on Santander" not in body:
        return "the body names the registered popularity check without scoping it to Santander"
    f = ROOT / "artifacts" / "results" / "regpop" / "rpop_santander_mds2.json"
    if not f.exists():
        return "the body cites the registered popularity check, but rpop_santander_mds2.json is missing"
    v = json.loads(f.read_text(encoding="utf-8"))["verdict"]
    if v.get("category") != "P1" or not (v["cond1_ARP_INV_gt_N"] and v["cond2_APLT_INV_lt_N"]) or any(v["ties"].values()):
        return f"the Santander R-POP verdict is {v}, not a strict P1"
    return None


@claim("registered-counts-sum")
def registered_counts_sum():
    """The capped twin inventory adds up to the number of settings it is drawn from."""
    n = _numbers()
    try:
        trail = int(n["nTwinWeightedTrail"])
        level = int(n["nTwinWeightedLevel"])
        lead = int(n["nTwinWeightedLead"])
        total = int(n["nTwinCompare"])
    except (KeyError, ValueError) as exc:
        return f"the inventory macros are missing or not integers: {exc!r}"
    if trail + level + lead != total:
        return f"{trail} + {level} + {lead} != {total}"
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true", help="print the claims and exit")
    args = ap.parse_args()
    if args.list:
        for c in CHECKED:
            print(" ", c)
        return 0
    for f in FAILURES:
        print(f"[check_claims] FAIL {f}")
    for name in SKIPPED:
        print(f"[check_claims] {name}: skipped: the paper source is not shipped")
    if FAILURES:
        print(f"[check_claims] {len(FAILURES)} of {len(CHECKED)} claims failed")
        return 1
    if SKIPPED:
        print(f"[check_claims] OK: {len(CHECKED) - len(SKIPPED)} claims hold; {len(SKIPPED)} skipped: the paper source is not shipped")
    else:
        print(f"[check_claims] OK: {len(CHECKED)} claims hold")
    return 0


if __name__ == "__main__":
    sys.exit(main())
