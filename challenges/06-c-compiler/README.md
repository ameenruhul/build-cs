# Challenge 06: C Compiler from Scratch

**Discipline:** Compiler engineering  
**Eventual difficulty:** Advanced  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Translate a meaningful subset of C to native executable code.

## Scope

Target one ABI and architecture; document unsupported C features and undefined behavior.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply lexing.
- Understand and apply context-free grammars.
- Understand and apply type systems.
- Understand and apply iR.
- Understand and apply calling conventions.
- Understand and apply register allocation.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Tokenizer
- Parser and AST
- Semantic checker
- IR
- Code generator
- Test harness

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Expressions and parser | Tokenize and parse arithmetic and control-flow fixtures; test syntax errors and precedence. |
| 2 | Types and functions | Support integer types, variables, functions and scopes; compare valid results with GCC or Clang. |
| 3 | Native code | Generate assembly or object code for one target ABI; test calls, stack alignment, pointers and arrays. |
| 4 | Real programs | Compile a curated nontrivial C corpus and run differential tests excluding undefined behavior. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- C language reference — https://en.cppreference.com/w/c
- chibicc — https://github.com/rui314/chibicc
- Compiler Explorer — https://godbolt.org/
- Engineering a Compiler — Cooper and Torczon

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Add structs, optimization, separate compilation or compile a substantial existing C library.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
