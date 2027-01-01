---
name: leo-verification-skill
description: Use when a repo has no scripted way to drive its app and prove behavior, or its verify skill drifted. Creates or maintains a verify-<app> skill.
---

# Leo Verification Skill

**Adapted from:** pstack `create-verification-skill` and `maintain-verification-skill` (MIT, https://github.com/backnotprop/pstack).

**Adapter:** read `.agents/leo.md` first; if it is missing, run `leo-setup`.

If `verify-skill` under `Live check` is set and that skill exists, run **Maintain**. Otherwise run **Create**.

The next agent reads the generated skill cold, mid-task, having never seen the app.

**Subagent model:** see `leo-setup` (Subagent model).

## Create

### 1. Read the repo, not the user

Answer from the codebase; ask only what you cannot observe.

- **Surface**: what a user touches (web UI, CLI or TUI, desktop app, API, mobile app). Pick the primary and note the rest.
- **Run**: how the app starts locally: the `dev` command from `.agents/leo.md`, then the repo's documented command. Note ports, environment variables, seed data, and sign-in.
- **Drive**: how an agent interacts with it: existing harnesses first (end-to-end specs, PTY helpers, endpoints), then a browser driver for web and desktop, a PTY or tmux session for a CLI, HTTP for a service.
- **Observe**: the evidence you can capture: screenshots, transcripts, response bodies, logs, exit codes, database state.
- **Isolate**: whether two instances can run side by side. If not, the skill refuses to drive a shared instance.

If the checkout does not start as-is, fix that or report it precisely first; a skill written against a broken base teaches wrong steps.

### 2. Generate the skill

Write `verify-<app>/SKILL.md` in the folder your agent loads project skills from (where an existing project skill lives, when the repo has one) with frontmatter (`name: verify-<app>`, and a description naming the app, the surface, and when to use it) and these sections, filled from step 1 with no placeholders:

- **Launch**: the exact start command, how to tell it is ready (usable from an empty data dir, migrations and seed applied, not just a process answering on a port), and teardown.
- **Doctor**: one read-only check that the instance is worth driving: process up, right build, port owned by this run, sign-in valid. Run it first and after anything surprising.
- **Drive**: the harness recipe with this repo's real selectors and commands, using stable handles (accessible labels, data attributes, prompt strings, routes) over coordinates.
- **Evidence**: what to capture and where it goes. Exercise the real user path, not test-only endpoints. Capture the action and the resulting state. Verify side effects (files, rows, messages), not only the screen. When the safe path is a dry run, observe what it actually skips.
- **Cleanup**: tear down only what the run started, never by process name. Evidence survives cleanup, at the location the skill names.
- **Helpers**: every script the skill ships is executable, and its invocation appears in the skill body.

Put no password or token in the skill; sign-in follows `login` from `.agents/leo.md`.

### 3. Seed the feature map

Read `feature-map.md` and follow it.

### 4. Prove it before handing it over

Run the generated skill end to end: launch, doctor, drive each mapped feature three times, capture evidence, clean up, and confirm the evidence survives cleanup. Fix what fails, cleaning up after every failed attempt. A drive that passes only sometimes is flaky: fix its cause (`leo-tdd`'s flaky-test rule) before handover. A skill that never ran is a draft.

### 5. Record it

Set `verify-skill: verify-<app>` under `Live check` in `.agents/leo.md`. `leo-live-check` then drives the app through it.

## Maintain

Read `maintain.md` and follow it. Only edit the verification skill's own directory (`verify-<app>`). A behavior the map describes that the app no longer does is either map drift (fix the map) or a product regression (report it; never paper over it in the map).
