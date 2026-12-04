---
name: holders
description: 'Requires Python 3 and HTTPS to api.getchord.xyz; optional free CHORD_API_KEY;
  metered per call after a monthly free allowance. Shows who holds a token: holder
  count, top-10 share and, on Robinhood Chain and Arc, the full balance list with
  concentration. Read only.'
license: MIT
compatibility: Needs python3 and HTTPS to api.getchord.xyz. Set CHORD_API_KEY (free
  at chordsi.xyz/me).
metadata:
  author: Chord (getchord.xyz)
  homepage: https://chordsi.xyz/s/holders
  version: 1.0.0
---
# Holders

Who holds a token, and how much of it the biggest wallets own. Coverage depends on the chain:

- **Robinhood Chain, Arc: full ledger.** Chord reads every Transfer log of the token itself, so the answer has the holder
  count and the top balances (up to 200), each tagged `wallet`, `pool` or `burn`. A token the ledger has not tracked
  before is queued: the first answer falls back to the count and top-10 share, and the full list follows a few minutes later.
- **Solana:** holder count, top-10 share (pools left out) and the 5 largest holders, from RugCheck through Chord's token report.
- **Monad, Avalanche, Base, BNB Chain, Arbitrum, Ethereum:** holder count and top-10 share only, from GoPlus through Chord's
  token report. No list of addresses. When GoPlus does not answer, both are unknown.

## Run it

```bash
python3 scripts/holders.py CHAIN TOKEN [--limit N]
```

- `CHAIN`: robinhood, arc, monad, avalanche, base, bnb, arbitrum, ethereum or solana.
- `TOKEN`: a contract address (best) or a listed symbol. On Solana, the mint address exactly as written (case matters).
- `--limit`: rows of the ledger, 1 to 200 (default 10). Robinhood Chain and Arc only.

Example: `python3 scripts/holders.py robinhood 0xd0601ce157db5bdc3162bbac2a2c8af5320d9eec --limit 5`

## Read the answer

- `coverage`: `full ledger`, or what the chain gives. Say it when you answer.
- `holders`: the holder count. `top10Pct`: share of supply in the 10 largest holders (pools, burn and lockers left out).
- Ledger chains: `walletConcentrationPct` (top 1 / 5 / 10 / 20 / 50 / 100, wallets only), `heldByWalletsPct` (supply outside
  pools and burn), and `top` (rank, holder, kind, amount, `sharePct` of the total supply). `complete: false` = the ledger
  has not read back to the token's creation yet: balances can be missing.
- `ledger.status: HOLDERS_PENDING` = the full list is being built; the count and top-10 share above it still stand.
- `note` = no source answered: the count is unknown. Exit code 3 = several tokens share that symbol: show the candidates and ask.

## How to answer the user

1. Name the chain, the holder count and the top-10 share as numbers, then what the coverage is.
2. On a ledger chain, say how much the largest wallets hold, and keep pools apart from wallets: a pool is liquidity, not a whale.
3. Chord warns when the 10 largest wallets hold over 60 % of the supply: say so plainly when that is the case. Name the time of the answer in UTC.
4. Do not call a token safe or unsafe from holders alone, and never give investment advice.

## Cost

One run is one call, plus one when you pass a symbol, plus one on Robinhood Chain or Arc while the ledger is still being
built. 300 calls a month are free; then $0.006 a call from your ChordSI credit. If the script exits with code 4, show the
person the message: their credit is empty or a limit was reached, and chordsi.xyz/me is where they top up.
