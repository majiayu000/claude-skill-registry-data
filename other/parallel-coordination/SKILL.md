---
name: parallel-coordination
description: "Coordinate explicitly authorized independent workers with exact ownership and shared resource claims; this skill does not authorize spawning or increase host limits."
license: MIT
---

# Parallel coordination

Confirm current user/project authority and available host limits before delegating. This skill supplies coordination techniques, not permission. Use `node tools/scopeway.mjs route` for applicable workflow rules and the same task engine reached through `node tools/scopeway.mjs resume`.

Assign a bounded outcome, exact owned paths, acceptance, public interface, and dependency to each worker. Tell workers they are not alone and must preserve others' edits. One integrator owns shared contracts. Claim ports, devices, caches, build outputs, and other shared resources as well as files. Keep heavyweight work within the configured limit.

Keep related dependent steps with their owner. Reuse source facts and evidence rather than sending every worker broad context. A worker submission is a claim until the integrator checks actual files, relevant receipts, interface consistency, and parent acceptance.

Do not recover a resource from lock age, old PID, or role name alone; establish that its prior writer stopped. Continue independent authorized work while one dependency is blocked. Preserve current amendments and all unmet criteria in the canonical record. Review readable working code, failure behavior, and integration rather than comment volume or confident status prose.
