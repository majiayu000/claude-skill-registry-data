---
name: expert-eye
description: Give evidence-backed, read-only advice on technical trade-offs, code, or architecture.
disable-model-invocation: true
---

## Workflow

1. **Gate scope.** Require an explicit topic, problem, files, or subsystem; if missing, stop and ask before proceeding.
2. **Delegate missing evidence.** For any unverified claim or unknown not already covered by reports passed into or produced in this run, read and run [investigate](../investigate/SKILL.md).
3. **Synthesize domain-expert advice.** Read the returned `.scratch/` reports, weigh trade-offs, challenge weak assumptions, discard cosmetic nits, and prioritize high-impact advice.

## Notes

- Keep tracked repository files unmodified.
- Read any of these references whenever needed:
  - **Code refactoring or quality review:** [`references/code-refactoring.md`](references/code-refactoring.md)
  - **Codebase or module architecture review:** [`references/codebase-architecture.md`](references/codebase-architecture.md)
