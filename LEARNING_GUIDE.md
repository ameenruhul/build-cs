# Learn CS while building

The objective is not to finish the largest possible software system. It is to develop durable engineering understanding through a real system.

## Repeat this learning cycle

1. Pick one concept needed by the next milestone. Write a question in your learning log before asking AI.
2. Study a specification, textbook, course or reference implementation. Explain the concept in your own words, sketch an example and identify assumptions.
3. Define a small observable behavior and an independent test. Decide what constitutes failure before implementation.
4. Build a minimal version with or without AI. Review the generated changes and connect them to the concept.
5. Debug, compare against known behavior and record the result (including failures). Do not delete inconvenient test cases.
6. Explain the mechanism without relying on the model. Change one requirement or input and predict what will happen.
7. Push the evidence and select the next small step.

## Starting as a first-year student

You do not need to know every listed topic first. Be comfortable with basic control flow, functions, Git commits and reading compiler errors, or learn those during an initial setup milestone. Choose a language you can debug. Begin with the smallest data model and a few tests. Ask for help if setup blocks progress. Expert challenges may take many months; completing one milestone is meaningful.

## Demonstrate understanding

A mentor may ask: Why this representation? What is the invariant? What breaks under this input? How does the complexity scale? Can you reproduce the result on a clean machine? Can you explain a relevant code path and improve it yourself?

Keep tests and learning logs alongside the implementation. Prefer measurable behavior to screenshots alone. Use declared tolerances for numerical comparisons. For compatibility projects list supported features and explicit failures. For distributed systems state the failure and consistency model. For hardware work prefer simulation, disposable environments and safe bench rigs.

## Suggested pacing (not a deadline)

Spend one or two weeks on setup and a tiny vertical slice; choose milestones based on your semester, responsibilities and confidence. A useful session might include reading, implementation, testing and a short log entry. Pause during exams and resume when ready. Progress is not ranked by commits, tokens or lines of code.
