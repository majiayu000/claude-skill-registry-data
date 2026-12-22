---
name: azure-mcp
description: "Use when a task needs Azure subscriptions, resource groups, resource inspection or changes, diagnostics, or Azure workflow guidance through Microsoft's official unified Azure MCP Server; covers local stdio and self-hosted HTTP, Entra authentication, tool modes, read-only and consent controls, safe changes, and version pinning."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Azure MCP

## Scope

Use this skill for Azure work through Microsoft's official **Azure MCP Server** in [microsoft/mcp](https://github.com/microsoft/mcp/tree/main/servers/Azure.Mcp.Server). One server exposes the broad Azure tool surface, including subscriptions and resource groups, storage, Key Vault, databases, monitoring, resource management, and deployment-related tools. It is not a collection of unrelated MCP servers.

The normal mode is local, first-party, developer use over stdio. Remote HTTP is supported for a self-hosted deployment, not by assuming a generic Microsoft-operated public URL. Microsoft says the local server is for developer use inside an approved environment, and its security guidance says not to use local deployment with production data or production credentials.

This is usage guidance, not an installer or permission grant. Use the server, version, mode, naming, and credentials already configured by the user. Do not install packages, edit MCP configuration, change authentication, enable extra namespaces, install Azure Skills, or disable safeguards unless the user explicitly asks. Official Azure Skills are separate upstream guidance and are not bundled here.

## Version and connection choices

- Prefer a reviewed stable pin. The documented Node.js pattern with explicit settings is `npx -y @azure/mcp@3.0.3 server start --mode consolidated --read-only`. Official examples often use `@latest`, but at review npm's `latest` tag resolved to `4.0.0-beta.14`, not a stable release. Use 4.0 beta only when the user deliberately accepts preview changes; do not silently upgrade a stable setup to it.
- The npm package `@azure/mcp` is published by Microsoft and requires Node.js 22 or newer. Other official distributions include NuGet `Azure.Mcp` through the .NET 10 SDK `dnx` command, `msmcp-azure` through `uvx --from msmcp-azure azmcp server start`, and the container image `mcr.microsoft.com/azure-sdk/azure-mcp`. Availability of a binary or transport depends on the distribution and release.
- Local stdio needs no inbound MCP authentication: the client starts the server and the server calls Azure as the signed-in developer. Azure Identity tries the environment, Visual Studio, VS Code, Azure CLI, Azure PowerShell, Azure Developer CLI, and interactive browser credentials in order. `az login` is the usual local setup. Pin one provider when needed with `AZURE_TOKEN_CREDENTIALS`, for example `AzureCliCredential`, or use the supported OS broker option. Never ask for or print a password, client secret, access token, or key.
- Remote HTTP is for a server host such as Azure Container Apps. Every inbound call needs an Entra ID bearer token. A delegated user flow requires the `Mcp.Tools.ReadWrite` scope; an application flow requires the `Mcp.Tools.ReadWrite.All` app role. Outbound access defaults to On-Behalf-Of, exchanging the user's token for a downstream token; the hosting-environment identity strategy uses the server's managed identity instead. An application-only token cannot use On-Behalf-Of. The official Foundry and Copilot Studio deployment templates configure these combinations. Do not expose local stdio as a network service or invent a remote endpoint.
- `--cloud` selects the Azure authority environment: `AzureCloud` by default, `AzureChinaCloud`, or `AzureUSGovernment`. There is no single global resource-Region switch; operations take the target resource's location or Region where applicable. A custom authority URL changes only authentication authority behavior, not every service endpoint, so do not use it as a generic Region target.

## Resolve the scope and exposed tools

1. Resolve the tenant, subscription, and often resource group before a read that matters or any write. Tools normally accept a subscription ID or display name and a tenant ID or name. Without an explicit subscription, the server uses the Azure CLI profile default or `AZURE_SUBSCRIPTION_ID`; tenant falls back to the signed-in default. A working directory suggests nothing about Azure scope. When several identities or tenants are available, confirm the intended one rather than accepting whichever token succeeds.
2. Inspect the tools actually listed for this session and their input schemas. The surface depends on server version, mode, namespace or tool filters, read-only setting, and some tools are local-only. Do not invent a tool name, assume a beta tool exists in the stable pin, or silently replace a missing MCP tool with a credentialed CLI or raw REST request unless the user asks for that fallback.
3. Use modes deliberately. `namespace` is the default: one routing tool per Azure service, with operations selected internally. `consolidated` groups related operations into intent-named tools and is recommended by Microsoft for AI agents. `all` lists individual tools separately; its count is large and release-dependent. `single` exposes one `azure` router. Expose only what the task needs with repeatable `--namespace storage` or specific `--tool` names; `--tool` switches to `all` mode and cannot be combined with `--namespace`.
4. Discover without executing. Standard MCP `tools/list` shows exposed tools and schemas. The built-in inventory capability can answer "Show me all available Azure MCP tools." From the CLI, `azmcp storage --learn`, `azmcp storage account --learn`, or `azmcp storage account list --learn` returns command metadata without an Azure operation. In namespace routing, `learn=true` with an empty `intent` lists available commands. A nonblank `intent` can trigger sampling or execution even with `learn=true`; keep discovery intent blank.

## Choose the right surface

Tool names below are individual examples verified for the stable command reference. Exposed names differ in namespace, consolidated, and single modes, so always map them to the actual schema.

