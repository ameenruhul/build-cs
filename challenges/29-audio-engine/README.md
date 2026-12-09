# Challenge 29: Real-time Audio Production Engine

**Discipline:** Audio and DSP  
**Eventual difficulty:** Advanced  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Build a low-latency multitrack audio processing core with recording and playback.

## Scope

Use safe listening levels and existing device APIs; start with offline processing then local audio hardware.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply sampling.
- Understand and apply dSP.
- Understand and apply fFT.
- Understand and apply ring buffers.
- Understand and apply real-time constraints.
- Understand and apply mIDI timing.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Audio graph
- Buffer management
- Mixer
- Effect nodes
- Transport
- Device adapter

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Offline DSP | Implement gain, mixing and filters; compare impulse/frequency responses with reference calculations. |
| 2 | Timeline | Support clip placement and sample-accurate mixing; verify against synthetic waveforms. |
| 3 | Real-time I/O | Integrate a device callback and lock-free or bounded queue; measure underruns and latency. |
| 4 | Session demo | Record or load multiple tracks, process and export; verify sample count, clipping and synchronization. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- PortAudio documentation — https://www.portaudio.com/docs/
- The Scientist and Engineer’s Guide to DSP — https://www.dspguide.com/
- JACK audio connection kit — https://jackaudio.org/

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Plugin hosting, MIDI sequencing or latency compensation.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
