---
name: olympus
description: "Olympus V3 Kernel architecture, OHM minting, treasury, roles, external Cooler loans and Crane integration."
---

# Olympus V3

Select this family for Olympus V3 Kernel modules and policies, OHM minting, treasury or RolesAdmin operations, external Cooler loans, and Crane wrappers. It is not the route for the historical v2 research tree or MonoCooler; choose architecture, operations, or Crane integration according to the contract and task.

Use the [V3 port](../../../contracts/protocols/tokens/stable/olympus/v3/VENDOR.md) for scope and provenance (OlympusDAO/olympus-v3 `0af8d56d`, AGPL-3.0-only). The v2 research tree and archived skills are historical, even at the same upstream pin.

- [Architecture](../olympus-architecture/SKILL.md): Kernel actions, selectors and modules.
- [Operations](../olympus-operations/SKILL.md): policy gates, treasury and external Cooler; not MonoCooler.
- [Crane integration](../crane-olympus/SKILL.md): wrappers and TestBase. For test procedures follow [Crane testing](../crane-testing/SKILL.md) and [configured profiles](../../../foundry.toml), not historical `olympus_port` or `olympus_v3_port` examples.

Resolve nested references beside the real topic and code paths from the Crane root. If V3 sources, version bindings or fixture prerequisites are missing, identify the missing input and stop that route. A listed policy is not authorization to act.
