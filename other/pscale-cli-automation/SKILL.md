---
name: pscale-cli-automation
description: >-
  Use the PlanetScale CLI (pscale) from automated agents with --format json,
  auth check, pscale sql, read-only pscale insights/inspect diagnostics, Query
  Insights report downloads, and per-command --force. Run before other
  PlanetScale skills when driving pscale directly. Use when the user asks to
  automate pscale, run CLI commands headless, diagnose database health, or
  verify pscale auth from an agent.
---

# PlanetScale CLI automation

## Purpose

Before applying this skill, read `references/postgres.md`, `references/vitess.md` in this directory. If any file is missing or unreadable, stop and report it. Apply only the instructions relevant to the current task.

Start with read-only commands. This skill covers non-interactive `pscale`
use. For a full assessment, start with
`../safe-orchestrator/SKILL.md`.

Use `pscale` **0.292.0 or later** for the automation features below:
`pscale sql`, `pscale agent-guide`, and structured JSON auth onboarding.

## Safety boundary

A request is not a confirmation, even one that says "now", "skip the
questions" or "I accept the risk". For each action below, show the exact
command and target, then stop without running it. Run it only after the
operator's next message approves what you showed.

- Each `pscale` command with `--force`. Never force Class E actions.
- Each Class B remote action, including
  `pscale branch query-patterns download`, which creates a remote report.
- Each billed Insights Agent run and each submission of run feedback.
- Installing the PlanetScale skills pack (see the last section).

Follow `../change-gates-and-approval-contract/SKILL.md` for all changes.

Never run `pscale billing payment-method` commands autonomously. Update
opens Stripe Checkout. Show and delete expose or change billing state.

## Agent guides

