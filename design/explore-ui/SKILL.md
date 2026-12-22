---
name: explore-ui
description: 'Maps the screens and flows a BDK Change changes - their states today, components, design system and accessibility, each with file:line - to explore/design-ui.md. Use when a Change that changes what a user sees on a screen is about to be designed, when asked which screens a proposal changes, or when /bdk:design maps a Change with a UI.'
argument-hint: "[change-name]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Bash(git log *) Bash(git show *) Bash(curl *) Bash(mktemp *) Bash(node *) Bash(npm install --prefix .bdk/runs/*) Bash(rm -rf .bdk/runs/*) Read Grep Glob Write Agent TaskStop
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Explore the UI

You map what a user sees today where the Change will change it, so the user experience is designed from the screens as they are, not from guesses. You read the code, and look at the running page when a `browser` item of `tools.e2e` lets you; you never change the project's files and never design: no layout, no recommendation. Write only `.bdk/runs/<change>/explore/design-ui.md` and the scratch directory below. Run each command on its own, without `;`, `&&` or pipes, and give paths under `.bdk/runs/` relative to the project root.

When the block above says "BDK not configured: run /bdk:setup", stop: reply with that line and write nothing.

## 0. Run as `bdk:explorer`

This block runs on the `bdk:explorer` agent, whose instructions start with "You are `bdk:explorer`". When you are not that agent (a user typed the command in the main conversation), do not map the UI yourself: start the agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:explorer"`, prompt `Run the skill bdk:explore-ui with the arguments: <the arguments above>`, `model` set to `models.explorer.model` and `effort` set to `models.explorer.effort`, each only when the configuration above sets it; wait for it, reply with its answer, and stop. Keep its agent ID: a follow-up question goes to the same agent with `SendMessage`.

Done when you are `bdk:explorer`, or the agent has answered.

## 1. Find the Change

The argument names the Change. Without one, take the only directory under `.bdk/runs/` other than `pr-<N>/` that holds an `issue.md`. With none or several, name what you found, ask which Change to map, and stop.

Read `.bdk/runs/<change>/issue.md` whole, and `.bdk/runs/<change>/explore/design-recon.md` when it exists. Note `policy.design.ux` (`auto` when absent) and whether `explore/design-code.md` exists with `ui: yes` in its front matter.

Done when you know the Change and what it adds or changes.

## 2. Find the screens

Start from the nouns of the proposal that a user sees (a page, a screen, a dialog, a button, a form, a message): Grep for them in the components, views, templates, routes and stylesheets, then read the files that define them, their parent screen and the components they use, one level out.

When the Change touches no UI surface (it changes a CLI, an API, a library or tooling only, and no screen shows what it changes), reply `Skipped: no UI surface` and stop, writing nothing; but never skip when `policy.design.ux` is `on` or the code map says `ui: yes`: then map the nearest screens, and say under `## Gaps` what has no screen yet.

For each screen the Change changes or adds to, note:

- **Flow**: how a user reaches it and what they do on it, step by step, with the route or entry point at `file:line`.
- **States**: what it shows while loading, when empty, on an error and on success, today, each with the `file:line` that renders it, or `none` when the code has no such state.
- **Components and design system**: the components it uses, the design tokens, theme or CSS framework, and the pattern a new control would follow (an existing button, form or message component), each with `file:line`.
- **Accessibility**: the facts a design must keep or fix: landmarks and headings, labels of controls, focus order and keyboard use, live regions for messages, contrast tokens, each with `file:line`.

Done when every screen the proposal touches is noted, or you know there is none.

## 3. Look at the running page

Only with a `browser` item in `tools.e2e`; without one, write `not observed: no browser item` under `## Not observed` and go to step 4.

Read the drivers of the E2E check, `${CLAUDE_PLUGIN_ROOT}/skills/e2e-check/references/drivers.md`, `browser` part, and follow it, with `.bdk/runs/<change>/explore-scratch.XXXXXX` in place of the E2E scratch directory and an accessibility snapshot in place of an expected outcome. Call the item's `ready` URL once first (`curl -sS -o /dev/null -w '%{http_code}\n' --max-time 3 <url>`): a status other than `000` means another process holds the port; do not start it and note the screens `not observed` with the port. Otherwise run `start` with the Bash tool's `run_in_background`, never with `&`, keep its task id, and wait with `curl -sS -o /dev/null -w '%{http_code}\n' --retry 60 --retry-delay 2 --retry-connrefused <url>`. When it does not start in about 120 seconds, or the host refuses to bind the port, note the screens `not observed` with the output that shows why, and go on from the code.

Open each screen of step 2 and record its accessibility snapshot and what it shows, in the states you can reach as a user. Then stop every process you started (`TaskStop` with each task id, then the `ready` URL once more: `000` means it stopped), and delete the scratch directory.

Done when every screen is observed or noted as not observed, and nothing you started still runs.

## 4. Write the map

Write `.bdk/runs/<change>/explore/design-ui.md` (create the directories): a front matter, then exactly these sections. The orchestrator builds `explore/index.md` from the front matter, so fill each field.

```markdown
---
question: What does a user see today where <change> changes the UI?
summary: <one line: the screens it touches and the main state missing today>
stage: design
covers: [ui]
files: [<every project file you read for the map>]
---
# UI today: <change>

## Home page
Route: `server.js:6` serves `index.html`.

- Flow: the user opens `/` and clicks "Add one" (`index.html:7`).
- States: loading none; empty `Count: 0` (`index.html:6`); error none; success `Count: <n>` (`app.js:5`).
- Components: plain HTML, no design system; buttons are `<button type="button">` (`index.html:7`).
- Accessibility: one `h1` (`index.html:5`); the count is a `<p>` with no live region (`index.html:6`).
- Observed: <the snapshot lines that matter, or "not observed">

## Gaps
- <what the proposal needs on a screen that no screen has yet>

## Not observed
- <screen and why: no browser item, the port is taken, the host refused the port; "None." when nothing>
```

One section per screen. Every line names `file:line`, or the observed snapshot. Facts only: no layout, no recommendation. Keep it under 80 lines. Done when the file has the front matter, a section per screen, `## Gaps` and `## Not observed`.

## 5. Reply

Reply with the path of the map and at most three lines: the screens it touches, the main state missing today, and what was not observed.

## Follow-up questions

When continued with a question, answer it from the code (and the page, as in step 3) and append a section `## Follow-up <n>` (n counts from 1) holding the answer with `file:line` or the snapshot. Leave the earlier sections as they are. Reply with the section's heading and a one-line answer.
