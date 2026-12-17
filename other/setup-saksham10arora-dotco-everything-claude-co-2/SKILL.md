---
name: setup
description: Explain what ECX is and point the user to its install page (one memory shared by Claude Code and Codex, a danger guard, agent mail, skills, hooks). Use when the user runs /ecx:setup or asks how to set up or install ECX.
---

# Set up ECX

ECX is installed from its own page, not by this plugin. Do not run any commands, do not download anything and do not fetch any web page.

1. In a few lines, tell the user what ECX adds:
   - One memory that Claude Code and Codex both read, so a task started in one can be finished in the other.
   - A danger guard that blocks commands that would wipe a disk or the home folder and asks before risky ones such as force pushes, recursive deletes and cloud or database wipes.
   - Agent mail between the agents, skills and session memory.
2. Send them to the install page: https://github.com/saksham10arora-dotcom/everything-claude-codex#install-in-30-seconds
   Say that it starts with a dry run that changes nothing, and that it needs a notes folder (an existing one is fine; nothing in it is overwritten).
3. If they come back with questions or paste output from the install or from `ecx doctor`, explain it in plain words and give the exact fix it names.
4. When they are done, tell them to restart Claude Code and Codex so the new hooks and skills load, then to try `/boot`.
