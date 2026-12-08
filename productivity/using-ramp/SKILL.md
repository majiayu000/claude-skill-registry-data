---
name: using-ramp
description: "When the user wants Ramp work beyond one quick lookup: going through card spend, bills or procurement for a period, changing a bill or expense, or buying with a Ramp card; changes and purchases need the user's approval, read this before your first Ramp step."
---

# Using Ramp

Load using-connected-apps for account selection, permission, pagination and outcome rules.
Atlas reaches Ramp through Hosted Ramp MCP through Atlas finance allow-lists. The existing connection supplies authentication;
do not install another client or collect credentials to follow a source skill.

## Supported work

Use ListFinanceActions app=ramp for supported spend, card, bill, procurement and purchase operations. Inspect exact object IDs, amount and currency before a reviewed change. RequestCardPurchase owns supported purchases. Do not follow source skills for travel booking, account applications or browser automation unless that operation is actually offered.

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
