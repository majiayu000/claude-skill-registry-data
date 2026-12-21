---
name: close-session
description: Closes a work session so the next one does not start blind. Use when the owner signs off ("done for today", "thanks, see you tomorrow", "let's wrap up") or asks for a handoff. Not when the message also asks for more work. It first only looks, and writes nothing without the owner's yes.
argument-hint: "[full]"
allowed-tools: Bash(node "${CLAUDE_PLUGIN_ROOT}/scripts/session-state.mjs")
---

Close the session. Argument: $ARGUMENTS

If the message that triggered this also asks for more work ("thanks, now also fix X"), do not close: do the work.

## Rules

- **Nothing is written, changed, deleted, committed or pushed without the owner's yes.** Show each change first. "No" writes
  nothing. Change only the lines needed; never rewrite a whole file.
- Read a document before claiming what it says or proposing a change to it. Never close something the owner left open, and
  never rename their ideas. You propose; the owner decides.
- No secrets, personal details or unfixed security facts in tracked files. Those go in `*.local.md` files, and only after
  `git check-ignore <file>` shows Git ignores them.
- Lead with what needs the owner's attention; then give every fact that matters.

## Part 1: look (always; read-only)

1. Run `node "${CLAUDE_PLUGIN_ROOT}/scripts/session-state.mjs"`.
2. From this chat, list what was called done. For each, say what proved it (a test or command output). Without proof it is
   **unverified**, not done.
3. Reply with: branch, uncommitted and unpushed work, done and unverified, anything the script found (leftovers,
   debug lines, a possible key: that one first).
4. Say whether a new chat needs a handoff note or the owner can simply resume:
   - same task, same computer, chat still healthy: suggest `/rename <task>` now and `claude --resume <task>` later;
   - compacted two or three times, context nearly full, corrected mistakes repeating, another computer, days away, or a new
     task: write the handoff note.
5. Ask one question: **"Did this session change the project's rules or state (a decision, a rule, a risk opened or closed, a
   blocker)?"** and propose what to save. Ask even if you think the answer is nothing.

Stop here unless the owner says yes, or the argument is `full`.

## Part 2: save (each item only with a yes)

Templates are in `${CLAUDE_PLUGIN_ROOT}/templates/session/`. Create a missing file from its template (the method log's
template is `METHOD-LOG.md`; in the project the file is `METHOD-LOG.local.md`).

**Local or tracked, asked once.** Before writing the handoff note, deltas or session row, run
`node "${CLAUDE_PLUGIN_ROOT}/scripts/settings.mjs" get session-notes`. If it says `not set`, ask with the question tool:
**keep the session notes on this computer (recommended, listed first), or commit them to the repository?** Save the answer
with `settings.mjs set session-notes local --apply` (or `tracked`). If it lists files that are already committed, ask
separately before running the `git rm --cached` command it prints. It can be changed later with `/catkit:settings`.

1. **Handoff note** `docs/dev/HANDOFF.md`: replace the whole note each time, from the template, with the header values the
   script printed. The next step comes first. Decisions carry the rejected option and why. Point to files; do not copy them.
   Anything private goes to `docs/dev/HANDOFF.local.md`. Then run
   `node "${CLAUDE_PLUGIN_ROOT}/scripts/check-handoff.mjs"` and fix what it reports. Say that a tracked note reaches another
   computer only after it is committed and pushed, and a local one never leaves this computer.
2. **Project records:** propose, as small diffs, the changes the session calls for: the plan's current status, a decision
   entry, the list of tools used, follow-ups, the status of a risk, a diagram that went stale.
3. **Deltas** `docs/dev/DELTAS.md` (security ones in `DELTAS.local.md`): for decisions, corrected facts, new things and
   sources read that no document holds yet. Each row says which document must change, direction (up: feeds a higher
   reference; down: pushes a rule lower), urgency (immediate: security, legal, cost, core rule; otherwise routine), status,
   applied "no". Never leave the document empty: ask. Write it so it can be understood in a month without this chat.
4. **Method log** `docs/dev/METHOD-LOG.local.md`: only the owner's corrections, rules they declared, and repeats of a known
   failure. A rule that relapsed twice gets a proposal for a hook, test or check.
5. **Session row** in `docs/dev/SESSIONS.md`: date, title, type, branch, one-line summary, whether it left deltas.
6. **Follow-ups for the owner:** they choose which tasks to record.
7. **Commit message:** if files are uncommitted, draft one in the project's format and list the files to stage (never a local
   session note). Do not commit.

## Last message

Six lines: done / not done / unverified / waiting on the owner / risks / where the handoff is. Then a first message the owner
can paste into the next chat.
