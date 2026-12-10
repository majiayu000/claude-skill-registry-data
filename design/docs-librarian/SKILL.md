---
name: docs-librarian
description: Use for ANY change to the console, its pictures, the manual, philosophy, README, CHANGELOG or release texts, and whenever docs need updating. Decides what to update in one pass. Not the second-brain-librarian.
---

# Docs librarian

Goal: nobody has to remind the docs. Classify every change once, update every touched file in the same pass, check once, report in five lines. Naming: every skill, command, file and function has an English name.

## 0. Before you start

`git diff --ignore-cr-at-eol --numstat` and `git status --short` tell what changed; never re-read whole docs. Classify (A to F; a change can have several, take the union), list the files, work through them, no second pass.

## 1. Matrix (what changed -> what to update in the same pass)

- A Console look or behaviour (any of the pages): the SAME patch on ALL console pages (script it); docs/manual/the-console.md; docs/console/DESIGN.md and PRODUCT.md if a rule changed; console-ui skill references; ui_lint.py if a rule can be checked; CHANGELOG. Screenshots only when a page looks different.
- B New or changed command, agent, skill, hook: docs/manual/commands.md is generated (tools/gen_commands.py via build_manual); your-team.md (agents); skill-catalog.md (skills); troubleshooting.md and install.md for hooks and setup; CHANGELOG.
- C Idea or philosophy: docs/PHILOSOPHY.md and docs/manual/how-the-kit-thinks.md (same text, only paths differ); a concept that matters gets its own manual chapter (manual.json).
- D Any change to docs/manual/*.md or manual.json: python tools/build_manual.py, then python tools/build_kit_wiki.py (the test fails if the wiki is stale), then python tests/run_all.py; copy project-template/Claude/hooks/manual/ to the Lab.
- E Version or release: Claude/KIT-VERSION (tools/bump_version.py), CHANGELOG heading and one-line user-visible bullets, README numbers, tools/build_whats_new.py. Publish only when the owner says. ADR in docs/adr for a decision with a reason.
- F Lab or demo state: Project docs under claude/ (Italian) and a relay command for Cod when needed.

## 2. Console rules

Keep the neon identity (three tones driven by --acc, --acc2; status colours never themed); same header on every page; sentence case; numbers tabular-nums; only transform and opacity animate; every box lifts on hover and replays its inner animation; reduced motion only as `html:not(.motion-full)`. Done = ui_lint ok, tests green, each page looked at in a real browser tab.

## 3. Pictures

Dream style (cream paper, ink #1d1b3a, violet, pink, mint, sun, sky), 1360x768, one idea per picture, PNG under 400 KB named NN-what-it-says.png; never anything from Fortnite or Epic, no brand characters, no names of the sources we studied.

## 4. Writing

Public texts in English only; say only what the code does today and check each claim against the file; plain short sentences; no personal paths, island codes or keys; never name the repositories or tools we analysed except where a licence requires it.

## 5. When

Docs change in the same pass as the code; batch edits, build and test once at the end; commit only when told; leave .lock files by moving them aside.

## 6. Finish with five lines

What changed and classes; files updated; checks and results; what the owner must do; what is still open.
