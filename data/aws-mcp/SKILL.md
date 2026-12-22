---
name: aws-mcp
description: "Use when a task needs AWS account operations, current AWS documentation, regional or service availability, or AWS workflow guidance through the official MCP server; covers the managed AWS MCP Server, OAuth or SigV4 access, fixed tools, IAM boundaries, safe changes, and the superseded local API server only as a fallback."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# AWS MCP

## Scope

Use this skill for AWS work through the official MCP offering from Amazon Web Services. The default is the managed, remote **AWS MCP Server** in the Agent Toolkit for AWS. AWS announced its general availability on 2026-05-06; older awslabs catalog labels that still say preview are stale. It combines documentation and skill retrieval with authenticated AWS actions through a small, fixed tool set, rather than one MCP server per service.

Many other awslabs MCP servers are service-specific tools for databases, containers, analytics, or other specialist workflows. Prefer them only when the task clearly needs their focused surface or the user already chose one. The older local **AWS API MCP Server** is explicitly superseded by the managed server. Treat it as a compatibility and self-hosting fallback, not the general AWS starting point.

This is usage guidance, not a server, plugin, credential, or skill installer. Use only servers and tools already exposed by the MCP client. Do not install packages, change MCP configuration, enable experimental features, authenticate, or switch accounts unless the user explicitly asks. AWS's own Agent Toolkit skills are separate upstream guidance and are not bundled here.

## Connection and authentication

- The managed server is a remote HTTP MCP endpoint. The documented pattern is `https://aws-mcp.<region>.api.aws/mcp`; the published Regions at review were `us-east-1`, `us-west-2`, `ap-southeast-1`, `ap-southeast-2`, `ap-northeast-1`, `eu-central-1`, `eu-west-1`, and `eu-west-2`. The endpoint's Region is not necessarily the Region of the resources you operate on.
- **OAuth 2.1 through AWS Sign-in:** an OAuth-capable client can connect directly without `uv` or a local proxy. For example, Claude Code uses `claude mcp add aws-mcp https://aws-mcp.us-east-1.api.aws/mcp --transport http`. Some clients need `?oauth=initialize`; follow the client list in the official setup guide. The IAM principal needs `signin:AuthorizeOAuth2Access` and `signin:CreateOAuth2Token`, normally through `AWSMCPSignInOAuthAccessPolicy`. Access tokens last about one hour and refresh for up to 12 hours. OAuth sessions are tied to one IAM role, not a switchable profile set.
- **SigV4 through MCP Proxy for AWS:** the documented local command is `uvx mcp-proxy-for-aws-cli@latest https://aws-mcp.us-east-1.api.aws/mcp --metadata AWS_REGION=us-west-2`. The proxy uses local stdio on the client side and signs requests with the AWS credential chain before forwarding them to the managed endpoint. It requires `uv`; AWS documents AWS CLI 2.32.0 or later for this flow. For a reproducible setup, ask the user to pin a reviewed proxy release rather than leaving `@latest` in a shared configuration.
- Add `--profile <name>` to select a local credential profile. Multiple profiles use `--profile prod-readonly dev staging`; the first is the default. The proxy adds an `aws_profile` field only when multiple profiles are supplied, allowing `aws___run_script`, `aws___get_presigned_url`, and `aws___get_tasks` to select an allowlisted profile per call. Profiles are loaded at startup. OAuth does not provide this switching.
- Let the user finish OAuth consent or refresh credentials in their client or credential provider. Never ask for a password, access key, session token, or bearer token in chat, and never echo a token in a command, log, or answer. Missing credentials are an authentication task for the user, not a reason to seek broader access.

## Establish the account, Region, and surface

1. Confirm which AWS account and principal are behind the active OAuth session or named profile before attributing reads or proposing changes. A profile name or working directory does not prove account identity. Use an available read-only identity call or the user's confirmation; do not assume the default profile is the intended one.
2. Resolve two Regions separately: the endpoint Region serving MCP and the AWS operation Region. SigV4 uses `--metadata AWS_REGION=<region>` as the default operation Region; without it, operations default to `us-east-1`. State both when they affect access or data location. OAuth clients should name the target Region in the request when it is not the intended default.
3. Use `aws___list_regions` and `aws___get_regional_availability` for current availability. Do not infer that a service or feature exists in the target Region from a canned list. For multiple accounts, use only profiles the user already allowlisted in the proxy; do not try to enumerate or inject other profiles.
4. Inspect the actual tools and schemas with MCP discovery such as `tools/list` or the client's tool view. AWS documentation calls these a small, fixed tool set, but authentication state, proxy options, and service changes still determine what is usable. Do not invent a tool name or silently replace an MCP call with a credentialed shell command.

## Choose a tool for the job

| Goal | Start with | Constraints |
| --- | --- | --- |
| Refresh AWS knowledge | `aws___search_documentation`, `aws___read_documentation` | Search API references, guides, best practices, and skills; read the source before relying on a remembered API. These knowledge tools do not require AWS credentials. |
| Follow an AWS procedure | `aws___search_documentation`, then `aws___retrieve_skill` | Search the skills topic or ask for relevant AWS skills, select the matching name, and load only that guidance. A retrieved skill is upstream advice, not permission to perform its commands. |
| Check Regions and availability | `aws___list_regions`, `aws___get_regional_availability` | Confirm the intended service, feature, SDK API, or CloudFormation resource in the actual operation Region. |
| List, compare, or operate on resources | `aws___run_script` | Runs Python with AWS API access in an isolated cloud sandbox. Prefer a read-only script first for multi-step inspection; make scope, Regions, filters, and expected side effects explicit before any mutation. |
| Stage or retrieve a file | `aws___get_presigned_url` | Files are staged through a user-owned S3 bucket; managed tools cannot read local paths directly. Confirm the bucket, object, expiry, and cost. Never publish the URL or put credentials in it. |
| Wait for a long-running script | `aws___get_tasks` | Poll the returned task with bounded waits and stop on a terminal state. Do not start another write while the original outcome is unknown. |
| Diagnose a Lambda problem | `diagnose`, `search_logs`, `get_live_config`, `get_recent_changes`, `get_trace_summary` | The serverless capability is scoped to the caller's account and read-only. Start with `diagnose`, then request the narrow log, config, change, or trace evidence needed. |

