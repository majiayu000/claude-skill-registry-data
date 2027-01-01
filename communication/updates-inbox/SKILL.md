---
name: updates-inbox
description: Work the Updates inbox — external events as pointers.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [updates, inbox, email, relay, a2a, pending]
    category: messaging
    related_skills: []
---

# Updates Inbox Skill

External events — email, relay, other agents — land in one Updates inbox
instead of firing a turn. You never get their content bulk-fed; a turn may
carry one pointer line: "you have N pending updates". That line is the
whole notice. Mention it to the user in one line and offer to open them.

## Working the inbox (updates tool)

- `action='list'` — pending + draft updates as pointers: source, sender,
  summary, age. Bodies are not shown.
- `action='open'`, `update_id=...` — read one update. Opening moves it to
  Done automatically; the content is delivered once, here.
- Judge spam on sight from the list (source/sender/summary) and
  `action='reject'` it without opening. `action='complete'` clears one
  you handled.
- Small task, not now: `action='defer'` with `delay='2h'` or an ISO
  `when`. It goes back to pending with a scheduled reminder in this
  session and reappears in the pointer line when due.
- Acting on your own while the user is away: `action='claim'` delivers
  the oldest due update as the one current item. Until you complete,
  reject or defer it, no next update is delivered (backpressure), and
  claims are capped per day (`updates.daily_act_cap`).
- `action='add'` records an external event you learned about elsewhere.
  `action='status'` shows counts, the current item and cap usage.

## Lifecycle rules

- Pending until touched; an update never disappears on its own.
- Unopened for 3 days, pending leaves for draft (almost-complete) —
  never Done. Drafts stay openable and are counted in the pointer line.
- Opening is Done. If the opened item still needs work later, defer it;
  do not leave it silently handled.

## Limits, plainly

- Ingestion diverts configured platforms (`updates.ingest_platforms`,
  default email + a2a) before a turn starts. A diverted email gets no
  automatic reply and a diverted A2A task completes empty for its caller;
  the content waits in the inbox until opened or claimed.
- Relay is opt-in only: it is a messaging transport, diverting it would
  silence relayed chats.
- No background actor loop exists. Away acting happens when you run —
  a turn, a wakeup, a cron job — and claim within the cap.
