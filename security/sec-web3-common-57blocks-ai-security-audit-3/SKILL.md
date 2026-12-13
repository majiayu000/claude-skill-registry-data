---
name: sec-web3-common
description: >-
  Chain-agnostic smart contract security checklist: access control, upgrades/initialization, oracle and price manipulation, precision and rounding, accounting invariants, signature replay, MEV/slippage, DoS, external calls, centralization and keys, pausing, events, cross-chain messages, token compatibility. Load when writing or auditing contracts on any chain (EVM/Solana/Move/Soroban/TON) or reviewing DeFi designs; for EVM details see sec-web3-evm.
user-invocable: false
---

# sec-web3-common · Chain-agnostic contract security

## Scope
Chain-agnostic issues in the **design, coding, and audit** phases of any on-chain program that holds or moves assets (EVM, Solana, Move, Soroban, TON, etc.). Example code is written in Solidity; the concepts hold on every chain.

## Read first
- Severity definitions: [severity.md](../sec-core/severity.md) (contracts follow Immunefi v2.3: direct theft or permanent freezing of funds = P0).
- Load per chain as well: `sec-web3-evm` (Solidity/EVM), `sec-web3-solana`, `sec-web3-soroban`, etc. (where they exist).
- Load `refs/proto-*.md` per protocol type (see "Protocol types" at the end).

## Hard defaults when writing code (AI-generated code must follow these)
1. Every state-changing external function starts with permission/precondition checks, then logic; funds-handling functions default to `nonReentrant` + CEI.
2. Never use spot prices (spot / reserves / slot0) for any valuation; external prices must be checked for freshness, sign, and precision.
3. Every swap / exchange / share deposit-withdraw interface takes a **caller-supplied** `minOut` and `deadline`.
4. Do accounting with the amount actually received (balance delta) and internal variables; do not derive shares from `balanceOf(this)`.
5. Signatures must bind `nonce + chainId + contract address + all business parameters + expiry`.
6. Privileged operations go through multisig + timelock and emit events; deployment and initialization happen in the same transaction.

---

## Checklist

The 117 items live in `refs/items-*.md`, so a task reads only the part it needs. This index gives each item's ID, title and default level. Items are numbered in the order they were added, so related items can sit in different number ranges; use the file names below.

- Writing or changing code, or `sec-check`: read the files covering what the change touches.
- Full audit: sec-audit assigns item IDs to each perspective; read only those items.
- Looking up one item: open the file named here and read from its `### W3-NN` heading to the next `###` heading.

**[refs/items-access-upgrade.md](refs/items-access-upgrade.md)**
- W3-01 Sensitive function missing access control · default P0
- W3-02 Multiple write paths to the same state with inconsistent permissions · default P0
- W3-03 Roles can escalate themselves / role admin chain too broad · default P1
- W3-04 Critical address parameters not validated / single-step ownership transfer · default P2
- W3-05 Renouncing/revoking the last admin makes the protocol unrecoverable · default P2 (multisig/threshold variant P1)
- W3-117 Role and membership lifecycle: no revoke path, presence checked instead of value, counters moved by no-op updates · default P1 (P0 when a revoked or unremovable role can move funds)
- W3-06 Confused deputy: a contract holding approvals executes arbitrary external calls · default P0
- W3-07 Initializer callable by anyone or callable repeatedly · default P0
- W3-08 Deployment and initialization in two transactions (front-runnable) · default P1
- W3-09 Upgrade authority with no delay, controlled by a single EOA · default P1
- W3-10 Incompatible state after upgrade or new initialization logic not executed · default P1
- W3-46 Privileged party can move user funds directly or mint without limit · default P1
- W3-47 Critical parameter changes with no delay, no events, affecting in-flight funds · default P2
- W3-48 Poor management of deployment/operations private keys · default P0
- W3-49 Wrong pause scope: blocks withdrawal/repayment/top-up · default P1
- W3-50 No emergency pause, or pause power too concentrated · default P2
- W3-93 Migration and deprecation leave old versions live · default P1 (P0 when the old version can still mint, release or be drained)

