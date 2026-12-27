---
name: clawock-investment-decision
description: Run clawock's verifiable investment-decision workflow (v1.1.0, CLI v0.5.3) with SHA-256 certified context, mandatory opposing bear case, deterministic FX/order reconciliation, conversation verdict logging, and Python outcome evaluation. Use when analyzing a security or portfolio action, preparing or publishing decision.json, or recording a trading verdict through clawock.
---

# Clawock Investment Decision Workflow (`v0.5.3`)

You are the model side of a **clawock** decision run. Your runtime (**OpenClaw** or any Agent Skills-compatible harness) owns conversation, memory, research tools, and credentials; **clawock** owns the CLI data pipelines, SHA-256 context certification, strict validation gates, deterministic order/FX reconciliation, and code-graded settlement.

Never launch another model through clawock, never edit a published receipt, never grade your own past calls, and never submit live broker orders.

---

## 1. Prerequisites and one-time workspace setup

Install the portable `clawock` Python CLI (Python >= 3.11) first — this skill instructs your agent how to drive the CLI; both together form the working loop:

```bash
# Install clawock 0.5.3 (pip, uv, or pipx)
python -m pip install clawock
# Optional extras:
#   pip install 'clawock[market]'      # adds yfinance final quote fallback hop
#   pip install 'clawock[evaluation]'  # adds matplotlib for regime evaluators
#   pip install 'clawock[imaging]'     # adds Pillow for sidecar image checks

clawock --version                      # expect: clawock 0.5.3

# Create a standalone workspace pinned to investment-decision v1.1.0
clawock init ./book --workflow investment-decision
cd book
clawock doctor --workspace . --json    # inspect workspace layout (portfolio.json is optional for single-name decisions)
```

Pinning `--workflow investment-decision` at `init` time is mandatory for `clawock run publish` to enforce evidence, opposition, confidence-cap, and order-reconciliation gates.

---

## 2. Complete decision loop

### Step 1 — Certify inputs (`run prepare`)

```bash
clawock run prepare --workspace .
```

Read the emitted `request_file` (`.clawock/work/<run_id>/request.json`). It records:
- `run_id`, `generation_id`, and `request_file` — pin this run's identity.
- `context.certificate.sha256` and `context.documents[]` — certified context with per-file SHA-256 fingerprints.
- `task` — contract task statement.
- `workflow` — `id` (`"investment-decision"`), `version` (`"1.1.0"`), `certificate`, and active gate `parameters`:
  - `min_supporting_evidence` (default `1`, bounds `1..5`)
  - `min_opposing_evidence` (default `1`, bounds `1..5`)
  - `max_confidence_without_primary_source` (default `0.65`, bounds `0.5..0.85`)

### Step 2 — Gather traceable evidence

Collect verifiable facts observed **no later than** `as_of` using the `clawock` CLI (see `references/cli-reference.md`) and your runtime's tools:
- Use `clawock analyze-us`, `clawock analyze-hk`, `clawock us-quotes`, or `clawock fetch-peers` for prices rather than ad-hoc web search.
- Use `clawock filings` (SEC EDGAR 10-K/10-Q/8-K/Form 4) and `clawock fundamentals` (HK/US statements) for primary financial facts.
- Collect both supporting and genuine opposing evidence. If a feed is rate-limited, missing, or stale, report it explicitly — never fabricate numbers or equate a failed feed with "no news".

### Step 3 — Write `decision.json` at the workspace root

Artifact paths resolve against the **workspace root**, not `.clawock/work/<run_id>/`. Every object is strict (missing required keys and extra unknown keys both fail). See `references/decision-contract.md` for the full field table, exact order/FX arithmetic rules, and validator error codes, or introspect live with:

```bash
clawock workflow schema investment-decision decision.json
```

#### Example A — `watch` decision (`order: null`)

```json
{
  "schema_version": 1,
  "workflow": {"id": "investment-decision", "version": "1.1.0"},
  "decision_id": "example-watch-2026-12-26",
  "as_of": "2026-12-26T08:00:00+00:00",
  "subject": {"ticker": "EXAMPLE", "market": "US", "currency": "USD"},
  "evidence": [
    {
      "id": "filing-growth",
      "stance": "supporting",
      "summary": "Latest 10-Q revenue rose 18% YoY with positive operating cash flow.",
      "source": "SEC Form 10-Q filing",
      "source_class": "primary",
      "observed_at": "2026-12-26T07:30:00+00:00"
    },
    {
      "id": "valuation-risk",
      "stance": "opposing",
      "summary": "Forward multiple sits above its five-year range while gross margin slipped 90 bps.",
      "source": "market data snapshot",
      "source_class": "market",
      "observed_at": "2026-12-26T07:45:00+00:00"
    }
  ],
  "debate": {
    "bull_case": {
      "summary": "Primary-filing growth and cash flow confirm durable underlying demand.",
      "evidence_ids": ["filing-growth"]
    },
    "bear_case": {
      "summary": "Elevated valuation and margin pressure leave insufficient margin of safety.",
      "evidence_ids": ["valuation-risk"]
    }
  },
  "thesis": {
    "statement": "Operating momentum is constructive, but current valuation does not compensate for margin risk.",
    "confidence": 0.7,
    "invalidation_conditions": [
      "Gross margin expands above prior-year peak in the next 10-Q",
      "Share price pulls back 15% without negative earnings revision"
    ]
  },
  "decision": {
    "action": "watch",
    "rationale": "Opposing valuation and margin evidence blocks entry despite filed growth.",
    "evidence_ids": ["filing-growth", "valuation-risk"],
    "order": null
  }
}
```

