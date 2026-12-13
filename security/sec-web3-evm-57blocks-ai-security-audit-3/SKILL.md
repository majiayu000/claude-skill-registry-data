---
name: sec-web3-evm
description: >-
  Solidity/Vyper/EVM contract security checklist: reentrancy (cross-function, read-only, token hooks, transient storage),
  proxies (UUPS/Transparent/Beacon/Diamond/clones, CPIMP), initialization and deployment, tx.origin and EIP-7702
  delegated EOAs, ERC-4337/7579 accounts and paymasters, Permit2 and approvals, ecrecover/EIP-712/ERC-1271/6492,
  inline assembly and calldata parsing, Vyper, arithmetic and casts, msg.value, gas griefing, Chainlink/TWAP/slot0,
  ERC4626/7540 vaults, Uniswap v4 hooks and flash accounting, concentrated-liquidity math, NFTs and ERC-1155/6909,
  LayerZero/CCIP/Arbitrum/OP messaging, with Foundry PoC templates. Load when writing or auditing .sol / .vy /
  Foundry / Hardhat projects.
globs: ["**/*.sol", "**/*.vy", "**/foundry.toml", "**/hardhat.config.*"]
user-invocable: false
---

# sec-web3-evm · Solidity / EVM specifics

## Scope
Coding and auditing of contracts written in Solidity (and Vyper) and deployed on Ethereum mainnet and EVM-compatible chains/L2s.

## Read first
- `sec-web3-common` (chain-agnostic issues W3-xx and protocol type pages; not repeated in this pack).
- Severity definitions: [severity.md](../sec-core/severity.md).

## Hard defaults when writing Solidity
1. Pin `pragma solidity 0.8.x`; use OpenZeppelin Contracts (v5 preferred) instead of hand-written ERC20/AccessControl/ReentrancyGuard/ECDSA.
2. Always use `SafeERC20` for token interactions (`safeTransfer`/`forceApprove`); send native coin with `call{value:}` and check the return value.
3. Funds functions: `nonReentrant` + CEI (checks, then state changes, then external calls).
4. Upgradeable contracts: `_disableInitializers()` in the implementation constructor; initialize in the same transaction as proxy construction; ERC-7201 namespaced storage.
5. Verify signatures with OZ `ECDSA` / `SignatureChecker` + `EIP712` + `Nonces`, never raw `ecrecover`.
6. Prices: full Chainlink validation (including the L2 sequencer) or a long-window TWAP; never read `slot0`/`getReserves` for valuation.

---

## Checklist

The 123 items live in `refs/items-*.md`, so a task reads only the part it needs. This index gives each item's ID, title and default level. Items are numbered in the order they were added, so related items can sit in different number ranges; use the file names below.

- Writing or changing code, or `sec-check`: read the files covering what the change touches.
- Full audit: sec-audit assigns item IDs to each perspective; read only those items.
- Looking up one item: open the file named here and read from its `### EVM-NN` heading to the next `###` heading.

**[refs/items-reentrancy-calls.md](refs/items-reentrancy-calls.md)**
- EVM-01 Classic reentrancy: external call before state update · default P0
- EVM-02 Cross-function reentrancy: lock applied only to some functions · default P0
- EVM-03 Read-only reentrancy: view function read by a third party in an intermediate state · default P1
- EVM-04 Token hook reentrancy (ERC777 / ERC721 / ERC1155) · default P0
- EVM-05 Relying on the 2300 gas of `transfer()`/`send()` against reentrancy · default P2
- EVM-16 Low-level call return value not checked · default P1
- EVM-17 Calls to codeless addresses "succeed" · default P1
- EVM-18 Non-standard ERC20 return values · default P1
- EVM-19 approve issues: non-zero to non-zero revert and allowance race · default P3 (P2 when it causes DoS of a core flow)
- EVM-20 permit: phantom permit, front-running DoS, non-standard permit · default P0 (phantom permit) / P2 (front-running; DAI-style non-standard permit)
- EVM-31 `msg.value` reused in loops / multicall · default P0
- EVM-32 Force-sent ETH breaks balance invariants · default P2
- EVM-33 payable parameter inconsistent with `msg.value` / ETH locked · default P1
- EVM-34 Return bomb and 63/64 gas griefing · default P2
- EVM-35 try/catch blind spots · default P2
- EVM-57 2300-gas stipend no longer prevents state changes · default P1
- EVM-58 Transient values survive across calls in the same transaction · default P1 (P2 when the only impact is a stuck lock)
- EVM-59 Transient slot collisions and delegatecall context · default P2

