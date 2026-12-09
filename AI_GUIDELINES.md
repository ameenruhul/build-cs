# AI-assisted engineering guidelines

AI is a learning accelerator and engineering collaborator, not an authority or substitute for fundamentals. You may use any legal, accessible AI tool or none. Paid subscriptions are not required.

## Good workflow

- Ask for explanations, alternatives, pseudocode, diagrams or small testable changes. Ask it to state assumptions and unsupported cases.
- Give agents a narrow task, relevant files, explicit constraints and acceptance tests. Review diffs before merging. Use version control and reproducible environments.
- Verify unfamiliar API behavior against official specifications or source. Verify mathematical results against independent analytical examples and numerical references.
- Ask AI to critique the design and generate edge cases, but keep independent tests and known expected outputs. A model agreeing with its own output is not independent validation.
- Record significant AI contributions and which changes you reviewed, changed or rejected in your learning log. Share sanitized prompts only when useful and legally permitted.

## Example prompts

```text
I am learning [concept] while implementing [milestone]. Explain the invariant
with a tiny worked example. Ask me to predict the result before providing code.
Use [reference] and distinguish specified facts from assumptions.
```

```text
Implement only [bounded behavior] in [files]. Preserve the stated invariants.
Provide positive, negative and boundary tests. Do not modify existing tests to
make failures disappear. Explain each significant change and known limitations.
```

```text
Review this implementation for correctness and explain three realistic failure
modes. Suggest independent validation against [reference]. Do not invent
benchmark results, citations or claim success without executed evidence.
```

## Safety and integrity

Never give an AI your API keys, SSH keys, university credentials, private code or personal data. Do not commit secrets or generated credentials. Review commands before execution, restrict agent permissions, use disposable environments for destructive work and set cost/time budgets for cloud tasks. Follow institutional academic integrity and software licensing rules. Do not run security experiments against systems without authorization. Do not use student-built software for medical, safety-critical or live industrial decisions.

Generated implementation alone is not evidence of learning. No fabricated benchmarks, logs, citations or claims. If you cannot explain a code path, mark it as a learning gap and study it. Report uncertainty honestly.
