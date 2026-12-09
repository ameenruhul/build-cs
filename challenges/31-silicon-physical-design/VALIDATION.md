# Validation — Semiconductor Physical Design Toolchain

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Netlist and technology** — Import a small gate graph and library geometry; check pin connectivity and cell bounds.
- [ ] M2: **Placement** — Place cells legally; measure overlap, density and wirelength.
- [ ] M3: **Routing** — Route connections on a simplified or open-PDK grid; check shorts, opens and spacing.
- [ ] M4: **Layout demo** — Export a layout using documented formats; compare connectivity and run available DRC/LVS checks.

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