**[refs/items-proxy-deploy.md](refs/items-proxy-deploy.md)**
- EVM-06 delegatecall to a user-controllable address · default P0
- EVM-07 Unprotected initializer · default P0
- EVM-08 Storage layout collision between proxy and implementation · default P1
- EVM-09 UUPS `_authorizeUpgrade` empty or too permissive · default P0
- EVM-10 UUPS upgrade to an implementation without upgrade logic → permanently locked · default P2
- EVM-11 Selector clashes in Transparent/custom proxies and implementation constructor pitfalls · default P2
- EVM-12 Missing calls in the initializer chain or parent contract using `initializer` · default P2
- EVM-48 CREATE2 / selfdestruct metamorphic contracts · default P1
- EVM-49 Multi-chain deployment differences · default P2
- EVM-50 Compiler versions and known compiler bugs · default P3 (P0 when hitting a known high-severity compiler bug)
- EVM-51 Flash loan / swap callbacks do not validate the caller and initiator · default P0
- EVM-92 CREATE2 / counterfactual address squatting (salt not bound to deployer and init params) · default P1 (P0 for smart-account factories where users pre-fund the address)
- EVM-93 Deployment scripts: chain, nonce and partial-bootstrap errors; unverifiable builds · default P2 (P1 when a live system is left misconfigured or ownerless)
- EVM-94 Constructor and immutable argument misconfiguration · default P2 (P1 when an immutable points funds or authority to a wrong address)
- EVM-95 Existence inferred from balance or address instead of code/factory · default P2
- EVM-96 CPIMP: malicious middleman implementation inserted before initialization · default P0
- EVM-97 ERC-1167 clones: uninitialized clones, destructible implementation, immutable-args offsets · default P1 (P0 when an uninitialized clone holds or will receive funds)
- EVM-98 Diamond (ERC-2535) `diamondCut` initialization and facet lifecycle · default P1 (P0 when `diamondCut` or its `_init` target is reachable by non-owners)
- EVM-99 OZ v5 Transparent proxy admin ownership mistakes · default P2 (P1 when it makes a live proxy permanently non-upgradeable during an incident)
- EVM-123 Immutable and storage copies of one setting diverge (delegatecall libraries, clones, migrations) · default P2 (P1 when the divergence blocks migrating or withdrawing funds)

**[refs/items-identity-signatures.md](refs/items-identity-signatures.md)**
- EVM-13 Authorization with `tx.origin` · default P1
- EVM-14 ERC-2771 meta-transactions + Multicall address spoofing · default P0
- EVM-15 Override loses the parent function's access control · default P1
- EVM-21 `ecrecover` returning the zero address not checked · default P0
- EVM-22 Signature malleability: signature bytes used as the dedup key · default P1
- EVM-23 EIP-712 encoding errors · default P2 (P0 when signature fields can be substituted)
- EVM-24 `abi.encodePacked` with multiple dynamic types causing hash collisions · default P1
- EVM-25 Contract wallet signatures not supported (ERC-1271) · default P3
- EVM-117 Modifier order and inheritance linearization change what runs first · default P2 (P1 when an external call in an earlier modifier reenters before the lock, or a shadowed guard is skipped)

