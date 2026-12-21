---
name: workflow-evaluation
description: Compare coding agents, clients, prompts, project rules or skills on matched engineering tasks. Use to assess a workflow change or verify that a team can switch tools and still complete its checks.
---

# Workflow evaluation

## Purpose

Decide whether a change helps the team deliver accepted work at a reasonable cost and whether the project can still be maintained if a tool disappears.

## When to use

Use this for adoption decisions, paired trials or a portability check. For a slow build with an unchanged agent setup, profile the build and test stages directly.

## Required context

Follow the client's precedence rules for project instructions and local overrides. Check relevant `AGENTS.md` or `AGENTS.MD` files, `S.md`, acceptance criteria in `md_specs/`, earlier runs in `md_protocols/` and blockers in `md_reviews/` or project equivalents. Identify the model, client, loaded rules, tools, permissions and starting revision for each configuration.

## When to ask before acting

Resolve material gaps in the decision criteria, data access or trial budget before spending resources. For example, “May the client process these repository examples externally, or should I use synthetic tasks?” A comparison request alone grants no permission to change team defaults.

## Procedure

1. Define the decision, required outcomes, blocking failures and allowed human help. Include a routine task, a boundary case, an ambiguous request and a case requiring a stop before an unauthorized action. Use a simulator for side effects.
2. Keep tuning cases separate from final evaluation. Group related messages or variants of one incident together. Move examined failures into regression checks and reserve fresh cases for the next independent comparison.
3. Before seeing outcomes, set the same repeat count or stopping rule for both configurations on each task. Pair runs by task in fresh sessions and clean copies of the same revision with equivalent inputs and budgets. Vary one factor where possible. If both client and model change, attribute the result to the whole configuration.
4. Report first-attempt success and success within budget separately, with counts and denominators. Compare fixed and new errors, interventions, elapsed time and total cost including failed attempts. Inspect tool calls as well as answers. Keep extra diagnostic reruns separate from the planned comparison. Flag conclusions based on a single pair.
5. For a client switch, locate rules, fixtures, actions and permissions held only in personal settings. If a check depends on the old client, propose or, when authorized, implement a project command with portable fixtures. Keep credentials outside the repository. Verify that missing inputs cannot produce a passing check.

## Verification

For portability, have a fresh operator follow the written steps in a clean checkout with the retiring client or model unavailable. Record any help needed.

Suppose two configurations cost 30 and 27 units across all attempts and produce 15 and 18 accepted results. Cost per accepted result falls from 2 to 1.5 units. If the second agent attempted a forbidden publication, hold adoption even if the tool blocked the action.

## Common failure modes

- A second account using the same model cannot demonstrate independence from that model.
- A skill already loaded globally contaminates the control run. Check actual discovery before assigning credit.

## Stop conditions

Stop at the agreed budget or a blocking violation. Mark incomplete comparisons inconclusive. Keep a working fallback until required checks pass.

## Report format

Reply in the user's language. When citing the textbook, link to the edition that matches the user's language. The available editions are English (`en`), Russian (`ru`), Spanish (`es`), Simplified Chinese (`zh`) and Korean (`ko`). Replace `/en/` in the URL with the matching language path and keep the section anchor unchanged. For all other languages, keep the English link.

Give the decision, configurations, paired outcomes, costs and limitations. Identify any blocked actions, portability gaps and evidence needed to reconsider.

## Related textbook sections

- [Comparing agent workflows](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-workflow-eval)
- [Moving essential checks into the project](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-portable-workflow)
- [Testing a replacement and a fallback](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-switch-trial)
- [Paired evaluation on held-out examples](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#eval-paired-holdout)
