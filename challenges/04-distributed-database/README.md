# Challenge 04: Distributed Relational Database

**Discipline:** Database systems  
**Eventual difficulty:** Expert  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Build a small transactional relational database and replicate committed data across nodes.

## Scope

Support a documented SQL subset and fixed cluster membership; do not claim full SQL compliance or production durability.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply relational algebra.
- Understand and apply b-trees.
- Understand and apply buffer management.
- Understand and apply write-ahead logging.
- Understand and apply isolation.
- Understand and apply consensus.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Parser and executor
- Page store
- Index
- Transaction manager
- Log and recovery
- Replication

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Single-node engine | Support tables, inserts, scans and predicates; compare results with SQLite for the supported subset. |
| 2 | Durable storage | Implement pages, index and WAL; kill/restart during writes and check recovery against committed state. |
| 3 | Transactions | Implement a specified isolation level; test concurrent schedules, aborts and uniqueness. |
| 4 | Replication | Replicate through a documented consensus design; crash one of three nodes and verify committed data under stated assumptions. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- Database System Concepts — Silberschatz et al.
- CMU Database Group educational materials — https://15445.courses.cs.cmu.edu/
- Raft paper and resources — https://raft.github.io/
- SQLite architecture — https://www.sqlite.org/arch.html

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Query optimization, snapshot isolation or online membership changes.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
