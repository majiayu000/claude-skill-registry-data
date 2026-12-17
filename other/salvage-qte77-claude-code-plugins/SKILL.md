---
name: salvage
description: Salvage idle subagents and background tasks this session started - save their results to the plan or memory, then stop them. Started by hand; Claude does not start it on its own.
compatibility: Designed for Claude Code
disable-model-invocation: true
metadata:
  intended-tools: Read, Write, Edit, Bash
  context: inline
  stability: development
---

# Salvage

For each subagent or background task this session started:

1. Read its result: the completion report, or the tail of its output file. Never read a full
   subagent transcript into context.
2. Save durable findings to the plan or memory, and relay the key ones to the owner.
3. Stop it by its id if it is still running or idle. Never stop tasks this session did not start.

End with a table: task, state, what was saved, stopped (yes/no).