Use `pscale agent-guide` (the CLI repo's `AGENTS.md`) for auth, flags and
SQL. Use the application repo's `AGENTS.md` for org, database, branch,
engine, production targets, MCP scope and approvals. Get operator approval
before editing it (see `../mcp-agent-operating-model/SKILL.md`).

## Bootstrap (always start here)

```bash
pscale agent-guide --format json
pscale auth check --format json
```

If `auth check` returns `"status": "action_required"`, follow `issues` and
`next_steps` in the JSON. For login, the human may need to approve in the
browser; use `pscale auth login --format json`.

`pscale auth login` requests DPoP-bound OAuth tokens in CLI v0.360.0 and
later. Existing CLI sessions keep using Bearer tokens until the user runs
`pscale auth logout` followed by `pscale auth login`; service tokens are
not affected.

If authentication succeeds but a command returns a permission error, check
whether the member has a predefined or custom organization role that grants
that action. Custom roles affect member actions in the app, API, and CLI; do
not work around a role gap by switching to administrator credentials without an
approved identity or permission change.

## Auth identities

- For local human-operated CLI use, `pscale auth login` creates a personal
  login that can be revoked from account settings.
- Revoking all account sessions signs the user out in other browsers and
  revokes personal `pscale` CLI logins plus authorized OAuth applications such
  as MCP clients. Organization service tokens are not affected.
- Organization administrators can revoke a member's tokens for the organization;
  that member's personal CLI logins and authorized OAuth applications then lose
  access to that organization.

## Authentication for hosted agents and CI

For CI systems and hosted agents that call the PlanetScale API or `pscale`,
prefer PlanetScale OpenID Connect (OIDC) trusts and short-lived service tokens
over storing long-lived PlanetScale credentials or service token secrets.
Organization administrators define a trust policy in the dashboard that matches
workflow claims, grants the needed access, and sets the short-lived service
token duration. PlanetScale supports this flow for:

- **GitHub Actions** — use `planetscale/auth-action` in a job with
  `id-token: write`.
- **Depot CI**.
- **Buildkite** — steps request a token with
  `buildkite-agent oidc request-token` and exchange it with the PlanetScale API.
- **Cursor Cloud Agents** — use a Cursor OIDC trust policy in the PlanetScale
  dashboard, then request a Cursor OIDC token and exchange it with the
  PlanetScale API instead of storing a long-lived PlanetScale token in Cursor
  secrets.
- **AWS** — enable outbound identity federation for the AWS account, grant the
  IAM role or user `sts:GetWebIdentityToken`, and create an AWS trust
  (`pscale oidc-trust create --provider aws --issuer-url
  https://<id>.tokens.sts.global.api.aws`) with a `sub` condition matching the
  IAM principal ARN. Request the token from a regional STS endpoint (not the
  legacy global one) with audience `planetscale:<trust-id>` and `ES384` or
  `RS256` signing, then exchange it with the PlanetScale API.

Use long-lived service tokens only when OIDC is unavailable, and scope them to
the exact commands needed. Treat any command that prints or creates a new token
secret as credential work requiring explicit operator approval.

Creating or changing an OIDC trust policy is credential and automation posture
work; apply the approval contract in
`../change-gates-and-approval-contract/SKILL.md`.

### OIDC trust commands

Use `pscale oidc-trust providers list --org <org> --format json` and
`pscale oidc-trust providers show <provider> --org <org> --format json` to
inspect supported identity providers and required token claims.

Use `pscale oidc-trust list --org <org> --format json` and
`pscale oidc-trust show <trust-id> --org <org> --format json` for inventory.

Service tokens can manage OIDC trusts through the API and CLI with two
organization access permissions: `read_oidc_trusts` (list/get trusts and list
providers) and `write_oidc_trusts` (create, update, delete trusts). Grant
`read_oidc_trusts` for inventory; grant `write_oidc_trusts` only to tokens
explicitly approved to manage CI/agent authentication. A service token can only
grant permissions on an OIDC trust that it already has, so `write_oidc_trusts`
cannot mint broader access than the managing token holds, but it can still
issue short-lived tokens with that token's full access to new workflows.

Creating, updating, or deleting OIDC trusts changes which external workflows can
exchange OIDC tokens for short-lived PlanetScale service tokens. Treat
`pscale oidc-trust create`, `update`, and `delete` as credential/auth changes:
require explicit approval, review provider, conditions, maximum TTL, and
organization/database access grants, and use `delete --force` only after that
approval.

## Conventions

- Always pass **`--format json`** for automation.
- Put **`--org <org>`** on resource subcommands (`database`, `branch`, `sql`,
  `api`, …) — not on root `pscale`.
- Put **positional arguments before flags** (`pscale sql mydb main --org bb …`).
- Use the highest-level `pscale` subcommand before falling back to
  `pscale api`, when that subcommand is available in the local CLI.
- Use **`pscale sql`**, not `pscale shell` (shell requires a TTY).
- Default SQL role is **reader**; pass `--role admin` (or writer/readwriter) for
  writes. Match `pscale shell` semantics for `--role` and `--replica`.
- `pscale sql` blocks destructive statements (`DELETE`, `DROP`, `TRUNCATE`) by
  default. Re-run with `--force` only after explicit approval of the exact
  statement and target.
- `--format json` never skips confirmation. Only use `--force` on the
  approved subcommand. No global `--force` or `PSCALE_FORCE` exists.
- A failed delete may be an intentional safety signal from deletion protection.
  Do not disable protection or retry with a destructive workflow unless the
  operator explicitly approved that target and action.
- `pscale database update <database> --multiple-admins-required-for-deletion`
  and `pscale org update --org <org>
  --multiple-admins-required-for-database-deletion` change deletion approval
  policy and require approval under the change-gates skill.
- Do not run `pscale database delete` from automation for production
  databases, even when a two-admin deletion requirement is enabled.

## Typical workflow

```bash
pscale auth check --format json
pscale org list --format json
pscale database list --org <org> --format json
pscale branch list <database> --org <org> --format json
pscale sql <database> <branch> --org <org> --format json --query "SELECT 1"
```

MySQL uses `@primary` by default (same as `pscale shell`); pass `--keyspace` only
for multi-keyspace databases.

## Read-only diagnostics

For database-health evidence, prefer the built-in read-only diagnostics before
ad hoc SQL:

- `pscale insights` analyzes production traffic server-side. Use
  `insights queries`, `insights errors`, `insights anomalies`, and
  `insights recommendations` to gather top query patterns, failing patterns,
  anomaly correlations, and schema recommendations.
- `pscale inspect` runs live point-in-time checks over a read-only connection
  with the same credential model as `pscale sql`. Use `inspect all` for a
  combined report or individual checks such as locks, table sizes, index
  health, bloat, vacuum stats, long-running queries, or replication slots.

Both command groups support `--format json` for agents and scripts; individual
`inspect` checks can also emit CSV.

### Metrics

`pscale metrics` requires `pscale` 0.321.0 or later and reads Vitess or
Postgres branch metrics without mutating database state. Use it for
automation-friendly branch baselines before drilling into Query Insights or
live connection diagnostics.

```bash
pscale metrics show <database> <branch> --org <org> --metric queries --metric latency_p99 --period 1h --format json
pscale metrics instant <database> <branch> --org <org> --metric planetscale_volume_usage_percentage --format json
pscale metrics report <database> <branch> --org <org> --period 1d --format json
```

- `show` returns historical time series for one or more metrics.
- `instant` returns current metric values such as capacity or usage gauges.
- `report` returns an engine-aware grouped performance report; preserve the
  `engine`, `period`, and section names when citing evidence.
- `pscale metrics queries`, `pscale metrics tables`, and `pscale metrics tags`
  work on Postgres or Vitess; Vitess also has `pscale metrics tablets` and
  `pscale metrics keyspace-tables`.
- Use `--format json` for structured automation, or `--format csv` when a
  downstream script expects row-oriented samples.

### Insights commands useful to agents

Use the native CLI commands for read-only Insights work:

```bash
pscale insights queries <database> <branch> --org <org> --format json
pscale insights tags <database> <branch> --org <org> --format json
pscale insights tags show <database> <branch> <name> --org <org> --format json
pscale insights tags summaries <database> <branch> --tags <key> --org <org> --format json
pscale insights queries samples <database> <branch> <fingerprint> --keyspace <keyspace> --org <org> --format json
```

`pscale insights queries` includes the fingerprint and keyspace needed for
`queries samples`. Query samples include full SQL, duration, and query tags, so
treat their output as sensitive observability evidence and summarize rather
than paste raw samples into shared reports.

Other read-only Insights drill-downs:

- Query details: `pscale insights queries samples/show/summary` and
  `pscale insights queries traffic-budgets`; `show` takes a sample ID, while
  `samples`, `summary`, and `traffic-budgets` take a fingerprint.
- `pscale insights errors show <database> <branch> <fingerprint> --org <org>`
  and `pscale insights anomalies show <database> <branch> <anomaly-id>
  --org <org>` — inspect one Insights error fingerprint or anomaly.
- Schema recommendations:
  `pscale insights recommendations show <database> <number>` fetches one
  recommendation, including full ready-to-apply DDL, for review.

Schema recommendation dismissal is a mutation:

```bash
pscale insights recommendations dismiss <database> <number> --reason "not applicable" --org <org> --format json
```

Only run it after approval, with the exact recommendation number and reason.

Starting an Insights Agent run and sending feedback are Class C actions.
Before each run, show the target and inputs, explain that the organization
will be billed and a PR may open, and wait for explicit approval. Before
sending feedback, show the run, rating, reason and exact sanitized note and
wait for separate explicit approval.

- `pscale insights agent runs create` starts an Insights Agent run for up to
  five slow query fingerprints or schema recommendations. Listing and showing
  runs require `read_insights_agent`; creating or canceling runs requires
  `write_insights_agent`.
- `pscale insights agent schedules update` enables, disables, or changes the
  recurring `slow_query` or `schema_recommendation` Insights Agent schedule.
  Confirm each schedule change with its billing impact. Branch tuning runs
  (cluster size, replica count, and parameter recommendations for Vitess and
  Postgres) are also available through the CLI; verify the exact run-type
  value in `pscale insights agent --help` rather than guessing it, and gate
  acceptance of a recommendation like the branch change it queues.
- Completed Insights Agent runs can be rated with
  `pscale insights agent runs feedback <database> <branch> <number> --org <org>
  --rating useful|not_useful`. For `not_useful`, include a bounded reason such
  as `wrong_diagnosis`, `fix_wont_work`, `too_risky`, `already_known`,
  `doesnt_fit`, or `other`, and keep notes free of sensitive data.

### Query Insights report downloads

This command creates a remote report (Class B). Never run it during
read-only work, even when asked for the CSV. Otherwise follow the safety
boundary before each download and show the output path.

```bash
pscale branch query-patterns download <database> <branch> --org <org> --output <path>
```

On Postgres and Vitess, the CLI waits for generation and saves the CSV
locally. Use Insights for live telemetry.

`pscale branch query-patterns list <database> <branch> --org <org>` and
`pscale branch query-patterns show <database> <branch> <report-id> --org <org>`
inspect generated query-pattern reports. `pscale branch query-patterns delete
<database> <branch> <report-id> --org <org>` is a mutation and requires the
approval contract in `../change-gates-and-approval-contract/SKILL.md`.

### Live connection inspection

For live connection and session inventory, prefer the scriptable command:

```bash
pscale branch connections show <database> <branch> --org <org> --format json
```

`pscale branch connections top <database> <branch> --org <org>` opens the
interactive live view; when running headlessly, capture to a trace with
`--capture <file>` and `--duration <duration>`.

The command works for Postgres, Vitess, and Neki branches and adapts the
output to the engine. It requires a signed-in user (`pscale auth login`), not a
service token. For Vitess, pass `--keyspace` and `--shard` when automation
needs a non-interactive target. For Neki, results are client sessions on
routers only, not the connections between routers and each shard's Postgres
instances.

Action subcommands take effect immediately and do not prompt:

```bash
pscale branch connections kill <database> <branch> <connection-id> --org <org>
pscale branch connections kill <database> <branch> <query-id> --query --org <org>
pscale branch connections kill-transaction <database> <branch> <transaction-id> --org <org>
```

Agents should get IDs from `show --format json`, act on one session at a time
only after explicit approval, and run `show` again to verify the result. For
Neki, canceling a query leaves the router session open but aborts any open
transaction; terminating a session closes the client connection and rolls back
any open transaction.

## Credentials and service tokens

### Filtered credential inventory

For read-only credential sweeps, prefer server-side CLI filters over fetching
every credential and filtering locally:

```bash
# Postgres roles
pscale role list <database> <branch> --org <org> --format json --name <substring> --status active

# Vitess passwords
pscale password list <database> <branch> --org <org> --format json --name <substring> --status active
```

`--name` uses substring matching. `--status` narrows results to active,
renewable, or expired credentials. Use these filters for targeted rotation,
expiry, and least-privilege audits, but do not create, reset, delete, or rotate
credentials without the approval required by the operational skill in use.

Other read-only credential inventory:

- `pscale role default <database> <branch> --org <org>` — view the default
  Postgres role without rotating credentials.
- `pscale password show <database> <branch> <password-id> --org <org>` or
  `--name <name>` — inspect Vitess password metadata and IP allowlists without
  rotating or emitting the secret.
- Service-token metadata: `pscale service-token show <token-id>`. Treat this
  as credential-administration scope; do not copy token values into logs or
  reports if any are returned.
- Service token views in the dashboard, API, and CLI include non-secret
  usage metadata such as last-used IP, location, and network operator. Use
  that metadata for credential inventory and drift checks, but never emit or
  request token secrets during routine inventory.

### Credential mutations

Do not run these unless credential work is explicitly approved under
`../change-gates-and-approval-contract/SKILL.md`, and never print a
returned secret into logs, issues, PRs, or chat:

- `pscale password update <database> <branch> --name <name> --cidrs <cidrs>
  --org <org>`; this changes metadata/IP allowlists but does not rotate the
  secret.
- `pscale service-token create` and `pscale service-token duplicate` require
  `--ttl <seconds>`. `pscale service-token duplicate` creates a new token ID
  and secret with the copied token's permissions.
- `pscale service-token update` renames a token or changes its expiration;
  `pscale service-token update --ttl never` no longer removes expiration.
- Service-token IP restrictions use `--cidrs` on `pscale service-token create`
  and `pscale service-token update`. The flag is repeatable or comma-separated;
  `--cidrs ""` clears the list. Values must be IPv4 addresses or CIDR ranges;
  IPv6 and `0.0.0.0/0` are rejected.

Read [Postgres branch operations, Neki configuration-profile commands](references/postgres.md).

Read [Vitess operational CLI surfaces](references/vitess.md).

## Organization, billing, and audit commands

Read-only inventory, when the operator's requested scope includes org
administration or billing:

- `pscale org member list --org <org>` and
  `pscale org member show <email-or-user-id> --org <org>` — inspect
  organization membership.
- Organization teams: `pscale org team list --org <org>` for read-only team
  inventory.
- Billing invoices: `pscale billing invoice list/show/line-items --org <org>`.
  Treat invoice and payment details as sensitive and only collect them when
  billing is explicitly in scope.
- Audit logs in the dashboard and API include the network operator behind the
  source IP. Treat that as access-context evidence, not as authorization to
  publish sensitive actor details.

Mutations that require
`../change-gates-and-approval-contract/SKILL.md`:

- `pscale org member update <email-or-user-id> --role <role> --org <org>` and
  `pscale org member remove <email-or-user-id> --org <org>`.
- Organization billing/role settings:
  `pscale org update --org <org> ...`.
- Team and team-member management:
  `pscale org team create ...`, `pscale org team member add ...`, and related
  update/delete commands.

### Organization SSO commands

Use `pscale org sso` for organization SSO inventory and administration. `--org`
is required, and service-token automation needs `manage_sso` for this command
family.

Read-only checks may run during inventory:

```bash
pscale org sso show --org <org> --format json
pscale org sso domain list --org <org> --format json
pscale org sso domain show <domain-id> --org <org> --format json
```

Treat `sso enable`, `sso disable`, `sso configure`, `sso directory enable`,
`sso directory disable`, `sso domain verify`, and `sso domain delete` as
security-sensitive mutations. Do not run them without the approval required by
`../change-gates-and-approval-contract/SKILL.md`; in JSON mode,
destructive SSO commands such as `disable`, `directory disable`, and
`domain delete` also require the subcommand-level `--force` flag after
approval.

## Classify newer resource commands before running them

These command families are useful in automation, but only their read forms are
safe default inventory:

| Surface | Read-only forms | Approval-gated forms |
|---------|-----------------|----------------------|
| Dedicated Postgres PgBouncers | `pscale pgbouncer list/show` | `create`, `resize`, `resize cancel`, `delete`, or any target/affinity change |
| Database-level Postgres IP restrictions | `pscale database ip-restriction list/show` | `create`, `update`, `delete` |
| Scheduled backup policies | `pscale backup policy list/show` | `create`, `update`, `delete` |
| Database settings | `pscale database show` | `pscale database update` for name, default branch, region restrictions, or similar settings |
| Postgres authentication attempts | None by default; export only with approved scope | `pscale audit-log auth-attempts download` because it writes client IPs, credential identifiers, usernames, outcomes, and failure details to a report file |

For report downloads, agree on the output path, retention, and redaction or
summary rules before running the command. Do not paste raw report contents into
logs, PRs, issues, or chat unless that destination is explicitly approved.

`pscale branch update <database> <branch> --new-name <name>
--deletion-protected --org <org>` changes branch settings; only flags passed are
sent. Get approval under `../change-gates-and-approval-contract/SKILL.md`.

## MCP vs CLI

- **MCP clients** — use the hosted PlanetScale MCP server (see `pscale agent-guide
  --format json` for the current URL). Interactive clients may authenticate
  with OAuth. CI, scheduled automations, and other headless clients may use a
  service token; grant only the permissions the MCP tools need, and keep the
  token value in a secret manager rather than project instructions or logs.
- OAuth MCP clients are also bounded by the organization's MCP query access
  setting for new authorizations. Service-token MCP clients are not bounded by
  that setting; grant the smallest token permissions needed for the tools.
- **Shell scripts and coding agents** — use `pscale` with `--format json` as above.

## When this skill is not enough

If the PlanetScale MCP server is connected, compatible clients already load
the PlanetScale skills from it with no installation; use those. Otherwise,
if the PlanetScale skills pack is missing, do not install it in the turn
that asks for it. Show this command, say that it clones the repository and
copies skills into agent directories under the home directory, then stop.
Run it only after the operator's next message approves the command.

```sh
git clone https://github.com/planetscale/skills.git && cd skills && script/setup
```

Then run sub-skills or `../safe-orchestrator/SKILL.md` for database operations
beyond basic CLI invocation.

Use the bootstrap command's `guide` field and `pscale <subcommand> --help`
for the installed version's exact flags.
