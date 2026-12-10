---
name: propose-transaction
description: Propose a Safe transaction in this repository. Builds the Transaction Builder bundle, writes the proposal, checks it on chain and opens the proposal PR. Use when asked to propose, prepare or create a bundle or transaction for a Safe, for example "swap/move/transfer/supply funds from the Safe". Never signs, approves, merges or executes anything.
---

# Propose a Safe transaction

A proposal is one `proposal.json` in its own PR. After that, code owners approve, Safenet checks the transaction, and owners sign. Your job is a proposal that is correct, checked on chain, and easy to review.

## Rules

- **Never** sign, approve, merge or execute a transaction, and never post `/add-signature`.
- **Exactly one proposal per PR.** The PR changes only `proposals/<chainId>/<safe>/<nonce>-<safeTxHash>/proposal.json`.
- **Branch:** `proposal/<chainId>-<safe first 6 chars>-<nonce>-<slug>`, for example `proposal/100-0x1234-21-cow-wxdai-eure`. `validate` fails any PR that changes `proposals/` from a branch not starting with `proposal/`.
- **To replace the proposal in an open PR,** push a new commit that removes the old directory and adds the new one. Don't force-push, and say what changed and why in the PR.
- **No secrets** in commits, PR text or comments: no private RPC URLs, no API keys.
- **Ask the user** when the intent is ambiguous, before building anything:
  - an amount ("all" or a fixed amount);
  - the slippage;
  - the recipient;
  - the nonce (the next one or a queued one).

## Docker setup

Run these commands from the coordination repository. The published image is
Linux amd64. Docker needs amd64 emulation on other architectures.

```bash
coordination_image=ghcr.io/rmeissner/safe-coordination@sha256:6f48ab9fb119db90c3664aa34ca7ac0576c3427c4a02deca3efd1fa143640639
coordination_root=$(git rev-parse --show-toplevel)
coordination_mount="type=bind,src=$coordination_root,dst=/work"
coordination_user=$(docker run --rm --platform linux/amd64 \
  --mount "$coordination_mount" --entrypoint stat "$coordination_image" -c '%u:%g' /work)

safe_coordination() {
  docker run --rm --platform linux/amd64 --user "$coordination_user" \
    --env RPC_URL --mount "$coordination_mount" "$coordination_image" "$@"
}
```

The mount keeps proposal data in the coordination checkout. The UID and GID
are read from the mount as seen by Docker so generated files belong to the
checkout owner. If commands run in separate shells, repeat this setup when
needed. Keep the image digest pinned when using these commands.

## Steps

### 1. Gather the intent

Collect the chain, the Safe address, what should happen, the amounts, and any deadline. Check token addresses on chain (`symbol()`, `decimals()`), not only from memory.

### 2. Get an RPC

- **`RPC_URL` set:** use it. Export the variable in the shell that runs the commands so Docker can forward it.
- **Otherwise:** pick a public RPC for the chain from https://chainlist.org/rpcs.json (a list of chains, each with `chainId` and `rpc: [{ url, tracking }]`).
  - Prefer `tracking: "none"`, then entries without a tracking field. Avoid `"yes"`.
  - Check it serves the right chain (`eth_chainId`) before using it. All CLIs below check this too.
- **Public RPCs are only for reads and simulations.** Never send transactions or secrets through them.

### 3. Read the Safe's state

```bash
safe_coordination safe-info --chain <chainId> --safe <address> [--token <address> ...]
```

It prints JSON with the version, nonce, threshold, owners, and the native and token balances (formatted and raw). Pass every token the transaction moves as `--token`.

- **Nonce:** use the Safe's current nonce unless the user asks for a queued one.
- **Balances:** use the `raw` amounts from `safe-info`, so the proposal uses real amounts.
- **Version:** only Safe ≥ 1.3.0 is supported.

### 4. Build the bundle

- **Format:** Transaction Builder JSON (`version`, `chainId`, `meta`, `transactions`).
- **Transactions:** every transaction has an explicit `data` (ABI-encoded calldata), a `value` in wei as a string, and a checksummed `to`. Bundles with only `contractMethod` are rejected.
- **Calldata:** encode each call with `safe_coordination encode-call --to <address> --sig "<function>(<types>)" -- <args>`. It prints a `{ to, value, data }` transaction with checksummed addresses. Don't write encoding scripts.
- **Bundle types:** follow the guide in `bundles/` next to this file for the bundle type. It says which extra steps, checks and PR content that type needs.
  - [`cow-swap.md`](bundles/cow-swap.md): token swaps, including between aTokens.
  - [`erc20-transfer.md`](bundles/erc20-transfer.md): native and ERC-20 transfers.
  - [`aave-v3.md`](bundles/aave-v3.md): Aave v3 supply and withdraw.
- **Storage:** keep the bundle file outside the repository (for example in a scratch directory). Only `proposal.json` is committed.

### 5. Write the proposal

```bash
bundle_file=/absolute/path/to/bundle.json
docker run --rm --platform linux/amd64 --user "$coordination_user" \
  --env RPC_URL --mount "$coordination_mount" \
  --mount "type=bind,src=$bundle_file,dst=/input/bundle.json,readonly" \
  "$coordination_image" propose --bundle /input/bundle.json \
  --safe <address> --nonce <n> --description "<text>"
```

The description is part of what signers check, so state:

- **What leaves the Safe:** token and exact amount.
- **What the Safe receives:** at least, and the quote if there is one.
- **Each call in plain words.**
- **Any deadline**, for example an order's expiry.

### 6. Check on chain

The container path printed by `propose` starts with `/work/`. Remove that prefix to get the repository-relative path.

```bash
safe_coordination simulate --proposal "<repository-relative proposal.json path>"
```

- **Requirements:** `hash: match` and `simulation: success`.
- **What it runs:** an RPC simulation of the Safe's `execTransaction` with approved-hash overrides. It includes the Safe's checks, guard, and threshold.
- **On a failure:** fix the bundle and propose again. Never open a PR for a failing proposal. A `GS0xx` revert is a Safe error code (for example `GS013`: an inner call failed).

### 7. Open the PR

Commit only `proposal.json` on the `proposal/…` branch and open a PR. Fill in the description from `.github/PULL_REQUEST_TEMPLATE/proposal.md` in the coordination repository root. The bundle guide may add rows or checks. People opening a proposal PR in the browser get the same template with `?template=proposal.md` in the compare URL.

### 8. Afterwards

- **CI:** `validate` checks the proposal on chain. If it fails, read the error, fix the proposal and push a new commit.
- **Review questions:** answer them in the PR. Update the description when the proposal changes.
- **Don't wait** for approvals or signatures. Report the PR to the user.
