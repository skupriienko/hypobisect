"""CLI entrypoint for quantum-hypothesis-state-bisector."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .engine import (
    bisect_invariant_divergence,
    evaluate_hypothesis_superposition,
    scan_contour_complexity,
)


def build_parser() -> argparse.ArgumentParser:
    """Build argument parser for quantum-hypothesis-state-bisector CLI."""
    parser = argparse.ArgumentParser(
        prog="quantum-hypothesis-state-bisector",
        description=(
            "Bayesian hypothesis state-superposition evaluator, logarithmic invariant "
            "divergence bisector, and hidden cyclomatic/dataflow contour radar."
        ),
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_sup = sub.add_parser("superpose", help="Evaluate competing bug hypotheses.")
    p_sup.add_argument("hypotheses_json", help="Path to JSON array of hypotheses.")
    p_sup.add_argument("--collapse-threshold", type=float, default=0.75)

    p_bis = sub.add_parser("bisect", help="Bisect execution trace for invariant divergence.")
    p_bis.add_argument("trace_json", help="Path to JSON array of trace states/booleans.")

    p_con = sub.add_parser("contour", help="Scan Python AST for hidden contour complexity.")
    p_con.add_argument("target", help="Python file or directory to scan.")
    p_con.add_argument("--max-contour", type=float, default=15.0)

    return parser


def main(argv: list[str] | None = None) -> int:
    """Run CLI command and return process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "superpose":
        raw = json.loads(Path(args.hypotheses_json).read_text(encoding="utf-8"))
        if not isinstance(raw, list):
            raise ValueError("hypotheses_json must contain a JSON array")
        rep = evaluate_hypothesis_superposition(
            raw, collapse_threshold=args.collapse_threshold
        )
        print(json.dumps(rep.to_dict(), indent=2))
        return 0

    if args.command == "bisect":
        raw = json.loads(Path(args.trace_json).read_text(encoding="utf-8"))
        if not isinstance(raw, list):
            raise ValueError("trace_json must contain a JSON array")
        bis = bisect_invariant_divergence(raw)
        print(json.dumps(bis.to_dict(), indent=2))
        return 0

    if args.command == "contour":
        con = scan_contour_complexity(Path(args.target), max_contour=args.max_contour)
        print(json.dumps(con.to_dict(), indent=2))
        return 0 if con.passed else 1

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
