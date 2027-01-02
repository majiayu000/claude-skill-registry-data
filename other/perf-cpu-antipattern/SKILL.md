---
name: perf-cpu-antipattern
description: "Investigate high SQL CPU from query antipatterns, implicit conversions, parameter type mismatches, or non-sargable predicates on SQL Server and Azure SQL."
---

# High CPU: query antipattern

1. Follow the [common procedure](../../../troubleshoot/performance/readme.md#common-procedure-and-safety)
   and [scenario](../../../troubleshoot/performance/readme.md#high-cpu-query-antipattern).
   Confirm platform, permissions, approved connection and incident evidence.
2. Identify interval CPU contributors. Request a private plan, parameter metadata,
   and relevant index definitions if they are not already available.
3. Compare parameter/column types, lengths, collations, predicates and estimates.
   Prove the access-path impact; not every conversion warning prevents a seek.
4. Consider parameter sensitivity and data distribution before proposing a type
   or predicate change. Do not add indexes or clear plan cache automatically.
5. Obtain approval for a correction; verify result semantics, application bindings,
   representative parameters, plan, reads and CPU. Report observed versus inferred
   evidence and unknowns using the common format. Never invoke agents or load tests.
