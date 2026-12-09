# Challenge 34: Simulink-like Block Simulation

**Discipline:** Control systems and software engineering  
**Eventual difficulty:** Advanced  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Implement a graphical or declarative block-diagram simulator with continuous/discrete signals.

## Scope

Begin with scalar blocks and fixed-step integration; use simulated control loops, not live safety-critical machinery.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply directed graphs.
- Understand and apply signal flow.
- Understand and apply oDE solvers.
- Understand and apply sample times.
- Understand and apply feedback control.
- Understand and apply code generation.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Block definitions
- Graph validator
- Scheduler
- Solver
- Trace viewer
- Optional editor

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Block graph | Create gains, sums and sources; topologically schedule acyclic graphs and detect algebraic loops. |
| 2 | Dynamic blocks | Add integrators and discrete delays; compare step responses with analytic or trusted solutions. |
| 3 | Control system | Build a PID or mass-spring model; check stability and error under stated parameters. |
| 4 | Simulation demo | Run a configurable model, visualize signals and compare trajectories across time steps. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- Modelica specification — https://specification.modelica.org/
- Python Control documentation — https://python-control.readthedocs.io/
- Feedback Systems — https://fbsbook.org/

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Generate embedded C for a verified discrete controller or support multi-rate graphs.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