**[refs/items-accounts.md](refs/items-accounts.md)**
- EVM-60 Delegate contract initialization front-run / not bound to the authorizer · default P0
- EVM-61 Delegate execution entry points callable by anyone · default P0
- EVM-62 Storage collision on redelegation · default P1
- EVM-63 Authorization or delegate-level signatures replayable across chains · default P1
- EVM-64 Code-bearing EOAs break "EOA" assumptions (code checks, callbacks, ETH pushes) · default P2 (P1 when it enables reentrancy into an unguarded function)
- EVM-65 `validateUserOp` / `execute` not restricted to the EntryPoint (or owner) · default P0
- EVM-66 UserOp signature digest built manually, missing nonce/chainId/EntryPoint · default P0
- EVM-67 Validation phase violates ERC-7562 rules (simulation/execution divergence) · default P2
- EVM-68 Paymaster can be drained: underpriced prefund or payment deferred to `postOp` · default P1
- EVM-69 Modular accounts (ERC-7579/6900): untrusted modules decide validation or execution · default P0
- EVM-70 ERC-6492 verification executes arbitrary factory calls from the verifier · default P1
- EVM-71 ERC-1271 / dual-path signature checks replayable across accounts or delegates · default P1
- EVM-72 Permit2 signature transfers not bound to the protocol's intent · default P0 (P2 for nonce/deadline DoS variants)
- EVM-73 `transferFrom` with a caller-supplied `from` (ERC-20 allowance or Permit2 AllowanceTransfer) · default P0
- EVM-74 Standing approvals left on replaceable spenders · default P1
- EVM-118 Safe modules and guards: module paths skip the guard and the nonce · default P1 (P0 when an unprivileged party can enable a module or call one that executes arbitrary transactions)

**[refs/items-math-storage.md](refs/items-math-storage.md)**
- EVM-26 Randomness from block properties · default P1
- EVM-27 L2 / time-related assumptions · default P2
- EVM-28 Unsafe type casts · default P1
- EVM-29 Overflow in `unchecked` blocks · default P1
- EVM-30 Solidity < 0.8 without overflow checks · default P1
- EVM-36 Storage deletion and array operation pitfalls · default P2
- EVM-37 `private` variables treated as secrets · default P1
- EVM-38 `isContract`/`extcodesize`/`tx.origin == msg.sender` to detect EOAs · default P2
- EVM-39 storage / memory copy errors · default P1
- EVM-119 Chainlink VRF integration: re-request, confirmations, subscription and callback gas · default P1 (P2 when only liveness is affected)

**[refs/items-assembly-vyper.md](refs/items-assembly-vyper.md)**
- EVM-82 Unclean high bits and signedness errors in assembly · default P1
- EVM-83 Memory safety: free memory pointer, scratch space, partial writes · default P1
- EVM-84 Unchecked arithmetic and division by zero inside Yul · default P1
- EVM-85 Hand-rolled calldata parsing: hard-coded offsets, out-of-bounds reads, non-canonical encodings · default P1 (P0 when it bypasses an authorization or dedup check)
- EVM-86 Assembly call/create results and return data not handled · default P1
- EVM-87 `sstore` to a computed slot from user input · default P0
- EVM-88 Low-level call encoding mismatches (`encodeWithSignature`/`encodeWithSelector`) · default P2 (P1 when the mismatch silently hits a fallback that succeeds)
- EVM-89 Vyper `@nonreentrant` key and version semantics · default P1
- EVM-90 Vyper `raw_call`/`send` failure semantics and default return handling · default P1
- EVM-91 Vyper arithmetic and builtin semantics differ from Solidity · default P2

**[refs/items-oracles-vaults.md](refs/items-oracles-vaults.md)**
- EVM-40 Chainlink price not fully validated · default P1
- EVM-41 Chainlink min/max circuit-breaker prices not handled · default P1
- EVM-42 L2 Sequencer Uptime Feed not checked · default P1
- EVM-43 Chainlink call reverting causes global DoS · default P2
- EVM-44 Uniswap V3 `slot0` / V2 `getReserves` used as a price · default P1
- EVM-45 Uniswap V3 TWAP implementation pitfalls · default P2
- EVM-46 ERC4626 share inflation (first deposit/donation) · default P1
- EVM-47 ERC4626 spec deviations · default P2
- EVM-122 Shares or price computed after the caller's own deposit is already counted · default P1

