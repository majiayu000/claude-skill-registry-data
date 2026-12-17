---
name: niblit-mcp-operations
description: Design, inspect and operate Niblit's MCP transports, OAuth clients, tunnels and multi-runtime routing without moving authority out of Core.
---
# Niblit MCP operations
## Purpose
Maintain a stable, authenticated MCP interface for ChatGPT, Gemini, Freebuff, local models and Niblit-owned agents. MCP is a transport and capability-discovery layer, never a second authority.
## Architecture invariants
- Core owns identity, principal resolution, roles, scopes, workspace access, approvals, task lifecycle and audit.
- MCP transports call Core-owned governed capabilities; they must not call broker, MT5, trading, memory or desktop internals directly.
- VPS and desktop are distinct execution nodes. A fallback node does not inherit the primary node's permissions.
- Keep broker/MT5 adapters private and loopback-bound unless a separately reviewed network contract requires otherwise.
- Use separate credentials and principals per client and environment. Never share an operator token with an MCP client.
- Tool discovery is not permission. A listed tool can still be refused by Core.
## Required inspection sequence
1. Identify each MCP server, host, process, source revision, bind address, port, transport and service owner.
2. Inspect repository status, HEAD and diffs before editing; preserve all existing changes.
3. Read the MCP manifest, tool schemas, OAuth metadata, issuer/resource/audience settings, scopes and client profile.
4. Compare advertised tools with the live tools/list result and Core's governed capability registry.
5. Probe health, protected-resource metadata, authorization-server metadata and unauthenticated challenge behaviour.
6. Test OAuth authorization-code + PKCE S256, callback validation, token exchange, refresh rotation and revocation using a dedicated test client.
7. Verify the access token is bound to the intended issuer, audience/resource, principal and minimum scopes.
8. Invoke one harmless read-only tool and confirm the Core audit receipt and trace correlation.
9. Record evidence class: source, configured, live or inferred. Never treat a health endpoint as proof that the intended build is running.
## OAuth and endpoint rules
- Use HTTPS for public MCP endpoints. Prefer private authenticated tunnels when public ingress is unnecessary.
- Publish accurate OAuth protected-resource and authorization-server metadata.
- Use authorization code with PKCE S256; validate redirect URI exactly; use one-time, expiring authorization codes and state.
- Support refresh-token rotation and revocation. Advertise refresh/offline scope only when the server truly implements it.
- Validate issuer, audience/resource, expiry, signature, principal and scopes on every request.
- Fail closed when auth configuration is missing, invalid or ambiguous.
- Do not solve stale/duplicate consent requests by disabling consent, weakening PKCE, broadening scopes or accepting arbitrary redirect URIs.
## Primary/fallback topology
- Primary VPS endpoint may expose only capabilities intentionally hosted and authorised there.
- Desktop fallback routes to the local Core and desktop control facade under its own principal and approval policy.
- Failover must be explicit, observable and reversible; never silently reroute an execution-capable request to a different authority.
- Health checks must distinguish transport reachability, Core reachability, auth readiness and tool readiness.
## Change and acceptance process
- Make changes in an isolated deployment copy or new branch/worktree when the source tree is dirty.
- Do not reset, clean, stash, stage, commit or overwrite user work.
- Require an operator-approved change record for endpoint exposure, firewall changes, OAuth client changes, service restarts or deployment.
- Acceptance requires endpoint discovery, auth challenge, valid OAuth round-trip, refresh/revoke, read-only tool invocation, Core audit receipt, trace ID and negative tests for wrong audience/scope/principal.
- Report exact URLs and tests only when verified. Redact tokens, secrets, client secrets, private keys, codes, state and authorization headers.
