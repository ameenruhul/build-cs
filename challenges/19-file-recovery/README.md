# Challenge 19: File Recovery Engine

**Discipline:** Storage and filesystems  
**Eventual difficulty:** Advanced  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Recover files from deliberately damaged or deleted data in owned disk images.

## Scope

Work read-only on synthetic or explicitly authorized images; never scan someone else’s device.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply binary formats.
- Understand and apply block allocation.
- Understand and apply metadata.
- Understand and apply checksums.
- Understand and apply heuristic carving.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Image reader
- Filesystem parser
- Recovery planner
- File carver
- Report generator

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Image parsing | Parse a FAT32 or ext2 image and enumerate files; compare with known directory contents. |
| 2 | Deleted entries | Recover synthetic deleted files when blocks remain available; measure byte-for-byte match. |
| 3 | Corruption handling | Handle damaged metadata without modifying images; flag uncertain or partial recovery. |
| 4 | Evaluation | Create a corpus with known originals and deletion/overwrite scenarios; report recovery precision and recall. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- The Sleuth Kit — https://www.sleuthkit.org/
- Linux ext4 documentation — https://docs.kernel.org/filesystems/ext4/
- File System Forensic Analysis — Brian Carrier

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Add NTFS parsing or file carving for additional formats.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
