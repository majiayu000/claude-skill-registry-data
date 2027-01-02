---
name: log-truncation
description: "Diagnose a SQL Server transaction log that will not truncate, keeps growing, fills up, or reports error 9002, with or without backups running. Cover missing log backups, active transactions, availability replicas, replication/CDC, checkpoints, and backup-related retention. Use for log reuse waits and VLF reuse under troubleshoot/backup-recovery; VDI/VSS is only an optional branch."
---

# Diagnose transaction log truncation

1. Read the [general diagnostic guide](../../../troubleshoot/backup-recovery/log-truncation/readme.md).
   Confirm the approved target, product/build, database identity, replica role,
   incident window/time zone, recovery model, symptoms/errors and free capacity.
   **Do not assume any backup, VDI product, or snapshot is involved.**
   This collector supports SQL Server 2019+ user databases on standalone
   instances/AG primaries, not system databases, secondaries, Managed Instance,
   Azure SQL Database, Synapse, or Fabric. Never bypass its platform guards.
2. Obtain approval for read-only collection and use an approved connection
   in the affected user database. Read scripts first. Do not invent targets,
   credentials, permissions, observations, or successful results. Keep evidence
   private under [secret-handling rules](../../../SECRET-SCANNING.md).
3. Begin with [log state](../../../troubleshoot/backup-recovery/log-truncation/01-log-state.sql).
   Separate allocated file size, used space, reusable whole VLFs, capacity/file
   limits, and the reported reuse wait. A large file alone is not an incident.
   Error 9002 can also reflect a disk/file limit or insufficient capacity.
4. Follow the evidence, not the original backup example:
   - `LOG_BACKUP`: identify the recovery model, established backup chain and
     actual successful non-copy-only log backups. Use
     [backup evidence](../../../troubleshoot/backup-recovery/log-truncation/03-backup-evidence.sql)
     when needed. A full backup is not a log backup; SIMPLE does not use log
     backups for normal reuse. Do not start a backup without separate approval.
   - `ACTIVE_TRANSACTION`: use
     [retention consumers](../../../troubleshoot/backup-recovery/log-truncation/02-retention-consumers.sql)
     to correlate transaction begin LSN/age, bytes and owners, including sleeping
     sessions. Largest writer is not necessarily the oldest blocker. ADR changes
     retention behavior; do not conclude cause from age alone or kill a session.
   - `AVAILABILITY_REPLICA`: use the same consumer collector for replica state,
     suspension, queue and reported progress. Primary observations about remote
     replicas can be stale; queues alone do not prove the truncation boundary.
     Do not resume/remove a replica or change availability mode automatically.
   - `REPLICATION`: check replication/CDC configuration and approved retained
     capture/Log Reader job status/errors with their owner. The consumer flags
     establish configuration, not capture health. Do not reset replication,
     mark transactions distributed, or disable CDC to clear a wait.
   - `CHECKPOINT`/`OLDEST_PAGE`: compare checkpoint/recovery progress and log IO
     deltas. A short wait can be normal; do not force checkpoints or change
     recovery targets without approval.
   - `ACTIVE_BACKUP_OR_RESTORE`: only now follow
     [log growth during backups](../../../troubleshoot/backup-recovery/log-growth-during-backups/readme.md).
     Native disk/URL backups are first-class cases. Distinguish streaming,
     snapshot processing and upload; VSS uses VDI, and neither a vendor
     "snapshot created" message nor OnThaw alone proves an exact release callback.
   - `NOTHING`, transient or other reasons: correlate VLF eligibility, write
     volume and repeated samples. Follow the guide's documented branches for
     mirroring, log scans, snapshots or XTP; escalate unsupported cases rather
     than coercing every incident into a backup or transaction diagnosis.
5. Compare a baseline and bounded samples, usually 30-60 seconds apart or
   existing monitoring, before/after an approved cause-specific action.
   Stop and report platform/permission/SQL errors. No automatic polling, backup,
   XE capture, workload, or remediation follows from selecting this skill.
6. Follow the same VLF by database/file/offset and sequence generation. An
   active-to-inactive transition shows reuse eligibility; rapid reuse can hide
   the inactive interval. Do not equate constant file size/counts with failure,
   compare unlike LSN representations as strings, or cross restarts/restores.
   UTC samples and server-local event times must be reconciled; capture is
   not atomic. A reuse wait is not a complete list/history of every consumer.
7. Report product/build, recovery model, sample times, allocated/used space
   and capacity, observed holdup, LSN/VLF transitions, likely owner/cause,
   confidence, alternatives and missing evidence. Propose one approved next
   action and comparable verification. Never shrink, restart, kill, switch
   recovery model, change flags, break the log chain, or restore automatically.

## Examples

- "The log is full and no backup is running": start with occupancy, capacity
  and reuse wait, then investigate the matching consumer. Do not ask for a
  VDI trace or launch a full/differential backup as the first action.
- "Log backups succeed but the log grows": check copy-only status, retained
  start/VLF transitions and all relevant consumers. Backup overlap is a
  hypothesis only if evidence shows it.
- "The file stayed large after the transaction ended": verify active/used
  space and VLF reuse; physical shrink is not the success criterion.

## Optional, separate teaching lab

Only with explicit approval of the named disposable target and mutations,
read the [native backup-overlap lab](../../../troubleshoot/backup-recovery/log-growth-during-backups/demo/readme.md)
in full. It demonstrates one branch, not the whole diagnostic scope. Never
run it merely because this skill is selected. Its overlap check can be
inconclusive; it does not certify VDI/VSS behavior or an internal release phase.
