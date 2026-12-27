---
name: clawock
description: Complete Clawock (v0.5.3) investment-decision engine, Python CLI (91 commands across 8 data layers), portable stock/portfolio/earnings/entry-gate/strategy-lab workflows, and multi-agent workbench guide. Use when installing clawock, analyzing HK/US equities, running certified bull-vs-bear decisions, auditing portfolio risk/FX, evaluating strategy plugins, or setting up shared memory and multi-agent dispatch.
---

# Clawock — Portable Investment Decision Engine, CLI & Agent Workbench (`v0.5.3`)

**AI argues. Code settles. Even the losses stay on the page.**

Clawock separates **LLM reasoning** from **deterministic accounting, risk gates, and settlement**. Your agent runtime (OpenClaw, Claude Code, Codex, Antigravity, DeepSeek Harness, or any CLI) keeps its own model, memory, tools, and credentials; Clawock provides the Python CLI (`clawock 0.5.3`), SHA-256 context certification, mandatory bull-vs-bear evidence gates, FX/money reconciliation, strategy walk-forward lab, and code-graded settlement.

**Boundary:** Clawock never calls an LLM on its own, never grades its own past calls, and **never submits brokerage orders** — you place every trade yourself.

---

## 1. Install the Clawock CLI first

This skill is the operational guide; the `clawock` Python package provides the executable commands. Both together give you the full capability:

```bash
# Requires Python >= 3.11 (pip, uv, or pipx)
python -m pip install clawock

# Optional extras:
#   pip install 'clawock[market]'      # adds yfinance final quote fallback hop
#   pip install 'clawock[evaluation]'  # adds matplotlib for regime evaluators
#   pip install 'clawock[imaging]'     # adds Pillow for sidecar image validation

clawock --version                      # expect: clawock 0.5.3
clawock --help                         # 79 CLI subcommands (+ 12 standalone clawock-* scripts)
```

---

## 2. First five-minute workflow (zero API keys required)

Create a workflow-pinned workspace, certify inputs, produce a bull-vs-bear `decision.json`, and let Python enforce the gates:

```bash
clawock workflow install investment-decision --workspace ./my-book
clawock init ./my-book --workflow investment-decision
cd my-book

# 1) Certify context documents with SHA-256 and emit request.json
clawock run prepare --workspace .

# 2) Inspect the strict decision.json schema (or copy the installed example to test)
clawock workflow schema investment-decision decision.json
cp .agents/skills/investment-decision/assets/decision.example.json decision.json

# 3) Validate gates & publish a generation-pinned receipt
clawock run publish \
  --workspace . \
  --request .clawock/work/<run_id>/request.json \
  --artifact decision.json=decision.json
```

Remove the opposing evidence from `decision.json` and `clawock run publish` exits non-zero (`status: "rejected"`) naming `insufficient_opposing_evidence` and `unsupported_bear_case`. Fix only the cited defects and retry against the **same** `request.json`.

See `references/decision-contract.md` for the full schema, order/FX cent-rounding math, all validator error codes, and the post-horizon `workflow evaluate` -> `propose` -> `review` -> `apply` -> `rollback` loop.

---

## 3. Full capability map (what you can run right now)

### Portable CLI capabilities (`pip install clawock`, standalone anywhere)

