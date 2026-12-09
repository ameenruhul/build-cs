# Validation — Cross-platform Embedded Firmware Platform

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Board abstraction** — Compile identical GPIO/timer application for two targets; verify expected behavior.
- [ ] M2: **Peripheral APIs** — Add UART and sensor interfaces; test mocked drivers and actual development boards.
- [ ] M3: **Update pipeline** — Build signed versioned artifacts and validate signatures before accepting updates; test interrupted transfers.
- [ ] M4: **Fleet demo** — Deploy a benign update to two boards and demonstrate rollback after a deliberately invalid image.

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
