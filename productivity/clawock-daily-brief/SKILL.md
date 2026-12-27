---
name: clawock-daily-brief
description: Pre-open daily brief and scheduled market-report workflow powered by the clawock CLI (v0.5.3). Covers clawock brief preflight/postflight, bounded context tools (decision_packet_summary, decision_packet_query, context_bundle), 3-channel plan validation (FACT/FEAS/AUTH/STRAT), technical setups, clawock report-pipeline, clawock report-run, and clawock lint-reports. Research and structured planning only; human executes all orders.
---

# Clawock Daily Brief & Scheduled Report Harness (`v0.5.3`)

A deterministic pre-open brief and scheduled market-report harness where **Python collects, reconciles, certifies, validates, and renders**, while **the model only synthesizes judgment, opposing arguments, and structured plan JSON**.

---

## 1. Prerequisites

```bash
python -m pip install clawock
clawock --version                      # expect: clawock 0.5.3

# Inspect available harness entrypoints
clawock brief --help                   # preflight, postflight
clawock report --help                  # preflight, postflight
clawock intraday --help                # preflight, postflight
clawock report-pipeline --help         # unified prepare / submit for brief, report, intraday
clawock report-run --help              # single scheduled report runner (prepare -> writer -> bind -> submit)
clawock tool --list                    # machine-readable context tool registry (24 KiB query budget)
clawock lint-reports                   # AST + golden presentation linter
```

> **Portable vs host-side note:** All CLI commands above ship in `pip install clawock`. Automated cron scheduling (`config/cron-schedules.json`), delivery tokens (WeChat/Telegram), and watchdog timers (`clawock-brief-watchdog`, `clawock-report-watchdog`, `clawock-intraday-watchdog`) are configured separately on the operator's host.

---

## 2. Harness separation of powers

```text
clawock brief preflight          LLM / Agent runtime          clawock brief postflight
(deterministic + idempotent) --> (reads typed summary,   -->  (validates 3 channels,
 quotes, FX, HHI, EDGAR,          writes plan/judgment/        renders report & cards,
 snapshots, typed packet)         insights JSON only)          commits & publishes)
```

Why this boundary is enforced:
- Python never forgets a daily portfolio snapshot, FX rate, concentration calculation, or prior-day settlement retrospective.
- The model never writes layout formatting or invents prices; every numeric field comes from the certified generation (`generation_id`).
- **One daily plan per market and ticker**: competing strategies must be reconciled before publication so session reports, intraday checks, and the dashboard read one unified plan view.

---

## 3. Six-step daily brief workflow

### Step 1 — Run deterministic preflight
```bash
clawock brief preflight
# Or via unified pipeline:
clawock report-pipeline brief prepare --json
```

Preflight checks the market calendar (`market_closed` -> stop cleanly), refreshes US and HK quotes through ordered fallback chains, fetches USD/HKD FX, archives the daily portfolio snapshot, computes HHI / Top-2 concentration per leg, pulls SEC EDGAR filings for non-leveraged US holdings, computes retrospective settlement/calibration, and emits:
- `memory/.tmp/brief-context-<date>.json` — full audit context (for postflight verification; **do not dump the whole file into model context**).
- `memory/.tmp/brief-context-<date>/manifest.json` + `core.json` + feature bundles — generation-pinned (`generation_id`) model boundary.

**Price-failure gate:** if US or HK quote refresh fails, preflight exits non-zero and writes a `price_refresh_failed` generation — stop immediately, do not write a plan, and do not call postflight until quotes recover.

### Step 2 — Read the typed packet summary & lazy-load slices
Use `clawock tool` (enforcing the 24 KiB budget and verifying `manifest.json` hash + `generation_id`):

