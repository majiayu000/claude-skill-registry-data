---
name: uniswap-v3
description: "Uniswap V3 in Crane: concentrated liquidity, tick math, positions, factory and pool APIs, swaps, oracles and NFT management."
---

# Uniswap V3

**Scope.** These are references to the selected Crane port, not a release or deployment approval. [Port maturity](../../../docs/protocols/status.md) is experimental to vendored; services are partial. The old topic version 0.1.0 was documentation metadata. No exact supplier tag is established here. Preserve the linked sources’ individual notices (including BSL-1.1 and GPL-2.0-or-later).

**Required when applying a topic.** Resolve links from the real file in this checkout. Check the named implementation and matching fixture before relying on an example. If a required source is absent or incompatible, name the path and pause only that decision. Crane governs framework mechanics; consumer rules govern product authorization. An example does not override either. Report conflicting mandatory rules to their owners; do not infer an exception.

Use this family for Uniswap V3 factory/pool identity, concentrated ranges and ticks, pool or NFT positions, swaps, flash repayment, and observations. For Uniswap V4 PoolManager, hook permissions, or currency-delta settlement, use `uniswap-v4`; for Aerodrome Slipstream CLPools, use `slipstream`.

**Choose by task** (recommendations):

- [Choose the V3 layer](../uniswap-v3-architecture/SKILL.md)
- [Resolve a V3 pool](../uniswap-v3-factory/SKILL.md)
- [Read V3 observations](../uniswap-v3-oracle/SKILL.md)
- [Interpret V3 pool state](../uniswap-v3-pool/SKILL.md)
- [Manage a V3 position NFT](../uniswap-v3-position-manager/SKILL.md)
- [Account for V3 range positions](../uniswap-v3-positions/SKILL.md)
- [Trace V3 swaps](../uniswap-v3-swaps/SKILL.md)
- [Locate V3 tick boundaries](../uniswap-v3-ticks/SKILL.md)

**Example.** For a new 0.01% pool, check factory activation before choosing ticks. For transferable receipts, follow the NFT manager rather than treating a pool range as a token.

**Required result when integrating.** Trace the intended pair, tier and pool to their factory and verify actual balances on the selected core or periphery path.

**Local reference** · Uniswap V3 port, Crane `aa3d46b9bb30`. No upstream release equivalence assumed.

- [UniswapV3Factory](../../../contracts/protocols/dexes/uniswap/v3/UniswapV3Factory.sol)
- [NonfungiblePositionManager](../../../contracts/protocols/dexes/uniswap/v3/periphery/NonfungiblePositionManager.sol)
- [UniswapV3PeripheryRepo.t](../../../test/foundry/spec/protocols/dexes/uniswap/v3/periphery/UniswapV3PeripheryRepo.t.sol)
