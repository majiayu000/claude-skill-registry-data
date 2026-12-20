---
name: mnc-e2e
description: 'Write end-to-end checks for the main user journeys as saved ego lite scripts that read back the result and print PASS or FAIL, then run them all with one command before merge. Use when a feature has a user flow, or before a release.'
---

# End-to-end tests with ego lite

> Department: **QA and test factory** · Phase: `test` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

ego lite is the only browser tool here. Journeys are saved `.mjs` scripts that its `ego-browser` command runs (`ego-browser nodejs < file.mjs`), so they can be re-run on every change.

## Procedure

1. Check ego lite is there: `ego-browser skill` prints its guide. If it is missing, ask the user before installing: `npx skills add citrolabs/ego-lite` adds the skill and the first task walks through the app install. Log it with `mnc ledger add --action install --dept qa --name ego-lite --source https://github.com/citrolabs/ego-lite`.
2. Read the helper list in that guide. Use only helpers it names; versions differ.
3. Pick the 3 to 10 journeys that matter most (sign up, checkout, the core task). Not every screen.
4. Copy `~/.agents/skills/mnc-e2e/templates/journey.mjs` to `tests/ui/<journey>.mjs` for each one and fill in the steps.
5. Each script sets up its own data through the API, not through the UI, and uses a signed-out Task Space with test accounts.
6. A click only proves the click was sent. End every journey by reading the result back (the saved record, the new URL, the text on screen) and print exactly one line: `MNC-UI PASS <journey>` or `MNC-UI FAIL <journey>: <reason>`.
7. Add the accessibility and vitals check to key screens with `templates/a11y.mjs`.
8. Run them all: `python3 ~/.agents/skills/mnc-e2e/scripts/run_ui.py tests/ui`. It runs each script, writes `.mnc/evidence/ui.md` with the commit, and fails if any journey fails or prints no result line.

## Where this runs

- ego lite runs on macOS and Windows. Linux support is on its roadmap, and no headless mode is documented.
- So GitHub-hosted Linux runners cannot run these journeys. Run `run_ui.py` on a developer machine before merge and commit nothing from `.mnc/`; the pull request notes the `ui.md` result.
- A self-hosted macOS or Windows runner with ego lite installed could run `run_ui.py` in CI. That is untested; try it before relying on it.

## Rules

- Never use a real account or a signed-in Space for a journey.
- A journey with no result line counts as failed.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event qa test "e2e written"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
