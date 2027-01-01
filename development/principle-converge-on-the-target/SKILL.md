---
name: principle-converge-on-the-target
description: When a change fits only through a special case or compatibility layer, build the target design and move every caller.
disable-model-invocation: true
---

# Converge on the Target

When a requirement fits the current design only through a special case, a flag, or a compatibility layer, build the design you would have built had the requirement been there from day one: the smallest change after which the code reads that way. A bolt-on the next change must work around is deferred cost, not a smaller diff.

- Name the target first: the types, module layout, and call graph you would write today.
- Move every reference to it and delete the old path in the same wave: callers, tests, types, docs, examples, rationale sections.
- Rewrite tests to assert the new contract, and delete tests that only protect the old implementation (**test-behavior-not-implementation**).
- Leave no compatibility layer behind. When external users depend on the old API, keep it through a deprecation period and say so.

**With Sequence Work into Verifiable Units.** Each unit still ends green on its own check. Only the checks you declared up front, such as the old path and its callers, may be red mid-wave, and the full static and runtime verification is green when the wave ends.
