---
name: ssotize-local
description: "Consolidate duplicate files or directories into one canonical home after approval, held as an identity by this machine's filesystem: hardlink, symlink, junction, or bind mount, with bytes, ACLs, owner and mode, named streams, xattrs and kept timestamps preserved. Use when consumers need the same bytes at several paths and textual references cannot serve them, when asked to hardlink, symlink, junction or bind-mount duplicate copies, or to dedupe identical files or trees on disk without breaking their readers."
---
Give duplicated files or trees one canonical home and make every other path a filesystem identity of it, after an audit and an approval.

## Goal
Move duplicated files/trees to one canonical home and link every consumer path via hardlink, symlink, junction, or bind mount without losing bytes or preservation contracts (ACLs, owner/mode, named streams, xattrs, kept timestamps). Use when textual references cannot serve consumers. `-local` means portability depends on the mechanism; no-scatter runs change nothing, and stopping at any gate is valid.

## Workflow
Run deterministic checks with `node scripts/identity.mjs` (`probe`, `digest`, `compare`, `link`, `verify`, `unlink`; all accept `--json`).
1. **Audit.** Run the **ssotize** skill steps 1 to 7 on the duplicates to produce the **inventory** (occurrences, canonical home/reason, contradictions, unique details); its gate is step 8 here, so one plan stops once. Stop if `ssotize` is absent.
2. **Extend inventory for links.** Add consumers, aliases, trust boundaries, hidden/empty entries, and nested links (targets resolved explicitly).
3. **Probe, never assume.** Run `node scripts/identity.mjs probe <path>...` on every candidate and destination parent; record command, exit code, output, and time. Separately probe destination permission, locality, filesystem, mount privilege, and ancestor links/mounts (temp probe is the only audit write).
4. **Ask about writers.** Ask verbatim: `"Can every concurrent writer be excluded for the whole mutation and verification interval by a maintenance window or a lock every writer honors?"` Only explicit yes counts. Otherwise report `"Exclusive access unproven for <path>; no mutation"` and stop. Never kill unrelated processes.
5. **Digest and compare (read-only).** Run `node scripts/identity.mjs digest <path>...` and `node scripts/identity.mjs compare <a> <b>` (exits 0 equal/linked, 3 divergent/unique, 1 error). Inspect ACLs, owner/mode, streams, xattrs, and timestamps separately and report deltas; missing tools or denied reads leave the contract unproven.
6. **Classify** each candidate against the canonical home:
   - Identical bytes + contract (`eligible`): approved linking, no backup.
   - Identical bytes, differing/unreadable contract (`unproven`): name deltas, stop or resolve preservation explicitly.
   - Divergent bytes (contradiction): stop for human choice/merge; never newest/largest wins.
   - Present in one place (`fold`): run the **ssotize** skill under own approval, then re-audit steps 1-6.
   - Already linked to canonical (`identity-proven no-op`): report and re-verify; never relink.
7. **Report** per path beside the occurrence table: chosen rung, displaced names, preservation locations, proof, reverse actions.
8. **Approve.** Request exact approval `"link if still identical at the mutation step"` (covers neither unresolved conflicts, later changes, folds, merges, nor copies). Confirm which timestamps must be kept and preserve any duplicate's required timestamp before linking.
9. **Re-check before every write.** Re-enumerate and re-read path, mtime, size, sha256, contract, identity, and exclusion evidence; any change stops the write, names the delta, and returns to steps 1 and 8. Proven equality skips backup; unproven candidates require verified independent preservation first (stop if impossible).
10. **Link, one rung per case.** Run `node scripts/identity.mjs link <canonical> <alias> --mechanism hardlink|symlink|junction [--staged <absent-sibling>]` (never overwrite uninspected paths or recursively delete; preserve originals/stages on failure):
    - File hardlink (same supported local volume, parent perm; never on directories) -> `link --mechanism hardlink`.
    - Symlink (first choice for dirs, fallback for files, probed creation/parent perm) -> `link --mechanism symlink`.
    - Junction (Windows dir fallback: writable parent, absolute local non-network target) -> `link --mechanism junction`.
    - Bind mount (Linux only, explicit human choice, probed privilege, empty mount point, persistence plan; never silent fallback).
    - Copy (explicit consent only; report `"no longer SSOT"`).
    Docs (require step 3 probe): https://learn.microsoft.com/en-us/windows/win32/fileio/hard-links-and-junctions , https://man7.org/linux/man-pages/man2/link.2.html , https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man2/link.2.html
11. **Verify (read-only) after every mutation.** Run `node scripts/identity.mjs verify <canonical> <alias>...` against manifest and contract (hardlinks: equal dev:ino + covering nlink; symlinks/junctions: resolve to canonical; all members hash equal; bind mounts: own mount/source/identity proof; never write sentinels to live targets).
12. **Reverse by mechanism** after approval and disposable-data probe: `node scripts/identity.mjs unlink <alias> --stage <dir>` (`<dir>` on alias volume outside linked tree; junction removed nonrecursively per https://learn.microsoft.com/en-us/dotnet/api/system.io.directory.delete ). Verify staged contract, canonical, and remaining aliases; bind mounts require explicit non-forced/non-lazy unmount without copying. Keep receipts/originals on partial failure.

## Rules
- Never write before step 1 audit and approval. Confirm any trust-boundary crossing (private/public, internal/customer). Never follow a link to delete targets or recursively delete aliases.
- Portability: hardlinks do not survive git clone; relative symlinks travel with layout unless `core.symlinks=false` (https://git-scm.com/docs/git-config#Documentation/git-config.txt-coresymlinks); absolute symlinks need matching paths; junctions are Windows-local-absolute; bind mounts need host persistence; copies are not SSOT. Prefer directory links when additions/deletions/replacements must propagate; re-verify file hardlinks after saves.
- Failure register (does not replace live proof): replacing saves sever hardlinks (sourced, unmeasured); checkout/stash writes replacements (sourced); non-preserving restores expand sets (sourced); cloud sync may break links (sourced, probe per host); post-audit edits invalidate equality (historical); equal bytes hide differing ACLs/streams/xattrs (proposed); concurrent writers race after final hash (proposed).

## Verification
Confirm before finishing: (1) step 1 audit and approval preceded writes (no-scatter/stop valid); (2) probed rungs, writer exclusion, and approval recorded; (3) pre-write deltas reported and required preservation verified; (4) identity, hashes, and contract proven across all names; (5) applicable failure classes re-verified; (6) any reversal proven; (7) receipts include command, exit code, time, before/after identity, preservation path, and unresolved fields; (8) final report separates linked, read-only, and human-decision items.
