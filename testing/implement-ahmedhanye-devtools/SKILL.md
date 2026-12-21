---
name: implement
description: Implement a task in workers with blocker decision rounds and diff-scoped QA.
disable-model-invocation: true
---

## Workflow

1. **Dispatch the implementation worker.** Dispatch one worker with this prompt and read its returned handoff path for exit status and details:

   ```text
   Read .agents/skills/implement/references/playbook.md and implement <user request>.
   Context paths (optional, scoped to active PR/layer): <spec, ticket, investigation, grilling_summary_<topic>.md, or prior handoff paths>.
   ```

2. **Handle `blocked` exits until completion.** When the worker exits `blocked`, read and run [`decide`](../decide/SKILL.md) with the worker handoff path and any prior `grilling_summary_<topic>.md` artifacts. Once settled, halt if agreed; otherwise resume implementation (continuing the paused worker when supported, or dispatching a fresh worker with `grilling_summary_<topic>.md` when written and prior handoff paths) and repeat until exit status is `completed`.
3. **Run smart diff-scoped QA.** Run [`quality-assurance`](../quality-assurance/SKILL.md) in diff-scoped mode across the changed files, passing through any explicit lens override from the user prompt.
4. **Resolve proven QA issues.** When QA reports `Proven issues`:
   - If any proven issue has multiple viable fixes or architectural trade-offs, read and run `decide` once across all ambiguous QA findings, passing the QA report paths, prior handoff, and any earlier `grilling_summary_<topic>.md` artifacts.
   - Dispatch one fresh worker using the step 1 prompt to fix all unambiguous proven issues and settled trade-offs (passing the QA report paths, prior handoff, and settled decisions as context). Do not re-run QA automatically after it exits `completed`; if it returns `blocked`, handle it with step 2.
5. **Write the summary.** Read [`references/summary.md`](references/summary.md) and follow it.

## Notes

- Never edit tracked repository files directly, run code verification in the coordinator, or bypass steps 1 to 5 by dispatching `references/playbook.md` directly, regardless of diff size. Delegate all tracked repository file edits (code, tests, config, and docs), [tdd](../tdd/SKILL.md), and verification to workers while leaving implementation source files unread in coordinator context.
- Leave verified changes uncommitted in both the coordinator and workers.
