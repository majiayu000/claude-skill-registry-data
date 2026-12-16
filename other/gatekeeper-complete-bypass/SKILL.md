---
name: gatekeeper-complete-bypass
description: Use for Gatekeeper, quarantine, LaunchServices, notarization, translocation, archive, disk image, or installer leads where the goal is Apple's complete Safari-download Gatekeeper bypass reward class.
---

# Gatekeeper Complete Bypass

Goal: standard user interaction opens a Safari-downloaded app with quarantine applied, but Gatekeeper checks are bypassed.

## 1. Baseline

- Clean user account or VM.
- Download through Safari.
- Prove `com.apple.quarantine` xattr is present.
- Capture `spctl` assessment, LaunchServices/quarantine/translocation logs, and blocked negative control.

## 2. Attack Shapes

Try only Apple-delivered paths first:
- Archive Utility zip/cpio/xar transformations
- DiskImageMounter / hdiutil DMG mount paths
- LaunchServices handler/open decisions
- app translocation path confusion
- notarization ticket / detached signature edge cases
- symlink, alias, hardlink, nested bundle, helper-tool, and installer handoff confusion

## 2b. Applier audit — the other half of the class (do NOT skip to check bypass)

§1 treats the quarantine xattr being PRESENT as a precondition. That models the class as *check* bypass only, and makes the opposite failure mode — **the delivery agent never applied quarantine in the first place** — unreachable by this playbook. It is a real, repeatedly-shipped Apple class: CVE-2024-54564 (macOS 14.6, AirDrop, "a file received from AirDrop may not have the quarantine flag applied"). Audit the appliers BEFORE hunting a check bypass.

**Invariant.** An Apple component that writes a file it received across a delivery boundary (download, AirDrop, share, share-sheet, archive extraction, share-mount copy, installer staging, sync) must apply `com.apple.quarantine` on EVERY path that produced a file. Any early return between "read the existing quarantine state" and "apply the quarantine state" ships an unquarantined file. That early return is the bug.

**Derive the applier population from the shipping build** — never a fixed list. The quarantine API is a small, stable symbol set, so the population is an import query:

```sh
# on-disk Mach-O appliers (record SCAN_ROOTS + SCAN_LIMIT; the dyld shared cache needs a separate pass)
nm -mu <image> | grep -E '_qtn_file_apply_to_(path|fd)|_qtn_file_init_with_(path|fd)|_qtn_file_alloc|_NSURLQuarantinePropertiesKey|quarantineProperties|_LSSetItemAttribute'
```

Then, for each apply call site, walk the branches between the state read and the apply:

```sh
objdump --macho -d --no-show-raw-insn <image>   # nearest preceding symbol label of each apply stub call
```

**The gated-vs-ungated differential (the asymmetry IS the bug).** The correct shape treats "no existing quarantine info" as a NORMAL state and continues to apply. The vulnerable shape treats *any* non-zero return from the state read as fatal, logs, and returns without applying — so an attacker who can make that read fail with any other errno (a filesystem that does not support the xattr, a mount that returns EPERM/EACCES/EROFS, a race that removes the file, a length/name that returns ERANGE/ENAMETOOLONG) gets an unquarantined file through a normal user workflow.

Evidence anchor (current build 27.0 / 26A5421a, `/usr/sbin/smbd` sha256 `886f2039d08f956d0bfa64458963ca25a3aa8bbf4705a2c953d1bf5288098f04`), `__Z21darwin_apply_file_qtnPKciS0_` @ `0x10003bb60`:

```
10003bb9c: bl __qtn_file_init_with_path      ; read existing qtn state
10003bbb8: cbz  w0, 0x10003bbe0              ; ok      -> continue to apply
10003bbc4: cmp  w8, #0x5d                    ; errno == 93 (ENOATTR)?
10003bbc8: b.ne 0x10003bc30                  ; ANY OTHER errno -> skip branch
10003bc30: ... "%s: Error reading existing qtn info: errno: %d" ; log
10003bcf8: bl __qtn_file_free                ; return WITHOUT _qtn_file_apply_to_path/_fd
```

Only `0` and `ENOATTR` reach `_qtn_file_apply_to_path` (`0x10003bc28`) / `_qtn_file_apply_to_fd` (`0x10003bc88`). Every other errno returns unquarantined. Read the branch, do not infer it from the log string.

**Reach.** A delivery agent only counts when a REMOTE/EXTERNAL party drives the write across the boundary: an AirDrop/share sender, an SMB/AFP/WebDAV share the victim mounts, a downloaded archive the victim extracts, a sync/restore path. A local process writing its own file is not the boundary.

**Gate-0 oracle — xattr readback with a same-run control.** Deliver two files over the SAME boundary in the SAME run: the attack file (the shape that drives the error branch) and a control file (the normal shape). Then:

```sh
xattr -p com.apple.quarantine "<control>"   # MUST print a quarantine string   -> ORACLE_VALID=1
xattr -p com.apple.quarantine "<attack>"    # MUST print "No such xattr"
spctl -a -vv "<attack>"                     # and the file opens/executes without the Gatekeeper prompt
```

The control leg is mandatory: without it, "no quarantine xattr" is indistinguishable from a delivery path that never quarantines anything, a filesystem that drops xattrs, or a victim path outside the applier's scope. Per CLAUDE.md TL;DR #16, an absence claim needs `ORACLE_VALID=1` proving the same uid, same API, same boundary saw the xattr PRESENT in the same run.

**Walls specific to the applier audit.** A path that never quarantines BY DESIGN (a local `cp`, a user's own `mv`, a non-delivery writer) is not this bug — quarantine is applied by the delivery agent, not by the filesystem. A copy the victim performs from an already-unquarantined source is loopback. And a skip that only fires when the attacker already has local code execution as the victim adds no boundary.

## 3. Winning Artifact

Required package evidence:
- downloaded artifact and build/source recipe
- Safari download/quarantine proof
- standard open action
- Gatekeeper expected-deny baseline
- actual launch/execute or prohibited content load
- unified log snippet with responsible Apple component

Limited installer interaction is lower ceiling; keep pushing toward the Safari-download standard-open class before packaging.

## 4. Walls

Check `known-walls` first. A recoverable / one-time bypass Apple already hardened, or one that needs non-default settings, is lower-tier or NEG. SIP-off-only reproduction is an artifact, not the finding — verify on the SIP-on target build. Re-probe patched Gatekeeper/quarantine paths on each new build: a hardening Apple later removes is REVERSED = high-priority.

## 5. The loop

Record each result: `${MEM} observe -surface gatekeeper -strategy <shape> -outcome <leaked|rejected|hold> -note "<open action + deny baseline + responsible Apple component>"` (a bypassed launch under quarantine is a captured side-effect = `leaked`). On a proven wall: `${MEM} learn -surface gatekeeper -claim "<which Apple path enforces / why this shape is dead>"`.