```bash
# Always read summary first (sole persistent fact input)
clawock tool decision_packet_summary \
  --arg manifest=memory/.tmp/brief-context-$(date +%Y-%m-%d)/manifest.json

# Query one ticker & section on demand
# Sections: facts, technical, thesis, execution, quant, sentiment, history, information, evidence, risk, status, constraints
clawock tool decision_packet_query \
  --arg manifest=memory/.tmp/brief-context-$(date +%Y-%m-%d)/manifest.json \
  --arg ticker=00700 --arg section=technical

# Deep-drill audit bundles only when required (risk_detail, research, evidence, market, calibration)
clawock tool context_bundle \
  --arg manifest=memory/.tmp/brief-context-$(date +%Y-%m-%d)/manifest.json \
  --arg bundle=risk_detail
```

If any bundle's `_meta.generation_id` disagrees with `manifest.json`, stop immediately — never mix facts from two different preflight generations.

### Step 3 — Understand the 3-channel plan review
Every authored decision in `plan.json` is audited on three separate channels:

| Channel | Examples | Outcome |
|---|---|---|
| **Facts (`FACT_*`)** | Non-existent event ID, fabricated price, future timestamp | **Rejected** — must repair |
| **Feasibility & authority (`FEAS_*` / `AUTH_*`)** | Exceeds cash/shares, non-board-lot HK size, duplicate open add, open hard-stop breach violation | **Rejected** for that action |
| **Strategy objection (`STRAT_*`)** | Custom entry outside registered technical playbooks, trim without escalated event, larger tranche than reference policy | **Allowed with objection** — recorded transparently beside the decision so it is evaluated on its own hypothesis |

### Step 4 — Reference technical playbooks & execution rules
Registered playbooks (used as comparison references; custom entries remain legal inside `open_actions` when paired with an explicit `hypothesis` and `invalidation_price`):
- `trend_pullback`: uptrend intact, intraday touch and reclaim of MA20, bullish close above prior close; small starter tranche.
- `confirmed_breakout`: close above prior 20-day high with positive 1M momentum and intact trailing stop.
- `oversold_reclaim`: prior RSI <= 35 and 20d z <= -1, reclaiming prior day's high; single small tranche with 5-day low invalidation.
- **Not setups**: being underwater, below cost basis, green today, or a generic headline never justify averaging down by themselves.
- **Execution constraints**: HK adds must use verified whole `lot_size` multiples; US adds use integer shares; leveraged 2x/3x ETFs never use mean-reversion averaging down.

### Step 5 — Author structured drafts (plan, judgment, insights)
Run multi-role synthesis (4 analysts -> bull vs bear -> 3 risk voices + judge), write the structured JSON drafts (`plan`, `judgment`, `insights`), and preserve explicit `invalidation` conditions and `contested` flags. Keep HKD and USD separate and quote exact packet values.

### Step 6 — Validate, render & publish (`postflight` / `submit`)
```bash
clawock brief postflight
# Or via unified pipeline:
clawock report-pipeline brief submit --context-id <context_id> --json
```

- `pass` / `warn` with `commit_ok: true` is **terminal** — stop immediately; never re-run postflight to chase cosmetic warnings or manually re-send delivery cards.
- `fail` — repair **only** the named blocking `issues` (or submit a targeted `--patch-file` on the same `context_id`) and retry once.

---

## 4. Scheduled market reports & intraday slots

For open/mid/pm/close market reports and intraday check-ins:

```bash
# Market report pipeline (prepare -> author prose -> postflight with same context_id)
clawock report preflight --market hk --phase open
clawock report postflight --market hk --phase open --context-id <context_id> --text-file prose.md

# Unified single-command scheduled report runner (prepare -> optional research -> writer -> evidence bind -> submit)
clawock report-run --help

# Intraday check-in
clawock intraday preflight --market us
clawock intraday postflight --market us --context-id <context_id> --text-file intraday.md

# Lint report presentation contracts
clawock lint-reports
```

---

## 5. Boundaries

- **Human places every order.** Plans, cards, and conditional intraday suggestions never execute trades.
- **Exit codes matter in automation:** never swallow `preflight` or `postflight` exit codes with `|| true` in scheduled runners.
- **Disclose missing feeds:** degraded news, missing filings, or stale quotes must be reported as unavailable, never as "no news".
