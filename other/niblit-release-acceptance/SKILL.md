---
name: niblit-release-acceptance
description: Verify Niblit builds across repositories and runtime services using evidence-led acceptance gates and reproducible test receipts.
---
# Niblit release acceptance
## Purpose
Determine whether a Niblit release is actually buildable, deployable and usable. A source edit, healthy port, dev preview or successful package command alone is not a release.
## Preflight
1. Identify all participating repositories and their source-of-record paths.
2. Record branch, HEAD, upstream divergence, modified files, untracked files and relevant diffs.
3. Preserve every existing worktree. Never reset, clean, stash, stage, commit or overwrite without explicit instruction.
4. Identify the intended build profile, target hardware/OS, runtime dependencies, model assets and environment variables by name only.
5. Separate source configuration, deployment configuration and live runtime state.
## Verification ladder
1. Static: schema validation, manifest consistency, dependency lock integrity, type/lint checks and secret scanning.
2. Unit: targeted tests for each changed contract.
3. Integration: service-to-service contract, auth, persistence, error propagation and trace correlation.
4. Runtime: process identity, listener ownership, health, readiness and model/provider identity.
5. User journey: launch the actual packaged build and verify the requested workflow on target hardware/device.
6. Packaging: inspect archive contents, version, signatures/checksums, included assets, configuration defaults and upgrade path.
7. Recovery: prove safe stop, restart, rollback/recovery plan and state preservation.
## Evidence discipline
- Record exact command, exit code, duration, test count and relevant output.
- Distinguish passed, failed, skipped, blocked and not-run.
- A service health response proves only that endpoint responded; it does not prove source revision, correct authority or user-facing workflow.
- A build artifact is not verified until its exact path, size, hash and package identity are inspected.
- Never fabricate test output, screenshots, signatures, telemetry or runtime status.
## Release gates
- No unresolved critical security or authority-boundary defect.
- One authoritative trading owner; demo and live are separate, explicit environments.
- Core owns approvals, principal policy and audit.
- Model identity and inference routing match the actual running provider.
- Memory writes preserve Core provenance and canonical ownership.
- MCP exposure is authenticated and least-privilege.
- Android/Desktop UI uses the same backend contracts and does not invent local authority.
- User-facing build launches and passes the requested end-to-end acceptance path.
## Reporting
Provide a release ledger with commit/revision per repository, dirty state, build artifact identity, tests and exit codes, runtime evidence, known blockers, rollback plan and exact next acceptance action. Do not call a release complete while any required gate is unverified.
