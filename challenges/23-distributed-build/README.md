# Challenge 23: Distributed Build System

**Discipline:** Build engineering and distributed systems  
**Eventual difficulty:** Advanced  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Schedule compilation across machines and cache reproducible build artifacts.

## Scope

Start with trusted workers on a private network; use sandboxed fixtures; never execute untrusted jobs by default.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply dependency DAGs.
- Understand and apply content hashing.
- Understand and apply hermetic builds.
- Understand and apply remote execution.
- Understand and apply scheduling.
- Understand and apply caching.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Build graph
- Action digest
- Artifact store
- Worker protocol
- Scheduler
- Execution sandbox

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Local graph | Execute independent tasks according to dependency order; detect cycles and incremental changes. |
| 2 | Cache | Hash declared inputs and store artifacts; demonstrate correct hits/misses after source or flag changes. |
| 3 | Remote workers | Dispatch jobs to two trusted workers; handle retries and worker disconnects. |
| 4 | Build demo | Build a multi-target C/C++ project; verify output equivalence and report speedup/cache behavior. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- Bazel remote execution API — https://github.com/bazelbuild/remote-apis
- Ninja manual — https://ninja-build.org/manual.html
- Build Systems à la Carte — Mokhov, Mitchell and Peyton Jones

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Add sandboxing, reproducible toolchain packaging or heterogeneous workers.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
