---
name: gorev
description: Plan a task into docs/handoff/TASK.md (Planner role). Use only when the user types /gorev.
argument-hint: <what to plan>
disable-model-invocation: true
---
Act as the **Planner** of the Handoff protocol in `AGENTS.md`.
The request is the text the user typed after the command; if there is none, ask for it.
Overwrite `docs/handoff/TASK.md` in the format `AGENTS.md` gives. Write no code.
Reply in Turkish with a 2–3 line summary of the plan.
