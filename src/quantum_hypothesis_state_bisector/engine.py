"""Core engines for quantum-hypothesis-state-bisector."""

from __future__ import annotations

import ast
import math
from pathlib import Path
from typing import Any

from .models import (
    BisectReport,
    ContourHotspot,
    ContourReport,
    HypothesisState,
    SuperpositionReport,
)

# ---------------------------------------------------------------------------
# 1. #185 Quantum Debugger: Parallel Hypothesis State-Superposition Evaluator
# ---------------------------------------------------------------------------


def evaluate_hypothesis_superposition(
    hypotheses: list[dict[str, Any]],
    collapse_threshold: float = 0.75,
) -> SuperpositionReport:
    """Evaluate competing debugging hypotheses in Bayesian superposition."""
    if not hypotheses:
        raise ValueError("At least one hypothesis is required")
    if not 0.0 < collapse_threshold <= 1.0:
        raise ValueError("collapse_threshold must be in (0.0, 1.0]")

    raw_unnorm: list[tuple[str, float, float, float]] = []
    for item in hypotheses:
        name = str(item.get("name", "")).strip()
        if not name:
            raise ValueError("Hypothesis name must be non-empty")
        prior = float(item.get("prior", 1.0))
        if prior < 0.0:
            raise ValueError(f"Hypothesis '{name}' prior must be >= 0")

        if "evidence_scores" in item:
            scores = item["evidence_scores"]
            if not isinstance(scores, list):
                raise ValueError("'evidence_scores' must be a list of numbers")
            likelihood = 1.0
            for s in scores:
                val = float(s)
                if val < 0.0:
                    raise ValueError("evidence_scores must be >= 0")
                likelihood *= val
        else:
            likelihood = float(item.get("likelihood", 1.0))
            if likelihood < 0.0:
                raise ValueError(f"Hypothesis '{name}' likelihood must be >= 0")

        raw_unnorm.append((name, prior, likelihood, prior * likelihood))

    prior_sum = sum(x[1] for x in raw_unnorm)
    weight_sum = sum(x[3] for x in raw_unnorm)

    states: list[HypothesisState] = []
    for name, prior, likelihood, joint in raw_unnorm:
        norm_prior = (prior / prior_sum) if prior_sum > 0.0 else (1.0 / len(raw_unnorm))
        posterior = (joint / weight_sum) if weight_sum > 0.0 else (1.0 / len(raw_unnorm))
        states.append(
            HypothesisState(
                name=name,
                prior=norm_prior,
                likelihood=likelihood,
                posterior=posterior,
            )
        )

    states.sort(key=lambda h: (-h.posterior, h.name))
    entropy = 0.0
    for state in states:
        if state.posterior > 0.0:
            entropy -= state.posterior * math.log2(state.posterior)

    top = states[0]
    return SuperpositionReport(
        hypotheses=states,
        top_hypothesis=top.name,
        top_posterior=top.posterior,
        shannon_entropy=entropy,
        collapsed=top.posterior >= collapse_threshold,
    )


# ---------------------------------------------------------------------------
# 2. #185 Quantum Debugger: Logarithmic Invariant Divergence Bisector
# ---------------------------------------------------------------------------


def bisect_invariant_divergence(steps: list[dict[str, Any] | bool]) -> BisectReport:
    """Find the first invariant divergence step in O(log N) probes."""
    if not steps:
        raise ValueError("At least one execution step is required")

    norm_steps: list[tuple[str, bool]] = []
    for idx, step in enumerate(steps):
        if isinstance(step, bool):
            norm_steps.append((f"step_{idx}", step))
        else:
            label = str(step.get("label", f"step_{idx}"))
            valid = bool(step.get("valid", True))
            norm_steps.append((label, valid))

    n = len(norm_steps)
    probes = 0

    # Check boundary endpoints first
    probes += 1
    if not norm_steps[0][1]:
        return BisectReport(
            total_steps=n,
            probes_used=probes,
            diverged=True,
            divergence_index=0,
            last_valid_index=None,
            divergence_label=norm_steps[0][0],
        )

    probes += 1
    if norm_steps[-1][1]:
        return BisectReport(
            total_steps=n,
            probes_used=probes,
            diverged=False,
            divergence_index=None,
            last_valid_index=n - 1,
            divergence_label=None,
        )

    lo = 0
    hi = n - 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        probes += 1
        if norm_steps[mid][1]:
            lo = mid
        else:
            hi = mid

    return BisectReport(
        total_steps=n,
        probes_used=probes,
        diverged=True,
        divergence_index=hi,
        last_valid_index=lo,
        divergence_label=norm_steps[hi][0],
    )


# ---------------------------------------------------------------------------
# 3. GREEN #119 Contour: Hidden Cyclomatic / Dataflow Contour Complexity Radar
# ---------------------------------------------------------------------------

