---
name: using-navan
description: "When the user wants Navan information beyond one quick lookup: their trips and travel spend, expenses for a period, or spend by department, vendor or category, read this before your first Navan step. It is read-only: it cannot book travel or change expenses."
---

# Using Navan

Load using-connected-apps for account selection, permission, pagination and outcome rules.
Atlas reaches Navan through Hosted Navan MCP; read-only Atlas catalogue. The existing connection supplies authentication;
do not install another client or collect credentials to follow a source skill.

## Supported work

Use ListFinanceActions app=navan then RunFinanceRead for spend summaries, expenses and trips. Group by the supported department/vendor/category and preserve the date range. Company administrators may need to enable MCP. Some catalogue shapes still need live-account validation; a refusal does not justify guessing a new tool name or booking travel.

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
