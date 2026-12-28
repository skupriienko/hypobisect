# hypobisect

> Stop wasting hours chasing the first plausible bug guess or reading huge logs linearly: Bayesian hypothesis superposition evaluator, O(log N) invariant divergence bisector, and AST contour complexity radar.


[![CI](https://github.com/skupriienko/hypobisect/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/hypobisect/actions/workflows/ci.yml) ![Version v0.1.1](https://img.shields.io/badge/version-v0.1.1-blue.svg) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776AB.svg) ![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-2ea44f.svg) ![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-6f42c1.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-ff69b4.svg)](https://skupriienko.github.io/#ai-lab)

## The Problem: Chasing Single Bug Guesses Linearly

Stop wasting hours chasing the first plausible bug guess or reading huge logs linearly: Bayesian hypothesis superposition evaluator, O(log N) invariant divergence bisector, and AST contour complexity radar.

## Installation

```bash
pip install -e .
```

## Quickstart

Run the verified quickstart script:

```bash
python examples/quickstart.py
hypobisect --help
```

```python
"""Quickstart example for hypobisect."""

from hypobisect import (
    analyze_contour_source,
    bisect_invariant_divergence,
    evaluate_hypothesis_superposition,
)

sup = evaluate_hypothesis_superposition(
    [
        {"name": "stale_cache", "prior": 0.6, "likelihood": 0.9},
        {"name": "bad_dns", "prior": 0.4, "likelihood": 0.2},
    ]
)
assert sup.top_hypothesis == "stale_cache"

bis = bisect_invariant_divergence([True, True, True, False, False, False])
assert bis.diverged is True and bis.divergence_index == 3

con = analyze_contour_source("def add(a: int, b: int) -> int:\n    return a + b\n")
assert con.passed is True
print("hypobisect quickstart OK:", sup.top_hypothesis, bis.divergence_index)
```

## Competitive Comparison Matrix

| Capability | `hypobisect` | Manual `git bisect` | Full Profiler |
| :--- | :--- | :--- | :--- |
| Runtime dependencies | `0` (pure stdlib) | C git | Heavy |
| Bayesian hypothesis ranking | Built-in | None | None |
| $O(\log N)$ trace bisection | Built-in | Command-driven | None |
| AST contour radar | Built-in | None | None |

See [Architecture](docs/ARCHITECTURE.md) and [Competitive Research](docs/COMPETITIVE_RESEARCH.md).

## Technical Architecture & Specialist Reference

See [docs/spec.md](docs/spec.md) for the full specification.

| Component | Responsibility |
| :--- | :--- |
| `engine.py` | Bayesian hypothesis superposition (`evaluate_hypothesis_superposition`), binary invariant trace bisector (`bisect_invariant_divergence`), and Python AST contour radar (`analyze_contour_source`, `scan_contour_complexity`). |
| `models.py` | Typed dataclasses (`HypothesisState`, `SuperpositionReport`, `BisectReport`, `ContourReport`, `ContourHotspot`). |
| `cli.py` & `mcp_server.py` | CLI (`superpose`, `bisect`, `contour`) and MCP server. |

- **CLI subcommands:** `superpose`, `bisect`, `contour`
- **MCP server:** `hypobisect-mcp` (stdio JSON-RPC 2.0)

## When NOT to Use

- You need a live debugger, profiler, or `git bisect` runner executing external build commands.
- You are analyzing non-Python ASTs for contour complexity.
- You need MCMC or continuous-distribution Bayesian inference.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/
