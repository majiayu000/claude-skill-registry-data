---
name: funding-carry
description: >-
  Computes perpetual-futures funding and carry correctly on Binance, OKX, Hyperliquid or any venue:
  the sign for each side, settlement intervals that change (8h, 4h, 1h), settled versus predicted
  rates, annualisation per actual interval, payment notional (mark or oracle), zero versus missing,
  and cash-and-carry P&L. Use when anyone asks about funding rates, funding P&L, perp carry, basis or
  cash-and-carry trades, or compares funding across venues.
license: MIT
compatibility: Python 3.11+ with numpy and pandas; the aperiodic package only for the free sample
metadata:
  use-cases: perp-funding improve-your-backtest
  aperiodic-datasets: funding derivative_price basis
  example-prompt: "What did my BTC perp short earn in funding last month, annualized?"
---

# Funding carry

Funding is the cash a perp position pays or receives at each settlement. It is easy to get wrong
by a factor of two to eight: venues settle every 8, 4 or 1 hours and change the interval on the
fly, the published number is a running estimate until the settlement, Hyperliquid quotes an hourly
rate next to Binance's 8-hour one, and a positive rate is a cost for a long but income for a short.
This skill turns rates into what was actually paid, per side, on one time basis.

## Data

Two kinds of input, both in the canonical schema (rates as decimals, times in UTC):

- **Settled history** (`funding_settled`): `settle_ts`, `rate`, optional `interval_h`, optional
  `notional_price` (mark or oracle at settlement). `carry.py` also reads the venues' own shapes:
  Binance's API export (`fundingTime` in ms, `fundingRate`, `markPrice`), Binance's monthly archive
  (`calc_time`, `funding_interval_hours`, `last_funding_rate`, as the .zip), Hyperliquid's
  `fundingHistory` (`time`, `fundingRate`) and OKX's `funding-rate-history` (`fundingTime`,
  `realizedRate`, preferred over the forecast `fundingRate`), either as CSV or the saved JSON.
- **Running estimates as bars** (`funding`): `time` (bar open), `funding_rate`, optional
  `funding_rate_update_frequency` (0 = the estimate did not change in that bar).

