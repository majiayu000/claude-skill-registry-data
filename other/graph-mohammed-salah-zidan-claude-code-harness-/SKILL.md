---
name: graph
description: Run one large task as a small graph of subagents, each with a written contract, a gate and a token budget. Started by the user with /graph.
disable-model-invocation: true
---

# Graph run

Task: $ARGUMENTS

A graph run splits one large task into nodes. A node is one subagent with one job, a written contract and a budget. You are the lead: you write the contracts, check each result at a gate, and keep the state in files. The aim is quality per token. Nodes work in small contexts, and nothing is accepted on a node's word alone.

## 1. Check that a graph is the right tool

One change with one check is one session's work, and a loop with a test to pass beats a graph. Use a graph when at least one of these holds:

- Two or more parts can be built separately.
- A part needs a check by someone who did not write it.
- The work needs long, noisy runs (device tests, wide searches) that would fill your context.

If none holds, say so and work inline.

## 2. Write the run file first

Create the run folder: the folder the project's CLAUDE.md names for graph runs, or `.claude/graph/<short-name>/` when it names none (keep it out of git). Write `GRAPH.md` there:

- The source of truth. For everything a person sees, reads or taps it is the design. The spec adds only what a design cannot show: money rules, data, permissions and limits. Where they disagree about a screen, the spec is corrected.
- The limits of this host and project: builds at a time, lanes, devices. Heavy jobs go through `~/.claude/bin/heavy`, devices come from `~/.claude/bin/device list`, where they exist.
- The node table: id · job · agent · needs · output file · status.
- What you read as approved, and what stays the owner's decision.
- For anything a person sees: the groups of screens in the order a person meets them, by design code. Read the design gate first (the `kit:design-gate` skill, `~/.claude/kit/skills/design-gate/SKILL.md`); its six gates are part of this run. A plan ordered by layers (data, then logic, then screens) is wrong for an app.

Keep `GRAPH.md` current. It is what lets you compact or clear the conversation and continue.

**One second look, before a big module** (several screens, or one change across repositories). When the plan is written and before the first builder starts, one fresh `kit:reviewer` with `model: fable` reads only `GRAPH.md` and the list of designs, and answers in ten lines: what is missing, what is in the wrong order, what will be built twice. Correct the plan, and write under "Second look" in `GRAPH.md` what it found and what you changed, so that after three modules the owner can see whether it earns its place. The built-in advisor is never consulted, by the lead or by a node.

## 3. Nodes

| Agent | Job | Default model | Never |
|---|---|---|---|
| `kit:scout` | Reads, writes one fact file | Sonnet | Edits anything |
| `kit:builder` | Builds one part with its tests (run by the lead at the end), inside a closed file list | Opus | Commits, or leaves its list |
| `kit:reviewer` | Checks a part against its contract | Opus | Edits, or sees your conclusions |
| `kit:tester` | Runs a case list on a device | Opus | Fixes code |

Pass `model` on the call only when a node needs more or less than its default: Opus for a hard design read, Haiku for a file listing.

- **Size.** A node is a piece one agent finishes well inside its turn limit. Split a larger part into nodes that run one after another. Each starts fresh from files, not from the previous node's chat.
- **Width.** As many nodes at once as there are parts ready to build. The owner's limit, when one is set, comes first: `~/.claude/bin/agents` shows it, `agents 3` sets it when the owner names a number, and a guard holds it. Builders never share a file, so in one repository each has its own lane or its own closed list. Heavy jobs still wait in the shared queue. Count what waits for a check: when that pile is bigger than one group, half of the builders repair differences instead of building new screens, until it is gone.
- **Questions.** A node cannot ask the owner. It writes the question down and stops; you ask.
- A node is a subagent. Start a separate full session only when the owner wants to watch or steer that node directly.

## 4. The contract

Every node gets all eight lines, and a node with a screen gets line 9. A builder's first message also names, each on its own line, `Scratch: <run folder>/scratch/<name>` and `Queue: <run folder>/queue/<name>`:

