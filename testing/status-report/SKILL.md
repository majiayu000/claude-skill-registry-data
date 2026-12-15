---
name: status-report
description: Rewrite test status facts for a specific audience - exec, client, product owner, dev team, or standup - without changing the facts. Use when the user wants a status report, release readiness summary, test summary, or sprint QA update.
---

# Status report

## Steps
1. Ask for the audience if the user did not name one.
2. Write the version for that audience:
   - Exec or client: three sentences in business terms: the call (ready or not, on track or not), the main reason, and what happens next.
   - Product owner: what is done, what is blocked, what you need from them, dates.
   - Dev team: failing test IDs, affected components, flaky versus broken.
   - Standup: one line per stream, blockers first.
   - Any other audience: ask what decision they make with this report, and write for that decision.
3. Below the draft, list every number, date, and blocker you used, and quote where it appears in the user's facts.

## Rules
- Never add a number, date, or blocker the user did not give.
- Keep the user's call exactly as given. Do not soften bad news. If the user gave no call, do not make one: write "Call needed" instead.