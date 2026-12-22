---
name: plan-draft
description: 'Writes the plan of a BDK Change - parts with disjoint files per wave, the scenarios or acceptance criteria each part owns, a reference pattern and tasks as contracts, checked with bdk plan check - with its rules checklist and an overview of TL;DR and risks, and fixes the blocking remarks of a failed plan verification. Use when a Change has its acceptance criteria, and its design when it ran one, and needs an implementation plan, or when plan/verify-N.md failed.'
argument-hint: "[change name]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Read Write Edit Glob Grep Agent
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Plan draft

Write the plan parts of one Change so that one implementer agent per part builds it without coming back, the parts of a wave can be built at the same time, and the parts run in as few waves as possible. You write the parts, `checklist.md`, `plan/overview.md` and, after a fix, `plan/fixed-<N>.md`: never code or the issue.

## 0. Run on the planner

This block runs on the `bdk:planner` agent, whose instructions start with "You are `bdk:planner`". When you are that agent, go to step 1. When you are not (a user typed the command, or another skill invoked this one in the main thread), do not read the issue or write a part yourself: start the agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:planner"`, prompt `Run the skill bdk:plan-draft with the arguments: <the arguments above>`, `model` set to `models.planner.model` and `effort` set to `models.planner.effort`, each only when the configuration above sets it. Wait for it, reply with its reply, and stop.

## 1. Start

- The block above says `BDK not configured: run /bdk:setup` or `BDK configuration invalid`: write nothing, pass that line on, stop.
- The Change is the argument. Without one, take the only directory under `.bdk/runs/` other than `pr-<N>/` holding an `issue.md`; none or several: name them, ask which, stop.
- The Change needs `.bdk/runs/<change>/issue.md` with `## Proposal` and its acceptance criteria (`AC-<n>` under `### Acceptance`). A Change that ran a design also has `## Key decisions` and usually `## Acceptance scenarios`; a Change without a design has neither, and its parts own its AC ids (ADR-0038). Name what is missing and stop. When its `## Acceptance scenarios` says `Split into sub-issues.`, plan nothing: name, for each key of `design/split.json`, `/bdk:plan-draft <change>-<key>` (`design: none`) or `/bdk:design <change>-<key>` (`design: full`) and stop.
- Glob `.bdk/runs/<change>/plan/verify-*.md`. The one with the highest number is the last report, the judge's report of a verification pass. When it exists and its frontmatter does not say `verdict: pass`, go to step 8. Otherwise, when parts exist, you are redrafting: keep what still holds.

Done when you know the Change and whether this is a draft or a fix.

## 2. Read

