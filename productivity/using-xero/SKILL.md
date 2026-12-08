---
name: using-xero
description: "When the user wants Xero work beyond one quick lookup: going through invoices, contacts, payments or reports for a period, what is paid or outstanding, reconciling, or updating an invoice or contact (needs the user's approval), read this before your first Xero step."
---

# Using Xero

Load using-connected-apps for account selection, permission, pagination and outcome rules.
Atlas reaches Xero through Xero accounting REST API. The existing connection supplies authentication;
do not install another client or collect credentials to follow a source skill.

## Supported work

Select the organization/tenant and discover supported accounting operations through ListFinanceActions app=xero. Resolve contact, account and invoice IDs, preserve tax and currency treatment, and inspect current status before changes. A connection to one organization grants nothing in another tenant.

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
