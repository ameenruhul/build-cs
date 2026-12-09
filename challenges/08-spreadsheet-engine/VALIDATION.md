# Validation — Spreadsheet Calculation Engine

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Core cells** — Store typed cells and evaluate arithmetic with references; test errors and empty values.
- [ ] M2: **Dependencies** — Build a graph and detect cycles; verify recalculation on edits and multi-cell references.
- [ ] M3: **Functions and ranges** — Implement aggregate, conditional and lookup functions; compare against independent fixtures or LibreOffice.
- [ ] M4: **Workbook demo** — Load or import a representative workbook and recalculate after edits; report unsupported functions and performance.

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
