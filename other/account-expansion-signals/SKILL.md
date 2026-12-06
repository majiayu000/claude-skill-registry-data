---
name: account-expansion-signals
description: "Find expansion signals on managed CRM accounts this quarter (headcount growth, new office openings, or funding raised) using Firmable signal data. Use this whenever the user asks which accounts are growing, expanding, showing buying signals, hiring, opening offices, or raising funding, or asks for expansion/upsell candidates among existing customers. Trigger on phrases like \"expansion signals\", \"which accounts are growing\", \"who's hiring/expanding/raising funding\", \"upsell candidates\", \"seat growth signals\", or \"account growth this quarter\"."
---

# Account expansion signals

For a set of managed CRM accounts (all of the user's, one account, or a segment, always confirmed), check Firmable for company-growth signals this quarter: headcount growth, new office openings, and funding raised. Output is a summary table in chat, grouped by signal type, with the CRM account owner included so it's directly actionable.

## Workflow

0. Detect the connected CRM: check loaded tools or search for one; a dedicated reference file covers query syntax for HubSpot versus other CRMs.
1. Ask which accounts to check: all of the user's managed accounts, one named account, or a segment, never assumed.
2. Pull the matching accounts and their CRM owner from the connected CRM.
3. Resolve each account to a Firmable company via bulk_get_companies (credit-charged) or a free name-based fallback.
4. Find an existing signal agent covering headcount, new office, and funding signals for this account list, or set one up via a Firmable list if none exists yet, offering a clearly-labeled snapshot check as an interim option.
5. Present a summary table grouped by signal type, with the account owner on every row.
