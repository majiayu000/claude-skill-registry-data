---
name: clawock-portfolio-risk-review
description: Single-pass multi-market (HK + US) portfolio risk review powered by the clawock CLI (v0.5.3). Refreshes live quotes, reconciles FX and derived totals, computes beta/volatility/drawdown/concentration via clawock portfolio-risk and regime, and organizes active holdings into a 4-lens risk and action-priority review. Research and risk governance only; no automated trading.
---

# Clawock Portfolio Risk Review (`v0.5.3`)

A structured single-pass portfolio review for Hong Kong and US holdings backed by deterministic Python accounting and risk metrics. For a deeper multi-role analyst/debate review, use `clawock-portfolio-swarm-review`.

---

## 1. Prerequisites

```bash
python -m pip install clawock
clawock --version                      # expect: clawock 0.5.3
clawock doctor --workspace . --json    # verify portfolio.json and config prerequisites
```

If starting from a broker CSV export, build a schema-valid `portfolio.json` first and run `clawock reconcile` + `clawock integrity`.

---

## 2. Fresh data & reconciliation rule (run before judging)

Never evaluate a portfolio from stale cached prices or unverified totals:

```bash
# 1) Refresh US and HK quotes through ordered fallback chains
clawock analyze-us --no-news           # drop --no-news when news context is needed
clawock analyze-hk --no-news

# 2) Fetch dated FX rate & verify book accounting invariants
clawock fx --json
clawock reconcile --path ./portfolio.json
clawock integrity ./portfolio.json

# 3) Compute deterministic portfolio risk, leverage regime, and open risk breaches
clawock portfolio-risk --path ./portfolio.json
clawock regime --help
clawock risk --help
```

- Disclose any stale quote, `QUOTE_DIVERGENCE` warning, or failed feed before interpreting totals.
- Read applicable `memory/theses/*.json` read-only when present. Missing thesis files mean `unknown` — never invent prior baselines from memory. Price moves alone change valuation, not business quality or governance.

---

## 3. Dynamic holdings bucketing

Never hardcode tickers. Read active holdings dynamically from `portfolio.json` (`shares > 0`; `shares == 0` are exited) and group them into buckets each run:

| Bucket | Criteria |
|---|---|
| **US growth / single-name beta** | Active US non-leveraged individual equities |
| **US leveraged ETF** | US holdings flagged `is_leveraged_etf: true` or 2x/3x daily-reset funds |
| **US theme / special situation** | Event, policy, or catalyst-driven US positions |
| **HK core / index ETF** | Unleveraged HK index or sector ETFs |
| **HK single-name equity** | Individual HKEX-listed equities |
| **HK leveraged ETF** | 2x/3x HK index or single-stock leveraged funds |

---

## 4. Four-lens portfolio analysis

### Lens A — Position quality & P&L
For each active holding (keeping USD and HKD legs separate):
- Market price, cost basis, unrealized P&L (`$` / `HK$` and `%`), and distance to breakeven.
- Thesis status: `intact` / `weakening` / `broken` / `unknown`.
- Role classification: `core_position`, `tactical_entry`, or `risk_rebalance`.

### Lens B — Cross-market linkage
- **US leg**: Nasdaq / S&P tone, rate/VIX backdrop (`clawock macro`), key sector threads.
- **HK leg**: HSTECH / HSI direction, verifiable Southbound flow, sector policy threads.
- Label each linkage explicitly as `supportive`, `neutral`, or `weak`, and call out where overnight US tech tone diverges from HK open behavior.

### Lens C — Concentration, correlation & drawdown risk
- Largest absolute loss and risk contributors right now (from `clawock portfolio-risk`).
- Single-name concentration (`> 35%` review threshold) and correlated factor clusters (e.g., a leveraged ETF + its underlying stock count as one correlated bet).
- Leveraged ETF decay risk (any 2x/3x fund held > 5 sessions in choppy volatility) and hard-stop proximity (`-18%` vs cost default guardrail).
- Portfolio beta vs benchmark and realistic one-bad-day drawdown impact.

### Lens D — Action priority buckets
Assign every active holding to one primary bucket (keeping `core_position`, `tactical_entry`, and `risk_rebalance` separate):
- **Hold and watch** — thesis intact; no action required.
- **Trim on rebound** — thesis weakening or concentration/leverage elevated; wait for defined strength.
- **T-only / tactical** — no overnight conviction; fade extremes only if explicitly planned.
- **Add only on trigger** — explicit falsifiable trigger (price, MA reclaim, earnings, or policy) and invalidation level.

Rules:
- Loss alone (being below cost basis) is **never** evidence for averaging down.
- HK adds require whole board-lot multiples (`lot_size` verified from quote; missing `lot_size` blocks an add).
- US adds use integer shares under the ledger contract.
- Concentrated non-leveraged core holdings do not require forced selling solely for diversification; respond with explicit reasoning.

---

## 5. Standard output structure

1. **Portfolio snapshot**: Total US leg P&L (USD), Total HK leg P&L (HKD), dated USD/HKD FX rate, biggest winner/loser, primary risk source.
2. **Position-by-position table**: `| Ticker | Market | Price | P&L (Local) | P&L (%) | Verdict |`
3. **Cross-market read**: US tone, HK tone, inter-market linkage tag.
4. **Top 3 risks (ranked)**: concrete cause and exposure for each.
5. **Action plan**: grouped by Lens D buckets with concrete triggers and invalidation levels.
6. **Freshness line**: `Data: clawock analyze-us / analyze-hk / portfolio-risk <timestamp>` (plus any stale warnings at the top).

---

## 6. Boundaries

- **Human executes every trade.** Research and risk reviews never authorize automated order placement.
- **Log concrete verdicts** via `clawock record` and track breach responses via `clawock risk` — never hand-edit `memory/decisions.jsonl`.
