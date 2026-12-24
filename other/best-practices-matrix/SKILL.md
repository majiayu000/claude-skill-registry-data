---
name: best-practices-matrix
description: A concise feature matrix for deciding which PlanetScale safety, observability, and automation recommendations apply by engine.
---

# Best-practices matrix

## Purpose

Before applying this skill, read `references/vitess.md`, `references/neki.md`, `references/postgres.md` in this directory. If any file is missing or unreadable, stop and report it. Apply only the instructions relevant to the current task.

Map database findings to recommended PlanetScale features. Recommend changes only.
Wait for the operator to confirm the change IDs and plan after the audit
before applying changes.

## Cross-engine recommendations

### Query Insights and branch metrics

Recommend for every production database:

- Use branch metrics (`pscale metrics report`, `show`, `instant`, or the
  `/metrics` API) to establish workload, latency, error, connection, storage,
  and engine-utilization trends for the review window.
- Review slow, expensive, high-frequency, and erroring query patterns.
- Use MCP query-error tools or the Insights errors API to group failing
  queries by error fingerprint and inspect selected failed executions.
- For Postgres, sort Insights by CPU (`sort=cpuTime` on the Insights API)
  when diagnosing CPU pressure.
- Use public Query Insights API endpoints when automation needs dashboard-backed
  query statistics, per-fingerprint summaries, query errors, anomalies, query
  tags or tag groupings, or Postgres traffic budgets affecting a fingerprint.
  Service tokens need `read_database` permission.
- Use the Insights query detail graph tab or clickable query-table sparklines
  to inspect the time series for the metric that explains the finding, such as
  total time, CPU or I/O time, rows read or returned, block cache hit ratio, or
  bytes returned.
- For Neki, review CPU-heavy query patterns, scatter query evidence, shard-call
  counts, and whether queries include the routing predicates the data topology
  expects.
- For sharded Vitess, review vindex usage per query pattern and the usage
  trend after index or routing changes.
- For Vitess, review request and response size metrics, including bytes
  received and max bytes received per query, to find clients sending large
  statements or parameter payloads.
- Correlate regressions with deploys.
- Use tags/comments to map queries back to code.
- Use MCP query-tag tools or the Insights tag APIs to group total time,
  latency, rows read, and errors by application, route, job, feature, or
  other bounded tag values.
- Use tag filtering/navigation in Query Insights: the tags API
  (`insights/tags`, `insights/tags/summaries`) on supported engines,
  `pscale insights tags` / `pscale insights tags summaries` from the CLI,
  plus `tag:key:value` filtering and per-execution tag drill-down in the
  Vitess dashboard.
- When CLI access is available, use read-only `pscale insights queries`,
  `errors`, `anomalies`, and `recommendations` as a scriptable evidence
  source alongside MCP/API.
- Use `pscale insights queries samples` when pattern-level metrics are not
  enough to understand an outlier, but treat full SQL samples and tag values
  as sensitive evidence.
- Use metrics dimensions for broader attribution where available: SQL query
  and tag-level metrics, Vitess tablet/keyspace/shard/table-storage metrics,
  and Postgres connection-pooling, CPU, memory, IOPS, WAL, replication, and
  storage metrics.
- Use CLI metrics drill-downs (`pscale metrics queries/tables/tags`, plus
  Vitess tablet and keyspace-table metrics) when CLI access is the available
  evidence path.
- If weekly report emails are used, filter internal or maintenance query
  noise with the same Insights query-search syntax so the report stays
  aligned with the queries operators intend to review.
- Use anomalies as alert and automation inputs.
- For audits, use live Insights or existing report metadata. On Postgres
  and Vitess, `pscale branch query-patterns download` creates a remote
  report. Leave it pending until the operator confirms that Class B action.

### Branch metrics

Recommend for every production database:

- Use MCP branch metrics for CPU, memory, disk, replication lag, and
  connection posture when available.
- Treat branch metrics as resource telemetry and Insights as query-level
  telemetry; do not substitute one for the other.
- When memory utilization is high, compare RSS and page-cache contribution
  before recommending size or workload changes.

### Metrics interpretation

For Postgres and Neki memory reviews, remember that the dashboard
CPU/memory graph's Memory % excludes reclaimable cache such as page cache.
Use the detailed Memory panel and Prometheus memory metrics when the
question is cache-inclusive memory pressure or OOM diagnosis.

### Webhooks

Recommend for operational events:

- Anomalies.
- Storage pressure.
- Backup success and failure.
- Branch readiness/sleeping.
- Primary promotion.
- Planned Postgres primary switchover or restart notice.
- Maintenance.
- Schema recommendations for Postgres and Vitess.
- Managed DDL workflow status and schema-recommendation intake for Neki.
- Insights Agent run completion, skipped, failed, and canceled events.
- Deploy request lifecycle for Vitess.
- Authorization headers for receivers that require token-based access,
  alongside PlanetScale signature verification.

### Public network egress notifications

For Postgres and Neki databases, verify that the right operators receive the
email notifications PlanetScale sends when it detects higher than usual public
network egress. Use the finding to route cost and traffic-anomaly review; do
not treat the notification itself as a network-control mechanism.

