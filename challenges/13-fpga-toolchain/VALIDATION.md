# Validation — FPGA Synthesis and Place-and-Route

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **RTL to netlist** — Parse combinational expressions and produce a gate graph; simulate truth tables.
- [ ] M2: **Technology mapping** — Map gates to LUTs and handle sequential elements; verify equivalence on fixtures.
- [ ] M3: **Place and route** — Allocate cells and route connections on a toy or supported fabric; detect unroutable nets.
- [ ] M4: **Hardware demo** — Generate a supported bitstream through a documented backend or simulate the fabric; demonstrate counter/UART and validate signals.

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
