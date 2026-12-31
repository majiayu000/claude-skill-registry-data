---
name: permit2
description: "Permit2 allowance and signature transfers, nonces, witness schemas and wallet integration checks."
---

# Permit2 topic guide

Use this router for Crane BetterPermit2 allowance or signature transfers, packed or unordered nonces, witness typed data, signing domains, Cast reads, and SDK/wagmi adapters. For an ordinary protocol swap or vault flow, use that protocol's family router; these topics do not establish router witness support, an SDK version, or a deployment.

Crane’s BetterPermit2 combines AllowanceTransfer and SignatureTransfer. These topics describe the local Solidity port, not an installed client SDK or a universal deployment. Consumer-specific selectors and witness schemas belong to the consuming application.

Select the relevant topic below. Resolve links from the real file in this checkout. The linked source at the selected Crane revision controls its ABI; no separate upstream release is asserted. Missing source, incompatible ABI or unresolved authority blocks the affected action. Report the mismatch rather than using a different revision. Examples are reference only, not permission to transact or release. For framework tests use [Crane testing](../crane-testing/SKILL.md).

| Topic | Use for |
| --- | --- |
| [permit2-addresses](../permit2-addresses/SKILL.md) | Identify the Permit2 instance and signing domain for a local fixture or selected deployment. |
| [permit2-allowance-flow](../permit2-allowance-flow/SKILL.md) | Evaluate ERC-20 and Permit2 allowance sufficiency, expiry, token-specific resets and receipt checks. |
| [permit2-allowance-transfer](../permit2-allowance-transfer/SKILL.md) | Trace approve, signed PermitSingle, expiration and transferFrom in Crane AllowanceTransfer. |
| [permit2-nonce-management](../permit2-nonce-management/SKILL.md) | Distinguish packed Permit2 allowance nonces from unordered SignatureTransfer bitmap positions. |
| [permit2-router-witness](../permit2-router-witness/SKILL.md) | Verify Permit2 witness schema, spender, domain and action binding without assuming Balancer Router support. |
| [permit2-sdk](../permit2-sdk/SKILL.md) | Check a Permit2 SDK adapter against local contract types; no assumed client version or application selector. |
| [permit2-signature-transfer](../permit2-signature-transfer/SKILL.md) | Trace Permit2 signed transfers, token approval, amount caps, recipient and nonce checks. |
| [permit2-signature-transfer-contract](../permit2-signature-transfer-contract/SKILL.md) | Match ISignatureTransfer tuples, PermitHash witness suffixes and action-specific transfer details. |
| [permit2-types](../permit2-types/SKILL.md) | Compare typed-data spender and Solidity calldata fields, allowance widths, and signature deadlines. |
| [permit2-wagmi-integration](../permit2-wagmi-integration/SKILL.md) | Validate Permit2 wallet state, action-specific typed data and receipt handling for a wagmi consumer. |
| [permit2-allowance-cast](../permit2-allowance-cast/SKILL.md) | Decode both allowance reads and prepare a bounded Permit2 approval without assuming a deployment address. |
| [permit2-signature-notes](../permit2-signature-notes/SKILL.md) | Choose Permit2 approve, signed allowance or one-use transfer from the consuming contract path. |