| Goal | Start with | Constraints |
| --- | --- | --- |
| Find accessible subscriptions or resource groups | `azmcp_subscription_list`, `azmcp_group_list` | Read-only discovery. Confirm the user's intended subscription before descending into resources. |
| Inspect storage | `azmcp_storage_account_get`, `azmcp_storage_blob_get` | Start with account or container metadata. Follow returned cursors or paging fields; one page is not proof of the complete inventory. |
| Create or change storage | `azmcp_storage_account_create` or the advertised update operation | These are writes with billing and possibly security consequences. Confirm SKU, location, network exposure, identity, and rollback before calling. |
| Handle secrets, keys, or certificates | Tools in the `keyvault` namespace | Results can be sensitive. Invoke only for the requested object, avoid placing values in summaries or logs, and expect a confirmation prompt where the client supports elicitation. |
| Ask for a cross-service workflow | Consolidated tools such as `get_azure_databases_details` or `deploy_azure_resources_and_applications` | Intent names are routing aids, not proof of safety. Read the selected tool's description and annotations; a deploy tool is not a read. |
| Run a CLI command family for discovery | `azmcp` command plus `--learn`, or namespace tool `learn=true` | Metadata only when no operation intent is supplied. Do not use this to bypass disabled or unexposed capabilities. |
| Diagnose application or resource behavior | The advertised monitor, app-service, or other service tool | Check the exact resource and time window, keep queries bounded, and separate observed telemetry from hypotheses. Returned portal links or generated artifacts do not change state by themselves. |

The documented modes and tool names change across major versions. In particular, 4.0 beta includes a much broader inventory than the stable line; do not hard-code or promise a tool count in a reusable workflow.

## Protect the account and recover

- Azure RBAC on the target resource or ARM scope is authoritative. The server acts with the user's delegated identity or its configured managed identity and cannot grant more. Missing permissions are a reason to report the exact role gap, not to expand a role, switch tenants, or reuse another credential. Local use can inherit broad developer rights, so least-privilege roles and a non-production target are the safe starting point.
- `--read-only` filters the exposed list to operations marked read-only and applies in every mode. Annotations such as `Destructive`, `ReadOnly`, `Secret`, `Idempotent`, and `Local required` are hints, not an authorization system. Read the tool description and schema; do not treat a missing annotation or a read-like name as proof of safety. Read-only monitoring or diagnostic queries can still incur service charges or return sensitive data.
- Treat creates, updates, deletes, starting or restarting workloads, role assignments, backup changes, failovers, messages or email sends, and log ingestion as writes. Some backup immutability settings can be irreversible, and failover changes availability. Before a consequential call, state the tenant, subscription, resource, expected effect, cost or availability impact, and recovery plan, then obtain explicit consent. Read the affected resource back after success; a successful response is not the same as verified state.
- Keep elicitation enabled for tools that can expose secrets or credentials. `--dangerously-disable-elicitation`, `--dangerously-disable-http-incoming-auth`, and the SSRF-protection disabling options remove important controls and must not be enabled just to make automation smoother. If the client cannot elicit confirmation, ask the user interactively or defer the sensitive call. Credential-bearing responses need special care; follow `error-handling-and-diagnostics` for logging and redaction.
- The package is open source under MIT, but Azure usage is not free by default. Creating or changing resources, data operations, queries, log ingestion, messaging, egress, and storage can incur charges. A read-only or pricing lookup is not a billing guarantee. Prefer bounded scopes, time windows, page sizes, and namespaces before broad subscription or tenant queries.

Recovery is specific to the failure:

- `401 Unauthorized` usually means no valid token, an expired session, or a resource policy that disables local authorization such as access keys. Ask the user to reauthenticate with their approved credential method, then retry the read. Do not ask the user to paste secrets.
- `403 Forbidden` usually means missing RBAC at the resource group or subscription scope, a wrong subscription or tenant, or an unintended signed-in account. Confirm and state the target explicitly, inspect role assignments, and let the user choose another available identity if intended. `AZURE_MCP_ONLY_USE_BROKER_CREDENTIAL=true` can prompt for account selection where supported.
- `400` or a validation error: correct names, IDs, types, and options against the current schema. A missing namespace, local-only tool, or version mismatch is a configuration choice for the user, not permission to widen the surface silently.
- Remote failures: verify the inbound token's tenant, audience, and scope, then the selected outbound strategy. Delegated user tokens may use On-Behalf-Of; hosting-environment identity can serve delegated or application clients. Check that the endpoint is one the user or team provisioned and that TLS is valid.
- Timeout or unknown outcome after a write: do not blindly resend it. Read the target or operation state back first and let `async-state-and-retries` govern bounded retries. Destructive Azure operations do not have a universal undo.
- Before troubleshooting further, confirm the pinned package and server version with a supported version-reporting surface. Prefer the stable line for production-adjacent work and review release notes before any upgrade; preview features can change names, authentication behavior, and schemas.

## Official workflow guidance

Azure Skills are a separate plugin marketplace from the MCP server. The core plugin is `azure@azure-skills`; it includes `discover-azure-skills` and a prepare, validate, deploy workflow: `azure-prepare` produces `.azure/plan.md` for approval, `azure-validate` checks the plan and permissions, and `azure-deploy` acts. Specialized plugins include cost, Kusto graph, Azure Local, and Foundry IQ. Installing the MCP server does not install these skills, and this repository does not bundle or install them. Point the user to the [Azure Skills overview](https://learn.microsoft.com/en-us/azure/developer/azure-skills/overview) and [installation guide](https://learn.microsoft.com/en-us/azure/developer/azure-skills/install), and treat their instructions as upstream guidance rather than authorization.

See [SOURCE.md](SOURCE.md) for checked releases, vendor documentation, and observed contradictions.

## Related skills

- `error-handling-and-diagnostics` for safe failure messages, actionable diagnostics, and redaction.
- `evidence-and-troubleshooting` for current-source verification and layered diagnosis of failing resources.
- `async-state-and-retries` for bounded polling, unknown write outcomes, and reconciliation before retry.
