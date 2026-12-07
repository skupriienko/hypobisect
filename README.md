# quantum-hypothesis-state-bisector

Zero-dependency Python CLI and MCP (`2026-07-28`) server unifying counterfactual state-tree debugging and hidden-contour complexity analysis under Apache-2.0:

1. **Quantum Debugger (`#185`)**:
   - **Hypothesis Superposition Evaluator**: Bayesian parallel hypothesis state-superposition ranker with Shannon entropy collapse tracking.
   - **Logarithmic Invariant Bisector**: `O(log N)` binary bisector pinpointing the exact state transition where an invariant diverges.
2. **Contour Radar (`GREEN #119`)**: Hidden cyclomatic, nesting-depth, and dataflow mutation contour complexity radar for Python ASTs.

## Quick Start

```bash
PYTHONPATH=src python -m quantum_hypothesis_state_bisector.cli superpose hypotheses.json
PYTHONPATH=src python -m quantum_hypothesis_state_bisector.cli bisect trace.json
PYTHONPATH=src python -m quantum_hypothesis_state_bisector.cli contour src/
PYTHONPATH=src python -m quantum_hypothesis_state_bisector.mcp_server
```

## License

Apache-2.0 — see [LICENSE](LICENSE) and [NOTICE](NOTICE).