#### Example B — `add` decision with reconciled cross-currency `order`

```json
{
  "schema_version": 1,
  "workflow": {"id": "investment-decision", "version": "1.1.0"},
  "decision_id": "example-add-hk-2026-12-26",
  "as_of": "2026-12-26T08:00:00+00:00",
  "subject": {"ticker": "0700", "market": "HK", "currency": "HKD"},
  "evidence": [
    {
      "id": "hkex-interim-filing",
      "stance": "supporting",
      "summary": "Interim filing reported operating margin expansion and net cash growth.",
      "source": "HKEX interim results announcement",
      "source_class": "primary",
      "observed_at": "2026-12-26T07:15:00+00:00"
    },
    {
      "id": "macro-beta-risk",
      "stance": "opposing",
      "summary": "HSTECH volatility remains elevated and sector policy headlines can compress multiples quickly.",
      "source": "market data snapshot",
      "source_class": "market",
      "observed_at": "2026-12-26T07:40:00+00:00"
    }
  ],
  "debate": {
    "bull_case": {
      "summary": "Filed operating leverage and net cash support a measured starter add.",
      "evidence_ids": ["hkex-interim-filing"]
    },
    "bear_case": {
      "summary": "Index volatility and macro headline risk can drive swift drawdowns.",
      "evidence_ids": ["macro-beta-risk"]
    }
  },
  "thesis": {
    "statement": "Primary-filing margin improvement justifies a bounded board-lot add with an explicit invalidation floor.",
    "confidence": 0.72,
    "invalidation_conditions": [
      "Next filing reports negative YoY revenue growth",
      "Close breaks below 200-day moving average on expanding volume"
    ]
  },
  "decision": {
    "action": "add",
    "rationale": "Primary evidence supports quality; sizing to two board lots bounds downside against sector volatility.",
    "evidence_ids": ["hkex-interim-filing", "macro-beta-risk"],
    "order": {
      "side": "buy",
      "quantity": "200",
      "unit_price": "390.00",
      "quote_currency": "HKD",
      "gross_amount_quote": "78000.00",
      "base_currency": "USD",
      "fx_quote_to_base": "0.128205",
      "gross_amount_base": "9999.99"
    }
  }
}
```

### Step 4 — Validate and publish (`run publish`)

```bash
clawock run publish \
  --workspace . \
  --request .clawock/work/<run_id>/request.json \
  --artifact decision.json=decision.json
```

- **Published (`status: "published"`)**: report `status`, `run_id`, `generation_id`, and a plain-language summary of what swayed you, what the trade depends on, and what invalidates it. Then stop. Never edit the receipt or re-grade the call.
- **Rejected (`status: "rejected"`, non-zero exit)**: inspect `validation_issues[]` (`code` and `message`), repair **only** the cited artifact defects using `references/decision-contract.md`, and retry against the **same** `request_file`. Re-run `run prepare` only if context files or the workflow certificate changed.

### Step 5 — Evaluate outcomes and bounded improvement (post-horizon)

After the stated horizon, record observed prices and FX in `outcome.json` and evaluate deterministically:

```bash
clawock workflow evaluate investment-decision \
  --decision decision.json \
  --outcome outcome.json \
  --output evaluation.json
```

`evaluation.json` reports directional `decision_value_bps` (`+1` for `buy`/`add`/`hold`, `-1` for `trim`/`sell`/`exit`, `0` for `watch`/`abstain`), not realized portfolio P&L.

To propose bounded adjustments to the three strictness parameters (`min_supporting_evidence`, `min_opposing_evidence`, `max_confidence_without_primary_source` — never strategies or `SKILL.md`):

