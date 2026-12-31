---
name: llm-inference-integration
description: "Build and debug LLM features: prompts, RAG, agents, evals, cost. Load before reading code. Triggers: 接 LLM, 工具调用, 流式输出, 模型路由, 模型评测与回放, token 成本, 批量推理."
---

# LLM Inference Integration

Use this skill for product backends that call, host, evaluate or operate LLMs and other inference systems. It covers gateways and clients, model and prompt versions, agents and tools, streaming, fallback, token and cost accounting, evals, replay and shadow runs, batch inference, and observability for all of them.

- Code/test changes require self-checks; invoke `code-review` automatically before completion.

## Which other skills to load

- **The service around the model.** If the work is mainly an ordinary service, worker, package or batch job (API, storage, RPC, queues, packaging, tests) with only a little inference, use the skill for its language: `go-microservice-dev`, `python-service-dev`, or `nodejs-service-dev`, which also covers command-line tools. For the design of that service, use `software-architecture`. For a Node.js host, its architecture decisions go to `software-architecture` (the general method and the Node.js/TypeScript part), never to the Go or Python stack defaults.
- **A defect** → `defect-diagnosis` first: a wrong model output, a flaky eval, a timeout, a regression, a fallback that failed, or a problem with a prompt or a version.
- **Work from product goal and PRD to release** → `product-rd-workflow` first. The same goes for AI and algorithm launch SOPs, business acceptance baselines, build-vs-buy ROI, launch gates for new features and iterations, and quality gates that span several algorithms. Once the product gate is defined, this skill owns how inference is implemented and evaluated.
- **High-impact answers or decisions,** where a wrong output can mislead users, affect money, rights or access, or create support or compliance risk → the high-risk resilience gates in `product-rd-workflow`, before you decide on fallback, downgrade or launch.
- **Anything a client shows.** When a change can alter what a client renders or which state, action, or decision path it offers—including strings/templates/config/flags and API/event/schema fields, enums, status/progress, permission/capability signals, defaults, or result shapes—you must load `../product-ui-ux-design/references/delivery-contract.md`, create the applicable full or lightweight record in that contract, and follow its canonical consumer-universe classification, design/test/client handoffs, and terminal-status rules.
- For that record, this inference owner returns only its `producer_record` delta: immutable binding, prompt/model/config/artifact identity, exact command/environment, and API/event/log/output observation.

## Principles

**Check the whole chain.** For an AI capability made of several parts, validate both the part you changed and the full chain that the user sees. A change, for example to retrieval, ranking, parsing, routing, tool use, summarization, streaming or a prompt, cannot pass on its local metric alone if end-to-end answer quality, latency, safety, citations and grounding, or the product acceptance baseline gets worse.

**When patterns conflict,** choose the first of each pair:

| Prefer | Over |
| --- | --- |
| Standard API-compatible payloads behind a provider adapter | A fallback chain that mixes incompatible provider formats |
| Explicit model and prompt versions | Mutable string constants |
| Recorded request and response metadata, with redaction | Calls that nobody can trace |
| Bounded concurrency, timeout budgets and cancellation | Unlimited fan-out |
| Evidence from evals, replay or shadow runs before the rollout | Intuition about a prompt or model |
| For high-impact tasks, a refusal or a visibly degraded answer | A silent switch to a weaker or unapproved model |

**Trust nothing by default.** Treat user uploads, retrieved documents, web content, tool results and model outputs as untrusted data until they are validated. Fail closed at the boundaries for safety, authorization, data integrity and tool execution. Fail soft only for non-critical telemetry and best-effort logging.

## Workflow

### 1. Define the inference contract

- Is it a synchronous response, a stream, an async job, batch inference or an agent workflow?
- Define the input and output schemas, the error model, the timeout budget, the idempotency key and how cancellation behaves.
- Decide what the output is: plain text, JSON, tool calls, citations, embeddings or files.

### 2. Control models and prompts

