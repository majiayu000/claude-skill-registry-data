---
name: maester-verify
description: >-
  Use when `bun verify` should be run and watched on a live page: "maester-verify", "run bun verify", "verify everything", "run all the checks", "show me the checks as they run", "which project fails lint", "how long does each check take", or before a push when the user wants to see every check pass. Runs every check of every project (spelling, dead code and CSS, format, lint, types, unit and screen tests, builds, Lighthouse, accessibility) and shows each one live, with its time, its test count and whether Nx's cache had it. For app builds on this Mac, use `run-ci-builds`; for the end to end suites, `run-all-e2e`.
---

# Run `bun verify` on a live page

One command runs `bun verify` and opens a page that follows it, updated every second. From the repo root:

```bash
bun .claude/skills/maester-verify/dashboard/run.ts
```

Run it yourself in the background: a cold run takes about ten minutes. With nothing changed since the last pass, every check comes from Nx's cache and it takes seconds.

| Argument        | Does                                                                    |
| --------------- | ----------------------------------------------------------------------- |
| `--no-open`     | Updates the page without opening it, for when it is open in a tab       |
| `-p @raven/web` | Anything else goes to `bun verify` as it is: here, one project's checks |

It exits with `bun verify`'s own exit code.

## The page

`~/.claude/live-pages/verify/index.html`, a file with no server and no port, so it stays readable after the run. A tab left open picks up the next run by itself.

- **The top**: which checks run now and in which projects, and how far along the run is.
- **The totals**: time, tasks done, how much came from Nx's cache, tests passed and files checked.
- **A card for each check**: running, passed, failed or waiting, its time, its projects, its tests, and an Nx icon that is blue for a cache hit and dark when something ran. Click one for its projects, numbered, with each one's time and cache result.
- **What went wrong**: the end of each failed task's output.
- **What took longest**, and **Project by project**: every project against every check.

A color always means the same: green ran and passed, blue came from the cache, yellow is running, red failed, gray waits.

## Report

It prints a table of every check, then each failure's output. When it finishes, give the user that table, then for each failure the project, the check and the cause in a few words. "From cache" is a pass: Nx holds a result for exactly what is checked out.

## Rules

- **One Nx run at a time in a checkout.** Two share Lighthouse's ports, and a library build deletes the `dist` the other reads. The command waits for another Nx run to end and the page says so. Never start it beside `bun e2e`, whose steps between two Nx runs it cannot see.
- **Never pass `--skip-nx-cache`.** A failure is never cached, so it runs again by itself.
- **Stop it with one interrupt** (Ctrl+C, or `kill <pid>`), which it hands to Nx. A killed Nx leaves locks that hang every later run.

## How it works

`dashboard/run.ts` asks Nx for the run's tasks, starts `bun verify`, and writes `data.js` beside the page. `nx.ts` reads Nx: a task's start from the `NX_TASK_TARGET_*` variables of the processes under the run, its end and output from what Nx prints, and the exact times from the file `NX_PROFILE` names, once the run is over. `checks.ts` names the checks: give a new target of `bun verify` a line there, or it shows under "Needed first" by its target's name.
