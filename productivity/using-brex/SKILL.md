---
name: using-brex
description: "When the user wants Brex work beyond one quick lookup: going through expenses, receipts, cards or spend for a period or across accounts, finding missing receipts, or changing an expense (needs the user's approval), read this before your first Brex step."
---

# Using Brex

Load using-connected-apps for account selection, permission, pagination and outcome rules.
Atlas reaches Brex through Hosted Brex MCP through Atlas finance allow-lists. The existing connection supplies authentication;
do not install another client or collect credentials to follow a source skill.

## Supported work

Use ListFinanceActions app=brex for supported expenses, receipts, cards and spend. Select the correct organization/account and preserve expense/card IDs. Discover whether the particular change exists; broader REST money-moving capabilities are not part of this connector.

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
