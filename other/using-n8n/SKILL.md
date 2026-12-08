---
name: using-n8n
description: "When the user wants n8n work: running one of their workflows, building or changing a workflow, checking a run's status and output, or their data tables; Atlas reaches only workflows an n8n admin made available to it, read this before your first n8n step."
---

# Using n8n

## Supported workflow context

the workflows your n8n admin made available to Atlas, their runs, your projects and data tables, and your credentials' names (an n8n admin must switch on MCP access, then make each workflow available in MCP)

Workflows you ask Atlas to run, build or change

## Connection prerequisites

- Your n8n address: The address you open n8n at, on n8n's cloud or your company's own, such as https://acme.app.n8n.cloud. Atlas signs in there.

## Discovery and execution

1. Honor the provider/account the user requested. For this app, use SearchAppActions with app and the requested task words; when an account is named, include connection. Its results come from the current MCP tool list or Atlas's shipped REST catalogue. Inspect the exact input schema, required fields and effects before RunAppAction.
2. If several accounts are eligible and the request does not resolve them, ask which. Keep the selected connection on subsequent calls and recovery. A revoked/denied connection remains unavailable; do not bypass it via another account or browser.
3. Use only currently supported actions. This guide explains usage, not every capability the vendor advertises. The app may satisfy several workflow requirements; check each output independently. Preserve identity, provider evidence, status and timestamps. An address is not verification and an asynchronous job is not a completed result.
4. Calls use the user's credentials through Atlas's connector. Never ask for secrets in chat, copy keys into files/terminal commands or install an upstream vendor CLI. Sign-in takes the user through the existing protected handoff flow.
5. Requested research can use the user's vendor credits within the scope checked by the runtime. Sending, enrollment that can send and campaign launches retain their exact action review. Stacked execution follows those same rules. Draft/research-only requests cannot authorize sending. Unsupported or denied effects remain refused.
6. Validate actual outcomes and report partial or uncertain work. Reconcile a timeout before repeating a charge/write/send. CRM logging failure never authorizes another send. These calls spend the user's own credits, never their Atlas balance. Atlas's own service can do a step this app can't only where it is offered for this user, on a Quote card, never as a silent replacement.

## Multiple operations and composite workflows

Choose the operation for the required result, not a fixed provider order. Inspect inputs, prerequisites, batching, asynchronous polling and all declared effects. One configured workflow can yield contact data, verification, research and qualification, but accept each only with its evidence. Reuse acceptable fresh results and perform only missing requirements. A broad workflow that also sends or changes records requires those effects within the user's actual request.

Tone, targeting and exclusions belong to the current workflow/plan; provider usage remains account-independent. Save lasting workflow changes only when requested and preserve complete personal replacement semantics.

## Unavailable effects

Atlas's connector explicitly refuses these operations; do not propose a workaround.

- archive_workflow
- delete_agent
- delete_data_table_column
- update_agent_integration

Load using-connected-apps for shared account and outcome rules, and read references/workflows.md for the provider task procedure.
