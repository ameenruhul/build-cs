# Validation — Distributed Relational Database

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Single-node engine** — Support tables, inserts, scans and predicates; compare results with SQLite for the supported subset.
- [ ] M2: **Durable storage** — Implement pages, index and WAL; kill/restart during writes and check recovery against committed state.
- [ ] M3: **Transactions** — Implement a specified isolation level; test concurrent schedules, aborts and uniqueness.
- [ ] M4: **Replication** — Replicate through a documented consensus design; crash one of three nodes and verify committed data under stated assumptions.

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
