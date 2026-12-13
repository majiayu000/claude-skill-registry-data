---
name: sec-web3-solana
description: >-
  Security checklist for Solana programs (Anchor / native solana-program / pinocchio). Triggers when the repo has Anchor.toml, or Cargo.toml depends on anchor-lang / solana-program / pinocchio, or when writing/auditing programs/**/*.rs: signer/owner/discriminator checks, PDA, CPI, account closing and re-initialization, sysvars and instruction introspection, arithmetic, SPL Token / Token-2022 extensions, Token-2022 policy, zero-copy and unsafe casts, durable-nonce governance, events consumed off-chain, sponsored fee payers, compressed state, native stake, oracles, upgrade authority, plus protocol pages (launchpad, LST/stake pool, Token-2022 integration, multisig/executor, compression).
globs: ["**/Anchor.toml", "**/programs/**/*.rs"]
user-invocable: false
---

# sec-web3-solana · Solana program security

## Scope

Writing and auditing on-chain programs that run on the SVM (Rust -> sBPF): Anchor (0.29~1.x, 2.0 is rc), native `solana-program`, `pinocchio`. How to detect: an `Anchor.toml` exists; or `Cargo.toml` contains `anchor-lang`, `solana-program`, `pinocchio`; or the source contains `#[program]`, `entrypoint!`, `process_instruction`.

## Read first

- **Read `sec-web3-common` first** ([../sec-web3-common/SKILL.md](../sec-web3-common/SKILL.md): access control, oracles, precision, accounting, signature replay, MEV, DoS, token compatibility). This pack covers only Solana-specific parts; general items are referenced as W3-xx.
- Severity follows [severity.md](../sec-core/severity.md); P0/P1 must give `file:line` + exploit path + impact.
- Anchor constraints quick reference (what each constraint checks and what it does **not**): [refs/anchor-constraints.md](refs/anchor-constraints.md)
- PoC templates (LiteSVM / anchor test / solana-program-test / Mollusk): [refs/poc-guide.md](refs/poc-guide.md)
- Note the framework and versions before reading items (`Cargo.lock`: `anchor-lang`, `solana-program` or the split `solana-*` crates, `pinocchio`, `spl-token-2022`): Anchor's dup, discriminator and close checks changed in 0.26, 0.30, 1.0 and 1.2, and items say which version they apply to.
- Mainnet facts that items rely on (as of 2026-11): transaction v1 (4096 bytes, 64 accounts, no lookup tables) is live beside legacy and v0 (1232 bytes); slots are about 200 ms since SIMD-0525; CPI nesting is still 4 levels (SIMD-0268 is not active).

## Attacker model and platform guarantees

**Solana's fundamental difference**: programs are stateless, and **all state is passed in by the caller as a list of accounts**. Every account the program sees (including the one that "looks like a system account / oracle / token program") may have been constructed by the attacker. Missing account validation is the number-one source of Solana vulnerabilities.

**Assume the attacker controls**: every byte of instruction data; which account sits in each position of the account list (any address, any owner, any data - the attacker can deploy their own program to create accounts with arbitrary contents); inserting arbitrary instructions before and after yours in the same transaction (including flash loans and calls into your own program); ordering transactions via Jito bundles; pre-funding any address with lamports.

**Already excluded by the platform — do not report**:

