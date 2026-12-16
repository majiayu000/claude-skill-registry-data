---
name: path-traversal-file-read
description: >
  Hunt arbitrary / out-of-sandbox FILE READ (and the write variant): an attacker-controlled path
  reaches a file open performed with MORE privilege than the attacker has — via `..` traversal, an
  unresolved symlink, a missing realpath/containment check, or a confused-deputy daemon that opens a
  caller-supplied path with its own FDA/root. The captured contents of a file the caller cannot
  otherwise read (other user's file, TCC-protected store, /var/db, another container) IS the Gate-0
  artifact. Includes TOCTOU symlink swaps at privileged file ops.
---

# path-traversal-file-read

## 1. Invariant

**A path string crosses a trust boundary and is opened/stat'd/copied by a more-privileged side without being canonicalized AND confined to an allowed root, so the attacker reads (or writes) a file outside their authority.** The bug is the missing `realpath` + prefix-containment (or the O_NOFOLLOW / symlink gap), not the open itself.

Logic class; §10 differential is decisive (can the same uid read it directly? if yes, no net capability). reached-but-aborted applies (a late ENOENT/format error is not proof the read of the TARGET would have returned data).

## 2. WHERE it recurs — deriving candidates

- **Confused-deputy daemon**: an XPC/MIG/agent method takes a path/URL from a sandboxed caller and opens it with the daemon's FDA/root (importers, thumbnailers, backup/restore, installers, quicklook generators, log/diagnostic collectors). Find the handler that does `open`/`NSData dataWithContentsOf`/`copyItemAtPath` on `args.path` with no `realpath`+containment and no `vnode`/sandbox check of the CALLER.
- **`..` / absolute-path injection**: a field expected to be a leaf name is used as a path component; `../../` or a leading `/` escapes the intended dir. Archive/zip/pkg extractors (Zip Slip), download filenames, attachment names.
- **cross-phase archive/config write**: an archive/pkg/profile/cryptex is structurally valid enough to pass install or boot checks, but also contains traversal entries that plant persistent config/caches/databases later consumed by a different Apple daemon. The write primitive is only the first half; the impact is the later consumer's behavior.
- **symlink follow**: a privileged op that `open`s or `chown`/`copy`s a path the attacker can pre-replace with a symlink → read/clobber the link target. O_NOFOLLOW / `lstat` absent.
- **TOCTOU**: check-then-use on a path the attacker can swap between the stat and the open (installers/updaters at privilege transitions). Win the race with a symlink flip.

Derive by: enumerate privileged file opens whose path argument is attacker-reachable; check for `realpath`/`F_GETPATH`+prefix test, O_NOFOLLOW, and a caller-sandbox check. Absence of all three on an attacker path = lead. Diff N↔N+1 for a newly-added `realpath`/containment as the confession.

## 3. VERIFY (Gate-0)

From the sandboxed/low-priv context, drive the path through the handler and CAPTURE the contents of a file you provably cannot read directly (e.g. another user's `~/Library/...`, a TCC store, `/var/db/...`). In the SAME run show the direct open fails (EPERM/EACCES) for §10. Cross-check the bytes are real (match the privileged-side file). For the write/symlink variant, show the target file actually changed (readback), not just a return code (reached-but-aborted rule). Record `observe -outcome leaked -novel` (read) or `crashed`/custom for a write+effect.

For archive/config write variants, require the payload to stay accepted by the real pipeline and show the later Apple consumer fired: boot/install completed, launchd started the daemon, the daemon read the planted config, an outbound request/log/readback changed, or a protected file/state changed. Same-process extraction into a temp dir, a raw marker file, or a harness-only readback is HOLD until a distinct Apple victim/consumer consumes the planted state across a real boundary.

## 4. Impact / walls

- Arbitrary read of TCC/other-user/system files from App Sandbox = **Tier-B/C**; full FDA-equivalent read = higher. Write/clobber via symlink at root = potential **privesc** (chain to LPE).
- WALL: handler does `realpath` + prefix-confines to the caller's container = gated. WALL: the file is world-readable so the same uid gets it via plain `open` (§10 zero net capability). WALL: late-stage error before the privileged read actually returns bytes (reached-but-aborted) — you must show CAPTURED contents, not "it reached the open".
