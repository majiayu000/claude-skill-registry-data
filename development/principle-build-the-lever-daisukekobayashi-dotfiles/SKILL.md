---
name: principle-build-the-lever
description: "Apply when a small rerunnable tool (script, codemod, generator, or check) would make an edit, migration, analysis, or its verification repeatable. Build the smallest tool that does or proves the work instead of doing it by hand. Whether the tool stays in the repository follows the task's existing scope and approval rules."
license: MIT
disable-model-invocation: true
---

# Build the Lever

When the work isn't trivial, build the tool that does it (a codemod, script, generator, or rerunnable check) instead of doing it by hand. The bar is triviality, not repetition. Skip the tool only for a couple of obvious edits.

- Do the first unit by hand, then build the tool and prove it by rerunning it on that unit. Make it safe to rerun.
- A deterministic tool beats fan-out. When you do fan out, write the recipe, the verification contract, and the fences as one skill the delegates read and cannot edit.
- Applying this produces a file. No script, codemod, generator, or delegate skill in the diff means you didn't apply it. Commit it when the work outlives the session.
- Build the smallest script that does or proves the job, never a framework.

## Source

Adapted from Lauren Tan's [pstack Build the Lever](https://github.com/cursor/plugins/blob/0b46ec399d55f2829e88822998f53b84944837d3/pstack/skills/principle-build-the-lever/SKILL.md).
Local changes: the description narrows upstream's "any non-trivial work" to
work that a small rerunnable tool makes repeatable; the body keeps the
upstream text. Where this leaf conflicts with the approval, safety, or scope
rules that apply to the task, those rules win; for example, a tool kept outside
the repository, such as in a scratch directory, counts as applying this
principle when it is not in the diff, and "Commit it when the work outlives the
session" does not authorize a commit, which follows the approval rules. The
fences that delegates "read and cannot edit" describe how to write the
delegate skill, not a read-only limit or permission rule; building, rerunning,
or delegating a tool follows the existing rules for code execution and
permissions. See [LICENSE](LICENSE).
