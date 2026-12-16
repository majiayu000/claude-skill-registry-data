---
name: filesystem-kext
description: Hunt kernel memory corruption and info leaks in legacy macOS filesystem kexts (cd9660, hfs, msdos, udf, webdav, afpfs, smb, apfs) and kernel network filesystem clients (nfs, smb client, afpfs, webdav) reached by mounting a malformed disk image, filesystem, or remote share.
---

# filesystem-kext

## 1. Invariant

**A malformed filesystem structure or remote filesystem reply is parsed by a kernel kext during mount or I/O; the parser trusts attacker-controlled length/count/offset fields and copies or indexes beyond the mapped buffer, producing a kernel panic or controlled kernel memory disclosure.**

The bug is not in userspace mount helpers or the FSKit appex path — it is in the kernel-resident parser that handles the volume metadata or the network reply.

This skill covers two closely related shapes:
- **Local filesystem kexts** — on-disk volume descriptors, path tables, directory records, FAT boot sectors, etc.
- **Network filesystem clients** — server replies for NFS, SMB, AFP, WebDAV where a hostile or impersonated server supplies length/count fields. Evidence: CVE-2026-28931 in the macOS NFS client.

## 2. Derive-don't-hardcode

Find the next instance by asking which filesystems still have a kernel kext on the target build and which metadata structures are parsed without a bounds check:

- Enumerate loaded filesystem kexts: `kextstat | grep -i 'filesystem'`.
- For each kext, identify three path classes, not two: the **mount-time parser** (`VFSOP_MOUNT`, `vfs_mount`, or the kext-specific `mount` dispatch), the **metadata cache fill path** (`getattr`, `readdir`, `readvnodes`), and the **post-mount on-disk metadata consumers** reached by a syscall against a file on the already-mounted volume. Derive the third class from the kext symbol table rather than a fixed list: `ipsw macho info --symbols -t <kext> <kernelcache> | grep -oE '_[a-z0-9_]*vnop_[a-z_]+'`. HFS instances that fall out today: `_hfs_vnop_getxattr` -> `_hfs_getxattr_internal` (CVE-2026-64697), `_hfs_vnop_listxattr`, `_hfs_vnop_removexattr`, `_hfs_vnop_readdirattr` -> `_hfs_readdirattr_internal`, `_hfs_vnop_readlink`, `_hfs_vnop_search`, `_hfs_vnop_getattrlistbulk`. These reach on-disk structures the mount parser never touches: the **attributes B-tree**, `HFSPlusAttrForkData`, and the **extent-overflow B-tree**.
- **APFS is a live kernel kext target, not an audited surface.** The in-kext APFS parser (`com.apple.filesystems.apfs`) handles the container superblock, space-manager free-chunk B-tree insert/delete, btree node merge/split, and volume-manager zerofill chunk callbacks. Bug classes include OOB writes into a btree node buffer from an attacker-controlled key/record length or count, and missing bounds checks when a `j_inode` or `j_drec` record size is used to index the node. Evidence anchor: CVE-2026-84523 (APFS OOB write, macOS 27.0/26A428), missed because APFS was absent from the target list.
- In the disassembly, look for `memcpy`/`memmove`/`bcopy` or indexed loads whose size/offset originates from the on-disk volume descriptor, path table, directory record, or FAT boot sector, and compare against a trusted buffer limit.
- Look for integer promotions: 16-bit ISO-9660 length fields sign-extended or added to a 32-bit pointer without overflow checks; UDF tag/length fields used before the descriptor CRC is validated; HFS+ catalog record lengths taken from the record header; and the attribute-fork instance of the same shape, a cumulative extent `blockCount` sum (`HFSPlusAttrForkData` at `+0x1c`+8n) compared against a `totalBlocks` field (`+0x14`) taken from the same attacker-supplied record. That asymmetry is the exact CVE-2026-64697 defect: the fixed build adds a per-iteration `cmp w9, w10 / b.hs` rejecting `cumulative >= totalBlocks`.

Concrete anchor: CVE-2026-64698 fixed in `cd9660` on macOS Tahoe 26.6 — `com.apple.filesystems.cd9660`, component text "An app may be able to cause unexpected system termination or read kernel memory".

## 3. Gated-vs-ungated differential

