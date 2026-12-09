# Challenge 07: Industrial PLC Programming Platform

**Discipline:** Real-time systems  
**Eventual difficulty:** Advanced  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Implement a programmable logic controller simulator and runtime with a simple engineering interface.

## Scope

Use virtual devices or a low-voltage bench rig only; no live factory, safety interlocks or machinery control.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply finite-state machines.
- Understand and apply cyclic execution.
- Understand and apply determinism.
- Understand and apply parsing.
- Understand and apply real-time scheduling.
- Understand and apply industrial I/O.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Program parser
- Execution runtime
- Timer/counter library
- I/O simulator
- Trace viewer

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Execution model | Implement scan cycles and Boolean instructions; verify truth tables and deterministic traces. |
| 2 | Language | Parse a documented subset of Structured Text or ladder logic; verify counters, timers and state transitions. |
| 3 | I/O and debugging | Connect a simulated I/O device and expose trace/step debugging; measure cycle jitter. |
| 4 | Bench demonstration | Run an automated conveyor or traffic-light simulation; optionally use isolated low-voltage LEDs/sensors. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- IEC 61131-3 standard (consult institutional access)
- OpenPLC project — https://github.com/thiagoralves/OpenPLC_v3
- Beremiz — https://github.com/beremiz/beremiz

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Add Modbus integration, graphical ladder editing or deterministic scheduling analysis.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
