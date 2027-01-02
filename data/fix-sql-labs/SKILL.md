---
name: fix-sql-labs
description: "Reproduce and fix deliberate Azure SQL Database and SQL Server 2025 performance problems in standalone disposable labs: missing indexes, parameter conversions, CPU capacity, blocking, deadlocks, memory grants, read IO, buffer churn, and a healthy-cache control. Use for reproductions under troubleshoot/performance, not production incidents."
---

# Standalone SQL reproduction labs

1. Read [lab safety and execution](../../../troubleshoot/performance/reproduce.md).
   This skill is for **deliberate reproductions**, not incident diagnosis; use the
   existing `perf-*` incident skills for production investigations.
2. Select exactly one guide below and read it **in full**, including its SQL files.
   Never run workloads, setup, fixes, cleanup, provisioning or other mutations
   without explicit approval for the named **disposable lab target**, action,
   scale/concurrency and cost. A request to explain or inspect is not approval.
   Verify connection server/database independently; never bypass the database and
   session-context guards. Do not infer consent from this skill being loaded.
3. Use the guide's separate-session order and concurrency. Keep the bounded
   workload attended; no background production load, SQL agent, monitoring
   dependency or automatic deployment/scaling. Do not substitute serial runs.
   Stop on **any error**; do not advance to fixes or cleanup automatically.
4. Diagnose the expected mechanism using actual evidence. Propose the mapped fix
   and obtain mutation approval separately. Compare the same workload and distinct
   time windows before/after. Do not promise that memory percentages, session
   counts or missing-index suggestions prove a diagnosis.
5. Report observations versus assumptions honestly. Supported targets are Azure SQL
   Database and SQL Server 2025. Earlier SQL Server versions, Managed Instance and
   SQL database in Fabric may work but are untested: say so before proceeding and
   report results as untested. On SQL Server, follow the
   guide's Platforms section: use Windows auth (`-Authentication Windows` in the
   runner) and never change `max server memory`, cores or other instance-wide
   settings except on a dedicated test instance the user owns and approves.
   Six labs ran on SQL Server 2025; the Azure runs were only validated offline.
   Keep query/data captures private. Cleanup/drop/scaling needs explicit approval;
   stop workload connections first and follow cancellation/rollback instructions.

| Scenario guide | Exact lab database | Incident skill (not a reproduction runner) |
|---|---|---|
| [highcpu-missing-index](../../../troubleshoot/performance/highcpu-missing-index/readme.md) | `perf_lab_missing_index` | `perf-cpu-missing-index` |
| [highcpu-antipattern](../../../troubleshoot/performance/highcpu-antipattern/readme.md) | `perf_lab_antipattern` | `perf-cpu-antipattern` |
| [highcpu-lackofresources](../../../troubleshoot/performance/highcpu-lackofresources/readme.md) | `perf_lab_cpu_capacity` | `perf-cpu-capacity` |
| [waiting-blocking](../../../troubleshoot/performance/waiting-blocking/readme.md) | `perf_lab_blocking` | `perf-blocking` |
| [waiting-deadlocks](../../../troubleshoot/performance/waiting-deadlocks/readme.md) | `perf_lab_deadlocks` | `perf-deadlocks` |
| [waiting-memorygrant](../../../troubleshoot/performance/waiting-memorygrant/readme.md) | `perf_lab_memorygrant` | `perf-memory-grants` |
| [highio-reads](../../../troubleshoot/performance/highio-reads/readme.md) | `perf_lab_read_io` | `perf-read-io` |
| [memory-pressure](../../../troubleshoot/performance/memory-pressure/readme.md) | `perf_lab_memory_pressure` | `perf-buffer-churn` |
| [high-bpool](../../../troubleshoot/performance/high-bpool/readme.md) | `perf_lab_healthy_cache` | `perf-healthy-cache` |
