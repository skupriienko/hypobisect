# Architecture — `hypobisect` (`v0.1.1`)

`hypobisect` is a deterministic, zero-runtime-dependency Python `3.11+` debugging-hygiene and fault-localization utility. It combines three pure-stdlib primitives—a **Bayesian hypothesis superposition evaluator**, an **`O(log N)` invariant divergence bisector**, and a **Python AST contour complexity radar**—exposed over CLI (`hypobisect`) and stdio JSON-RPC 2.0 MCP `2026-07-28` (`hypobisect-mcp`).

## Three-Primitive Diagnostic Pipeline

```text
  Hypotheses (prior, likelihood)  |  Trace [True..False]  |  Python Source
                |                 |           |           |         |
                v                 |           v           |         v
  +-----------------------------+ | +-------------------+ | +-----------------+
  | evaluate_hypothesis_        | | | bisect_invariant_ | | | analyze_contour_|
  | superposition()             | | | divergence()      | | | source() / scan |
  | Bayes posterior normalization| | | O(log N) binary   | | | stdlib ast CCN  |
  +-----------------------------+ | +-------------------+ | +-----------------+
                |                 |           |           |         |
                +-----------------+-----------+-----------+---------+
                                              |
                                              v
  +-------------------------------------------------------------------+
  |  Typed Dataclasses (models.py)                                    |
  |  SuperpositionReport | BisectReport | ContourReport               |
  |  cli.py (superpose | bisect | contour) | hypobisect-mcp (stdio)   |
  +-------------------------------------------------------------------+
```

## Module Breakdown (`src/hypobisect/`)

| Module | Primary Symbols | Responsibility |
| :--- | :--- | :--- |
| `src/hypobisect/engine.py` | `evaluate_hypothesis_superposition`, `bisect_invariant_divergence`, `analyze_contour_source`, `scan_contour_complexity` | Pure-stdlib Bayesian posterior ranking, binary invariant trace bisection, and Python AST contour complexity analysis |
| `src/hypobisect/models.py` | `HypothesisState`, `SuperpositionReport`, `BisectReport`, `ContourReport`, `ContourHotspot` | Typed dataclasses enforcing explicit contracts across Python, CLI, and MCP outputs |
| `src/hypobisect/cli.py` | `superpose`, `bisect`, `contour` | Scriptable CLI interface with deterministic exit codes |
| `src/hypobisect/mcp_server.py` | `hypobisect-mcp` | Stdio JSON-RPC 2.0 MCP server (`protocolVersion: 2026-07-28`) |

## Core Algorithms

### 1. Bayesian Hypothesis Superposition (`evaluate_hypothesis_superposition`)
Accepts a list of candidate hypotheses with `{name, prior, likelihood}` (for example, `stale_cache` vs. `bad_dns`), normalizes exact discrete Bayes posteriors, and returns `SuperpositionReport` identifying `top_hypothesis`—preventing premature tunneling on the first plausible guess.

### 2. `O(log N)` Invariant Divergence Bisector (`bisect_invariant_divergence`)
Given a boolean invariant trace (e.g., `[True, True, True, False, False, False]`), performs binary search to locate the exact transition index (`divergence_index == 3`) where the invariant first flips from `True` to `False`, returning `BisectReport(diverged=True, divergence_index=3)`.

### 3. Python AST Contour Complexity Radar (`analyze_contour_source` / `scan_contour_complexity`)
Walks Python's standard-library `ast` to score structural complexity hotspots (`ContourHotspot`) without executing untrusted source code or requiring external parsers, returning `ContourReport(passed=...)`.

## Failure Modes & Effects Analysis (AIAG-VDA FMEA)

| ID | Failure Mode | Effect | S | O | D | AP | Mitigation |
| :--- | :--- | :--- | :-: | :-: | :-: | :-: | :--- |
| HB-01 | Non-monotonic boolean trace passed to `bisect` | Ambiguous transition index | 7 | 4 | 2 | Med | Explicitly document monotone invariant assumption |
| HB-02 | All hypotheses have zero prior * likelihood | Division by zero during normalization | 7 | 3 | 2 | Med | Guard zero normalizing constant cleanly |
| HB-03 | Non-Python source passed to contour radar | `SyntaxError` on `ast.parse` | 6 | 4 | 2 | Low | Document Python-only AST scope; use `lizard` for polyglot |
| HB-04 | Mistaken for live command-running `git bisect` | No subprocess commit checkout | 6 | 3 | 2 | Low | Document stateless trace design in README |
| HB-05 | Continuous MCMC expected from `superpose` | Unsupported continuous posteriors | 5 | 3 | 2 | Low | Recommend `PyMC` / `NumPyro` for continuous inference |
| HB-06 | Complex hotspots ignored after bisection | Root cause missed inside large function | 7 | 4 | 2 | Med | Pair `bisect` output with `contour` hotspot scan |

## Operational Runbook

```bash
# Install locally in editable mode
pip install -e .

# Run bundled quickstart verification script
python examples/quickstart.py

# Inspect CLI subcommands: superpose, bisect, contour
hypobisect --help
```

## Explicit Architectural Non-Goals

- **Not a Live Debugger or `git bisect` Runner:** Does not execute external build commands or check out Git commits.
- **Not a Polyglot AST Parser:** `analyze_contour_source` targets Python `ast` only; use **`lizard`** for C/C++/Java/JS/Go/Rust.
- **Not a Continuous MCMC Engine:** Uses exact discrete Bayes updates rather than Hamiltonian Monte Carlo; use **`PyMC`** or **`NumPyro`** for continuous probabilistic programming.

## Packaging & Security Posture

- Python `3.11+` with **zero third-party runtime dependencies**.
- Apache-2.0 licensed (`LICENSE`).
- Zero outbound network calls; completely stateless and safe for air-gapped CI.

## Example Invocation

```python
from hypobisect import (
    analyze_contour_source,
    bisect_invariant_divergence,
    evaluate_hypothesis_superposition,
)

sup = evaluate_hypothesis_superposition([
    {"name": "stale_cache", "prior": 0.6, "likelihood": 0.9},
    {"name": "bad_dns", "prior": 0.4, "likelihood": 0.2},
])
bis = bisect_invariant_divergence([True, True, True, False, False, False])
con = analyze_contour_source("def add(a: int, b: int) -> int:\n    return a + b\n")
assert sup.top_hypothesis == "stale_cache" and bis.divergence_index == 3 and con.passed
```

## Related Documentation

- [README](../README.md)
- [Specification](spec.md)
- [Competitive Research](COMPETITIVE_RESEARCH.md)
- [Quickstart Example](../examples/quickstart.py)
- [License](../LICENSE)

## Compatibility Summary

- Python `3.11+` with zero external runtime dependencies (`stdlib` only).
- Stateless CLI (`hypobisect`) and stdio JSON-RPC 2.0 MCP server (`hypobisect-mcp`).
- Runs identically on Linux and macOS inside air-gapped CI environments.
