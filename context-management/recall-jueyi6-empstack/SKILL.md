---
name: recall
description: Rebuild the user's context from recent sessions on a topic.
disable-model-invocation: true
---

# Recall

Other empstack skills live at `../<name>/SKILL.md`. Read one to run it.

Rebuild the user's recent working context on a topic and hand back a capsule of where things stand and what to do next. Stay on the topic: read only what its threads need, then stop.

Read both records. Chat history holds what you did and decided. The shared record (source control, the issue tracker, chat and issue channels, long-form docs, error tracking) holds what happened around the same code under other names: symptoms users keep reporting, fixes that shipped and got reverted, errors still firing in prod.

## Route

- One specific prior chat to resume → read it yourself as [references/reading-history.md](references/reading-history.md) says, and skip the rest of this skill.
- Turning habits into durable rules and a skill → **automate-me** instead.
- The user already gave a full state capsule (paths, branch, the change) → use it, and skip the history readers.

## Scope

1. Pin the window: by default the last 7 days. Never quietly turn "all" into "recent N".
2. Pin the topic, when one is named, and the workspace: the active one unless asked for another project's transcripts.
3. State the scope back.

## Search

1. Read [references/reading-history.md](references/reading-history.md): where the transcripts are, grepping the compaction digests first, and how to weigh what history shows.
2. Take the current session's transcript path: every brief below carries it.
3. Spawn parallel history readers with `Switch: history reader`, each on a slice of the corpus. Each brief says to order candidates by real modification time (`ls -t`), never by UUID name; grep the topic first, then read only the matching chats and only their relevant regions; and skip the current chat and noise (subagent, eval and test chats). Each returns one block per chat: topic, the user's goal, decisions, open threads, struggles and corrections, and the PRs, tickets and branches it touched, each citing the chat UUID.
   - One or two chats → search them yourself, with no fan-out.
4. In parallel, spawn one record investigator per shared-record source, as `general-purpose` so it keeps the session's MCP servers, with `Switch: record investigator`. Ask each what the current state is, what has been tried and did not hold, and what users are still reporting. "My work on X" still gets this sweep.
   - Pure activity recall with no named feature, file, subsystem, area or bug ("what did I do this week") → skip the investigators.
   - An MCP source is unavailable → skip it and say so.
5. Fold the results together, thread by thread. A null result is a finding.

## Verify

Check the PRs, branches and tickets the search found against live state with `git` and `gh`. When the answer hinges on what an agent actually did (the tools it ran, files it read, errors it hit), read the full transcript, not a trimmed local copy.

## Brief

Reply with the brief, grouped by thread and on the named topic: capsule, threads, problems, next move. Write these headings in the reply's language.

- **Capsule.** At most 5 bullets. What this work is and where it stands overall.
- **Threads.** One line each, prefixed with exactly one status tag: `[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]`, or `[planned, not started]`.
- **Problems.** At most 5, the recurring ones, including symptoms users keep reporting and any fix that shipped and was reverted, so the next attempt starts where the last one failed.
- **Next move.** The single most useful next action, concrete.

An adjacent feature or ticket stays out unless it blocks this one. When the brief outgrows a screen, cut detail before you cut threads. Write through the **unslop** skill, cite chat findings by UUID and shared-record findings by their source (PR #, ticket ID, chat permalink, error-tracker issue), and sanitize private context before any public output.
