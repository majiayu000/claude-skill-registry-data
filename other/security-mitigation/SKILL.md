---
name: security-mitigation
description: "Plan or verify defensive security mitigations for a confirmed finding, advisory, exposed setting, or dependency risk on an authorized system."
license: MIT
---

# Security mitigation

- Establish the affected component, versions, production settings, exposed data, and owning team using the advisory or incident record. Confirm local applicability with inventory, configuration, or logs.
- Identify the smallest containment that reduces exposure while the durable fix is prepared. Record ownership, service impact, expiry, and how to roll it back. Keep evidence and recovery material available.
- Prefer the supported fix at the owning boundary. For configuration or version changes, use a known-safe version and check transitive dependencies or deploy-time overrides where relevant.
- Verify with ordinary, authorized workloads and a synthetic denied or invalid input when needed. Confirm legitimate users still succeed and that monitoring shows the expected protection or version.
- Record residual exposure, coverage limits, and the condition for removing temporary controls. Keep sensitive indicators or account data out of public release notes.