- For each model, track the provider, name, type, active version, parent version and activation status.
- For each prompt, track the key, the namespace (by system or type), the version ID, status, changelog, variables, defaults, active version and rollback path.
- Keep model selection and prompt rendering out of business handlers.
- If generated content affects users, you must show whether it is a candidate, a draft or needs review before it is published or acted on. Where useful, also show the model, the prompt and policy versions, the status, and cost and usage.

### 3. Build the gateway or client

Load `references/llm-client-gateway.md` for failure classification, conversation compaction, fallback, cooldown and degraded modes, usage and latency accounting, and the design of the prompt cache and its misses.

- **Payloads:** normalize the payload shape in each provider adapter. Remove parameters that a provider or a class of models does not support.
- **Outbound data:** classify every outbound payload before it goes to the provider. Never put sensitive customer data or PII, secrets, tokens, credentials or regulated content into a prompt or a tool argument for a third-party model, or for a model hosted in another data-residency region, unless the operator's policy on data egress, allowed providers and data residency permits it. Minimize or redact these values, or use a self-hosted provider or one in an approved region. This gate applies to the primary inference call itself, not only to logs, fixtures or a reviewer model.
- **Errors first:** define a closed set of failure classes, specify which are retryable, and lock the mapping of each provider with tests against its real error responses. Only then build timeouts, retries with backoff, the fallback order, stream parsing and usage extraction on top.
- **Prompt cache:** design the rendered prompt so that its prefix stays cacheable. Static parts come first, and the prefix is append-only and stable byte for byte. Never change the tool set while an invocation is in flight; between invocations, change it only as a new cache generation. Track the share of input tokens read from the cache for each route. Tokens written to the cache do not count as hits. In agent loops, most of the cost is prefill, so the cache hit rate is a primary metric for cost and latency.
- **Context overflow:** never retry the same payload unchanged. Compact or truncate only down to an approved minimum of required context. Fail closed if the reduction would drop material about safety, entitlements, privacy, permissions, policy, tool schemas, access control or provenance of sources, or source grounding, or if a summary would merge sources with different scopes.
- **Fallback:** on a high-impact route, a fallback needs explicit evidence of equivalent quality, or approval from product or compliance. Otherwise return a clear refusal or a degraded state.
- **Untrusted input:** enforce the trust boundary before retrieved content, tool results or model output are used in a privileged action. Check every agent design for the lethal trifecta: private data, untrusted content and an external channel together. If all three are present, redesign the agent so that they cannot combine. See Safety And Security in `references/retrieval-agent-safety.md`, which also walks through the OWASP LLM Top 10.

### 4. Separate the layers of an agent runtime

This is an acceptance gate for the design and the implementation of every agent that uses tools.

**Name the layers:** bootstrap and routing, runtime assembly, session lifecycle, the model loop of each turn, tool execution, permission decisions, storage of state and transcripts, and recovery and resume.

**Trace representative turns** through every change of state: at least a normal turn, one where permission is denied or has to be asked for, one that resumes or recovers a session, and one where the available tools change mid-run. Each trace must cover the normalized user input, context construction, the projected budget or compaction, model streaming, validation of the tool call, the permission decision, the inserted tool result, the continuation, the final stop condition, writing the transcript, and usage and cost.

**Read the reference for each concern** before you gate it:

| Concern | Reference |
| --- | --- |
| Startup and configuration | `references/agent-runtime-bootstrap.md` |
| Capabilities: modules and plugins, registration, sub-agent providers | `references/agent-capability-composition.md` |
| Turns: the loop, one active turn at a time, cancelling and interrupting, compaction during a turn, errors in the loop, token use of each turn, idle and wake-up, foreground and background, progress, from plan to execution, recaps | `references/agent-turn-lifecycle.md` |
| Sessions and transport: the append-only event log, flushing before a turn counts as final, finding, resuming and forking, token counts after a resume, compaction, history sync, workspace scope, protocol and stdout, settings migration | `references/agent-session-persistence.md` |
| Context that changes during a run: updates and staleness | `references/agent-context-freshness.md` |
| Hooks: events and matchers, decisions to allow, deny, ask or block, precedence over built-in approval, timeouts and input of command hooks, trust in the output of hooks and classifiers, hook configuration, hooks after a turn | `references/agent-lifecycle-hooks.md` |
| Commands and host: shell, file system, sandbox and the one place that resolves its policy, network egress, command-policy rules, approval and escalation of a command, control of the operating system or GUI | `references/agent-command-sandbox.md` |
| File edits by the model | `references/agent-file-edit-protocol.md` |
| Tools: exposure and authorization, also for side effects, searchable dynamic tools, parallel execution, code mode, connectors, search, output artifacts | `references/agent-tool-dispatch.md` |
| Credentials: secrets, browser login, refresh in remote sessions | `references/agent-credentials-auth.md` |
| Extensions and skills: installing, reloading, untrusted manifests and content | `references/agent-extensions-skills.md` |
| Instructions: how the layers are assembled, slash commands and skills | `references/agent-instruction-composition.md` |
| Input: typing, pasting, media, voice, scheduled prompts | `references/agent-input-ingestion.md` |
| Editors and IDEs | `references/agent-ide-integration.md` |
| Messages between agents | `references/agent-messaging.md` |
| Tasks: control, state safety, recovery | `references/agent-task-orchestration.md` |
| Automated approval, and questions that the model asks the user | `references/agent-approval-auto-reviewer.md` |
| Memory: durable, per-query and shared; untrusted recall; boundaries for file access and sync | `references/retrieval-agent-safety.md` |

**Set limits for long-running agents:** iterations, wall-clock time, tokens generated, total tokens or cost, context utilization, and the maximum that a turn or a tool result may add. Define what compaction must preserve, what a checkpoint guarantees, what happens when a budget is exceeded, and how to cancel and resume. A loop that works only while the process and the context window stay healthy is not ready for production.

### 5. Collect evidence before the rollout

**Evals**

- Build eval datasets with an expected output or a rubric.
- Before a rollout, compare accuracy, latency, token cost, success rate, safety failures and examples of regressions.
- Use the scores of an LLM judge in a decision only if you recorded its bias controls (position, verbosity, self-preference), its calibration against human judgments, and a confidence interval. Before you measure the reliability of an agent, declare whether you mean pass@k (at least one of k runs passes) or pass^k (all k runs pass). See Eval Reliability in `references/model-prompt-evaluation.md`.
- For a chain with several stages, map the real stages from the source code before you accept each one. List what a change to one stage can affect, and report component metrics and end-to-end metrics separately. The launch decision follows the product acceptance baseline, not the best component metric.

**Replay, shadow, A/B and canary runs**

- Use replay and shadow comparison for model or prompt changes that can affect the quality users see.
- Freeze the comparator, thresholds, sample scope and stop rules before the run. Never define success after you have seen the results.
- Record the request and response metadata you need to reproduce a result, with redaction.
- Recorded fixtures of model or tool output determine what a test sees. Do not treat them as an ordinary cache. Normalize volatile paths, timestamps, IDs, counts, durations, costs and path separators before you compute a fixture key or write a fixture. Redact sensitive values before you hash, commit, log or compare. In CI, a missing fixture fails the test, unless record mode is explicitly enabled.
- Replayed messages, streamed or not, must get unique runtime IDs and keep the order of events. Restore usage and cost only for the same combination of request, model, prompt and tools, and count them once. Otherwise fixtures can hide usage that is reported twice, stale transcripts or a drifting live dependency.

**Runs against the real model**