**[refs/items-oracle-math.md](refs/items-oracle-math.md)**
- W3-11 Valuation from spot price / reserve ratio · default P1 (P0 when a zero-cost flash loan can drain it)
- W3-12 External feed not checked for freshness and validity · default P1
- W3-13 TWAP window too short or based on a low-liquidity pool · default P1
- W3-14 Wrong assumptions about price precision / unit of account · default P1
- W3-15 Derivative assets priced 1:1 or from reserves · default P1
- W3-101 Secondary asset counted as the primary asset at par · default P1
- W3-116 In-flight withdrawal or unstake requests valued as if still holding the yield token · default P2 (P1 when the value prices collateral, shares or NAV)
- W3-16 Single price source, no circuit breaker or fallback strategy · default P2
- W3-17 Division before multiplication loses precision · default P2
- W3-18 Rounding direction favors the user · default P1
- W3-19 Small amounts rounded to 0 (free ride or bypass) · default P2
- W3-20 Mixed token decimals / hard-coded 1e18 · default P1
- W3-21 Intermediate overflow / narrow type truncation · default P2

**[refs/items-accounting.md](refs/items-accounting.md)**
- W3-22 First-depositor share inflation (empty pool/empty vault) · default P1
- W3-23 Accounting derived from `balanceOf(this)` · default P1
- W3-115 Shares or price computed from state that already includes the caller's deposit · default P1
- W3-24 Coupled state not updated together (missing reward/debt checkpoint) · default P1
- W3-25 Double claims / receipts usable more than once · default P0
- W3-26 Self-transfer / from == to doubles the balance · default P0
- W3-95 Same record loaded twice and written back separately: the later write wins (in == out, filler == user, from == to) · default P1 (P0 when the lost write is a debit, so value is duplicated)
- W3-96 Overwrite instead of accumulate; balance, allowance or quota not reduced after use · default P1 (P0 when the counter limits what can be withdrawn or minted)
- W3-97 Protocol's own address accepted as the user or recipient argument · default P1
- W3-100 Forwarding the whole balance after an external call instead of the measured delta · default P2
- W3-111 Per-call limit bypassed by repeating the call inside one atomic batch · default P2 (P0 when the limit is the only bound on a withdrawal, mint or price impact)
- W3-112 A read, quote or refresh function changes state · default P1 (P2 when the change only moves a timestamp or cache that is recomputed anyway)
- W3-113 Value parked where no code path can withdraw it · default P2 (P0 when user deposits land there by default)
- W3-114 Assets delivered outside the intended entry point bypass the flow's guards · default P2 (P0 when the bypass lets anyone settle or withdraw without the checks)
- W3-27 Caller-controlled fee/reward/parameter with no upper bound · default P2
- W3-61 Cap/capacity checks miss amounts pending mint or settlement · default P2
- W3-102 Exposure caps measured on the wrong base or grouping · default P2
- W3-62 Charged quantity differs from delivered quantity · default P2
- W3-63 Price/shares/pool size computed from gross amount before fees, inconsistent with the net amount recorded · default P1
- W3-64 Config setter misses fields / validated parameters not persisted · default P2 (P1 when it affects fund allocation, migration, or settlement amounts)
- W3-65 Piecewise fee/price curves discontinuous at boundaries · default P2
- W3-66 Adding to a collection without duplicate checks / tautological assertions · default P3
- W3-67 Pro-rata allocation loop gives the whole remainder to the last item · default P2
- W3-68 Pool / market uniqueness not enforced · default P2
- W3-69 Inconsistent scaling / precision constants on the two sides of an invariant check · default P0
- W3-70 Exit at the pre-loss rate: request-time rate lock or withdrawal before loss realization · default P1
- W3-99 Refresh or report that cannot lower a value (loss-blind refresh) · default P1
- W3-71 Withdrawal queue integrity: totals not reduced and head-of-line blocking · default P1
- W3-108 Permissionless execution of a queued user action with a stale stored bound · default P1
- W3-72 Redemption at a projected (not realized) rate · default P1
- W3-83 Per-leg token/route fields not cross-validated (incl. empty swap path) · default P0
- W3-107 Two-leg operations: the end leg is not bound to what the start leg recorded · default P1
- W3-84 Record written without checking the key is free · default P1
- W3-106 Update-only "upsert" over a zero-initialised fixed-size array · default P2
- W3-109 Removing an entry from a list corrupts the entries that remain · default P1
- W3-110 Steps of one flow read the same quantity from different snapshots · default P2
- W3-85 Duplicate entries in caller-supplied arrays · default P0 (P2 when duplicates only waste gas)
- W3-86 Invariant or cap enforced on one entry path only · default P1
- W3-87 Locks and per-account limits bypassed by modification or receipt transfer · default P2 (P1 when it unlocks reward or governance weight)
- W3-89 Aggregator vault accepts deposits it cannot deploy · default P2
- W3-90 Rewards emitted by the underlying protocol never claimed or forwarded · default P2
- W3-92 Boundary errors: `<` vs `<=`, first and last iteration, skipped updates · default P2 (P1 when the boundary lets a check pass that should fail on funds or permissions)

