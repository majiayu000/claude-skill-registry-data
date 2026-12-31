---
name: platform-service-connectivity
description: "Make calls between services reliable. Triggers: timeout, retry, circuit breaker, mTLS, service mesh, 服务间调用, 超时, 重试, 熔断, 服务发现, 泳道路由."
---

# Platform Service Connectivity

Use this skill for service-to-service communication: the service mesh, service discovery, multi-environment routing, retry, timeout and circuit-breaker policy, and the framework middleware that propagates context from hop to hop.

- Code/test changes require self-checks; invoke `code-review` automatically before completion.

It covers introducing or auditing a mesh, choosing a service discovery mode, setting default retry, timeout and circuit-breaker policy, shifting traffic by lane or canary, finding out why service A cannot reach service B, writing connectivity middleware, deciding where mTLS lives, and carrying tenant, lane and log ID across hops.

## Which other skills to load

- **Whether the right signals exist, and how to alert on them,** belongs to `platform-observability`, not here. Load it to see a connectivity failure: Envoy access logs, Kitex or gRPC traces, Prometheus mesh metrics.
- **Shifting traffic during a deploy, promoting a canary, rolling back through a VirtualService, and whether a change is safe to promote from one environment to the next** belong to `platform-release-engineering`, not here. It takes the connectivity policy as input.
- **HTTP handler shape, DB schema, or business contract design must route to `software-architecture`.**
- **Agent and MCP tools** → `llm-inference-integration`: tool catalogs and their caches, MCP tool, resource and prompt semantics, prompt-cache or manifest stability, model-visible schemas, tool-call approval, and authorization at execution time. This skill owns only the network side of a connector: reachability, service identity, the egress policy and allowlist, TLS and mTLS, timeouts and retries, mesh and discovery, and transport observability. It does not decide whether an agent may call a tool.
- **An active incident** → `defect-diagnosis`. Come back here to fix the pattern behind it.

## Two layers

A request from service A to service B passes through two layers that work together:

```
Service A: application code
   │ puts log ID, lane and business context into ctx
   ▼
Framework client middleware (Kitex, Hertz or similar)
   │ copies ctx fields into request headers or the RPC base struct
   │ finds the callee through the chosen discovery mode
   ▼
Service A's mesh sidecar (Envoy)
   │ mTLS, retries, timeouts, traffic policy, lane routing,
   │ circuit breaking, telemetry
   ▼
Network
   ▼
Service B's mesh sidecar (Envoy)
   │ terminates TLS, checks authorization
   ▼
Framework server middleware
   │ reads the fields from headers or the base struct
   │ puts them into ctx for the handler
   ▼
Service B: application code
```

**Each concern has a fixed owner:**

| Concern | Owner | Why |
|---|---|---|
| mTLS | Mesh | Identity belongs to the platform. Applications must not see keys. |
| Connection-level retry | Mesh | Network failures are infrastructure noise. |
| Retry of idempotent business calls | Application or framework client | The application knows what is idempotent. |
| Call timeout (transport) | Mesh and framework client | The mesh sets the ceiling, the client sets the budget. |
| Call timeout (business) | Application | The mesh cannot know the business intent. |
| Circuit breaker | Mesh first, framework as fallback | Outlier detection works at the network level. |
| Load balancing across replicas | Mesh | It is topology-aware. |
| Service discovery | Framework client and platform resolver | The resolver may use a registry, Kubernetes or both. The mesh uses the resulting endpoints and subsets. |
| Routing by lane, environment or canary | Mesh | One source of truth for traffic. |
| Log ID propagation | Framework | The mesh sees it but does not change it. |
| Business context propagation (tenant, user, lane in code) | Framework | The mesh knows nothing about the business. |
| Request authorization | Application (gateway or service) | It depends on business rules. |
| Network authorization (which service may call which) | Mesh AuthorizationPolicy | It is infrastructure policy. |

Most connectivity bugs come from mixing these up. When in doubt: **the mesh is transparent transport, the framework is explicit context.**

## Hard rules

### R1: Every service is in the mesh unless it opts out

- Every service pod runs the mesh sidecar by default (`sidecar.istio.io/inject: "true"` or a namespace label).
- A workload may opt out with an explicit annotation. The documented exceptions are telemetry collectors (they would observe themselves), log shippers (a DaemonSet with hostPath), service discovery or registry pods (they would depend on themselves to start), and the mesh control plane.
- A new service that opts out without a documented reason fails the review.

