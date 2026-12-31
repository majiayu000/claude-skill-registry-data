---
name: uniswap-v4
description: "Uniswap V4 in Crane: PoolManager, hooks, flash accounting, pool identity, liquidity, swaps and fees. Not product registry policy."
---

# Uniswap V4

**Scope.** These are references to the selected Crane port, not a release or deployment approval. [Port maturity](../../../docs/protocols/status.md) is experimental to vendored; services are partial. The old topic version 0.1.0 was documentation metadata. No exact supplier tag is established here. Preserve the linked sources’ individual notices (including BSL-1.1 and MIT).

**Required when applying a topic.** Resolve links from the real file in this checkout. Check the named implementation and matching fixture before relying on an example. If a required source is absent or incompatible, name the path and pause only that decision. Crane governs framework mechanics; consumer rules govern product authorization. An example does not override either. Report conflicting mandatory rules to their owners; do not infer an exception.

Use this family for Uniswap V4 PoolManager unlocks, PoolKey/PoolId identity, hook permissions and callbacks, liquidity, swaps, fees, and flash-accounting settlement. For Uniswap V3 factory/pool or NFT-periphery work, use `uniswap-v3`; for Aerodrome Slipstream, use `slipstream`. Product hook registry policy remains with the consumer, not this router.

**Choose by task** (recommendations):

- [Choose the V4 accounting layer](../uniswap-v4-architecture/SKILL.md)
- [Compose V4 swap fees](../uniswap-v4-fees/SKILL.md)
- [Settle V4 currency deltas](../uniswap-v4-flash-accounting/SKILL.md)
- [Match V4 hook permissions](../uniswap-v4-hooks/SKILL.md)
- [Change V4 liquidity](../uniswap-v4-liquidity/SKILL.md)
- [Enter the V4 manager](../uniswap-v4-pool-manager/SKILL.md)
- [Identify and read V4 pools](../uniswap-v4-pools/SKILL.md)
- [Reconcile a V4 swap](../uniswap-v4-swaps/SKILL.md)

**Example.** For a swap through a hook, follow swaps, hooks and flash accounting. For a position receipt, start with liquidity, not currency settlement.

**Required result when integrating.** Trace the exact manager, key and caller through the relevant hooks and verify final account deltas for guarded operations.

**Local reference** · Uniswap V4 port, Crane `aa3d46b9bb30`. No upstream release equivalence assumed.

- [PoolManager](../../../contracts/protocols/dexes/uniswap/v4/PoolManager.sol)
- [Hooks](../../../contracts/protocols/dexes/uniswap/v4/libraries/Hooks.sol)
- [PositionManager](../../../contracts/protocols/dexes/uniswap/v4/PositionManager.sol)
- [WETHHook.t](../../../test/foundry/spec/protocols/dexes/uniswap/v4/hooks/public/WETHHook.t.sol)
