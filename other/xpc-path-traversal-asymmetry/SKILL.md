---
name: xpc-path-traversal-asymmetry
description: Audit XPC/NSXPC services that accept file-path components and write/delete caches using attacker-supplied subdirectory/filename strings, where the read path checks for traversal but the write/delete paths do not.
---

# XPC path-traversal asymmetry audit

## Invariant

An XPC service builds a filesystem path by concatenating a base cache directory with `subdirectory` and `fileName` strings that come from an XPC message. If the **read/load** handler checks for `../` but the **write**, **delete**, or **cache-photos** handlers omit the same check, a sandboxed caller can cause the out-of-sandbox daemon to write or delete files outside the intended cache container.

## Derive-don't-hardcode

1. Identify XPC services in private frameworks that accept path-component parameters (common keys: `subdirectory`, `fileName`, `URLString`, `cachePath`, `photoPath`).
2. In the daemon binary, locate the traversal sentinel string (`containsString:@"../"` or `hasPrefix:@".."`).
3. Cross-reference every XPC handler that uses that sentinel. Usually only the read/load handler (`loadCachedImageDataFromSubdirectory:withFileName:handler:`) references it.
4. For each handler that does **not** reference the sentinel, confirm it:
   - builds a path with `stringByAppendingPathComponent:` or `URLWithString:` → `path`,
   - calls `createDirectoryAtPath:withIntermediateDirectories:YES`,
   - calls `writeToFile:options:error:` or `removeItemAtPath:`.
5. The vulnerable write/delete handler is the one that lacks the sentinel while the read handler has it.

## Gated-vs-ungated differential

Intended design: every path-component input is sanitized before any filesystem mutation.
The bug: the developer remembered to guard the read path but reused the same path-builder for write/delete without applying the guard.

## Trigger surface / reach

- The attacker must be able to send a raw XPC/Mach message to the daemon. A sandboxed app is sufficient if the service is reachable from the app sandbox.
- High-value targets are daemons that run as a more privileged user (`mobile`, `_assetcache`, `_nsurlsessiond`) and expose cache-style helpers.
- The GameKit pattern (CVE-2026-64740): `GKUtilityService` / `GKDaemonProxy` in `GameKit.framework`, handled by `gamed`.

## Gate-0 Verify

The artifact must show a cross-boundary write, not just a local write inside the app's own container:

1. Static: disassembly showing the write/delete handler omits the `../` check while the read handler has it.
2. Runtime: from a sandboxed test app, send the raw XPC message with `subdirectory=../../tmp` and `fileName=pwn.txt`, then confirm the file appears at `/var/mobile/Library/Caches/GameKit/Images/../../tmp/pwn.txt` (or equivalent outside the cache directory).
3. If sandbox constraints block the exact path, demonstrate a write to a location the app could not otherwise reach (e.g., another app's `Library/Caches`, a system daemon's cache directory, or a symlink-controlled path).

## Known walls

- Some services use `realpath` / `FDCancel` / `openat(O_DIRECTORY)` after building the path; that can still be bypassed but changes the exploit shape.
- A service that validates the full resolved path against the cache prefix after mutation is correctly gated; the asymmetry must be an actual missing guard.
- `fileName` may be hashed or have an extension appended; craft the traversal so the resolved result still escapes.
- The daemon may run as the same UID as the app but outside the sandbox; that is still a sandbox escape and counts as a cross-boundary primitive.

## The appleworm-mem loop

Record a successful finding:
```bash
./bin/appleworm-mem observe -lead <slug> -surface <daemon> -strategy xpc-path-traversal-asymmetry -outcome leaked \
  -note "<write-handler> builds path from XPC subdirectory/fileName without ../ check; <read-handler> has the check; wrote <path> from sandboxed app"
```

Record the reusable heuristic:
```bash
./bin/appleworm-mem learn -surface <daemon> -claim "<service> write/delete handler trusts XPC path components while read handler checks ../" -validated
```

## Evidence anchor

iOS 26.2 `gamed` (`GameKit.framework`): `-[NSData(GKDaemonAdditions) _gkWriteToImageCacheWithURLString:]` performs zero path sanitization. The read handler `loadCachedImageDataFromSubdirectory:withFileName:handler:` contains the only `containsString:@"../"` check. The write path calls `createDirectoryAtPath:withIntermediateDirectories:YES` followed by `writeToFile:options:error:`. CVE-2026-64740.