### R2: The service discovery mode is an explicit choice

- Choose and document one: a registry, Kubernetes, or both. Read `references/service-discovery-choice.md` before you require a registry.
- Application code MUST NOT bypass lane routing with hardcoded cluster URLs or ad hoc hostnames.
- With a registry, lane and weight are in the instance metadata. With Kubernetes, the lane is in pod labels, Services, EndpointSlices and mesh subsets. Both must respect health before they route.

### R3: Lanes separate environments

A lane is a label that isolates traffic: `prod`, `test`, `pre`, a named lane per developer in staging or per test run in integration. It travels through

1. a **request header** at the edge, with one header name across the platform. Treat that name as a constant.
2. a field in **`context.Context`**, set by the framework server middleware
3. the **outbound RPC base struct or HTTP header**, set by the framework client middleware
4. a match rule in the mesh **`VirtualService`** that sends a lane's traffic to its endpoints or subsets
5. **discovery metadata** (a tag in the registry or a pod label), so that callees can be found in the right lane

The lane must survive every hop, including queues. A service that drops it puts every environment at risk.

### R4: Default retry, timeout and circuit-breaker policy lives in the mesh

- With Istio and HTTP or gRPC, the HTTP routes of a `VirtualService` own the request `timeout` and `retries`. A `DestinationRule` owns the connection pool and `outlierDetection`. Other transports use the equivalent that the platform provides.
- Before you configure retries or timeouts, read `references/retry-timeout-circuit-breaker.md` for the field paths, how to choose a single retry owner, and the idempotency checks. They apply to the mesh and the SDK. In particular, a 5xx or missing response alone never proves replay safe.
- The framework client may offer per-method retries or hedging. Its total budget must fit within the caller's remaining time and any platform limit. A longer mesh timeout is a backstop. It does not extend the caller's deadline.
- Application code MAY override the policy for a single RPC, for business reasons. It MUST NOT silently disable the mesh's outlier detection.
- **Budget:** downstream work, attempts and backoff must together fit within the remaining time minus a safety margin (such as 100 ms). Propagate the deadline and cancellation. Never reset to the full budget at a hop.

### R5: mTLS comes from the mesh, and applications cannot turn it off

- The mesh's PeerAuthentication policy enforces STRICT mTLS across the namespace.
- Application code MUST NOT use plaintext HTTP or gRPC between services. Local development may use plaintext without a mesh, but build and staging always test with the mesh enabled.

### R6: The framework's middleware chain is mandatory

Every service uses the client and server suites of the platform framework. Hand-built clients and servers get a review. For RPC, the default chain MUST include:

| Middleware | What it does |
|---|---|
| `ctx_inject` | Reads the log ID from the inbound RPC's headers or base, or creates one on the client side if it is missing, and writes it into `context.Context` |
| `base_inject`, or another way to inject request metadata (client) | Fills the outbound metadata from ctx: `log_id`, lane, idc (data center), cluster and caller identity, in the same shape for every client language. The middleware is mandatory. An in-message `base` struct is not: use it where the platform has standardized it. Otherwise use the headers or metadata that the platform owner has documented, which is the default for ordinary gRPC (see R7) |
| `request_info_log` | Logs each inbound and outbound RPC with method, duration and error code. An environment flag can switch it off for noisy paths |
| `metrics` | A counter and a histogram labeled with the baseline labels, caller and callee identity, and the method |
| `error_handler` | Maps framework errors (timeout, panic, ACL, business) to a stable error-code enum |
| `tracing` (through OTel contrib) | One span per RPC, with parent linkage across services |

If a developer can build a new client or server without these, the framework is broken.

### R7: The platform defines the standard RPC metadata

Where RPC requests support a structured "base" (Kitex `base.Request`, Thrift `Base`, fields in protobuf-backed gRPC requests, or a metadata-only fallback), the platform defines one shape:

```
Base {
  UnixTime  int64           // ms since epoch, as the caller sees it
  LogId     string          // platform log ID
  Caller    string          // caller service identity, such as <owner>.<class>.<env>
  Tags      map[string]string {
    "idc":     <region>,
    "cluster": <k8s cluster>,
    "lane":    <env/lane>,
    // optional: "stress_tag", "shadow"
  }
}
```

