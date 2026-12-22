---
name: plan-explore-check
description: 'Decides from the explore index of a BDK Change whether its exploration is enough to plan, dimension by dimension, and writes the follow-up questions the plan needs answered first to plan/explore-check.md. Use when /bdk:plan is about to draft, or when asked whether a Change is explored enough to plan.'
argument-hint: "[change-name]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Read Grep Glob Write Agent
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Plan explore check

When the block above says "BDK not configured: run /bdk:setup", stop: reply with that line and write nothing.

You decide whether what the Change's exploration found is enough for the plan, and which questions are left. You answer no question yourself and map no code: an explorer does that, ordered by `/bdk:plan` from your file. Exploration is reused within a Change and never shared between Changes.

## 0. Run as `bdk:explorer`

This block runs on the `bdk:explorer` agent, whose instructions start with "You are `bdk:explorer`". When you are not that agent (a user typed the command in the main conversation), do not check the index yourself: start the agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:explorer"`, prompt `Run the skill bdk:plan-explore-check with the arguments: <the arguments above>`, `model` set to `models.explorer.model` and `effort` set to `models.explorer.effort`, each only when the configuration above sets it; wait for it, reply with its answer, and stop.

Done when you are `bdk:explorer`, or the agent has answered.

## 1. Read the index and the Change

The argument names the Change. Without one, take the only directory under `.bdk/runs/` other than `pr-<N>/` that holds an `issue.md`; with none or several, name what you found and stop.

Read `.bdk/runs/<change>/explore/index.md`. Without it, write nothing and reply `No index: explore the Change first.` Then read `.bdk/runs/<change>/issue.md` whole: `## Proposal` with its AC and `### Binding for the plan`, and `## Acceptance scenarios` and `## Key decisions` when it has them. List what the plan will build: each change of `### What changes`, each key decision, each binding, with the module, function or file it names.

Done when you hold the index lines and the list.

## 2. Judge each dimension

The plan needs six dimensions, at the level of a plan part: a part names the files it changes, the signature of each function it calls, the test that proves it and the existing code it copies.

| Dimension | Enough when the exploration names |
|---|---|
| `modules` | the file and function of every item of the list, or that none exists yet, and how data flows between them |
| `callers` | who calls each function or command the Change changes, with `file:line`, or that nothing does |
| `tests` | where the touched code is tested and the exact command that runs those tests |
| `prior-art` | the code of this repository that already does something similar at the size of one part (a sibling command, a test of the same shape), or that the search found none |
| `building-blocks` | the functions, helpers, test fixtures and installed dependencies a part can call instead of writing them |
| `constraints` | the ADRs and rules that bind the touched paths; the planner also runs `bdk rules for` and `bdk adr for` itself |

For each dimension, take the index lines whose `covers` names it. A line is evidence only for its summary; when the summary does not settle the dimension for an item of the list, open that file and look for it there. A dimension is `enough` when the files cover it for every item of the list, `missing` when no file covers it, and `partial` when some items lack it: name those items. Design files cover prior art and building blocks at the level of the architecture; the plan needs them at the level of a part, so a design-level line that names a module but no function or test to copy is `partial`. A dimension the Change does not need (no caller to change, a Change that only adds a file) is `enough`, with that reason.

Do not order what the planner reads anyway: the issue, the rules and the ADRs it prints, or a fact an explore file already holds. Never mark a dimension `missing` only because a file is old: the exploration is of this Change.

Done when every dimension has its verdict and its reason.

## 3. Write the follow-ups

For each dimension that is `missing` or `partial`, write the questions an explorer answers from the code, each one fact the plan cannot do without, naming the module, function or command it is about: `Who calls listEntries, and what does each caller do with an empty list?`, not `What are the callers?`. One question per gap, at most five in all; when there are more gaps, keep the ones that decide how the parts are cut and their files. A question the explore files already answer is no follow-up.

Write `.bdk/runs/<change>/plan/explore-check.md` (create the directories):

```markdown
---
enough: no
---
# Explore check: <change>

| Dimension | Verdict | From | Why |
|---|---|---|---|
| modules | enough | design-code.md | names src/store.js:12 listEntries and the export it feeds |
| callers | missing | - | no file names who calls listEntries, which the Change changes |
| tests | enough | design-code.md | names src/store.test.js and `node --test` |
| prior-art | partial | design-prior-art.md | names the JSON export, no test of the same shape to copy |
| building-blocks | enough | design-prior-art.md | names writeTextFile src/files.js:4 and formatCents |
| constraints | enough | design-code.md | names ADR-0002 for src/; the planner reads the rules |

## Follow-ups
- F1 (callers): Who calls listEntries in src/ and test/, and what does each do with the list it gets?
- F2 (prior-art): Which test of src/ writes a file and reads it back, and how does it pick its directory?
```

`enough` is `yes` when no dimension is `missing` or `partial`; then `## Follow-ups` holds `- None.` `From` names the explore files the verdict rests on, `-` for none.

Done when the file holds the six rows and the follow-ups.

## 4. Reply

Reply with the path, `enough: yes` or `enough: no`, and each follow-up on a line of its own, as written in the file.
