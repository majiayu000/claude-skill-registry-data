---
description: Plan or add durable inventory, player progression, shared storage or a game backend in Unreal C++. Compare SpacetimeDB, Nakama, PlayFab, AWS or an existing API and isolate the selected provider behind a testable interface.
argument-hint: "<persistent feature> [existing service or candidate]"
---

# Add a backend service

Request from the developer — `$ARGUMENTS`

Read `${ECU_ROOT}/skills/unreal-standards/references/backend-services.md`. Run `node "${ECU_ROOT}/scripts/ue-env.mjs"` in the target project. A question about architecture needs only a plan. Keep planning read-only.

1. **Trace one operation.** Identify the writer, readers, lifetime, identity, conflict policy and offline behavior for each value. A transient match value belongs in `/ecu:add-replicated-feature`. Send platform identity or joining a session to `/ecu:add-online-service`. Use local saves if no shared authority is needed.
2. **Inspect the existing stack.** Look at descriptors, module dependencies and existing service interfaces. Record engine version, client and server platforms, hosting constraints and the SDK versions already present. Reuse the current stack where it fits. Never print configuration values containing secrets.
3. **Choose deliberately.** If the service is undecided, compare the smallest viable options from the guide. Give a recommendation, tradeoffs, evidence links and unknowns. Confirm the choice before adding any service. For a missing or unverified SDK, offer an interface and fake only. Never sign up, provision resources, install an SDK or run a live migration as a side effect of planning.
4. **Plan the contract.** For substantial changes involve `ecu:ue-planner`. Show the operation, request ID, expected revision, result, cancellation and reconciliation path. Agree on files, affected modules and tests. Keep database access on the service, and isolate a provider's supported client API in its adapter.
   - For a project-owned API check the adapter, fake and provider against one versioned schema. Exercise an older supported client and an incompatible response before accepting a state change. For vendor APIs verify the installed SDK contract.
5. **Test first.** Have `ecu:ue-test-writer` translate the offline examples into tests against the project's interface. A timed-out acknowledgement must never grant a second reward. Test a stale revision, user switch and a late callback after teardown.
6. **Implement only the agreed scope.** Start with a plain C++ contract and fake. Add the chosen adapter only after verifying its API against the installed version. Confine dependencies to its module. Cancel work and remove subscriptions on shutdown. Marshal UObject changes back to the game thread.
7. **Verify.** Check `node "${ECU_ROOT}/scripts/module-graph.mjs" --path "<projectDir>"`, follow `${ECU_ROOT}/skills/build/SKILL.md` and `${ECU_ROOT}/skills/test/SKILL.md`, then request review from `ecu:ue-cpp-reviewer`. An integration check requires a separately authorized test environment. Do not exercise a production account.

Report the ownership table, provider and compatibility evidence, files changed, offline results, untested platforms, outstanding setup and recovery steps. Separate a fake passing from a live integration succeeding.
