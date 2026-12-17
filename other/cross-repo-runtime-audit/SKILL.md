---
name: cross-repo-runtime-audit
description: Reconcile read-only repository state, MCP capabilities and live Niblit service health across Core, Cloud and registered integrations.
---
# Cross-repository and runtime audit playbook

## Objective
Establish whether the running Niblit instance, its Core and Cloud repositories, MCP capability registry, and dependent services form one coherent deployment. Separate source-tree evidence from process/runtime evidence.

## Required sequence
1. Call niblit_security_status first. Record service ids, health state, transport state, issuer/audience metadata and trace id. Never expose secret values or tokens.
2. Call niblit_list_repositories. Record repository id, canonical path only if already authorized for the current workspace, branch, HEAD, modified/untracked counts and trace id.
3. Call niblit_inspect_repository for each relevant repository in read-only mode. Record exact changed/untracked path inventories and the tool's stated limits. Do not infer line-level diffs from porcelain output.
4. Call niblit_security_audit_list_targets to obtain the explicit scanner target ids.
5. Call niblit_security_audit_repo_health_scan for Core, Cloud and other registered targets. Compare dependency manifests/lockfiles, test inventory, CI signals, Docker ignore rules and configuration indicators.
6. Call niblit_list_capabilities with a narrow filter when possible. Compare the declared capabilities with the MCP server manifests, workspace registry, external exposure and runtime health.
7. Reconcile service endpoints with source contracts. Confirm that each endpoint's process provenance/build identity corresponds to the repository snapshot before claiming source/runtime coherence.
8. Produce a finding register with severity, exact evidence, trace id, confidence, owner and next verification action.

## Evidence classes
- Live runtime: health probes, active tool invocation, process build identity and returned trace ids.
- Repository metadata: branch, HEAD, dirty counts and file inventory.
- Static source/config: schemas, manifests, route declarations, dependency declarations and policy metadata.
- Inference: architectural interpretation that is not directly established by the above.

Never combine these classes into a single unsupported "healthy" claim. A healthy HTTP endpoint does not prove that the expected source revision is running; a dirty working tree does not prove the runtime is using every uncommitted file.

## Critical reconciliation checks
- One authoritative Core command/approval/audit boundary.
- One clear Core-to-Cloud inference and embedding contract with explicit timeouts/fallbacks.
- One memory read/write lifecycle, with persistent store and retrieval bound to the same active instance.
- One trading authority and separate demo/live credentials and execution gates.
- MCP tools have explicit schemas, principal scopes, workspace filters, side-effect metadata and traceable audit records.
- Runtime listeners and MCP subprocesses match registered service manifests and expected build identities.

## Safety
This skill orchestrates read-only governed tools only. It must not call shell, process-control, arbitrary file-write, broker execution, approval or deployment capabilities. Escalate a proposed mutation as a separate engineering-change request requiring operator approval.
