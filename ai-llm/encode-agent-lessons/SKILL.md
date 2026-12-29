---
name: encode-agent-lessons
description: Use when the same agent mistake keeps recurring (wrong dates, duplicate adds, invented facts, skipped verify) and you need to fix the environment instead of re-prompting.
why: A correction that keeps coming back means the setup still allows the mistake, so a check that fails is more reliable than another reminder.
source: https://github.com/cursor/plugins/tree/main/pstack
license: MIT
---
# Encode agent lessons

Adapted from Lauren Tan's pstack `/correct` skill and the principle encode-lessons-in-structure. Stop micromanaging. Change what shapes the agent.

## When

You or the user have corrected the same failure class at least twice in recent work, or a postmortem names a repeatable miss.

## Steps

1. **Name the mistake class** in one sentence (for example, "stale autocomplete city reused on Add trip").
2. **Census evidence**: transcripts, pull requests, screenshots, or notes that show the pattern. No invented counts.
3. **Pick the highest lever that works**, in order:
   - Architecture or data shape, so the bad state cannot be represented
   - Types, lint, CI, or a verify skill that fails closed
   - A skill or playbook step with an explicit check
   - A routine healthcheck
   - Docs last
4. **Write the enforcement**: update or create a skill with a concrete gate (for example, "wait for autocomplete refresh; confirm city field before Add"), or a verify step that would have caught it.
5. **Pair the rule with its enforcement** in a short table in the skill or a notes log so the next run can audit it.
6. **Do not** add longer admonitions in the agent description alone. Prefer a check that fails when the mistake happens.
7. Tell the user what changed in one or two sentences, and name the skill you changed.

## Anti-jobs

Do not rotate passwords, send mail, or merge pull requests as part of this skill. Do not create a new bot for a one-off lesson.
