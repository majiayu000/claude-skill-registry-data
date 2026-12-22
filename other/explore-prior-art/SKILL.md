---
name: explore-prior-art
description: 'Finds what a BDK Change can build on - features of the repository that already do something similar and the functions, modules and dependencies it can reuse, each with file:line - and writes them to explore/design-prior-art.md. Use when a Change is about to be designed, when asked what already exists for a proposal or what it can reuse, or when /bdk:design maps a Change.'
argument-hint: "[change-name] [--stage plan]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Bash(git log *) Bash(git show *) Read Grep Glob Write Agent
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Explore prior art

When the block above says "BDK not configured: run /bdk:setup", stop: reply with that line and write nothing.

A design that does not know the repository already solves half of its problem builds a second solution beside the first: two exporters, two date parsers, two ways to write a file. You find what the Change can build on before anyone designs it, so the designer chooses a base on purpose and the reviewer sees the choice. You list facts; the designer decides.

## 0. Run as `bdk:explorer`

This block runs on the `bdk:explorer` agent, whose instructions start with "You are `bdk:explorer`". When you are not that agent (a user typed the command in the main conversation), do not search the code yourself: start the agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:explorer"`, prompt `Run the skill bdk:explore-prior-art with the arguments: <the arguments above>`, `model` set to `models.explorer.model` and `effort` set to `models.explorer.effort`, each only when the configuration above sets it; wait for it, reply with its answer, and stop.

Done when you are `bdk:explorer`, or the agent has answered.

## 1. Find the Change

The argument names the Change; `--stage plan` after it means `/bdk:plan` asked, for a Change planned without a design, and you write `stage: plan` into the front matter (`design` otherwise). Without a Change, take the only directory under `.bdk/runs/` other than `pr-<N>/` that holds an `issue.md`. With none or several, name what you found, ask which Change to search for, and stop.

Read `.bdk/runs/<change>/issue.md` whole: its `## Proposal` says what the Change adds or changes, and its `### Binding for the plan`, when present, may already name a base. When `.bdk/runs/<change>/explore/design-recon.md` exists, read it too and build on its facts. Done when you know what the Change adds or changes, in a few verbs and nouns.

## 2. Search for prior art

Prior art is a feature of this repository that already does what the Change does for something else: a JSON export when the Change adds a CSV export, a weekly report beside a monthly one, a command that validates one file type when the Change validates another. Search by what the code does, not only by the proposal's words:

- the verbs and nouns of the proposal and their near words (export: write, dump, download, report, serialize; import: read, load, parse);
- the kind of entry point the Change adds (a command, a route, a page, a job, a hook): list the ones the project has and read how each is wired;
- the history: `git log --oneline -i --grep=<word>` for each main word, and `git show --stat <commit>` of a hit, to find a feature added the same way before;
- the docs and the ADR index at `docs.adr.index` of the configuration above, when it exists: a decision that already fixed how such a feature is built.

With `--stage plan`, also search at the size of one plan part: a sibling function or command a part can copy, and a test of the same shape. For each hit, read the files that define it, its entry point and its test, and note what it shares with the Change (the same input, the same output channel, the same flow) and where it differs. A feature you only matched by name, without reading it, is not prior art. Done when you searched each verb and noun and the entry points of the same kind.

## 3. Search for building blocks

A building block is a piece the Change can call or extend instead of writing it: a function, a module, a helper, a base class, a test helper or fixture, a script, or a dependency the manifest already installs. Look in the prior art you found (what it calls), in the modules the proposal touches, in shared directories (`lib/`, `utils/`, `common/`, `shared/`, `helpers/`, the test support files), and in the dependencies of the package manifest. A dependency counts only when the project already declares it; name the manifest line.

For each one, read its definition: its signature, what it returns, its limits (what it does not handle) and who calls it today. Done when every step of the Change's flow (read the input, transform it, write or show the result, test it) has either a block named or a note that none exists.

## 4. Write the file

Write `.bdk/runs/<change>/explore/design-prior-art.md` (create the directories): a front matter, then exactly these sections. The orchestrator builds `explore/index.md` from the front matter, so fill each field. `covers` names the dimensions this file answers, as `/bdk:design` defines them; keep it as written.

```markdown
---
question: What does the repository already have that <change> can build on?
summary: <one line: the closest prior art, or none, and the main building blocks>
stage: <design or plan>
covers: [prior-art, building-blocks]
files: [<every project file you read for it>]
---
# Prior art: <change>

## Prior art
- `src/export-json.js:8` `exportJson({ from, to }, path)` writes the entries of a date range to a file; shares the range filter and the file output with the Change, differs in the format. Test: `src/export-json.test.js:5`.

## Building blocks
- `src/store.js:12` `listEntries({ from, to })` returns the entries of a range; called by `src/export-json.js:9`.

## Unsure
- <what you could not settle from the code; "None." when nothing>
```

Every bullet of `Prior art` and `Building blocks` names `file:line` (a dependency: the manifest line). With no prior art, write one bullet saying none was found and the words and entry points you searched, so the designer knows the search ran. Write facts, not a design: never which base to choose, never "should". Keep it under 60 lines. Done when the file has the front matter and the three sections.

## 5. Reply

Reply with the path of the file and at most three lines: the closest prior art or that there is none, how many building blocks it lists, the main unsure point.
