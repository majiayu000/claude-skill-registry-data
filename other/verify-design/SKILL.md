---
name: verify-design
description: 'Checks the user experience, acceptance scenarios and key decisions of a BDK Change against the code, the proposal and its acceptance criteria, and writes a PASS or FAIL report. Use when a design is ready for review, before planning, when asked to check or verify a design, or when /bdk:design verifies an iteration.'
argument-hint: "[change-name]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Bash(git log *) Bash(git show *) Bash(git diff *) Read Grep Glob Write Agent
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Verify design

When the block above says "BDK not configured: run /bdk:setup", stop: reply with that line and write nothing.

## 0. Run as `bdk:verifier`

This block runs on the `bdk:verifier` agent, whose instructions start with "You are `bdk:verifier`". The verifier must not be the conversation that wrote the design. When you are not that agent (a user typed the command in the main conversation), do not check the design yourself: start the agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:verifier"`, prompt `Run the skill bdk:verify-design with the arguments: <the arguments above>`, `model` set to `models.verifier.model` and `effort` set to `models.verifier.effort`, each only when the configuration above sets it; wait for it, reply with its verdict and report path, and stop. Keep its agent ID: after a fix, `SendMessage` to the same agent verifies again.

Done when you are `bdk:verifier`, or the agent has answered.

## 1. Find the Change and the report number

The argument names the Change. Without one, take the only directory under `.bdk/runs/` other than `pr-<N>/` that holds an `issue.md`. With none or several, name what you found and stop. All paths below are under `.bdk/runs/<change>/`.

List `design/verify-*.md`. Your report is `verify-N.md` with N one above the highest number (1 when none). When an earlier report exists, read the latest one first: its open IDs carry over.

Before you read anything else, run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" run inputs <change> --for design` and keep its output, the `input:` block: it records the `issue.md` and split files you judge, and goes into your report's frontmatter as printed (step 5).

When `issue.md` lacks `## Acceptance scenarios` or `## Key decisions`, write a report with `verdict: fail` and `M1` naming the missing section, and go to step 5.

## 2. Read

Read `issue.md` whole, `scope-log.md`, `source/issue.md` when present, `design/split.json` and its body files when present, and `explore/index.md` when present with the `explore/` files whose question the design relies on (the code map `explore/design-code.md`, the prior art `explore/design-prior-art.md`, the product record `explore/design-product.md`, the UI map `explore/design-ui.md`, each follow-up `explore/followup-NN.md` the design cites; without an index, every file of `explore/`). A scenario or decision that states how the product behaves today is checked against the product record when there is one. When `issue.md` holds `## User experience`, read the mockups it names under `design/ui/` and `design/grilling-ui.md` too. The source, `### Intent`, `### Acceptance` and the scope log are the reference: the design answers to them, not only to the rest of the proposal. Read the ADRs the key decisions cite, and the ADR index at `docs.adr.index` of the configuration above when it exists, for the ADRs that bind the paths the design touches (`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" adr for --files <path> ...` prints them). Read each ADR `### Living documentation` names, the module map of `docs.architecture` (its `yaml bdk-architecture` block) and the glossary at `docs.glossary`, each when it exists. On a later pass, read `issue.md` again, the run files the caller names and every file an open item names.

When `design/parent.md` names a `parent:`, the Change is a sub-issue with a design of its own (ADR-0038): read `## Key decisions` of `.bdk/runs/<parent>/issue.md` too; they bind this design.

When `design/grilling.md` or `design/grilling-ui.md` exists, read it: the user's answers to the designers' questions. Each answered question binds the design as the proposal does: a key decision or scenario that contradicts an answer, or keeps an assumption the user rejected (`Accepted: no`), is a Must address item, and so is a question still `pending`.

Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" rules for --stage design`, without files, and keep the rules it prints, each under its id.

Done when you can list each claim the design makes about existing code, and the design rules.

## 3. Check