Read with Read (never `cat` in Bash), from `.bdk/runs/<change>/`: `issue.md` in full (`## Proposal` with its AC ids, rules and `### Binding for the plan`, and `## Acceptance scenarios` and `## Key decisions` when it has them), the explore index `explore/index.md` and every file it lists (the code map, the prior art, the product record, the follow-up answers of the design and of the plan), `plan/explore-check.md` when present, `scope-log.md`, and `source/issue.md` when present. When `design/published.md` or `design/parent.md` names `parent: <parent>` (a sub-issue), also read `## Key decisions` of `.bdk/runs/<parent>/issue.md`: they bind this Change too. List every scenario as `Scenario: <name>`, the text of its `###` heading. When the issue has no `## Acceptance scenarios`, or it holds `None.` (no behaviour to test), list the AC ids of `### Acceptance` under `## Proposal` that are not struck instead, each with its text, and with what `### Acceptance` under `## Key decisions` says meets it when the issue has that section. Each section of `### Binding for the plan` is the issue's own word on how to build it or what to start from (ADR-0040): the parts follow it as it stands, and a binding the code or a rule keeps you from following is a gap (below), never a choice of yours. An AC states what is checked, not always how: write the concrete input and the expected result of its test into the task that verifies it, from the AC's own words and the code, and name a gap (below) when the AC leaves a result a user would care about open. Then read the code the issue and the map name: each module it changes, the functions it calls, the callers of what it changes, the tests beside them, and the test setup (`package.json` scripts or the project's equivalent, the `tools.test` commands above).

Then decide for each scenario whether its behaviour is **present** (AC ids carry no such mark: a part owns an AC because its code makes it true): trace its WHEN through the code as it is now (before any task of the plan) to the output, and compare the output with its THEN. Decide by reading the code, never by running tests (the scenarios mostly have no test yet, so a green suite says nothing). A scenario is present only when the code already gives its whole THEN; a THEN the code gives in part (a usage line without the new option), or that needs something an earlier part of this plan builds, is not present. A Change that changes a command keeps the scenarios of its unchanged behaviour in the issue, so expect some to be present. An existing test that asserts the THEN is evidence; keep a note of the file and line for each present scenario.

Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" rules for --stage plan`, without files (the parts do not exist yet). It prints the plan rules, each under its id, with the `paths` it governs. Follow each rule for the files it governs when you cut the parts and write the tasks.

The living documentation, on demand: run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" adr for --files <path> --files <path> ...` with the paths the issue and the map name, and read the ADRs it prints; read the module map of `docs.architecture` and the glossary at `docs.glossary` of the configuration when `### Living documentation` of the key decisions names a change to them, or a part adds a module or a domain term.

Every path, function, type and command a task will name as existing comes from a file you read, exactly as written there. A task never guesses a signature.

Find the reference pattern of each piece of work, at the size of one part: the existing code a part copies, from the prior art and building blocks of the explore files (a sibling command, a function of the same shape, a test that does the same with another input), read at the lines you will name. A design-pattern rule of the pack (`BDK-DP-<n>`, printed by `bdk rules for` for the part's files) is a pattern too. When no code of the project fits, the part sets a new pattern: know why none fits, from what you searched.

When the issue's rules, scenarios and key decisions leave open a choice that changes what the product does, and the code does not settle it, do not decide it: name it in the reply as a gap of the design, write no part for it, and stop if nothing can be planned without it. A gap is about behaviour this Change adds or changes, where the possible answers give the user results that differ in a way they would care about, such as losing or keeping their data. A case a rule of the Change reaches counts even when no scenario names it: a new option that writes a file reaches the file that already exists, and overwriting it or refusing are two different products, so the user decides, not the plan. Not gaps: ordinary input handling the Change's own error rules settle by analogy (a missing argument or a malformed value gets the nearest defined error; list that as your choice), and behaviour no rule of the Change touches (an input or a command it does not name at all), which stays as the code has it, with nothing planned for it. Choices inside the key decisions' frame (a file name, a private helper, the order of tasks) are yours; list them in the reply. Nor is a wish beyond the acceptance criteria: a scope point, a comment or an idea of `source/issue.md` that no AC, scenario or key decision takes up is outside this Change (ADR-0040: the AC are its scope, and only the user widens them, in `/bdk:design`); plan nothing for it and name it in the reply under `Outside the acceptance criteria`.

Done when every scenario is listed and marked present or not (or, without scenarios, every AC id is listed), every symbol you will name is confirmed in the code, and you know the plan rules.

## 3. Cut the parts

Execute builds the waves in order in the Change checkout; the parts of one wave may be built at the same time there, each by its own implementer, so no two parts of one wave may list the same file (`bdk plan check` reports it as `shared-file`). After each wave it runs the whole wave check (the full suite, the type check). Wave depth decides how often that check runs and how long the run takes.

1. Find the contracts several parts need (a type, a function signature, a file format). When a later part cannot be tested without them, put them first, in a part as small as it can be. A function of one feature that another feature's part calls (a report that reuses another feature's computation) is such a contract: put its module, with its unit tests, in a wave-1 part, and leave the feature's command in its own part.
2. Keep the parts that others depend on to what those others use. Work no other part uses (a command only the user calls, with its tests) goes into a part of a later wave, as long as that wave is no deeper than the longest chain already is.
3. Split the rest by the files it touches and the behaviour it adds, so that parts which use nothing of each other share a wave and touch disjoint files. Work of two parts on one file (a registry of commands, an index, a shared test file) goes into one of them, or into a small part of its own that the others depend on; never into two parts of one wave.
4. Keep a task's tests in the part of the code they test.
5. `depends-on` lists only the parts whose output this part uses. Every extra edge lengthens the run.
6. Assign every scenario to exactly one part: the part whose code makes it true. A present scenario goes to the part that owns the test file or the code it exercises, usually the part that adds the new scenarios of that command. Without scenarios, assign every AC id to exactly one part instead. Write a part that holds only present scenarios only when no other part owns that code or test file.
7. Give each module-map and glossary bullet of `### Living documentation` (under `## Key decisions`, the parent's too for a sub-issue) to the part that makes it true, as a task of its own with the doc in the part's `files`: the part that creates, moves or removes a module edits the module map at `docs.architecture` and runs `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" arch render` to regenerate its diagrams, so `bdk arch check` passes in its wave; the part that introduces a term edits the glossary at `docs.glossary`. The ADRs are written and accepted already: no part for them.
8. Walk the longest `depends-on` chain. For each edge on it, name what the later part uses of the earlier one; when that is only a function or a module (item 1), move it into a wave-1 part and drop the edge.

Aim for the fewest waves the dependencies allow; a chain longer than three waves needs a reason in the reply. Respect the part limits `plan.part.*` in the configuration (default 5 tasks, 10 files, 8192 bytes): a unit of work over a limit becomes two parts that can share a wave. Leave room in every part for the fixes of a verification round: no part above seven eighths of `plan.part.max-bytes` (7168 of the default 8192). When a part would pass that, move work out by items 1 and 2 or split it, before you trim facts the implementer needs.

Done when each part has its files, dependencies and scenarios, and no edge of the longest chain exists only for a function another part could hold.

## 4. Write the parts

Write `.bdk/runs/<change>/plan/parts/NN.md`, `NN` from `01` in the order the parts can be done, in the format below; [a worked part](references/part-example.md) shows a complete one. Read it before writing the first part.

- Frontmatter: `id` quoted (`"01"`), `depends-on` (`[]` when none), `files` as exact repository-relative paths, tests included, no globs or directories.
- `## Goal`: what works after the part, one or two sentences.
- `## Acceptance scenarios`: the part's scenarios, one per line, as listed in step 2: `- Scenario: Count flag`. A present scenario ends with ` (behaviour present)`: `- Scenario: Empty ledger (behaviour present)`. Without scenarios in the issue (no section, or `None.`), list the part's AC ids here instead, one per line with its text as the issue writes it: `- AC-2: tally total prints the sum of the amounts`. The implementer then expects its test to pass at the first run; without the suffix it stops the part as a plan defect. A scenario that is not present never carries it.
- `## Pattern`: the reference pattern of step 2, one item per line, in one of three forms: existing code as `` - `src/export-json.js:8-30` <one sentence: what that code does and what the part takes from it> ``; a rule as `- BDK-DP-3: <one sentence: how the rule shapes the part>`; or `- New: <why no existing code fits>`. A code range is lines of a file the project holds now, which `bdk plan check` checks; name the narrowest range that shows the pattern.
- `## Tasks`: numbered contracts, no code. Each task:

  ```markdown
  1. <what changes, in one line>
     - File: <paths from the part's files>
     - Interface: <signature of the function, command, endpoint or type that changes; none when no interface changes>
     - Verified by: <scenario (or AC id), test file, or both>
  ```

A task that deletes a file starts `Delete <path>` (the path in the part's `files`), so the plan's summary page shows the file as deleted.

The implementer reads only its part and the issue's scenarios and key decisions. Write into each part every fact it needs: the exact signature of what an earlier part provides, the source a file is copied from, a constant, the command that runs its tests. A fact several parts need goes into each of them.

A part or task that exists because of a rule of step 2, or is shaped by one, names the rule's id in its goal or its task line (`(API-DOC-1)`).

Each present scenario gets a `Verified by:` line of its own, in the task that adds its test: the scenario, a test with its exact input and expected result, and the ending `; it passes at its first run, the behaviour is present`, with nothing after it. The task changes no code for it. A task that tests several scenarios holds several `Verified by:` lines: one for the scenarios that are not present, without the ending, then one per present scenario. Never put a present scenario on the line of the others, the ending in the middle of a line, or a test command after it; `bdk plan check` reports each as a `present-scenario` problem.

```markdown
   - Verified by: Scenario: Count flag; test/total.test.js
   - Verified by: Scenario: Empty ledger; `tally total` in an empty directory prints `Total: 0.00`, exit 0; it passes at its first run, the behaviour is present
```

`Verified by:` names tests, scenarios or exact commands. Never a set described by exclusion ("every command except ..."), never a command that spends money, needs credentials or reaches a shared or external system.

Done when every scenario (or, without scenarios, every AC id) is named in one part, every part has its pattern, every task has its three lines, and every present scenario has its own `Verified by:` line with the ending.

## 5. Write the checklist

Write `.bdk/runs/<change>/checklist.md`: what the conformer checks after each part is built, item by item, and the review checks again. One section `## Part NN` per part, in part order, each holding one table:

1. **Rule items.** Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" rules checklist --stage execute --part <NN> --files <path> --files <path> ...` with every path of the part's `files`. It prints the table header and one `rule` row per rule that binds those files; paste them as printed.
2. **Plan items** (kind `plan`), appended to the part's table: one per key decision the part carries out (`Key decision D2 holds: ...`), one per task `Interface` other than `none` (`task 2: exportCsv is exported with the signature the task names`), and one for the code pattern under the part's `## Pattern` (`01.PAT-1`: `follows src/report.ts:10-40: one function per format, the rows from listEntries`).
3. **Own items** (kind `own`): what can go wrong in this part that no rule, scenario or plan item covers, and that a reader of the code can check (`the CSV header is written once also for an empty ledger`). None is fine; never restate a scenario, which its test checks.

Each row is `| <NN>.<id> | <kind> | <check> | open | |`: the id unique in the file (`01.KD-2`, `01.T-2`, `01.OWN-1`), the check one line that a reader answers yes or no from the code, a `|` inside it written `\|`. A part without items keeps its section with the header alone. Every item starts `open`, with an empty evidence cell.

When you redraft or fix parts, rewrite the sections of the parts you changed, and run its item 1 again for a part whose `files` changed.

Done when every part has its section, and its rule rows are those `bdk rules checklist` printed for its files.

## 6. Write the overview

Write `.bdk/runs/<change>/plan/overview.md`, what a reader takes in before the parts:

```markdown
# Plan: <change>

## TL;DR
- <what the Change builds, in one line>
- <the waves: 2 waves, 3 parts; wave 1 builds the CSV formatter and the store range, wave 2 the command>
- <the main pattern it follows, or the new one it sets>

## Risks
- <what may go wrong while building or after: a caller whose behaviour changes, a file a later Change also touches, an AC whose test is hard to write> -> <how the plan meets it: the part and task, or the check that catches it>

## Choices
- <a choice you made inside the key decisions' frame: a file name, a private helper, the order of tasks>

## Outside the acceptance criteria
- <a wish of the source that no AC, scenario or key decision takes up; /bdk:design takes it in when the user wants it>
```

The TL;DR is at most five bullets; a section with nothing to say holds `- None.` Write only what the parts hold: no new decision. Rewrite it when a fix changes what it says.

Done when the file holds both sections.

## 7. Check

Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" plan check .bdk/runs/<change>/plan/parts --issue .bdk/runs/<change>/issue.md`. Exit 1 lists problems under `problems:`: fix each (split an oversized part, quote an id, remove an `isolation` key, break a dependency cycle, give a present scenario its own `Verified by:` line with the ending, give a scenario no part names to the part that makes it true, keep a scenario two parts name in one of them, write a `Scenario:` line exactly as the issue's `###` heading, give an AC id no part names to the part that makes it true, give a file two parts of one wave list to one of them, write a missing or broken `## Pattern` item) and run it again. Exit 3 is an environment problem: pass it on and stop.

Then run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" run checklist <change>`. Exit 1 lists the format problems of `checklist.md` under `problems:` (a row without its five cells, an id without its part prefix, a part without its section): fix each and run it again.

Done when both exit 0 and the `parts:` rows show no part above seven eighths of its byte limit (otherwise step 3, then check again). Keep the `waves:` lines for the reply.

## 8. Fix after a failed verification

Read the last report `plan/verify-<N>.md`, written by the judge. Its `## Must address` holds only the blocking remarks: fix each in the place it names (a part, a task, a row of `checklist.md`, `plan/overview.md`). Apply no `## Should consider` item and nothing of `## Rejected`: the judge rated them non-blocking or wrong, and they stay for the summary. Leave every other place as it is, because the next verification checks only the places you change. Bring the sections of the changed parts in line as step 5 says, and the overview as step 6 says. Then run step 7; a fix may use the room of step 3, so here only the check's own limits apply.

Then write `.bdk/runs/<change>/plan/fixed-<N>.md`, the places you changed for each item, one line each, so the next verifier reads only them:

```markdown
# Fixed: verify-<N>.md

- M1: part 02 task 1; checklist.md row 02.T-1
- M3: part 03 frontmatter (depends-on); part 03 task 2
```

Done when every `Must address` item is fixed, `fixed-<N>.md` names its places, and the check exits 0.

## 9. Reply

Briefly:

- the part files written or changed, each with its goal in a few words;
- the waves from `bdk plan check` (`1: 01`, `2: 02 03`) and the number of waves;
- `checklist.md` with its item count per kind (`12 rule, 5 plan, 2 own`), and `plan/overview.md`;
- the pattern of each part, in a few words (`01: src/export-json.js:8-30`, `03: New`);
- that every scenario (or AC id) is owned by one part, or which are not and why;
- the scenarios marked `(behaviour present)`, each with the code location that satisfies it;
- after a fix: the report IDs fixed (`Fixed: M1, M3`);
- choices you made inside the key decisions' frame;
- under the heading `Outside the acceptance criteria`, each wish of the source that no AC, scenario or key decision takes up, or `None.`;
- under the heading `Gaps of the design`, each gap you did not decide, one per line, or `None.` when there is none. A gap you planned around is still a gap: list it, do not call it non-blocking.
