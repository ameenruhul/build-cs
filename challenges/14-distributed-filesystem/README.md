# Challenge 14: Distributed Filesystem

**Discipline:** Distributed systems  
**Eventual difficulty:** Expert  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Expose a filesystem interface backed by replicated storage across multiple nodes.

## Scope

Use a local test cluster and disposable data; specify consistency and failure model; do not use as sole storage.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply chunking.
- Understand and apply metadata.
- Understand and apply replication.
- Understand and apply consistency.
- Understand and apply concurrency.
- Understand and apply failure recovery.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Client or FUSE adapter
- Metadata service
- Chunk store
- Replication
- Recovery
- Integrity checker

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Local chunk store | Store files as checksummed chunks and reconstruct them; test corruption and missing chunks. |
| 2 | Remote metadata | Add networked storage and namespace operations; test concurrent reads/writes under stated semantics. |
| 3 | Replication | Replicate chunks and repair after node loss; inject disconnects and verify acknowledged data. |
| 4 | Filesystem demo | Mount or expose a file API across three nodes; run randomized file operations and compare with a reference model. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- FUSE documentation — https://github.com/libfuse/libfuse
- Ceph architecture — https://docs.ceph.com/
- Designing Data-Intensive Applications — Martin Kleppmann

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Snapshots, deduplication or metadata consensus.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
