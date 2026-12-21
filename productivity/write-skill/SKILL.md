---
name: write-skill
description: Create, improve or trim an agent skill so that it triggers at the right time and changes what the agent does. Use when the user wants a new skill, a repeated workflow captured, or an existing skill that is too long, never used or used at the wrong time.
metadata:
  stage: learn
---

# Write a skill

When in doubt, delete. Keep only prose that changes a decision.

## First, is it a skill?

| It is | Put it in |
| --- | --- |
| Something that can fail automatically | A type, lint rule, test or script (`correct`) |
| True for every task in one project | The project's `AGENTS.md`, in one line |
| A fact about one project | `.agents/project.md` |
| Steps for one kind of task | A skill |

Write one after the same need appears twice, not before.

## Steps

1. **Collect two real cases,** including one that went wrong. They are your test.
2. **Look for an existing skill** to extend. Two skills with the same trigger compete.
3. **Write the description** first. It is the only part an agent sees before choosing: what it
   does, then "Use when" with words users really say. 50 to 500 characters.
4. **Write the body** from [assets/SKILL.md](assets/SKILL.md). Commands, not essays. Say what
   to do and when to stop. Give a reason only when the rule is confusing without one.
5. **Move detail** into `references/`, templates into `assets/`, and repeatable work into
   `scripts/`. Keep `SKILL.md` under 200 lines.
6. **Stay tool-neutral.** No model names or tool-only fields. Differences belong in the tool
   pages of `start`.
7. **Choose who can start it.** Skills that commit, publish or spend a lot run only when called:
   set `disable-model-invocation: true`, and add `agents/openai.yaml` for Codex.
8. **Test it** on the two cases in a fresh session. Compare with the same task without the skill.
   No difference means it does not earn its place.

Project skills live in `.agents/skills/<name>/`, with a pointer in `.claude/skills/<name>/`
for Claude Code. In the sstack repository, also run `node scripts/check.mjs --write`.
