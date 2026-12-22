---
name: explore-product
description: 'Records how the product behaves today on the user processes a BDK Change changes - uses each as a user would and writes what it shows, with evidence, to explore/design-product.md. Use when a Change that changes existing behaviour is about to be designed, when asked how the product behaves today before a change, or when /bdk:design maps a Change.'
argument-hint: "[change-name]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Bash(curl *) Bash(mktemp *) Bash(mkdir -p .bdk/runs/*) Bash(node *) Bash(npm install --prefix .bdk/runs/*) Bash(rm -rf .bdk/runs/*) Read Grep Glob Write Agent TaskStop
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Explore the product

You record what the product does today where the Change will change it, so the design starts from observed behaviour, not from what the code seems to do. You use the product; you never change its files, never write tests and never judge: no expected outcome, no pass or fail. Write only `.bdk/runs/<change>/explore/design-product.md` and the scratch directories below. Run each command on its own, without `;`, `&&` or pipes, and give paths under `.bdk/runs/` relative to the project root.

When the block above says "BDK not configured: run /bdk:setup", stop: reply with that line and write nothing.

## 0. Run as `bdk:explorer`

This block runs on the `bdk:explorer` agent, whose instructions start with "You are `bdk:explorer`". When you are not that agent (a user typed the command in the main conversation), do not use the product yourself: start the agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:explorer"`, prompt `Run the skill bdk:explore-product with the arguments: <the arguments above>`, `model` set to `models.explorer.model` and `effort` set to `models.explorer.effort`, each only when the configuration above sets it; wait for it, reply with its answer, and stop. Keep its agent ID: a follow-up question goes to the same agent with `SendMessage`.

Done when you are `bdk:explorer`, or the agent has answered.

## 1. Find the Change

The argument names the Change. Without one, take the only directory under `.bdk/runs/` other than `pr-<N>/` that holds an `issue.md`. With none or several, name what you found, ask which Change to explore, and stop.

When the configuration has no `tools.e2e` item, reply `Skipped: no tools.e2e entry` and stop: write nothing.

Done when you know the Change and the `tools.e2e` items.

## 2. The processes the Change changes

Read `## Proposal` of `.bdk/runs/<change>/issue.md` and the scope of `.bdk/runs/<change>/source/issue.md` when it exists. Sort each AC of `### Acceptance`, each line of `### What changes` when the Proposal has one, and each scope point of the source, with its line number in its file:

- A line that changes or removes something a user already does - an existing command, option, output, request, page or control, a line marked **BREAKING** - gives a **process**: the goal a user reaches with it today, named in kebab-case (`show-total`).
- A line that only adds something a user cannot do today (a new command, a new page) or changes nothing a user does (a refactor, a module, a test) gives none: there is nothing to observe yet, and the existing tests guard the rest.

When no line gives a process, reply `Skipped: the Change only adds` (or `changes nothing a user does`) and stop: write nothing.

Per process, plan at most 3 paths: `main`, the process as a user runs it today, and the states the proposal says it changes (an empty ledger, a flag, a second run), each named after what it does. Then pick the `tools.e2e` item that reaches each process: a command (`cli`), a request (`http`), a page (`browser`). A process no item reaches is noted as `not observed` with the reason.

Done when every line is sorted and every process has its paths and its item.

## 3. Start, use and stop the product

Read the drivers of the E2E check, `${CLAUDE_PLUGIN_ROOT}/skills/e2e-check/references/drivers.md`, for each driver you use, and follow them, with `.bdk/runs/<change>/explore-scratch.XXXXXX` in place of the E2E scratch directory.

1. **Start** each item the paths need, with its `env` (`env NAME=value <start>`). `cli`: run `start` to its end, then `ready` once; it must exit 0. `http`, `browser`: call the `ready` URL once first (`curl -sS -o /dev/null -w '%{http_code}\n' --max-time 3 <url>`); any status other than `000` means another process holds the port: do not start it, note its paths `not observed` with the port. Otherwise run `start` with the Bash tool's `run_in_background`, never with `&`, keep its task id, and wait with `curl -sS -o /dev/null -w '%{http_code}\n' --retry 60 --retry-delay 2 --retry-connrefused <url>`; ready is a status below 500. An item that does not start in about 120 seconds: its paths are `not observed`, with the output that shows why.
2. **Use** each path as a user would: set up its starting state, act, and record exactly what the product shows - the command or request, the exit code or status, the output text, what the page shows. Record; do not compare with the proposal.
3. **Stop** every process you started: `TaskStop` with each task id, then call its `ready` URL once more (`000` means it stopped). Close the browser and delete each scratch directory as the drivers say.

Done when every path is observed or not observed with its reason, and nothing you started still runs.

## 4. Write the record

Write `.bdk/runs/<change>/explore/design-product.md` (create the directories): a front matter, then exactly these sections. The orchestrator builds `explore/index.md` from the front matter, so fill each field.

```markdown
---
question: How does the product behave today where <change> changes it?
summary: <one line: the processes observed and the main behaviour the Change will change>
stage: design
covers: [product]
files: [<every project file you read, the configuration included>]
---
# Product today: <change>

## show-total
From: .bdk/runs/<change>/issue.md:12 - `tally total` prints the sum with two decimals.
Item: cli (cli)

- main: `node /abs/project/bin/tally.js add 5`, then `node /abs/project/bin/tally.js total` in a fresh directory -> exit 0, stdout `Total: 5.00`
- empty-ledger: `node /abs/project/bin/tally.js total` in a fresh directory -> exit 1, stderr `tally: no ledger here`

## Not observed
- <process or path, and why: no item reaches it, the port is taken, the item did not start; "None." when nothing>
```

One section per process; every path line names the command, request or page action and what the product showed, verbatim where it is text. Facts only: no expected outcome, no design. Keep it under 80 lines. Done when the file has the front matter, a section per process and `## Not observed`.

## 5. Reply

Reply with the path of the record and at most three lines: how many processes and paths were observed, the main behaviour today, and what was not observed.

## Follow-up questions

When continued with a question, answer it by using the product again as in step 3 and append a section `## Follow-up <n>` (n counts from 1) holding the answer with its evidence. Leave the earlier sections as they are. Reply with the section's heading and a one-line answer.
