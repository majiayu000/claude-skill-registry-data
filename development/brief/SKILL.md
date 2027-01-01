---
name: brief
description: "Write a self-contained seven-field team BRIEF for another agent when the user invokes /brief."
disable-model-invocation: true
argument-hint: "<advisor|builder|playtester|copywriter|dispatcher> <what you want done>"
---

Write a handoff for this request: $ARGUMENTS

Read `~/.agents/skills/team-charter/SKILL.md` under the user's home directory. Use its seven fields in order. Check the relevant files and repository instructions for real paths, acceptance checks and delivery limits. Write for a recipient without history or local skills. Include the role's constraints, protect `.env*` and mark unverified context explicitly.

Only draft the handoff. Do not perform the task, edit or dispatch. Return just the completed BRIEF in one fenced code block.