| Do not report | Reason | But still check |
|---|---|---|
| Indirect reentrancy A->B->A | Rejected by the runtime (`ReentrancyNotAllowed`); a program may only CPI itself directly | Self-CPI; stale in-memory account data after a CPI (SOL-25) |
| This program tampering with accounts owned by **another program** | Only the owner program can change data or debit lamports; the runtime verifies at the end of the instruction | Reading data from forged accounts (SOL-02) |
| Forged signatures / spoofed `is_signer` | `is_signer` is set by the runtime from the transaction signatures | The program **does not check** `is_signer` (SOL-01); CPI signer privilege propagation (SOL-24) |
| Unchecked native writable leading to unauthorized writes | The runtime rejects writes to non-writable accounts (transaction fails) | Functional issue only, at most P3 |
| Minting SOL from nothing, partial state writes | Total lamports are conserved within a transaction; any failing instruction rolls back the whole transaction | Swallowing CPI errors with `let _ =` (SOL-27) |
| An external private key signing for a PDA | PDAs are off-curve; only the deriving program can `invoke_signed` | The program itself signing on someone's behalf (SOL-13, SOL-24) |
| Replay of a whole transaction | recent blockhash / durable nonce guarantee single use | Program-defined off-chain signatures (SOL-30) |
| Anchor >=1.0: `Account<T>` passed twice as `mut` | Rejected by default; requires explicit `dup` | `UncheckedAccount`, `AccountLoader`, `remaining_accounts`, Anchor <1.0 (SOL-09) |
| owner / discriminator / signer / address of `Account<T>` / `Signer` / `Program<T>` | Checked by Anchor during deserialization | **Relationships between** accounts (SOL-03) and `UncheckedAccount` (SOL-05) |

### Noise reduction: do not report these as findings (unless there is a concrete exploit path)
- Reentrancy through a transfer hook, oracle or other callee back into this program: the runtime rejects it. What remains is self-CPI, stale data after a CPI (SOL-25) and callbacks that credit value elsewhere (SOL-75).
- "Address lookup table manipulation": a lookup table cannot add an account the transaction author could not list inline (SOL-46).
- A one-byte or hand-chosen discriminator in a native or Pinocchio program, when every account type has a distinct value and it is checked (SOL-04).
- Bare `+ - *` when `overflow-checks = true` is set for the release profile (SOL-31 covers the profile itself).
- A transaction-level replay or durable-nonce concern for an ordinary user instruction; durable nonces matter for privileged approvals (SOL-65).

### Reasons that do not dismiss a candidate
- "`Account<T>` checks the account": it proves owner and type, not which instance (SOL-03, SOL-49).
- "Anchor 1.x rejects duplicate accounts": not for `AccountLoader`, `UncheckedAccount` or `remaining_accounts`, and not before 1.0 (SOL-09).
- "The CPI would fail anyway": an unchecked account still reaches code before the CPI, and the callee may accept it (SOL-60).
- "The multisig signed it": a signature proves who approved, not when; check freshness (SOL-65).
- "Owner checked when it was stored": owners and types can change later (SOL-51, SOL-58).
- "The runtime forbids reentrancy": see SOL-75.

## Defaults when writing code (AI-generated Solana code must follow these)

1. Prefer Anchor's strong types: `Signer`, `Account<T>`, `InterfaceAccount<T>`, `Program<T>`, `Sysvar<T>`; `UncheckedAccount` must carry an `address` / `owner` / `seeds` constraint, and `/// CHECK:` must state which checks are **actually** performed.
2. Ask three questions of every account: who owns it (owner), what type it is (discriminator), and how it relates to other accounts/signers (`has_one` / seeds).
3. PDAs always use `seeds + bump` (canonical bump, stored in the account); include the user dimension (user / pool key) in the seeds, and prefer fixed-length seeds.
4. Fix the CPI target program ID; never hand a user signer or PDA signature to a variable program; `reload()` after a CPI.
5. Set `overflow-checks = true` in `[profile.release]` of the workspace root `Cargo.toml`, use `checked_*` for amount math, and `try_from` for type conversions.
6. For tokens use `transfer_checked` + `token::mint` / `token::authority` / `token::token_program` constraints; when accepting Token-2022, explicitly allowlist extensions.
7. Initialize with `init` (not `init_if_needed`), bind global config initialization to the upgrade authority; close with `close = <validated receiver>`.

## Checklist

The 77 items live in `refs/items-*.md`, so a task reads only the part it needs. This index gives each item's ID, title and default level. Items are numbered in the order they were added, so related items can sit in different number ranges; use the file names below.