**[refs/items-v4-amm.md](refs/items-v4-amm.md)**
- EVM-52 Hook entry points not restricted to PoolManager or not bound to the intended pools · default P0 (P2 when the hook holds no funds and keeps no per-pool state)
- EVM-53 Hook return deltas and dynamic fees: unbounded or wrongly signed values · default P1 (P0 when a return delta can be set from caller-controlled input)
- EVM-54 Flash accounting: unsettled deltas, sync/settle ordering, and `balanceOf` in hooks or lockers · default P1
- EVM-55 Hook can trap LP funds or brick the pool · default P1
- EVM-56 Hook identifies the user via `sender`/`msg.sender`/`tx.origin` · default P1
- EVM-110 JIT liquidity and fee-growth capture in concentrated-liquidity pools and hooks · default P2 (P1 for custom fee/reward accounting that credits pre-existing fees)
- EVM-111 Uniswap v3/v4 position NFT integrations: stale fees, collection and ownership · default P1
- EVM-112 Tick and range math in custom concentrated-liquidity code · default P1 (P0 when liquidity can be double counted)
- EVM-113 Uniswap V2-style fork: cumulative price and reserve update bugs · default P1
- EVM-114 Swap partial fills from price limits not handled · default P2 (P1 when leftover input is claimable by others)

**[refs/items-tokens-integrations.md](refs/items-tokens-integrations.md)**
- EVM-100 ERC721A / ERC721Consecutive lazy ownership assumptions · default P2 (P1 when it gates funds)
- EVM-101 Custom ERC1155 transfer/mint implementations · default P1
- EVM-102 ERC1155 id semantics: unique ids mintable twice, role ids publicly obtainable · default P1 (P0 when role ids gate privileged functions)
- EVM-103 Marketplace ERC721/ERC1155 type confusion · default P1
- EVM-104 NFT receipt trust: spoofed `onERC721Received` and depositor = caller instead of owner · default P0
- EVM-105 Custom token overrides skip base bookkeeping or events · default P1 (P2 for events-only)
- EVM-106 ERC-6909 multi-token semantics · default P2
- EVM-107 Vault owner/controller authorization: ERC-4626 withdraw/redeem and ERC-7540 requests · default P0
- EVM-108 Double-entrypoint (multi-address) tokens bypass token-address checks · default P1
- EVM-109 Merkle proofs: second-preimage leaves and multiproof misuse · default P1 (P0 when an internal node can be claimed as a leaf with value)
- EVM-115 Owner/admin- or user-supplied identifiers not checked to belong to the protocol · default P1 (P0 when callable by unprivileged users)
- EVM-116 External-protocol call paths whose preconditions depend on the position's state · default P2 (P1 when it blocks withdrawal or liquidation)
- EVM-120 Lending, Balancer and LST integration quirks · default P2 (P1 when it misprices collateral or shares)
- EVM-121 ETH vs WETH representation mismatch in integrations · default P1 (P2 when the only effect is a revert on one route that users can avoid)

**[refs/items-crosschain.md](refs/items-crosschain.md)**
- EVM-75 `lzCompose` (and other composed/second-hop receivers) not validating endpoint and origin OApp · default P0
- EVM-76 LayerZero OApp security config: delegate, DVNs, libraries, peers · default P1 (P0 when the config can be changed by a non-owner)
- EVM-77 Destination execution can fail permanently: gas options, ordered channels, failed-message recovery · default P1 (P2 when funds are recoverable by admin)
- EVM-78 Custom OFT/ONFT `_debit`/`_credit` overrides break authorization or supply · default P0
- EVM-79 Cross-chain reads and address equivalence assumptions · default P2 (P1 when rights or funds are granted on the read)
- EVM-80 Arbitrum retryables and replayable failed L1→L2/L2→L1 messages · default P1
- EVM-81 L1→L2 sender authentication: aliasing and `xDomainMessageSender` · default P0

---

## Audit perspectives

