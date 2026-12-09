# Validation — Small Unix-like Operating System

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Boot** — Boot in QEMU, initialize a console and handle a controlled exception; save serial logs.
- [ ] M2: **Memory and tasks** — Implement page allocation, address mapping and cooperative or preemptive scheduling; run multiple tasks.
- [ ] M3: **Userspace** — Load a tiny program and implement a small syscall interface; test invalid access and task termination.
- [ ] M4: **System demo** — Provide file-like I/O or a simple filesystem and shell; run a curated set of programs in the VM.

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
