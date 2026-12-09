# Challenge 37: Document Rendering Engine

**Discipline:** Graphics and software architecture  
**Eventual difficulty:** Expert  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Render a documented subset of complex paginated documents with consistent layout.

## Scope

Choose one format first (e.g. DOCX or PDF); use licensed fonts/fixtures; avoid full Office compatibility claims.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply file formats.
- Understand and apply text shaping.
- Understand and apply typography.
- Understand and apply layout.
- Understand and apply pagination.
- Understand and apply vector graphics.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Format reader
- Document model
- Text shaping adapter
- Layout engine
- Painter
- Image export

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Document model | Parse supported content and styles from synthetic fixtures; reject malformed inputs. |
| 2 | Text layout | Implement line breaking, paragraphs and margins; compare measured layout with expected values. |
| 3 | Pagination | Handle page breaks, tables or positioned graphics for selected cases; test overflow. |
| 4 | Rendering demo | Render a curated document suite and compare page counts, text and visual diffs with reference output. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- ECMA-376 Office Open XML — https://ecma-international.org/publications-and-standards/standards/ecma-376/
- HarfBuzz — https://harfbuzz.github.io/
- PDF Association — https://pdfa.org/

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Support another file format, bidirectional text or complex tables.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
