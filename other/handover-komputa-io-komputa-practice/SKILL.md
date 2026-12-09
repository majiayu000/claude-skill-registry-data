---
name: handover
description: "Write a concise, evidence-labelled session handoff file and roll over into a fresh session via practice-watch (in Herdr) or a ready-to-paste starter prompt. Use when context is heavy, after major milestones, or when asked to hand over."
metadata:
  author: "Komputa"
  version: "0.1"
---

# Session Handover

Use this skill at a quiet point (no half-finished edit, no pending merge, no active subagent report in flight) to hand off cleanly to a fresh session without losing state or re-reading bloated context.

## Choose the lightest reset first

- **Same task, next phase or milestone (Antigravity):** use `/compact` (or `/compact <next steps>`) in the same session to clear stale tool logs without rotating panes.
- **Unrelated new task:** start a clean session (`/new` or `/clear`) with **no** handoff file so old context does not bleed into the new work.
- **Same long or unattended thread after repeated auto-compactions, dead-end loops, or Claude/Pi context caps:** run a full handover below.

## Steps

1. **Wait for a quiet boundary.** Finish or park any in-flight command/subagent so the next session starts from a clean state. Never leave an unmerged conflict or untracked mystery behind without naming it.
2. **Write the handoff file** to `docs/handoffs/<YYYY-MM-DD>-<slug>.md` in the active repo (create `docs/handoffs/` if absent; it is gitignored by default in Komputa Practice repos). Keep it under ~80 lines and strictly **evidence-labelled**:
   - **Goal & current state:** 1–2 sentences on the active objective.
   - **Verified done:** merged PRs, commit SHAs, live deploys, and exact observed checks (`verified`).
   - **In-flight / pending:** open PRs, branches, active worktrees, or uncommitted local files (mark `prepared` or `reported` as appropriate; never claim unrun work as done).
   - **Key decisions & constraints:** standing rules, defaults taken, or traps the next session must preserve.
   - **Exact next step:** the single concrete command or action to run first.
   - **No secrets:** never paste tokens, passwords, `.env` values, or raw credentials.
3. **Start the fresh session:**
   - **Inside a watched Herdr pane (`$HC_TERMINAL_ID` is set):** tell the operator the handoff file path, then run:
     ```bash
     ~/.local/share/komputa-practice/runner/current/watcher/practice-watch handover docs/handoffs/<YYYY-MM-DD>-<slug>.md "$HC_TERMINAL_ID" --apply
     ```
     (If the release export is not installed, fall back to `watcher/practice-watch` in the practice checkout.) This launches a fresh session in the same space/tab seeded with `Continue the work from the handoff at <file>` and takes the old pane off the watch.
   - **Outside Herdr (standalone Antigravity / Pi / Claude Code):** print the handoff file path and a short copy-pasteable starter prompt:
     ```text
     Continue the work from the handoff at <absolute-path-to-handoff-file>. Read it first, confirm live git/CI state, and proceed with the next step.
     ```
     In Antigravity, if the operator asks you to launch the new conversation automatically, use the built-in `conversations` skill to create it with that initial prompt.
