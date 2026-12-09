# Validation — CNC Toolpath Generation Engine

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Geometry and paths** — Import simple contours and generate offsets; test dimensions and self-intersections.
- [ ] M2: **Pocketing** — Generate passes respecting a selected cutter diameter and depth step; verify coverage on a grid.
- [ ] M3: **Simulation** — Simulate tool/stock interaction and reject out-of-bounds or collision cases.
- [ ] M4: **Demo** — Export G-code for a simple part and inspect it in an independent simulator; document assumptions.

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
