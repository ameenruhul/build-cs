# Validation — Binary Decompiler

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Instruction IR** — Decode a supported instruction subset and build semantic IR; test known machine-code fixtures.
- [ ] M2: **Control flow** — Identify blocks and direct branches; compare CFG edges with hand-annotated examples.
- [ ] M3: **Dataflow** — Recover variables and expressions using defined calling convention; test simple compiled functions.
- [ ] M4: **Decompiler demo** — Emit pseudo-C for loops and branches; where executable, compare behavior on test inputs with original programs.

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
