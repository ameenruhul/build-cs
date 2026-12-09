# Challenge 13: FPGA Synthesis and Place-and-Route

**Discipline:** Digital design and EDA  
**Eventual difficulty:** Expert  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Map a small Verilog subset into a supported FPGA fabric and run a real or simulated design.

## Scope

Use a documented open FPGA family or toy fabric; do not reverse-engineer restricted bitstreams; start with combinational logic.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply boolean algebra.
- Understand and apply rTL.
- Understand and apply netlists.
- Understand and apply technology mapping.
- Understand and apply graph algorithms.
- Understand and apply timing analysis.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- HDL parser
- Netlist IR
- Logic optimizer
- LUT mapper
- Placement/routing
- Bitstream adapter

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | RTL to netlist | Parse combinational expressions and produce a gate graph; simulate truth tables. |
| 2 | Technology mapping | Map gates to LUTs and handle sequential elements; verify equivalence on fixtures. |
| 3 | Place and route | Allocate cells and route connections on a toy or supported fabric; detect unroutable nets. |
| 4 | Hardware demo | Generate a supported bitstream through a documented backend or simulate the fabric; demonstrate counter/UART and validate signals. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- Yosys documentation — https://yosyshq.readthedocs.io/
- nextpnr — https://github.com/YosysHQ/nextpnr
- Project IceStorm — https://clifford.at/icestorm/

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Map a small RISC-V processor and report timing/resource utilization.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
