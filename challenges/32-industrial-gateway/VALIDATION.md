# Validation — Industrial Protocol Gateway

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Protocol fixture** — Decode and encode a small Modbus subset; test invalid lengths, timeouts and exceptions.
- [ ] M2: **Mapping** — Translate typed register values into a documented canonical representation; test units and endianness.
- [ ] M3: **Second protocol** — Expose data through MQTT or OPC UA using a library; verify end-to-end values and reconnect behavior.
- [ ] M4: **Demo** — Connect simulated endpoints or isolated bench devices; publish latency, error handling and mapping config.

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
