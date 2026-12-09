# Challenge 11: Windows Application Compatibility Layer

**Discipline:** Operating systems and ABI  
**Eventual difficulty:** Expert  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Run a bounded selection of simple Windows executables on Linux via a user-space compatibility runtime.

## Scope

Use self-authored or permissively licensed test binaries; focus on one architecture and console APIs; do not bypass DRM or security controls.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply executable formats.
- Understand and apply aBI and calling conventions.
- Understand and apply dynamic linking.
- Understand and apply oS APIs.
- Understand and apply resource lifetimes.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- PE loader
- Import resolver
- Win32 API shims
- Handle table
- Path translation
- Test binaries

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | PE loader | Parse and validate PE headers and map sections for known test executables; reject malformed inputs. |
| 2 | Imports and execution | Resolve a few console/runtime imports and execute benign test programs; compare output on Windows. |
| 3 | Core shims | Implement file, process or thread APIs for documented cases; test handle lifetimes and error behavior. |
| 4 | Compatibility demo | Run several selected redistributable console apps without a Windows VM; publish the supported API matrix. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- Microsoft PE format — https://learn.microsoft.com/en-us/windows/win32/debug/pe-format
- Wine source — https://github.com/wine-mirror/wine
- Microsoft Win32 API docs — https://learn.microsoft.com/en-us/windows/win32/api/

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Add a small windowing or graphics API subset.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
