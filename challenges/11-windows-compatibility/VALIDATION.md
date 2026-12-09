# Validation — Windows Application Compatibility Layer

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **PE loader** — Parse and validate PE headers and map sections for known test executables; reject malformed inputs.
- [ ] M2: **Imports and execution** — Resolve a few console/runtime imports and execute benign test programs; compare output on Windows.
- [ ] M3: **Core shims** — Implement file, process or thread APIs for documented cases; test handle lifetimes and error behavior.
- [ ] M4: **Compatibility demo** — Run several selected redistributable console apps without a Windows VM; publish the supported API matrix.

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