The safe sibling path validates the on-disk length/count against the buffer or block size before copying/indexing. The vulnerable path either:
- omits the check because it assumes the volume descriptor is trusted, or
- checks against a value also derived from the attacker input (e.g., the descriptor's own claimed size).

## 4. Trigger surface / reach

Attacker model:
- **Local kext**: a local app (sandboxed or not) that can present a filesystem image to the kernel.
- **Network filesystem client**: an attacker on the local network who can impersonate or operate a hostile file server, OR a local app that mounts a remote share.

Reach paths:
- Double-click or `hdiutil attach` a DMG/ISO/UDF image.
- Insert removable media formatted with the target filesystem.
- Call `mount(2)` or `FSKit` APIs that reach the legacy kext fallback.
- Safari / Mail / Messages auto-mounting a downloaded `.iso` or `.dmg` (0-click or 1-click).
- **Mount a hostile NFS/SMB/AFP/WebDAV share** (`mount_nfs`, `mount_smbfs`, Finder Connect to Server) and perform I/O (readdir, read, lookup, getattr).
- **Impersonate an NFS/SMB/AFP/WebDAV server** on the local network and wait for a victim to mount or auto-discover it.
- **Post-mount local-image metadata lane (two steps).** Attach the image, then drive the post-mount on-disk metadata syscalls against files on it: `xattr -p`/`getxattr(2)`, `xattr -l`/`listxattr(2)`, `xattr -d`/`removexattr(2)`, `readlink(2)`, `getattrlistbulk(2)`, `ls -l`. The local-image reach path must not terminate at attach: a clean mount is NOT a negative result for this class, because the mount parser and the VNOP metadata parsers are different leaves that fail independently.

The **distinct victim** is `kernel_task`; the artifact is a panic IPS with the vulnerable kext function on the faulting thread. A userspace mount-helper crash is NOT this class.

## 5. Gate-0 Verify

Required artifact (one of):
- Kernel panic IPS where `procname` is `kernel_task` and the faulting thread's backtrace includes the target kext symbol (e.g., `cd9660`, `hfs`, `msdosfs`).
- A `dtrace` probe or kernel log line showing the kext leaf executed with attacker-controlled bytes from the mounted image.
- A controlled kernel memory disclosure capture (leaked bytes the attacker could not supply) with the kext on the read path.

SIP-on target required. MTE tag-fault on the M5 host is not sufficient — reproduce on the non-MTE M2 per `apple-verify-gates` §2a.

## 6. Known walls

- **FSKit / ExtensionKit appex path is userspace-only.** On macOS 26.x, ExFAT and many filesystems parse in a uid=501 sandboxed `com.apple.fskit.*` appex; crashes there are not kernel kext bugs. Verify the panic/log actually names a kernel kext (`com.apple.filesystems.*` or `com.apple.driver.*`).
- **Mount rejected before parser reach.** If `mount` returns `EINVAL`/`ENOTSUP` without entering the kext, the malformed field is not reachable. Build a structure-preserving mutant that keeps the magic/superblock valid.
- **Self-inflicted harness crash.** A crash in your own process while building the image proves no boundary; the panic must be in `kernel_task`.
- **Recoverable kernel panic only.** A deliberate assertion/guard panic with no attacker-controlled read/write/register state is NEG per `known-walls`.
- **Mount-only probe is not a NEG for a VNOP leaf.** A `TARGET_TRIGGER_SENT=1` run whose only trigger was `mount`/`hdiutil attach` does NOT close a lead whose changed leaf sits under a VNOP (`_*_vnop_getxattr`/`listxattr`/`readdirattr`/`readlink`/`getattrlistbulk`), because those leaves never execute at mount. Such a run is an incomplete trigger, not negative evidence: you must attach AND then issue the post-mount syscall (see §2 and §4). This is the exact gap that lost CVE-2026-64697 (`_hfs_getxattr_internal`): three mount-and-see runs returned clean mounts and read as NEG on a surface holding a 9.8.

## 7. The appleworm-mem loop

After each run:
- Crash: `${MEM} observe -surface filesystem-kext -strategy <kext>-mount-parser -outcome crashed -far 0x... -evidence <ips-path>`.
- Leak: `${MEM} observe -surface filesystem-kext -strategy <kext>-metadata-read -outcome leaked -novel -note "<leaked bytes + kext leaf>"`.
- Wall: `${MEM} learn -surface filesystem-kext -claim "<kext>: <methodology> dead on <build>; classes NOT attempted: <...>; reason different class cannot live: <...>"`.

Always cite the build, kext bundle ID, and the exact malformed field that reached the leaf.
