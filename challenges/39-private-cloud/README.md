# Challenge 39: Private Cloud Provisioning Platform

**Discipline:** Infrastructure engineering  
**Eventual difficulty:** Expert  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Provision and manage a small cluster of owned machines through declarative configuration.

## Scope

Start with local VMs; destructive operations require explicit confirmation and disposable disks; no public cloud service claims.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply infrastructure as code.
- Understand and apply networking.
- Understand and apply provisioning.
- Understand and apply scheduling.
- Understand and apply configuration management.
- Understand and apply recovery.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Inventory
- Provisioning workflow
- Network config
- Workload manager
- Health monitor
- State store

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Inventory and config | Describe nodes and reconcile desired/observed state; test idempotence on local VMs. |
| 2 | Provisioning | Automate a disposable node setup; validate successful and failed provisioning with logs. |
| 3 | Workloads | Deploy a service across nodes and monitor health; test restart and node replacement. |
| 4 | Cluster demo | Bring up three or more local VMs, deploy a service and recover from simulated node loss. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- OpenStack documentation — https://docs.openstack.org/
- Kubernetes documentation — https://kubernetes.io/docs/
- cloud-init documentation — https://cloudinit.readthedocs.io/

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Owned bare-metal provisioning, storage orchestration or rolling updates.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
