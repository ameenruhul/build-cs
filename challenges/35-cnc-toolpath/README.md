# Challenge 35: CNC Toolpath Generation Engine

**Discipline:** Computational geometry and CAM  
**Eventual difficulty:** Advanced  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Generate simulated toolpaths for simple 2.5D milling operations.

## Scope

Start with simulation only; any real machining requires trained supervision, machine-specific review and validated limits.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply polygon offsets.
- Understand and apply path planning.
- Understand and apply collision checking.
- Understand and apply coordinate systems.
- Understand and apply g-code.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Geometry importer
- Offset planner
- Toolpath planner
- Stock simulator
- G-code exporter

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Geometry and paths | Import simple contours and generate offsets; test dimensions and self-intersections. |
| 2 | Pocketing | Generate passes respecting a selected cutter diameter and depth step; verify coverage on a grid. |
| 3 | Simulation | Simulate tool/stock interaction and reject out-of-bounds or collision cases. |
| 4 | Demo | Export G-code for a simple part and inspect it in an independent simulator; document assumptions. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- LinuxCNC documentation — https://linuxcnc.org/docs/
- FreeCAD CAM documentation — https://wiki.freecad.org/CAM_Workbench
- Computational Geometry — de Berg et al.

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Add adaptive clearing or supervised physical fabrication after safety review.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
