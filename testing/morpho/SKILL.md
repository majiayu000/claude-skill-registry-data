---
name: morpho
description: "Morpho Blue markets, lending, liquidation, MetaMorpho/Vault V2 allocation, Bundler3 and Crane integration."
---

# Morpho

Use this router for Morpho Blue isolated-market operations, MetaMorpho V1.1 or Vault V2 allocation, Public Allocator, Bundler3, and Crane Morpho services. For Aave, Comet, Euler EVK, or Resupply lending, use the matching family router; a generic ERC-4626 vault alone does not select Morpho.

Choose by the contract being called. Open references beside the **real topic file**, not a discovery link. Code paths start at the Crane root.

- [Architecture and market identity](../morpho-architecture/SKILL.md): Blue, rate models, oracles and network constants.
- [Blue operations](../morpho-blue-operations/SKILL.md): positions, approvals, repayment and health.
- [Vaults and bundles](../morpho-vaults/SKILL.md): MetaMorpho queues, Public Allocator, Vault V2 adapters and Bundler3.
- [Crane integration](../crane-morpho/SKILL.md): services, TestBases and parity. For test procedures use [Crane testing](../crane-testing/SKILL.md) and [configured profiles](../../../foundry.toml); `morpho_port` is not a profile here.

Use the chosen component's `VENDOR.md` under `contracts/external/morpho/` for its pin and adaptations, not as a release or transaction approval. If the pinned source, reference or test fixture is absent, name it and stop that check; do not substitute another revision or a global skill.