_BRANCH_NODES = (
    ast.If,
    ast.For,
    ast.AsyncFor,
    ast.While,
    ast.ExceptHandler,
    ast.With,
    ast.AsyncWith,
    ast.IfExp,
    ast.Match,
)

_NESTING_NODES = (
    ast.If,
    ast.For,
    ast.AsyncFor,
    ast.While,
    ast.Try,
    ast.With,
    ast.AsyncWith,
    ast.Match,
)


def _max_nesting_depth(node: ast.AST, depth: int = 0) -> int:
    max_d = depth
    for child in ast.iter_child_nodes(node):
        next_depth = depth + 1 if isinstance(child, _NESTING_NODES) else depth
        child_max = _max_nesting_depth(child, next_depth)
        if child_max > max_d:
            max_d = child_max
    return max_d


def _collect_mutated_vars(func: ast.FunctionDef | ast.AsyncFunctionDef) -> int:
    mutated: set[str] = set()
    for node in ast.walk(func):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    mutated.add(target.id)
        elif isinstance(node, (ast.AugAssign, ast.AnnAssign)):
            if isinstance(node.target, ast.Name):
                mutated.add(node.target.id)
        elif isinstance(node, (ast.Global, ast.Nonlocal)):
            mutated.update(node.names)
    return len(mutated)


def _compute_cyclomatic(func: ast.FunctionDef | ast.AsyncFunctionDef) -> int:
    complexity = 1
    for node in ast.walk(func):
        if isinstance(node, _BRANCH_NODES):
            complexity += 1
        elif isinstance(node, ast.BoolOp):
            complexity += max(0, len(node.values) - 1)
    return complexity


def _risk_tier(score: float, max_allowed: float) -> str:
    if score <= max_allowed * 0.6:
        return "LOW"
    if score <= max_allowed:
        return "MODERATE"
    if score <= max_allowed * 1.5:
        return "HIGH"
    return "CRITICAL"


def analyze_contour_source(
    source: str,
    file_path: str = "<memory>",
    max_contour: float = 15.0,
) -> ContourReport:
    """Analyze Python source string for hidden cyclomatic and dataflow contours."""
    if max_contour <= 0.0:
        raise ValueError("max_contour must be > 0")

    try:
        tree = ast.parse(source, filename=file_path)
    except SyntaxError:
        return ContourReport(
            target=file_path,
            files_scanned=1,
            functions_scanned=0,
            max_contour_score=0.0,
            max_allowed_contour=max_contour,
            passed=False,
            hotspots=[],
        )

    hotspots: list[ContourHotspot] = []
    func_count = 0
    max_score = 0.0

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            func_count += 1
            cyc = _compute_cyclomatic(node)
            nest = _max_nesting_depth(node)
            mut = _collect_mutated_vars(node)
            score = cyc + 1.5 * nest + 0.5 * mut
            if score > max_score:
                max_score = score
            tier = _risk_tier(score, max_contour)
            if score > max_contour:
                hotspots.append(
                    ContourHotspot(
                        file_path=file_path,
                        symbol=node.name,
                        line=node.lineno,
                        cyclomatic=cyc,
                        max_nesting=nest,
                        mutated_vars=mut,
                        contour_score=score,
                        risk_tier=tier,
                    )
                )

    return ContourReport(
        target=file_path,
        files_scanned=1,
        functions_scanned=func_count,
        max_contour_score=max_score,
        max_allowed_contour=max_contour,
        passed=max_score <= max_contour,
        hotspots=hotspots,
    )


def scan_contour_complexity(target: Path, max_contour: float = 15.0) -> ContourReport:
    """Scan Python file or directory for hidden cyclomatic/dataflow contour complexity."""
    if not target.exists():
        raise FileNotFoundError(f"Target path does not exist: {target}")

    py_files = (
        [target]
        if target.is_file()
        else sorted(
            p
            for p in target.rglob("*.py")
            if "__pycache__" not in p.parts and ".venv" not in p.parts
        )
    )

    all_hotspots: list[ContourHotspot] = []
    total_funcs = 0
    max_score = 0.0

    for py_file in py_files:
        src = py_file.read_text(encoding="utf-8", errors="replace")
        rel = str(py_file) if target.is_file() else str(py_file.relative_to(target))
        rep = analyze_contour_source(src, file_path=rel, max_contour=max_contour)
        total_funcs += rep.functions_scanned
        if rep.max_contour_score > max_score:
            max_score = rep.max_contour_score
        all_hotspots.extend(rep.hotspots)

    return ContourReport(
        target=str(target),
        files_scanned=len(py_files),
        functions_scanned=total_funcs,
        max_contour_score=max_score,
        max_allowed_contour=max_contour,
        passed=len(py_files) > 0 and max_score <= max_contour,
        hotspots=all_hotspots,
    )
