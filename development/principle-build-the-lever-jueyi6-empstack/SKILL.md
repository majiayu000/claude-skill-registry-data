---
name: principle-build-the-lever
description: Build a tool that does or proves the work when it beats doing it by hand or the result needs a rerunnable proof.
disable-model-invocation: true
---

# Build the Lever

Build the tool that does or proves the work (a codemod, script, generator, or rerunnable check) when it costs less than doing the work by hand, or when someone must be able to recheck the result.

- Do the first unit by hand, then build the tool and prove it by rerunning it on that unit. Make it safe to rerun.
- Build the smallest script that does the job, never a framework.
- A deterministic tool beats fan-out. When you do fan out, write the recipe, the verification contract, and the fences as one skill the subagents read and cannot edit.
- Commit the tool when the work outlives the session or its trail must be auditable later.