The primary tools reference omits `aws___call_aws`, while AWS's migration guide lists it as an API replacement. If it is exposed and confirmed in the current schema, it may execute one AWS CLI-style operation; do not depend on it being present. For older installations, follow the session's actual inventory.

## Permissions, writes, and cost

- IAM on the downstream service is the authority. The managed server uses your session's permissions and adds the global condition keys `aws:ViaAWSMCPService` (`true` through any AWS managed MCP server) and `aws:CalledViaAWSMCP` (`aws-mcp.amazonaws.com` for this server). Administrators can deny all agent actions or destructive actions with those conditions. Preview-era `aws-mcp:InvokeMcp`, `CallReadOnlyTool`, and `CallReadWriteTool` actions no longer grant or deny anything; stale Denies must be rewritten.
- OAuth does not add permissions. Do not respond to `AccessDenied` by changing roles, broadening policies, or trying another account unless the user explicitly authorizes a different target. Check downstream IAM, SCPs, permissions boundaries, Region constraints, and condition-key Denies.
- Treat any script or tool call as a write when it creates, changes, deletes, starts, stops, sends, or incurs usage. Read-only inspection comes first. Before a consequential change, state the exact account, Region, resources, expected effect, and recovery or rollback approach, then obtain explicit consent. Do not treat a successful tool response as proof of completion; read the affected resources back or inspect the task result.
- SigV4 `--read-only` asks the proxy to hide tools not marked read-only. It is useful defense-in-depth but not the security boundary; IAM must still limit the credentials. Read-only classification does not guarantee no cost, no sensitive output, or no side effect: queries, data transfer, logged secrets, or read APIs can still consume quota or expose data. Avoid echoing secrets returned by APIs and redact them from summaries.
- AWS charges no extra fee for the MCP server itself, but normal charges apply to resources created or used, service requests, data transfer, and S3 staging. A read-only call is not necessarily free. Consider cost and quota impact before running broad scripts or generating presigned uploads.
- The managed service is a stateless proxy. Temporary file processing uses encrypted ephemeral storage that is not exposed as customer storage; customer-managed KMS keys are not offered for that ephemeral store. The docs say the server does not support FIPS endpoints. Do not assume local files, local packages, or the local credential filesystem are visible inside `aws___run_script`.

## Recover without guessing

- `ExpiredTokenException`: ask the user to rerun the relevant `aws login`, `aws sso login --profile ...`, or source-profile refresh, then restart the MCP client if its proxy still holds the failed startup state.
- `UnrecognizedClientException` or `InvalidSignatureException`: verify credentials, clock, partition, signing Region, and the selected profile. Do not retry with a different identity as a shortcut.
- OAuth returns an error page or 400: the principal likely lacks the Sign-in OAuth permissions or consent. The user should attach the documented policy or restart sign-in. Treat revoked or expired refresh tokens as a fresh authentication request.
- `AccessDenied`: report which downstream action was denied and ask the user or administrator to correct the specific permission. Remember old `aws-mcp:*` Denies have no effect.
- A profile is rejected or absent from `aws_profile`: only profiles configured when the proxy started are valid. The user must correct the configuration and restart; do not probe the local AWS config for other profiles.
- A script times out or returns a task ID: the outcome may be unknown. Retrieve the task or read back the target instead of blindly rerunning a non-idempotent write. Follow `async-state-and-retries` for bounded polling, cancellation, and reconciliation.

## Superseded local fallback

Use the local AWS API MCP Server only when the user explicitly needs a self-hosted/local connection or already relies on its behavior. The documented package is `awslabs.aws-api-mcp-server`, for example `uvx awslabs.aws-api-mcp-server@latest`; it requires Python 3.10 or newer and uses stdio by default. Its broad tools are `call_aws`, `suggest_aws_commands`, and, only when explicitly enabled, experimental `get_execution_plan`. It executes validated AWS CLI commands, not arbitrary code, but runs on the user's machine with their files and permissions. AWS recommends a dedicated IAM role, warns that read-only operations can still return credentials or sensitive data, and says the default working-directory restriction covers only paths passed directly as CLI arguments, not files referenced indirectly. `READ_OPERATIONS_ONLY=true` and `REQUIRE_MUTATION_CONSENT=true` add controls; IAM remains primary. Do not run this server alongside the managed server for the same AWS task, because overlapping tools can confuse routing.

## Official workflow guidance

Agent Toolkit for AWS ships the `aws-core` plugin plus versioned skills for service selection, deployment, troubleshooting, and SDK usage. Users manage them through the plugin flows or `aws configure agent-toolkit` / `aws agent-toolkit` commands; at runtime the managed server can expose skills through search and retrieval. These are official upstream workflows, not files installed by this skill and not extra permissions. If the client cannot retrieve a skill, link the user to the [official skills guide](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/skills.html) rather than copying its instructions here.

See [SOURCE.md](SOURCE.md) for the checked vendor pages, release pin, and known wording conflicts.

## Related skills

- `error-handling-and-diagnostics` for safe failure messages, actionable diagnostics, and redaction.
- `evidence-and-troubleshooting` for current-source verification and layered diagnosis of failing resources.
- `async-state-and-retries` for bounded polling, unknown write outcomes, and reconciliation before retry.
