---
name: silent-run
description: chat rules during /loop, /mini-loop and /orchestrate-multi-pr-work
disable-model-invocation: true
---

keep chat for what needs the user. the user follows the run through the PR and the orchestration status file

- chat includes codex commentary, claude text between tool calls, final answers and `wrap_up` recaps
- send only the chat messages named by the calling skill. otherwise use tool calls without a recap
- log rounds, dispatches, waits, sub-agent results, checks, pushes and triage in the status file or loop directory
- put progress in tool-call descriptions
- record sub-agent reports and task results, then continue
- ask each question once and keep working on independent tasks
- if claude requires text to end a turn, use only the line the calling skill specifies