A full EVM audit runs the five perspectives of sec-web3-common with the EVM items below added, and two method lenses. Perspective 5 (sibling-function diff) of sec-web3-common runs inside lens 6, so the audit uses six sub-agents: 1, 2, 3, 4, lens 6, lens 7. When the project has no value-moving arithmetic of its own (a plain token, a simple multisig), merge lens 7 into perspective 2 and say so under "Limitations".

| Perspective | EVM items added | Method pages |
|---|---|---|
| 1. Permissions (sec-web3-common) | EVM-06, EVM-07, EVM-09, EVM-13, EVM-14, EVM-15, EVM-21, EVM-22, EVM-23, EVM-24, EVM-25, EVM-60, EVM-61, EVM-63, EVM-65, EVM-66, EVM-69, EVM-70, EVM-71, EVM-72, EVM-73, EVM-74, EVM-96, EVM-104, EVM-107, EVM-115, EVM-118 | [method-guard-consistency.md](refs/method-guard-consistency.md) §5 (ids and addresses passed in) |
| 2. Funds flow (sec-web3-common) | EVM-01, EVM-02, EVM-03, EVM-04, EVM-05, EVM-16, EVM-17, EVM-18, EVM-19, EVM-20, EVM-31, EVM-32, EVM-33, EVM-34, EVM-35, EVM-46, EVM-47, EVM-51, EVM-54, EVM-57, EVM-58, EVM-64, EVM-68, EVM-75, EVM-77, EVM-78, EVM-80, EVM-81, EVM-100, EVM-101, EVM-102, EVM-103, EVM-105, EVM-106, EVM-108, EVM-109, EVM-114, EVM-116, EVM-120, EVM-121, EVM-122 | — |
| 3. Oracle and price (sec-web3-common) | EVM-26, EVM-40, EVM-41, EVM-42, EVM-43, EVM-44, EVM-45, EVM-53, EVM-110, EVM-111, EVM-113, EVM-119 | — |
| 4. State and upgrade (sec-web3-common) | EVM-08, EVM-10, EVM-11, EVM-12, EVM-27, EVM-36, EVM-37, EVM-38, EVM-39, EVM-48, EVM-49, EVM-50, EVM-59, EVM-62, EVM-67, EVM-76, EVM-79, EVM-89, EVM-90, EVM-92, EVM-93, EVM-94, EVM-95, EVM-97, EVM-98, EVM-99, EVM-123 | — |
| 6. Guard consistency and asymmetry (lens; includes sec-web3-common perspective 5) | EVM-52, EVM-55, EVM-56, EVM-117, plus W3-02, W3-24, W3-66, W3-86 | [method-guard-consistency.md](refs/method-guard-consistency.md), [method-asymmetry.md](refs/method-asymmetry.md) |
| 7. Precision, boundaries and low-level code (lens) | EVM-28, EVM-29, EVM-30, EVM-82, EVM-83, EVM-84, EVM-85, EVM-86, EVM-87, EVM-88, EVM-91, EVM-112, plus W3-17~21, W3-69, W3-92 | [method-precision-boundary.md](refs/method-precision-boundary.md) |

The W3 items named for a lens are reviewed by that lens only: leave them out of the sec-web3-common perspective lists for this audit, so no item is assigned twice.

Lens 6 output: the guard matrix (state variable × writer × guard, with lifted rules and gaps) and the sibling-function diff table. Lens 7 output: the rounding table, unit list and boundary counterexamples. Both outputs go into the funds/accounting write table appendix. Seams between lenses (precision × invariant, access × economics, cross-contract × periphery) are given to the Step 3b wildcard hunt.

After the perspectives return and before Step 4, run [method-invariant-fuzz.md](refs/method-invariant-fuzz.md) on the value-moving contracts (at most 30 minutes) and use [method-halmos.md](refs/method-halmos.md) only to settle specific P0/P1 arithmetic claims. In live mode, contracts are verified on a local fork per [method-fork.md](refs/method-fork.md).