- Writing or changing code, or `sec-check`: read the files covering what the change touches.
- Full audit: sec-audit assigns item IDs to each perspective (see "Audit perspectives"); read only those items.
- Looking up one item: open the file named here and read from its `### SOL-NN` heading to the next `###` heading.

**[refs/items-accounts.md](refs/items-accounts.md)**
- SOL-01 Missing signer check · default P0
- SOL-02 Missing owner check (reading forged account data) · default P0
- SOL-03 Account relationships not validated (account data matching) · default P0
- SOL-04 Type cosplay / missing or colliding discriminator · default P0
- SOL-05 Unconstrained `UncheckedAccount` / `AccountInfo` · default P0
- SOL-06 Native / pinocchio program missing manual checks · default P0
- SOL-07 Forged sysvar account · default P0
- SOL-08 Unvalidated `remaining_accounts` · default P0
- SOL-09 Duplicate mutable accounts · default P1
- SOL-10 Anchor constraint pitfalls · default P1
- SOL-49 Role account's own invariants not constrained · default P1
- SOL-58 Transient owner spoofing: an address trusted as type X after a single owner check · default P1
- SOL-59 `unsafe` casts, alignment and packed structs; zero-copy casts before length/discriminator checks · default P1
- SOL-60 Pinocchio lazy entrypoint / hand-rolled parsing: paths that never validate an account · default P1 (P0 when a signer/owner check is skipped on a value path)
- SOL-61 Zero-copy lifecycle: `load_init` vs `load_mut`, layout drift, `RefMut` held across a CPI · default P2

