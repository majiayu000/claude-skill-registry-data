---
name: live-trades
description: 'Requires Python 3 and HTTPS to api.getchord.xyz; optional free CHORD_API_KEY;
  metered per call after a monthly free allowance. Shows the latest trades of a token
  or a whole chain: side, size in USD, price, wallet, venue and transaction. Read
  only.'
license: MIT
compatibility: Needs python3 and HTTPS to api.getchord.xyz. Set CHORD_API_KEY (free
  at chordsi.xyz/me).
metadata:
  author: Chord (getchord.xyz)
  homepage: https://chordsi.xyz/s/live-trades
  version: 1.0.0
---
# Live Trades

The newest swaps from Chord's own tape. How far back it reaches depends on the chain: Monad, Robinhood Chain and Arc keep
a long tape; Avalanche, Base, BNB Chain, Arbitrum and Ethereum keep the raw tape for a few days; Solana pages look back two
days. A chain-wide feed exists on Avalanche, Base, BNB Chain, Arbitrum and Ethereum only: it is a ticker of the last ten
minutes, at most three prints per token, trades under $1 skipped, and it names no wallet.

## Run it

```bash
python3 scripts/live_trades.py CHAIN [TOKEN] [--limit N] [--side buy|sell] [--min USD]
```

- `CHAIN`: monad, robinhood, arc, avalanche, base, bnb, arbitrum, ethereum or solana.
- `TOKEN`: a contract address (best) or a listed symbol; on Solana the mint exactly as written. Leave it out for the
  chain-wide feed (Avalanche, Base, BNB Chain, Arbitrum, Ethereum).
- `--limit`: trades, 1 to 100 (default 20). `--side`: only buys or only sells. `--min`: only trades of at least this many dollars.
  On Monad and Robinhood Chain the filters search the whole tape; elsewhere they apply to the newest 200 trades.

Example: `python3 scripts/live_trades.py robinhood NVDA --side sell --min 1000 --limit 10`

## Read the answer

- `trades`: `time` (UTC), `side` (buy = the wallet bought the token), `usd`, `amount`, `priceUsd`, `wallet`, `venue`, `tx`.
  Chain-wide rows also carry `symbol` and `token`. No `wallet` = the trade went through a router or is not attributed yet.
- `shown`: count of buys and sells and their dollar sums over the rows shown, with the newest and oldest time.
- `last24h` (Monad, Robinhood Chain): buys, sells and their dollar volume over the whole day.
- `notes`: what the rows can and cannot say. Exit code 3 = several tokens share that symbol: show the candidates and ask.

## How to answer the user

1. Name the token, the chain and the time span the rows cover, in UTC.
2. Give sizes in dollars and say whether buys or sells lead, using `shown` (or `last24h` when it is there).
3. Name a wallet only as an address, and say when it is likely a bot or a router (many trades, both sides, seconds apart).
4. A few large trades are not a trend. Never give investment advice.

## Cost

One run is one call, plus one when you pass a symbol instead of an address. 300 calls a month are free; then $0.006 a call
from your ChordSI credit. If the script exits with code 4, show the person the message: their credit is empty or a limit was
reached, and chordsi.xyz/me is where they top up.
