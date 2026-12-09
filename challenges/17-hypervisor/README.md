# Challenge 17: Minimal Hypervisor

**Discipline:** Virtualization  
**Eventual difficulty:** Expert  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Boot and isolate simple guest virtual machines using a documented virtualization interface.

## Scope

Use local guests and disposable images; KVM is acceptable for hardware virtualization; not a production isolation boundary.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply privilege levels.
- Understand and apply virtual CPU state.
- Understand and apply guest memory.
- Understand and apply vM exits.
- Understand and apply device emulation.
- Understand and apply interrupt delivery.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- VM manager
- Guest memory mapper
- vCPU loop
- Virtual serial device
- Loader
- Lifecycle control

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Guest execution | Create a VM and execute a tiny guest payload; inspect exits and register state. |
| 2 | Devices | Implement virtual serial output and simple device I/O; test invalid guest accesses. |
| 3 | Boot | Load a small Linux guest or educational kernel with documented boot parameters. |
| 4 | Multi-guest demo | Run two guests and verify separate memory, clean teardown and failure handling. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- Linux KVM API — https://docs.kernel.org/virt/kvm/api.html
- Intel architecture manuals — https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html
- Firecracker — https://github.com/firecracker-microvm/firecracker

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Virtual networking, virtio block devices or snapshot/restore.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
