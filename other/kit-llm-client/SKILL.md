---
name: kit-llm-client
description: Use when calling Azure OpenAI or Foundry for generation or typed decisions.
license: MIT
---

# Make model calls predictable

## Procedure

1. Choose the protocol by the result needed. For classification, binary
   gates or ranking, consider the separate
   [Decision 1.1 contract](references/provider-abstraction.md#typed-decisions).
   For generated text, use the chat port in
   [core.py.template](assets/core.py.template). Keep SDKs and gateways in
   infrastructure; do not send chat parameters to a decision endpoint.
2. For chat, call the Azure OpenAI v1 endpoint (`https://<resource>.openai.azure.com/openai/v1/`)
   with `AsyncOpenAI` only for deployments documented to support it. Claude
   uses a separate native API; an operator-owned LiteLLM gateway can translate
   compatible chat requests. Do not add an in-process LiteLLM dependency. Read the
   installed SDK version's documentation for async behavior, default retries
   and exception types; disable SDK retries and map Azure's
   `content_filter` and `context_length_exceeded` errors in the adapter
   ([azure_openai.py.template](assets/azure_openai.py.template)). Send the
   output cap as `max_completion_tokens`; Azure deprecates `max_tokens`. For
   the stateful Responses API, read the Responses API section of
   [references/guide.md](references/guide.md).
3. Address models by job-named aliases resolved to Azure OpenAI or Foundry
   deployments from configuration. Authenticate with Microsoft Entra (managed
   identity and `get_bearer_token_provider`); use an API key only where the
   resource permits it, loaded from the environment or a secret store.
4. Bound input and output (generation tokens or fixed questions and options),
   set a per-attempt timeout and enforce an overall operation deadline.
5. Classify errors as transient or permanent; retry only transient ones with
   capped, jittered backoff that honors Retry-After up to a limit
   ([reliability.md](references/reliability.md),
   [policies.py.template](assets/policies.py.template)).
6. Bound concurrency per deployment, add a circuit breaker, and share rate
   limits across processes through the gateway or a shared store.
7. Check estimated per-request tokens and recorded spend before dispatch and
   account actual usage after each call. The template is not a strict spend
   cap; use a coordinated reservation or provider limit when one is required.
   Price usage from an explicit, reviewed price table.
8. Validate structured output with a typed model, treat truncation and
   refusals as typed errors, and allow at most one repair round for generated text
   ([structured-output.md](references/structured-output.md),
   [structured_output.py.template](assets/structured_output.py.template)).
9. Version prompts and questions. Keep untrusted text in the user message or
   decision state. Record the name, version and served model on every call.
   For optional Langfuse-managed versions, rollout labels and cold-start failure policy, select
   [prompt-management.md](references/prompt-management.md).
10. Log and trace metadata only; keep prompts, completions and provider
    messages out of normal logs and attach redaction to remaining paths
    ([accounting-and-observability.md](references/accounting-and-observability.md),
    [redaction.py.template](assets/redaction.py.template)). With Langfuse,
    redact at OTel export as well as SDK input/output; log filters alone do
    not protect third-party spans, events or other exporters.
11. Send only data required for the task and apply the application's
    retention, residency and privacy policy to every model deployment.
12. Test timeout, refusal, malformed output, rate limiting, outage, budget and
    breaker behavior with protocol-specific fakes. For chat, use the
    [scripted fake](assets/fake_chat.py.template) and the copied tests
    listed in [references/guide.md](references/guide.md).
13. Measure output quality with an evaluation set before changing a prompt,
    model or parameter ([evaluation.md](references/evaluation.md)).
14. Do not claim deterministic output or schema guarantees based only on
    prompt wording or temperature. Qualify roles, temperature, token caps and
    schemas for each deployment; system roles are not universal capabilities.

## Acceptance gates

- No SDK or gateway import outside infrastructure; callers see only core types and
  errors.
- Every request has an output cap, per-attempt timeout, and overall deadline.
- Retries are limited to transient errors, bounded, jittered, and tested.
- Budgets refuse oversized requests before any call; usage and cost are
  recorded per operation, alias and prompt version.
- Structured outputs are validated; malformed, truncated and filtered outputs
  return typed errors.
- Logs contain no prompt or completion content; a test proves it.
- For chat, a request manifest such as
  [llm_request_template.json.template](assets/llm_request_template.json.template)
  documents the operation, alias, prompt version, caps and schema.

## Failure modes

- Duplicate side effects or cost from silent SDK-level retries.
- Sensitive content in logs, traces, or service error messages.
- Unbounded tokens, concurrency, or latency.
- Implicit fallback across deployments or regions with different data terms.