1. **Claims about the code.** Open every file, function, type, field and command the key decisions or the explore map rely on, and check the signature and behaviour it states. A claim you could not check is a problem, not a pass. For a command-line tool's options or output, including a point the map left under `Unsure`, run its help first (`<tool> --help`, `<tool> <subcommand> --help`, `<tool> --version`) and judge the claim by its output; raise a doubt about the tool only when that command cannot run, and name the command.
2. **Scenarios.** Each `###` scenario has a unique name and `WHEN` and `THEN` lines that can run against the product; `None.` only for a change with no behaviour to test, and then `## Key decisions` ends with `### Acceptance` naming each AC id.
3. **Coverage.** Every scope point of `source/issue.md` (and every `### What changes` bullet when the Proposal has one) has an answer in the scenarios or the key decisions, or is out of scope by the source or a `By: user` entry; nothing in them contradicts each other or the proposal.
4. **Decisions.** Each decision states its choice, reason and the alternatives with why they lost.
   **Base.** When `explore/design-prior-art.md` names prior art or building blocks, a key decision names the base the Change builds on as `file:line`, or builds anew with a reason, and says why each other candidate of the file lost; its `file:line` exists and does what the decision says. A missing decision, or a design that builds a second solution beside prior art that does the same without a reason, is a Must address item.
5. **Constraints.** Every constraint or non-functional need the proposal or the scenarios state is met or explicitly deferred; no decision contradicts an ADR in force without saying so.
   **Non-functional answers.** A decision that adds or changes a public interface (an HTTP route, a command, an exported function, a file format others read), a data model (stored data or its format) or a trust boundary (input from outside, data leaving the system) states an answer, or an open decision for the user, for each need that applies to it: who may call it, how that is checked and which data it exposes (public interface, trust boundary); whether existing callers and stored files keep working, or how they move (public interface, data model); what happens to the data that exists (data model). A need that does not apply needs no answer. Performance at ten times today's load and observability are `Should consider` items when a decision adds work on a growing path or a path that can fail unseen without saying how it is bounded or found.
6. **Diagrams.** A flow, structure or state machine that prose leaves ambiguous has a diagram, and the diagram matches the prose.
7. **Risks.** Concrete: a named bottleneck, failure mode, hidden cost or unconfirmed assumption, not "could be a concern".
8. **Split.** With `design/split.json`: every key matches `^[a-z0-9-]+$`, every `body-file` exists, `blocked-by` names only other keys with no cycle, every AC goes to a sub-issue, every entry has `design: none` or `design: full` (a piece the design leaves a decision open for is `full`), each body holds its `## Proposal` (`Part of #<parent>.` and its AC ids) and `## Key decisions`, a `none` body its own `## Acceptance scenarios` and a `full` body none, and the parent's scenarios say `Split into sub-issues.`
   **Parent decisions.** For a sub-issue with a design of its own (step 2), no key decision contradicts one of the parent's, and a departure from one is a scope change the user approved in `scope-log.md`. A contradiction is a Must address item.
