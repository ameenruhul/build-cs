# Validation — C Compiler from Scratch

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Expressions and parser** — Tokenize and parse arithmetic and control-flow fixtures; test syntax errors and precedence.
- [ ] M2: **Types and functions** — Support integer types, variables, functions and scopes; compare valid results with GCC or Clang.
- [ ] M3: **Native code** — Generate assembly or object code for one target ABI; test calls, stack alignment, pointers and arrays.
- [ ] M4: **Real programs** — Compile a curated nontrivial C corpus and run differential tests excluding undefined behavior.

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
