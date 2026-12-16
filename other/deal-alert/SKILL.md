---
name: deal-alert
description: 'Daily pass over all open deals: update the assessment in the CRM and warn only when there is a risk.'
---

# Deal alert

> First `brain-read` (context). Last `brain-write` (result with source).

## Steps
1. Read open deals with stage, close date, last activity, last contact.
2. Update the assessment per deal: status, hot/warm/cold/dead with evidence, blockers, decision maker, next step with a date.
3. Deals without a next date: propose the next step.
4. Check for risk: close date passed · five or more days without a reply after an offer · negative reply · decision maker missing.
5. Report only risky deals, at most three lines per deal, with a draft for the rescue message.

No risk: no report.

Example of a finished result: `docs/beispiele/deal-alarm.md`.
