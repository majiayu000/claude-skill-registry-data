---
name: feature-delivery
description: "Implement a requested feature through its real entry point, state, producer and consumers, including failure states; preserve the project's existing architecture."
license: MIT
---

# Feature delivery

Turn the request into observable behavior at its actual entry point. Trace the existing caller, authoritative state and downstream consumers before choosing where to implement it. Reuse the owning module and public contract; a second path needs a concrete consumer or failure boundary.

Implement a coherent usable slice through the real system. A visible button without its action, a successful response with no persisted effect, or a mock substituted for the requested integration leaves acceptance unfinished. Keep test fixtures and illustrative data distinct from live behavior.

Cover the selected journey's normal, empty, denied and failed paths where applicable. Preserve explicit exceptions and surrounding behavior. Bind substantial requirements to the repository's real checks; use the existing canonical task rather than another planning document. If a dependency or credential is unavailable, complete independent work and name the exact unverified boundary.

Verify through the normal entry point and at least the relevant regression boundary. Report the working behavior, actual verification and remaining scope. Do not turn a small feature into a redesign or framework migration.
