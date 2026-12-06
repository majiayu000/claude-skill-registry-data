---
name: annual-account-job-change-check
description: "Check whether contacts on closed-won annual accounts have changed jobs or left their company in the last 90 days, using the connected CRM (contacts, accounts, deal flags) and Firmable (current employment data) to detect the change. CRM-agnostic: detects whichever CRM is connected. Use this whenever the user asks which contacts have changed jobs, left their company, gone quiet, or need re-engaging on closed-won or annual accounts, or asks to check contact churn/turnover across customers. Trigger on phrases like \"who's changed jobs\", \"who's left their company\", \"contact turnover on our accounts\", \"job changes on closed won accounts\", or \"stale contacts on annual accounts\"."
---

# Annual account job-change check

For every closed-won annual account in the CRM, find the active contacts, check each one's current employment in Firmable, and flag anyone who has changed companies or appears to have left in roughly the last 90 days. Output is a summary table in chat only, nothing gets written back.

## Workflow

0. Detect the connected CRM: check loaded tools or search for one; a dedicated reference file covers query syntax for HubSpot versus other CRMs.
1. Ask which deal property and value marks an account as annual, every single run, surfacing likely candidates from the property list first.
2. Pull closed-won accounts matching the confirmed annual flag, aggregated to unique companies.
3. Pull active contacts per account, excluding anyone already flagged inactive or former.
4. Resolve each active contact to a Firmable person via bulk_get_people (credit-charged) or a free name-based fallback.
5. Check for job changes: contacts whose current company in Firmable differs from the CRM record, within a recent-tenure band.
6. Check for departures: contacts with no current company on file or no clear new-role signal, flagged as lower-confidence rather than a confirmed date.
7. Present a single summary table grouped by account, separating confident job changes from unclear departures.