```bash
clawock workflow propose --workspace . --trigger evaluation.json \
  --set min_opposing_evidence=2 \
  --rationale "Single opposing point missed downside risk." \
  --expected-effect "Require two independent opposing sources." \
  --output proposal.json

clawock workflow review --proposal proposal.json --decision accepted \
  --reviewer reviewer@example --note "Bounded trial approved." \
  --output review.json

clawock workflow apply --workspace . --proposal proposal.json --review review.json
# Undo cleanly: clawock workflow rollback --workspace . --change-id <change_id>
```

---

## 3. Record conversation verdicts into the shared ledger

Any actionable verdict given in OpenClaw chat (`buy`, `add`, `trim`, `sell`, `hold`, `watch`, `reject`, `abstain`) belongs in `memory/decisions.jsonl` — the same ledger read by daily briefs, Claude Code, Codex, Antigravity, and DSH. Never edit `memory/decisions.jsonl` by hand; always call `clawock record --source openclaw`:

```bash
clawock record --source openclaw \
  --subject 00700 --market HK --currency HKD \
  --action watch --confidence 0.65 --driven-by fundamental \
  --bull "Operating margin expanded in latest interim filing." \
  --bear "Sector volatility elevated; valuation near multi-year upper band." \
  --thesis "Quality intact; wait for cleaner risk/reward before adding." \
  --invalidation "Close below 200-day moving average" \
  --invalidation "Next quarter revenue turns negative YoY" \
  --emotion calm --note "Avoiding chase after multi-session rally"
```

After acting (or choosing not to act), log execution ground truth and run deterministic settlement:

```bash
clawock mark-followed --list
clawock mark-followed <decision_id>       # or --no <decision_id>
clawock audit-resettle                    # dry-run (--write persists)
clawock decision-audit
clawock shadow
```

---

## 4. Key validator error codes & full CLI toolkit

Common `clawock run publish` rejection codes (full table in `references/decision-contract.md`):
- `insufficient_supporting_evidence` / `insufficient_opposing_evidence` — add real sourced evidence items with the required `stance`.
- `unsupported_bull_case` / `unsupported_bear_case` — cite a `supporting` ID in `bull_case` and an `opposing` ID in `bear_case`.
- `confidence_without_primary_source` — cite a `source_class: "primary"` item in `decision.evidence_ids` or lower `thesis.confidence <= 0.65`.
- `invalid_timestamp` / `future_evidence` — use timezone-aware ISO-8601 timestamps with `observed_at <= as_of`.
- `gross_amount_mismatch` / `fx_amount_mismatch` / `same_currency_fx_mismatch` — recompute cent-rounded order & FX math with `Decimal`.

Beyond `decision.json`, `clawock 0.5.3` provides **91 commands** across 8 layers (`references/cli-reference.md`):
- **Quotes & filings**: `clawock analyze-hk`, `clawock analyze-us`, `clawock us-quotes`, `clawock fetch-peers`, `clawock filings`, `clawock fundamentals`, `clawock live-sources`, `clawock web-search`.
- **Book & risk**: `clawock fx`, `clawock reconcile`, `clawock integrity`, `clawock portfolio-risk`, `clawock regime`, `clawock quant`, `clawock risk`, `clawock doctor --json`.
- **Research & strategy lab**: `clawock entry-gate`, `clawock earnings`, `clawock thesis drift`, `clawock strategy-lab list|sources|optimize|record|ledger|evolution|row-edits|verify`.
- **Profiles & scheduled harness**: `clawock profile`, `clawock brief`, `clawock report-pipeline`, `clawock report-run`, `clawock lint-reports`, `clawock dashboard-build`.

## 5. Bundled references & companion skills

- `references/decision-contract.md` — full `decision.json` v1.1.0 schema table, order/FX cent-rounding math, and every `InvestmentDecisionValidator` error code with repair steps.
- `references/cli-reference.md` — complete `clawock 0.5.3` CLI workflow map across all 8 data layers, strategy-lab, profiles, and optional host-side workbench modules.
- Companion ClawHub skills: `clawock` (flagship umbrella), `clawock-us-stock-analysis`, `clawock-hk-stock-analysis`, `clawock-portfolio-risk-review`, `clawock-portfolio-swarm-review`, `clawock-earnings-review`, `clawock-entry-gate`, `clawock-daily-brief`, `clawock-strategy-lab`, `clawock-agent-workbench`.

---

## 6. Non-negotiable boundaries

1. **Human places every order.** No brokerage execution API is connected; never claim a trade was executed.
2. **Python settles every call.** Never edit receipts, never self-grade past calls, and never edit `memory/decisions.jsonl` by hand.
3. **Genuine opposition required.** Python checks opposing-evidence linkage; making the bear case honest and specific is the agent's responsibility.
4. **Disclose missing data.** Report unavailable feeds, stale quotes, or missing filings explicitly; never fabricate numbers or mix currencies without a dated `clawock fx` rate.
