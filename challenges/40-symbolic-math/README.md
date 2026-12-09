# Challenge 40: Symbolic Mathematics Engine

**Discipline:** Algorithms and mathematics  
**Eventual difficulty:** Advanced  
**Format:** Self-paced; individual or team; AI optional; open source.

## Objective

Manipulate symbolic expressions and solve a bounded class of algebra/calculus problems.

## Scope

Define real/rational domain assumptions explicitly; return unsupported or conditional results rather than guessing.

This is an educational implementation, not a production-ready replacement. Agree on a small initial feature set and use existing libraries for peripheral functionality where useful. Clearly identify which core mechanism you implemented yourself, what dependencies provide and what remains unsupported. Start with software or simulated fixtures whenever practical; equipment and paid services are optional unless your chosen stretch goal requires them.

## Learning objectives

- Understand and apply expression trees.
- Understand and apply term rewriting.
- Understand and apply canonical forms.
- Understand and apply polynomial algebra.
- Understand and apply differentiation.
- Understand and apply assumptions.

For each concept, record a worked example, how it appears in your implementation and one failure or limitation. Study concepts when needed, not as an entry exam.

## Suggested architecture

- Parser
- Expression IR
- Simplifier
- Differentiator
- Polynomial solver
- Pretty printer

These are suggested components, not a mandatory architecture. Explain your choices and interfaces in [DESIGN.md](DESIGN.md). Start with a minimal end-to-end example and expand one component at a time.

## Milestones

| # | Deliverable | Acceptance check |
|---|---|---|
| 1 | Expression representation | Parse and print expressions with correct precedence; test structural round trips. |
| 2 | Simplification | Implement safe algebraic rules with domain assumptions; test equivalence and termination. |
| 3 | Calculus and algebra | Differentiate selected expressions and solve low-degree polynomials; compare with analytical results. |
| 4 | Evaluation | Run a curated problem corpus; compare with SymPy and use numeric spot checks away from singularities. |

The milestones are ordered suggestions, not deadlines. If the final milestone is too large, publish a useful earlier milestone and explain what remains.

## First session

1. Read this brief and one relevant resource below. Identify the smallest example that exhibits the core mechanism.
2. Decide language, environment and scope in DESIGN.md; document a command that runs your first example.
3. Specify one expected successful behavior and one rejected or failing case in VALIDATION.md before coding.
4. Create a small implementation under `src/`, a test under `tests/` and commit your first learning-log entry. Adapt directories to your toolchain as needed.

## Resources

- SymPy documentation — https://docs.sympy.org/
- Modern Computer Algebra — von zur Gathen and Gerhard
- SICP — https://mitpress.mit.edu/sites/default/files/sicp/index.html

Use official specifications and versioned references for behavior; use textbooks to understand the underlying mechanisms. These are starting points, not a required reading list. Respect all third-party licenses.

## Definition of done

- Each claimed milestone has a reproducible test or demonstration and recorded actual results. A partial implementation is welcome but must be labelled as such.
- The final milestone's acceptance check passes within your declared scope; record independent reference evidence, assumptions and limitations.
- Tests include normal, boundary, invalid and failure cases appropriate to the project.
- A fresh clone can build/run the documented example with declared dependencies and commands. No secrets or restricted data are included.
- You can explain the architecture, one core algorithm, relevant invariants, one difficult bug and the evidence behind your claims without relying on AI.
- Publish source, documentation and license notices. Optionally submit a showcase entry to the central repository.

## Stretch goal

Symbolic integration, Gröbner bases or assumption propagation.

## Working files

[Design](DESIGN.md) · [Learning log](LEARNING_LOG.md) · [Validation](VALIDATION.md) · [Community AI guidelines](../../AI_GUIDELINES.md) · [Learning guide](../../LEARNING_GUIDE.md)
