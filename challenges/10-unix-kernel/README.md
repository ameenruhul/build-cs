# Challenge 10: Small Unix-like Operating System

**Discipline:** Operating systems  
**Eventual difficulty:** Expert  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Boot a small kernel, run isolated tasks and provide basic userspace services.

## Scope

Use a VM initially; target one architecture and firmware path; no security or POSIX compliance claims.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply boot protocol.
- Understand and apply interrupts.
- Understand and apply paging.
- Understand and apply scheduling.
- Understand and apply system calls.
- Understand and apply filesystems.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Boot entry
- Console
- Memory allocator
- Interrupt handling
- Scheduler
- Syscalls
- Filesystem

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Boot | Boot in QEMU, initialize a console and handle a controlled exception; save serial logs. |
| 2 | Memory and tasks | Implement page allocation, address mapping and cooperative or preemptive scheduling; run multiple tasks. |
| 3 | Userspace | Load a tiny program and implement a small syscall interface; test invalid access and task termination. |
| 4 | System demo | Provide file-like I/O or a simple filesystem and shell; run a curated set of programs in the VM. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- OSDev Wiki — https://wiki.osdev.org/
- Operating Systems: Three Easy Pieces — https://pages.cs.wisc.edu/~remzi/OSTEP/
- xv6 — https://github.com/mit-pdos/xv6-riscv

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Physical hardware boot, networking or a self-hosted compiler.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
