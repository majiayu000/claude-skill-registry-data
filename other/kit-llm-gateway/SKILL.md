---
name: kit-llm-gateway
description: Use when configuring a LiteLLM proxy in front of Azure OpenAI or Foundry deployments.
license: MIT
---

# Run a model gateway with explicit limits

## Procedure

1. Decide whether a gateway is needed at all; prefer the `kit-llm-client`
   port with a direct adapter until several services need shared keys,
   budgets or quotas ([references/guide.md](references/guide.md)).
2. Pin the gateway release and read its configuration reference for that
   version; record the review date
   ([litellm-proxy.md](references/litellm-proxy.md)).
3. Define job-named aliases in `model_list` mapped to Azure OpenAI or Foundry
   deployments of reviewed model versions: `azure/` for Azure OpenAI,
   `azure_ai/claude-*` for Claude's `/anthropic` endpoint, or the documented
   `azure_ai/` Mistral inference route. `openai/` requires Azure OpenAI v1;
   it is not a universal Foundry endpoint. Clients send aliases only
   ([litellm_config.yaml.template](assets/litellm_config.yaml.template)).
4. Qualify authentication per route; global Azure token refresh is not proven
   for partner models. Use keys only where the resource permits them, or an
   explicitly operator-renewed token after qualification. Reference every
   credential with `os.environ/`; deliver values through the deployment's
   secret store, never in the file, image or compose defaults.
5. Set per-deployment and global timeouts, choose one retry layer, and keep
   cooldowns on.
6. Give each production alias a fallback to an alias that passed the same
   evaluation and shares data terms; no content-policy fallback to another
   deployment.
7. Issue virtual keys per service and environment with allowed models,
   budgets, rate limits and expiry; cap them with key-generation upper bounds.
8. Enable caching only with a TTL and a decision about personalized data;
   send Langfuse traces through the `langfuse_otel` callback with an explicit
   host, `llm_only` span scope and message logging off unless content capture
   is approved.
9. Only the operator runs the stack with pinned images, loopback ports and health checks
   ([compose.gateway.yaml.template](assets/compose.gateway.yaml.template));
   load client settings once at startup
   ([gateway_client.py.template](assets/gateway_client.py.template)).
10. Gate the configuration with
    [check_gateway_config.py](assets/check_gateway_config.py) in CI, then
    verify fallbacks, budgets and traces in a non-production environment.

## Acceptance gates

- The checker exits 0 for the LiteLLM configuration with every production
  alias passed as `--production`, and for the resolved compose images.
- No literal credential exists in configuration, compose files or images.
- Every deployment has a timeout; exactly one layer retries.
- Each production alias has a tested fallback with equivalent data terms.
- Every service uses its own virtual key with a budget and rate limit.
- Callbacks receive metadata only unless content capture was approved.
- Liveness and readiness probes do not call models; model health checks are
  scheduled and their details are not public.
- Every model route is an Azure OpenAI or Foundry deployment.
- Unsupported parameters fail closed; no silent parameter dropping or
  cross-provider refusal fallback. Partner auth and the existing image's
  transformations require live qualification; config tests do not prove them.

## Failure modes

- Retries in client, adapter and gateway multiplying cost and latency.
- Fallback to a deployment or region with different data terms.
- Floating image or model tags changing behavior without review.
- Database overlay silently overriding file configuration.
- A route to a non-Azure provider bypassing data-residency and contract review.