**[refs/items-markets.md](refs/items-markets.md)**
- W3-73 Liquidation math edge cases: extreme drops, inconsistent discounts, repeat/partial/self-liquidation · default P1 (P0 when it lets a liquidator seize more than the debt warrants)
- W3-74 Health checks on incomplete debt or intermediate state; no LTV–liquidation buffer · default P1
- W3-75 Terminal/emergency state transitions skip settlement and cleanup · default P1
- W3-104 Terminal or paused states do not settle every accumulator · default P1
- W3-105 Parent object closed while children still reference it · default P2
- W3-76 Epoch/period advancement and distribution ordering · default P2
- W3-77 Governance thresholds and preconditions computed from live, manipulable state · default P1
- W3-78 Governance/timelock timing checks wrong · default P0 (P1 when execution still needs a privileged executor)
- W3-79 Vote delegation and checkpoint bookkeeping errors · default P1
- W3-94 Governance proposal mechanics: id collisions, cancel DoS, execution gas, quorum at execution · default P2 (P1 when a proposal can be blocked forever or executed without quorum)
- W3-80 Orders settled with oracle prices not strictly after the order · default P1
- W3-81 Funding/mark price from a single trade or own book · default P1
- W3-82 Self-matched orders farm incentives or bypass fees · default P2
- W3-91 Fixed-end auctions sniped in the final block · default P3 (P2 when the auction disposes of liquidation collateral)

**[refs/items-signatures-mev.md](refs/items-signatures-mev.md)**
- W3-28 Signature without nonce, replayable · default P0
- W3-29 Signature missing chainId / contract address domain separation · default P1
- W3-30 Signature not binding all critical parameters · default P0
- W3-31 Signature with no expiry, cannot be revoked · default P2
- W3-32 Signature/permit can be front-run, causing DoS · default P2
- W3-33 Swap without minimum output or hard-coded to 0 · default P1
- W3-34 Missing deadline · default P2
- W3-35 Slippage protection computed on-chain from the current price · default P1
- W3-36 Front-runnable first-come-first-served / bidding / public answers · default P2
- W3-37 Privileged/keeper operations can be sandwiched by themselves or others · default P1
- W3-98 Taker terms not pinned: the maker or admin changes terms before the taker lands · default P1

