---
name: mnc-skill-smith
description: 'Write a new skill from work the agent keeps repeating, save it under the right department, and test that it triggers. Use when the same job has been done by hand three times, or the user asks to turn a workflow into a skill.'
---

# Turn repeated work into a skill

> Department: **Procurement** · Phase: `learn` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

The company grows its own skills from real use, not from guesses.

## When

- `.mnc/events.jsonl` or the chat shows the same multi-step job done 3 or more times, or
- the user asks for it.

## Procedure

1. Collect two or three real examples of the job: the commands, the files, what went wrong.
2. Pick the department and a name: `mnc-x-<short-name>` for skills the user's company wrote (the `x` keeps them apart from the core set).
3. Write `SKILL.md`:
   - frontmatter: `name` (64 characters at most, same as the folder) and `description` (1024 at most) that says what it does, when to use it, and when not to;
   - a numbered procedure with real commands from the examples;
   - the evidence it leaves and a `mnc event` line.
   Keep it under about 150 lines. Weaker models follow short numbered steps best.
4. Save it to `~/.mnc/vendor/<department>/<name>/SKILL.md` and link it: `mnc vendor link <name> --dept <department>`. This records it in the lockfile and ledger with kind `authored`.
5. Test the trigger: in a new session, ask for the job in plain words and check the skill opens. Ask for something nearby and check it stays closed. Write the result to `.mnc/evidence/evals.md`.
6. Tell the user the skill exists, what it does, and how to remove it.

## Rules

- Never copy someone else's skill text without its license allowing it; credit the source in the skill.
- One job per skill.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event procurement learn "skill written"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
