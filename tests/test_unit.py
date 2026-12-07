"""Unit tests for quantum-hypothesis-state-bisector."""

from __future__ import annotations

from pathlib import Path

import pytest

from quantum_hypothesis_state_bisector import (
    analyze_contour_source,
    bisect_invariant_divergence,
    check_license_status,
    evaluate_hypothesis_superposition,
    scan_contour_complexity,
)


def test_license_status() -> None:
    st = check_license_status()
    assert st.spdx_id == "Apache-2.0"
    assert st.osi_approved is True


def test_superposition_bayesian_collapse() -> None:
    rep = evaluate_hypothesis_superposition(
        [
            {"name": "race_condition", "prior": 0.5, "evidence_scores": [0.9, 0.8]},
            {"name": "oom_leak", "prior": 0.5, "evidence_scores": [0.1, 0.2]},
        ],
        collapse_threshold=0.75,
    )
    assert rep.top_hypothesis == "race_condition"
    assert rep.collapsed is True
    assert rep.top_posterior > 0.90


def test_bisect_finds_exact_divergence_in_log_probes() -> None:
    steps = [True] * 100 + [False] * 28
    rep = bisect_invariant_divergence(steps)
    assert rep.diverged is True
    assert rep.divergence_index == 100
    assert rep.last_valid_index == 99
    assert rep.probes_used <= 10


def test_bisect_no_divergence_and_zero_index_divergence() -> None:
    clean = bisect_invariant_divergence([True, True, True])
    assert clean.diverged is False
    assert clean.divergence_index is None

    immediate = bisect_invariant_divergence([False, False, True])
    assert immediate.diverged is True
    assert immediate.divergence_index == 0
    assert immediate.last_valid_index is None


def test_contour_radar_detects_nested_mutating_function() -> None:
    code = """
def tangled(items, flag):
    acc = 0
    total = 0
    if flag:
        for x in items:
            if x > 0:
                while x > 1:
                    acc += x
                    total += 1
                    x -= 1
            elif x < -5:
                acc -= 1
    return acc + total
"""
    rep = analyze_contour_source(code, "tangled.py", max_contour=10.0)
    assert rep.passed is False
    assert len(rep.hotspots) == 1
    assert rep.hotspots[0].max_nesting >= 4


def test_contour_scan_directory(tmp_path: Path) -> None:
    (tmp_path / "clean.py").write_text(
        "def ok(x: int) -> int:\n    return x + 1\n",
        encoding="utf-8",
    )
    rep = scan_contour_complexity(tmp_path, max_contour=15.0)
    assert rep.files_scanned == 1
    assert rep.passed is True


def test_superposition_rejects_empty() -> None:
    with pytest.raises(ValueError):
        evaluate_hypothesis_superposition([])