- Tests without a provider key prove only the plumbing. Only a run against the real model gives confidence in integration, routing and deployment. The most valuable one is a smoke test that starts the assembled product, sends one prompt and checks the real side effects, such as files written and actions of tools. It catches products that are broken even though all unit tests are green.
- The live model chooses its own tools. So run this test only in an isolated test tenant or workspace, with resources that belong to the test, least-privilege credentials, and an explicit allowlist of reversible tools. Never allow production credentials, or any capability that destroys data or changes external systems, unless a separately authorized and bounded test needs them.
- The result is not deterministic, and it does not prove correctness by itself. Claims about correctness rest on deterministic evals and regression gates with assertions. A run against a third-party model that you do not control counts as `weak` evidence in the evidence classes of `testing-strategy`.
- Tests that need a provider's credentials may skip themselves without them, so that CI and contributors without a key can work. A local or self-hosted model without a key simply runs. But a skipped with-key test is **not run**, never "passed". Report it separately. Skipping is for missing credentials, not for saving money: if the team owns the model or inference is cheap, do not ration real runs.
- **A claim about acceptance, release or completion that depends on the live model** needs a designated live-model job that really ran this smoke test on the candidate and did not skip it. Bind the result to the exact candidate tree or artifact and to every input you can control or observe: provider and model identity, and the generation of dependencies, configuration, deployment and environment. If a third-party provider does not expose a generation, meaning which weights and serving stack answered, record the identity and this limitation, and carry the remaining risk of drift as `weak` evidence. If any recorded input changes, the result is void and the gate runs again. A green run without a key cannot replace it.

### 6. Operate at capacity

- Limit concurrent calls and batch sizes. Use async queues or job state for long-running inference.
- For generative routes, you must declare a latency SLO for each phase: time to first token (TTFT), time per token after the first (TPOT) or inter-token latency (ITL), and end to end. Base capacity gates on goodput, meaning requests that meet every SLO, not on raw throughput. Send volume that is not latency-sensitive to the provider's batch endpoint.
- For hosted inference, define autoscaling, the maximum number of in-flight requests, the batch wait timeout, health checks, warm-up, and what happens if a model fails to load.
- Register or expose hosted inference only after it has proven ready in its actual serving mode. Preserve service metadata, request and log IDs, version routing, heartbeats and deregistration, and bound both shutdown and polling.
- For streaming, define timeouts, cancellation, provider errors, the end of a successful stream, whether partial content is saved, closing the reader, and reading usage and cost after the stream has been consumed.
- Export metrics for each model and route. Alert on timeouts, fallback spikes, unusual token costs, parse failures and quality regressions.
- Before the ramp, define which drift signals apply after launch (input distribution, rate of refusals and missing answers, types of errors, latency, cost, timeouts and failures, third-party anomalies), each with thresholds by severity, a time limit for the response and an owner. Before you gate on a shift, attribute it: compare with a control group or current production, and rule out causes such as season, abuse or a changed traffic mix. A crossing at gate severity must pause the ramp, not only raise an alert, with hysteresis and limits on the blast radius.

Read `references/inference-capacity-operations.md` for the terms, the options for serving, the batch contract and the drift signals.

## When you add a rule to this skill

Keep only mechanisms that work in any product, such as registries, protocols, safety boundaries, evaluation methods, budgets and audit trails. Leave out product-specific prompts, labels and datasets, provider branding, internal URLs, repository paths, business metrics and terms, user identifiers and one-off scripts.

## References

The table in step 4 lists the references for agent runtimes. Read the others when the work touches their topic:

- `references/llm-client-gateway.md`: gateways and clients, provider adapters, fallback, streaming, usage accounting, prompt cache design and misses, call records.
- `references/retrieval-agent-safety.md`: RAG retrieval and grounding, agent loops, the building blocks of agent SDKs, tool execution, agent skill systems (loading, routing, trust, sandbox), MCP integration (primitives, server trust, tool poisoning, rug pulls, confused deputies, authentication), defenses against prompt injection, and output safety.
- `references/model-prompt-evaluation.md`: registries for prompts and models, versions, activation and rollback, eval reports, replay and shadow rollout.
- `references/inference-capacity-operations.md`: hosted inference, batch serving, provider batch endpoints, concurrency limits, async jobs, capacity tests and operation.
- Launch templates, business acceptance baselines, build-vs-buy ROI and launch gates are in `product-rd-workflow`. Do not duplicate them here.