**[refs/items-dos-external.md](refs/items-dos-external.md)**
- W3-38 Unbounded loop over a user-growable collection · default P1
- W3-39 Push payments: one failing recipient blocks everyone · default P1
- W3-40 Dust/small-amount griefing blocks others' operations · default P2
- W3-103 Third-party dust resets a cooldown, lock or vesting clock · default P2
- W3-41 External dependency failure freezes critical paths · default P1
- W3-42 Strict equality assertions on balances/state · default P2
- W3-43 Trusting user-supplied token/pool/router/market addresses · default P0
- W3-44 External return values used without validation · default P1
- W3-45 Callback does not validate the caller / initiator · default P0
- W3-51 Critical state changes with no events or inaccurate events · default P2
- W3-56 Fee-on-transfer tokens accounted at the requested amount · default P1
- W3-57 Rebasing / balance-changing tokens cached · default P1
- W3-58 Tokens that return no bool / return false · default P1
- W3-59 Other token quirks: approve-to-zero first, zero-value transfer reverts, blacklists, pausable, upgradeable · default P2
- W3-60 Inconsistent branches for the native-coin placeholder address · default P1

**[refs/items-crosschain.md](refs/items-crosschain.md)**
- W3-52 Cross-chain message does not verify source chain and source sender · default P0
- W3-53 Cross-chain messages can be executed repeatedly / failed-message retries abused · default P0
- W3-54 Cross-chain amount/address encoding truncation and precision differences · default P1
- W3-55 Wrong source-chain finality assumption (reorg) · default P1
- W3-88 Bridge/OFT without rate limits, or with global limits that can be griefed · default P2 (P1 for high-value bridges with no pause)

---

## Audit perspectives
When auditing, go through each of the following five perspectives (the same line of code exposes different issues from different perspectives). Every finding must give `file:line` + exploit path + concrete numbers. Without a PoC, follow the severity.md evidence rule: a fully traced path keeps its level as `needs-verification`; a finding whose exploit path cannot be written drops to P2.

**1. Permissions perspective (who can do it)**
- Draw the permission graph: all roles, modifiers, inline checks, who grants whom (W3-01~06); for every grant, find the revoke path, check that access reads the member's value rather than key presence, and that no-op updates leave role counters unchanged (W3-117).
- List all write paths per **storage variable** and find the weakest guard (W3-02).
- List every path where "one signature can harm users" and its delay (W3-09, W3-46~48). Read each against the stated trust model from the threat model before rating it (severity.md funds rules).
- Migration and deprecation: is every old version disabled and every old approval revoked (W3-93)?
- Confused deputy: which approvals/assets does this contract hold? Who can make it call on their behalf (W3-06, W3-45)?
- Output an "entry point × sender/receiver/owner restriction" matrix: for each external entry point, what constraints apply to the caller, the recipient, and the asset owner; every empty cell is a candidate.

**2. Funds flow perspective (where money comes from and goes)**
- For every value-moving function trace from the entry point to the final transfer: requested amount vs received amount vs recorded amount vs event amount (W3-23, W3-56, W3-60).
- Round-trip tests: can deposit→withdraw, borrow→repay, mint→redeem, stake→unstake net a profit; check rounding in every function and in both conversion directions; are shares sized from a snapshot taken before the incoming assets are counted (W3-18, W3-22, W3-115)?
- Is every "used" flag written before the transfer (W3-25, W3-28, W3-53)?
- Edge cases: small amounts/zero/maximum/self-transfer/empty pool (W3-19, W3-21, W3-26, W3-40).
- Loops allocating pro rata across multiple pools/recipients: who gets the remainder, and can the last item absorb it (W3-67)?
- Exits and queues: which rate an exit uses and whether a pending loss is booked first; queue totals and head-of-line blocking; does any non-queue exit take liquidity reserved for queued withdrawals; can anyone execute a user's queued action against a stale stored bound (W3-70~72, W3-89, W3-90, W3-108)?
- Balances and units: after each external call, is only the measured delta forwarded; is every term of a total in one unit, with no secondary asset counted at par; are exposure caps on the right base and grouping (W3-100~102)?
- Multi-step and multi-item inputs: per-leg tokens, record overwrites, duplicates in arrays, caps enforced on every writer, boundary cases; is the end leg of a two-leg operation bound to the start leg's record; do fixed-size tables insert as well as update; does removal keep the remaining entries intact; do the steps of one flow read shared totals from the same snapshot (W3-83~87, W3-92, W3-106, W3-107, W3-109, W3-110)?
- Same record, two copies: when two arguments or roles can name the same record (in == out, filler == user, from == to), does each copy get written back so one overwrites the other; is every running total accumulated, not overwritten, and every quota reduced after use; can the protocol's own address be passed as the user or recipient (W3-95~97)?
- Batches, reads and side doors: can a per-call limit be beaten by repeating the call in one transaction (W3-111); does any read, quote or refresh function write state (W3-112); can value end up where nothing can withdraw it (W3-113); can the assets of a multi-step flow arrive by a direct transfer that skips the entry point's guards (W3-114)?
- For every fee-rate/share/exchange-rate input, list all write points and pair the inbound side with the outbound side to confirm the basis is consistent (gross/net, fee-rate snapshot, charged quantity vs delivered quantity) (W3-24, W3-62, W3-63).

