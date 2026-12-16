---
name: gamekit-xpc-path-traversal
description: >
  Static-audit pass for GameKit/GameCenterServices (gamed) XPC handlers that accept
  caller-supplied path or URL arguments and open/write/delete them from a privileged
  daemon. Based on CVE-2026-64740: the read/load path may check for ".." while the
  cache/write/delete paths do not, letting a sandboxed caller traverse out of its
  container. Gate-0 requires captured bytes from a file the caller cannot otherwise read.
---

# GameKit XPC path-traversal

## Trigger

A new macOS/iOS/iPadOS build is staged and you have its `dyld_shared_cache` (live
Cryptex cache or extracted IPSW cache). The surface is the `gamed` /
`com.apple.gamed` XPC service and the `GameKitServices` / `GameCenterPrivate`
frameworks it loads.

## Invariant

An XPC handler that takes a filesystem path or URL from an unprivileged, sandboxed
caller and opens/reads/writes/deletes it without **both** of the following is a lead:

1. Canonical containment: `realpath`/`F_GETPATH` + prefix check against an allowed
   root (caller container, daemon cache dir, or entitlements), **and**
2. Caller-sandbox validation: the handler checks the calling process's sandbox
   profile / audit token before performing the privileged file operation.

The asymmetric case is especially high-signal: a read/load handler rejects paths
containing `..` while sibling write/cache/delete handlers accept the same field
without validation.

## Derive-don't-hardcode

Do not carry a fixed list of vulnerable selectors. Derive candidates every build:

1. Enumerate GameKit-related images in the dyld cache:
   - `GameKit.framework`
   - `GameKitServices.framework` / `GameCenterServices.framework`
   - `GameCenterPrivate.framework` / `GameCenterUI.framework`
   - `gamed` executable (if extractable from the filesystem DMG)
2. Dump ObjC classes/methods (`ipsw dyld macho <cache> <image> --objc`) and look
   for XPC handler methods whose names or argument types involve paths/URLs:
   - selector contains `Path`, `URL`, `File`, `Cache`, `Image`, `Write`, `Delete`,
     `Load`, `Read`, `Store`
   - argument type encodings include `T@"NSString"`, `T@"NSURL"`, `T@"NSData"`
3. Resolve symbol addresses (`ipsw dyld symaddr <cache> '<symbol>'`) and do bounded
   disassembly around each candidate.
4. String-grep the image for traversal guard markers:
   - `..`, `../`, `containsString:`, `realpath`, `O_NOFOLLOW`, `pathContentOf`,
     `containerURL`, `sandbox_check`
5. Group handlers by the argument field they share (e.g. `subdirectory` + `fileName`).
6. Flag asymmetry: read/load handlers reference `..` containment checks while
   write/delete/cache handlers for the same field do not.

## Gated-vs-ungated differential

The security decision is: **caller-supplied path must stay inside the caller's
sandbox/container**. A read handler that checks `..` but a cache/write handler
that concatenates the same `subdirectory/fileName` directly is the confession.

## Trigger surface / reach

Static handler identification is not reach. Reach requires a real sandboxed
process connecting to the gamed XPC service and delivering a path. The static
lead only proves the privileged-side handler exists and lacks validation.

### Binary inspection admission

If the on-disk framework is a cache stub, extract the real image from the
Cryptex `dyld_shared_cache` (`ipsw dyld extract` or `dsc_extractor.bundle`).
Never infer a handler exists from a bundle name alone.

## Gate-0 Verify (mandatory)

A GameKit XPC path-traversal lead is **HOLD** until you have:

- A real App-Sandbox (or otherwise unprivileged) process sending the XPC message
  to `gamed` / `GameKitServices` with a crafted `subdirectory`/`fileName` or
  equivalent path argument.
- The privileged daemon performing an open/read/write/delete on that path.
- **For read:** captured bytes returned to the caller from a file the caller
  cannot read directly (e.g. outside the app container, another user's file,
  `/var/db/...`, TCC-protected store). In the same run, show the direct open
  fails with `EACCES`/`EPERM`.
- **For write/delete:** observable side-effect on a target file outside the
  caller's authority (readback proves change), not merely a return code.

Static-only findings (no real XPC delivery, no captured bytes, no daemon-side
open) are rejected.

## Known walls

- **Read handler is gated but write/delete is not** — this is the target asymmetry;
  do not dismiss because one path is hardened.
- **Handler validates against a fixed cache root** — if the daemon canonicalizes
  and prefix-confines to its own cache directory, the lead is gated.
- **Caller-supplied field is only a leaf name** — if the daemon prepends a fixed
  root and the attacker cannot inject `/` or `..`, the lead is gated.
- **No reachable XPC endpoint** — the framework exposes the handler but no
  sandboxed process can message it; downgrade to info.
- **Same-process / SIP-disabled-only capture** — does not satisfy the cross-boundary
  requirement.

## The appleworm-mem loop

Before a scan:
```bash
appleworm-mem recall
```

After emitting static leads:
```bash
appleworm-mem observe -surface "macOS <build> GameKit XPC handlers" \
  -strategy gamekit-xpc-path-traversal -outcome signal -novel \
  -evidence work/leads/<lead_key>/manifest.json \
  -note "gamekit-xpc-path-traversal: asymmetric path handling; HOLD pending real XPC delivery + captured bytes"
```

If a real XPC delivery yields captured bytes:
```bash
appleworm-mem promote -format path-traversal-file-read -file <evidence>
appleworm-mem learn -surface "macOS <build> GameKit XPC handlers" \
  -claim "gamed/GameKitServices opens caller path without containment on <build>; bytes captured from <target>" \
  -validated -reward 5
```

## Tooling

- `scripts/gamekit-xpc-path-traversal-scan.py` — scan a dyld cache for GameKit XPC
  handlers with asymmetric path validation and emit APPLEWORM lead manifests.
- `runner/gamekit-xpc-path-traversal.mjs` — campaign runner that drives the scanner
  and records manifests via `appleworm-mem observe`.
- `config/campaigns/gamekit-xpc-path-traversal.yaml` — default campaign config.

<!-- @inventory GameKit XPC|gamed/GameKitServices|path argument to privileged open|xpc|path-traversal|static-audit|caller-supplied path/URL in GameKitServices XPC|dossier:gamekit-xpc-path-traversal -->
