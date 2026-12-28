# Competitive Research — `hypobisect` (`v0.1.1`)

## Executive Summary

`hypobisect` packages three lightweight, zero-dependency debugging primitives—**discrete Bayesian hypothesis ranking**, **`O(log N)` invariant trace bisection**, and **Python AST contour complexity scanning**—inside a single stateless CLI and stdio MCP `2026-07-28` server. In the broader software-engineering ecosystem, those layers are served by specialized heavier tools: **`git bisect`** and **Delta Debugging (`ddmin`)** handle commit/input minimization; **`radon`** and **`lizard`** measure code complexity; and **`PyMC`** / **`NumPyro`** run continuous Bayesian inference (including Spectrum-Based Fault Localization models). `hypobisect` bridges them into an instant, pure-stdlib diagnostic helper for AI agents and CI workflows.

## Key Research Findings

1. **`git bisect` & Delta Debugging Anchor Binary Fault Localization:** Git's built-in `git bisect` performs `O(log N)` binary search across commit history via `git bisect run <script>`. Andreas Zeller's **Delta Debugging** (`ddmin`) minimizes failing change sets or inputs to their smallest fault-inducing subset. Research shows minimizing before localizing substantially improves downstream fault-localization accuracy.
2. **`radon` vs. `lizard` Define the Python Complexity Baseline:** **`rubik/radon`** (`https://github.com/rubik/radon`) uses Python's native `ast` module for exact Python metrics (CCN, Halstead, Maintainability Index). **`terryyin/lizard`** (`https://github.com/terryyin/lizard`) uses lightweight pseudo-parsers across ~20+ languages (C/C++, Java, JS/TS, Go, Rust, Python). Both pair naturally with post-bisect hotspot triage.
3. **Bayesian Spectrum-Based Fault Localization (SFL) Improves Over Heuristic Scores:** Traditional SFL metrics (Ochiai, Tarantula, Jaccard) score suspiciousness via simple test-coverage formulas. Probabilistic/Bayesian SFL models components as latent Bernoulli variables, improving Top-N diagnostic accuracy under multi-fault interactions and flaky test noise (`https://arxiv.org/list/cs.SE/recent`).
4. **`PyMC` & `NumPyro` Dominate Heavy Bayesian Inference:** **`pymc-devs/pymc`** (`https://github.com/pymc-devs/pymc`, built on PyTensor/Numba/JAX) offers declarative continuous MCMC (NUTS), while **`pyro-ppl/numpyro`** (`https://github.com/pyro-ppl/numpyro`, built on JAX/XLA) supports discrete enumeration and GPU-accelerated sampling. Both carry heavy numerical dependency trees unsuitable for a zero-dep stdio MCP helper.
5. **Single-Hypothesis Tunneling Wastes Debugging Time:** Engineers and coding agents frequently fixate on the first plausible explanation without weighing alternative priors and likelihoods. Explicit `evaluate_hypothesis_superposition()` prevents premature narrowing by normalizing competing candidates deterministically.
6. **Zero-Dependency Stdio MCP Lowers Agent Integration Friction:** Wrapping `superpose`, `bisect`, and `contour` behind `hypobisect-mcp` (`2026-07-28`) lets agents execute structured fault-localization math without installing `NumPy`, `SciPy`, `JAX`, or shelling out to interactive debuggers.

## Competitor Profiles

### 1. `git bisect` (Git Core)
- **URL:** `https://git-scm.com/docs/git-bisect`
- **Strengths:** Built into Git; automates commit-history binary search with `git bisect run <cmd>` and handles merge graphs cleanly.
- **Limitations vs `hypobisect`:** Operates strictly on Git commits rather than arbitrary boolean invariant traces; includes no Bayesian hypothesis ranking or Python AST contour radar.

