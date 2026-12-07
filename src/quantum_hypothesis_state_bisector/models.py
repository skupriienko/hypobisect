"""Typed data models for quantum-hypothesis-state-bisector."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class HypothesisState:
    """A single bug/root-cause hypothesis in superposition."""

    name: str
    prior: float
    likelihood: float
    posterior: float

    def to_dict(self) -> dict[str, Any]:
        """Serialize hypothesis state to dictionary."""
        return {
            "name": self.name,
            "prior": round(self.prior, 6),
            "likelihood": round(self.likelihood, 6),
            "posterior": round(self.posterior, 6),
        }


@dataclass(frozen=True)
class SuperpositionReport:
    """Bayesian superposition evaluation of competing debugging hypotheses."""

    hypotheses: list[HypothesisState]
    top_hypothesis: str
    top_posterior: float
    shannon_entropy: float
    collapsed: bool

    def to_dict(self) -> dict[str, Any]:
        """Serialize superposition report to dictionary."""
        return {
            "hypotheses": [h.to_dict() for h in self.hypotheses],
            "top_hypothesis": self.top_hypothesis,
            "top_posterior": round(self.top_posterior, 6),
            "shannon_entropy": round(self.shannon_entropy, 4),
            "collapsed": self.collapsed,
        }


@dataclass(frozen=True)
class BisectReport:
    """Logarithmic invariant divergence bisection result (#185)."""

    total_steps: int
    probes_used: int
    diverged: bool
    divergence_index: int | None
    last_valid_index: int | None
    divergence_label: str | None

    def to_dict(self) -> dict[str, Any]:
        """Serialize bisection report to dictionary."""
        return {
            "total_steps": self.total_steps,
            "probes_used": self.probes_used,
            "diverged": self.diverged,
            "divergence_index": self.divergence_index,
            "last_valid_index": self.last_valid_index,
            "divergence_label": self.divergence_label,
        }


@dataclass(frozen=True)
class ContourHotspot:
    """A function with elevated cyclomatic, nesting, or dataflow mutation contour."""

    file_path: str
    symbol: str
    line: int
    cyclomatic: int
    max_nesting: int
    mutated_vars: int
    contour_score: float
    risk_tier: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize contour hotspot to dictionary."""
        return {
            "file_path": self.file_path,
            "symbol": self.symbol,
            "line": self.line,
            "cyclomatic": self.cyclomatic,
            "max_nesting": self.max_nesting,
            "mutated_vars": self.mutated_vars,
            "contour_score": round(self.contour_score, 2),
            "risk_tier": self.risk_tier,
        }


@dataclass(frozen=True)
class ContourReport:
    """Hidden cyclomatic/dataflow contour complexity radar report (#119)."""

    target: str
    files_scanned: int
    functions_scanned: int
    max_contour_score: float
    max_allowed_contour: float
    passed: bool
    hotspots: list[ContourHotspot] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Serialize contour report to dictionary."""
        return {
            "target": self.target,
            "files_scanned": self.files_scanned,
            "functions_scanned": self.functions_scanned,
            "max_contour_score": round(self.max_contour_score, 2),
            "max_allowed_contour": round(self.max_allowed_contour, 2),
            "passed": self.passed,
            "hotspots": [h.to_dict() for h in self.hotspots],
        }
