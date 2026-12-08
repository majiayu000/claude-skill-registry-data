---
name: infrastructure-research
description: >
  Gather runtime truth from provider APIs (GitHub, Supabase, Vercel, Infisical, Google Cloud) when
  investigating deployment state, CI failures, environment configuration, secret sync, or service
  health. Use before proposing any infrastructure change, when reviewing PRs that touch CI or
  deploys, when debugging staging/production issues, or when checking whether secrets are in sync.
---

# Infrastructure Research

Check live provider state before you propose or review an infrastructure change. Config files,
docs, and earlier sessions describe what was intended, and deployed reality drifts from that.
You're done when every claim you make about deploys, CI, secrets, or service health rests on a
provider read you ran, or is reported as unverified with the reason.

Report secrets by name and presence only
([`AGENTS.md` § Credentials and secrets](../../../AGENTS.md#credentials-and-secrets)).

Credential env var names and legacy aliases:
[`AGENT_CREDENTIALS.md`](../../../docs/internal/environment/AGENT_CREDENTIALS.md). Canonical variable
reference: [`ENV_REFERENCE.md`](../../../docs/internal/environment/ENV_REFERENCE.md). When either
changes, update it there, not here.

## Which channel to use

From a cloud session, use the provider's MCP connector (GitHub, Supabase, Vercel) whenever
it has a tool for the question:

- Direct `fetch` to Vercel, Sentry, PostHog and the Supabase Management API is blocked by
  the sandbox allowlist. MCP doesn't go through the allowlist.
- GitHub: the harness's tools ([`agent-infra.md` § GitHub access policy](../../../docs/ci-cd/agent-infra.md#github-access-policy)).

The `curl`, `gh`, and CLI recipes below are for laptops and Actions. These also work from a session:
Infisical (which has no MCP), the local-stack Supabase commands, and the staging `/health` check
when live-staging egress is on ([`live-verification`](../live-verification/SKILL.md)). GitHub is the
MCP only, apart from one read-only search exception: sessions carry no GitHub token and don't use
`gh` ([`agent-infra.md` § GitHub access policy](../../../docs/ci-cd/agent-infra.md#github-access-policy)).

## GitHub

| Question | Session (GitHub MCP) | Laptop / Actions |
| -------- | -------------------- | ---------------- |
| CI runs on a branch | `actions_list` | `gh run list --branch main --limit 5` |
| Failed job logs | `get_job_logs` with `failed_only` | `gh run view <run_id> --log-failed` |
| PR status, checks, reviews | `pull_request_read` | `gh pr view <number>`, `gh pr checks <number>` |
| Recent PRs touching a path | `search_pull_requests` / `list_pull_requests` | `gh pr list --search "supabase/migrations" --state merged --limit 5` |

### Repo settings the MCP has no tool for

Branch protection, rulesets, environments and their required reviewers, repo visibility and
`vulnerability-alerts` have no MCP tool, and a session doesn't read them over `gh` or REST. From a
session, judge them by behaviour or ask Paul; the canonical list of signals, and why `gh` fails, is
[`agent-infra.md` § GitHub access policy](../../../docs/ci-cd/agent-infra.md#github-access-policy).
Applying branch protection is a human step with a person's own admin token by policy, whatever the
access.

On a laptop with a token that can read them:

```bash
for p in branches/main/protection rulesets rules/branches/main environments vulnerability-alerts; do
  printf '%s ' "$p"; gh api -i "repos/frapplive/Frapp/$p" 2>&1 | head -1
done
gh api repos/frapplive/Frapp/rules/branches/main --jq '.[].type'   # merge_queue present = queue on
```

How to read the results:

- **`vulnerability-alerts` returns 404 `"disabled"`**.
  Dependabot alerts are off ([#921](https://github.com/pdcarlson/Frapp/issues/921)).
- **`branches/production` returns 404.** That's expected. The branch was retired in #1340.
- **Required reviewers for production.** Read them from the protection rules on
  `environments/production` on a laptop with an admin token. From a session, say the reviewers are
  unverified rather than inferring them from approval timing.
- **Required contexts.** The list is `ALL_REQUIRED_CHECKS` in `scripts/ci/lib/required-checks.mjs`.
  Don't trust a count quoted in a doc.

### Branch protection state

```bash
npm run configure:branch-protection:verify           # reads live and diffs; writes nothing, takes no flags
npm run configure:branch-protection -- --dry-run     # same read, prints the diff; the `--` is mandatory
```

Both are laptop steps; a session runs neither
([`agent-infra.md` § GitHub access policy](../../../docs/ci-cd/agent-infra.md#github-access-policy)).
Prefer `:verify`, because the other forms can write:

- Bare `npm run configure:branch-protection` prints `Mode: LIVE` and `PUT`s the whole protection
  payload.
- `npm run configure:branch-protection --dry-run` without the `--` also applies. npm swallows the
  flag, so the script sees no arguments, and `assertKnownArgs` never sees the flag to refuse it.
- `:verify` sets its own flag and takes no others, so a typo can't turn it into a write.

Its coverage has limits, so a green `:verify` doesn't mean every live field matches:

- It covers only the fields `buildProtectionPayload` manages on `main`.
- It skips `allow_fork_syncing` while `lock_branch` is false.
- It doesn't check rulesets or environments.

Applying protection is a human step. Runbook and current state:
[`github-branch-protection-runbook.md`](../../../docs/ops/github-branch-protection-runbook.md).

## Supabase: Schema and project status

```bash
npm run supabase -- status                   # local: services, ports, keys
npm run supabase -- db diff --local          # local: uncommitted schema changes
npm run supabase -- migration list --local   # local: applied migrations

npm run supabase -- login                    # laptop, once: stores your own personal access token
npm run supabase -- projects list
npm run supabase -- migration list --project-ref <ref>
npm run supabase -- db diff --linked         # local vs remote; needs a linked project
```

An exported `SUPABASE_ACCESS_TOKEN` wins over the token `supabase login` stored (checked with CLI
2.117.0), so `unset SUPABASE_ACCESS_TOKEN` first if your shell holds one of CI's read-only tokens.

From a session, use the Supabase MCP (`list_projects`, `list_migrations`). A ref doesn't say which
project it belongs to, so look up refs by project name with `list_projects`. Never use one from
memory.

## Cloud Run: API deployment status and logs

The API runs on Google Cloud Run since [#5228](https://github.com/frapplive/Frapp/issues/5228)
(2026-11-17): service `frapp-api` in each environment's Google Cloud project, which
[`.github/environments.json`](../../../.github/environments.json) names under `cloudRun`. A session
has no Google connector or key, so it can't read revisions or logs itself:

- **What a deploy did** is in its GitHub Actions run (`actions_list`, `get_job_logs`): the
  "Deploy the API to Cloud Run" step logs the revision it made, the candidate check and the
  traffic move.
- **Logs and revisions** are read by Paul, in the console (**Cloud Run → frapp-api**, or
  **Logging → Logs Explorer**) or Cloud Shell (`gcloud logging read …`). Give him the exact query;
  [`cloud-run.md` § Observability](../../../docs/ops/deployment/cloud-run.md#observability) has the
  log names and fields.

Until 2026-11-17 the API ran on Render. Frapp has nothing there now, even if a Render connector is
still attached.

Health checks. The `commit` field is the commit the API serves:

```bash
curl -s https://api-staging.frapp.live/health   # Staging; also from a session with live-staging egress
curl -s https://api.frapp.live/health           # Production; laptop only, never allowlisted in sandboxes
```

## Vercel: Build and deployment status

`frapp-web` and `frapp-landing` are both unlinked from Git, so `link: null` is expected. CI does the
deploys:

- `deploy-staging.yml` deploys both after CI passes on `main`, uploading them only once the staging API serves the commit.
- `deploy-production.yml` deploys a dispatched SHA.

Both go through `scripts/ci/deploy-vercel.mjs`, which stamps every deployment with
`meta.githubCommitSha`. Report either of these:

- a deployment without that stamp;
- a Git link that has come back. The production guardrail treats that as a violation
  (`assertVercelNoGitLink` in `scripts/ci/production-guardrails.mjs`).

Canonical record: [ADR-21](../../../spec/architecture/adr/adr-21.md).

From a session, use the Vercel MCP (`list_deployments`, `get_deployment`,
`list_deployment_events`). On a laptop, with a Vercel token of your own in `VERCEL_API_KEY`:

```bash
curl -s -H "Authorization: Bearer $VERCEL_API_KEY" \
  "https://api.vercel.com/v6/deployments?projectId=<project_id>&limit=5" | python3 -m json.tool
curl -s -H "Authorization: Bearer $VERCEL_API_KEY" \
  "https://api.vercel.com/v2/deployments/<deployment_id>/events" | python3 -m json.tool
```

## Infisical: Secret configuration

No MCP connector can read Infisical secrets. The official `@infisical/mcp` is stdio-only, so it
runs inside the sandbox under the same allowlist. The recipes below use direct HTTPS and need two
things:

- `app.infisical.com` on the environment's Allowed domains
  ([#1279](https://github.com/pdcarlson/Frapp/issues/1279);
  [`CLOUD_SANDBOX.md` § What this does not unlock](../../../docs/internal/environment/CLOUD_SANDBOX.md#what-this-does-not-unlock)).
- `INFISICAL_SERVICE_TOKEN` in the shell. CI doesn't carry this token; it uses machine-identity
  universal auth.

Check reach first with `curl -sS https://app.infisical.com/api/status`. Keep the `-S`: with `-s`
alone, the proxy's CONNECT 403 prints nothing. If the host is blocked, report Infisical state as
unverified.

Facts about the token and the environments:

- **The ambient token** is the service token `claude-sandbox-read` (`st.*`). It has read access to
  `dev` and `staging`, never `prod`.
- **Project ID.** `INFISICAL_PROJECT_ID` is exported in sessions and equals `workspaceId` in
  `.infisical.json`. If it's missing, export it from there.
- **Token format.** Service tokens come as 3 dot-segments (`st.<id>.<secret>`) or as 4, with a
  trailing client-side key. Both authenticate over HTTP, so the `case` strip in the recipes is
  harmless defence.
- **CLI.** The CLI takes the full token as `INFISICAL_TOKEN`. Don't use `infisical secrets` or
  `infisical export` in agent sessions: both print values.
- **Environment slugs** are `dev`, `staging`, and `prod` (`INFISICAL_ENV_SLUGS` in
  `scripts/check-env-slugs.mjs`). "Production" is only the display name, and
  `environment=production` returns 404.

Two cases return a wrong answer instead of an error:

- **Out-of-scope environment.** A request for an environment outside the token's scope returns
  `200` with an empty `secrets` array, on both `/api/v3/secrets/raw` and `/api/v4/secrets`. (A slug
  that doesn't exist returns 404.) `curl -f` can't tell "not scoped" from "empty". A listing with
  zero names doesn't show that an environment is unconfigured.
- **Single-scope override.** A token with exactly one non-glob scope makes the raw-secrets endpoint
  answer for the token's own environment and path, whatever you asked for. Identical key lists
  across environments can be this override, not parity. This is upstream-documented behaviour. The
  ambient token has two scopes, so this only happens with a single-scope token you mint.

So read a token's scope from the API, never from a listing. The response also contains the owner's
email and IP history, so print only these fields:

```bash
tok="$INFISICAL_SERVICE_TOKEN"; case "$tok" in st.*.*.*) tok="${tok%.*}";; esac
curl -fsS -H "Authorization: Bearer $tok" https://app.infisical.com/api/v2/service-token \
  | python3 -c "import sys,json; d=json.load(sys.stdin); print(d['name'], d['permissions'], [s['environment'] for s in d['scopes']])"
```

### Check secret presence (no values)

```bash
tok="$INFISICAL_SERVICE_TOKEN"; case "$tok" in st.*.*.*) tok="${tok%.*}";; esac
curl -fsS -H "Authorization: Bearer $tok" \
  "https://app.infisical.com/api/v3/secrets/raw?workspaceId=${INFISICAL_PROJECT_ID}&environment=dev&secretPath=/" \
  | python3 -c "import sys,json; [print(s['secretKey']) for s in json.load(sys.stdin).get('secrets',[])]"
```

`/api/v3/secrets/raw` is deprecated upstream but still works. If it starts returning 404, switch
to `GET /api/v4/secrets?projectId=…`, which returns the same `secrets[].secretKey` shape.

### Compare environments

Comparing staging with prod needs a token scoped to both. The ambient token isn't scoped to prod,
so its `prod` column prints empty, which looks like "production has no keys". To compare:

1. Mint a read token scoped to staging and prod.
2. Confirm its scope with `/api/v2/service-token` before you trust either column.
3. Run the comparison from a laptop. Never store that token in the agent env.

```bash
tok="$INFISICAL_SERVICE_TOKEN"; case "$tok" in st.*.*.*) tok="${tok%.*}";; esac
for env in staging prod; do
  echo "=== $env ==="
  curl -fsS -H "Authorization: Bearer $tok" \
    "https://app.infisical.com/api/v3/secrets/raw?workspaceId=${INFISICAL_PROJECT_ID}&environment=$env&secretPath=/" \
    | python3 -c "import sys,json; [print(s['secretKey']) for s in json.load(sys.stdin).get('secrets',[])]" | sort
done
```

## Infisical sync map

The sync map shows which Infisical environment feeds which Google project's Secret Manager, for
the API (the Vercel syncs are deleted; web and landing builds inject Infisical themselves). It lives
in [`SECRETS_MANAGEMENT.md`](../../../docs/internal/environment/SECRETS_MANAGEMENT.md) under
"5. Configure Secret Syncs". Read and update it there. It's a dated copy of the dashboard, so if the
two disagree, the doc is wrong: fix it and update its date.

GitHub Actions has no Infisical sync; how workflows get secrets instead (and why there is no OIDC
config to find) is under ["GitHub Actions is not a sync"](../../../docs/internal/environment/SECRETS_MANAGEMENT.md#github-actions-is-not-a-sync).

## Common investigation patterns

- **CI failing on a PR.**
  1. Find the failed job with `pull_request_read` or `actions_list`.
  2. Read the logs with `get_job_logs` (`failed_only`).
  3. Decide whether it's flaky, environmental, or a real code problem.
  4. If the contract check failed, regenerate with
     `npm run openapi:export -w apps/api && npm run generate -w packages/api-sdk`.
- **Is staging healthy?**
  1. Read `https://api-staging.frapp.live/health`, including `commit`.
  2. Check recent **Deploy staging** runs for failures (`actions_list`).
  3. Check that the newest web and landing Vercel deployments match the latest green CI on `main`.
     CI runs first, then both projects build, so allow time before calling a host stale.
  4. Compare Infisical `staging` key names against
     [`ENV_REFERENCE.md`](../../../docs/internal/environment/ENV_REFERENCE.md).
- **Did a migration land in production?**
  1. List applied migrations with `npm run supabase -- migration list --project-ref <prod_ref>`, or with
     MCP `list_migrations` on the project `list_projects` names as production.
  2. Compare against `supabase/migrations/` on `main`. There's no `production` branch: production
     deploys a named commit on `main` via `.github/workflows/deploy-production.yml`. Gates:
     [`ci-cd.md` § How Deployments Are Gated](../../../docs/ops/deployment/ci-cd.md#how-deployments-are-gated).
  3. Steps 1-2 are the answer.
     A migration's ledger page ([`docs/ops/database/migrations/`](../../../docs/ops/database/migrations/README.md),
     or [`promotion-log.md`](../../../docs/ops/database/promotion-log.md) before 2026-11-12) is not a
     status record: it lands with its PR, before any promotion. Read it only for that migration's
     promoter notes and post-apply checks.
- **Are secrets in sync?**
  1. List key names per Infisical environment. The scope traps above apply.
  2. Compare them against `ENV_REFERENCE.md`.
  3. Confirm that each Secret Manager sync is active. There is no Vercel sync to check: both pairs were
     deleted on 2026-09-28 (`SECRETS_MANAGEMENT.md` §5).
