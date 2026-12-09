# Challenge 01: Parametric 3D CAD Engine

**Discipline:** Computational geometry  
**Eventual difficulty:** Advanced  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Build a small parametric solid modeler that produces valid, editable mechanical parts.

## Scope

Start with planar sketches, extruded polygonal solids and rigid assemblies; do not promise industrial NURBS or full STEP compatibility.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply vectors and matrices.
- Understand and apply coordinate frames.
- Understand and apply topology and boundary representations.
- Understand and apply constraint solving.
- Understand and apply floating-point robustness.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Sketch editor or CLI
- Constraint solver
- Solid/topology kernel
- Mesh renderer
- Import/export adapters

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Sketch geometry | Create lines, arcs or circles and solve a documented subset of constraints; residuals meet a declared tolerance. |
| 2 | Solid construction | Extrude closed sketches into valid solids; verify volumes and manifold edges for known shapes. |
| 3 | Boolean and assembly operations | Support a bounded class of intersections/unions and place components using rigid transforms; reject unsupported cases. |
| 4 | Export and demonstration | Export STL or another documented format; design and assemble a simple mechanical mechanism and verify dimensions. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- Open CASCADE Technology documentation — https://dev.opencascade.org/doc/overview/html/
- FreeCAD source and documentation — https://github.com/FreeCAD/FreeCAD
- Computational Geometry: Algorithms and Applications — de Berg et al.

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Add a robust B-rep kernel, STEP exchange or parametric change propagation.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
