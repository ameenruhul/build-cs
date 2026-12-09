# Validation — Finite Element Simulation Engine

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **1D reference** — Derive and implement linear elements for a 1D problem; compare with an analytical solution.
- [ ] M2: **2D assembly** — Assemble triangular elements and Dirichlet conditions; test symmetry and matrix dimensions.
- [ ] M3: **Solver and convergence** — Solve benchmark problems; show error decreases with mesh refinement and report norms.
- [ ] M4: **Demonstration** — Simulate a 2D heat plate with defined boundary conditions; compare to an analytical or trusted FEM reference.

## Test matrix

| Test ID | Input / scenario | Expected output or invariant | Independent oracle / tolerance | Actual result / evidence | Status |
|---|---|---|---|---|---|
| T01 | Minimal normal case | | | | Not run |
| T02 | Boundary case | | | | Not run |
| T03 | Invalid input | | | | Not run |
| T04 | Failure or recovery scenario | | | | Not run |
| T05 | Reference comparison | | | | Not run |

## Reproducibility and reporting

- Source commit, platform and dependency versions:
- Test commands and fixture source/license:
- Reference implementation/specification/version:
- Numerical tolerances or compatibility subset, where applicable:
- Performance method (if relevant): hardware, workload, warmup, repetitions and summary statistic:
- Actual test results and raw evidence links:
- Known failing tests, unsupported features and threats to validity:

Do not use student-built implementations on critical infrastructure. Use isolated simulations, owned data and authorized hardware. Record costs and safety constraints if relevant.
