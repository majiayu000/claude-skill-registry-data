---
name: clean-whole-machine
description: >-
  Run a full, discovery-first forensic audit and guided cleanup of a macOS or
  Linux developer machine's memory, swap, processes, and disk space, with deep
  coverage of agentic coding tools (Claude Code, Copilot CLI, Codex,
  Antigravity, Cursor), build artifacts, toolchains, containers, emulators,
  local AI models, and OS bloat. Use when the machine is low on disk space,
  hitting RAM or swap limits, sluggish with runaway processes, or when the user
  asks to audit, investigate, or clean up the whole machine.
---

# Clean Whole Machine

Investigate the machine's memory, swap, running processes, and disk usage like a detective first, then clean only what the user approves. Work across macOS and Linux using native OS tools.

## Safety Invariants

- **Audit first, act second:** Do not kill processes or delete/move files until you present a reconciled breakdown and the user approves what to clean.
- **Never destroy user data or live work:**
  - Inside git repos, check `git status`, `git worktree list`, and `git check-ignore` before proposing deletion. Never delete tracked source code or unpushed work.
  - Never `rm -rf` a cloud-synced directory (iCloud, Dropbox, OneDrive, Google Drive). Use the provider's evict/online-only mechanism instead.
  - Inspect unfamiliar or "suspicious" app containers/folders before deleting. They sometimes cache personal files or media extracted by an app.
  - Check running processes, CPU activity, parent PIDs, and open file locks (`lsof` / `fuser`) before killing daemons/emulators or clearing caches (e.g., an active compiler reading Cargo `registry/src`, a live IDE build using `DerivedData`, or a background LSP holding a `uv` cache lock).
  - For AI session histories, inspect session titles/metadata (YAML, SQLite, JSONL) before pruning so specific sessions can be preserved.
  - When offloading large models or media to an archive/NAS mount, verify exact file count and total byte size on the destination before deleting the local copy.

---

## Phase 1: Discover (Follow the Numbers)

### 1. Force the disk math to add up
- Measure actual filesystem/volume used space (`df -h`, `df -i` for inode exhaustion, APFS/Btrfs/ZFS volume totals, snapshots, and purgeable space).
- Scan top-level directories across the root/data volume and compare their sum against real filesystem used space.
- **Hunt every gap.** If measured folders fall well short of real used space, look for:
  - **Permission- or sandbox-blind directories** silently reporting `0 B` or skipped (Trash, protected app-data/Library folders, `/var`, `/tmp`, other user homes). Re-check with full visibility if needed.
  - **Filesystem snapshots** (APFS local snapshots, Btrfs/ZFS snapshots) pinning deleted blocks so deletions reclaim zero space.
  - **Unlinked-but-open files (`lsof +L1`):** deleted worktree index DBs, replaced binaries, or runaway rotated logs still held on disk by long-lived processes.
  - **Sparse VM disks and copy-on-write clones** (`Docker.raw`, qcow2, Chromium/Electron `code_sign_clone` trees). Compare apparent `du` against real filesystem delta rather than assuming zero-cost sharing.

### 2. Drill past misleading folder names
- Keep descending into anything unexpectedly large until you see the actual files behind the size.
- Names frequently mislead: a folder named `youtube/` can hold 11 GB of Whisper ML models, an unarchiver container can hold personal videos from an old zip, and a bloated AI desktop profile can be 95% Electron cache or an embedded Linux VM rather than chat logs.
- Check modification times and last git commit dates to distinguish active projects from dormant ones.

