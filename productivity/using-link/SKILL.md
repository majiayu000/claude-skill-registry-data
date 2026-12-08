---
name: using-link
description: "When the user wants to buy something with their Link wallet, or to check whether a Link purchase went through, read this before your first Link step; every purchase is approved by the user in Link."
---

# Using Link

Load using-connected-apps for account selection, permission, pagination and outcome rules.
Atlas reaches Link through Link agent-wallet REST API through Atlas finance operations. The existing connection supplies authentication;
do not install another client or collect credentials to follow a source skill.

## Supported work

Inspect wallet eligibility and the exact merchant, amount and currency before a purchase. RequestCardPurchase owns the purchase and follow-through. Track the retained purchase ID and authoritative status; a pending purchase is not paid. Never repeat a purchase to recover a lost response.

Read references/workflows.md for the task procedure. Discover the exact operation schema before
calling it and select the requested account. Describe missing capabilities honestly; guidance
cannot add a tool, grant or plan feature. Only tools offered in this run may execute.

## Results and repair

Keep native IDs, source/account identity, timestamps and any next-page or job handles. Separate
complete, partial and empty results. Read back a changed target or retain an authoritative
receipt before claiming completion. An uncertain write requires reconciliation before retry.

Use the returned distinction between reconnect, missing permissions, unavailable feature,
rate limit and temporary failure. Reconnecting does not repair a missing vendor app scope or
resource share by itself. Existing review, Compose and routine-source rules remain authoritative.
