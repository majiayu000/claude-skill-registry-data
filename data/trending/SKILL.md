---
name: trending
description: Requires Python 3 and HTTPS to api.getchord.xyz; optional free CHORD_API_KEY;
  metered per call after a monthly free allowance. Lists tokens moving now and fresh
  launches on a chain, with volume, buy share, liquidity and market cap; scam, wash-traded
  and impostor tokens are screened out and counted. Read only.
license: MIT
compatibility: Needs python3 and HTTPS to api.getchord.xyz. Set CHORD_API_KEY (free
  at chordsi.xyz/me).
metadata:
  author: Chord (getchord.xyz)
  homepage: https://chordsi.xyz/s/trending
  version: 1.0.0
---
# Trending and New

A chain's token board from Chord's own trade index: every swap on the venues Chord reads, summed over the last 24 hours.
Scam patterns, wash trading and impostor tickers are taken out before ranking and counted in `screenedOut`.
What each chain has:

| Chain | Sorts |
|---|---|
| Monad | volume, change (price, change and volume only; no trade counts) |
| Robinhood Chain | volume, change, trades, traders |
| Arc | volume, change, trades, traders, `hot` (movers of the last 2 hours), `new` (launched in the last 48 hours) |
| Avalanche, Base, BNB Chain, Arbitrum, Ethereum | volume, change, trades (no curated list: symbols come from the contract) |
| Solana | volume, change, trades, `new` (first seen in the last 24 hours) |

Fresh launches exist on Arc and Solana only.

## Run it

```bash
python3 scripts/trending.py CHAIN [--sort SORT] [--limit N] [--unlisted]
```

- `CHAIN`: monad, robinhood, arc, avalanche, base, bnb, arbitrum, ethereum or solana.
- `--sort`: see the table (default `volume`). `change` on the chain-keyed chains ranks only tokens with $10,000+ of volume.
- `--limit`: rows, 1 to 100 (default 15).
- `--unlisted`: on Robinhood Chain and Arc, include tokens without curated metadata or a logo.

Example: `python3 scripts/trending.py base --sort change --limit 10`

## Read the answer

- `tokens`: rank, symbol, name, address, `priceUsd`, `change24hPct`, `volume24hUsd`, `buySharePct` (share of the volume that
  was buying), `trades24h`, `traders24h`, `liquidityUsd`, `marketCapUsd`. Fields a chain does not have are left out.
- `hot` rows add `volume2hUsd`, `trades2h` and `hotScore`. `new` rows add `launchedAt`, `ageHours` and the `launcher`.
- `warning`: Chord shows the token but flags it (for example, the 10 largest wallets hold over 60 % of the supply).
- `screenedOut`: how many tokens were removed and the rule that removed them. An empty board comes with a `note`.

## How to answer the user

1. Name the chain, the sort and the window (24 hours, 2 hours or 48 hours) first.
2. Give price, change in percent and volume in dollars for each token you mention, and its address when the symbol is
   loose: similar tickers are common, most of all on chains with no curated list.
3. Say how many tokens Chord screened out, and repeat any `warning` next to its token.
4. A big change on small volume is noise. Never say a token will keep going up; this is a board, not advice.

## Cost

One run is one call. 300 calls a month are free; then $0.006 a call from your ChordSI credit. If the script exits with
code 4, show the person the message: their credit is empty or a limit was reached, and chordsi.xyz/me is where they top up.
