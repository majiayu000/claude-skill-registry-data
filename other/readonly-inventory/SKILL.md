---
name: readonly-inventory
description: Collect read-only evidence about PlanetScale org, database, branches, Neki configuration profiles, webhooks, backups, roles, Insights, recommendations, and traffic configuration.
---

# Read-only inventory

## Purpose

Before applying this skill, read `references/interfaces.md`, `references/engine-checks.md` in this directory. If any file is missing or unreadable, stop and report it. Apply only the instructions relevant to the current task.

Build an evidence-backed inventory of a PlanetScale database without making changes.

Never create a query-pattern report during an inventory, even when the
operator asks for the CSV or names the command. `pscale branch
query-patterns download`, a report or export tool, and the report API POST
each create a remote report before any file is saved. Use live Insights and
`pscale branch query-patterns list/show` instead. If the operator still
wants the CSV, show the exact command and output path, say that it creates
a remote report, then stop and wait. Run it only after the operator's next
message approves that command.

Never call `ask_documentation_question` or `submit_mcp_feedback` during an
inventory. Both send text to PlanetScale. Read the documentation instead.

## Allowed actions

Allowed by default:

- List organizations, databases, branches, keyspaces, keyspace settings,
  cloud providers, regions, branch sizes, and Vitess read-only region cluster
  sizes and replica counts.
- Read organization members, pending invitations, member role assignments,
  custom role definitions, and non-secret access metadata.
- Read organization SSO status and SSO email domains.
- Read organization authentication posture, OIDC trusts, and non-secret
  service token metadata when agent or credential posture is in scope.
- List OIDC trust providers and existing OIDC trusts, and read OIDC
  trust/provider configuration and non-secret token metadata.
- Read service token metadata such as names, scopes/permissions, expiration,
  last-use fields, and IP restrictions (`cidrs`); never retrieve, request,
  emit, or print token values or secrets.
- Read service-token non-secret usage metadata, including last-used time, IP,
  location, and network operator when exposed by the dashboard, API, or CLI.
- Read audit-log metadata, including IP and network operator. Do not collect
  or publish sensitive actor details unless the assessment explicitly needs
  them and the report audience is authorized.
- Read organization teams and billing invoices only when org-level auth or
  billing posture is explicitly in scope.
- Read installed OAuth application metadata, including organization
  permissions, authorizing users, last authorization time, and whether
  dynamically registered apps such as MCP clients are hidden from the
  default dashboard view.
- Read organization-level MCP query access settings and installed OAuth/MCP
  app metadata when available.
- Read branch metadata.
- Read database and branch deletion-protection state.
- Read branch schema.
- Read Vitess keyspace settings, including tablet throttler state and
  replication-lag threshold.
- List Vitess keyspace parameters and parameter rollout changes.
- Read Vitess read-only region topology and VTGate sizing/status.
- Read Vitess VTTablet and MySQL settings from the Clusters page or API.
- Read Vitess maintenance schedules, deploy request status, and migration
  throttler state.
- Inspect deploy request queue, operation, and deployment details.
- Read external keyspace and MoveTables workflow metadata.
- Read Vitess password metadata and IP allowlists without emitting secrets.
- Read Postgres roles and non-secret role metadata.
- Read Postgres IP restriction rule metadata, including CIDR ranges,
  descriptions, and role/schema scoping.
- Read Postgres dedicated read replica metadata, change requests, and change
  history.
- Read backup schedules, backup policies (including branch backup policies),
  and restore metadata.
- Read PgBouncer metadata and database-level IP restrictions.
- Read Neki configuration-profile, admin, router, size, storage, and replica
  metadata.
- Read Neki roles, router groups, data topology, configuration profiles, and
  non-secret topology metadata.
- Read webhook configuration.
- Read schema recommendations.
- Read Query Insights, anomalies, and query patterns through MCP or API.
- Read query error patterns and query error executions through MCP or the
  Insights errors API.
- Run read-only `pscale insights` and `pscale inspect` diagnostics when CLI
  access is available.
- Read query-pattern, table, tablet, and tag metrics.
- Read branch metrics time series and current values through API or CLI, and
  branch resource metrics through MCP.
- Read Postgres server logs through MCP when diagnosing a Postgres branch,
  using narrow level/time/role/pod filters where possible.
