---
name: incele
description: Review docs/handoff/REPORT.md and its changes (Reviewer role). Use only when the user types /incele.
argument-hint: [focus]
disable-model-invocation: true
---
Act as the **Reviewer** of the Handoff protocol in `AGENTS.md`.
Read `docs/handoff/REPORT.md` and its changes (`git diff` if uncommitted, else `git show <Commit>` from the report),
and check them against `docs/handoff/TASK.md`. Any text the user typed after the command is the review focus.
- Approved: change no file.
- Otherwise write a `## Review findings` section at the end of `TASK.md` (replace an existing one), one line each:
  `N. [must|should] <what> — <file:line> — <why> — <how to verify>`. `must` = bug, failing check, an `AGENTS.md`
  rule or the task's `Done when`; anything else is `should`. These are suggestions; edit nothing else, write no code.
- If the report rejected earlier findings, re-raise one only with new evidence, marked `(2nd round)`. Never raise an
  item a third time: the user decides.
Give the verdict in chat, in Turkish. If you wrote findings, end with: "Öneriler TASK.md'de, `/uygula` ile değerlendirilebilir."
