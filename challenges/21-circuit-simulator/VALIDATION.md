# Validation — SPICE-like Circuit Simulator

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **DC linear analysis** — Parse resistors and sources; solve node voltages and compare with hand calculations.
- [ ] M2: **Dynamic elements** — Add capacitors/inductors and time stepping; verify RC/RL time constants and convergence.
- [ ] M3: **Nonlinear devices** — Implement a diode model with Newton iteration; test convergence and failure diagnostics.
- [ ] M4: **Reference comparison** — Compare a documented set of circuits with ngspice; publish error norms, tolerances and assumptions.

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
