# Challenge 20: Binary Decompiler

**Discipline:** Program analysis  
**Eventual difficulty:** Expert  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Recover readable pseudo-C for small compiled programs and explain recovered control flow.

## Scope

Use self-authored or legally redistributable binaries; no bypassing protections or targeting proprietary applications.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply instruction decoding.
- Understand and apply control-flow graphs.
- Understand and apply dataflow.
- Understand and apply sSA.
- Understand and apply type inference.
- Understand and apply aBI.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Disassembler adapter
- CFG builder
- IR
- Dataflow analyzer
- Structure recovery
- Emitter

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Instruction IR | Decode a supported instruction subset and build semantic IR; test known machine-code fixtures. |
| 2 | Control flow | Identify blocks and direct branches; compare CFG edges with hand-annotated examples. |
| 3 | Dataflow | Recover variables and expressions using defined calling convention; test simple compiled functions. |
| 4 | Decompiler demo | Emit pseudo-C for loops and branches; where executable, compare behavior on test inputs with original programs. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- Ghidra — https://github.com/NationalSecurityAgency/ghidra
- Capstone — https://www.capstone-engine.org/
- Intel architecture manuals — https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Recover indirect jumps, structs or optimized functions with uncertainty annotations.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
