"""hypobisect public API."""

from __future__ import annotations

from .engine import (
    analyze_contour_source,
    bisect_invariant_divergence,
    evaluate_hypothesis_superposition,
    scan_contour_complexity,
)
from .license_guard import LicenseStatus, check_license_status
from .models import (
    BisectReport,
    ContourHotspot,
    ContourReport,
    HypothesisState,
    SuperpositionReport,
)

__all__ = [
    "BisectReport",
    "ContourHotspot",
    "ContourReport",
    "HypothesisState",
    "LicenseStatus",
    "SuperpositionReport",
    "analyze_contour_source",
    "bisect_invariant_divergence",
    "check_license_status",
    "evaluate_hypothesis_superposition",
    "scan_contour_complexity",
]

__version__ = "0.1.1"
