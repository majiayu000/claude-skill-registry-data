---
name: grilling
description: Interview the user in rounds to settle open decisions in a plan, design, or idea. Use when resolving design trade-offs, stress-testing a plan, or asked to grill an idea.
---

## Workflow

1. **Await prerequisites and gather facts.** Complete pending tasks, file reads, tool calls, and background investigations before drafting questions so no question asks for a discoverable fact or relies on a guess. Rely on caller-supplied or background investigation reports when present; otherwise verify small codebase facts directly (checking call sites, not just manifests).
2. **Compute the round frontier.** Model the problem as a design tree and pick up to **5 unsettled decisions** whose prerequisites are answered, deferring overflow to the next round. Settle user-facing scope (who uses it, core actions, inputs, outputs) before internals; follow any newly introduced surface until its behavior and edge cases are settled.
3. **Publish the round and wait.** Write `grilling_round_<N>_<topic>.md` using [`references/round-format.md`](references/round-format.md) and wait for the user's reply (answering follow-up questions concisely in chat).
4. **Iterate until settled, then confirm.** Update the design tree from each reply and repeat steps 1 to 3 until the frontier is empty. Write the settled decisions to `grilling_summary_<topic>.md` and wait for explicit user confirmation before implementing.

## Notes

- Format all session artifacts following [human-report](../human-report/SKILL.md).
- Keep tracked repository files unmodified.
- **Nested invocation:** Skip `grilling_summary_<topic>.md` and its confirmation pause in step 4 when the calling workflow writes its own decision or plan artifact (which owns the confirmation pause).