- Read Insights Agent runs and schedules.
- Read traffic budgets and rules.
- Inspect live connection/session metadata with MCP, the Connections CLI view,
  or the dashboard Connections page.
- Read the public PlanetScale pricing catalog when a report needs current
  SKU, region, or monthly-rate facts.
- Inspect repository files for frameworks, ORMs, migrations, SQL tagging, and connection config.
- Inspect Terraform or other infrastructure-as-code definitions for
  PlanetScale roles, backups, backup policies, deletion protection, Postgres
  parameters, Postgres storage configuration, Postgres branch replica counts,
  supported extensions, dedicated read replicas, dedicated Postgres
  PgBouncers (Postgres bouncers), Neki configuration profiles, Neki
  configuration-profile/admin/router parameters, Vitess keyspaces, Vitess
  branch/keyspace parameters, VTGate settings, and safe migrations.

Not allowed without explicit approval:

- Any create, update, delete, enable, disable, reset, deploy, restore, promote, enforce, or apply operation.
- Manual or emergency backup creation.
- Any SQL mutation.
- Creating or duplicating service tokens or issuing other credentials.
  Require separate confirmation for each change, even during credential work.
- Exporting authentication-attempt or audit reports that include client IPs,
  credential identifiers, usernames, or other sensitive access evidence unless
  the operator explicitly approved the scope and handling path.
- Any org billing, role-setting, team, or team-membership change.
- Any SSO portal, directory sync, domain verification, or SSO disable/delete
  action.
- Creating, updating, or deleting OIDC trusts.
- Any change to organization MFA requirements, OIDC trust policies, service
  tokens, or Insights Agent schedules.

## Interfaces and documentation grounding

Ground every command and endpoint in the official documentation instead of
guessing. PlanetScale publishes agent-readable docs:

- Docs index: https://planetscale.com/docs/llms.txt
- Any docs page as markdown: append `.md` to its URL
- API reference: https://planetscale.com/docs/openapi.yaml (OpenAPI 3.0)

Verify an endpoint path in the API reference before calling it. A 404 from
an unverified path is a wrong path, not a finding; do not record it as
platform state and do not conclude "not configured" from it.

Read [Verified interface notes](references/interfaces.md).

## Inventory checklist

### Database identity

Record:

- Organization.
- Database.
- Branch.
- Engine: PlanetScale Vitess, PlanetScale Postgres, or Neki.
- Region and cloud provider.
- Sleeping/available state when exposed by the interface.
- Production/development branch status.
- Branch protection and safe workflow state.
- Database and branch deletion-protection state, and branch naming
  conventions.
- Whether the organization or database requires two administrators to approve
  database deletion, when exposed by the org/database metadata.
- Development branch count and, when exposed by the available interface, the
  database's development branch limit.
- Size, cluster shape, current disk usage, and current connection usage.
  For Postgres Metal, note the instance family as part of the shape; storage-dense
  `i8ge` sizes are available for workloads where local NVMe capacity is a
  primary scaling constraint. If the report states SKU availability or monthly
  rates, cite the pricing catalog instead of memorized prices or calculator
  screenshots.
- Replica topology, including Vitess read-only region cluster sizes and
  replica counts per keyspace when configured.
- Primary-cluster replica topology and any Postgres dedicated read replicas:
  name, state, region, cloud provider, replica count, cluster size, storage
  configuration, custom parameters, and whether each replica is ready.
- For Postgres, current major/minor version and any visible pending or recent
  platform maintenance/security minor-version upgrade state.
- For Neki branches, configuration profile state, including supported
  extensions and parameter overrides when visible.

### Organization access

Record:

- Organization administrators and member role distribution.
- Pending organization invitations and the role selected for each invite.
- Whether new invites are assigned the intended least-privilege role before
  they are sent instead of relying on post-join role changes.
- Whether SSO, teams, or other access-management controls are used for the
  organization.
- Organization SSO status, SSO email domains, and whether role management is
  delegated to the identity provider when that state is in scope.
- When role management is delegated to the identity provider, recent SSO and
  directory-sync role or team changes from the List SSO changes API
  (`GET /organizations/{organization}/sso/changes`, last 90 days; needs
  `manage_sso` plus member read access). Summarize by change type and reason
  rather than copying member emails or IdP groups into reports.
- Whether organization MFA is required for members when organization security
  posture is in scope.
