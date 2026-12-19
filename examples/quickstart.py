"""Quickstart example for hypobisect."""

from hypobisect import (
    analyze_contour_source,
    bisect_invariant_divergence,
    evaluate_hypothesis_superposition,
)

sup = evaluate_hypothesis_superposition(
    [
        {"name": "stale_cache", "prior": 0.6, "likelihood": 0.9},
        {"name": "bad_dns", "prior": 0.4, "likelihood": 0.2},
    ]
)
assert sup.top_hypothesis == "stale_cache"  # noqa: S101

bis = bisect_invariant_divergence([True, True, True, False, False, False])
assert bis.diverged is True and bis.divergence_index == 3  # noqa: S101

con = analyze_contour_source("def add(a: int, b: int) -> int:\n    return a + b\n")
assert con.passed is True  # noqa: S101
print("hypobisect quickstart OK:", sup.top_hypothesis, bis.divergence_index)
