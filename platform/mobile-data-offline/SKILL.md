---
name: mobile-data-offline
description: Use when designing or debugging mobile persistence, local databases, offline-first sync, caching, migrations, secure storage, or network/server-state behavior across iOS, Android, Flutter, React Native/Expo, and Kotlin Multiplatform — SQLite/Room/SQLDelight/Drift/WatermelonDB/SwiftData/CoreData, TanStack Query, conflict resolution, backup exclusion, Keychain/Keystore, and cache invalidation. Do not use for general backend/data engineering — use `data-engineer`; do not use for SwiftUI implementation details — use `swiftui-expert`; do not use for Compose implementation details — use `compose-expert`.
personas:
  - MOBILE
  - DEV
  - DATA
triggers:
  - offline first
  - offline-first
  - offline sync
  - mobile database
  - sqlite
  - room
  - sqldelight
  - watermelondb
  - drift
  - swiftdata
  - coredata
  - tanstack query
  - cache invalidation
  - secure storage
  - keychain
  - keystore
  - conflict resolution
tech_stack:
  - sqlite
  - room
  - sqldelight
  - watermelondb
  - drift
  - swiftdata
  - tanstack-query
---

# Mobile Data & Offline

## Objective

Design mobile data layers that survive real network conditions: intermittent connectivity, process death, migrations, multi-device writes, logout/account switching, clock skew, partial sync, and privacy constraints. Prefer boring, explicit consistency models over clever sync magic.

## Required workflow

1. **Classify data before choosing storage.** Secret, user-private, cached server state, local source-of-truth, derived/ephemeral, large binary, and telemetry data have different stores and retention rules.
2. **Choose the consistency boundary.** Decide whether the server, local database, or a CRDT/field-level merge owns truth. Write the conflict policy beside the sync implementation.
3. **Design migrations before schema changes.** Every persisted schema needs versioned migration, rollback behavior where possible, and a test with real old data.
4. **Model sync explicitly.** Pull-then-push or push-then-pull is a product decision. Record watermarks, tombstones, deletion propagation, retry behavior, and first-sync behavior.
5. **Namespace by account.** Include user/account id in cache keys, local database partitions, or file locations where multi-account use is possible. Define the logout/account-switch wipe contract.
6. **Separate secrets from data.** Tokens and keys go in Keychain/Keystore-backed stores, never SQLite/MMKV/UserDefaults/SharedPreferences/plain files.
7. **Design the UX states.** Cached content, first load, offline pause, refresh failure, conflict, unsynced writes, and retry are distinct states.

## Storage selection matrix

| Platform | Relational/local truth | Key-value/preferences | Secrets |
|---|---|---|---|
| Android/Kotlin | Room; SQLDelight for KMP/shared schema | DataStore (never SharedPreferences for new structured state) | Keystore-backed encrypted storage / Tink / androidx security where maintained |
| iOS/Swift | SwiftData/CoreData; SQLite/GRDB when control needed | UserDefaults only for small non-sensitive preferences | Keychain with appropriate accessibility class |
| Flutter | Drift; sqflite only for low-level needs | shared_preferences for primitives; Hive/Isar only with clear need | flutter_secure_storage |
| React Native/Expo | WatermelonDB/op-sqlite/Expo SQLite when local relational truth is required | MMKV for fast non-sensitive KV; AsyncStorage only for simple non-sensitive legacy needs | expo-secure-store |
| KMP | SQLDelight/Room KMP where supported | DataStore KMP/expect-actual | expect/actual platform secret stores |

## Non-negotiable rules

- Local database schemas and migrations are code-reviewed production artifacts, not implementation details.
- Never use client wall-clock time as the sole ordering authority for multi-device sync. Prefer server monotonic versions/timestamps and defend against clock skew.
- First sync is not an ordinary delta sync; define whether it means full download, empty upload, account bootstrap, or replacement.
- Deletes need tombstones or authoritative deletion events. Missing rows in a payload are not automatically deletions unless the protocol explicitly says so.
- Never leak backend exceptions, SQL errors, or raw datastore errors into UI/domain layers; map them to typed failures.
- Never cache one user's sensitive server state under keys reusable by another user.
- Never serialize secrets into analytics, logs, crash reports, sync payloads, backups, or test fixtures.
- Query caches are not durable offline databases. Treat TanStack Query/SWR-style cache as server-state cache unless a deliberate persistence contract exists.
- Large binary payloads belong in controlled file storage with references/metadata in the database, not as unbounded blobs in hot rows.
- Offline writes must expose unsynced/pending/error state when user trust depends on them.

## Reference router

| Need | Read |
|---|---|
| Pull/push sync, conflict resolution, tombstones, migrations, WatermelonDB lessons | `references/sync-patterns.md` |
| SQLDelight/Room/Drift/SwiftData migration discipline | `references/sql-migrations.md` |
| TanStack Query behavior, offline modes, optimistic updates, key design | `references/query-cache.md` |
| Keychain/Keystore, backup exclusion, file protection, MMKV limits | `references/storage-security.md` |

## Completion checklist

- [ ] Data classification, owner of truth, conflict policy, and deletion behavior are written down.
- [ ] Migration tests cover real old schema/data, including failure paths.
- [ ] Sync handles first sync, incremental sync, retry, offline queueing, and account switching.
- [ ] Query keys/database partitions are user-scoped where appropriate.
- [ ] Secrets use platform secure storage; sensitive files/backups are configured deliberately.
- [ ] UI exposes pending/failed sync when user data is at risk.
- [ ] Logout cleanup ordering is explicit and verified.

## Cross-references

- Swift implementation details: `swiftui-expert`
- Android implementation details: `compose-expert`
- Expo implementation details: `react-native-expo-expert`
- Release security review: `mobile-release-security`