### 2. `radon` (`rubik/radon`, Open Source, MIT)
- **URL:** `https://github.com/rubik/radon`
- **Strengths:** Exact Python `ast` metrics including raw LOC/LLOC, McCabe Cyclomatic Complexity, Halstead metrics, and Maintainability Index.
- **Limitations vs `hypobisect`:** Complexity analysis only; no Bayesian superposition, binary invariant bisection, or stdio MCP server.

### 3. `lizard` (`terryyin/lizard`, Open Source, MIT)
- **URL:** `https://github.com/terryyin/lizard`
- **Strengths:** Fast multi-language CCN, NLOC, token count, and parameter count across ~20+ programming languages without requiring full compilation.
- **Limitations vs `hypobisect`:** Static complexity scanner only; no hypothesis ranking, trace bisection, or MCP integration.

### 4. `PyMC` (`pymc-devs/pymc`) & `NumPyro` (`pyro-ppl/numpyro`)
- **URLs:** `https://github.com/pymc-devs/pymc`, `https://github.com/pyro-ppl/numpyro`
- **Strengths:** Full probabilistic programming languages with NUTS/HMC, variational inference, ArviZ diagnostics, and JAX/GPU acceleration (plus discrete enumeration in NumPyro).
- **Limitations vs `hypobisect`:** Massive dependency footprint; overkill for instant discrete Bayes ranking over 2–10 debugging hypotheses.

## Multi-Dimensional Comparison Matrix

| Dimension | `hypobisect` | `git bisect` | `rubik/radon` | `terryyin/lizard` | `PyMC` / `NumPyro` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Zero External Runtime Deps** | Yes (`stdlib`) | C (`git`) | Pure Python | Pure Python | No (PyTensor/JAX) |
| **Discrete Bayesian Hypothesis Ranking** | Yes (`superpose`) | No | No | No | Overkill (MCMC) |
| **Continuous MCMC / NUTS Inference** | No | No | No | No | Yes |
| **`O(log N)` Invariant Trace Bisect** | Yes (`bisect`) | Commits only | No | No | No |
| **Live Commit Checkout & Test Exec** | No | Yes (`bisect run`) | No | No | No |
| **Python AST Complexity Scan** | Yes (`contour`) | No | Yes (CCN/Halstead) | Yes (approx) | No |
| **Multi-Language Complexity (20+)** | No (Python only) | No | No (Python only) | Yes | No |
| **Built-In Stdio MCP Server** | Yes (`2026-07-28`) | No | No | No | No |

## When Competitors Are Strictly Superior

- **Choose `git bisect`** when you need to check out real Git commits and run an automated test script (`git bisect run pytest`) across repository history.
- **Choose `rubik/radon`** when you want full Python Halstead metrics, Maintainability Index, and raw LOC/LLOC reporting.
- **Choose `terryyin/lizard`** when scanning complexity across **non-Python languages** (C/C++, Java, JS/TS, Go, Rust) without compiling them.
- **Choose `pymc-devs/pymc` or `pyro-ppl/numpyro`** when building continuous hierarchical Bayesian models or large-scale Bayesian SFL inference on GPUs.

## Decision Summary

| Primary Need | Recommended Tool | Why |
| :--- | :--- | :--- |
| Fast agentic hypothesis rank + trace bisect + Python AST radar | `hypobisect` (`v0.1.1`) | Zero deps, instant CLI & stdio MCP |
| Real Git commit binary search with command execution | `git bisect` | Native Git graph traversal |
| Full Python Halstead & Maintainability Index | `rubik/radon` | Dedicated Python AST metric suite |
| Polyglot complexity scanning (~20+ languages) | `terryyin/lizard` | Fast language-agnostic token parser |
| Continuous MCMC / hierarchical Bayesian SFL | `PyMC` / `NumPyro` | Full PPL with NUTS & JAX acceleration |

## Frequently Asked Questions

- **Does `hypobisect` run `git bisect` commands for me?** No. It bisects caller-supplied boolean invariant traces statelessly in `O(log N)`.
- **Does `contour` parse TypeScript, Go, or Rust?** No. It uses Python's stdlib `ast` module; use `lizard` for polyglot codebases.
- **Why not import `PyMC` for `superpose`?** Exact discrete Bayes normalization takes microseconds in pure Python stdlib with zero install overhead.