### 3. Inspect memory & processes from three angles
- **Real footprint & thrashing:** RSS alone hides compressed and swapped memory. Measure actual physical footprint, swap usage, compressor/pagecache pressure, swapin/swapout rates, and disk read/write volume since boot.
- **Process count grouping:** Group processes by *count* as well as total memory. This immediately exposes runaway swarms of small helpers (hundreds of leaked WebView/WebContent/renderer processes or mobile simulator daemons).
- **Ownership, liveness & open ports:** For every heavy or unusual process, trace `ppid`, `cwd`, full command-line flags, CPU %, uptime, and open files/locks (`lsof`), plus listening localhost ports (`lsof -iTCP -sTCP:LISTEN` / `ss -tulpn`). That tells you *what spawned it*, whether it is *actively working or an orphaned leftover (`ppid=1`)*, and *why it hasn't exited* (such as a multi-hour idle timeout on a build daemon).

### 4. Follow domain leads
Read [references/leads.md](./references/leads.md) before deep-diving into directories so you don't miss common hidden offenders across coding agents, repos, build daemons, toolchains, containers, local/browser ML models, logs, and OS stores, while still following whatever unique anomalies appear on this machine. Also check `df` for any mounted archive/NAS/external volume suitable for offloading large keepable models or media.

---

## Phase 2: Report (Reconciled & Risk-Tiered)

Present a concise, actionable report:
1. **Live vitals:** RAM, swap, load, process count, and top memory/count culprits (clearly flagging active vs. orphaned/leaked).
2. **100%-reconciled disk breakdown:** Every major bucket adding up to actual filesystem usage, calling out surprises and OS-managed/SIP-protected stores (noting UI steps when CLI deletion is blocked).
3. **Risk-tiered cleanup options** with exact paths, sizes, and caveats:
   - **Immediate RAM/swap relief** (orphaned daemons, idle emulators/simulators, leaked renderer owners, long-lived CLI sessions)
   - **Zero-risk caches & temp** (package caches, IDE build caches, `/tmp`, old installers)
   - **AI sessions, profiles & local models** (age-based session pruning, duplicate VMs/binaries, model archive moves)
   - **Inactive repo artifacts & worktrees** (gitignored build dirs, merged/detached worktrees, `cargo clean`, `git lfs prune`)
   - **Discretionary & archive moves** (large media/models to NAS, dormant games/apps, offline SDK docs, Trash)
4. Ask which tiers or specific items the user wants executed.

---

## Phase 3: Execute, Verify & Prevent

1. **Re-check live state right before acting:** Confirm processes/locks haven't changed since the audit (e.g., an agent started a new build or worktree).
2. **Clean cleanly:**
   - Use native tools where they exist (`cargo clean`, `git worktree remove`, `docker system prune`, `xcrun simctl delete/erase`, `rustup toolchain uninstall`, `uv cache clean`, `bun pm cache rm`, `dotnet nuget locals all --clear`, `brew cleanup`, `journalctl --vacuum-size`, `nix-collect-garbage`).
   - When removing apps or CLI tools, clean their support/cache/manifest files (e.g., Steam `.acf` manifests) and check shell configs (`.zshrc`, `.bashrc`, `.profile`) plus startup agents/timers for dead `PATH` entries or orphaned updaters.
   - When moving models or media to an archive/NAS mount, verify exact file count and byte sum on the destination before deleting the local copy.
3. **Report Before → After verification:** Give exact measured before/after metrics (total volume used, free space, swap, process count), list anything intentionally spared and why, and note if a reboot will reclaim remaining swap or OS-held temp/clone dirs.
4. **Recommend structural prevention** tailored to what actually caused the bloat (never generic filler):
   - Shared Rust `CARGO_TARGET_DIR` / `sccache` across git worktrees
   - Capping Gradle + Kotlin daemon `-Xmx` and idle timeouts (`org.gradle.daemon.idletimeout`, `kotlin.daemon.jvmargs`, `-Dkotlin.daemon.options=autoshutdownIdleSeconds=...`)
   - Cleanup traps in agent test scripts for emulators/simulators/dev servers
   - Capping Docker container log rotation (`max-size`) and systemd journal `SystemMaxUse`
   - Rotating long-running CLI agent sessions and periodic age-based pruning