**3. Oracle and price perspective (can the price lie)**
- Trace the price path: source → validation → normalization → valuation → health/shares (W3-11~16).
- Which pool the price/quote comes from: is the pool unique, does the pool selector accept caller-supplied pools (W3-68); is scaling consistent on both sides of the invariant check (W3-69)?
- Ask: can "borrow → manipulate → profit → repay" happen in one transaction? What does multi-block manipulation cost?
- Are paired functions symmetric: asymmetries such as spot on deposit and TWAP on withdrawal get arbitraged (pashov trust-gap seam 2).
- Do all internal swaps, and every mint/redeem whose ratio depends on mutable state, have an externally supplied minOut and deadline; can the maker or admin change terms between the taker's read and the fill (W3-33~37, W3-98)?
- Can a refresh or report of a rate, NAV or collateral value move down when a loss happens (W3-99)? Are assets in an external exit queue valued at what they will deliver, not the live yield-token rate (W3-116)?
- Orders and perps: is each order priced strictly after it was created, and is the mark price independent of the protocol's own trades (W3-80~82)?

**4. State and upgrade perspective (time dimension)**
- Lifecycle: deployment/initialization → empty state → steady state → market stress → upgrade/governance window → sunset migration.
- Initialization atomicity, implementation locking, upgrade authority and delay, storage compatibility (W3-07~10).
- Operations inserted or config modified in the middle of multi-step flows (request → wait → execute) (pashov execution-trace: mid-operation config mutation).
- Are users trapped during pause/resume; does withdrawal still work when external dependencies fail (W3-41, W3-49)?
- Lending and terminal states: liquidation math at extreme prices, health on full debt, settlement before every status change; is every accumulator accrued before kill/migrate/pause and still claimable after; can a parent be closed while children reference it (W3-73~75, W3-104, W3-105)?
- Clocks owned by users: can a third party reset someone's cooldown, lock or vesting clock with dust (W3-103)?
- Governance and epochs: snapshots, timing checks, delegation bookkeeping, proposal mechanics, epoch catch-up (W3-76~79, W3-94).

**5. Sibling-function diff table (horizontal comparison)**
- Build a diff table for each group of variant functions: single/batch, single-asset/cross-price, buy/sell, deposit/mint, withdraw/redeem, twap/x_twap, last_price/x_last_price, add/remove/has. Compare column by column: precondition checks, timestamp/index selection, charged quantity, rounding direction, events, cleanup actions; list every difference as a candidate and give a conclusion (intentional design / bug).
- For each design assumption (account uniqueness, fixed PDA, "role X will only ever be account Y", no duplicates in collections), mark whether "the code enforces it"; any unenforced one is a candidate (W3-66).
- Source: bench solana-2 H-2, sui-1 M-01, soroban-1 M-05.

**Self-check process**: first restate, Feynman-style, what each function does in "business language" → ask "why" three levels deep for each assumption → reason backwards about "how to make it not behave as intended" (adapted from pashov solidity-auditor senior-auditor-sop).

## Protocol types
First determine the protocol type from code signals (multiple allowed, rank primary/secondary by number of signals), then load the corresponding page:

| Type | Signals | Page |
|---|---|---|
| DEX / AMM | `swap`, `addLiquidity`, `getAmountOut`, `sqrtPriceX96`, tick, LP mint/burn | [refs/proto-dex-amm.md](refs/proto-dex-amm.md) |
| Lending | `borrow`, `repay`, `liquidate`, healthFactor, LTV, interest rate model | [refs/proto-lending.md](refs/proto-lending.md) |
| Vault / yield aggregator | ERC4626, `totalAssets`, strategy, `harvest` | [refs/proto-vault-yield.md](refs/proto-vault-yield.md) |
| Staking / liquid staking | `stake`/`unstake`, rewardPerToken, exchange rate, withdrawal queue, validators | [refs/proto-staking.md](refs/proto-staking.md) |
| Bridge | lock/unlock, burn/mint, relayer, Merkle proof, chainId | [refs/proto-bridge.md](refs/proto-bridge.md) |
| Stablecoin | collateralized minting, redemption, PSM, debtCeiling, peg | [refs/proto-stablecoin.md](refs/proto-stablecoin.md) |
| Governance | `propose`/`vote`/`queue`/`execute`, quorum, delegation, timelock | [refs/proto-governance.md](refs/proto-governance.md) |
| Airdrop / Launchpad | Merkle claim, vesting, IDO, bonding curve, allowlist | [refs/proto-airdrop-launchpad.md](refs/proto-airdrop-launchpad.md) |
| NFT | ERC721/1155, mint phases, royalties, marketplace listings, NFT lending | [refs/proto-nft.md](refs/proto-nft.md) |
| Multisig / wallet contracts | `threshold`, signers, order/proposal, approve, seqno, `execute` arbitrary messages | [refs/proto-multisig.md](refs/proto-multisig.md) |
| Restaking / LRT | EigenLayer/Symbiotic strategies, operators, AVS, EigenPod, beacon `deposit`, LRT rate | [refs/proto-restaking-lrt.md](refs/proto-restaking-lrt.md) |
| Perpetuals / derivatives | positions, leverage, margin, funding rate, mark price, open interest, ADL | [refs/proto-perps-derivatives.md](refs/proto-perps-derivatives.md) |
| Intents / orderbook / RFQ | signed orders, `fill`, solver, settlement, Dutch decay, nonce/epoch cancel | [refs/proto-intents-orderbook.md](refs/proto-intents-orderbook.md) |
| Auctions | `bid`, `settle`, reserve price, Dutch curve, liquidation auction, endTime | [refs/proto-auctions.md](refs/proto-auctions.md) |
| Options / structured products | strike, expiry, `exercise`, premium, rounds, settlement price | [refs/proto-options.md](refs/proto-options.md) |
| Prediction markets | outcomes, complete sets, `resolve`, dispute bond, LMSR | [refs/proto-prediction-markets.md](refs/proto-prediction-markets.md) |
| Smart accounts | `validateUserOp`, EntryPoint, paymaster, modules, Safe guard, EIP-7702 delegate | [refs/proto-aa-wallets.md](refs/proto-aa-wallets.md) |
| ZK verifiers / privacy pools | `verifyProof`, nullifier, commitment, Merkle root history, relayer fee | [refs/proto-zk-privacy.md](refs/proto-zk-privacy.md) |

## Further reading
- SWC Registry: https://swcregistry.io/
- Immunefi Vulnerability Severity Classification System v2.3: https://immunefi.com/immunefi-vulnerability-severity-classification-system-v2-3/
- OpenZeppelin Contracts docs (Access Control, Upgrades, ERC4626, EIP712): https://docs.openzeppelin.com/contracts/
- SlowMist Knowledge Base (link only): https://github.com/slowmist/Knowledge-Base
- softstack Smart Contract Security Audits (link only): https://github.com/softstack/Smart-Contract-Security-Audits
- Trail of Bits building-secure-contracts (CC-BY-SA, link only): https://github.com/crytic/building-secure-contracts ; trailofbits/skills: https://github.com/trailofbits/skills
- rekt.news incident database: https://rekt.news/
