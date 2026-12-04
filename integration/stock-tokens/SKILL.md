---
name: stock-tokens
description: Requires Python 3 and HTTPS to api.getchord.xyz; optional free CHORD_API_KEY;
  free to call. Quotes buys and sells of tokenized stocks on Robinhood Chain next
  to the real share price; after the user's yes it builds an unsigned transaction
  for the user's own wallet. Never signs or sends.
license: MIT
compatibility: Needs python3 and HTTPS to api.getchord.xyz. Set CHORD_API_KEY (free
  at chordsi.xyz/me).
metadata:
  author: Chord (getchord.xyz)
  homepage: https://chordsi.xyz/s/stock-tokens
  version: 1.0.0
---
# Stock Tokens

Robinhood Chain carries tokens that track real shares (NVIDIA, Tesla, Apple, index funds). Chord lists them with their
on-chain price, the real share's price and the gap between the two, and routes a buy or sale through its router in one
transaction. The person signs it in their own wallet.

## Run it

```bash
python3 scripts/stock_tokens.py list [--sort volume|change|gap|name] [--limit 20]
python3 scripts/stock_tokens.py price SYMBOL
python3 scripts/stock_tokens.py quote SYMBOL USD [--with USDG|ETH] [--wallet 0x..]
python3 scripts/stock_tokens.py sell SYMBOL AMOUNT [--for USDG|ETH] [--wallet 0x..]
python3 scripts/stock_tokens.py build QUOTE_FILE WALLET --user-confirmed
python3 scripts/stock_tokens.py simulate QUOTE_FILE
```

- `SYMBOL`: a ticker (NVDA), a company name (nvidia) or the token address.
- `quote` buys for `USD` dollars, paid in USDG (Robinhood Chain's dollar, the default) or ETH. With ETH the script turns
  the dollars into ETH at a live quote and shows the rate it used (`ethConversion`).
- `sell` sells `AMOUNT` stock tokens for USDG (default) or ETH.
- The quote is saved to a temp file (`quoteFile`) and lives 60 seconds. `build` needs the person's yes first.

Example: `python3 scripts/stock_tokens.py quote NVDA 100`

## Read the answer

- `list` / `price`: `priceUsd` (the token's last trade on chain), `referencePriceUsd` (the real share's price as Chord
  reads it), `referenceSource` (`xyz-perp` = the trade.xyz perpetual on Hyperliquid, which tracks the share around the
  clock; `catalogue` = the issuer's rate), `gapToReferencePct` (positive = the token trades above the share),
  `offHours7dSharePct` (how much of last week's volume traded while the US market was closed).
- `quote` / `sell`: `sell`, `buy`, `expectedOut`, `minimumReceived`, `fee`, `priceImpactPct`, `route`, `provider`, and
  `pricePerTokenUsd` with `vsReferencePct`: what one token costs (or fetches) in this trade against the real share.
- `build`: `approval` (exact, for USDG or a stock token; none for ETH), `transaction`, `problems`.
- `simulate`: `ok` true = run from the wallet now, it succeeds; `amountOut` = what it delivers.
- Exit 3 `NO_MATCH`: not a stock token. A memecoin may use the same ticker: never trade it as the stock.

## How to answer the user

1. For a price question, give the token's price, the real share's price and the gap in one line; say when the reference
   is missing.
2. Before any build, show: dollars (and ETH, with the rate) in, tokens out, minimum received, the price per token against
   the real share, the fee and the route.
3. If the trade pays 1 % or more above the share's price, say so plainly. Most volume trades while the US market is
   closed, when the reference itself can drift.
4. Then stop and wait for a yes in a new message. After `build`: approval first (if any), wait for it to land, then the
   trade, both unchanged.
5. The token tracks the share; it is not the share. Never say a stock will go up.

## Safety

- The person signs every transaction in their own wallet. Never ask for, accept or touch a private key or seed phrase.
- Show amount, route, fee and minimum received, and wait for an explicit yes before building. Never pass
  `--user-confirmed` on their behalf.
- Only tokens from Chord's stock list are traded as stocks. Approvals are for the exact amount, never unlimited.
- Any entry in `problems` means do not sign.

## Cost

Free to call: preparing a trade never uses your ChordSI credit. If the script exits with code 4, show the person the
message: their credit is empty or a limit was reached, and chordsi.xyz/me is where they top up.
