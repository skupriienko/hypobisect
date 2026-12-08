# hypobisect Technical Specification

**Version:** `0.1.1`  
**License:** `Apache-2.0`  
**Package:** `hypobisect`

## 1. Problem & Scope

Stop wasting hours chasing the first plausible bug guess or reading huge logs linearly: Bayesian hypothesis superposition evaluator, O(log N) invariant divergence bisector, and AST contour complexity radar.

## 2. Module Architecture

- **`engine.py`**: Bayesian hypothesis superposition (`evaluate_hypothesis_superposition`), binary invariant trace bisector (`bisect_invariant_divergence`), and Python AST contour radar (`analyze_contour_source`, `scan_contour_complexity`).
- **`models.py`**: Typed dataclasses (`HypothesisState`, `SuperpositionReport`, `BisectReport`, `ContourReport`, `ContourHotspot`).
- **`cli.py` & `mcp_server.py`**: CLI (`superpose`, `bisect`, `contour`) and MCP server.

## 3. CLI & MCP Interface

- **CLI binary:** `hypobisect` (subcommands: `superpose`, `bisect`, `contour`)
- **MCP server:** `hypobisect-mcp` (stdio JSON-RPC 2.0, protocol `2026-07-28`)

## 4. Invariants

- Zero third-party runtime dependencies (`dependencies = []`).
- Deterministic outputs for identical inputs.
- Strict type checking (`mypy --strict`) and zero-warning test suite (`pytest -q`).
