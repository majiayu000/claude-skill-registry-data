---
name: sandvisor-testing
description: |
  Defines the integration-first testing strategy and anti-bloat test discipline
  for Sandvisor. Use whenever planning, writing, reviewing, or refactoring
  automated tests across Sandvisor.Core, Sandvisor.Service, Sandvisor.GuestAgent,
  Sandvisor.Cli, and Sandvisor.App.
---

# Sandvisor Testing Strategy

## 1. Core Philosophy: Integration First

Sandvisor's real failure modes live at OS, virtualization, IPC, and process boundaries, not inside trivial getters or pure data containers. Therefore, testing prioritizes real integration tests over low-value unit tests.

### Where to invest test effort

1. **Real integration tests (primary focus)**
   - **Storage (`virtdisk.dll`)**: Create real VHDX base/differencing chains, enforce parent read-only locks, verify snapshot branching and rollback, and verify offline compaction and ephemeral disk deletion on teardown.
   - **Virtualization & Networking (HCS / HCN)**: Validate serialized HCS/HCN JSON payloads against live host APIs (`computecore.dll`, `computenetwork.dll`), verify Air-Gapped (no vNIC) and Internet-Only NAT + VFP ACL isolation behavior (blocking RFC1918/host while allowing external DNS/HTTPS), and verify VMMS certificate bootstrapping.
   - **IPC & Privilege Boundary**: Exercise real Named Pipe client-server exchanges between `Sandvisor.Cli`/`Sandvisor.App` and `Sandvisor.Service`, verifying caller SID authorization and rejection of unauthorized clients.
   - **Cross-VM Control & Lifecycle**: Exercise real HvSocket loopback tunneling, `Sandvisor.GuestAgent` command dispatch, Plan 9 + WinFsp read-only mount enforcement, and Windows Job Object multi-process-tree exit detection (`JOB_OBJECT_MSG_ACTIVE_PROCESS_ZERO`).
   - **Desktop UI Workflows**: Use Avalonia headless integration tests to verify real user journeys (Home drag-and-drop path intake, `C:\Program Files` warning flow, quick intent toggle propagation, and view navigation).
2. **Targeted unit tests (only where pure logic is genuinely non-trivial)**
   - Complex pure logic that is awkward to exhaustively test end-to-end: ACL rule synthesis, VHDX parent-child chain resolution and cycle detection, lifecycle state machine transitions, and CLI argument / registry path parsing.

## 2. Explicit Anti-Patterns (Do Not Write These)

- **No tautological or mock-heavy unit tests**: Do not write unit tests for auto-properties, simple DTOs, constructors, enum mappings, or thin pass-through wrappers where mocking everything leaves nothing real under test.
- **No contrived edge-case obsession**: Do not fabricate dozens of unrealistic boundary permutations just to inflate test counts or coverage percentages. Test realistic happy paths, concrete failure modes, and real security boundaries.
- **No duplicate testing of the same behavior**: Test each invariant once at the layer where it delivers the highest confidence. Do not re-verify the exact same validation rule across unit, service, and UI tests.
- **No meaningless hash or brittle byte-snapshot checks**: Never assert SHA/MD5 hashes of serialized JSON, generated XML, or arbitrary outputs in tests. Assert meaningful behavioral or structural invariants instead (for example, that the generated HCS JSON creates a bootable VM or contains the required ACL rule).
- **No speculative internal shim or dead-wrapper tests**: When an internal contract or IPC type changes, replace the code and its tests cleanly in one pass instead of testing obsolete internal wrappers or speculative fallbacks. For persisted `state.json`, SQLite schema migrations, and cross-version release upgrades, follow `.claude/skills/sandvisor-upgrade-lifecycle/SKILL.md` and test the real migration path.

## 3. Test Organization and Hygiene

- Use **xUnit** (or `Microsoft.Testing.Platform` with xUnit v3) compatible with .NET 10.
- Tag tests cleanly with traits so environments run the right suite without skipping silently:
  - Default suite: fast deterministic integration tests (Named Pipes, Job Objects, VHDX on temp dirs, JSON schema serialization, Avalonia headless UI).
  - `[Trait("Category", "PrivilegedHyperV")]`: live HCS/HCN/VM/HvSocket integration tests requiring elevation and Virtual Machine Platform.
- **Zero leaked host state**: Every integration test that creates temporary VHDX files, HCN networks/endpoints, compute systems, or registry keys MUST clean them up deterministically in `IAsyncDisposable.DisposeAsync` (even on assertion failure).
- Keep every test self-contained, readable, and named after the real behavior it verifies (`EphemeralSandbox_DeletesDifferencingDisk_AfterProcessTreeExits`).