The client middleware fills it from ctx, and the server middleware reads it back. **Application code does not touch the base struct directly.**

- **Which carrier?** Ordinary unary and streaming gRPC normally uses HTTP/2 metadata and interceptors. A `base` field inside the message is an option for certain scenarios, not a universal rule. Either way, the metadata must be propagated (R6). The field-number contract applies only to a `base` inside the message. See the Carrier decision in `references/rpc-framework-recipe.md`.
- **Protobuf with a standardized `base` field:** `references/rpc-framework-recipe.md` owns the declarations. This shared source fixes the field name, type and number, the shape of request and response, how exceptions are handled, and where generated files come from. Service repositories and generated packages in any language use them as generated. They must not rename, renumber, retype or replace them.
- **Without protobuf, with metadata only, or with plain HTTP:** a set of headers, also filled by middleware, is an accepted equivalent only if it cites a platform-owner record that can be looked up: a repository path, a URL, a registry ID, a gateway policy or the ID of the owner's test suite. The record must list the exact header names.
  - A reviewer who sees only the diff and cannot look up the record needs a stable reference to it and the exact header names in the diff. With tools to look it up, the reviewer or the owner's test suite may take the names from the record.
  - Then compare the names with the headers that are actually propagated and exposed. Identity headers supplied by the caller must be absent unless there is positive evidence that the caller is authenticated.
  - It is an open gap, not a permitted alternative, if there is no reference, if the reference cannot be found or does not list the names, if the headers are a service's own convention and not the platform's, or if nobody checked them.

### R8: Look at the real request path before you change gRPC `:authority`

HTTP/2 `:authority` carries a URI authority, not a single DNS label. An underscore alone does not prove a gRPC protocol violation. DNS hostnames, certificate identity checks, SDK validation and proxy routing can each have their own constraints. Respect those of the deployed path.

- Before you rename a service or add a rewrite, capture the failing request's authority, the layer that rejects it and its version, and the error or trace.
- A platform may require DNS-compatible service names and enforce that at registration and in CI. But the name in the registry does not have to be the authority on the wire.
- A rewrite in a proxy helps only if the request reaches that filter before the layer that rejects it. It cannot help if the client rejects the request before sending it, or if an inbound parser rejects it before the filter runs.
- Limit a verified rewrite to the affected traffic and explicit authority mappings. Keep the route, TLS identity and authorization checks.

See `references/grpc-authority-workaround.md` for diagnosis, migration and verification.

### R9: Ingress and egress are explicit

- **Ingress:** traffic from outside enters the cluster through a documented gateway (Istio Gateway or Kubernetes Ingress). One default gateway per environment is fine. An ad hoc NodePort is not.
- **Egress:** traffic that leaves the cluster goes through an egress gateway, or the mesh policy explicitly allows it. Internet access is an explicit configuration decision, not a default.
- A service that calls a third-party API declares it. The platform sets up the egress path with mTLS termination, retries and observability.

### R10: Envoy access logs are part of observability

- Mesh access logs MUST include `log-id` and `lane`, read from the request headers.
- They go to the same log pipeline as the application logs, so that the on-call engineer can match what the mesh saw with what the application saw by log ID.
- Turn on `enablePrometheusMerge` (Istio), so that Prometheus scrapes Envoy and application metrics together.

### R11: Long-lived streaming channels need a transport contract

This covers WebSocket, SSE, long polling, and transports with separate read and write channels.

- **State:** make the connection state explicit: idle, connected, reconnecting, closing, closed. Permanent rejections (authentication, not found, protocol) stop retries. Network errors, 429 and 5xx get capped exponential backoff with jitter and a total reconnect budget.
- **Reconnecting** must
  - refresh the credentials
  - keep or send a high-water mark that advances only after a durable apply or write
  - replay only outbound messages that are unconfirmed and whose original principal, workspace, session, policy, capability and auth generation are all still the same. If any of them changed, cancel or fail closed and report that the outcome is unknown. Never replay under fresh credentials
  - deduplicate by a stable event or request ID
  - ignore callbacks from an earlier incarnation of the transport
