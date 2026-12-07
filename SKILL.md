---
name: quantum-hypothesis-state-bisector
description: OSS Apache-2.0 Quantum Hypothesis State-Superposition Evaluator, Logarithmic Invariant Divergence Bisector, and Hidden Cyclomatic/Dataflow Contour Complexity Radar.
---

# quantum-hypothesis-state-bisector

Zero-dependency Python CLI and MCP (`2026-07-28`) toolkit for counterfactual Bayesian hypothesis evaluation, `O(log N)` invariant divergence bisection, and AST dataflow contour complexity analysis.

## CLI Usage

```bash
quantum-hypothesis-state-bisector superpose hypotheses.json
quantum-hypothesis-state-bisector bisect trace.json
quantum-hypothesis-state-bisector contour src/ --max-contour 15
quantum-hypothesis-state-bisector-mcp
```

## Consolidated Capabilities

1. **Quantum Debugger (`#185`)**: Maintains parallel competing bug hypotheses in superposition, updates posteriors with observed evidence likelihoods, and bisects state traces in `O(log N)` steps.
2. **Contour Radar (`GREEN #119`)**: Measures cyclomatic branching, nesting depth, and dataflow mutation surface across Python ASTs.

## MCP Tools (`2026-07-28`)

- `evaluate_hypothesis_superposition`: Rank competing bug hypotheses via Bayesian posterior updates.
- `bisect_invariant_divergence`: Find first invariant divergence step in `O(log N)` probes.
- `scan_contour_complexity`: Audit Python file or directory for hidden cyclomatic/dataflow contours.
- `check_license_status`: Inspect OSS Apache-2.0 license status.
