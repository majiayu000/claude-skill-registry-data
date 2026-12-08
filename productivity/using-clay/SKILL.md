---
name: using-clay
description: "When the user wants Clay work beyond one quick lookup: running a Clay routine or research workflow (spends Clay credits and needs approval), searching for companies or people, querying a table, or checking a run's results, read this before your first Clay step."
---

# Using Clay

Discover the published search, routine run/batch/results, permitted table queries, workflow-run
queries and credit balance. Keep job IDs and poll actual results; running a routine can spend
credits or have configured external effects. Inspect those effects within the user's requested
scope. Purchasing, credentials, workspace administration and schema changes are excluded.

Load `using-sales-apis` and search `SearchAppActions` with `app: clay` for the full published API.
Use query-mode reference/search and iterator pages for finding companies/people; routine run and
result operations for functions/workflows; table query for existing Enterprise tables; and
workflow-run query/reference for execution history. These calls use `parameters` and `body`.
Running routines and other non-GET operations waits for exact review and may spend Clay credits.
Store asynchronous run IDs and poll existing runs instead of starting paid work again.
The public API does not grant arbitrary UI-only features or write access to Clay tables.
The configured `function_id` is required by `RunClayResearch`, not by every direct API action.

1. Check the selected connection's configured function_id and actual supported inputs before RunClayResearch. A Clay connection alone does not grant arbitrary tables or functions.
2. The configured function may yield several outputs; inspect evidence for research, contact or verification rather than assume each is present.
3. Reuse shared company research across people; retain asynchronous job identity and partial results. Never start the same uncertain paid function again blindly.

Honor the user's chosen account/provider, use current tool schemas and obey runtime permission/outcome checks. Multiple workflow results need separate evidence; missing capability stays missing. The user's own credits are not Atlas dollar charges. Atlas's own service can do a step this tool can't, or has no credits left for, only where it is offered for this user, on a Quote card, never as a silent replacement.

Load using-connected-apps for shared account and outcome rules, and read references/workflows.md for the provider task procedure.
