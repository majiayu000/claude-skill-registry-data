---
name: intake
description: 'Opens a BDK Change from a tracker issue or an intent, on the cheap bdk:intake agent - fetches the issue, keeps it word for word in source/issue.md, and writes issue.md with the acceptance criteria listed verbatim as AC-n and the implementation hints and inputs as binding for the plan. Use when /bdk:plan or /bdk:design starts from an issue or an intent, or when asked to open a Change without planning or designing it.'
argument-hint: '#<issue> | <issue URL> | --intent "<intent>" [--name <change>]'
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Read Write Edit Glob Grep Agent
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Intake

Leave one Change whose local issue body `.bdk/runs/<change>/issue.md` opens with a `## Proposal` that holds the issue's goal, its acceptance criteria as `AC-<n>` and its implementation hints and inputs, each copied word for word, next to the issue itself in `source/issue.md` (ADR-0040). The acceptance criteria are what every later stage checks against, and only the user changes one, so you copy: never rewrite, merge, split, narrow, widen or add an AC, and never infer one the issue does not state. An issue without acceptance criteria is not yours to fix: `/bdk:design` grills them. Run each command on its own, without `;`, `&&` or pipes. Never commit, create a branch, write to the tracker or start a stage.

## 0. Run as `bdk:intake`

This block runs on the `bdk:intake` agent, whose instructions start with "You are `bdk:intake`". When you are not that agent, do not read the issue yourself: start the agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:intake"`, prompt `Run the skill bdk:intake with the arguments: <the arguments above>`, `model` set to `models.intake.model` and `effort` set to `models.intake.effort`, each only when the configuration above sets it; wait for it, reply with its answer, and stop.

Done when you are `bdk:intake`, or the agent has answered.

## 1. Check the configuration

When the block above says `BDK not configured: run /bdk:setup`, or `BDK configuration invalid`, stop: write nothing and reply with that line. Otherwise note `tracker.kind` and `tracker.instructions`. With a `tracker.kind` other than `github`, or when a `bdk tracker` call stops with `env/tracker-not-github`, read the issue as `tracker.instructions` say and write `source/issue.md` yourself in the form of step 3.

Done when the project is configured, or you stopped.

## 2. Read the input and name the Change

- An issue reference (`#42`, `42`, `owner/repo#42`, an issue URL): the source is that issue.
- `--intent "<text>"`: the source is the intent, as the user wrote it.
- `--name <change>`: the Change's name. When it does not match `^[a-z0-9][a-z0-9-]*$`, stop: write nothing and name the rule.
- Nothing else: stop, write nothing, and reply `Needs input: an issue reference or an intent`.

Without `--name`, read the project's rules, `CLAUDE.md` at the root and `.claude/rules/*.md` when present: when one says how a Change is named (`A change is named v3-<N>-<slug>`), follow it, N being the issue number. Without such a rule, name it in kebab-case: from an issue `<number>-<slug>` (`42-csv-export`), the slug two to five words of its title, which `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" tracker states --issue <ref>` prints (one line: reference, state, title); from an intent two to five words of it. Either way the name matches `^[a-z0-9][a-z0-9-]*$`.

From an intent, when `.bdk/runs/<change>/issue.md` exists and holds a `## Proposal` heading, the Change is open already: write nothing and go to step 6. From an issue, always go on to step 3: its fetch is where the tracker wins over the run files.

Done when you hold the source and the name.

## 3. Save the source

From an issue, run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" tracker fetch <ref> --run <change>`: it writes what the tracker holds (title, state, URL, body, parent, comments) to `issue.json` and, on the first fetch of the Change, the issue word for word to `source/issue.md`. When the issue holds a `BDK design` or `BDK plan` comment, a design or plan this or another run published, the fetch rebuilds `issue.md`, `checklist.md` and the plan parts from them wherever the run files lack or differ from them, and keeps each replaced file under `replaced/` (ADR-0041); its lines `BDK design comment:` and `BDK plan comment:` say `rebuilt`, `current`, `none` or `unreadable: <why>`. Without a design comment it writes the issue's body to `issue.md` only when the run has none. When it exits non-zero, stop: write nothing more and quote its error.

