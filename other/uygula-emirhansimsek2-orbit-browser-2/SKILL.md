---
name: uygula
description: Implement docs/handoff/TASK.md and write docs/handoff/REPORT.md (Implementer role). Use only when the user types /uygula.
argument-hint: [extra notes]
disable-model-invocation: true
---
Act as the **Implementer** of the Handoff protocol in `AGENTS.md`.
Do `docs/handoff/TASK.md`; any text the user typed after the command is an extra note and overrides everything below.
If `TASK.md` ends with a `## Review findings` section, the rest is already done. Judge each finding; never accept blindly:
- Apply the ones you agree with. Reject the others with concrete evidence (code, test, file:line), not opinion.
- Rejecting a `[must]` finding needs the user's OK: ask before skipping it.
- A `(2nd round)` finding you still reject: put both views in the report's Özet for the user to decide.
- In the new report, list every finding under `Changed` as `N applied` or `N rejected — <evidence>`, then delete the
  section from `TASK.md`.
Run the checks `AGENTS.md` and the task require, then overwrite `docs/handoff/REPORT.md` in the format `AGENTS.md` gives.
Commit, push and deploy only as the Autonomy level in `AGENTS.md` allows; commits that `TASK.md` asks for are fine. Reply in Turkish with the report's Özet.