| Scenario | Core commands | Companion ClawHub skill |
|---|---|---|
| **Certified decision workflow** | `init --workflow`, `run prepare`, `run publish`, `workflow schema\|evaluate\|propose\|review\|apply\|rollback` | `clawock-investment-decision` |
| **US equity analysis** | `analyze-us`, `us-quotes`, `filings` (SEC EDGAR 10-K/10-Q/8-K/Form 4/13F), `fundamentals`, `web-search`, `catalysts`, `sentiment` | `clawock-us-stock-analysis` |
| **HK equity analysis** | `analyze-hk` (Tencent + Eastmoney dual-source -> stooq -> yfinance), `fundamentals`, `em-news`, `live-sources`, `web-search` | `clawock-hk-stock-analysis` |
| **Single-pass portfolio risk** | `fx`, `reconcile`, `integrity`, `portfolio-risk`, `regime`, `quant`, `t0`, `risk`, `doctor --json` | `clawock-portfolio-risk-review` |
| **Multi-role swarm review** | `analyze-us`, `analyze-hk`, `portfolio-risk`, `regime`, `quant`, `decision-audit` | `clawock-portfolio-swarm-review` |
| **Primary-source earnings review** | `filings`, `fundamentals`, `earnings validate\|review\|promises\|thesis-evidence`, `thesis drift`, `provenance` | `clawock-earnings-review` |
| **Pre-investment screening gate** | `fetch-peers`, `entry-gate validate\|assess`, `discover-stocks`, `research-inbox` | `clawock-entry-gate` |
| **Pre-open brief & session reports** | `brief preflight\|postflight`, `tool decision_packet_summary\|decision_packet_query\|context_bundle`, `report-pipeline`, `report-run`, `lint-reports` | `clawock-daily-brief` |
| **Strategy plugins & walk-forward lab** | `strategy-lab list\|sources\|optimize\|record\|ledger\|evolution\|row-edits\|verify\|intraday-study\|intraday-replay`, `evaluate-*-regime`, `validate-regime-dial`, `signal-panel` | `clawock-strategy-lab` |
| **Conversation ledger & code settlement** | `record`, `mark-followed`, `audit-resettle`, `decision-audit`, `shadow`, `scorecard-provenance --check` | `clawock-investment-decision` |
| **Declarative desk profiles & dashboard** | `profile`, `calendar`, `dashboard-build`, `decision-map`, `evidence`, `validate-sidecar` | `clawock-agent-workbench` |

See `references/cli-commands.md` for copy-paste examples and expected outputs across all 8 information layers.

### Optional host-side workbench modules (from the `KCNyu/clawock` repository)

These modules require a `KCNyu/clawock` git checkout on a persistent machine (or the companion npm plugin) and are **not** bundled in the PyPI wheel:

- **Shared Markdown memory across coding agents (`ops/host/shared-memory/`)**: `memory.py` + `memctl` share verified notes across Claude Code, Codex, OpenCode, DSH, and Antigravity with Git audit history, credential redaction, `publish.py` public/private projection to `MEMORY.md`, dreaming promotion gates, and an OpenClaw read-only corpus plugin.
- **Multi-agent background dispatch & patrol (`ops/host/agent-dispatch/`, `ops/host/patrol.sh`)**: `dispatch.sh` supervises background tasks across `claude`, `codex`, `opencode`, `dsh`, `agy`, and `mcode` with `mandate.json` permission gates, quota-aware scheduling, `--context-file` manifests, person-stage `questions`/`answer`, and autonomous code patrol (`clawock-patrol`).
- **DeepSeek Harness UI plugin (`clawock-dsh@0.5.3` on npm)**: `dsh plugin --profile web add clawock-dsh` adds the read-only **Decision Mind** trade-to-plan trace tab and the **Workbench** queue/quota UI (plus `/dispatch-list` and `/dispatch-stats` chat commands).
- **Static dashboard staging & SEO/growth (`ops/pages/`, `ops/growth/`)**: `stage_site.py`, `indexnow_submit.py`, `crawl_visibility.py`, `repo_traffic.py`, and `ops/host/skillhub/`.

See `references/workbench-host.md` or install the `clawock-agent-workbench` skill for detailed host-side setup.

---

## 4. Non-negotiable rules for any agent using Clawock

1. **Human executes orders.** Never place live trades or claim an order was filled without human confirmation (`clawock mark-followed`).
2. **Code settles and reconciles.** Never edit `memory/decisions.jsonl` by hand (always use `clawock record`), never edit published receipts, and never self-grade past calls (`clawock audit-resettle` / `clawock workflow evaluate`).
3. **Never fabricate prices, FX, or filings.** Use the `clawock` quote/filing pipelines first; disclose failed, rate-limited, or missing sources explicitly.
4. **Separate currencies.** Never add HKD and USD nominally without an explicit dated `clawock fx` conversion rate.
5. **Keep credentials and personal ledgers private.** API keys (Finnhub, Polygon, Tavily, DeepSeek, etc.) and real `portfolio.json` files stay local to your workspace.

---

## 5. Bundled references

- `references/cli-commands.md` — full `clawock 0.5.3` CLI command & scenario reference.
- `references/decision-contract.md` — `decision.json` v1.1.0 schema, FX/order arithmetic, validator error codes, and bounded improvement commands.
- `references/workbench-host.md` — host-side shared memory, multi-agent dispatch, patrol, `clawock-dsh`, profiles, and Pages/growth integration.
