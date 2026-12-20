---
name: jane-street-gate
description: The last gate before any new strategy goes to paper, built on Jane Street's own tutor skill (janestreet/agent_skills, socratic-tutor), which Jane Street says it exported from its internal repository. Use when a strategy is about to be approved, when the user says "approve", "go paper" or "quiz me", or wants to understand a strategy before trusting it. Quizzes the user one question at a time until they can explain it on their own.
---

# Jane Street gate

**Runs on:** [janestreet/agent_skills](https://github.com/janestreet/agent_skills) (MIT). One skill inside: `socratic-tutor`.

> "These skills are exported from our internal repository, where we use them day to day"
> Jane Street, README of janestreet/agent_skills

Nobody on this desk trades what they can't explain. This skill makes sure of it.

## Setup

```bash
git clone https://github.com/janestreet/agent_skills
cp -r agent_skills/socratic-tutor ~/.claude/skills/socratic-tutor
```

No Claude Code? Read `agent_skills/socratic-tutor/SKILL.md` and follow it exactly.

## Run

1. Take the strategy waiting in `desk/cleared/`, or the one the user names.
2. Build the skill map `socratic-tutor` asks for, with 4 to 10 subskills of this strategy. Start from these and adapt:
   - what the edge is and why it should exist
   - when it loses money
   - how the size is set and where the stop is
   - what the costs are (fees, spread, slippage)
   - how it was tested on data it never saw
   - what would make you switch it off
3. Diagnostic first, then one question at a time, exactly as `socratic-tutor` says (levels 0 to 5). Print the ASCII map after every level change.
4. The strategy passes when every subskill reaches level **[4]** (on socratic-tutor's scale, 4 means the user can do it on their own).
5. Save the final map to `desk/gate/<strategy>.md`.
6. Passed: tell `head-of-desk` **CLEARED FOR PAPER**. Not passed: the strategy keeps waiting, and the brief names the weakest subskill.

## Rules

- Never answer for the user and never accept "I get it" as an answer.
- No gate, no paper. No exceptions for "small" strategies.
