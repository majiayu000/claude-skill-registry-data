---
name: kit-apm-adopt
description: Use when adopting an APM capability profile in a new or existing repository.
license: MIT
---

# Adopt an APM profile

1. Inventory the consumer's actual toolchain, runtime, existing skills, hooks, and owners.
2. Select exactly one generated profile, the smallest that fits; installation
   cannot narrow a profile or add individual bundles.
3. Review current name collisions and preserve intentional local guidance.
4. Pin that profile to a reviewed release tag in the consumer's root `apm.yml`,
   with the empty executable approval boundary. Never overwrite consumer-owned files.
5. Check provenance and the explicit local policy before running APM.
6. Install and compile with the pinned CLI; suppress lifecycle scripts and
   approve executables only after operator review.
7. Compare effective discovery and behavior, not only emitted files.
8. Commit the manifest and APM lockfile only through a reviewed operator workflow.
9. Retain the prior lock, source revision, and rollback instructions.
10. Complete the [adoption gates](references/guide.md) and
    [adoption record](assets/adoption.md.template); do not confuse delivered
    templates with configured consumer knowledge, guards, or integrations.

Do not invoke global installation automatically. APM's local policy file is not
universally discovered; use the explicit audit gate.

Consumer context starting points:

- [Project facts](assets/PROJECT.md.template)
- [Agent index](assets/llms.txt.template)
- [Policy](assets/apm-policy.yml.template)
