---
name: create-verification-skill
description: Create a project skill that drives the app like a user to prove its UI, CLI, or service behavior.
disable-model-invocation: true
---

# Create a verification skill

Generate a project-local skill (`.claude/skills/verify-<app>/`) that launches the real app, exercises a feature the way a user would, and captures evidence. Its reader is the next agent, arriving cold mid-task, never having seen the app.

## Interview the repo, not the user

Ask the user only what the codebase cannot answer:

- **Interface:** what a user touches: web UI, CLI or TUI, desktop app, API, mobile app, library. Pick the primary one and note the rest.
- **Run:** the repo's own dev command, with ports, env vars, seed data and auth.
- **Drive:** existing drivers first (Playwright or Cypress specs, expect scripts, PTY helpers, curl-able endpoints, a debug port), then a generic recipe: browser/CDP for web and Electron, a tmux or PTY driver for a CLI or TUI (on Windows, a ConPTY library such as `node-pty`, or the CLI under WSL), plain HTTP for services.
- **Observe:** screenshots, terminal transcripts, response bodies, logs, exit codes, DB state.
- **Isolate:** whether two instances can run side by side (ports, data dirs, profiles). If not, the generated skill says so.

The checkout must build and start as-is before you generate. If it doesn't, fix it or report precisely what fails.

- An irrelevant missing asset blocks startup (a static dir the API never serves, a sample config) → the generated skill may create it, marked as verification-only setup, and remove it in cleanup.

## Generate the skill

Write `.claude/skills/verify-<app>/SKILL.md` with frontmatter `name: verify-<app>` and a `description` that names the app, the interface and when to reach for it, and these sections, each grounded in what the interview found, with no placeholders left:

- **Launch:** the exact start command, how to tell it's ready, and teardown. Launch reaches a usable state from an empty data dir, migrations and seed data included. Ready means usable, not just that a process answers: a database health check can pass while its init scripts still run.
  - A short-lived CLI or TUI → launch builds the binary (or installs deps) once, then starts each drive in its own isolated PTY, tmux or ConPTY session.
- **Doctor:** one read-only check of whether this instance is worth driving: process up, right version or build, port owned by us, auth valid. An agent runs it first whenever anything looks off.
- **Drive:** the driver recipe with this repo's real selectors and commands, preferring stable handles (ARIA labels, data attributes, prompt strings, route paths) over coordinates and tab order.
- **Evidence:** what to capture for a proof, where it goes, and these proof standards:
  - Exercise the real user path, not internal setters or test-only endpoints.
  - Capture the action and the resulting state, not just the final screen.
  - Verify side effects (files written, rows inserted, messages sent) alongside what's visible.
  - Mock only where a production boundary already isolates the external system.
  - When the safe path is a dry-run or test mode, observe what it actually skips (files, network, git refs) rather than trusting its name: some still touch the network or open a browser.
- **Cleanup:** tear down the instances the run created. Kill what you started, never by process name. Remove scratch state and keep the evidence at a location the skill names.
- **Helpers:** any script the skill ships is executable, and the skill body shows how to invoke it.

## Seed the feature map

1. Pick the top 3-5 user-facing features from routes, commands, menus or docs.
2. Write `.claude/skills/verify-<app>/features/README.md` as the index, and one file per feature in the shape of [`references/feature-map-example/`](references/feature-map-example/): from the user's point of view, how to reach the feature, how to drive it, and the observable end state that proves it works, under the H2s `Sub-features`, `How to get to it (user POV)`, `Driving it with <driver>` and `Gotchas`.
   - The seed data lacks a precondition a journey needs → the journey reports a failure, and the reason goes in that feature's `Gotchas`. Never weaken the journey to make it pass.

A proof that drives one entry point is incomplete when the map lists others.

## Prove the generated skill before handing it over

1. Run its own instructions end to end once on one mapped feature: launch, doctor, drive, capture evidence, clean up.
2. Confirm the evidence still exists at the named location. A cleanup that eats the proof fails the run.
   - A step fails → fix it, run the generated cleanup so the failed attempt strands no processes or ports, and run again.
   - You ran it in a stand-in for the real target (a container for a fresh VM, a local stack for a remote one) → list every setup step the stand-in did that the target will not. Those stay unverified until a run on the real target covers them.

## Offer the maintenance loop

Point the user at `/empstack:maintain-verification-skill` for keeping the map honest as the app changes. Suggest a cadence only if they ask.
