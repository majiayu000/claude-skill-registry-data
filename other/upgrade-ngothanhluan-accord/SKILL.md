---
name: accord-upgrade
description: Use when the owner asks to upgrade accord or the dashboard says a newer version is out. Moves the repository's version pin to the latest release in a pull request.
license: MIT
argument-hint: "[no arguments]"
kind: skill
loads: [accord/upgrade.md, accord/worktree.md, shared/ask.md]
---

`/accord-upgrade` upgrades accord, and `/accord` loads it for a request to upgrade accord. Follow `./upgrade.md`: it takes the command from the first line of a fresh `accord dashboard` run, and the lines `accord worktree clean` prints are read as `./worktree.md` says.

## Rules

- Anything touching intent, a veto, an acceptance criterion, or a public
  interface stops the run and asks the owner. Read `./ask.md` before any
  question to the owner.
- The two files `./worktree.md` names are not part of this skill, and neither step applies to an upgrade.