### Noise reduction: do not report these as findings (unless there is a concrete exploit path)
- Checked arithmetic in Solidity ≥ 0.8 outside `unchecked` and assembly; explicit narrowing casts after a bounds check.
- `MINIMUM_LIQUIDITY` burns and dead shares; consistent protocol-favouring rounding.
- `SafeERC20` / `forceApprove` call sites; `nonReentrant` functions, except for cross-contract and read-only reentrancy.
- Two-step ownership transfer; renounce paths that are documented.
- Gas, NatSpec, naming, missing events with no monitoring impact, floating pragma in a library.
Fee-on-transfer, rebasing, blocklisting and low/high-decimal tokens are realistic unless the scope excludes them in writing. Owner-only actions are not noise: return each one as a candidate, one per power; Step 4 rates it under the centralization rule in severity.md (often P3, in the centralization appendix).

## PoC guide
P0/P1 findings must include a runnable Foundry PoC that passes (`forge test` output recorded in `poc`); a P0/P1 is `confirmed` only with a passing PoC or fork test. Without one, follow the severity.md evidence rule: a fully traced exploit path keeps its level as `needs-verification`, and only a finding whose exploit path cannot be written drops to P2. For full templates see [refs/poc-foundry.md](refs/poc-foundry.md).

Minimal skeleton:
```solidity
// test/poc/PoC_EVM07_Init.t.sol
import {Test, console2} from "forge-std/Test.sol";
contract PoC_EVM07 is Test {
    IERC20 token; // asset under test
    function setUp() public { /* deploy the contract under test, or vm.createSelectFork(vm.envString("ETH_RPC_URL"), BLOCK) */ }
    function test_exploit() public {
        address attacker = makeAddr("attacker");
        uint256 before = token.balanceOf(attacker);
        vm.startPrank(attacker);
        // 1. attack steps (one-to-one with the report's "exploit path")
        vm.stopPrank();
        assertGt(token.balanceOf(attacker), before, "attacker profit");   // 2. assert the impact
        console2.log("profit", token.balanceOf(attacker) - before);        // 3. concrete numbers
    }
}
```
Run: `forge test --match-path test/poc/PoC_EVM07_Init.t.sol -vvvv`. Put PoCs under `test/poc/` without modifying the source under test; after the fix the exploit test fails, and a `test_fixed_*` test (the same steps with `vm.expectRevert` or an unprofitable-outcome assertion) passes; keep `test_fixed_*` as the regression test.

## Self-check process
1. `forge build` → `slither . --json slither.json` (optionally `aderyn .`) → confirm each result manually; static results cannot be used directly as findings.
2. Walk through the Audit perspectives in `sec-web3-common`, then cross-check against the item files above that match what the code uses (hooks, accounts, assembly, cross-chain, tokens).
3. For every external call site, ask the four boundary questions: no code, non-standard token, zero/maximum values, return value handling (pashov boundary-agent).
4. Upgradeable projects: compare old and new `forge inspect <C> storageLayout` + OZ upgrades validation.
5. Write PoCs for P0/P1; add invariant tests for value-moving contracts ([method-invariant-fuzz.md](refs/method-invariant-fuzz.md)) and run the guard matrix ([method-guard-consistency.md](refs/method-guard-consistency.md)) on the changed contracts.

## Further reading
- SWC Registry: https://swcregistry.io/
- OpenZeppelin Contracts / Upgrades docs: https://docs.openzeppelin.com/
- Chainlink Data Feeds & L2 Sequencer Uptime: https://docs.chain.link/data-feeds
- Solidity Known Bugs: https://docs.soliditylang.org/en/latest/bugs.html
- Trail of Bits building-secure-contracts / not-so-smart-contracts (CC-BY-SA, link only): https://github.com/crytic/building-secure-contracts ; https://github.com/trailofbits/skills
- SlowMist Knowledge Base (link only): https://github.com/slowmist/Knowledge-Base
- softstack Smart Contract Security Audits (link only): https://github.com/softstack/Smart-Contract-Security-Audits
- Slither: https://github.com/crytic/slither ; Aderyn: https://github.com/Cyfrin/aderyn
