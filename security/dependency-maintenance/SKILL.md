---
name: dependency-maintenance
description: "Upgrade or replace a requested dependency within its owning runtime, preserve lockfile boundaries, and verify the application's affected integration and compatibility."
license: MIT
---

# Dependency maintenance

Resolve the dependency's owning manifest, lockfile, actual imports and runtime/toolchain constraints. Keep separate applications and language runtimes independent. Inspect the exact installed and requested versions and primary release or migration notes; do not assume the current default API matches this project.

Choose the smallest version change that serves the request. Review peer dependencies, native extensions, runtime minimums, lifecycle scripts and license or provenance changes where affected. A vulnerability identifier must map to the actual installed package and affected range; an advisory is not proof that the application is exploitable or repaired.

Use the repository's package manager and existing lockfile. Avoid global installations, unrelated broad updates and a second package manager. A lockfile regeneration that changes many unrelated packages needs inspection before acceptance.

Run the affected integration through its normal entry point, including a relevant failure path. Confirm application behavior and the resolved dependency tree. Report unsupported migrations, unavailable platforms and outstanding advisories precisely; a clean install alone does not prove compatibility or security.
