# Challenge 05: Independent Web Browser Engine

**Discipline:** Web systems and graphics  
**Eventual difficulty:** Expert  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Render and interact with a bounded set of local HTML/CSS pages without a Chromium or WebKit rendering backend.

## Scope

Begin with static content and local fixtures; do not claim safe browsing, complete standards compliance or public-web readiness.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply tokenization.
- Understand and apply tree structures.
- Understand and apply cSS cascade.
- Understand and apply layout.
- Understand and apply rasterization.
- Understand and apply event dispatch.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- HTML tokenizer/parser
- DOM
- CSS parser and cascade
- Layout tree
- Painter
- Event system

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | HTML and DOM | Parse a defined HTML subset; check tree construction and malformed input handling against fixtures. |
| 2 | CSS and layout | Implement selectors, cascade and block layout; compare boxes and computed styles with a reference browser. |
| 3 | Rendering | Paint text, borders, images and clipping; use screenshot comparisons with specified tolerance. |
| 4 | Interaction | Add links, scrolling and a bounded event model; demonstrate a curated offline site suite. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- WHATWG HTML Living Standard — https://html.spec.whatwg.org/
- CSS specifications — https://www.w3.org/Style/CSS/
- Web Platform Tests — https://github.com/web-platform-tests/wpt
- Web Browser Engineering — https://browser.engineering/

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Flexbox, accessibility tree or isolated JavaScript integration.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
