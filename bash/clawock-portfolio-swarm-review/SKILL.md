---
name: clawock-portfolio-swarm-review
description: Multi-role portfolio swarm review powered by the clawock CLI (v0.5.3). Runs Regime Detection -> Tier 1 (4 independent Analysts) -> Tier 2 (Bull vs Bear Debate) -> Tier 3 (Aggressive/Conservative/Neutral Risk Voices + Judge synthesis) with guardrail checks, calibration discipline, and confidence scoring. Use for deep post-close reviews, pre-add sizing, or contested positions. Research only; no automated trading.
---

# Clawock Portfolio Swarm Review (`v0.5.3`)

A structured multi-role decision review inspired by the TradingAgents architecture (Analysts -> Researchers -> Risk Debators -> Judge), grounded in deterministic `clawock` CLI market, risk, and ledger outputs. For lighter single-pass checks, use `clawock-portfolio-risk-review`.

---

## 1. Prerequisites & fresh data gate

```bash
python -m pip install clawock
clawock --version                      # expect: clawock 0.5.3

# Refresh live market & risk context before any role speaks
clawock analyze-us
clawock analyze-hk
clawock fx --json
clawock reconcile --path ./portfolio.json
clawock portfolio-risk --path ./portfolio.json
clawock regime --help
clawock decision-audit --help          # check historical hit rates & calibration before weighting signals
```

Read active holdings dynamically from `portfolio.json` (`shares > 0`). Never hardcode tickers. If any quote or feed is stale, name the exact ticker upfront and cap confidence on conclusions involving it.

---

## 2. Step 0 — Market regime detection (run first)

Classify the current regime per market (QQQ/Nasdaq for US growth; `^HSTECH`/`^HSI` for HK tech) before running the analyst tier:

| Regime | Observable trigger | Sizing implication |
|---|---|---|
| **Trending up** | Index ADX > 25, MA20 > MA50, RSI 50–70 across book | Momentum-friendly; leveraged ETFs holdable with stops, trim only on overheated extensions |
| **Trending down** | Index ADX > 25, MA20 < MA50, broad lower lows | Risk-off; leveraged ETF decay accelerates, favor cash, avoid adds |
| **Range-bound** | ADX < 20, sideways action, RSI mean-reverting near 50 | Tactical mean-reversion only; avoid chasing breakouts |
| **Volatile / regime shift** | High variance, conflicting MA stacks, event shocks | Cut leverage, widen review margins, wait for clarity |

---

## 3. Tier 1 — Four independent analysts

Each analyst must contribute a **distinct** evidence lens (never repeat the same prose four times):

1. **Market / Technical Analyst**: price vs cost, unrealized P&L (`$`/`HK$` and `%`), distance to breakeven, trend, RSI-14, MA20/MA50 stance, support/resistance, role tag (`core` / `tactical` / `weak` / `leverage-risk`).
2. **Fundamentals Analyst**: SEC EDGAR (`clawock filings`) or Eastmoney/HKEX (`clawock fundamentals`) revenue/margin/cash-flow trends, balance-sheet runway/debt, valuation vs peers (`fair` / `stretched` / `cheap`). For ETFs: underlying basket health and daily-reset decay check.
3. **News & Sentiment Analyst**: `clawock analyze-us` / `analyze-hk` Finnhub news, `clawock live-sources`, `clawock web-search`, `clawock sentiment`. Output a `-1` to `+1` sentiment read, 1–2 core narratives, and explicit divergence from price action.
4. **Cross-Market Linkage Analyst**: US macro/Nasdaq/SOX/VIX (`clawock macro`) vs HK `^HSTECH` / Southbound flow / sector policy. Tag each transmission chain `supportive` / `neutral` / `weak`.

---

## 4. Tier 2 — Bull vs Bear researchers

Both researchers read **the exact same Tier 1 evidence pack** and argue opposing conclusions (100–200 words per side):

- **Bull Researcher**: builds the strongest evidence-cited case to hold or add, identifies exact conditions required for upside, and highlights asymmetric catalysts or mispricing.
- **Bear Researcher**: builds the strongest evidence-cited case to trim, avoid, or de-lever, citing risk math, decay, balance-sheet fragility, or valuation stretch, and directly counters the Bull's strongest point.

**Failure check:** if Bull and Bear fully agree on every contested holding, the debate failed — state that explicitly and force a genuine counter-case.

---

## 5. Tier 3 — Risk debate + Judge synthesis

### Three risk voices
- **Aggressive Voice**: argues for upside capture and flags opportunity cost in over-cautious trims.
- **Conservative Voice**: argues for capital preservation, tail-risk control, and de-levering weak structures.
- **Neutral Voice**: resolves the middle ground — must pick a concrete stance on every contested holding (no "it depends").

### Risk guardrails & calibration discipline (mandatory)
Check live book metrics against configured risk guardrails (`clawock portfolio-risk`, `clawock risk`):
- **Single-name review (`> 35%`)**: advisory concentration review; requires explicit thesis defense, not an automatic sale.
- **Leveraged ETF stop (`-18%` vs cost default)**: hard-stop governance rule (e.g., consider 2x -> 1x same-factor swap to keep directional exposure while stopping daily-reset decay).
- **Leveraged sleeve & regime dial**: scale leveraged exposure discipline with the market regime dial; never average down into a broken leveraged ETF on mean-reversion hope.
- **Portfolio beta (`<= 6.0` default US guardrail)**: address explicitly when breached.
- **Open risk breaches**: while a critical/high breach remains open in `clawock risk`, do not recommend adding to the same name, leveraged sleeve, or correlated factor.
- **Signal calibration**: check `clawock decision-audit` before leaning on a signal driver; treat small-sample or CI-crossing-zero drivers as directional context only, never proven edge.

### Judge synthesis
Weigh the three risk voices, the active regime, user-stated risk preferences (if unknown, display the trade-off neutrally), and data freshness. Output concrete strategy decisions per ticker (`Hold and watch`, `Trim on rebound`, `T-only`, `Add only on trigger`, `Cut`), preserving simultaneous `core_position`, `tactical_entry`, and `risk_rebalance` strategies when distinct.

---

## 6. Confidence calibration table

Assign a calibrated confidence score to every major call:

| Confidence | Meaning |
|---|---|
| **80–100%** | All 4 analysts align, primary filings support thesis, fresh data, clear regime |
| **60–79%** | Most analysts align, one dissents, clear regime |
| **40–59%** | Split analysts, mixed regime, or a stale data leg |
| **20–39%** | Conflicting signals, suspected regime shift, multiple stale legs |
| **< 20%** | Wait for clarity; do not act |

---

## 7. Output structure & boundaries

1. **Header**: Regime per market, freshness timestamp + stale warnings, US/HK book totals (separated by currency).
2. **Tier 1**: 4 terse analyst subsections (tables for data, concise prose for judgment).
3. **Tier 2**: Bull vs Bear debate paragraphs.
4. **Tier 3**: Aggressive / Conservative / Neutral risk voices + **Judge synthesis** (ticker, strategy role, action, trigger, invalidation, driver, rationale).
5. **Confidence calls & next-session plan**: prioritized checklist for market open.
6. **Boundaries**: Human places all orders; log chat verdicts with `clawock record` (or publish formal decisions via `clawock run prepare` -> `decision.json` -> `clawock run publish`).
