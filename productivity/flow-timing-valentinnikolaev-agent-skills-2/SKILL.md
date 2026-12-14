---
name: flow-timing
description: Log task stages with real clock times in an append-only timing.log, then total minutes by work, user wait and blocked time. Not estimates, worklog submission or time reconstructed from memory.
---

# Flow Timing

Measure the time a task actually took by writing each stage boundary when it happens. Never reconstruct a stage from memory or invent a time.

## Choose the log

Use the folder the user or project names. Otherwise use `tasks/<task-id>` under `$AGENT_FLOW_HOME` when that variable is set, else under `~/.agent-flow` (the script expands a leading `~`, so the path may be passed quoted), where the task id is the ticket, branch or short name the user gave, with any `/`, `\` and `..` replaced by `-`. Ask once when no identifier exists. Do not write the log into a repository unless the user names it.

Pass the absolute path of the task folder. `start` creates a missing folder only for an absolute path (after `~` expansion) or with `--create`; a missing relative path is refused, because it would create a stray folder in the current directory. `end`, `open` and `summary` never create a folder or a log: when either is missing they refuse and print the resolved absolute path. Fix the path instead of adding `--create`.

Replace `<skill-dir>` with this skill's folder (the one holding `SKILL.md`). Every command takes the task folder first, and `start` and `end` print the line they wrote:

```text
python -I "<skill-dir>/scripts/flow_log.py" "<task folder>" <command> ...
```

## Record stages

1. At the start of a stage run `start --session <name> --stage <stage> --type <work|user|blocked>`. Use one stable session name per agent or person, and a short stage name that says what happens.
2. When the stage ends run `end --stage <stage>`. It closes the newest open stage of that name and takes the session and type from the `start` line. Pass `--type` to count the stage under a different type, and `--session` when different sessions have the same stage open.
3. Run `open` before starting a stage in a resumed task, and close or explain every stage it lists. In a new task there is no log yet, so `open` refuses until the first `start`.
4. Use `user` for time spent waiting for the user's answer or approval, `blocked` for waiting on a system or a person outside the session, and `work` for everything else. Close a stage paused for newer work with `end` and `start` it again on resume.

A refusal from `end` (no open stage, or several) is a correction to make, not an error to bypass. Do not edit or delete lines. Append a corrected stage instead and say so in the summary.

## Report

Run `summary` and report its figures as printed: the span, minutes by type, by session and by stage (every stage is listed), and any stage still open. State which open stages are unclosed and that their time is not counted. Do not add estimates, round differently, or compare with a worklog unless asked.

Read [the log format](references/log-format.md) when a line is malformed, a log comes from another tool, or a person edits the file.

## Boundaries

- Do not submit time to Jira, a tracker or a payroll system. Give the totals and let the user submit them.
- Do not infer stage times from file timestamps, commits or chat history. Missing stages stay missing.
- Keep the log private. It names stages and sessions, not task content, so avoid secrets and customer data in stage names.
