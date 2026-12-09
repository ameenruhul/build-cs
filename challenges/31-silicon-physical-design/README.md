# Challenge 31: Semiconductor Physical Design Toolchain

**Discipline:** Digital design and EDA  
**Eventual difficulty:** Expert  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Turn a small gate-level digital design into a layout on a documented open process design kit.

## Scope

Use open PDKs and permitted tooling; target a small circuit; no guarantee of tapeout or foundry sign-off.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply netlists.
- Understand and apply floorplanning.
- Understand and apply placement.
- Understand and apply clock trees.
- Understand and apply routing.
- Understand and apply timing and DRC.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Netlist importer
- Floorplanner
- Placer
- Router
- Timing evaluator
- Layout export

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Netlist and technology | Import a small gate graph and library geometry; check pin connectivity and cell bounds. |
| 2 | Placement | Place cells legally; measure overlap, density and wirelength. |
| 3 | Routing | Route connections on a simplified or open-PDK grid; check shorts, opens and spacing. |
| 4 | Layout demo | Export a layout using documented formats; compare connectivity and run available DRC/LVS checks. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- OpenROAD documentation — https://openroad.readthedocs.io/
- SkyWater open PDK — https://github.com/google/skywater-pdk
- KLayout documentation — https://www.klayout.de/doc.html

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Clock-tree synthesis, timing-driven optimization or small processor layout.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