1. Goal, in one sentence.
2. Read first: paths and line ranges.
3. Files it may create or change, as a closed list. For a scout: its output file only.
4. Shared values, each with its one definition: names, keys, numbers, tokens.
5. Tests to write with the code (builders). Nobody runs them before the end.
6. Exit commands, and the counts to report.
7. Stop rules: on a blocker, a file outside the list or a product question, stop and write it down.
8. Report file path, with the headings: Changed · Tests (command, counts) · Not done · Questions · Risks.
9. The design codes it covers, their value sheets, their taps from the map and their motions, and the line "follow the design gate". A screen without a code has no contract: design it first.

Point at files instead of pasting their content. Never put your own conclusions in a reviewer's brief.

## 5. Budgets

- A node's reply is 15 lines at most: status, report path, counts, questions. The rest goes in its report file.
- Read a node's report and its diff. Do not ask it to repeat them in chat.
- Long command output goes to a file; read the failing part.
- You do not drive devices, and you do not build a part a node could build. You write contracts, run gates, fix the small things a gate finds, and talk to the owner.
- At a part boundary, bring `GRAPH.md` up to date, then compact with it as the focus, or clear and read it again. One part's history does not ride into the next. When the session's first lines say that the conversation is long, write the handoff (`kit:handoff`) into the run folder, `handoff/`, and change to a fresh session at the end of the group.
- **Builders build, the lead checks.** A builder compiles a group, sends one line and takes its next brief; it takes no pictures, compares nothing and runs no suites. While it builds, you check what came in, send one list of exact fixes per group or repair small things yourself, and prepare the next words, values and briefs.
- **Two briefs ahead.** Keep two briefs in each builder's queue folder, `01-….md`, `02-….md`. When the builder finishes, a hook moves the first one to `taken/` and hands it over, so nobody waits for you. A list of fixes goes in as `00-fixes.md` and comes first. A file called `STOP` ends the handing over; an empty queue lets the builder stop.
- **Every step that compiles is committed** on the feature branch by the project's step script, and you push after each group. Never on the main or the development branch.
- **Cleaning.** The same hook tidies a builder's scratch folder: it stops what the builder started, deletes its build output and shortens its logs. After each group run `~/.claude/bin/clean list`, then `clean now`, which deletes only the kinds the owner approved.

## 6. The gate

The gate is light, so the run keeps the graph's gains without paying for a full check per part. Run it before the next node starts:

- The closed file list: `git diff --stat`, nothing outside the node's list. Read in full only the shared values (names, keys, stored fields, copy keys, numbers) against the contract.
- The node's compile result. Re-run the exit commands yourself when the report's counts are the only proof.
- The full reading comes once, at the end of the whole build (section 8): one `kit:reviewer` pass over the parts that touch sync, money, data loss, concurrency or security, against their contracts, and the one `/code-review`. Never a reviewer node per part.
- **Screens pass the design gate per group, not once at the end.** When a group of screens is built, one `kit:tester` per platform that did not build it checks the running app against the design: look, words, every tap, transitions, dark, Arabic, small phone, largest text. Differences go back to the builder until none is left, the owner sees the pairs, and only then does the next group start. The builder's own pictures are never the result. No `kit:tester` before the build: facts for the plan come from scouts reading code.
- Failed gate: send the findings back to the same node as its new contract. SendMessage keeps its context. Second failure: change the approach. Third: you take the node.
- Update the node's status in `GRAPH.md`.

## 7. Many items of the same shape

Twenty files to migrate or twenty-four languages to check is a fan-out, not a set of hand-run nodes. Tell the owner a workflow fits, give the agent count, and run it only when they say so.

## 8. Finish

When every node has passed its gate, in this order: one `kit:reviewer` pass on the risky parts (section 6) and the project's review once on the whole change; all their fixes in one batch, with one quick review of the batch when it touched more than words, colors or spacing; the latest base branch brought in; the full tests once; one hand test per platform, where only failed cases run again. Progress is the share of screens a checker passed, never the share built. Report what was built, what was not, what was not run and why, the open questions, and the run's cost from `/usage`.