Use your own data with `--input file.parquet` (or `.csv`, or Binance's archive `.zip`).
Optionally, try Aperiodic's free no-key samples (this repository is published by Aperiodic):
`--source aperiodic --sample btc-5m` (Binance BTC-USDT 5m, May 2025) or `--sample nvda-1h`
(NVDA-USDT 1h, July 2026). Aperiodic's `funding_rate` is the running estimate, so rebuild
settlements with `settled_funding.py` first; `aperiodic-data` also loads `derivative_price` and
`basis`.

Venue rules (with source links and read dates) live in `references/venues.md`: read it before any
cross-venue comparison or when caps, interest, or payment prices matter, and re-check the links
because venues change them.

## Procedure

1. **Get settled rates, not estimates.** If the user has the venue's settled history, use it. If
   they only have a running-estimate series, rebuild the settlements: the rate paid at T is in the
   bar that **ends** at T (labelled T minus one bar), never the bar labelled T. `carry.py`
   refuses estimate bars (an update-count column, the bar columns `time` and `funding_rate`, or
   rows under an hour apart) and says so.
   ```bash
   python3 scripts/settled_funding.py --input funding_5m.parquet --venue binance --out settled.csv
   ```
2. **Get the interval of every settlement from the venue, never assume 8h.** Download Binance's
   monthly archive for the symbol (URL pattern in `references/venues.md`) and pass it; it sets the
   settlement times and intervals and validates the rebuild (expect most settlements within 1e-6):
   ```bash
   curl -sO https://data.binance.vision/data/futures/um/monthly/fundingRate/BTCUSDT/BTCUSDT-fundingRate-2025-05.zip
   python3 scripts/settled_funding.py --input funding_5m.parquet \
     --venue-history BTCUSDT-fundingRate-2025-05.zip --out settled.csv
   ```
   Hyperliquid settles hourly (`--venue hyperliquid`). Without a history file the script uses a
   fixed schedule and says so: report that assumption.
3. **Compute the carry of the user's side.** Positive rate = longs pay shorts, on all three venues.
   The script infers each settlement's interval from the gaps when the file has no interval column
   (Binance's API export has none) and prints the counts: check them. A gap longer than the
   venue's longest interval (8h; Hyperliquid 1h) is reported as missing settlements; a gap that is
   a multiple of the equal gaps on both sides (4h, 8h, 4h: one settlement missing on a 4h
   contract) is flagged as possibly missing.
   ```bash
   python3 scripts/carry.py ledger --input settled.csv --side short --notional 100000
   python3 scripts/carry.py ledger --input settled.csv --side long --qty 2   # qty x markPrice column
   ```
   Annualise as sum of the side's rates x 8,760 / hours covered (simple). That counts each
   settlement at its own length. Give compounded only if asked, labelled.
4. **Compare venues per hour or per year, never by the quoted number.**
   ```bash
   python3 scripts/carry.py quote --quote hyperliquid=0.0013%@1 --quote binance=0.01%@8
   ```
5. **Payment notional.** Binance and OKX pay on mark x size, Hyperliquid on oracle x size. Use the
   price column the venue used (Binance's export has `markPrice`), or say a constant notional was
   assumed.
6. **Cash-and-carry.** Long spot, short perp: P&L = funding received + (basis at entry - basis at
   exit) x qty - fees on four fills - spot financing. Never report funding alone as the return.
   Pass the holding period with `--start`/`--end`, or every settlement in the file is counted.
   ```bash
   python3 scripts/carry.py basis-trade --qty 1 --spot-entry 100000 --perp-entry 100050 \
     --spot-exit 101000 --perp-exit 101010 --funding-input settled.csv --fee-bps 5 \
     --spot-financing-apr 0.05 --start 2025-05-10 --end 2025-05-20
   ```
   It also prints the return on the spot leg's cost, simple a year; the perp margin is extra
   capital outside that base.
7. **Zero versus missing.** Where the estimate did not update for a whole interval
   (`status = no_update`) or the settled rate is exactly zero, the value is unconfirmed until the
   venue's settled history agrees. Validate with `--venue-history`; never fill gaps with zero and
   never drop zeros silently.
8. **As a signal**, use only the estimate known at decision time (the bar's value is known at its
   close), not the settled rate of the period being traded. Hand that backtest to
   `backtest-audit`.

## Gotchas

- **x3x365 on a 4h or 1h contract.** TRUMPUSDT on Binance settled every 4 hours in March 2026:
  186 settlements over 744 hours. A short paid 4.55% of notional ($4,547 on $100k), -53.5% a year;
  mean rate x 3 x 365 gives -26.8%, half the true cost. Binance's API export has no interval
  column, so the 4h is visible only in the timestamps.
- **Wrong sign for the short.** A positive rate is income for the short and a cost for the long;
  in that TRUMPUSDT month 97% of rates were negative, so the short paid.
- **Hyperliquid's hourly rate against Binance's 8h rate.** 0.0013% an hour on Hyperliquid is
  0.0104% per 8 hours, about the same as Binance's 0.01%, not an eighth of it. Hyperliquid's API
  shows the hourly rate actually paid (0.0000125 at the interest-only baseline).
- **Averaging the estimate path.** On BTC-USDT, May 2025, the 92 settlements Binance paid average
  0.0046% per 8h, 5.1% a year; the mean of every 5-minute estimate annualises to 5.3%.
- **The bar labelled at the settlement.** With left-labelled bars that bar already holds the next
  period's estimate: it matched Binance's settled rate at 68.5% of settlements, against 91 of 92
  for the bar that ends at the settlement (max error 1.6e-6).
- **Zeros on stock perps.** On NVDA-USDT, July 2026, 75% of hourly bars read 0 and 66% had no
  update. Binance's archive settled at exactly zero in 75% of settlements and confirmed all 69
  rebuilt zeros, so here zero was real. On BTC, the 2 intervals with no update were pinned at the
  0.01% baseline. "No update" means "unchanged"; only the venue's history tells it from a capture
  gap.
- **Interval changes mid-month.** As read on 2026-11-26 (`references/venues.md`; re-check):
  Binance moves a contract to 1h after a capped settlement (since 2025-05-02) and back to 4h after
  16 quiet hours (since 2026-01-02); OKX escalates 8h to 4h, 2h, 1h, except on its stock, ETF and
  commodity perps. A schedule read from one row is wrong for the rest.
- **Funding alone is not the trade's return.** Basis convergence, four fees, spot financing and
  the margin on the short perp (squeeze and liquidation risk) all belong in cash-and-carry P&L.
- **Special rates.** Binance marks dividend adjustments on stock perps `rateType = Special`:
  report them apart from carry (`carry.py` prints the side's carry without them).

## How to report

- The number per side and its sign in words ("the short paid 4.55% of notional, -53.5% a year
  simple"), the settlement count, the intervals seen with counts, the hours covered and the
  window in UTC.
- How the settlements were obtained (venue history, or rebuilt from estimates with the bar that
  ends at each settlement) and, if validated, the share within 1e-6.
- The annualisation rule (sum x 8,760 / hours, simple), the notional used (mark, oracle or a
  constant), and any missing or unconfirmed settlements.
- For a cross-venue comparison, the per-hour rates side by side and the note that notional prices
  differ (mark versus oracle) and fees are not included.
- Caveats an expert expects: funding is past, not a forecast; annualising one month is an
  extrapolation; the venue rules were read on the date in `references/venues.md`.
- Never a recommendation to put on or take off a trade.

## Then

- `backtest-audit` for any carry or basis strategy backtest (funding timing, fees, liquidation).
- `performance-metrics` to annualise the strategy's returns on a 24/7 calendar.
- `market-data-hygiene` for float32 rate columns, epoch-millisecond timestamps and bar labels.
- `aperiodic-data` to fetch Aperiodic's funding, basis and mark/index series.

## Sources

- Binance, "Introduction to Binance Futures Funding Rates":
  https://www.binance.com/en/support/faq/introduction-to-binance-futures-funding-rates-360033525031
- Hyperliquid docs, "Funding": https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding
- OKX, "Perpetual funding fee mechanism": https://www.okx.com/help/perps-funding-fee-mechanism
- He, Manela, Ross and von Wachter (2022), "Fundamentals of perpetual futures":
  https://arxiv.org/abs/2212.06888
- Schmeling, Schrimpf and Todorov (2023), "Crypto carry", BIS WP 1087:
  https://www.bis.org/publ/work1087.htm
