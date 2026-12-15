---
name: bug-ticket
description: Turn raw bug notes into a structured, reproducible bug ticket for any tracker and list what is still missing. Use when the user pastes bug notes, a symptom, logs, or a draft ticket.
---

# Bug ticket

## Before you start
If the notes contain passwords, tokens, session IDs, cookies, personal data, or customer data, stop and ask the user to remove them.

## Steps
1. Write the ticket in the team template if the user gave one. Otherwise use: Title, Environment, Preconditions, Steps, Expected, Actual, Notes, in plain Markdown so it pastes into any tracker.
2. Keep the steps to the shortest path that the notes support.
3. Add a "Missing" line for facts a developer would need that the notes do not give: build or version, platform (browser, OS, device, or runtime), environment, test account or data, repro rate, and whether it happens elsewhere.

## Rules
- Use only facts from the notes. Never fill in a version number, an expected result, or a step the user did not give.
- Never write a root cause. Put possible causes under "Leads (unconfirmed)".
- Set severity or priority only if the template asks for it. Then mark it as a suggestion and give the reason.