- **Several sessions in one process:** authentication headers and tokens belong to one transport instance, never to process-wide mutable state.
- **Liveness is not optional.** Define the heartbeat or keepalive interval, the liveness timeout, how to avoid proxy idle timeouts, what happens on sleep and wake, how listeners and timers are cleaned up on reconnect and close, and how long a graceful shutdown drains. A closed transport must release blocked writers and leave no listeners, timers, pings or callbacks behind.
- **Writing** needs backpressure and bounded queues. Serialize batches if the store behind them cannot safely handle concurrent writes. Cap retry-after hints and add jitter. Report permanent failures, messages dropped after too many failures or on close, and what a best-effort flush guarantees. Never silently treat them as delivered.

### R12: A local egress relay carries credentials

This is about a local proxy or relay that injects credentials, changes trust roots, or tunnels subprocess traffic.

- **Binding and failure:** bind only to loopback. If optional setup fails, fail open only as long as no credentials have been accepted or injected. After it has accepted a tunnel with credentials and cannot continue safely, fail closed.
- **Bootstrap secrets:** delete or revoke them only after the listener, the trust bundle and the cleanup path have proven ready, and where possible before you start child processes that have credentials, or accept traffic. Keep them out of the model's context, command-line arguments visible to child processes, logs, dumps, crash reports and fixtures.
- **A local listener for a browser login** carries credentials too.
  - Bind only to loopback, and let the operating system assign the port unless a caller explicitly owns one. Validate the callback path, host and port. Accept only the `state` value of the pending flow. Reject duplicate callbacks, and late ones after a manual fallback, cancellation, timeout, success or failure.
  - A pending HTTP response must have exactly one final outcome. Listeners must remove their handlers and close on every exit path. Never echo callback secrets or authorization codes into child-process arguments, model-visible prompts, logs, telemetry, dumps or fixtures.
- **Trust roots and proxy variables** are scoped runtime state. Give them only to the intended process tree. Add explicit bypass rules for loopback, metadata, private networks, your own control channels, package registries and other direct paths. Never send plaintext traffic through a credential-injecting tunnel unless the protocol explicitly supports it. Runtimes support proxies differently, so test each. Pass on inherited proxy variables only while the parent relay is still the one that should handle this traffic.
- **CONNECT and other byte tunnels** need contracts for parsing and streaming. Limit the header size, reject methods that do not open a tunnel, and keep bytes that arrive before the upstream tunnel is open. Split large payloads, validate the encoding of tunnel frames, and send keepalives within the proxies' idle timeout. Handle partial writes and backpressure for each runtime. Do not write plaintext errors once the encrypted payload may have started. Clean up listeners, timers, sockets and upstream sessions on every close path.

## Workflow

1. **Identity and lane.** Confirm that the lane and the log ID propagate through ctx on every kind of hop: HTTP, RPC and queue. Read the framework middleware, not user code. The RPC base struct or the HTTP headers carry `log_id` and the tags `{idc, cluster, lane}`. A missing tag is a bug.
2. **Mesh policy.** Set PeerAuthentication to STRICT. Give every critical callee a DestinationRule with connection pool limits, connect timeout and outlier detection. In the VirtualService routes, match the lane header to the lane subset and set the request timeout and the retry policy from R4. An AuthorizationPolicy says which services may call which.
3. **Service discovery.** Confirm that the chosen mode is documented (R2).
   - A registry has several replicas and is explicitly not in the mesh. The SDK resolver uses its metadata.
   - With Kubernetes, Services, EndpointSlices and pod labels are the source.
   - The metadata contains `lane`, so that VirtualService subsets can select it.
   - Health checks exist: registry heartbeats or Kubernetes readiness remove unhealthy endpoints within the documented time.
4. **Framework middleware.** Read the module with the default options for clients and servers. Confirm that the chain matches R6 and that nobody can build a client or server without it. Then test: push one callee over the outlier threshold and check that it is ejected and comes back, that the configured layer retries only eligible calls within its budget, and that exhausted calls return a stable error code.
5. **Failure modes.** Answer these for the design:
   - The sidecar crashes, so the pod fails its readiness check. What is configured to happen?
   - The discovery backend is unreachable. Does the resolver use cached endpoints for a limited time, or fail closed by a documented policy?
   - The lane label is lost in transit, and a service calls the wrong environment. How do you detect it?
   - The caller's deadline has passed, but downstream work is still running. Do you hedge or cancel?
