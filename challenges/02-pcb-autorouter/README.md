# Challenge 02: PCB Autorouter

**Discipline:** Algorithms and EDA  
**Eventual difficulty:** Advanced  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Route a constrained two-layer PCB from a netlist and component placement.

## Scope

Use a low-voltage demonstration board; begin with fixed placement, simple trace widths and clearance; no RF or safety-critical claims.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply graphs and shortest paths.
- Understand and apply grid search and A*.
- Understand and apply spatial indexing.
- Understand and apply computational geometry.
- Understand and apply multi-objective optimization.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Netlist importer
- Occupancy and clearance model
- Router
- Via handling
- Design-rule checker
- KiCad export

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Board model | Parse a documented board format or fixture; display pads, obstacles and connectivity. |
| 2 | Single-net routing | Route around obstacles using A* or Lee routing; test connectivity, clearance and unreachable cases. |
| 3 | Multi-net routing | Add vias, layer transitions and rip-up/reroute; report unrouted nets rather than hiding them. |
| 4 | Manufacturing demonstration | Export a small board; independently check in KiCad DRC, optionally fabricate and test a low-voltage prototype. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- KiCad developer documentation — https://dev-docs.kicad.org/
- Freerouting — https://github.com/freerouting/freerouting
- Introduction to Algorithms — Cormen et al.

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Support differential pairs, length matching or constrained placement.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
