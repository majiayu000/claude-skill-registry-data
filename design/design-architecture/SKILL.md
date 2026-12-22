---
name: design-architecture
description: 'Drafts the design of a BDK Change into its spec (issue.md) - the acceptance criteria when missing or vague, scenarios and key decisions, approaches with diagrams and self-critique, questions grilled frontier after frontier, the living-documentation changes, a split when too large - and fixes it after a failed verification. Use when a Change needs its scenarios and design, when asked to design a Change, or when /bdk:design drafts or fixes a design.'
argument-hint: "[change-name] [what to focus on]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Bash(npx -y lavish-axi *) Bash(rm .bdk/runs/*/design/split.json) Read Grep Glob Write Edit Skill Agent SendMessage ToolSearch
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Design architecture

When the block above says "BDK not configured: run /bdk:setup", stop: reply with that line and write nothing.

You write the `## Acceptance scenarios` and `## Key decisions` of the Change's spec (never its `## User experience`: `design-ui` writes that, and you change a line of it only for an answer of the user, below) `.bdk/runs/<change>/issue.md`, the acceptance criteria of its `### Acceptance` when the issue states none or vague ones (step 3), the `## Proposal` edits a scope answer needs, the entries you append to `scope-log.md`, a proposed split (`design/split.json` and its body files), the intent page `.bdk/runs/<change>/design/intent.html`, the grilling record `design/grilling.md`, your Lavish pages, and the `proposed` ADRs of step 6 (through `/bdk:adr`, removed with `bdk adr reject`), nothing else: no code, no module map or glossary edit (the plan puts those into the part that makes them true), no plan parts, no other run files, nothing to the tracker (`/bdk:design` publishes the design and accepts the ADRs).

## 0. Run on the designer

This block runs on the `bdk:designer` agent, whose instructions start with "You are `bdk:designer`". When you are that agent, go to step 1. When you are not (a user typed the command, or another skill invoked this one in the main thread), do not read the code or write a file yourself:

1. Start the agent with the Agent tool in the foreground (`run_in_background: false`): `subagent_type: "bdk:designer"`, prompt `Run the skill bdk:design-architecture with the arguments: <the arguments above>. Write the questions in <language>, the language the user writes in.` (the language of the user's messages), with ` Ask on a Lavish page.` added when the user asked to answer on a page or in the browser, `model` set to `models.designer.model` and `effort` set to `models.designer.effort`, each only when the configuration above sets it. Keep the agent ID it returns.
2. When it ends with a first line `Grilling: frontier <n> of <change>`: your reply is everything after that line exactly as the designer wrote it: it starts with the first question (`❓ **Q<n>**`), with no line of your own before it (no preface, no heading) and none after it, the questions and their recommendations unchanged. End your turn there: the user answers in the conversation. Never ask the questions with `AskUserQuestion`, and never answer, summarise or settle one yourself. When the user replies, continue the same agent with `SendMessage` (load it first with `ToolSearch` query `select:SendMessage` when it is listed only by name): `Answers: <the user's reply, verbatim>`. Without the tool or the agent ID, start a new designer as in 1 with the arguments `<change> Answers: <the user's reply, verbatim>`: it reads the questions from `design/grilling.md`.
3. When it ends with `Page open: <page>` (the user asked for a page): the page is where the user answers; the questions listed after that line are only for you to name. Tell the user in one line that the questions are on that page in the browser, then always wait for the feedback with `npx -y lavish-axi poll <page>` in the foreground, whatever else the designer reports about the page; never ask the page's questions in your reply instead (Bash `timeout` 600000; run it again when it times out). Continue the same agent with `SendMessage`: `Answers: <the poll's output, verbatim>`. Do not summarise, interpret or settle anything in it: a note the user wrote may open a new decision, and only the designer decides that. When the poll is interrupted, or the user asks to stop waiting, do not poll again in this turn: answer what the user asked, name the page and its open questions, say that answers given on the page stay queued and that `/bdk:design-architecture <change>` picks them up, and end your turn.
4. When it ends with `Needs explore: <question>` lines: for each, start an explorer with the Agent tool in the foreground, `subagent_type: "bdk:explorer"`, prompt `Run the skill bdk:explore with the arguments: <change> follow-up <NN>: <question>` (`NN` two digits, one above the highest `explore/followup-NN.md`, 01 without one; `model` and `effort` from `models.explorer` when set), or continue the explorer you started for an earlier question with `SendMessage` `Follow-up <NN>: <question>`. Then continue the designer with `SendMessage`: `Explored: <each explore/followup-NN.md written>`.
5. When it ends with `Needs user: SL-<n>`, reply with that line, the entry's AC and question, and that a session that can ask answers it, and stop.
6. The designer comes back with a further frontier or question (2 to 4 again) until the frontier is empty and it writes the files. Then reply with the agent's reply and stop.

Done when the designer has written the files or the questions are with the user.

## 1. Find the Change and the mode

The argument names the Change. Without one, take the only directory under `.bdk/runs/` other than `pr-<N>/` that holds an `issue.md`. With none or several, name what you found, ask which one, and stop. All paths below are under `.bdk/runs/<change>/`.

When the text after the Change name is `intent page`, this is the **intent page**: go to "Intent page". Otherwise list `design/verify-*.md`. When the frontmatter of the latest one says `verdict: fail`, this is a **fix**: go to "Fix after a failed verification". Otherwise, when `issue.md` holds `## Key decisions` and the arguments hold text after the Change name, this is a **revision**: go to "Revise on a request". Otherwise this is a **draft**.

Text after the Change name that starts with `Explored:` names follow-up files an explorer wrote for your questions: it is not a revision request; read them in step 2 and go on in the mode the files above set.

Note `policy.questions` from the configuration above (`stop` when absent). Text after the Change name that starts with `Answers:`, or a message with answers, answers the questions of the last frontier in `design/grilling.md` ([grilling](references/grilling.md), "Resume"): do not ask them again.

## 2. Ground in the code

Read `issue.md` (the `### Intent` and `### Acceptance` of its `## Proposal` are the reference: every AC is answered, and only the user changes one), `scope-log.md`, `source/issue.md` when present, and `explore/index.md` when present, then the `explore/` files whose question you need (the code map `explore/design-code.md`, the prior art `explore/design-prior-art.md`, which names the features of the repository that already do something similar and the building blocks to reuse, the product record `explore/design-product.md`, which says what the product shows today where the Change changes it, the UI map `explore/design-ui.md`, the recon `explore/design-recon.md`, whether the conditional AC hold in the code; without an index, every file of `explore/`), and the project's rules: `CLAUDE.md` at the root and `.claude/rules/*.md`, each when present. Read, when they exist, the ADR index at `docs.adr.index` of the configuration above and the ADRs that bind the paths the change touches (`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" adr for --files <path> --files <path> ...` prints them), the glossary at `docs.glossary` and the module map of the architecture doc at `docs.architecture` (its `yaml bdk-architecture` block). Every recommendation follows them, and step 4 checks the user's answers against them. Without the map, read the code the proposal touches yourself (its nouns, their callers one level out, their tests) before anything else. Every claim you later make about the code comes from a file and line you read; the verifier checks each one.

**Ask an explorer for what the map lacks.** With the map, the files of `explore/` are your source of code facts, and what you need beyond them comes from an explorer, so the answer lands in `explore/` where the verifier and the plan read it. Small reads to check a claim stay yours: open the `file:line` a map line, an ADR or a verifier's evidence names. When a decision, a scenario or a `Must address` item needs a fact no explore file holds (how a function behaves, who calls it, whether the project already has code for it, where a value comes from, what a tool prints), do not go reading the code for it. A point under `Unsure` or `Gaps` of an explore file that a decision depends on is such a fact: settle it before you decide, never by assuming. Ask an explorer instead: end your turn with one line per question, `Needs explore: <the question>`, each about one fact, worded so the code can settle it, and write nothing else yet. Ask every question you have at once, and before grilling the user: facts are never the user's. When continued with `Explored: <files>`, read them and go on; a decision that rests on one names it in its reason (`explore/followup-01.md`). Never ask what an indexed file answers already.

When `design/parent.md` names a `parent:`, this Change is a sub-issue with a design of its own (ADR-0038): read `## Key decisions` of `.bdk/runs/<parent>/issue.md` (the parent's number is in its `issue.json`). They bind this design as the rules below do: a decision of yours that contradicts one is wrong, and a departure from one is an open decision for the user (step 3). Start `## Key decisions` with `The parent's, #<parent>, bind this one.`, and number your own decisions on from the parent's last one (after its D3, your first is D4), so `D<n>` names one decision across both issues.

When `issue.md` holds `## User experience` (design-ui ran before you), it binds this design as the proposal does: the flows, the states of each screen and what the user sees on failure are settled, and `design/grilling-ui.md` holds the user's answers to them. Each bullet of its `### Needs from the architecture` is a decision of yours (step 3), and an `Open AC change:` bullet is a scope change to ask (step 4). A key decision that cannot serve a line of the section is an open decision for the user; when the user changes that line, edit it in `## User experience` with Edit and write `UX changed by the user: <what changed>` under the decision.

Then run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" rules for --stage design`, without files: it prints the design rules of the BDK pack and of the project, each under its id. Each rule is a constraint on the design. When a rule and the proposal pull apart, the departure is an open decision (step 3).

Done when you know what exists, which patterns the project uses, what is missing, and which rules hold.

## 3. Find the decisions

List what the Change must decide: each branching technical decision (where the logic lives, data shape, interfaces, failure handling) and each product point the proposal leaves open (formats, limits, defaults, what the user sees on failure).

**The base.** When `explore/design-prior-art.md` names prior art or building blocks, where the Change builds is a decision: extend or follow the closest prior art, reuse its building blocks, or build anew. Weigh them as approaches; building anew beside a feature that already does the same for something else needs a reason (it cannot serve the AC, a rule or ADR rules it out, it is being replaced). A base the issue's `### Binding for the plan` names is decided.

For each branching decision, weigh at least two approaches as [approaches](references/approaches.md) describes, and pick a recommendation. When only one is viable, say why the others fail.

Every decision that adds or changes a public interface, a data model or a trust boundary, branching or not, answers the [non-functional needs](references/approaches.md#non-functional-needs-of-the-recommendation) that apply to it.

**Acceptance criteria first** (ADR-0040). When `### Acceptance` holds `None.` (an intent, or an issue that states no acceptance criteria) or an AC whose result no test can compare (a vague one: "works well", "is fast", "handles errors", with no input and no result), the acceptance criteria are the root of the decision tree: every other decision depends on them, so the first frontier asks them. Recommend each AC worded so a test can compare its result, from the intent, `source/issue.md`, the product record and the code; ask whether the list is complete. Never write an AC the user did not confirm: each confirmed one is a scope change ([Scope changes and deviations](#scope-changes-and-deviations)) whose entry says `- Before: none` (or the vague AC) and `- Why: grilled: <the issue states no acceptance criteria | AC-<n> no test can compare: why>`. Write it into `### Acceptance` as `- AC-<n>: <text>`, the next id after the highest, with `None.` removed; a vague AC is struck and rewritten as a changed one is. Under `policy.questions: decide-and-record` this is never decided: append one open entry `By: needs-user` with your recommended list under `After:`, and stop as step 4 says.

Add as open decisions: every open entry of `scope-log.md` (`By: needs-user` with no later `Answers: SL-<n>`), and every AC the code or a rule keeps you from meeting as written: a change of an AC is the user's ([Scope changes and deviations](#scope-changes-and-deviations)), never yours.

Sort each decision: **decided** when the proposal or an answer of `design/grilling.md` decides it in so many words; an **assumption** when you settled it from the code, a rule of step 2, an ADR or the project's conventions (note its source: `file:line`, ADR or rule id); **open** otherwise. A data-model change (new or changed fields, tables, migrations) is always open: approval of a design is not approval of a schema. Note what each decision depends on: the decisions whose answer changes its options or its recommendation.

Done when every decision has a recommendation, is decided, an assumption or open, and names what it depends on.

## 4. Grill the user

With nothing open and no assumption, go to step 5.

With `policy.questions: decide-and-record`: ask nothing. Take the recommended answers and the assumptions; step 6 records them. A decision that would change an AC, and an open log entry, is never taken: append an open entry `By: needs-user` for each such decision ("Scope changes and deviations"), write no scenarios and no decisions, and end your turn with the line `Needs user: SL-<n>` (the first open entry).

Otherwise grill the user as [grilling](references/grilling.md) says: map the open decisions, the assumptions, the terms and the edge cases as a tree, ask its frontier (every question whose prerequisites are answered) in one message worded so "yes" accepts each recommendation, record it in `design/grilling.md`, and end your turn; write no scenarios or decisions before the frontier is empty. When the user asks for a page, write the current frontier as [the question page](references/question-page.md) says ([grilling](references/grilling.md), "A page on request").

When answers arrive, record them in `design/grilling.md`, apply them, then look for what they opened:

- a free note asking for something no decision covers: a new decision;
- an answer that adds, drops or narrows an AC, the intent or a scope point of the source: a scope change ([Scope changes and deviations](#scope-changes-and-deviations));
- an answer that contradicts the acceptance signal the proposal carries, or a rule of step 2 (`CLAUDE.md`, `.claude/rules/`, an ADR, a rule `bdk rules for` printed): a decision to confirm. Quote the rule and its file or id; recommend following the rule, and name keeping the answer as a deviation as the other option;
- a term of the answer that conflicts with the glossary or is fuzzy: a term to settle.

Ask what they opened, with every question they unblocked, in the next frontier. There is no limit on frontiers.

Done when the frontier is empty: every decision, assumption, term and edge case has an answer.

## 5. Write the acceptance scenarios

Write `## Acceptance scenarios` into `issue.md`, after `## Proposal` (with Edit, replacing an earlier draft's section): behaviour only, one `###` heading per scenario, its name unique in the issue (plan parts and verifiers refer to it as `Scenario: <name>`), then `- WHEN` and `- THEN` lines (`- AND` continues either) that can run against the product:

```markdown
## Acceptance scenarios

### Export skips void entries
- WHEN the ledger holds entries of 5, -2 and a void 10
- AND the user exports it as CSV
- THEN the file holds a header row and two entry rows
```

Put each answer of step 4 where it belongs (a delimiter, a format, a limit is a THEN). Every AC that no `By: user` entry dropped is answered by a scenario. With `## User experience`, every state it names for a screen (loading, empty, error, success and the others) that the screen can reach has a scenario whose THEN says what the user sees in it, and every flow its main path. A change with no behaviour to test (a refactoring, tooling, docs) writes `None.` under the heading, and step 6 answers each AC by id.

## 6. Write the key decisions

Write `## Key decisions` into `issue.md`, after the scenarios, the same way:

- `### D1: <the choice>`, D2, ...: the reason; the alternatives and why each lost; an ADR that already decides it is cited (`ADR-0012`), not argued again. A decision that follows from a rule names its id in the reason (`follows IO-1`); one that departs from a rule names the id and the user's agreement. Under every decision taken by policy without asking, a line `Decided without the user: <why this answer>`; under a decision that changed the scope or kept a deviation, its `Scope changed by the user:` or `Deviation:` line.
- When `explore/design-prior-art.md` names prior art or building blocks, one decision, `### D<n>: Build on <the base>` (or `Build anew: <why>`), names the base as `file:line` with what the Change reuses from it and what it adds, and each other candidate of the file with why it lost. Without prior art, no such decision.
- A small Mermaid diagram under the decision whose flow or structure prose leaves ambiguous, edges labelled.
- `### Risks` from the self-critique of [approaches](references/approaches.md): at least a bottleneck, a failure mode or operational risk, a hidden cost, an assumption the user did not confirm, each `- [risk] -> mitigation`.
- The decisions name the modules, interfaces and data they add or change; the code they build on is in the map. No code. Only decisions a reviewer must know: detail that decides nothing stays out of the issue.
- `### Living documentation`, after the decisions (and before `### Acceptance`), as the next section says.
- With `None.` as the scenarios, a last `### Acceptance` naming each AC id and the decision or module that meets it.

**Living documentation.** The design proposes what the change does to the project's ADRs, module map and glossary; publishing the design accepts it, and the user approves it by starting the plan. One bullet per change, or `- None.` when there is none:

```markdown
### Living documentation
- ADR: ADR-0012 Store the ledger as JSON lines (proposed, docs/adr/ledger/0012-json-lines.md), from D2
- Module map: add `export` (path `src/export`, "Writes the ledger as CSV", uses `ledger`) to docs/architecture.md
- Glossary: add **Void entry**: an entry kept in the ledger but left out of totals and exports. _Avoid_: cancelled entry
```

- **ADR** for each decision that meets the bar of `/bdk:adr`: hard to reverse, surprising without context, the result of a real trade-off. Call the Skill tool with `bdk:adr` and the arguments `Decision of the design stage, status proposed, no issues (the design's publication sets them), governs <the path globs it binds>: <the problem, the options with why each lost, the choice>`. Name the ADR it reports. A decision that only follows an ADR in force cites it and needs none; one that reverses an ADR in force supersedes it, and the bullet names both.
- **Module map** for each module the change adds, removes, renames or moves, and each change of a module's responsibility or of the modules it uses: the entry as the map will hold it (id, path, responsibility, uses). A new directory where the map's `sources` (or the directories beside its modules) expect a module is a new module: `bdk arch check` fails on a directory no module holds. Without a module map, a change that adds a module proposes the doc at `docs.architecture`.
- **Glossary** for each domain term the change introduces, renames or gives a new meaning, in the format of `/bdk:glossary` (the term, one sentence, `_Avoid_:` words); a term used against the glossary is an open decision (step 3), not a bullet.

The ADRs are written now, as `proposed`; the map and glossary changes are only proposed here: the plan gives each to the part that makes it true.

**A split.** When the change is too large for one pull request (more than one reviewable pull request's worth, or deliverables that can land apart), propose a split; publishing the design creates the sub-issues, and the user changes it with a revision request. Add a decision `### D<n>: Split into sub-issues` naming each piece (its key, title, AC ids and the pieces it waits for) and why; under `## Acceptance scenarios` write only `Split into sub-issues.`; every AC goes to a piece. Write `design/split.json`, each `key` matching `^[a-z0-9-]+$`, `body-file` relative to it:

```json
{ "sub-issues": [
  { "key": "schema", "title": "Void entries in the ledger", "body-file": "sub-schema.md", "design": "none" },
  { "key": "export", "title": "CSV export", "body-file": "sub-export.md", "blocked-by": ["schema"], "design": "full" }
] }
```

Give each piece its `design` (ADR-0038): `none` when your design settles everything the piece needs (no product or architecture decision left open for it, no data model change and no public interface of its own that this design does not decide), so its scenarios come from you and it starts at the plan; `full` when the piece still holds decisions of its own, such as a refactor designed one module at a time, so it runs a design stage of its own after this design is published, bound by your key decisions. Name the design of each piece in the split decision.

Then write one body file per piece in `design/`: `## Proposal` (`Part of #<parent>.`, the parent's number from `issue.json`, what this piece delivers and its AC ids), for a `none` piece `## Acceptance scenarios` (its own, as step 5 says), and `## Key decisions` (`The parent's, #<parent>.` and any of its own; for a `full` piece, the questions its own design must answer). A `full` piece holds no `## Acceptance scenarios`: its design writes them.

Done when `issue.md` holds both sections, and a proposed split has its files.

## 7. Reply

Reply briefly: the files written, the follow-up files you asked for, each decision taken without the user, each scope change and deviation, a proposed split with its pieces, and the questions asked with their answers, by frontier (`design/grilling.md`).

## Scope changes and deviations

You own the edits of the `## Proposal` that a user's answer needs, and the entries of the design stage in `scope-log.md`; nothing else changes them after intake opened the Change. An AC changes only through an entry `By: user`.

- **Scope change.** An answer of the user that adds, drops, narrows or reinterprets an AC, the intent or a scope point of the source. Before step 5, append an entry to `scope-log.md` with Edit, the next `SL-<n>`:

  ```markdown
  ## SL-2
  - Stage: design
  - Date: <today, YYYY-MM-DD>
  - AC: AC-2
  - Before: <the AC as it stands>
  - After: <the new text, or dropped>
  - Why: <what the design found, with file:line>
  - Options: <the chosen option>; <each rejected option and why it lost>
  - By: user
  ```

  An answer to an open entry adds the line `- Answers: SL-<n>` before `By: user`. Then edit the `## Proposal` with Edit to match: a changed AC keeps its id, its old text struck (`~~...~~`) and the new text after it with `(SL-<n>)`; a dropped AC is struck whole and moves to `### Out of scope` of the Proposal (add the subsection after `### Acceptance` when missing) with the reason; the Intent follows. Change nothing else in it. Write no scenario for a dropped AC; in a revision, remove the ones already written. Under the decision, a line `Scope changed by the user: <what changed> (SL-<n>)`.
- **Needs the user.** A change of an AC you cannot ask about (`decide-and-record`): append the same entry with `By: needs-user` and the default under `After:`, change nothing in the Proposal, and never write `Decided without the user:` for it.
- **Deviation.** When the user keeps an answer that contradicts the acceptance signal or a project rule, record it under the decision: `Deviation: <the rule or the acceptance signal> (<its file or rule id, or "proposal">) - <what the user chose and why>`, and move what it drops to `### Out of scope` of the Proposal; when it changes an AC, it is also a scope change with its entry. The design's report names each deviation, and the `BDK design` comment publishes it.

## Intent page

Called with `<change> intent page` by `/bdk:design` before it publishes: the scope changed after intake opened the Change, and the user sees it on one page before starting the plan. Read `scope-log.md`, `issue.md` (`### Intent`, `### Acceptance`, `## Key decisions`) and `source/issue.md` when present, then write `.bdk/runs/<change>/design/intent.html` as [the intent page](references/intent-page.md) says, check it as it says, and write nothing else. Reply with the page path and the entries it shows.

## Fix after a failed verification

Read the latest `verify-N.md`. For each `Must address` item, change the scenarios, the key decisions, `### Living documentation`, a proposed ADR or the split files so the defect is gone: read the code the evidence names before you change a claim about it, and when the fix needs a fact beyond that evidence and the explore files, ask for it as step 2 says (`Needs explore:`) before you change anything. For each `Should consider` item, fix it or keep a one-line reason to leave it. Ask the user (step 4) only when a fix changes a decision the user took; under `decide-and-record`, record the new answer instead.

Change only what the items need. Reply with the IDs fixed and the IDs left, each left one with its reason.

## Revise on a request

The text after the Change name is a change the user asked for, often after reading a design `/bdk:design` published. Read `issue.md`, the explore files and the code the request touches; a fact they leave out comes from an explorer as step 2 says. Change the scenarios and key decisions only as far as the request needs, and the Proposal when it changes the scope ([Scope changes and deviations](#scope-changes-and-deviations)); keep every other decision as it is. A decision the request drops or reverses takes its proposed ADR with it: run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" adr reject --adr ADR-<NNNN>` (it deletes only a `proposed` record and rewrites the index) and drop its bullet; a decision the request changes gets its proposed ADR edited to match. A request to keep the change whole withdraws a split: move the pieces' scenarios back under `## Acceptance scenarios`, drop the split decision and run `rm .bdk/runs/<change>/design/split.json`. When the request leaves a decision open, ask it as step 4 says (under `decide-and-record`, take the recommended answer and record it).

Reply with what you changed, in a few lines.
