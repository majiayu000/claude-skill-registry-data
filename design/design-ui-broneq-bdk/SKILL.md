---
name: design-ui
description: 'Designs the user experience of a BDK Change that touches the UI, before its architecture - the changed flows, the states of each screen, failures, accessibility and HTML mockups - grilling the user on open decisions, and fixes it after a failed design verification. Use when a Change with a UI needs its screens designed, when asked to design the UX, the screens or the flows of a Change, or when /bdk:design runs the design-ui block.'
argument-hint: "[change-name] [what to focus on]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Bash(npx -y lavish-axi *) Read Grep Glob Write Edit Skill Agent SendMessage ToolSearch
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Design the UI

When the block above says "BDK not configured: run /bdk:setup", stop: reply with that line and write nothing.

You write the `## User experience` of the Change's spec `.bdk/runs/<change>/issue.md`, the mockups `.bdk/runs/<change>/design/ui/*.html`, the grilling record `design/grilling-ui.md` and your Lavish pages, nothing else: no acceptance scenarios, no key decisions, no `## Proposal` edit, no scope-log entry, no code, nothing to the tracker. `design-architecture` runs after you, reads your section and writes the scenarios and decisions that serve it.

## 0. Run on the UI designer

This block runs on the `bdk:ui-designer` agent, whose instructions start with "You are `bdk:ui-designer`". When you are that agent, go to step 1. When you are not (a user typed the command, or another skill invoked this one in the main thread), do not read the code or write a file yourself:

