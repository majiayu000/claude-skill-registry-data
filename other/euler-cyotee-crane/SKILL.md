---
name: euler
description: "Euler EVK vaults, borrowing, liquidation, risk, EVC authorization, oracle pricing and periphery integration."
---

# euler

Use this router for Euler EVC authorization and EVK/EVault deposits, borrowing, liquidation, risk configuration, oracle routing, or periphery. For Aave, Compound Comet, Morpho, or Resupply lending, use the matching family router; a generic ERC-4626 task without EVC/EVK does not select this family. Start with `euler-evc` for account/controller checks or `euler-evk-architecture` for module dispatch, then choose the operation-specific topic. Read only the relevant topic below; each linked file retains its own references and procedures.

Resolve a topic's relative references from that topic's directory. Repository rules and approved task scope take priority over general examples. Listing a protocol here does not add it to release scope; Crane classifies Euler EVC/EVK as vendored/experimental.

| Topic | Guidance |
| --- | --- |
| euler-evc | [euler-evc](../euler-evc/SKILL.md) |
| euler-evk-architecture | [euler-evk-architecture](../euler-evk-architecture/SKILL.md) |
| euler-evk-borrowing | [euler-evk-borrowing](../euler-evk-borrowing/SKILL.md) |
| euler-evk-liquidation | [euler-evk-liquidation](../euler-evk-liquidation/SKILL.md) |
| euler-evk-risk | [euler-evk-risk](../euler-evk-risk/SKILL.md) |
| euler-evk-vault | [euler-evk-vault](../euler-evk-vault/SKILL.md) |
| euler-oracle | [euler-oracle](../euler-oracle/SKILL.md) |
| euler-periphery | [euler-periphery](../euler-periphery/SKILL.md) |
