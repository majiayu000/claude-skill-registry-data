---
name: leo-handoff
description: Compact the current conversation into a handoff document for another agent to pick up.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

# Handoff

**Adapted from:** MattPocock `handoff` (MIT, https://github.com/mattpocock/skills) and pstack `pause-safely` and `session-pickup` (MIT, https://github.com/backnotprop/pstack).

**Adapter:** read `.agents/leo.md` first; if it is missing, run `leo-setup`.

Write a handoff document summarising the conversation so a fresh agent can continue. Save it to `<plans>/handoff-<YYYY-MM-DD>.md`, where `<plans>` is the `plans` path from `.agents/leo.md` and the date is today's; if that file exists, add a numeric suffix (`-2`, `-3`) rather than overwrite it.

- Start with the date and time. Every claim in it may be stale: the next agent re-checks branches, PRs and issues before acting on them.
- Include a "suggested skills" section naming the skills the next agent should call the Skill tool for.
- Reference specs, plans, ADRs, issues, commits, and diffs by path or URL instead of duplicating them.
- Redact sensitive information such as API keys, passwords, and personally identifiable information.
- If the user passed arguments, treat them as what the next session will focus on and tailor the document to it.

## Pause

Pause only when the user asks. "Keep going", "going to bed, keep going", and "don't stop" are not pauses.

1. Stop at a safe boundary: finish the current step or back out of it, never mid-edit in a broken state. Start nothing new and stop any delegated work you started.
2. Take no irreversible action to pause: no push, and no PR that was not already out.
3. Commit uncommitted edits as one `wip:` commit on the current branch. If the tree is broken, say so in one line of the commit body.
4. Write the handoff document: intent, progress and what is verified, current state, next steps, key files, and gotchas.

Reply with where you stopped, the commit you made, whether the tree is clean, and the first action on resume.

## Pick up

1. Find the trail: the handoff document, the task workspace, the branch, and `git log` against the base.
2. Rebuild the state from it (branch, worktree, what landed, open gates, decisions made). The trail is authoritative; do not re-derive it.
3. Compare done with pending and name the resume point. Do not redo finished work or rerun a finished repro.
4. Route the remaining work to its `leo-mode` flow or skill.
5. Verify every inherited claim against the real artifact before relying on it. A prior self-report is not proof.
