---
name: sandvisor-upgrade-lifecycle
description: |
  Defines release versioning, non-destructive state.json and SQLite telemetry
  migrations, VHDX parent immutability, GuestAgent hot-update, hibernated .vmrs
  compatibility, and Setup installer upgrade hardening rules for Sandvisor. Use
  whenever changing versioning, persisted schemas, VHDX storage chains,
  GuestAgent deployment, hibernation restore, or installer upgrade flows.
---

# Sandvisor Upgrade Lifecycle & Release Compatibility

Sandvisor upgrades MUST be non-destructive for user sandboxes, templates, base images, telemetry history, and host configuration. Follow these rules whenever modifying versioning, persisted formats, virtualization storage, guest-agent deployment, saved-state restore, or the Setup installer.

## 1. Single Source of Truth for Versioning

- **Canonical pipeline**: Git release tag (e.g., `v1.0.0`, `v1.0.1`, `v1.0.0-beta.1`) -> `scripts/Build-Installer.ps1 -Version <version>` (falling back to `<Version>` in `Directory.Build.props`).
- **Unified PE & UI metadata**: `Build-Installer.ps1` strips any optional leading `v`, derives a clean 4-part numeric version (`Major.Minor.Patch.Revision`, e.g., `1.0.0.0`) for `AssemblyVersion` and `FileVersion`, and passes `-p:Version`, `-p:AssemblyVersion`, `-p:FileVersion`, and `-p:InformationalVersion` to all 6 `dotnet publish` invocations (`Sandvisor.App`, `Sandvisor.Service`, `Sandvisor.GuestAgent`, `Sandvisor.Cli`, `Sandvisor.ShellExt`, `Sandvisor.Setup`).
- **Release naming & checksums**: Final standalone installer artifacts MUST follow Windows release naming: `artifacts/installer/Sandvisor-Setup-<version>-<runtime>.exe` (e.g., `Sandvisor-Setup-1.0.0-win-x64.exe`), accompanied by `artifacts/installer/SHA256SUMS.txt` containing `<sha256>  Sandvisor-Setup-<version>-<runtime>.exe`.
- **SemVer precedence**: Installer upgrade detection compares numeric segments and SemVer 2.0.0 prerelease identifiers (`1.0.0-alpha.1 < 1.0.0-beta.1 < 1.0.0 < 1.0.1`, ignoring `+build` metadata) so prerelease-to-release updates trigger `Upgrade` instead of `Repair`.

## 2. Non-Destructive `state.json` & SQLite Telemetry Migrations

- **Explicit schema versions**:
  - `state.json` MUST carry an explicit `SchemaVersion` integer.
  - SQLite telemetry databases MUST track schema revisions via `PRAGMA user_version` (or an equivalent monotonic migration version).
- **Automatic pre-migration backup**: Before mutating `state.json` or running forward SQLite DDL migrations to a higher schema version, create a clean pre-migration backup copy (e.g., `state.json.bak-v<old>` / `<db>.bak-v<old>`) and write the migrated `state.json` atomically via temp file + replace.
- **Transactional DDL**: Execute SQLite schema migrations inside explicit transactions so interrupted upgrades leave the database intact.
- **Backward / downgrade safety**:
  - Deserializers MUST tolerate additive unknown JSON properties without crashing.
  - If a binary encounters a `SchemaVersion` or `user_version` newer than it supports (for example after a user downgrade), it MUST NOT silently wipe, truncate, or overwrite user state or telemetry; fail safely or preserve the original file untouched with a clear diagnostic.

## 3. Absolute VHDX Parent Immutability Rule

- **Never mutate a referenced parent VHDX**: Once a BaseImage or Template VHDX has (or may have) child differencing disks, NEVER unlock it, mount it read-write, resize it, compact it in place, or modify its sectors.
- **Why**: Any write to a parent VHDX updates its VHDX header/linkage metadata and permanently corrupts every descendant persistent sandbox and snapshot chain.
- **Safe replacement**: OS/base-image refreshes MUST write a brand-new immutable parent VHDX alongside existing parents. Existing parents stay read-only and may only be garbage-collected after confirming zero templates or sandboxes reference them.

## 4. Two-Tier Guest Environment Upgrade Lifecycle

Sandvisor explicitly separates **Minor compatible updates** from **Major breaking guest-environment upgrades** via `GuestEnvironmentCompatibility` (`CurrentBaseImageFormatVersion`/`MinimumSupportedBaseImageFormatVersion` and `CurrentTemplateEnvironmentVersion`/`MinimumSupportedTemplateEnvironmentVersion`):

### Tier A — Minor / Compatible Updates (Hot-Update)
- **When to use**: Bug fixes, protocol additions, or GuestAgent improvements that keep existing immutable base-image and template VHDX layouts valid. Keep `MinimumSupportedBaseImageFormatVersion` and `MinimumSupportedTemplateEnvironmentVersion` unchanged.
- **Version + SHA-256 verification**: Detect whether a guest VM's `Sandvisor.GuestAgent.exe` is stale by comparing BOTH reported `Version` AND `SHA-256` binary digest against the host's installed `Sandvisor.GuestAgent.exe` (never rely on file timestamps or version strings alone).
- **Warm Standby background refresh**: When `Sandvisor.Service` starts with a newer `Sandvisor.GuestAgent.exe` after an upgrade, recycle and refresh Warm Standby VMs in the background so newly launched sandboxes immediately run the updated agent.
- **Persistent sandbox first-boot hot-update**: When an existing persistent sandbox boots against a newer host release, hot-update `Sandvisor.GuestAgent.exe` inside the guest on first boot (stage binary, verify SHA-256, swap atomically, restart the guest agent service).
- **Post-timeout liveness check**: If an agent restart or handshake wait reaches its timeout, perform an explicit post-timeout liveness/heartbeat check before declaring failure or terminating the VM so transient first-boot I/O spikes do not cause false-positive teardowns.

