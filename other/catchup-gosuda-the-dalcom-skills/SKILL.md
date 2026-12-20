---
name: catchup
description: 'Use when the human returns after a gap, cannot follow the project, asks what happened, wants to recover prior session work and current status before resuming, or wants a visual HTML recap page. Not for onboarding: use onboard. Not for handoff: use handoff.'
---

# Catchup

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Returning to a project or resuming an earlier session means the mental model is stale and the details have moved on. This skill rebuilds it in three modes:

- `Briefing` (default): read-only chat briefing of what changed since the human last touched the project.
- `Session recovery`: read-only recovery of an earlier session's transcript or state file verified against the live tree, returning a capsule, `session_id`, `records`, `problems`, `next_move`, and `divergences`.
- `Visual`: writes one self-contained HTML recap page to `<project-root>/diagrams/project-recap.html` and opens it.

The project working directory (inferred from the current repository when not supplied) locates everything. `Visual` takes an optional branch name (defaulting to current branch or `HEAD`). `Session recovery` takes a session ID or session directory path plus an optional scope hint (file, module, or task tag; omit for the whole session).

## Briefing: what changed while you were away

Work through these in order:

1. Anchor on the human's last touch (their last message, judgment, or commit, inferred from session history or the most recent commit when not supplied). State the scope back before reading further: last-touch point, topic, and workspace, where workspace defaults to the active project and never crosses to another workspace unasked, and the window starts at the last touch. Keep only the delta after that point.
2. Read only live state in that scope: recent file mtimes, git log and diffs, plan and state docs, task boards, and session or memory notes. Never brief from conversation memory alone. When recent chats hold the story, fan out across them: order candidates by modification time, never by name; grep the topic first and read only matching chats and their relevant regions; skip the current chat and obvious noise; take back one block per chat (topic, goal, decisions, open threads, struggles and corrections, artifacts with source). For one or two chats, search directly. When the request names a feature, file, subsystem, area, or bug, sweep the shared record for it in parallel (issue tracker, chat and issue channels, long-form docs, error tracking); null results are findings; skip an unavailable source and say so. Skip both only for pure activity recall with no named target, where history and live state are the whole answer.
3. Compose in decision order: `Needs you` (decisions only the human can give, self-contained without opening another file), `Changed while you were away` (outcomes, not process), and `New words` (terms coined or repurposed since their last touch, one line each with location).
4. Gloss every project-specific term inline in plain language on first use, even when a glossary section follows.
5. Keep the default to one screen or less, ending with drill-down offers per section.
6. Cold-read before sending: confirm zero pre-gap assumptions, every coined term glossed, every `Needs you` item self-contained, and every claim traced to a file, commit, or artifact path.

If git history, plan docs, and task artifacts are unreadable, report the project state as unreadable and name what was checked rather than fabricating. If the last-touch point cannot be identified, state the assumption used (such as the most recent commit) and proceed. Drop or explicitly mark any claim lacking a source as unverified.

## Session recovery: check prior work against the live tree

This mode mutates nothing (`no file edits, no VCS moves, no credentials, no remote writes`).

1. Locate the session's state file or transcript first. Return `session-not-found` with the identifier and stop if absent; return `transcript-parse-failure` with the parse error and stop if unparseable; return `no-recoverable-state` if it parses with no identifiable work.
2. Mine the transcript for discrete work records (completed actions, emitted artifacts, tool results, and navigation events with outcomes), narrowed by the scope hint if supplied.
3. Check every record against the live tree by reading each named file and version-controlled target, and check named PRs, branches, and tickets with git and the remote CLI. When the answer hinges on what the agent did (tools run, files read, errors hit), read the full transcript, not a trimmed copy. Cite each record by its source. Flag any mismatch as a `divergence` on the record; keep divergences visible even when some records verify cleanly. Sanitize private context before reporting.
4. Lead with a capsule of at most 5 bullets stating what the work is and where it stands. Tag each record `completed`, `in-progress`, `blocked`, or `diverged`, and note each thread's live status (merged, open PR, in flight branch, verified uncommitted, reverted, or planned). Name recurring problems (at most 5), including symptoms that keep returning and fixes that shipped and were reverted. Then select one concrete `next_move`: the highest-priority actionable item from `in-progress` and `blocked` records that is not stuck behind an unresolved divergence.

## Visual: a page that rebuilds the mental model

1. Confirm the project root exists and is readable; otherwise stop and report.
2. Detect VCS type (`git` or `hg`) and read the current branch name.
3. Walk the tree and gather all 8 sections: project name and branch, config files, source entry points, one-level module structure, dependency declarations and key packages, test files and layout, documentation (`README`, `CONTRIBUTING`, `docs/`), and build/deploy scripts or CI configs.
4. Render a self-contained single-file HTML page with inline CSS and zero external resources, keeping all 8 sections present (`not detected` when empty).
5. Write to `<project-root>/diagrams/project-recap.html` (creating `diagrams/` if needed) and open it in the default viewer.

If no project files exist, report that rather than writing a placeholder. On write failure, stop without opening; on open failure, leave the written file on disk and report the open failure honestly.

## What you hand back

- `Briefing`: screen-length decision-order briefing (`Needs you`, `Changed while you were away`, `New words`) with traced sources, inline glosses, and drill-down offers.
- `Session recovery`: capsule, `session_id`, `records` (action, outcome, status, divergence note), `problems`, `next_move`, and `divergences` in order.
- `Visual`: `<project-root>/diagrams/project-recap.html` with all 8 labeled evidence-backed sections.
