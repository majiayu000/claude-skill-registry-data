---
name: recall
description: "Reconstruct your recent working context from your own chat history, live state, and the shared record (user reports, prior fixes, incidents), then hand back a tight current-state brief. Use for 'recall my work on X', 'catch me up', 'what have I been working on', 'where did I leave off', before starting or resuming work."
disable-model-invocation: true
---

# Recall

Rebuild the person's recent working context and return a tight brief of current state and the next move. Read only what in-scope threads need.

Context spans two records: chat history (`search` and `open` over earlier conversations for decisions and intent) and the shared record (source control, issue tracker, chat/issue channels, long-form docs, and error tracking for user reports, reverted fixes, and production errors).

1. **Classify, then route.** Resuming one prior chat is [`session-pickup`](../follow-playbook/playbooks/session-pickup.md). Capturing habits into a skill is [`automate-me`](../automate-me/SKILL.md). If the person already gave a full state capsule (paths, branch, change), skip mining.
2. **Lock the scope.** Pin the window (default last 7 days for "recent"), topic if named, and workspace (active workspace only unless asked). State the scope back; never silently turn "all" into "recent N".
3. **Fan out across chat history.** Spawn parallel fast subagents across slices of the corpus (skip for 1-2 chats), picking tiers per [`follow-playbook`](../follow-playbook/SKILL.md). Order candidates by modification time, never UUID; `search` the topic first, `open` only relevant regions, and skip the current chat plus subagent/eval/test noise. Each returns per chat: topic, the person's goal, decisions, open threads, corrections, and artifacts (PRs, tickets, branches) citing the chat UUID.
4. **Sweep the shared record.** Whenever the topic names a feature, file, subsystem, area, or bug, spawn one investigator subagent per source in parallel with step 3 asking for current state, failed/reverted attempts, and ongoing user reports. Null results count; skip unavailable MCPs and say so. Skip step 4 only for pure activity recall with no named target.
5. **Verify against live state.** Check surfaced PRs, branches, and tickets with `git` and `gh`. Read full transcripts when exact tool calls, files read, or errors matter.
6. **Write the brief** grouped by thread and filtered strictly to the named topic.

## Output contract

Lead with Capsule, then Threads, then Problems, then Next move:

- **Capsule.** At most 5 bullets on what the work is and where it stands.
- **Threads.** One line each prefixed with one tag: `[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]`, or `[planned, not started]`.
- **Problems.** At most 5 recurring issues, including ongoing user symptoms and reverted fixes.
- **Next move.** One concrete next action.

Keep adjacent unrelated work out. If Capsule + Threads exceed a screen, trim detail before dropping threads. Run the brief through [`unslop`](../unslop/SKILL.md), cite chat UUIDs and shared-record IDs/permalinks, and sanitize private context before any public output.

**Reply:** the brief matching the contract above.
