---
name: network-filesystem-client
description: Hunt kernel memory corruption in macOS/iOS network filesystem clients (NFS, SMB, AFP, WebDAV) by presenting hostile or impersonated server replies.
---

# network-filesystem-client

## 1. Invariant

**A hostile or impersonated network file server sends a malformed reply to the macOS/iOS kernel filesystem client; the client parses attacker-controlled length/count/offset fields without a proper bounds check, causing an out-of-bounds read or write in kernel memory.**

This is the class behind **CVE-2026-28931** (macOS NFS client OOB write). The server is the attacker; the kernel is the distinct victim. The bug is not in a userspace mount helper — it is in the kernel-resident reply parser.

## 2. Scope

Target kernel clients on the current build:

- **NFS** — `com.apple.filesystems.nfs`, source in `kernel/xnu/bsd/nfs/`. NFSv2/v3/v4 reply parsers (`nfsm_subs.h`, `nfs_subs.c`, `nfs_socket.c`, `nfs_vnops.c`).
- **SMB** — `smbfs` kext. Server Message Block replies for directory listings, attributes, read responses, etc.
- **AFP** — `afpfs` kext (verify it is still loaded on the target build).
- **WebDAV** — `webdav_fs` kext (verify it is still loaded on the target build).
- **iSCSI / third-party network block** — any loaded iSCSI or network block kext.

Run `kextstat | grep -iE 'nfs|smb|afp|webdav|iscsi'` to confirm what is loaded on the target build.

## 3. Derive-don't-hardcode

The bug class is an **unsigned integer underflow in a bounds check** when the server returns a zero or small value for a length/count field.

Concrete hunting steps:

1. Identify every server-reply structure parsed by the kernel client (file handles, name lengths, directory entry counts, attribute counts, ACL entries, read sizes, cookie verifiers, etc.).
2. Find code that subtracts a constant from a server-supplied length/count in an unsigned context, e.g.:
   - `count - 1` used as a loop bound or allocation size.
   - `field - other_field` where the server can return `0`.
   - `roundup(len) - len` or similar pad calculations without underflow guards.
3. Check whether the result bounds a copy, allocation, loop, or array access. If the subtraction can underflow, the bounds check becomes `always true` and the client walks past the reply buffer.
4. Look for the same pattern in sibling reply parsers once one instance is found.

Key XNU NFS functions/macros to audit first:

- `nfsm_chain_get_fh` / `nfsm_chain_get_fh_ptr` — file handle length from server.
- `nfsm_chain_get_string` / string parsing.
- `nfsm_chain_get_opaque` / `nfsm_chain_get_opaque_pointer` and helpers `nfsm_chain_get_opaque_f`, `nfsm_chain_get_opaque_pointer_f`.
- READDIR/READDIRPLUS reply parsing, directory entry loops, cookie handling.
- NFSv4 compound / ACL / layout reply parsing (if present).
- GSS auth token parsing in `nfs_gss.c`.

## 4. Reach / hostile server harness

**Static reach is not reach.** You must build or use a real server that the macOS kernel mounts and talks to.

Options:

- **Userspace NFS server** — use a Python/Go/Rust userspace NFS implementation and mutate replies. `unfsd`, `nfsserver` Python packages, or a custom minimal server.
- **Impersonation on the LAN** — if the target auto-discovers NFS/SMB shares, respond to discovery queries and serve a malformed mount.
- **Local loopback server** — run the server on `127.0.0.1` and `mount_nfs` / `mount_smbfs` against it. Easiest for controlled testing.
- **SMB**: `pysmb`, `impacket`, or a custom SMB server.
- **WebDAV**: any HTTP server that speaks WebDAV; mount with `mount_webdav`.
- **AFP**: `netatalk` if available, or a custom AFP server.

Trigger paths after mount:

- `ls`, `find`, `readdir` — directory entry parsing.
- `cat`, `cp`, `read` — read reply parsing.
- `stat`, `getattr` — attribute reply parsing.
- Create/delete/rename — name/path reply parsing.

