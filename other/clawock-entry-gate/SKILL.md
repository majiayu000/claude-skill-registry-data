---
name: clawock-entry-gate
description: Pre-investment screening gate powered by the clawock CLI (v0.5.3). Separates information richness (A/B/C) from investment quality, applies four deterministic hard vetoes via clawock entry-gate validate and assess, handles leveraged ETF look-through checks, and returns pass_to_deep_research, gray_needs_evidence, or reject. Recommends whether to spend deep research time; never sizes or places trades.
---

# Clawock Entry Gate (`v0.5.3`)

A lightweight, deterministic pre-investment screening gate run once per candidate name **before** spending time on a full deep-research report or considering new exposure. It answers exactly one question: *"Is this security understandable and researchable enough to warrant deep research?"*

Write `memory/entry-gates/<TICKER>-<YYYY-MM-DD>.json`, then let **`clawock entry-gate`** compute the policy verdict and routing.

---

## 1. Prerequisites

```bash
python -m pip install clawock
clawock --version                      # expect: clawock 0.5.3
clawock entry-gate --help              # validate, assess
clawock fetch-peers --help             # quote lookup for unheld candidates
```

---

## 2. What Python enforces

`clawock entry-gate validate` and `assess` deterministically verify:
- `information.grade` (`A` / `B` / `C`) derived from cited evidence `source_class` values.
- `quote_freshness` comparing `quote.as_of` against `assessed_at` (quotes older than 24h degrade `pass` to `gray_needs_evidence`).
- `verdict` and `routing` consistency — claiming a policy verdict that contradicts the deterministic rules is rejected. If you disagree with the screening policy, keep the policy verdict intact and add an explicit `research_judgment: {"verdict": "...", "rationale": "..."}`; `assess` outputs both `research_verdict` and `research_departs_from_policy`.
- Hard vetoes execute **before** positive checks are counted — `checks_passed` can never rescue a triggered hard veto.

---

## 3. Five-step screening workflow

### Step 1 — Verified quote & instrument kind
Fetch quotes through the workspace pipeline (never an ad-hoc web price):

```bash
clawock fetch-peers --help             # supply documented JSON stdin request for unheld tickers
```

- `quote.source_class` must match a supported pipeline source or validation fails.
- Set `instrument_kind`:
  - **Operating company**: uses `business_quality`, `moat`, `management_governance`, `valuation`, `dilution`, and `downside`.
  - **Leveraged ETF**: has no company fundamentals; uses `underlying_exposure`, `decay_and_regime`, `sizing_limit`, and `liquidity`, routing to `leverage_look_through`. If the ticker exists in `config/instruments.json`, the registry's `leverage_multiple` takes precedence.

### Step 2 — Revenue mechanism & key variables
- `mechanism`: **one plain sentence** explaining *who pays, why they pay, and what makes revenue repeat*. If you cannot state it from primary disclosures, trigger the `unintelligible_revenue_mechanism` veto instead of papering over it.
- `key_variables`: 3–7 concrete drivers explaining *why each decides the investment outcome* (not a metric dump).

### Step 3 — Evidence-linked checks
Every `pass` or `fail` check must cite at least one entry in `evidence_ids`. Use `unknown` honestly when unverified (`unknown` routes to `gray_needs_evidence`).

- **Reject triggers**: failed `business_quality`, `management_governance`, or `downside` (for leveraged ETFs: failed `underlying_exposure` or `sizing_limit`).
- **Non-reject flags**: failed `moat`, `valuation`, `dilution`, `decay_and_regime`, or `liquidity` warn without automatically rejecting research — an expensive or narrow-moat business may still be worth understanding before deciding on sizing.

### Step 4 — Four deterministic hard vetoes
Declare an explicit status for all four hard vetoes (`config/entry-gate-vetoes.json`):
1. **Integrity / governance failure** (no industry exception).
2. **Unintelligible revenue mechanism** (no industry exception).
3. **Persistent negative cash generation** (encoded industry exceptions only where sector matches, e.g. clinical-stage biotech or pre-revenue infrastructure, with its own cited evidence).
4. **Destructive dilution** (same strict sector-matched exception requirement).

Every `triggered` veto must cite supporting evidence.

### Step 5 — Five-sentence mirror test, validate & assess
Write exactly five distinct sentences:
1. What the business does.
2. Why it earns money.
3. What must stay true.
4. What would break the thesis.
5. What you would do if it broke.

Run the deterministic gate:

```bash
clawock entry-gate validate memory/entry-gates/<TICKER>-<YYYY-MM-DD>.json
clawock entry-gate assess   memory/entry-gates/<TICKER>-<YYYY-MM-DD>.json
```

Route according to `assess.research_verdict`:
- `pass_to_deep_research` -> proceed to `clawock-us-stock-analysis` / `clawock-hk-stock-analysis` **Mode 4 (Full Report)** (or leverage look-through for leveraged ETFs), carrying `key_variables` as the questions to answer.
- `gray_needs_evidence` -> specify in `next_evidence` the exact open question and primary source needed to resolve the gap.
- `reject` -> record the rejection and reason (note: thin sourcing alone yields Grade `C` -> `gray_needs_evidence`, never `reject`).

---

## 4. Hard limits

- A `C` information grade describes source depth, never company quality.
- A research disagreement never erases veto evidence or alters the recorded policy verdict.
- Clearing the entry gate authorizes **deep research only** — never opens a position, changes a thesis, or submits an order.
