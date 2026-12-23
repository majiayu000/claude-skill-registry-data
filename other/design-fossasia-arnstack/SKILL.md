---
name: design
description: Design or implement a user-facing interaction with visual and usability checks.
license: Apache-2.0
metadata:
  author: ArnavBallinCode
---

# Design

Adapted by arnstack from Kiro Crew for scoped assignments.

Trace the user goal through the existing screens, design system, repository rules (`AGENTS.md`, `CLAUDE.md`, `.claude/rules/`) and any local design skills (`.agents/skills/`, `.claude/skills/`). Find the closest existing screen and inspect how it implements the same interaction. Reuse its components, variants, tokens, layout and interaction conventions where they fit. Explain any new pattern and why an existing one cannot meet the requirement. For an unresolved product choice, show a focused option before a costly implementation. Include loading, empty, error, retry and success states.

Check responsive layouts, keyboard order, focus visibility and accessible names. Examine the rendered result with authorized host tools. Compare the result with the reference screen in matching states and viewports. Recheck other screens using changed shared styles or components. Give the reviewer reproduction steps without prescribing a verdict.

- **Discoverability**: can a first-time user find this feature without
  being told where it is?
- **Plain language**: do labels, empty states, and messages make sense
  without developer jargon?
- **Zero-context comprehension**: does the screen explain itself to
  someone who never read the PR, the docs, or this conversation?

## Screencasts and screen recordings

When the user asks for a screencast or screen recording, reuse their local setup. Never install a browser, Chromium, Playwright or a second stack on your own.

1. Detect what already runs: a dev server on a known port, `docker compose ps`, `manage.py`, `package.json` scripts, `AGENTS.md`/`CLAUDE.md`/README run notes.
2. If a local setup exists, check it for the seed or demo data the scenario needs (fixtures, a seed command, the relevant rows). If data is missing, add it to that same setup with the repository's own seed command, fixture or `manage.py shell`. Do not start a parallel stack, container or database. Use disposable records and say what you added.
3. If no local setup exists, report that and ask before starting one.
4. Give the user the exact URLs, logins and click path to record it themselves.
5. If the user asks you to record, use computer use or an authorized browser tool when one is available. Otherwise ask which way they prefer (their own screen recorder, a host tool, or a command already on their machine) and then record. Stop and ask if the only option is installing something.

Report the URLs, data you added, and the recording path or the steps handed to the user.

Report the tested viewports, evidence and missing checks. Never claim visual verification from source inspection alone.
