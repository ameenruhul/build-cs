# Validation — Distributed Filesystem

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Local chunk store** — Store files as checksummed chunks and reconstruct them; test corruption and missing chunks.
- [ ] M2: **Remote metadata** — Add networked storage and namespace operations; test concurrent reads/writes under stated semantics.
- [ ] M3: **Replication** — Replicate chunks and repair after node loss; inject disconnects and verify acknowledged data.
- [ ] M4: **Filesystem demo** — Mount or expose a file API across three nodes; run randomized file operations and compare with a reference model.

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