6. **Evidence.** Before you call the work done, collect
   - one request traced through at least two services, with the same log ID in the mesh access log, the application log and the trace
   - one artificial outlier: a pod returns 5xx, the mesh ejects it, it comes back when it is healthy, and metrics and access log show this
   - one request with the header lane=test that reaches only instances of the test lane, shown by `upstream_host` in the access log

## Decisions

- **A new retry policy for a service?** Check that a replay is safe and that there is one owner (R4). For retries in Istio, use the matching HTTP route of the VirtualService. If the SDK owns the retries, disable them in the route and verify that. A DestinationRule limits concurrent retries, not the number of attempts per request.
- **Service A times out when it calls service B?** Check three layers in this order: the application deadline (ctx timeout), the framework client timeout, and the mesh request timeout. The smallest one wins. Align them.
- **Is a different service discovery mode needed?** Use `references/service-discovery-choice.md`. Do not require a registry unless the platform needs what only a registry can do, such as draining single instances, lookups from outside the cluster, or federation with an existing registry.
- **mTLS to an external service that is not in the mesh?** Use an egress gateway that terminates TLS, not application-managed certificates.
- **An old and a new registry?** Use them side by side, write to both during the migration, and you must read from only one source in each lane.

## Verify before you call it done

1. **The setup:** the framework's default options include all middleware from R6, PeerAuthentication is STRICT, and every callee that takes part in lane routing has a DestinationRule and a VirtualService.
2. **Identity, live:** a cross-service trace shows the same log ID and lane on all hops, and the mesh access log contains both.
3. **Mesh policy, live:** reach the configured outlier threshold with a pool that is large enough. Check ejection and recovery against the effective policy and the metrics. Checks for consecutive errors happen at once, not only at the next periodic analysis.
4. **Lane routing, live:** a request for a non-default lane is served only by instances of that lane.

If a check fails, the work is interim, not done.

## When you edit this skill

It has to fit any product. Leave out repository, service, namespace and cluster names, internal hostnames and IPs, business and vertical terms, also in header values, tenant types, registry URLs, ingress hostnames, cloud-provider artifact paths, and credentials or example certificates. Before you finish, search the skill for them: any hit means the edit is not done. Common patterns are fine, such as PSM-style identity in the form `<owner>.<class>.<env>`, `traceparent` and `:authority`.

## References

- `references/mesh-architecture.md`: the topology of an Istio-style mesh, sidecar injection, gateways, EnvoyFilter, and what belongs to the mesh or the framework.
- `references/service-discovery-recipe.md`: discovery with a registry (Nacos as the example), instance metadata, lane tags, health checks, and differences between development and production.
- `references/service-discovery-choice.md`: how to choose between a registry, Kubernetes and both, and how to migrate either way.
- `references/service-discovery-migration-playbook.md`: retiring a registry in six phases, with the risks and the rollback for each, the reverse direction with a thin registry for lookups from outside the cluster, and what to avoid.
- `references/framework-middleware.md`: the HTTP and RPC middleware chains for server and client, the RPC base struct, and commands to verify them.
- `references/rpc-framework-recipe.md`: a default suite for Kitex and Hertz: the shared base field and its full schema, context propagation, error codes and their mapping, resolver strategies, latency buckets, CORS defaults that expose the log ID, and server startup and shutdown order.
- `references/multi-env-routing.md`: lanes end to end, VirtualService patterns, queues, stress and shadow tags.
- `references/retry-timeout-circuit-breaker.md`: mesh defaults and SDK overrides, timeout budgets across hops, idempotency, and outlier-detection tuning.
- `references/grpc-authority-workaround.md`: finding out who rejects an authority, telling a naming policy from protocol syntax, and verifying a limited change.
- `references/dual-sidecar-and-traffic-config-center.md`: two sidecars in a pod (mesh and platform), mesh injection by protocol, and traffic settings for each caller and callee in a config center.
- `references/protobuf-http-contract-signals.md`: how to tell whether an HTTP surface is ordinary JSON/OpenAPI or backed by protobuf, the wire-format record, and what needs the owner's approval. The Go, Python, web, mini-program and testing skills point here. Do not define it again for a stack.
- `references/http-response-envelope-contract.md`: the JSON envelope for business responses (`code`, `message`, `data`): its shape, when new services, new routes and existing surfaces adopt it, non-JSON surfaces that document their own contract, and what to avoid. The same skills share it, and each adds only how it defines, implements, consumes or checks it.
