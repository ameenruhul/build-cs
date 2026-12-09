# Validation — PCB Autorouter

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Board model** — Parse a documented board format or fixture; display pads, obstacles and connectivity.
- [ ] M2: **Single-net routing** — Route around obstacles using A* or Lee routing; test connectivity, clearance and unreachable cases.
- [ ] M3: **Multi-net routing** — Add vias, layer transitions and rip-up/reroute; report unrouted nets rather than hiding them.
- [ ] M4: **Manufacturing demonstration** — Export a small board; independently check in KiCad DRC, optionally fabricate and test a low-voltage prototype.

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
