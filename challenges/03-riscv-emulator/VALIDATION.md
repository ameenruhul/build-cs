# Validation — RISC-V Computer Emulator

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Base ISA** — Implement selected integer instructions and compare register/memory traces against a reference emulator.
- [ ] M2: **Program loading** — Load a static ELF and implement a limited execution environment; run compiled arithmetic and memory programs.
- [ ] M3: **System emulation** — Implement documented privileged features, traps, timer and serial console; exercise exception tests.
- [ ] M4: **System demonstration** — Boot a tiny bare-metal OS or Linux-compatible kernel configuration; publish exact supported ISA and logs.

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
