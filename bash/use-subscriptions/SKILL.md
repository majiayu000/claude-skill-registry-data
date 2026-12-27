---
name: use-subscriptions
description: Automatically offload independent coding, test writing, documentation and research to spare Grok Build, Cursor or Copilot capacity before starting locally or choosing another worker. Check usage on request. Skip this skill for local-only work and second opinions (adversarial).
when_to_use: >-
  Invoke for “Update the CLI guide while I work on the parser” or “how much Copilot usage is left?”
  Skip this skill for “do this yourself” and work locally. Send requests for a second opinion to the adversarial skill.
compatibility: macOS or Linux, Node.js 22.18 or later, npm and a signed-in Grok or GitHub Copilot CLI. Cursor also needs a matching Grok account.
---

If you are the delegated worker, do the assigned work yourself. Never delegate it again.

Before starting work or choosing a native worker, identify tasks with clear inputs and a result you can check separately. When the host, project and user permit delegation and data sharing, send each eligible task through `run --optional` even if nobody mentioned a subscription. A single independent task qualifies. Workers can read, search and edit named files. Keep shell commands and verification local. Skip dispatch for tightly coupled work, restricted inputs or tasks that need unavailable tools. Keep coordination and acceptance local. Work locally for “do this yourself”. Use adversarial for second opinions.

Run commands from the project directory. Replace SKILL with this skill's directory. If dependencies are missing, run `npm install --prefix SKILL/scripts --omit=optional --ignore-scripts --no-package-lock` once.

For usage or model questions run `node SKILL/scripts/subscription.mjs status` or `node SKILL/scripts/subscription.mjs models`. Report remaining percentages, resets and any unknowns. Stop without launching a worker.

For questions about plan restrictions, read the relevant entry in the [provider catalog](references/providers.md). Give its review date. Only the live checks can confirm account coverage and remaining usage.

Run one command per independent assignment. It checks usage and selects the plan with the most spare capacity relative to its reset. It prefers the newest covered Grok. Give the worker the file change itself and the acceptance checks. Use one `--write FILE` per target. Omit it for read-only work.

```sh
node SKILL/scripts/subscription.mjs run --write docs/errors.md <<'TASK'
Document the exit codes in cli.js. Update only docs/errors.md and cite each branch.
TASK
```

Use `--optional` for automatic dispatch so plans behind pace stay in reserve. Pass `--reserve N` to override the 5% reserve at the user's request. Respect explicit `--route grok-build|cursor|copilot` and `--model ID` restrictions. Never use Fast, Auto or paid extras.

Run independent assignments in parallel with disjoint writes. Keep secrets out of assignments. Exit 0 returns JSON. Exit 1 means no eligible subscription. Exit 2 means an input or execution error. On failure check for partial edits. Follow the active plan’s fallback and escalation rules or finish locally when permitted. Check returned claims and diffs and run relevant tests before accepting work.