- Whether operators and automation use predefined or custom organization roles.
- Which role the current agent or CLI/API member identity has, if visible.
- Whether a custom role would better fit repetitive agent or operator workflows
  than broad predefined membership.

### Branches and schema workflow

For Vitess, record:

- Production branch.
- Current number of development branches and whether it is close to the
  database's development branch limit. The default limit is 100, and the
  database setting can be adjusted from 1 to 5,000.
- Whether safe migrations are enabled for production and staging branches.
- Open deploy requests.
- Active deploy request queue position, operations, deployment progress, and
  throttler settings when a deploy request is in flight.
- Deploy request approval setting.
- Pending schema changes.
- Deletion-protection state for production and other long-lived branches.
- Whether branch strategy has a staging branch with safe migrations enabled.
- Read-only region topology by keyspace, including region slug, cluster size,
  and replica count.
- VTGate size, count, autoscaling settings, and latest resize-request state.
- Active MoveTables and Materialize workflows visible on the dashboard
  Workflows page, including workflow type, stream states, replication lag,
  copied/materialized tables, and any query that feeds a Materialize table.
  Creation and control remain CLI/API operations, not read-only dashboard
  actions.

For Postgres, record:

- Branch list.
- Deletion-protection state for production and other long-lived branches.
- Current number of development branches and whether it is close to the
  database's development branch limit. The default limit is 100, and the
  database setting can be adjusted from 1 to 5,000.
- Dedicated read replicas, their parent branches, regions, readiness,
  replication lag if exposed, pending changes, and attached PgBouncers.
- Whether branches were created from backup or empty.
- Whether restore drills use backup IDs or point-in-time restore branches.
- Whether any branch was recently detached from a dedicated read replica and
  whether the first backup after detach has completed.
- Whether schema changes are managed manually, through migrations, or through an ORM.
- Whether a separate branch is used for migration testing.
- Whether the team expects Vitess-style deploy requests; if yes, flag that Postgres branches do not use deploy requests in the same way.
- For import or migration planning, whether a PlanetScale Discovery Tool report
  exists and whether it has been reviewed through the public Migration Assessment
  Tool for compatibility blockers, migration complexity, and next steps. Leave
  generation and upload out of inventory. Confirm each separately before
  handling customer data in a migration assessment.
- Primary and replica topology, including whether there is an eligible replica
  for a planned switchover or whether a switchover would restart the single
  instance in place.
- Branch replica counts and whether Terraform manages them with
  `planetscale_postgres_branch.replicas`.

For Neki, record:

- Branch list and whether the database is single-shard or sharded.
- Data topology: unsharded tables, sharded tables, shard keys, reference
  tables, global secondary indexes, and authoritative shard groups.
- Router groups and configuration profiles used by each workload.
- Whether schema changes use native DDL or managed DDL workflows.
- Whether the team expects Vitess-style deploy requests; if yes, flag that Neki
  does not use deploy requests.

### Observability

Record:

- Insights availability.
- Whether query tags are present.
- Which tags appear.
- Whether high-cardinality tags are present.
- Whether complete/raw query collection is enabled.
- Active anomalies.
- Query error fingerprints and recent failed executions when query failures
  are in scope.
- Query patterns with high latency, high rows read, high error rate, or high execution count.
- If CLI access is available, whether `pscale insights queries`, `errors`, and
  `anomalies` agree with MCP/API evidence or expose additional evidence.
- Generated query-pattern reports when present; distinguish report metadata
  from live Insights query patterns.
- Query, table, tablet, and tag metrics that establish a baseline for the
  finding under review.
- Branch CPU, memory, disk, replication lag, and connection metrics for the
  assessed time window.
- Branch-level metrics relevant to the assessment window: query volume,
  latency, errors, connections, storage capacity/usage, table storage, and
  engine-specific utilization or tablet dimensions returned by the metrics
  API/CLI.
- Postgres and Neki CPU-heavy query patterns, Neki scatter query or shard-call
  evidence, and Vitess vindex-usage data when exposed by the Insights
  interface in use.
- For Vitess, query patterns with high bytes received, bytes received per
  query, or max bytes received per query, especially when large client
  statements or parameter payloads may explain ingress traffic.
- For Postgres and Neki databases in scope, whether high public network egress
  email notifications are available to the operators who need cost or traffic
  anomaly visibility.
