---
name: aerodrome
description: "Aerodrome pools, swaps, gauges, emissions, voting escrow and rewards; includes Crane integration guidance."
---

# Aerodrome

Use this router for Aerodrome V1 stable/volatile pools, Router swaps and liquidity, LP gauges, emissions, rewards, Voter, veNFT locks, and Crane integration. For Slipstream CLPools, ticks, or the NFT position-manager boundary, use `slipstream`; for Uniswap V2/V3/V4, use `crane-uniswap`, `uniswap-v3`, or `uniswap-v4`. Read only the relevant topic. Resolve each topic's relative references from that topic's directory.

The [protocol status](../../../docs/protocols/status.md) is **experimental - vendored**. These packages do not establish deployment, release, or launch approval. The V1 topics distinguish the ported implementation from Crane services and test-only fork constants.

| Topic | Guidance |
| --- | --- |
| Architecture and protocol roles | [aerodrome-architecture](../aerodrome-architecture/SKILL.md) |
| Emissions and rebases | [aerodrome-emissions](../aerodrome-emissions/SKILL.md) |
| LP gauge staking | [aerodrome-gauge](../aerodrome-gauge/SKILL.md) |
| Stable and volatile pools | [aerodrome-pool](../aerodrome-pool/SKILL.md) |
| Voting and managed rewards | [aerodrome-rewards](../aerodrome-rewards/SKILL.md) |
| Router swaps, liquidity, and zaps | [aerodrome-router](../aerodrome-router/SKILL.md) |
| Voting and gauge administration | [aerodrome-voter](../aerodrome-voter/SKILL.md) |
| veNFT locks and managed positions | [aerodrome-voting-escrow](../aerodrome-voting-escrow/SKILL.md) |
| Crane services, awareness, and TestBases | [crane-aerodrome](../crane-aerodrome/SKILL.md) |
