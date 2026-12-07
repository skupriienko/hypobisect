"""Property, mutation, and fuzz tests for quantum-hypothesis-state-bisector."""

from __future__ import annotations

import math
import random

from quantum_hypothesis_state_bisector import (
    analyze_contour_source,
    bisect_invariant_divergence,
    evaluate_hypothesis_superposition,
)


def test_property_posteriors_sum_to_one() -> None:
    rng = random.Random(11)
    for _ in range(25):
        hyps = [
            {
                "name": f"h{i}",
                "prior": rng.uniform(0.1, 5.0),
                "likelihood": rng.uniform(0.1, 5.0),
            }
            for i in range(4)
        ]
        rep = evaluate_hypothesis_superposition(hyps)
        total = sum(h.posterior for h in rep.hypotheses)
        assert abs(total - 1.0) < 1e-6
        assert rep.shannon_entropy >= 0.0


def test_property_bisect_probes_logarithmic() -> None:
    for n in [8, 32, 128, 512]:
        k = n // 3
        steps = [True] * k + [False] * (n - k)
        rep = bisect_invariant_divergence(steps)
        assert rep.divergence_index == k
        assert rep.probes_used <= math.ceil(math.log2(n)) + 3


def test_mutation_flipping_likelihood_changes_top_hypothesis() -> None:
    base = [
        {"name": "h1", "prior": 0.5, "likelihood": 0.9},
        {"name": "h2", "prior": 0.5, "likelihood": 0.1},
    ]
    mutated = [
        {"name": "h1", "prior": 0.5, "likelihood": 0.1},
        {"name": "h2", "prior": 0.5, "likelihood": 0.9},
    ]
    assert evaluate_hypothesis_superposition(base).top_hypothesis == "h1"
    assert evaluate_hypothesis_superposition(mutated).top_hypothesis == "h2"


def test_mutation_adding_nested_branch_increases_contour_score() -> None:
    base = "def f(x):\n    return x + 1\n"
    mutated = (
        "def f(x):\n"
        "    if x > 0:\n"
        "        for i in range(x):\n"
        "            if i % 2 == 0:\n"
        "                x += 1\n"
        "    return x\n"
    )
    assert (
        analyze_contour_source(mutated).max_contour_score
        > analyze_contour_source(base).max_contour_score
    )


def test_fuzz_contour_handles_arbitrary_source() -> None:
    rng = random.Random(77)
    for _ in range(25):
        text = "".join(rng.choices("def if for x = 1 : \n () ", k=rng.randint(0, 120)))
        rep = analyze_contour_source(text)
        assert rep.max_contour_score >= 0.0
