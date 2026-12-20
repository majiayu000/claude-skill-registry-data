---
name: crypto-funding-oi
description: Pulls perpetual swap funding rates and open interest for BTC, ETH, SOL and the top 20 USDT perps by volume through ccxt public endpoints and lists funding extremes.
---

# Crypto funding and open interest

## What it pulls

Public (no key) market data of a USDT-margined perpetual swap exchange through [ccxt](https://github.com/ccxt/ccxt): tries Binance USDT-M futures (`https://fapi.binance.com`), then Bybit, then OKX, and uses the first that answers. Tickers, funding rates and open interest.

## Run

```bash
pip install -r bots/requirements.txt
python bots/crypto-funding-oi/bot.py
python bots/crypto-funding-oi/bot.py --exchange okx --top 30
```

Binance lists stock, index and commodity perps too, they are skipped unless you pass `--include-tradfi`. Writes `bots/out/crypto-funding-oi_<date>.csv`.

## Read the report

- **funding_pct**: rate for one funding period, usually 8 hours. Positive means longs pay shorts. **annualized_pct** is that rate times 3 times 365, so it assumes 8-hour periods.
- **open_interest**: value of open contracts in dollars. **oi_to_volume**: open interest divided by 24h volume.
- Extremes table: most negative and most positive funding among every USDT perp with at least $20M daily volume.

## Schedule

Every 8 hours, at 00:05, 08:05 and 16:05 UTC, just after funding is paid.

## How the desk uses it

`market-maker` leans against crowded funding and `head-of-desk` flags a coin where funding and open interest are both at the extreme.
