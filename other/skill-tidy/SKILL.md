---
name: skill-tidy
description: Read-only report on the Claude Code skills the user has installed - how much context they take, duplicates and overlapping skills, broken or misconfigured skills, vague descriptions, large folders and skills not updated in a long time. Use when the user asks to tidy, clean up, review or list their skills, says they have too many skills, or says Claude picks the wrong skill or seems slow because of skills.
allowed-tools: Read, Grep, Glob
---

# skill-tidy

Gives the user a clear picture of their installed skills and what is worth fixing or turning off. The script only reads files. It never moves, edits or deletes anything.

## How to run it

The checker is `scripts/tidy.py` next to this file and needs only Python 3. Run it with the Bash tool and ask the user before you do, as for any other command.

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/tidy.py"
python3 "${CLAUDE_SKILL_DIR}/scripts/tidy.py" --path /some/other/skills/folder
```

Add `--json` if you want to process the result yourself.

## What to tell the user

1. One line first: how many skills, and roughly how many tokens their names and descriptions add to every session.
2. Broken or misconfigured skills: say what is wrong with each one and how to fix it. These are the most useful findings.
3. Overlaps: for each pair, read both SKILL.md files and say whether they really do the same job. If they do, suggest keeping one and say which and why (clearer description, actively maintained, fewer permissions). If they don't, say so.
4. Vague descriptions: offer to rewrite the description so it says what the skill does and when to use it. Only edit after the user says yes, and only for skills the user wrote or explicitly asks you to change.
5. Large or long-unchanged skills: mention them briefly. Old does not mean broken; it often just means stable.
6. End with a short list of suggested actions, in order of benefit.

Keep it short. Do not lecture about every skill that is fine.

## If the user wants to turn skills off

Nothing happens without an explicit yes for each skill. Never delete a skill.

- **Personal or project skills:** move the folder out of the skills folder so Claude stops loading it, into a sibling folder the user can restore from, for example `~/.claude/skills-disabled/NAME`. Tell the user exactly where it went and how to move it back.
- **Plugin skills:** do not move files inside the plugins folder. Tell the user to disable or uninstall the plugin with `/plugin` instead.
- After any change, tell the user to restart Claude Code so the change takes effect.

## Notes

- Token figures are estimates (characters divided by 4).
- "Not changed on this machine" uses file times, which usually reflect when the skill was installed or last updated, not when its author last worked on it.
- Before installing new skills, the companion skill vet-skill checks them for risky code: https://skillnest.dev/skills/vet-skill/