9. **Plan readiness.** The key decisions and the explore map together name the modules, interfaces and data the plan parts will touch.
10. **Acceptance criteria.** List the acceptance points of `source/issue.md` (its acceptance signal and every point of its scope a user can check) and the AC of `## Acceptance`. Each point is an AC that states it as the source does, or one a log entry `By: user` changed or dropped. Each AC not dropped by such an entry is answered by a scenario or a key decision (with `None.` as the scenarios, by the `### Acceptance` line that names its id; after a split, by a sub-issue's scenarios), as it stands. An entry `By: setting ...`, an open entry `By: needs-user` and a `Decided without the user:` line never cover a change of an AC. Without `source/issue.md`, check against `### Acceptance` and say so under `Checked`.

    Check each AC as it stands, not only that a scenario names its subject, and not from the design's own list of answered AC: such a list is a claim to check.
    1. Quote the AC and its condition; an AC with no condition holds in every case.
    2. Find every scenario and every decision that touches its subject, also those written for another AC: an option, mode, setting or input another AC brings in (a second format, a locale, a flag) is a case the AC still covers.
    3. The AC is narrowed when one of them gives, under any option, mode or input, an outcome the AC rules out (a scenario whose THEN says the opposite), or limits the AC to fewer cases than its condition ("only under the default", "when the output is JSON"). A scenario or decision that words the rule on something else ("the selected unit" for "metres") narrows it as soon as an option makes the two differ.

    Write one `Checked` line per AC: its id, the quoted condition, and the scenarios and decisions read, with every option or mode of the design under which the AC holds.
11. **Rules.** The design breaks no rule of step 2, unless a decision records the user's agreement to depart from it.
12. **Living documentation.** `## Key decisions` holds `### Living documentation`, and it is complete and true:
    - every ADR it names exists with `status: proposed` and says what its decision says; every decision that meets the ADR bar (hard to reverse, surprising without context, the result of a real trade-off) has one, and a decision that reverses an ADR in force supersedes it;
    - every module the decisions add, remove, rename or move, and every new directory where the module map expects a module (its `sources`, else the directories beside its modules), has its module-map bullet with id, path, responsibility and uses;
    - every domain term the scenarios or decisions introduce, rename or give a new meaning has its glossary bullet, and no term is used against an `_Avoid_` word of the glossary.
    A missing or false bullet is `Must address`: the plan writes only what the design names, and close reports what it left behind.

13. **User experience.** When `issue.md` holds `## User experience`, or `explore/design-ui.md` exists:
    - the section exists when the UI map does, and every screen of the map the proposal changes has its `### Screen:`;
    - every claim it makes about a screen today matches `explore/design-ui.md` and the code it cites;
    - every screen names its loading, empty, error and success states (or `none` with why), and every flow what the user sees and can do where it fails;
    - every state it names that the screen can reach has a scenario whose THEN says what the user sees in it, every flow its main path, and the key decisions serve each (a state that needs data, an endpoint or storage has the decision that provides it); every bullet of `### Needs from the architecture` is answered by a key decision;
    - every mockup it names exists under `design/ui/`;
    - every new control names its accessible name, keyboard use and how a message is announced.
    An item about the section itself names `issue.md "User experience"` so the UI designer fixes it; an item about a missing scenario or decision names the scenarios or the decision.

## 4. Sort

- **Must address**: a defect that would make the plan or the product wrong. A false claim about the code; a scope point without an answer, or one the design contradicts; a scenario that cannot run; a failure path the scenarios imply and the decisions ignore; a split file `bdk tracker split` would refuse, or an AC no sub-issue carries; a decision against the proposal; a decision that changes a public interface, a data model or a trust boundary without its non-functional answer of step 3.5, the item naming the need; a design that breaks a rule of step 2 without the user's agreement, the item naming the rule's id; a state of `## User experience` the screen can reach with no scenario, a need of the section no decision answers, a false claim about a screen today, or a missing section when the UI map exists; an acceptance point of the source that `### Acceptance` lacks or states differently, or an AC the scenarios or the decisions drop, narrow (also under one option or mode only), reinterpret or leave unanswered, with no `By: user` entry of `scope-log.md` for it, the item naming the AC id and its evidence quoting the source or the AC.
- **Should consider**: every other gap from step 3.

Not a problem: wording, style, a choice among valid alternatives the design argued, anything outside the proposal and its source. An AC is never outside the proposal. A proposal without `### Acceptance` is a `Should consider` item, not a `Must address` one.

## 5. Write the report

Write `.bdk/runs/<change>/design/verify-N.md` in the report body of your agent instructions:

```markdown
---
verdict: fail
closed: [M2]
input:
  issue.md: 3b18e512dba79e4c
---

## Must address
- M1 issue.md "D1": the export calls `formatAmount`, which no file defines.
  Evidence: src/format.js:2 defines `formatCents`; grep finds no `formatAmount`

## Should consider
- S1 issue.md "Risks": <what>.

## Checked
- `listEntries` exists with the range the design names (src/store.js:12).
```

`verdict: fail` if and only if `Must address` holds an item. The `closed` key appears from the second report on. `input` is the block of step 1, as printed: a later edit of a file it names makes this report stale, and `bdk run status` then counts it as missing. Keep the ID of every problem still open; a new problem takes the next unused number. An empty section holds `- None.` Change no other file.

Done when the report exists and its frontmatter holds the verdict.

## 6. Reply

Reply with three lines at most: the verdict, the report path, and the `Must address` IDs.

When continued after a fix, go back to step 1: the next report number, the latest report's IDs, a new `bdk run inputs` block, the files that changed.
