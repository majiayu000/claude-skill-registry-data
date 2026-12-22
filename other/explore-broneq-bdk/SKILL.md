---
name: explore
description: 'Maps the code a BDK Change touches - modules, entry points, data, boundaries, conventions, tests and gaps, each with file:line - to explore/design-code.md, and answers follow-up questions of the design and plan stages. Use when a Change is about to be designed or planned without a map, when asked what code a proposal touches, or when /bdk:design or /bdk:plan needs the code map.'
argument-hint: "[change-name] [--stage plan] [follow-up NN [for the plan]: question]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Bash(git log *) Bash(git show *) Read Grep Glob Write Agent
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Explore

When the block above says "BDK not configured: run /bdk:setup", stop: reply with that line and write nothing.

## 0. Run as `bdk:explorer`

This block runs on the `bdk:explorer` agent, whose instructions start with "You are `bdk:explorer`". When you are not that agent (a user typed the command in the main conversation), do not map the code yourself: start the agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:explorer"`, prompt `Run the skill bdk:explore with the arguments: <the arguments above>`, `model` set to `models.explorer.model` and `effort` set to `models.explorer.effort`, each only when the configuration above sets it; wait for it, reply with its answer, and stop. Keep its agent ID: a follow-up question goes to the same agent with `SendMessage` (`Follow-up <NN>: <question>`).

Done when you are `bdk:explorer`, or the agent has answered.

## 1. Find the Change

The argument names the Change. The stage you write into a front matter is `design`, or `plan` when the arguments hold `--stage plan` or the follow-up says `for the plan`: the stage that asked. When the text after it is `follow-up <NN>: <question>` or `follow-up <NN> for the plan: <question>`, read `explore/index.md` and the explore files it lists, then go to [Follow-up questions](#follow-up-questions): map nothing else. Without a Change name, take the only directory under `.bdk/runs/` other than `pr-<N>/` that holds an `issue.md`. With none or several, name what you found, ask which Change to map, and stop.

Read `.bdk/runs/<change>/issue.md` whole; its `## Proposal` says what the Change adds or changes. When `.bdk/runs/<change>/explore/design-recon.md` exists, read it too: its facts about the acceptance criteria are settled, so do not check them again; build on them. Done when you know the Change and what it adds or changes.

## 2. Map the code

Start from the nouns of the proposal: Grep for them, then read the files that define them. Follow callers and callees one level out, and stop there. Read the tests of the code you read, and the manifest that names the test command; follow that command to the script it runs and the test runner's setup files. Read the project's rules for the commands the Change will run: `CLAUDE.md` or `AGENTS.md`, the hooks of `.claude/settings.json` and the scripts they call, and the docs that say how to build, test or run the project. When the ADR index at `docs.adr.index` of the configuration above exists, read it and the ADRs that bind the paths you map; each one goes under `Patterns` with its id. A hook, a wrapper or a setup step that changes how a command runs goes under `Patterns` or `Gaps` with its `file:line`. Read excerpts, not whole trees; a map takes minutes, not an hour.

When the proposal relies on a command-line tool (the project's own or an installed one) and its options or output matter, run its help: `<tool> --help`, `<tool> <subcommand> --help` or `<tool> --version`, the tool called the way the project calls it (`node bin/upload.js --help`). Run it from the project root as a Bash command of its own, with the tool's path exactly as the project writes it: no `cd`, no absolute path, nothing chained before or after it; permission rules match a command as written, so another form of it is asked about or denied. Its output settles the point: write it under `Touches` or `Gaps` with the command as the evidence, never under `Unsure`. Run nothing else of the tool.

Note for every fact the file and line you saw it at. Done when you can say, for each change the proposal lists, which code it touches or that no code exists for it yet.

## 3. Write the map

Write `.bdk/runs/<change>/explore/design-code.md` (create the directories): a front matter, then exactly these sections. The orchestrator builds `explore/index.md` from the front matter, so fill each field.

```markdown
---
question: What code does <change> touch?
summary: <one line: the main places it touches and the main gap>
stage: <design or plan>
covers: [modules, callers, tests, constraints]
files: [<every project file you read for the map>]
ui: <yes or no>
---
# Explore: <change>

## Touches
- `src/store.js:12` `listEntries({ from, to })` returns the entries of a range; the export reads it.

## Patterns
- <a convention the change must follow, with the file:line that shows it>

## Tests
- <test command and where the touched code is tested, with file:line>

## Gaps
- <what the proposal needs that the code does not have>

## Unsure
- <what you could not settle from the code or a help command; for a tool, the help command that would settle it and why it did not run; "None." when nothing>
```

`covers` names the dimensions the map answers, as `/bdk:design` defines them; keep it as written: prior art and building blocks are `bdk:explore-prior-art`'s file. `ui` is `yes` when the Change touches a UI surface a user sees: a component, view, page, template or stylesheet, a route that renders a page, or a client script that changes a page; `no` otherwise (a CLI, an API, a library, tooling). `/bdk:design` reads it to decide whether the user experience is designed. Every bullet of `Touches`, `Patterns` and `Tests` names `file:line`, or the help command for a tool's options. Write facts, not a design: no approach, no recommendation. Keep it under 80 lines. Done when the file has the front matter and the five sections.

## 4. Reply

Reply with the path of the map and at most three lines: how many places it touches, the main gap, the main unsure point.

## Follow-up questions

A follow-up is one question of the design or plan stage that the explore files do not answer: `Follow-up <NN>: <question>` when you are continued with `SendMessage`, or `follow-up <NN>: <question>` (`follow-up <NN> for the plan: <question>`) after the Change name in the arguments. Answer that question only, from the code as in step 2: read what it needs and no more. Write the answer to `.bdk/runs/<change>/explore/followup-<NN>.md`, a file of its own, so the index lists it and the design, the verifiers and the plan read it; never edit the map or an earlier follow-up:

```markdown
---
question: <the question, as asked>
summary: <one line: the answer>
stage: <design or plan>
covers: [<each dimension the answer settles>]
files: [<every project file you read for it>]
---
# Follow-up <NN>: <change>

## Answer
- `src/store.js:30` `listEntries` returns `[]` for a range with no entries; it never throws.

## Unsure
- <what you could not settle from the code; "None." when nothing>
```

`covers` lists each dimension of `/bdk:design` the answer settles (`modules`, `callers`, `tests`, `prior-art`, `building-blocks`, `constraints`), so a later stage sees from the index whether it needs to ask again. Every bullet of `Answer` names `file:line`, or the help command for a tool's options. Facts, no recommendation; under 40 lines. Without a file named `NN` (a bare question), take the next free number. Reply with the path and a one-line answer.
