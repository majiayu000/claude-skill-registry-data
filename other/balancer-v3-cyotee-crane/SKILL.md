---
name: balancer-v3
description: "Balancer V3 Vault, Router, pool math, hooks, liquidity and Crane Diamond integration."
---

# Balancer V3 topic guide

[Port status](../../../docs/protocols/status.md): experimental, vendored. Distinguish the Balancer V3 source snapshot from Crane Diamond factory packages and the local reCLAMM port. Package version 0.1.0 is documentation metadata, not a deployment version. Preserve per-file licenses, including Gyro terms.

Use this router for Balancer V3 Vault/Router flows, BPT accounting, weighted, stable, Gyro, reCLAMM and CoW pools, hooks, liquidity, and Crane packages. For Uniswap V3/V4 or Slipstream positions and swaps, use their version-specific routers; for Permit2 work outside a Balancer route, use `permit2`.

Select the relevant topic below. Resolve links from the real file in this checkout. The linked source at the selected Crane revision controls its ABI; no separate upstream release is asserted. Missing source, incompatible ABI or unresolved authority blocks the affected action. Report the mismatch rather than using a different revision. Examples are reference only, not permission to transact or release. For framework tests use [Crane testing](../crane-testing/SKILL.md).

| Topic | Use for |
| --- | --- |
| [balancer-v3-architecture](../balancer-v3-architecture/SKILL.md) | Trace Router callbacks, Vault custody, pool math and Balancer Pool Token (BPT) accounting. |
| [balancer-v3-cow-pool](../balancer-v3-cow-pool/SKILL.md) | Distinguish CoW trusted-router checks, donations, and authenticated surplus swaps from generic Router calls. |
| [balancer-v3-gyro-pool](../balancer-v3-gyro-pool/SKILL.md) | Distinguish 2-CLP square-root bounds and E-CLP derived parameters and validate the selected factory ABI. |
| [balancer-v3-hooks](../balancer-v3-hooks/SKILL.md) | Check BaseHooks defaults, Vault callback authorization, dynamic fees and adjusted swap limits. |
| [balancer-v3-pools](../balancer-v3-pools/SKILL.md) | Validate Balancer V3 TokenConfig, sorted assets, hook flags and initial BPT issuance. |
| [balancer-v3-reclamm-pool](../balancer-v3-reclamm-pool/SKILL.md) | Read the Crane reCLAMM port for virtual balances, proportional liquidity, hook flags and range updates. |
| [balancer-v3-router](../balancer-v3-router/SKILL.md) | Identify prepaid, Permit2 and native WETH paths and distinguish quote calls from swap execution. |
| [balancer-v3-stable-pool](../balancer-v3-stable-pool/SKILL.md) | Check StableMath amplification units, token count, update constraints and invariant bounds. |
| [balancer-v3-vault](../balancer-v3-vault/SKILL.md) | Check unlock settlement, exact-in/out fee direction, hook timing and liquidity accounting. |
| [balancer-v3-weighted-pool](../balancer-v3-weighted-pool/SKILL.md) | Check normalized weights, swap rounding, invariant bounds, rate support and Crane package differences. |
| [crane-balancer](../crane-balancer/SKILL.md) | Crane package and fixture orientation; check the actual package interface and TestBase before using examples. |
| [balancer-v3-add-remove-liquidity](../balancer-v3-add-remove-liquidity/SKILL.md) | Check exact BPT and per-token bounds for Balancer proportional adds and removals. |
| [balancer-v3-addresses](../balancer-v3-addresses/SKILL.md) | Match a Balancer Router, Vault, Permit2 and pool to one network and deployment version. |
| [balancer-v3-router-swap](../balancer-v3-router-swap/SKILL.md) | Check Balancer exact-in and exact-out arguments, slippage, deadlines, funding and simulated balance changes. |
| [balancer-v3-vault-read](../balancer-v3-vault-read/SKILL.md) | Read Vault token order, stored and current balances, BPT supply and pool status before a quote. |
