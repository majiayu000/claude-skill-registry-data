---
name: briefing
description: "Produce an on-demand operator briefing across active agent sessions, Herdr panes, recent commits, open PRs, and alerts. Use for sitreps, overnight summaries, catch-ups, or checking what needs attention. Read-only; advances no watermarks."
metadata:
  author: "Komputa"
  version: "1.0"
---

# Operator briefing

Give the operator a fast, factual, decision-first status briefing across everything running or changed in the lookback window. Run at any time of day — morning catch-up, mid-day check-in, or before stepping back in.

**Read-only contract:** never edit repositories, merge pull requests, kill panes, cancel tasks, or advance chat/alert watermarks during a briefing.

## 1. Pick the window and scope

- Default window: **12 hours** for overnight/morning requests, **24 hours** for general catch-ups, or the exact window/project the operator named.
- If the operator named a single repository, pass `--repo <path>`. Otherwise cover all active sessions and repositories (`--all-active`).

## 2. Run the deterministic collector first

Run `scripts/sitrep-brief.py` from your `komputa-practice` checkout (default `~/Code/komputa-practice`):

```bash
python3 ~/Code/komputa-practice/scripts/sitrep-brief.py --since 12 --all-active
```

It prints waiting/blocked Herdr terminals, active & recent Antigravity conversations (when `ConversationService` env vars are set), live terminals, recent commits, and open PRs (GitHub `gh` or OneDev `odev`). Add `--json` when you want structured fields.

## 3. Enrich with live session detail

1. **Antigravity conversations:** For each conversation updated in the window (from the collector or via the `conversations` skill `ListConversations`), inspect its transcript (`<appDataDir>/brain/<id>/.system_generated/logs/transcript.jsonl`) and any progress artifacts in `<appDataDir>/brain/<id>/`:
   - Summarize merged PRs, landed commits, current `update_steps` progress, and what is running right now.
   - Flag multi-hour pauses, repeated hook/tool errors, or blocked decisions.
   - Always link conversations using `[<title>](conversation://<id>)`.
2. **Herdr & watcher (when `hc` is installed):** Run `hc ls --all` and `~/Code/komputa-practice/watcher/watcherctl status` if panes exist. For any `idle`, `blocked`, or `watch=waits` pane, run `hc read <pane>` to report the exact prompt or blocker.
3. **Alerts (read-only):** If an alerts/chat skill (such as Mattermost) is available in the session, inspect recent `#alerts` read-only (for example `--peek` or `read alerts --last 25`) without advancing watermarks. Distinguish new incidents from expected or recurring noise tied to active work.

## 4. Present the briefing

Keep it scannable and decision-first:

1. **Heads-up / Needs you:** waiting or blocked panes, long pauses, red CI, or operator-only decisions first (or state clearly that nothing waits on the operator).
2. **Active & recent sessions:** one short block per session — status (`working`, `idle`, `done`), clickable conversation/artifact links, what landed, and what is in flight now.
3. **Alerts:** real incidents first, then expected/known noise grouped in one line each.
4. **Repos & Herdr status:** open PRs, live panes, and watcher health.
