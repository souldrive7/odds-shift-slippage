"""The registered decision rule of PREREG_v2_capsel (section 10), checked on constructed inputs.

The rule is a fixed function of the per-draw differences and their bootstrap intervals; these tests pin the
behaviour that the plan describes, so that the category printed on 2026-09-24 cannot drift.
"""

from __future__ import annotations

from pathlib import Path

import pytest

import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
from capsel_draws import EPS, categorize  # noqa: E402


def ci(lo: float, hi: float) -> list[float]:
    return [lo, hi]


def cats(points, ci95, ci90, eps=EPS):
    return categorize(points, ci95, ci90, eps)["category"]


def test_stable_twin_advantage_needs_every_draw_above_the_margin_and_a_positive_interval():
    pts = [0.012, 0.010, 0.014, 0.011, 0.013]
    assert cats(pts, [ci(p - 0.002, p + 0.002) for p in pts], [ci(p - 0.001, p + 0.001) for p in pts]).startswith("R1")
    # one draw inside the margin -> directional, not stable
    pts2 = [0.012, 0.004, 0.014, 0.011, 0.013]
    assert cats(pts2, [ci(p - 0.002, p + 0.002) for p in pts2], [ci(p - 0.001, p + 0.001) for p in pts2]).startswith("R4")
    # a bootstrap interval that contains zero blocks R1 even when every point clears the margin
    ci95 = [ci(p - 0.002, p + 0.002) for p in pts]
    ci95[2] = ci(-0.001, 0.028)
    assert cats(pts, ci95, [ci(p - 0.001, p + 0.001) for p in pts]).startswith("R4")


def test_weighted_advantage_and_its_stable_qualifier():
    pts = [-0.012, -0.010, -0.014, -0.011, -0.013]
    ci95 = [ci(p - 0.002, p + 0.002) for p in pts]
    assert cats(pts, ci95, ci95).startswith("R2 stable weighted advantage")
    pts2 = [-0.012, -0.001, -0.014, -0.011, -0.013]
    ci2 = [ci(p - 0.002, p + 0.002) for p in pts2]
    assert cats(pts2, ci2, ci2) == "R2 weighted advantage"


def test_practical_equivalence_requires_narrow_90_percent_intervals():
    pts = [0.001, -0.002, 0.000, 0.002, -0.001]
    tight = [ci(p - 0.001, p + 0.001) for p in pts]
    wide = [ci(p - 0.02, p + 0.02) for p in pts]
    assert cats(pts, tight, tight).startswith("R3")
    assert cats(pts, tight, wide).startswith("R5")  # the interval does not fit inside the margin


def test_sign_flip_is_unresolved_and_reports_the_count():
    pts = [0.012, -0.004, 0.014, 0.011, 0.013]
    ci95 = [ci(p - 0.002, p + 0.002) for p in pts]
    out = categorize(pts, ci95, ci95, EPS)
    assert out["category"].startswith("R5")
    assert out["n_positive"] == 4


def test_three_draws_carry_the_range_buffer_and_the_n_suffix():
    pts = [0.012, 0.010, 0.014]  # range 0.004; min - range = 0.006 > eps
    ci95 = [ci(p - 0.002, p + 0.002) for p in pts]
    assert cats(pts, ci95, ci95) == "R1 stable twin advantage (n = 3)"
    pts2 = [0.012, 0.007, 0.014]  # range 0.007; min - range = 0.000 -> not stable
    ci2 = [ci(p - 0.002, p + 0.002) for p in pts2]
    assert cats(pts2, ci2, ci2) == "R4 directional twin advantage (n = 3)"


def test_fewer_than_three_draws_get_no_category():
    assert cats([0.01, 0.02], [ci(0.0, 0.02)] * 2, [ci(0.0, 0.02)] * 2) == "incomplete"


def test_the_rules_are_exclusive_and_exhaustive_on_random_inputs():
    rng = __import__("numpy").random.default_rng(0)
    seen = set()
    for _ in range(300):
        pts = list(rng.normal(0, 0.01, size=5))
        ci95 = [ci(p - abs(rng.normal(0, 0.004)), p + abs(rng.normal(0, 0.004))) for p in pts]
        ci90 = [ci(lo + 0.0005, hi - 0.0005) for lo, hi in ci95]
        c = categorize(pts, ci95, ci90, EPS)["category"]
        assert c.startswith(("R1", "R2", "R3", "R4", "R5")), c
        seen.add(c.split(" ", 1)[0])
    assert {"R1", "R5"} <= seen


def test_the_margin_is_the_registered_one():
    assert EPS == pytest.approx(0.005)
