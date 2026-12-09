# Validation — Industrial PLC Programming Platform

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Execution model** — Implement scan cycles and Boolean instructions; verify truth tables and deterministic traces.
- [ ] M2: **Language** — Parse a documented subset of Structured Text or ladder logic; verify counters, timers and state transitions.
- [ ] M3: **I/O and debugging** — Connect a simulated I/O device and expose trace/step debugging; measure cycle jitter.
- [ ] M4: **Bench demonstration** — Run an automated conveyor or traffic-light simulation; optionally use isolated low-voltage LEDs/sensors.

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
