---
name: clawock-hk-stock-analysis
description: Structured Hong Kong (HKEX) equity analysis powered by the clawock CLI (v0.5.3). Routes quotes through clawock analyze-hk (Tencent + Eastmoney dual-source reconciliation -> stooq -> yfinance) and fundamentals through clawock fundamentals, layered with HK-specific mechanics (HSI/HSTECH baseline, Southbound flow, HIBOR/HKD liquidity, board lots, T+0 no price limits, leveraged ETF decay, shell-stock dilution screening). Research only; no automated order execution.
---

# Clawock HK Stock Analysis (`v0.5.3`)

A structured, source-backed Hong Kong equity research workflow built around the portable **`clawock` Python CLI**. Quotes and financial statements always come from verified CLI pipelines before any opinion is written.

---

## 1. Prerequisites

```bash
python -m pip install clawock
# Optional: pip install 'clawock[market]' for yfinance final fallback hop
clawock --version                      # expect: clawock 0.5.3
```

HK tickers are normalized to **5 digits** (e.g., `00700`, `02208`, `03032`). Never sum HKD and USD figures without an explicit dated `clawock fx` rate.

---

## 2. Data source rules (non-negotiable)

**Always use `clawock` CLI pipelines before web search:**

```bash
# Full HK portfolio refresh: Tencent + Eastmoney dual-source cross-check -> stooq -> yfinance + HSI/HSTECH + RSI/MA + signals
clawock analyze-hk
clawock analyze-hk --no-news           # skip news fetch (faster)
clawock analyze-hk --no-fetch          # analyze cached quotes only
clawock analyze-hk --dry-run           # print prices without writing portfolio.json

# HKEX / Eastmoney datacenter fundamentals (Chinese & standard financial indicators, no API key required)
clawock fundamentals 00700 --indicators
clawock fundamentals 00700 --statements income    # also: balance, cashflow

# Live HKEXnews disclosures, bilingual news & FX
clawock live-sources --help
clawock em-news --help
clawock fx --json
```

### Quote fallback & reconciliation chain
1. **Tencent** (`qt.gtimg.cn`) — primary batch quote + board-lot (`lot_size`) metadata.
2. **Eastmoney HK** — independent batch cross-check on every ticker. When both Tencent and Eastmoney succeed and diverge by `> 1%`, `clawock` flags `QUOTE_DIVERGENCE`; always disclose it.
3. **stooq.com** CSV — fallback for unresolved codes (note: new listings may lack coverage).
4. **yfinance** — final fallback (requires `clawock[market]`).

- **Web search is only for**: HKEX announcements, Southbound flow figures, sector policy, peer comparisons, and qualitative research — **never** primary live prices.
- **Disclose missing coverage**: for new IPOs or thin names, name the provider status explicitly and never silently substitute yesterday's cache as live price.

---

## 3. Five analysis modes

Pick the smallest mode that answers the question; default to **Mode 1 (Quick Read)**.

### Mode 1 — Quick Read
**When:** "How is 00700 doing today?" / "Check 03032"
1. Run `clawock analyze-hk --no-news` (or `clawock fetch-peers` for unheld names).
2. Include `^HSI` / `^HSTECH` session context and, if held in `portfolio.json`, HKD cost basis and P&L.
3. Output a compact table + one-line verdict.

### Mode 2 — Technical Read
**When:** Trend, oversold, or breakout questions
1. Run `clawock analyze-hk --no-news` (and `clawock quant` / `clawock daily-bars` if available).
2. Interpret only indicators actually returned; state trend, MA20/MA50 stance, RSI-14, volume/price confirmation if visible, and explicit invalidation level.

### Mode 3 — Fundamental + HK Macro Read
**When:** Valuation or earnings quality on an HK name
1. Refresh price baseline first.
2. Pull local structured financials first:
   - `clawock fundamentals <5-DIGIT-CODE> --indicators` (ROE, EPS, gross/net margins, debt ratio, dividend yield across recent periods)
   - `clawock fundamentals <5-DIGIT-CODE> --statements income` (and `balance`, `cashflow`)
3. Check primary HKEX announcements (`clawock live-sources` or HKEXnews) for footnotes, share placements, connected transactions, and guidance.
4. Layer HK liquidity context only when verifiable for the same session: Southbound Stock Connect net flow, HIBOR tenor/direction, HKD FX, and HSTECH vs Nasdaq relative strength.
5. Output: business quality, cash conversion, dilution/governance check, valuation vs comparable peers, liquidity backdrop, and strongest contrary case.

### Mode 4 — Sector / Index Read
**When:** "How is HSTECH looking?" / "HK tech sector read"
1. Read `^HSI` and `^HSTECH` baseline from `clawock analyze-hk`.
2. Check verifiable Southbound net flow (distinguish market-wide flow from single-stock flow; never call market inflow single-stock buying without stock-level flow data).
3. Compare representative sector leaders and laggards; explain whether the move is index-driven or idiosyncratic.

### Mode 5 — Sentiment Read
**When:** Checking retail/institutional mood before sizing
1. **Finnhub / Eastmoney news**: `clawock analyze-hk` and `clawock em-news`.
2. **Bilingual search**: `clawock web-search "<COMPANY> 港股 最新" --providers deepseek --days 3`.
3. **Southbound flow anchor**: check当日 and 5-day cumulative net flow when verifiable.
4. Output: sentiment score (`-1` fearful to `+1` euphoric), price-vs-sentiment divergence, 2–3 core narratives, and heat/volume signal. Treat forum chatter about short-term flow as sentiment, never as fundamental evidence.

---

## 4. HK-specific mechanics & data pitfalls

- **Trading hours**: `09:30–12:00` and `13:00–16:00 HKT` with a midday break (midday prices are not continuous execution). Account for HK/US timezone and holiday offsets when comparing HSTECH with overnight Nasdaq moves.
- **T+0 and no daily price limits**: opening gaps, thin small-cap order books, and leveraged positions carry amplified intraday risk.
- **Board lots (`lot_size`)**: HK additions require whole board-lot multiples; never guess `lot_size` when missing from quotes.
- **Leveraged ETFs** (e.g., 2x/3x HSTECH ETFs): evaluate the tracked index/underlying first, distinguish trending gains from choppy daily-reset decay, and never treat an index level as the ETF's own limit price.
- **Dilution / shell-stock screening**: for small-cap or newly listed HK candidates, explicitly check HKEX filings for repeated share placements, rights issues, share consolidations, and persistent operating cash outflows.
- **Currency separation**: keep HKD figures in HKD; convert to USD only with an explicit dated `clawock fx` rate.

---

## 5. Output contract & boundaries

- Lead with the judgment; use Markdown tables for 3+ data points.
- Cite source, session date, currency (`HKD`), and freshness timestamp (`Data: clawock analyze-hk <timestamp>`).
- Flag stale quotes, `QUOTE_DIVERGENCE`, or unavailable feeds loudly before drawing conclusions.
- **Research only — no trade execution.** Log chat verdicts via `clawock record --market HK --currency HKD ...` (never edit `memory/decisions.jsonl` by hand).