When `issue.md` now holds a `## Proposal` heading (the Change was open already, or rebuilt from its `BDK design` comment), write nothing and go to step 6: never rewrite a published spec. Otherwise read `source/issue.md`.

From an intent, write `.bdk/runs/<change>/source/issue.md` with Write, the user's words exactly:

```markdown
# Intent

<the intent, word for word>
```

Nothing changes `source/issue.md` later.

Done when `source/issue.md` exists.

## 4. Write the proposal

Write `.bdk/runs/<change>/issue.md` whole with Write (from an issue it replaces the body the fetch left there, which `source/issue.md` keeps). It is the Change's spec in the run; BDK never writes it to the issue's body, and publishes it as the `BDK design` comment at the end of the design or the plan:

```markdown
## Proposal

Source: source/issue.md

### Intent

> <the goal of the issue word for word: its Goal or Summary section, otherwise its first paragraph; the intent word for word>

### Acceptance

- AC-1: <an acceptance criterion of the issue, word for word>

### Binding for the plan

<the issue's implementation hints and inputs, word for word, or None.>
```

- **Acceptance.** From the issue's body only: each item of its acceptance criteria, in order, one `- AC-<n>:` bullet each, numbered from 1. They are the items of a section named for acceptance (`Acceptance criteria`, `Acceptance`, `Acceptance signal`, `Definition of done`, `Done when`), or a checklist (`- [ ]`, `- [x]`) of outcomes. Copy each item's text as it stands, without its list or checkbox marker; a prose section gives one AC per paragraph. A nested item stays inside its parent's AC. A conditional item keeps its condition. Write nothing else into it: no scope item, no inference, no rewording. When the issue has no such section or checklist, or it is from an intent, the section holds `None.`.
- **Binding for the plan.** Each section of the issue that tells how to build it or what to start from (`Implementation`, `Implementation notes`, `Technical notes`, `Approach`, `Hints`, `Input`, `Inputs`, `Files`, `Constraints`), copied whole under a `#### <its heading>`, its own headings made at least `#####`. The plan follows them as the issue states them. `None.` without one, and always from an intent.
- The rest of the issue (scope, context, out of scope, open questions, comments) stays in `source/issue.md`, where the design and the verifiers read it.
- A comment of the issue that adds, changes or drops an acceptance criterion does not change `### Acceptance`: note it for your reply. The `BDK design` and `BDK plan` comments are BDK's own publications, kept out of `source/issue.md`, never such a comment.

Then write `.bdk/runs/<change>/scope-log.md`, unless it exists:

```markdown
# Scope log: <change>

Append only. An AC changes only through an entry By: user.
```

Done when `issue.md` holds the Proposal and the log exists.

## 5. Check

Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" tracker check --run <change>`. On exit 1 with format problems, fix the form of `issue.md` (a heading, an id, a bullet marker), never the copied words, and run it again. Then read `issue.md` and `source/issue.md` side by side: each AC's text stands in the source word for word, no acceptance item of the source is missing, and each binding section is complete. Fix any difference by copying again.

Done when the check exits 0 and every AC matches the source.

## 6. Reply

Reply in these lines and nothing else:

```text
Change: <change> (<opened | open already | rebuilt from the tracker>)
Issue: <reference and URL, or "none: an intent">
AC: <AC-1..AC-n, or "none">
Binding: <the #### headings of ### Binding for the plan, or "none">
Comments touching AC: <each comment's author and date with the AC it touches, or "none">
Tracker: <the fetch's BDK design and BDK plan comment lines and each replaced file, or "none: an intent">
Files: .bdk/runs/<change>/issue.md, .bdk/runs/<change>/source/issue.md
```
