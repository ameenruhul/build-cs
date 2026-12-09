# Challenge 15: Cross-platform Embedded Firmware Platform

**Discipline:** Embedded systems  
**Eventual difficulty:** Advanced  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Run one portable application on multiple microcontroller targets with update and rollback support.

## Scope

Begin with two development boards and harmless firmware; use documented bootloaders and signed images; no unattended critical equipment.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply cross compilation.
- Understand and apply hALs.
- Understand and apply memory maps.
- Understand and apply peripheral drivers.
- Understand and apply bootloaders.
- Understand and apply cryptographic verification.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Board definitions
- HAL
- Build tool
- Simulator/test mocks
- Update manifest
- Recovery workflow

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Board abstraction | Compile identical GPIO/timer application for two targets; verify expected behavior. |
| 2 | Peripheral APIs | Add UART and sensor interfaces; test mocked drivers and actual development boards. |
| 3 | Update pipeline | Build signed versioned artifacts and validate signatures before accepting updates; test interrupted transfers. |
| 4 | Fleet demo | Deploy a benign update to two boards and demonstrate rollback after a deliberately invalid image. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- Zephyr documentation — https://docs.zephyrproject.org/
- ESP-IDF programming guide — https://docs.espressif.com/projects/esp-idf/
- MCUboot — https://docs.mcuboot.com/

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Add third target, simulator integration and staged rollouts.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
