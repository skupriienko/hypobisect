# Quantum Hypothesis State Bisector

Bayesian hypothesis state-superposition evaluator, logarithmic invariant divergence bisector, and AST contour complexity radar.

[![CI](https://github.com/skupriienko/quantum-hypothesis-state-bisector/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/quantum-hypothesis-state-bisector/actions/workflows/ci.yml) [![Python 3.11+](https://img.shields.io/badge/python-3.11+-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/) [![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-2ea44f.svg)](pyproject.toml) [![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-6f42c1.svg)](https://modelcontextprotocol.io/) [![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-ff69b4.svg)](https://skupriienko.github.io/#ai-lab)

## Why It Exists & First-Principles Architecture

Prematurely locking onto the first plausible bug hypothesis wastes hours of debugging, while linear log inspection scales poorly. `quantum-hypothesis-state-bisector` maintains competing hypotheses in a Bayesian superposition until evidence collapses them, bisects execution traces logarithmically to the exact invariant divergence point, and scans Python ASTs for hidden complexity contours.

| Module | Responsibility |
| :--- | :--- |
| `engine.py` | Bayesian hypothesis superposition evaluator, binary invariant trace bisector, and AST contour radar |
| `models.py` | Typed models (`HypothesisState`, `SuperpositionReport`, `BisectReport`, `ContourReport`, `ContourHotspot`) |
| `cli.py` | CLI with `superpose`, `bisect`, and `contour` subcommands |
| `mcp_server.py` | Stdio JSON-RPC 2.0 MCP server (`2026-07-28`) |
| `license_guard.py` | Apache-2.0 open-source license status guard |

## Installation

```bash
pip install "git+https://github.com/skupriienko/quantum-hypothesis-state-bisector.git"
```

## CLI Quickstart

```bash
python -m quantum_hypothesis_state_bisector.cli superpose hypotheses.json --collapse-threshold 0.75
python -m quantum_hypothesis_state_bisector.cli bisect trace.json
python -m quantum_hypothesis_state_bisector.cli contour src/ --max-contour 15.0
```

## Python API Quickstart

```python
from quantum_hypothesis_state_bisector import (
    bisect_invariant_divergence,
    analyze_contour_source,
)

idx = bisect_invariant_divergence([True, True, True, False, False])
report = analyze_contour_source("def f(x):\n    return x + 1 if x > 0 else 0\n")
```

## MCP Server Configuration

`quantum-hypothesis-state-bisector` ships a zero-dependency stdio JSON-RPC 2.0 MCP server (`2026-07-28`) exposing: `evaluate_hypothesis_superposition`, `bisect_invariant_divergence`, `scan_contour_complexity`, `check_license_status`.

```json
{
  "mcpServers": {
    "quantum-hypothesis-state-bisector": {
      "command": "quantum-hypothesis-state-bisector-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under **Apache-2.0**. See [LICENSE](LICENSE) for full terms.
