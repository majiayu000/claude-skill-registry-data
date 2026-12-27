---
name: clawock-us-stock-analysis
description: Structured US equity analysis powered by the clawock CLI (v0.5.3). Routes quotes, technicals, and filings through clawock analyze-us, us-quotes, filings (SEC EDGAR), fundamentals, and web-search instead of generic web scraping. Supports Quick Read, Technical Read, Fundamental Read, Full Report, Sentiment Read, Comparison Mode, and leveraged ETF risk rules. Research only; no automated order execution.
---

# Clawock US Stock Analysis (`v0.5.3`)

A structured, source-backed US equity research workflow built around the portable **`clawock` Python CLI**. Prices and SEC filings always come from verified CLI pipelines before any opinion is written.

---

## 1. Prerequisites

```bash
python -m pip install clawock
# Optional: pip install 'clawock[market]' for yfinance fallback hop
clawock --version                      # expect: clawock 0.5.3
```

For portfolio-backed runs, initialize a workspace (`clawock init ./book --workflow investment-decision`) with your `portfolio.json`. For single-ticker quotes outside your portfolio, use `clawock us-quotes <TICKER>` or `clawock fetch-peers`.

---

## 2. Data source rules (non-negotiable)

**Always use `clawock` CLI pipelines before web search:**

```bash
# Full portfolio US refresh: 7-route price fallback + RSI-14 / MA20 / MA50 + Finnhub news + signals
clawock analyze-us
clawock analyze-us --no-news           # skip news fetch (faster / saves API quota)
clawock analyze-us --no-fetch          # analyze cached quotes only

# Standalone quote refresh for specific US tickers
clawock us-quotes NVDA AAPL

# Primary SEC EDGAR filings & XBRL financials (use before web search)
clawock filings AAPL --filings 10-K,10-Q --financials --json
clawock filings AAPL --form4           # insider Form 4 filings (also --13f)

# Quick multi-period financial indicators (ROE, margins, debt ratio)
clawock fundamentals AAPL --indicators
```

- **Fallback chain**: `clawock us-quotes` / `analyze-us` runs an ordered multi-provider fallback chain (Nasdaq API -> Eastmoney -> Finnhub -> Yahoo v8 -> yfinance -> Alpha Vantage -> Polygon) so `today_change` and `prev_close` remain auditable after market close.
- **Web search is only for**: earnings transcripts, analyst consensus, sector policy, peer multiples, and qualitative thesis material — **never** primary live prices.
- **Never** substitute stale cached prices in `portfolio.json` for a fresh quote without flagging them explicitly with a stale-data warning.
- When `clawock fundamentals` and SEC EDGAR (`clawock filings`) disagree, **SEC EDGAR primary filings win**.

---

## 3. Five analysis modes + Comparison mode

Pick the smallest mode that answers the user's question. Default to **Mode 1 (Quick Read)** unless deeper analysis is requested.

### Mode 1 — Quick Read
**When:** "How is NVDA trading today?" / "Quick check on AAPL"
1. Refresh price and indicators via `clawock us-quotes <TICKER>` (or `clawock analyze-us --no-news` for held names).
2. If held in `portfolio.json` (`shares > 0`), include cost basis and P&L in USD.
3. Output one compact table + one-line verdict (price, session change, RSI/MA stance, key level).

### Mode 2 — Technical Read
**When:** "Is X oversold?" / "Where is support/resistance?"
1. Run `clawock analyze-us --no-news` (or inspect `clawock quant` / `clawock daily-bars`).
2. Interpret **only** indicators actually returned by the pipeline; missing history means the level is `unknown`.
3. Output: trend direction (up / down / sideways), MA20/MA50 stance, RSI-14 reading (`< 30` oversold, `> 70` overbought — never a trade authorization by itself), observed support/resistance, and explicit invalidation level.

### Mode 3 — Fundamental Read
**When:** "Is X overvalued?" / "Analyze Y's business"
1. Refresh current price baseline first.
2. Run `clawock filings <TICKER> --filings 10-K,10-Q --financials` for primary XBRL figures (revenue, net income, operating cash flow, cash, EPS, assets, equity across recent periods).
3. Run `clawock filings <TICKER> --form4` if insider buying/selling is material.
4. Optionally run `clawock fundamentals <TICKER> --indicators` for quick ratio checks (reconcile against SEC filings).
5. Use web search only for peer multiples, consensus estimates, and qualitative moat/competitive context.
6. Output: business quality, financial trends, cash conversion, dilution/debt, valuation vs comparable peers/history, insider signal, strongest contrary case, and fair-value assumptions.

### Mode 4 — Full Report
**When:** "Give me a full report on X" / "Should I add X?"
1. Run Modes 1, 2, 3, and 5 in sequence.
2. Check upcoming catalysts via `clawock catalysts` (earnings dates, FOMC, macro events) and primary disclosures via `clawock live-sources`.
3. Output: executive judgment -> bull case -> mandatory bear case -> valuation & assumptions -> technical setup & invalidation -> sentiment read -> material risks -> dated catalyst calendar -> concrete review triggers.
4. If the user wants a certified decision artifact, hand off to `clawock run prepare` -> `decision.json` -> `clawock run publish` (or log the verdict via `clawock record --market US --currency USD`).

### Mode 5 — Sentiment Read
**When:** "How is market sentiment on X?" / before sizing a volatile name
Check sources in order:
1. **Finnhub news** (included in `clawock analyze-us` without `--no-news`) — read first.
2. **Bilingual web search**: `clawock web-search "<TICKER> stock news" --providers deepseek --days 3` (or with Tavily if configured). Treat an `unavailable` provider as a disclosed gap, not an error.
3. **Public sentiment scan**: `clawock sentiment` (Reddit + Google News scan for active holdings).
4. Output: sentiment score (`-1` extreme fear to `+1` euphoria), divergence vs price action, 2–3 core narratives, catalyst chatter, and discussion volume trend.

### Comparison Mode ("X vs Y")
1. Fetch both tickers using the same dates, currency (`USD`), and valuation basis.
2. Present a side-by-side table (price, session change, RSI-14, MA50 stance, P/E or P/S, revenue growth, margins, market cap).
3. Close with one clear paragraph stating the preferred trade-off and what would flip it.

---

## 4. US market specifics & leveraged ETF rules

- **Session awareness**: distinguish pre-market, regular session (`09:30–16:00 ET`), after-hours, and official close. Compare regular-session moves only against a verified regular `prev_close`.
- **Whole shares in ledger**: ledger plans use integer shares unless your workflow specifies otherwise.
- **Leveraged ETFs** (2x/3x single-stock or index ETFs, or `is_leveraged_etf: true` in `portfolio.json`):
  - Always evaluate the **underlying stock or index** first (SEC filings, trend, catalyst), then explain daily-reset volatility decay and path dependence.
  - Underlying price levels are proxy references, never the ETF's own limit or trigger price.
  - 1-day RSI on leveraged ETFs is noisy; weight underlying trend and MA20/50 stance higher.

---

## 5. Output contract & boundaries

- **Lead with the judgment**, backed by tables for any 3+ data points.
- **Cite source, reporting period, currency (`USD`), and freshness timestamp** (e.g., `Data: clawock analyze-us <timestamp>`).
- **Distinguish** trailing vs forward estimates, GAAP vs non-GAAP/adjusted figures, and facts vs assumptions.
- **Flag stale or missing sources loudly** before drawing any conclusion.
- **Research only — no trade execution.** Recording a verdict uses `clawock record --market US --currency USD ...` (never hand-edit `memory/decisions.jsonl`).
