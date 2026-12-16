---
name: production-readiness
description: Assess whether a service or release can be deployed, observed, recovered and maintained safely.
---

1. Map the critical request or job, dependencies, persistent state, owners and agreed reliability and recovery targets. Flag missing targets instead of inventing pass criteria.
2. Trace a dependency outage or partial write through timeouts, retries, idempotency, queue limits and degraded behaviour. Check capacity evidence, configuration, secret handling and patch ownership.
3. Match user-visible failures to actionable alerts, dashboards and an on-call runbook. Check staged rollout, stop conditions and rollback compatibility with migrations and mixed versions.
4. Verify restore evidence against acceptable data loss and recovery time. Rehearse in isolation where authorised. Distinguish documented procedures from demonstrated recovery.
5. Give a release recommendation with evidence, blockers, owners and concrete retest criteria. Assessment alone grants no deployment authority.