## Primary Sources

- `git bisect` documentation: https://git-scm.com/docs/git-bisect
- `rubik/radon`: https://github.com/rubik/radon
- `terryyin/lizard`: https://github.com/terryyin/lizard
- `pymc-devs/pymc`: https://github.com/pymc-devs/pymc
- `pyro-ppl/numpyro`: https://github.com/pyro-ppl/numpyro
- arXiv Software Engineering (`cs.SE`): https://arxiv.org/list/cs.SE/recent

## Research Methodology

- Fault-localization, complexity-analysis, and probabilistic-programming comparisons were verified via targeted web searches.
- All `hypobisect` symbols (`evaluate_hypothesis_superposition`, `bisect_invariant_divergence`, `analyze_contour_source`, `scan_contour_complexity`, `HypothesisState`, `SuperpositionReport`, `BisectReport`, `ContourReport`, `ContourHotspot`) reflect the repository's `README.md`.
- Zero unverified benchmark figures or synthetic speedups are claimed in this document.

## Glossary

- **Bayesian Superposition:** Evaluating multiple competing bug hypotheses simultaneously by normalizing posterior probabilities.
- **Invariant Divergence Index:** The first index in a boolean trace where an invariant flips from `True` to `False`.
- **Delta Debugging (`ddmin`):** Andreas Zeller's minimization algorithm isolating the smallest failing subset of changes or inputs.
- **SBFL / SFL:** Spectrum-Based Fault Localization ranking suspicious code locations from pass/fail coverage matrices.
- **CCN:** McCabe Cyclomatic Complexity Number measuring linearly independent control-flow paths.

## Related Documentation

- [README](../README.md)
- [Architecture](ARCHITECTURE.md)
- [Specification](spec.md)
- [Quickstart Example](../examples/quickstart.py)
- [License](../LICENSE)
- [`git bisect` Docs](https://git-scm.com/docs/git-bisect)
- [`rubik/radon`](https://github.com/rubik/radon)

## Recommended Debugging Pipeline

1. **`hypobisect superpose`** — Rank competing bug hypotheses explicitly using priors and observed evidence likelihoods before tunneling on one guess.
2. **`hypobisect bisect`** — Locate the first divergence index in a monotone boolean invariant trace in `O(log N)` steps.
3. **`git bisect run pytest`** — Check out real Git commits when history-level execution is needed.
4. **`hypobisect contour`** (Python) or **`lizard`** (polyglot) — Inspect complexity hotspots around the isolated regression.
5. **`PyMC` / `NumPyro`** — Escalate to hierarchical Bayesian SFL only when multi-fault noisy spectra justify MCMC overhead.

## Comparison Summary: Complexity & Fault-Localization Scope

| Task | Best Tool | Key Advantage |
| :--- | :--- | :--- |
| Discrete hypothesis ranking + trace bisect | `hypobisect` | Zero runtime deps, instant CLI & MCP |
| Automated Git commit binary search | `git bisect` | Native commit graph traversal & execution |
| Python Halstead & Maintainability Index | `rubik/radon` | Exact Python `ast` metric coverage |
| Multi-language complexity (`20+` langs) | `terryyin/lizard` | Fast token parser without compiling |
| Continuous probabilistic SFL modeling | `PyMC` / `NumPyro` | NUTS/HMC & JAX/GPU acceleration |

## Maintenance & Re-Audit Cadence

- Review `rubik/radon`, `terryyin/lizard`, `pymc-devs/pymc`, and `pyro-ppl/numpyro` releases annually.
- Confirm `hypobisect` maintains zero external runtime dependencies on Python `3.11+` stdlib.
- Keep `hypobisect-mcp` compliant with stdio JSON-RPC 2.0 (`protocolVersion: 2026-07-28`).
- Run `python examples/quickstart.py` before tagging any release.
