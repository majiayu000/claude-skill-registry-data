---
name: reliquary
description: "Reliquary NFT staking architecture, reward maturity, position operations and deployment configuration."
---

# reliquary

Use this router for Reliquary Relic NFT positions, maturity-based rewards, rolling rewarders, deployment, pool setup, deposits, or withdrawals. Do not use it for Aerodrome/Slipstream gauges or unrelated NFT staking; choose `reliquary-architecture` for position and reward mechanics and `reliquary-deployment` for configuration and operations. Read only the relevant topic; each linked file retains its own references and procedures.

Resolve a topic's relative references from that topic's directory. Repository rules and approved task scope take priority over general examples. Reliquary is experimental in Crane; this router does not establish production readiness or an upstream version pin. No IndexedEx checkout is required.

| Topic | Guidance |
| --- | --- |
| reliquary-architecture | [reliquary-architecture](../reliquary-architecture/SKILL.md) |
| reliquary-deployment | [reliquary-deployment](../reliquary-deployment/SKILL.md) |

Local implementation and maturity evidence: [Reliquary.sol](../../../contracts/protocols/staking/reliquary/v1/Reliquary.sol) and [docs/protocols/status.md](../../../docs/protocols/status.md).
