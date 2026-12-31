---
name: slipstream
description: "Slipstream concentrated liquidity, ticks, positions, swaps, fees, oracles, gauges and rewards."
---

# Slipstream

Use this router for Aerodrome Slipstream CLPool architecture, ticks, pool-level liquidity, swaps, fees, observations, gauges, routers, or the NFT position-manager boundary. For Aerodrome V1 stable/volatile pools, veNFTs, or LP gauges, use `aerodrome`; for Uniswap V3 work, use `uniswap-v3`. Read only the relevant topic. Resolve each topic's relative references from that topic's directory.

The [protocol status](../../../docs/protocols/status.md) is **experimental - vendored**. Crane contains the CLPool/CLFactory subset and math/reward helpers; it does not contain the complete Slipstream periphery. Topics mark reference-only upstream surfaces instead of substituting Uniswap V3 contracts.

| Topic | Guidance |
| --- | --- |
| Architecture, ticks, and factory | [slipstream-architecture](../slipstream-architecture/SKILL.md) |
| Swap and unstaked fees | [slipstream-fees](../slipstream-fees/SKILL.md) |
| Pool-side gauge and reward integration | [slipstream-gauge](../slipstream-gauge/SKILL.md) |
| Observations and TWAP | [slipstream-oracle](../slipstream-oracle/SKILL.md) |
| Pool-level positions | [slipstream-pool](../slipstream-pool/SKILL.md) |
| NFT position-manager boundary | [slipstream-position-manager](../slipstream-position-manager/SKILL.md) |
| Swap routing and quoting | [slipstream-router](../slipstream-router/SKILL.md) |
| CLPool swap execution | [slipstream-swap](../slipstream-swap/SKILL.md) |
