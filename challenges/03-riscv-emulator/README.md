# Challenge 03: RISC-V Computer Emulator

**Discipline:** Computer architecture  
**Eventual difficulty:** Advanced  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Implement a deterministic RISC-V machine capable of executing compiled programs and ultimately booting Linux.

## Scope

Begin with RV32I or RV64I user-mode execution; Linux boot is a stretch until privileged architecture and peripherals are implemented.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply instruction encoding.
- Understand and apply registers and memory.
- Understand and apply eLF.
- Understand and apply exceptions.
- Understand and apply virtual memory.
- Understand and apply interrupts.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Instruction decoder
- CPU execution loop
- Memory bus
- ELF loader
- Machine-mode devices
- Test harness

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Base ISA | Implement selected integer instructions and compare register/memory traces against a reference emulator. |
| 2 | Program loading | Load a static ELF and implement a limited execution environment; run compiled arithmetic and memory programs. |
| 3 | System emulation | Implement documented privileged features, traps, timer and serial console; exercise exception tests. |
| 4 | System demonstration | Boot a tiny bare-metal OS or Linux-compatible kernel configuration; publish exact supported ISA and logs. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- RISC-V specifications — https://riscv.org/specifications/
- Spike reference simulator — https://github.com/riscv-software-src/riscv-isa-sim
- QEMU documentation — https://www.qemu.org/docs/master/

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Boot an unmodified Linux kernel with MMU and a minimal userspace.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