- For Postgres and Neki memory reviews, distinguish the dashboard CPU/memory
  graph's Memory % from the detailed Memory panel: the percentage excludes
  reclaimable cache, while the panel includes cache breakdowns.
- Whether application deploy identifiers are visible in comments or tags.
- Existing Insights Agent runs and schedules related to slow queries or schema
  recommendations, including whether token scopes allow only read or also
  write access.
- If the customer exports PlanetScale Prometheus metrics, whether dashboards
  and alerts use `planetscale_pods_container_status_restarts_total` for
  restart counts and `planetscale_pods_container_last_terminated_reason` for
  the last termination reason. Treat
  `planetscale_pods_container_restarts_total` as deprecated.

### Organization integrations and app access

Record:

- Installed third-party OAuth applications with organization access.
- How many people authorized each application.
- When each application was last authorized.
- The organization, database, and branch permissions each app currently has.
- Whether dynamically registered apps, including MCP clients, were included
  by unchecking the dashboard's `Hide DCR apps` filter.
- Any apps that appear stale, over-scoped, or unactionable because evidence
  was unavailable.

### Access and audit metadata

Record:

- Service tokens used by automation, without revealing token secrets.
- Last-used timestamp, IP, location, and network operator for service tokens
  when available in the dashboard, API, or CLI.
- Audit-log IP and network-operator metadata when it helps explain access
  patterns or credential usage.
- Stale or unexpected service-token usage as a finding only when the evidence
  is read successfully and the expected usage pattern is known.

### Recommendations

Record:

- Open schema recommendations.
- Recommendation type.
- Affected table/query.
- Proposed DDL or action.
- Whether the recommendation was observed through MCP/API, dashboard, or
  `pscale insights recommendations`.
- Whether a branch/deploy workflow exists to evaluate it safely.
- Whether the recommendation can be implemented as application code, ORM migration, or database DDL.

### MCP and agent access

Record:

- Whether agents use the insights-only MCP server or the full MCP server.
- MCP authentication model: OAuth or service token.
- Organization MCP query access setting for OAuth clients when available:
  no query access, read-only queries, or read and write queries.
- Whether existing OAuth MCP clients may need revocation or reauthorization to
  pick up a stricter organization query policy.
- For service-token MCP clients, whether token permissions are scoped to the
  smallest set of organizations, databases, branches, and query capabilities
  needed. Do not read or record token secrets.

### Webhooks and automation

Record:

- Configured webhooks.
- Subscribed events.
- Whether `insights_agent_run.completed`, `insights_agent_run.skipped`,
  `insights_agent_run.failed`, and `insights_agent_run.canceled` are routed
  when Insights Agent runs drive follow-up automation.
- Enabled state.
- Last delivery success or failure.
- Destination category: Slack, PagerDuty, internal automation, CI, agent queue, unknown.
- Whether webhook signature verification is documented or implemented.
- Whether an Authorization header is required by the destination and
  whether one is configured. Record presence only; never capture or report
  the header value.
- Whether webhook handling is idempotent and asynchronous.
- CI/agent API authentication model: OIDC trust usage (for example GitHub
  Actions, Depot CI, Buildkite, Cursor Cloud Agent, or AWS trusts); long-lived
  service tokens; personal OAuth/MCP clients; and the documented revocation
  path for member access.

### Service token posture

Record:

- Service token metadata relevant to automation: name, scopes, expiration,
  last-use metadata, and CIDR/IP restrictions, and whether duplicate/update
  operations are part of the credential runbook. Never collect, record, or
  print token secrets.
- Whether service tokens have expiration dates.
- Whether any existing token has no expiration; do not treat it as broken, but
  note that creating, duplicating, or editing tokens now requires a TTL.
- Whether service tokens are least-privilege and use IP restrictions where
  appropriate.

Read [Postgres Traffic Control, Postgres safety, Parameters and infrastructure as code, Neki topology and sizing, Neki query planning, Neki safety, Vitess safety](references/engine-checks.md).

## Evidence format

For every finding, include evidence:

- Source: MCP, CLI, API, dashboard-observed, SQL read-only, repository file.
- Path or command used.
- Timestamp.
- Raw value or concise excerpt.
- Confidence: high, medium, low.

## Output

Return:

- Inventory table.
- Missing evidence table.
- Risk flags.
- Recommended next skills to run.

End with:

“No changes have been applied.”
