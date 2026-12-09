# Validation — Parametric 3D CAD Engine

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Sketch geometry** — Create lines, arcs or circles and solve a documented subset of constraints; residuals meet a declared tolerance.
- [ ] M2: **Solid construction** — Extrude closed sketches into valid solids; verify volumes and manifold edges for known shapes.
- [ ] M3: **Boolean and assembly operations** — Support a bounded class of intersections/unions and place components using rigid transforms; reject unsupported cases.
- [ ] M4: **Export and demonstration** — Export STL or another documented format; design and assemble a simple mechanical mechanism and verify dimensions.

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
