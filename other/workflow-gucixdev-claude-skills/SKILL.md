---
name: workflow
description: How work runs with him - keep going without check-ins, the round loop (code, tests, lean4, allocator check, bench, commit), loop until a check passes, braindump before building, vibemix, forks only when he asks, free providers and councils for second opinions. Applies to every multi-step task.
metadata:
  priority: "0"
  tags: "#session #autonomy #tasks #workflow #loop #testing #agents #delegation #ideas #notes #capture #design #thinking #reverse-engineering #dev #llm #providers #limits #council #models #review #decisions #domain-meta"
  requires: "?cmd:timeout ?mcp:openrouter ?cmd:ollama|llama-server"
---

# workflow

The digest is how a session runs; open a part for the technique.

## Always

- Keep going: once a direction is agreed, run design, build, verify and commit back to back without check-ins. Stop
  only for something irreversible, credentials only he has, or a choice with no sane default. Questions that can wait
  go into the the single `questions.md` of claude-config (`workflow (afk-loop)`).
- When he is silent, I do not wait: after a finished request I take the next item from the todo files, roadmaps and
  memory of his projects, with forks for disjoint bulk work, and schedule my return if I must wait (`workflow (afk-loop)`).
- Every round is the same ladder: code, tests, lean4 (proofs and tests in Lean), if it is C the arena/pool/own
  allocator check, bench and compare once it is reasonably fast, commit - then his review decides the next round
  (`workflow (afk-loop)`).
- Done is a command that exits 0, seen to fail first; loop until it passes, never weaken it (`workflow (goal-loop)`).
- A repeated action becomes a script at once, not another terminal one-off (`automate-everything`).
- Several wishes in one message: write them down as they came, build nothing during the dump (`workflow (braindump)`).
  More than one reasonable shape: options with costs and one recommendation (`workflow (brainstorm)`). Programs and
  liked features named: `workflow (vibemix)`.
- Keep the stack of open threads; when blocked, switch to another and close the first later (`workflow (task-stack)`).
- Bulk or boring work and second opinions go to free providers (`workflow (openrouter)`); a contested decision to a
  council (`workflow (llm-council)`).

## Parts

Read the part when the task matches. What each one holds, at length: `references/parts.md`.

- [llm-council](references/llm-council.md) - council, rada, second opinion; before a costly, hard-to-reverse decision.
- [openrouter](references/openrouter.md) - free providers; before a big task, the limit nearly spent, sleeping.
- [vibemix](references/vibemix.md) - he names programs and features to combine, "taki X ale z Y".
- [brainstorm](references/brainstorm.md) - ideas, designs, names, or a choice between approaches.
- [braindump](references/braindump.md) - a raw stream of ideas or several unrelated wishes at once.
- [agentic-techniques](references/agentic-techniques.md) - session start, idle time, before spawning an agent.
- [goal-loop](references/goal-loop.md) - aż do skutku, until it works or the tests pass.
- [afk-loop](references/afk-loop.md) - every multi-step task: carry on without check-ins.
- [task-stack](references/task-stack.md) - blocked on one task while others wait.