### Tier B — Major / Breaking Guest Environment Upgrades (Outdated Lockout)
- **Clean two-layer split**:
  - **Base Image layer (`BaseImageFormatVersion`, currently `2`)**: Pure read-only Windows OS disk (DISM + UEFI boot only — zero OOBE, zero GuestAgent, zero VPN, zero WinFsp). Once built at `v2`, base images remain permanently compatible across component upgrades so users never need to re-import a Windows ISO unless partition/UEFI boot structure itself changes.
  - **Template layer (`TemplateEnvironmentVersion`, currently `2`)**: All Sandvisor-managed in-guest components (randomized GuestAgent, VPN tunnel, WinFsp `INSTALLDIR`, RAIL pipe, ETW session, hostname, credentials, and native Windows OOBE specialization) are staged per template.
- **Primary breaking-upgrade knob**: For future breaking guest-layout, GuestAgent-service, VPN, WinFsp, or anti-detection changes, bump ONLY `CurrentTemplateEnvironmentVersion` and `MinimumSupportedTemplateEnvironmentVersion` in `GuestEnvironmentCompatibility` (`Sandvisor.Core/Models/GuestEnvironmentLayout.cs`). Existing `v2` pure base images stay green and reusable; only outdated templates and derived sandboxes are locked to delete-only cleanup.
- **Transitive outdated marking**: Any `BaseImageRecord` with `GuestEnvironmentVersion < MinimumSupportedBaseImageFormatVersion` is outdated (and marks its templates/sandboxes outdated); any `SoftwareTemplateRecord` with `TemplateEnvironmentVersion < MinimumSupportedTemplateEnvironmentVersion` (or an outdated parent base image) is outdated (and marks its derived sandboxes outdated).
- **Service-side & UI lockout**:
  - `WarmStandbyPool` skips outdated templates and discards stale standby disks derived from outdated parents.
  - All mutating and runtime Service IPC commands (`CreateTemplate` on outdated base image, `CloneTemplate`, `StartTemplateMaintenance`, `SealTemplate`, `UpsertSandbox`, `LaunchSandbox`, `SaveSandboxState`, `CreateSnapshot`, `RollbackSnapshot`, `DeleteSnapshot`, `CompactSandboxDisk`, `UpdateNetworkAcl`) reject outdated resources cleanly.
  - All UI surfaces mark outdated images, templates, and sandboxes as outdated (greyed out with amber warning indicators) and disable every action except **Delete**. When base images remain valid and only templates are outdated, Home and sidebar direct users straight to **Templates** (never asking to re-import an ISO).
  - Outdated base images and templates support **one-click cascade deletion** (explicitly listing dependent outdated templates and sandboxes in the confirmation dialog) while never deleting compatible resources.
  - Inspector retains normal read-only access to already-recorded SQLite telemetry for outdated sandboxes until the user deletes them.

## 5. Hibernated `.vmrs` Compatibility

- **Invalidate on hardware edits**: Saved-state / hibernated `.vmrs` files bind tightly to exact virtual hardware topology (vCPU count, memory, GPU-PV assignment, disk/NIC layout). Editing a persistent sandbox's hardware configuration MUST automatically invalidate and discard any existing `.vmrs` saved state before the next boot.
- **Auto-fallback to cold boot on restore error**: If restoring a hibernated `.vmrs` fails (due to a Windows host update, Sandvisor upgrade, or HCS/hardware incompatibility), log the restore failure, discard the incompatible `.vmrs` cleanly, and automatically fall back to a cold boot from the persistent sandbox's VHDX so user disk data is never lost.

## 6. Setup Installer Upgrade Checklist

Every change to `Sandvisor.Setup` MUST preserve these guarantees:

1. **Stage & verify before mutation**: Extract and SHA-256 verify the full payload before stopping any process, stopping `SandvisorService`, or modifying `InstallDirectory`.
2. **45-second graceful service stop**: Wait at least **45 seconds** for `SandvisorService` to stop so active Persistent VMs can finish graceful shutdown cleanly before any forced termination. When the service is active, display a clear localized (EN + ZH) progress status indicating that active sandboxes are being safely shut down.
3. **Preserve service configuration**: Query existing `QUERY_SERVICE_CONFIGW` before calling `ChangeServiceConfigW` so custom CLI arguments (e.g., `--data-root`, `--pipe`) and non-disabled startup types (such as `SERVICE_DEMAND_START`) survive upgrades and repairs.
4. **Preserve auto-start preference**: Register `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Run\Sandvisor` on fresh install; on Upgrade/Repair, only update the Run value if it already exists so opting out of auto-start is respected.
5. **De-elevated `HKCU` shell actions**: Run `sandvisor-cli.exe install-menu` / `uninstall-menu` via the interactive desktop shell user's de-elevated token (falling back to direct execution only if no desktop shell token is available) to prevent UAC Over-The-Shoulder `HKCU` hive mismatches.
6. **Clean directory migration**: When upgrading into a different `InstallDirectory` than the prior `InstallLocation`, stop `sandvisor-cli` instances in BOTH old and new directories and remove the old directory from Machine `PATH`.
7. **Recursive payload-matched rollback**: Back up every existing file in `InstallDirectory` matching the staged payload's relative paths recursively (plus `Sandvisor-Setup.exe`) into `.rollback-<guid>`, and restore all files and service registration atomically on failure.