### Pricing evidence

When a recommendation or current-state section states PlanetScale SKU,
region, or monthly-rate information, source it from the public read-only
pricing catalog (`public.planetscale_prices`) and cite the query timestamp.
Do not use memorized prices or screenshots as evidence.

### Database deletion safety

Recommend for every production database:

- Require two administrators to approve database deletion when the
  organization has at least two administrators.
- Prefer the organization-level default so newly created databases inherit
  the deletion approval requirement.
- Treat changing this setting as behavior-changing; deleting a production
  database remains a never-autonomous operation.

### MCP and agents

Recommend:

- Use insights-only MCP for most autonomous analysis.
- Use full MCP only with narrow scopes and read-only default, including the
  separate live-connections and backups permissions when those read-only
  surfaces are needed.
- Use OAuth for interactive MCP clients, and scoped service tokens for
  headless/CI MCP clients where browser login is unavailable.
- For OAuth MCP clients, set organization MCP query access to the narrowest
  level that matches policy: no query access, read-only queries, or read and
  write queries. Existing authorizations keep their prior access until revoked
  or reauthenticated.
- For service-token MCP clients, scope the token permissions directly; the
  organization MCP query access setting does not limit service tokens.
- For Postgres databases with IP restrictions, allowlist all four hosted MCP
  egress `/32` addresses when full MCP query access is required:
  `104.28.1.231`, `104.28.1.232`, `104.28.1.233`, and `104.28.1.234`.
  Vitess needs no customer-side MCP allowlist change.
- Use the metrics API or `pscale metrics --format json` when MCP does not
  expose the branch metrics needed for a baseline or regression check; grant
  only `read_branch`/`read_branches` access.
- Use read-only MCP diagnostics for query errors and scoped Postgres server
  logs before escalating to broader database access.
- Treat raw Postgres log lines as sensitive operational evidence; summarize
  findings in reports.
- Prefer OIDC trusts for CI or agent workflows that support OIDC, including
  GitHub Actions, Depot CI, Buildkite, and AWS workloads (STS web identity
  tokens scoped to an IAM principal ARN), so they receive short-lived service
  tokens when calling the API or `pscale` instead of storing long-lived
  PlanetScale credentials or service token secrets in CI.
- Use Cursor OIDC trusts for Cursor Cloud Agents instead of storing
  long-lived PlanetScale tokens in Cursor secrets when that path is available.
- Grant `read_oidc_trusts` for OIDC trust inventory; grant `write_oidc_trusts`
  only to service tokens approved to manage CI/agent authentication.
- Grant `read_insights_agent` for inventory and review; grant
  `write_insights_agent` only to agents allowed to start/cancel runs or manage
  schedules.
- Put database targeting and safety rules in `AGENTS.md`.
- Agents draft PRs, issues, and change plans. Follow the change gates before
  publishing or making database changes.
- Propose Insights Agent runs for slow query fingerprints or schema
  recommendations. Show the target and inputs. Explain that the organization
  will be billed and the run may open a PR.
  Get explicit approval for each run, including branch tuning. Changing a
  recurring schedule also requires approval.
- Use Insights Agent branch tuning runs (Vitess and Postgres) as sizing and
  parameter evidence; accepting a recommendation is an approval-gated branch
  change, and the 7-day analysis window can miss monthly peaks.
- Before sending Insights Agent feedback, show the run, rating, reason and
  exact sanitized note and get explicit approval. Label unhelpful runs
  (`wrong_diagnosis`, `fix_wont_work`, `too_risky`, `already_known`,
  `doesnt_fit`, or `other`) without sending secrets or customer data in notes.
- For long-lived service tokens used by agents or CI, restrict API use to known
  IPv4 egress addresses/CIDR ranges when that egress is stable. OIDC-minted
  and OAuth tokens do not support service-token IP restrictions. IP-restricted
  tokens work with hosted MCP; list the MCP client's addresses, not the MCP
  server egress IPs.
- Use service-token last-used IP, location, and network-operator metadata to
  review automation credential usage without exposing token secrets.
- Document the access revocation path for lost devices, departing members,
  personal CLI logins, and OAuth/MCP clients. Personal or member-token
  revocation does not affect organization service tokens.
- Review installed OAuth applications for MCP clients and other third-party
  apps with organization access. In the dashboard, dynamically registered
  apps are hidden by default; include them by clearing `Hide DCR apps`.
  MCP clients using Client ID Metadata Documents (for example Claude, Claude
  Code, and Codex) do not dynamically register, so review them as well.
  Revoke stale or over-scoped app access only as an approved change.
- MCP feedback/question tools submit context to PlanetScale; use them only when
  the operator approves the exact feedback or question to send.
- Keep billing/payment-method MCP or CLI actions human-gated and outside
  autonomous remediation loops.

### Organization access and SSO

Recommend:

- Review organization membership and pending invitations when the assessment
  scope includes access governance. New organization invitations can be
  assigned the intended role before they are sent; prefer selecting the
  least-privilege role up front instead of inviting every user as a default
  member and changing access after they join.
