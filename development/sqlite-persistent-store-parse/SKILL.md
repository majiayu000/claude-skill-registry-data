---
name: sqlite-persistent-store-parse
description: >
  Hunt memory corruption in a privileged or sandboxed consumer that opens an attacker-DELIVERED
  SQLite / Core Data / WAL / persistent-store file and parses its rows, blobs, or serialized
  values. The invariant is a count, byte-length, varint, or stored class tag read from the DB
  and trusted by Apple code downstream of SQLite's own checks. Anchored on Apple advisory 150281
  (MobileBackup CVE-2026-145459, "maliciously crafted SQLite database ... arbitrary code
  execution", exploited in the wild).
phase: entrypoint-discovery, hypothesis-generation, hypothesis-validation
win_class: memory-safety
entrypoint_types: file, spotlight, quicklook, daemon-file-open, backup-restore, sync
trusted_fields: count, length, index, type
chains_with: integer-overflow-alloc, type-confusion-deserialize, spotlight-importer-infoleak, negative-space-differential, apple-verify-memsafety
gate_artifacts: crash-ips-distinct-victim, delivery-boundary-trace, baseline-valid-db-control
target_flag_applicability: commpage-user
default_oracle: crash IPS whose procName is the distinct consumer, parse leaf on the faulting thread
negative_policy_traps: harness-opens-own-db, sqlite-internal-check-rejects-file, same-uid-self-corruption
---

# sqlite-persistent-store-parse

## 1. Invariant

**A consumer opens a DB file it did not author, SQLite's engine accepts the file (header, page, and b-tree checks pass), and Apple code then trusts a value that the engine only treats as opaque data: a BLOB length, a TEXT/BLOB column feeding a `memcpy`, a serialized object's class tag or element count, a row count used to size an array.** SQLite validates its own structure. It does not validate the meaning of the application payload stored inside a valid row. The bug lives in the application layer above `sqlite3_step`, plus the few engine paths that trust attacker-defined schema (shadow tables, virtual tables, user-defined functions).

Memory-safety class. Chain with `integer-overflow-alloc` (blob length or count math) and `type-confusion-deserialize` (class tag in a stored archive). Apply §9 caller trace and §9d from `apple-verify-memsafety`: FAR must be non-zero in mapped memory. A bad length that makes the alloc fail gives a NULL deref and is NEG.

## 2. Derive-don't-hardcode: locating the parse leaf

Do not start from a list of daemons. Enumerate consumers from the binary and runtime, then rank.

1. **Enumerate DB-opening consumers.** On the shipping build, find every image that imports `sqlite3_open*` (incl. `_v2`, `sqlite3_deserialize`), Core Data (`NSPersistentStoreCoordinator`, `NSSQLiteStoreType`, `addPersistentStoreWithType`), or a wrapper (FMDB-style, `SQLite` private frameworks, `PersistentStore` classes). Derive from `nm`/import tables across the dyld shared cache and `/System/Library/**` daemons, never from memory. At runtime confirm which processes actually open files by `fs_usage -f filesys` / `opensnoop` while exercising backup, restore, sync, import, and indexing flows. A static import is not reach (§11).
2. **Rank by delivery channel.** Keep consumers where the DB path or bytes can come from outside the consumer's own trust domain: a file in a user-writable or removable location, a synced or restored container, a backup set, an app container read by a privileged helper, a downloaded or attached file, a migration source. Drop consumers that only open a DB the same process wrote under a private path.
3. **Find the row-to-memory leaf.** From each `sqlite3_column_blob`, `sqlite3_column_bytes`, `sqlite3_column_text`, `sqlite3_column_int64`, and Core Data attribute accessor, follow the returned value forward. Flag where it becomes: an allocation size, a `memcpy`/`memmove` length, a loop bound, an array index, a `NSKeyedUnarchiver`/plist/protobuf input, or a class lookup. That sink is the leaf. Common shape: `bytes = sqlite3_column_bytes(...)` is read once, then a second field (a stored "count" or "stride") is multiplied against it, with no relation check.
4. **Differential across sibling columns and tables.** Per `negative-space-differential`: within one consumer, list every column/table handler. Find the one that bound-checks its blob length or count against the buffer and the sibling that omits it. The omission is the lead.
5. **Engine-level surface (separate sub-class).** SQLite treats shadow tables of FTS3/FTS5/R-Tree and attacker-chosen schema SQL (`sqlite_master.sql`) as trusted unless the connection sets `SQLITE_DBCONFIG_DEFENSIVE` / `SQLITE_DBCONFIG_TRUSTED_SCHEMA=0`. Check per consumer connection whether defensive mode is set, whether `PRAGMA trusted_schema` is on, and whether virtual-table modules or app-registered SQL functions are reachable from the stored schema. A connection with defensive mode off that opens a delivered DB exposes the shadow-table-blob class (public CVE-2018-20346 "Magellan" shape) in whichever SQLite build Apple ships, so read the shipped `sqlite3_libversion` and diff against upstream fixes.

## 3. Trusted fields to drive (attacker-controlled, valid-file-preserving)

Mutate only fields that keep the file loadable, so SQLite's header and b-tree checks pass and the field reaches the leaf.

- **Application payload (primary):** BLOB byte-length vs. an in-blob header count/length; row count vs. a stored "number of entries" column; serialized-type tag or `$class` name inside a stored archive/plist/protobuf; element counts in a stored array; offset/stride columns; string length fields embedded in a TEXT column; a numeric column used as an index.
- **Record-format fields (engine layer, only when the consumer path is custom or the build is unpatched):** varint-encoded serial-type sizes in the record header, payload-size varint, overflow-page pointer and chain length, cell-count and cell-pointer array on a page, freelist trunk/leaf counts, page-count in the header vs. file size, WAL frame count, WAL salt/checksum, `-shm` index.
- **Schema fields:** column count and declared types vs. what the application indexes by position (`sqlite3_column_*(stmt, i)` with `i` assumed valid), `PRAGMA user_version` or app-id gating a migration path that runs before validation.
- **Core Data specifics:** `Z_PRIMARYKEY`/`Z_METADATA` plist (a stored archive, so `type-confusion-deserialize` applies), entity/attribute external-binary references, transformable attributes (secure-coding allowed-class set), model-version migration.

Record the leaf, the field, and the mutation strategy in project memory BEFORE any campaign. Per Fuzzing discipline there is no blind fuzzing. Each run is disasm-anchored, structure-preserving, and coverage-aware.

## 4. Gated-vs-ungated differential

The decision the vulnerable path skips: **validate the stored value against the buffer/record it indexes (length ≤ remaining, count × size does not wrap, class ∈ allowed set).** Find a sibling column, table, or code path in the same consumer, or the same parser in a newer build (N vs N+1 diff), that applies the check. The asymmetry is the bug. For advisory-driven work (e.g. CVE-2026-145459), diff the named image N-1 vs. N and read the added `cmp`/`b.hs`/`umulh`/`isKindOfClass:` as the patch locator. Confirm the patched function is reached by a DB row value, not by an unrelated input.

## 5. Trigger surface / reach: the delivery boundary (Gate 0)

The DB must cross a boundary into a REAL consumer. The harness may only PRODUCE the file.

- Valid boundary shapes to reason about (derive per build; do not treat as a target list): a user or removable-media file ingested by Spotlight/`mdworker` importers or QuickLook generators; a backup/restore set read by a backup daemon (MobileBackup/backupd family); a synced or migrated container opened by a system daemon; a chat/photo/knowledge store opened by its owning daemon after an attacker-influenced write into its input path; an app-container DB read by a privileged helper.
- Not a boundary: the PoC harness (or any process under the same uid and trust domain) calling `sqlite3_open`, Core Data, or the Apple library on a file it created. That is self-corruption (LIBRARY / SELF-CORRUPTION CLAUSE) and is a HOLD, never a submission.
- Prove reach with a trace from the consumer's side: `fs_usage -w -f filesys <pid>` / `opensnoop` / unified-log line showing the victim process opened the planted path, plus the path's provenance (who can write it, from which uid or sandbox). Static call-graph reference is not reach.
- Sandbox/TCC-class boundaries are SIP-independent when a denied-baseline proves enforcement. Memory-safety proof still runs on the SIP-on target build, not a SIP-off or seed-only build.

## 6. Structure-preserving corpus construction

1. Start from a REAL valid DB the consumer itself writes (let the consumer create it by normal use, or copy a populated store from the lab target). Confirm it opens in the victim via the delivery path with no error, as the baseline control.
2. Parse it with `sqlite3`/`.dbinfo` and record page size, schema, row/column layout, and which column feeds the leaf from §2.3.
3. Mutate ONE field at a time at the byte offset located by row-level parsing (not a blind file-level flip). Re-run `PRAGMA integrity_check` / `quick_check` on the mutant when the consumer does not require corruption: if SQLite itself rejects the file, the field did not reach the leaf, so the mutation is out of the model. Where the target field is application payload, SQLite will not detect the change at all. That is the sweet spot.
4. For length/count fields, sweep boundary values derived from the leaf's math: `0`, `1`, `n+1` over the real buffer, `2^31-1`, `2^32-1`, `2^32 / elemSize`, `INT_MAX / elemSize + 1`. For tag fields, substitute a different valid class/type id from the consumer's own dispatch table.
5. For WAL, craft a `-wal` with valid header, salt, and checksum so recovery accepts it, then vary frame count and page numbers. Compute checksums; never rely on a broken checksum being skipped.
6. Keep the pristine file for the double-verify and the denied-baseline control. Every mutant needs a matching unmutated run showing no fault.

## 7. Gate-0 Verify (mandatory)

Accept only one of:

- **Crash IPS in the distinct victim.** `procName` is the consumer (daemon/importer/QuickLook extension), not the harness. The parse leaf from §2.3 (or a frame under it) is on the faulting thread. FAR is non-zero and in mapped memory, or the faulting access is attacker-derived (what-register traced to a DB byte). Read `procName`, `procPath`, ESR (load vs. store), and `.dext` or extension path from the `.ips` itself. Price by domain and rung from the artifact (`apple-target-flags` §1): a load at a controlled address is register-control, the lowest rung.
- **Observable side effect in the victim.** A dtrace/unified-log line showing the privileged consumer executed the leaf on attacker-chosen bytes, or captured state/leaked bytes the attacker could not otherwise supply (full `LEAK_ORACLE_VALID=1` audit from `info-leak-aslr` §3a applies to leak claims).

Also required: the baseline-valid-DB control (no fault), the delivery-boundary trace from §5, `ORACLE_VALID=1` on any state-change claim, and the faulting-leaf disasm showing the missing guard. Verify on the shipping SIP-on build, in the consumer's default runtime (no GuardMalloc, DYLD_INSERT, shrunken stacks). MTE tag-fault on the M5 host does not mean unexploitable; reproduce on the non-MTE M2 (§2a).

## 8. Known walls

- **SQLite's own checks.** Page-header, cell-pointer, varint-size, and overflow-chain validation reject most record-format mutations before Apple code runs. A mutant that fails `integrity_check` and is rejected by the consumer is a WALL for that field on that build, not for the class: record (a) the field attempted and (b) the application-payload and shadow-table classes NOT attempted.
- **Defensive-mode connections.** `SQLITE_DBCONFIG_DEFENSIVE` / `TRUSTED_SCHEMA=0` close the shadow-table sub-class for that connection only. Verify per connection, per build, via runtime (`sqlite3_db_config` call or behavior test). Do not generalize from one daemon.
- **Self-corruption trap.** A harness that opens its own crafted DB and crashes inside Apple's library proves nothing. Same for Core Data stores opened by a same-uid helper the attacker already controls.
- **Allocation-failure DoS.** A huge declared length that makes `malloc`/`resize` fail gives FAR=0 NULL deref, which is recoverable DoS and NEG (§9d).
- **Validated-before-use.** Consumer clamps the length against `sqlite3_column_bytes`, or decodes with `decodeObjectOfClass:` plus a tight allowed set: gated correctly, move to the sibling column.
- **Guard-build rule.** A disproof citing a bound/check is valid only on that build. Re-disassemble the guard on the oldest supported build in the matrix before recording `killed-fp`, since the guard may itself be the vendor patch.
- A dead verdict needs the `known-walls` record: bug class attempted, classes not attempted (application payload / engine record / shadow table / WAL / Core Data archive), build, and why no other class lives on that surface. Otherwise it is a build-bounded HOLD.
- Cross-reference `known-walls`.

## 9. Evidence anchor

Apple advisory 150281: MobileBackup, CVE-2026-145459, "Processing a maliciously crafted SQLite database may lead to arbitrary code execution", reported exploited in the wild. This establishes that an Apple consumer on a backup/restore path ingests attacker-influenced SQLite and that the result is code execution, and it names the highest-payout class in its batch. No local runtime instance of this class exists yet in project memory; the first instance recorded under this skill must replace this note with its IPS and function+vaddr (additive edit).

## 10. The appleworm-mem loop

- Per consumer enumerated: `appleworm-mem observe -lead <consumer-image> -surface <DB path/store type> -outcome hold -boundary <delivery path, e.g. uid-501 file -> root daemon> -note "leaf=<binary:function> field=<column/blob header> build=<build>"`.
- A proven delivery boundary with no primitive yet: same command with `-boundary` and NO `-primitive`, so `routeEscalation` opens a StageBoundary escalation. Drive the un-hunted sibling columns/tables from §2.4.
- A reached primitive (crash with leaf on faulting thread, register control, controlled OOB): `appleworm-mem observe -primitive <root cause> -boundary <delivery boundary> -component-class <distinct victim> -outcome crashed [-novel]`. Typed fields only; prose notes are invisible to the finishing lane.
- OOB read with a reachable sink back to the attacker (re-encoded derivative, backup contents, daemon response): add `-exfil-sink <kind>`.
- Disproved lead: `appleworm-mem observe -outcome killed-fp -build <exact build> -disproof-class <input-validated-before-use|same-process-self-boundary|...>` with the guard cited.
- On a build bump: `appleworm-mem coverage -gaps`, then re-probe the consumers and fields marked walled.


## 11. Seeded macOS reach (concrete, 2026-12-21 recon)
The iOS MobileBackup binary (CVE-2026-145459) is not shipped on macOS, but the SAME attacker-delivered-DB class has concrete macOS victims found by disasm recon; start here before broad enumeration.
- **AMPDevicesAgent** -- /System/Library/PrivateFrameworks/AMPDevices.framework/Versions/A/Support/AMPDevicesAgent (Finder iOS-device backup agent, runs as the user). Links libsqlite3, one sqlite3_open call site, references Manifest.db (file offset 0x7435d8) plus Manifest.mbdb / Status.plist / MobileSync. Delivery boundary: a connected or compromised iOS device writing its backup over mobilebackup2 into ~/Library/Application Support/MobileSync/Backup/<UDID>/, or a seeded backup tree. Gate-0 = crash inside AMPDevicesAgent parsing the planted Manifest.db. First leaf to trace: the function that references Manifest.db @0x7435d8 and opens it.
- **backupd** -- /System/Library/CoreServices/TimeMachine/backupd (root). Links libsqlite3; no DB filename literal found yet (trace the open path). Delivery boundary: a hostile Time Machine destination volume.
- **iOS-native MobileBackup** -- the in-the-wild 0-day itself. iOS/iPadOS IPSWs 26.3.1-26.6 are catalogued on the runtime host (`/Users/niels/ipsw-ios`, `/Users/niels/ipsw-ipados`); since CVE-2026-145459 was fixed in 27.3.1, the 26.x build is the VULNERABLE pre-patch side. BUT the on-disk extraction is partial (fs metadata only, ~87 MB, no dyld_shared_cache) and the source .ipsw was evicted, so MobileBackup's code is not currently on disk. ACTIONABLE (not a wall): `ipsw dyld extract <26.6-or-27.2-DSC|IPSW|URL> MobileBackup` (tool `ipsw` v3.1.76x present) pulls the single dylib; gated on ~10 GB free (host at 96%, 42 GB free -- watch eviction of demanded builds, see verify-deletion-policies feedback). For the patch-diff side, 27.3.1 is public. The iOS Simulator runtime is an empty shell; do not use it.