## 5. Structure-preserving mutation strategy

Per CLAUDE.md Gate 1: no blind fuzzing. Anchor every mutation to a disasm-identified server field.

1. Capture a valid server reply (e.g., NFS READDIRPLUS reply) with the hostile server under normal operation.
2. Identify the exact field in the reply that feeds the vulnerable subtraction/bounds check (offset within the XDR stream).
3. Mutate ONLY that field while keeping the rest of the reply decodable:
   - Set the field to `0` (the "server said zero" case).
   - Set the field to `1`.
   - Set the field to the maximum unsigned value for its width.
   - Set the field to values just below/above the underflow threshold.
4. Keep RPC/XDR transaction ID, program/vers/proc, and outer reply structure valid so the client dispatches to the leaf parser.
5. Record the field, its offset, and the mutation strategy in `project_<surface>_disasm_anchor.md`.

## 6. VERIFY (Gate-0)

Required artifact: a **kernel panic IPS** where `procname` is `kernel_task` and the faulting thread's backtrace includes the target kext symbol (`com.apple.filesystems.nfs`, `smbfs`, etc.).

A userspace mount-helper crash is NOT this class. A crash in your server process is NOT this class.

Alternative artifacts:

- `dtrace` probe or kernel log line showing the kext leaf executed with attacker-controlled reply bytes.
- A controlled kernel memory disclosure capture with the kext on the read path.

SIP-on target required for submission. The headless SIP-off M2 can find crashes, but package-ready findings need SIP-on reproduction per `apple-verify-gates`.

## 7. Impact / tier

- Kernel memory corruption reachable from the network (after a mount): **Tier-S/A** depending on exploitability and whether no-user-interaction mount is possible.
- Local app mounts hostile share and triggers kernel corruption: **Tier-A** (sandbox escape / kernel privesc).
- LAN attacker impersonates server: **Tier-A**.
- DoS-only panic with no attacker-controlled read/write: **Tier-D/NEG** per `known-walls`.

## 8. Known walls

- **FSKit / userspace filesystem path.** On macOS 26.x, some filesystems parse in a uid=501 sandboxed appex. Verify the panic/log actually names a kernel kext (`com.apple.filesystems.nfs`, `smbfs`, etc.).
- **Mount rejected before parser reach.** If `mount_nfs` returns `EINVAL`/`ENOTSUP` without entering the kext, the malformed field is not reachable. Build a structure-preserving mutant that keeps the RPC/XDR outer structure valid.
- **Self-inflicted harness crash.** A crash in your server or in a test app proves no boundary; the panic must be in `kernel_task`.
- **Defensive kernel panic only.** A deliberate assertion/guard panic with no attacker-controlled read/write/register state is NEG per `known-walls`.
- **Same-process parsing.** Calling the NFS parser from your own process is not submission proof. The artifact must come from the real kernel client receiving attacker bytes across the network boundary.

## 9. The appleworm-mem loop

After each run:

- Crash: `${MEM} observe -surface network-filesystem-client -strategy <protocol>-<reply-type> -outcome crashed -far 0x... -evidence <ips-path>`.
- Leak: `${MEM} observe -surface network-filesystem-client -strategy <protocol>-<reply-type> -outcome leaked -novel -note "<leaked bytes + kext leaf>"`.
- Wall: `${MEM} learn -surface network-filesystem-client -claim "<protocol>: <methodology> dead on <build>; classes NOT attempted: <...>; reason different class cannot live: <...>"`.

Always cite the build, kext bundle ID, the exact server reply field, and the hostile server harness used.

## 10. Pivots

After the first crash:

1. Check the same underflow pattern in sibling reply types in the same protocol.
2. Check the same field in other network filesystem clients (NFS → SMB → AFP → WebDAV).
3. Check local filesystem kexts (`filesystem-kext`) for the same `length/count - 1` underflow in on-disk metadata.