- Treat invite creation, member role changes, and team membership changes as
  approval-gated access-control changes.
- Inventory organization SSO status and verified SSO email domains when
  organization access posture is in scope.
- Treat SSO enablement, IdP or directory-sync configuration, SSO domain
  verification/deletion, and SSO disablement as approval-gated
  security-sensitive changes.
- For CLI automation, use `pscale org sso show` and
  `pscale org sso domain list` as read-only checks; service tokens need
  `manage_sso` for the broader SSO command family.
- When IdP-managed roles look wrong, read the 90-day SSO log (Settings →
  Authentication) or the List SSO changes API
  (`GET /organizations/{organization}/sso/changes`) to see which SSO login or
  directory sync changed a role or team and why. The API needs `manage_sso`
  plus member read access and returns member emails and IdP groups, so treat
  its output as personal data.

### Organization custom roles

Recommend custom organization roles when a member identity needs narrower
permissions than the predefined Administrator, Analyst, or Member roles.
Custom roles apply to member actions in the app, API, and CLI. For agent
workflows that authenticate as an organization member, prefer a custom role
that grants only the needed actions; keep service token permissions scoped
through the service-token mechanism. Treat custom role creation and member role
assignment as approval-gated security changes.

### Organization and credential security

Recommend:

- Require MFA for organization members when it fits the organization's access
  policy; members without MFA need an authenticator app, passkey, or security
  key before they can access the organization after enforcement begins.
- Prefer OIDC-backed short-lived service tokens for supported automation
  runners, including Cursor Cloud Agents and CI.
- Keep service token duplication and expiration edits in the credential
  rotation runbook. Duplicating a token creates a new secret with the copied
  token's permissions, so it is credential work, not a read-only action.

### Service tokens

Recommend least-privilege service tokens with explicit expiration dates. New
service tokens and duplicates require a TTL; existing no-expiration tokens keep
working until edited, then must receive one.

### SQLCommenter / query tags

Recommend:

- Add framework-native SQLCommenter-compatible instrumentation.
- Use low-cardinality tags.
- Include application, service, route/job, feature, source, and release SHA.
- Avoid PII and unbounded IDs.

### Prometheus observability

Recommend when the customer exports PlanetScale Prometheus metrics:

- Use `planetscale_pods_container_status_restarts_total` for container
  restart counts.
- Use `planetscale_pods_container_last_terminated_reason` to report why a
  container was last terminated.
- Replace dashboards and alerts that still use deprecated
  `planetscale_pods_container_restarts_total`; the deprecated counter can
  split series when the reason or role label changes and does not expose a
  container's first restart as an increase.

### Schema recommendation workflow

Recommend:

- Triage open recommendations.
- Correlate with code and Insights.
- Accept `pscale insights recommendations` as a read-only source of
  recommendation data when CLI access is available.
- Convert into migrations or branch changes.
- Test before production.
- Apply only through approved workflow.
- Dismiss recommendations only when they are stale, inapplicable, or
  superseded, and record the reason.

### Deletion protection

Recommend for production databases, production branches, and other long-lived
branches where accidental deletion would be disruptive. If Terraform is the
source of truth, manage branch deletion protection with `deletion_protected` on
`planetscale_vitess_branch` and `planetscale_postgres_branch`; deleting a
protected Terraform-managed branch should be a reviewed two-step change that
first sets `deletion_protected = false` and applies before removing the
resource.

### Cloud provider and region fit

Record the database's cloud provider and region before making topology
recommendations. Azure regions support PlanetScale Postgres and Neki
databases with the standard high availability, branching, Query Insights,
automated backup, and Metal cluster features; Vitess databases are not
currently available on Azure. Do not recommend Azure as a placement target
for Vitess, and treat moves of existing databases to Azure as
support-assisted provider migrations rather than self-service changes.

### Parameter management

Recommend recording the source of truth for database and routing parameters
before proposing changes. Parameter listings can report `requires_update`;
when they do, schedule the required maintenance before the parameter change and
treat that maintenance separately from restart impact. If Terraform manages the
parameters, compare the complete declared map with live state rather than
assuming omitted values are unchanged.

### Configurable parameters

For PlanetScale Postgres and Neki, recommend reviewing configurable
parameters when measured workload behavior points to a specific setting or
when existing overrides may be stale. `huge_pages` can reduce memory and CPU
overhead for PostgreSQL shared memory on supported cluster sizes and Neki
configuration profiles, but it requires a restart and must use a supported
`shared_buffers` combination. Recommend it only when the restart impact is
accepted and the fit is tied to workload evidence or an explicit operational
requirement.

Read [Vitess-specific recommendations](references/vitess.md).

Read [Neki-specific recommendations](references/neki.md).

Read [Postgres-specific recommendations](references/postgres.md).

## Output

For each matrix item, mark:

- Applies: yes/no/unknown.
- Current state.
- Gap.
- Value: the specific measured finding this feature addresses (query
  fingerprint, anomaly count, incident, metric). State the mechanism and
  the measurement. Gaps are capability gaps with quantified impact, not
  risks safely avoided.
- Recommendation ID.
- Approval requirement.

End with:

“No changes have been applied.”
