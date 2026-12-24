---
name: planetscale
description: Index of PlanetScale operating skills — read-only inventory, Vitess and Postgres safety reviews, Insights and query tags, Traffic Control, webhooks, schema recommendations, approval gates, and the full best-practices assessment. Use to pick the right workflow skill before inspecting or changing a PlanetScale organization, database, branch, or schema.
---

# PlanetScale operating skills

These skills drive PlanetScale itself: they gather evidence through the PlanetScale MCP server, review it, and turn it into recommendations.

## Where to start

- Full best-practices assessment across every area, ending in one report: `safe-orchestrator`.
- Anything narrower: run `readonly-inventory` first so later steps work from real organization, database, and branch data instead of assumptions.
- Engine-specific schema, indexing, and query guidance: use the `database` skill index instead.

## Rules that apply to all of them

- Gather read-only evidence before recommending anything.
- Get approval before creating, modifying or deleting a PlanetScale resource. Follow `change-gates-and-approval-contract` and `autonomous-execution-mode` for changes.
- Get explicit confirmation for each billed Insights Agent run and each submission of run feedback.
- After an audit, present the report and wait for confirmation of the change IDs and plan before applying changes. Advance authorization cannot waive these confirmations.
- State what you verified separately from what you inferred.

## Skills

<!-- BEGIN GENERATED INDEX -->
| Skill | Path | Description |
| --- | --- | --- |
| `autonomous-execution-mode` | [`autonomous-execution-mode/SKILL.md`](../autonomous-execution-mode/SKILL.md) | Execute an approved PlanetScale plan within a named scope. |
| `best-practices-matrix` | [`best-practices-matrix/SKILL.md`](../best-practices-matrix/SKILL.md) | A concise feature matrix for deciding which PlanetScale safety, observability, and automation recommendations apply by engine. |
| `change-gates-and-approval-contract` | [`change-gates-and-approval-contract/SKILL.md`](../change-gates-and-approval-contract/SKILL.md) | Approval classes for PlanetScale database, branch, role, webhook, Traffic Control, backup, network, and credential changes, and for repository changes applying PlanetScale recommendations. |
| `codebase-sqlcommenter-instrumentation` | [`codebase-sqlcommenter-instrumentation/SKILL.md`](../codebase-sqlcommenter-instrumentation/SKILL.md) | Inspect an application repository connected to PlanetScale and recommend SQLCommenter-compatible query tagging packages and conventions. |
| `customer-report-template` | [`customer-report-template/SKILL.md`](../customer-report-template/SKILL.md) | Produce the final PlanetScale best-practices report after running the inventory and relevant review skills. |
| `mcp-agent-operating-model` | [`mcp-agent-operating-model/SKILL.md`](../mcp-agent-operating-model/SKILL.md) | Configure safe agent behavior around PlanetScale MCP, Insights, schema recommendations, and repository work without autonomous production mutation. |
| `neki-safety-review` | [`neki-safety-review/SKILL.md`](../neki-safety-review/SKILL.md) | Review a PlanetScale Neki database for sharded Postgres topology, managed DDL, preview limitations, backups/PITR, router behavior, Query Insights, and safe agent operation. |
| `postgres-safety-review` | [`postgres-safety-review/SKILL.md`](../postgres-safety-review/SKILL.md) | Review PlanetScale Postgres for Traffic Control, query tags, roles, pg_strict, backups/PITR, private connectivity, webhooks, branches, and safe agent operation. |
| `pscale-cli-automation` | [`pscale-cli-automation/SKILL.md`](../pscale-cli-automation/SKILL.md) | Use the PlanetScale CLI (pscale) from automated agents with --format json, auth check, pscale sql, read-only pscale insights/inspect diagnostics, Query Insights report downloads, and per-command --force. |
| `query-insights-and-tags` | [`query-insights-and-tags/SKILL.md`](../query-insights-and-tags/SKILL.md) | Use PlanetScale Insights, branch metrics, and SQLCommenter-style query tags to attribute database load, identify risky queries, and prepare safe Traffic Control or schema recommendations. |
| `readonly-inventory` | [`readonly-inventory/SKILL.md`](../readonly-inventory/SKILL.md) | Collect read-only evidence about PlanetScale org, database, branches, Neki configuration profiles, webhooks, backups, roles, Insights, recommendations, and traffic configuration. |
| `safe-orchestrator` | [`safe-orchestrator/SKILL.md`](../safe-orchestrator/SKILL.md) | Master skill that runs the full PlanetScale safe best-practices assessment — inventory, engine review, Insights, Traffic Control, webhooks, schema recommendations, codebase instrumentation, and agent operating model — then produces a unified recommendations report. |
| `schema-recommendations-agent-loop` | [`schema-recommendations-agent-loop/SKILL.md`](../schema-recommendations-agent-loop/SKILL.md) | Safely triage PlanetScale schema recommendations and turn them into reviewed branches, migrations, issues, or pull requests without applying production changes. |
| `traffic-control-recommendations` | [`traffic-control-recommendations/SKILL.md`](../traffic-control-recommendations/SKILL.md) | Build a safe recommendation plan for PlanetScale Postgres Database Traffic Control budgets and rules without applying them. |
| `vitess-safety-review` | [`vitess-safety-review/SKILL.md`](../vitess-safety-review/SKILL.md) | Review a PlanetScale Vitess database for safe migrations, deploy requests, schema recommendations, Insights, webhooks, and operational safety. |
| `webhook-automation-recommendations` | [`webhook-automation-recommendations/SKILL.md`](../webhook-automation-recommendations/SKILL.md) | Recommend webhook subscriptions and safe automation patterns for PlanetScale alerts, anomalies, schema recommendations, deploy requests, and agent workflows. |
<!-- END GENERATED INDEX -->