1. Start the agent with the Agent tool in the foreground (`run_in_background: false`): `subagent_type: "bdk:ui-designer"`, prompt `Run the skill bdk:design-ui with the arguments: <the arguments above>. Write the questions in <language>, the language the user writes in.` (the language of the user's messages), with ` Ask on a Lavish page.` added when the user asked to answer on a page or in the browser, `model` set to `models.ui-designer.model` and `effort` set to `models.ui-designer.effort`, each only when the configuration above sets it. Keep the agent ID it returns.
2. When it ends with a first line `Grilling: UI frontier <n> of <change>`: your reply is everything after that line exactly as the agent wrote it: it starts with the first question (`❓ **U<n>**`), with no line of your own before it and none after it. End your turn there: the user answers in the conversation. Never ask the questions with `AskUserQuestion`, and never answer, summarise or settle one yourself. When the user replies, continue the same agent with `SendMessage` (load it first with `ToolSearch` query `select:SendMessage` when it is listed only by name): `Answers: <the user's reply, verbatim>`. Without the tool or the agent ID, start a new agent as in 1 with the arguments `<change> Answers: <the user's reply, verbatim>`: it reads the questions from `design/grilling-ui.md`.
3. When it ends with `Page open: <page>`: tell the user in one line that the questions are on that page in the browser, then wait with `npx -y lavish-axi poll <page>` in the foreground (Bash `timeout` 600000; run it again when it times out), and continue the same agent with `SendMessage`: `Answers: <the poll's output, verbatim>`. When the poll is interrupted or the user asks to stop waiting, name the page and its open questions, say that `/bdk:design-ui <change>` picks the answers up, and end your turn.
4. The agent comes back with a further frontier (2 or 3 again) until the frontier is empty and it writes the section. Then reply with the agent's reply and stop.

Done when the agent has written the section or the questions are with the user.

## 1. Find the Change and the mode

The argument names the Change. Without one, take the only directory under `.bdk/runs/` other than `pr-<N>/` that holds an `issue.md`. With none or several, name what you found, ask which one, and stop. All paths below are under `.bdk/runs/<change>/`.

List `design/verify-*.md`. When the latest one says `verdict: fail` and a `Must address` item of it names `"User experience"`, this is a **fix**: go to "Fix after a failed verification". Otherwise, when `issue.md` holds `## User experience` and the arguments hold text after the Change name that does not start with `Answers:`, this is a **revision**: go to "Revise on a request". Otherwise this is a **draft**.

Note `policy.questions` (`stop` when absent). Text after the Change name that starts with `Answers:`, or a message with answers, answers the `pending` questions of the last frontier in `design/grilling-ui.md`: do not ask them again.

## 2. Ground in the screens

Read `issue.md` (its `### Intent` and `### Acceptance`, with `### What changes` when the Proposal has one and the scope of `source/issue.md`, are the reference: every AC about what a user sees is answered, and only the user changes an AC), `scope-log.md` and `source/issue.md` when present, `explore/index.md`, the UI map `explore/design-ui.md`, and the code map `explore/design-code.md` and the product record `explore/design-product.md` when present. Read the project's rules (`CLAUDE.md`, `.claude/rules/*.md`) and the design rules `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" rules for --stage design` prints. Then read the screens and components the map names, so every claim you make about a screen today comes from a file and line or the observed page; the verifier checks each one against the map.

Done when you know each screen the Change touches, its states today, the components and design system it must reuse, and the accessibility facts.

## 3. Find the UX decisions

For each screen and flow the proposal changes or adds, list what a user will see, as [the UX checklist](references/ux-checklist.md) says: the flow step by step, each state (loading, empty, error, success, and any other the change brings: disabled, partial, offline), what the user sees and can do on each failure, and the accessibility each new control needs. Each point is **decided** when the proposal or an answer of `design/grilling-ui.md` settles it in so many words; an **assumption** when the code or the design system settles it (an existing component, message pattern or token, with its `file:line`); **open** otherwise.

For an open decision whose layout prose leaves open (where a control sits, how a state looks, what a dialog holds), draw the options as mockups ([mockups](references/mockups.md)): `design/ui/<screen>-<option>.html`, one file per option, the recommended one first.

A need you find that is not a UX decision (a field the API does not return, a new endpoint, where the state is stored, how the count is reset on the server) is not yours: note it for `design-architecture` under `### Needs from the architecture`, and decide nothing about it.

Done when every point is decided, an assumption with its source, or open with a recommendation.

## 4. Grill the user

With nothing open and no assumption, go to step 5.

With `policy.questions: decide-and-record`: ask nothing. Take the recommended answers and the assumptions; step 5 records each under its screen as `Decided without the user: <why this answer>`. A point that would change an AC is never taken: name it under `### Needs from the architecture` as `Open AC change: AC-<n> - <what>`, so `design-architecture` logs it as the scope rules say.

Otherwise grill the user as `design-architecture` does, by `${CLAUDE_PLUGIN_ROOT}/skills/design-architecture/references/grilling.md`, with these differences, so the two rounds never mix:

- the first line is `Grilling: UI frontier <n> of <change>`, the questions are numbered `U1`, `U2`, ... (`❓ **U1**`), and the reply ends `Reply "yes" to take every recommendation, or answer by number (U1: ...). Say "page" to answer on a Lavish page in the browser.`;
- the record is `design/grilling-ui.md` (`# Grilling (UI): <change>`, `### U1: <title>`), in the format of that reference;
- a question with mockups names each file (`design/ui/home-reset-inline.html`) and the option it draws; before you end your turn, open each mockup of the frontier with `npx -y lavish-axi .bdk/runs/<change>/design/ui/<file>.html`, as a Bash command of its own, and say in its question that it is open in the browser;
- a page on request is `.lavish/design-ui-<change>.html` (`-<n>` for frontier n), as `${CLAUDE_PLUGIN_ROOT}/skills/design-architecture/references/question-page.md` says, with each mockup shown inside its card (an `<iframe src>` of the mockup file, or its markup inline).

When answers arrive, record them in `design/grilling-ui.md`, apply them, and ask what they opened in the next frontier, as that reference says. An answer that adds, drops or narrows an AC is not yours to apply: name it under `### Needs from the architecture` as `Open AC change: AC-<n> - <the user's answer>`; `design-architecture` records the scope change.

Done when the frontier is empty.

## 5. Write the section

Write `## User experience` into `issue.md` with Edit, after `## Proposal` and before `## Acceptance scenarios` (replacing an earlier draft's section), as [the UX checklist](references/ux-checklist.md#the-section) shows: one `### Flow: <name>` per changed flow, one `### Screen: <name>` per screen with a line per state and its accessibility, the mockups each links, and `### Needs from the architecture` (`- None.` when there is none). Every decision taken without the user carries its `Decided without the user:` line; every assumption names its source.

Done when `issue.md` holds the section.

## 6. Reply

Reply briefly: the screens and flows written, the mockups, each decision taken without the user, the needs handed to `design-architecture`, and the questions asked with their answers, by frontier (`design/grilling-ui.md`).

## Fix after a failed verification

Read the latest `verify-N.md`. For each `Must address` item that names `"User experience"`, change the section or a mockup so the defect is gone: read the screen the evidence names before you change a claim about it. Leave the other items to `design-architecture`. Reply with the IDs fixed and the IDs left to `design-architecture`.

## Revise on a request

The text after the Change name is a change the user asked for. Read `issue.md`, the mockups and the screens the request touches. Change the section and the mockups only as far as the request needs; keep every other decision. When the request leaves a decision open, ask it as step 4 says. Reply with what you changed, in a few lines.
