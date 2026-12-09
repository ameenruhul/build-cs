# Challenge 09: Finite Element Simulation Engine

**Discipline:** Scientific computing  
**Eventual difficulty:** Advanced  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Solve a bounded class of 2D elliptic PDEs using finite elements.

## Scope

Begin with scalar Poisson or steady heat conduction on simple geometry; not certified engineering analysis.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply pDEs.
- Understand and apply weak formulation.
- Understand and apply numerical quadrature.
- Understand and apply sparse matrices.
- Understand and apply boundary conditions.
- Understand and apply error convergence.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Mesh reader
- Element matrices
- Global assembly
- Boundary-condition handling
- Linear solver
- Visualization

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | 1D reference | Derive and implement linear elements for a 1D problem; compare with an analytical solution. |
| 2 | 2D assembly | Assemble triangular elements and Dirichlet conditions; test symmetry and matrix dimensions. |
| 3 | Solver and convergence | Solve benchmark problems; show error decreases with mesh refinement and report norms. |
| 4 | Demonstration | Simulate a 2D heat plate with defined boundary conditions; compare to an analytical or trusted FEM reference. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- FEniCSx tutorial — https://jsdokken.com/dolfinx-tutorial/
- MFEM documentation — https://mfem.org/
- The Finite Element Method: Its Basis and Fundamentals — Zienkiewicz et al.

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Linear elasticity, adaptive refinement or transient conduction.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