**[refs/items-pda.md](refs/items-pda.md)**
- SOL-11 Non-canonical PDA bump · default P1
- SOL-12 Passed-in PDA not validated against seeds / seeds from an unvalidated account · default P0
- SOL-13 PDA sharing (one signer PDA controls everyone's funds) · default P0
- SOL-14 Variable-length seed concatenation collision · default P2 (P1 when user-controlled strings)
- SOL-15 Address pre-creation DoS (PDA / ATA / third-party program account created first or pre-funded with lamports) · default P2 (P1 when it blocks liquidation/withdrawal/migration graduation)
- SOL-50 PDA signer seeds missing bump / inconsistent with derivation seeds · default P1

**[refs/items-lifecycle.md](refs/items-lifecycle.md)**
- SOL-16 Re-initialization (missing is_initialized / `init_if_needed`) · default P0
- SOL-17 Global config initialization can be front-run · default P0 (W3-07/W3-08)
- SOL-18 Incomplete account closing (revival, still readable in the same transaction) · default P1
- SOL-19 Receiver or authority for closing / reclaiming lamports not validated · default P0
- SOL-20 Rent and direct lamports manipulation · default P2
- SOL-21 Account space and realloc · default P2 (P1 when a vault is shrunk with a refund)
- SOL-22 Incompatible account layout upgrade · default P1
- SOL-65 Privileged actions without freshness: durable-nonce pre-signed approvals, zero timelock · default P1 (W3-09/W3-47)
- SOL-66 Debug, test or feature-gated instructions in the deployed build; admin fees without a hard cap · default P1
- SOL-67 Upgrade migration lifecycle: version marker, idempotent and resumable migration, half-migrated state blocks exits · default P1 (W3-10/W3-93)
- SOL-77 Close and re-create: child accounts outlive the parent incarnation · default P1 (P0 when a stale child moves value or executes against the new incarnation's positions)

**[refs/items-cpi.md](refs/items-cpi.md)**
- SOL-23 Arbitrary CPI (target program ID not validated) · default P0
- SOL-24 CPI signer privileges passed to an untrusted program · default P0
- SOL-25 No `reload()` after CPI (stale data) · default P1
- SOL-26 No re-check of owner / lamports / key balances after CPI · default P1
- SOL-27 Swallowed CPI / function errors, return data source not validated · default P1

**[refs/items-introspection.md](refs/items-introspection.md)**
- SOL-28 Instructions sysvar introspection pitfalls · default P0
- SOL-29 Incomplete introspection of Ed25519 / Secp256k1 precompile verification · default P0
- SOL-30 Off-chain signatures without domain separation and replay protection · default P0 (W3-28/29/30)

**[refs/items-math-time.md](refs/items-math-time.md)**
- SOL-31 Release build without overflow checks / raw arithmetic · default P1 (P0 when it directly affects balances)
- SOL-32 Type truncation, rounding direction, division by zero, saturating masking errors · default P1
- SOL-68 Slot vs seconds: durations, rates and staleness in slots (slot time is no longer ~400 ms) · default P1 (P2 when display-only)
- SOL-69 Floating point in value math · default P2

**[refs/items-tokens.md](refs/items-tokens.md)**
- SOL-33 Token account mint / authority / token program not validated · default P0
- SOL-34 Escrowed token account retains delegate / close authority, or owner can be changed · default P1
- SOL-35 Mixing Token and Token-2022 · default P1
- SOL-36 Token-2022 transfer fee accounted at the requested amount · default P1 (W3-56)
- SOL-37 Token-2022 Transfer Hook · default P1
- SOL-38 Dangerous Token-2022 extensions not rejected (permanent delegate, close authority, freezing, confidential transfer, etc.) · default P1
- SOL-39 Mismanaged mint / freeze authority · default P1 (W3-46)
- SOL-40 SOL / wSOL handling errors · default P2
- SOL-51 Mint closed and recreated at the same address; extensions checked once and cached · default P1
- SOL-52 Token-2022 account close blocked (withheld fees, confidential balances, CPI Guard destination) or by a donated dust balance · default P2 (P1 when it blocks withdraw/settle/migration)
- SOL-53 Required-memo (MemoTransfer) destinations make push payouts revert · default P2
- SOL-54 Metadata / group pointer trusted without a two-way check · default P2 (P1 when name/symbol/URI/group gates listing, pricing or authorization)
- SOL-55 Token-account size or rent hard-coded (165 bytes / fixed lamports) despite extensions · default P2
- SOL-56 Permissioned mints and gate programs (Token ACL / default-frozen + thaw gates) · default P2 (P1 for protocols holding such tokens)
- SOL-57 Confidential-transfer dependency: pending-credit counter fill, proof program disabled · default P2

**[refs/items-oracle-econ.md](refs/items-oracle-econ.md)**
- SOL-41 Incomplete Pyth price validation · default P1 (P0 when any price account is accepted)
- SOL-42 Other oracles / custom price sources not validated · default P1 (W3-11/12/16)
- SOL-43 Missing slippage and deadline (Jito bundle sandwiching) · default P1 (W3-33/34)
- SOL-44 Randomness from predictable on-chain data · default P1
- SOL-74 Signed price payloads (pull/low-latency oracles, custom signer feeds): signer set, Ed25519 offsets, timestamp binding · default P1 (P0 when any signer is accepted)
- SOL-75 Callback or hook payment checked by balance delta that the callback can also credit elsewhere · default P1

**[refs/items-runtime-ops.md](refs/items-runtime-ops.md)**
- SOL-45 Compute budget / account count / transaction size DoS · default P1 (when it blocks withdrawal or liquidation)
- SOL-46 Address lookup table (ALT) / versioned transaction assumptions · default P2
- SOL-47 Upgrade authority and deployment · default P1 (W3-09)
- SOL-48 Dependencies, build configuration, and observability · default P2
- SOL-62 SBF stack-frame or heap exhaustion on a rare branch · default P2 (P1 when it blocks withdraw/liquidation)
- SOL-63 Write-lock contention on a hot shared account starves time-critical instructions · default P2 (P1 for liquidation/settlement)
- SOL-64 Lamport payouts that can fail (reserved recipient, below rent-exempt) and exact-lamport checks bricked by donations · default P2 (P1 when it blocks exits)

**[refs/items-offchain.md](refs/items-offchain.md)**
- SOL-70 Events, logs and inner instructions used as proof by off-chain consumers · default P1 (P2 when no value moves on them)
- SOL-71 Keeper/crank and off-chain-computed amounts: signed without validating inputs, no on-chain sufficiency check · default P2 (P1 when funds move)
- SOL-72 Sponsored fee payer / relayer: fee payer reused as signer, authority or close receiver; no program/amount caps · default P1
- SOL-73 Compressed state (cNFT / account compression): ownership from an indexer, proof against a stale root, canopy and changelog · default P1
- SOL-76 Native stake accounts: Staker vs Withdrawer authority, hidden `Authorize` CPIs, activation/deactivation epochs · default P1

## Protocol pages

Solana implementation details per protocol type. Chain-agnostic principles stay in the matching sec-web3-common page; read both when the project is of that type.

| Type | Page |
|---|---|
| Launchpad, bonding curve and graduation to an AMM | [refs/proto-launchpad.md](refs/proto-launchpad.md) |
| Liquid staking, stake pools and restaking vaults on native stake | [refs/proto-lst-stake-pool.md](refs/proto-lst-stake-pool.md) |
| Any program that accepts arbitrary SPL / Token-2022 mints | [refs/proto-token2022-policy.md](refs/proto-token2022-policy.md) |
| Multisig, smart account, executor and DAO treasury | [refs/proto-multisig-executor.md](refs/proto-multisig-executor.md) |
| Compressed NFTs and compressed accounts | [refs/proto-compression.md](refs/proto-compression.md) |

## PoC guide

Full templates in [refs/poc-guide.md](refs/poc-guide.md). Key points:

1. Prefer **LiteSVM** (Rust, in-process, the default template of Anchor 1.0 `anchor init`); use `anchor test` when real network behavior is needed (Surfpool by default since 1.0); use Mollusk for precise single-instruction tests; `solana-program-test` still works but is slow. `solana-bankrun` is deprecated; on the Node side use the `litesvm` npm package.
2. **Build `Instruction` directly**; do not use the Anchor TS client's automatic account resolution - it fills in the correct PDA / ATA for you and hides SOL-03/12/33.
3. Forge accounts with `svm.set_account(addr, Account { owner: attacker_program or crate::ID, data: forged, .. })` to directly reproduce owner / type cosplay / forged token accounts.
4. Malicious callee programs (SOL-23/24/26): write a minimal native program, compile it to `.so`, and load it with `add_program_from_file`.
5. Time and oracles: `svm.set_sysvar::<Clock>(..)` / `warp_to_slot`; to forge a `PriceUpdateV2`, use `set_account` to write an account owned by the Pyth receiver.
6. Assert **impact** (attacker balance increases, victim balance decreases, authority replaced), not just that the transaction succeeded; after the fix, change the same test to assert failure and keep it as a regression test.

## Audit perspectives

A full Solana audit runs the perspectives of sec-web3-common with the Solana items below added, and two method lenses. Perspective 5 (sibling-function diff) of sec-web3-common runs inside lens 6, so the audit uses six sub-agents: 1, 2, 3, 4, lens 6, lens 7. Run the tools once in Step 2 (`cargo clippy`, `anchor build` / `cargo build-sbf`, `radar -p . -o security-audit/raw/radar.json`, `anchor test` / `cargo test`); hand each perspective the radar results for its items instead of running it again.

| Perspective | Solana items added |
|---|---|
| 1. Permissions (sec-web3-common) | SOL-16, SOL-17, SOL-19, SOL-47, SOL-65, SOL-66, SOL-72, SOL-76 |
| 2. Funds flow (sec-web3-common) | SOL-20, SOL-21, SOL-31~40, SOL-43, SOL-51~57, SOL-64, SOL-69 |
| 3. Oracle and price (sec-web3-common) | SOL-41, SOL-42, SOL-44, SOL-68, SOL-74 |
| 4. State and upgrade (sec-web3-common) | SOL-18, SOL-22, SOL-45, SOL-46, SOL-48, SOL-62, SOL-63, SOL-67, SOL-70, SOL-71, SOL-73, SOL-77 |
| 6. Account graph (lens; includes sec-web3-common perspective 5) | SOL-01~14, SOL-49, SOL-50, SOL-58~61, plus W3-107 |
| 7. CPI and privilege flow (lens) | SOL-15, SOL-23~30, SOL-75, plus W3-100 |

The W3 items named for a lens are reviewed by that lens only: leave them out of the sec-web3-common perspective lists for this audit, so no item is assigned twice. When a protocol page below is loaded, its patterns go to the perspective whose code they concern.

**Lens 6, account graph** ([method-account-graph.md](refs/method-account-graph.md)). For every instruction, one row per account: source, wrapper type, owner, type, signer, writable, constraints and the root the constraint chain ends at (seeds with a signer or pinned key, a fixed address, a signer). A chain with no root, a role whose own invariant is unchecked, an address trusted because its owner was checked once, and a constraint one sibling instruction lacks are candidates. Output the instruction × account matrix and the sibling diff.

**Lens 7, CPI and privilege flow** ([method-cpi-privilege.md](refs/method-cpi-privilege.md)). For every CPI: target and where its ID comes from, accounts passed with signer and writable flags, PDA signer seeds, who controls the callee, what is reloaded and re-checked afterwards, how the value moved is measured, and what an attacker can make fail. Output the CPI table.

Both outputs go into the sec-audit appendices (authorization matrix; funds/accounting write table). Seams between lenses (an unrooted account that reaches a CPI signer, a callback that changes an account the account graph assumed fixed) go to the Step 3b wildcard hunt.

After the perspectives return and before Step 4, run [method-invariant-fuzz.md](refs/method-invariant-fuzz.md) on the value-moving programs (at most 30 minutes), including the donation pass.

## Self-check process
1. Build with the pinned toolchain, run the project's tests, then radar if Step 2 has not; confirm each radar result manually.
2. Record the Anchor / Pinocchio / Token-2022 versions and check the version notes in [anchor-constraints.md](refs/anchor-constraints.md).
3. Walk through the perspectives above, then the item files matching what the code uses (Token-2022 extensions, zero-copy, native stake, compression, off-chain consumers) and the matching protocol page.
4. Write PoCs for P0/P1 with the harness the [PoC guide](refs/poc-guide.md) matrix names, and record the evidence level reached.

## Further reading

- coral-xyz/sealevel-attacks (no license, link only): https://github.com/coral-xyz/sealevel-attacks
- Anchor docs · Account Constraints / Footguns: https://www.anchor-lang.com/docs/references/account-constraints
- Solana Docs · Program Security / Token Extensions: https://solana.com/docs ; https://spl.solana.com/token-2022
- Trail of Bits building-secure-contracts · not-so-smart-contracts/solana (AGPL, link only): https://github.com/crytic/building-secure-contracts/tree/master/not-so-smart-contracts/solana
- trailofbits/skills Solana vulnerability scanner (CC-BY-SA, link only): https://github.com/trailofbits/skills
- Neodyme · Solana Security Workshop & "Common Pitfalls": https://workshop.neodyme.io/ ; https://neodyme.io/en/blog/solana_common_pitfalls/
- OtterSec blog (Solana audits and vulnerability analysis): https://osec.io/blog
- Sec3 blog · How to audit Solana smart contracts series: https://www.sec3.dev/blog
- Helius · A Hitchhiker's Guide to Solana Program Security: https://www.helius.dev/blog/a-hitchhikers-guide-to-solana-program-security
- Pyth · Best practices (pull oracle): https://docs.pyth.network/price-feeds/best-practices
- Solana security incident post-mortems (Wormhole, Cashio, Crema, Mango): https://rekt.news/
