---
name: clawock-agent-workbench
description: Complete guide to Clawock's multi-agent workbench (v0.5.3) covering portable CLI profiles and dashboard/doctor contracts, companion clawock-dsh npm plugin (Decision Mind + Workbench), and optional host-side repository modules for cross-agent shared Markdown memory (memory.py, memctl, publish.py, dreaming promotion), background multi-agent dispatch (dispatch.sh, mandate.json, quota-aware queue, person-stage questions/answers), autonomous patrol, and Pages/SEO automation.
---

# Clawock Multi-Agent Workbench (`v0.5.3`)

Beyond single-run stock analysis and `decision.json`, Clawock is a complete **multi-agent operating workbench** connecting portable Python CLI contracts with optional host-side memory, background task dispatch, patrol, and UI tooling.

**Clear boundary before you start:**
- **Portable (works anywhere with `pip install clawock`)**: all 91 CLI commands, declarative desk profiles (`clawock profile`), `clawock doctor --json`, decision ledger (`clawock record` / `audit-resettle`), `strategy-lab`, and report/dashboard builders.
- **Companion npm plugin (`clawock-dsh@0.5.3`)**: Decision Mind trace tab and Workbench UI inside DeepSeek Harness (`dsh`), plus read-only OpenClaw chat commands (`/dispatch-list`, `/dispatch-stats`).
- **Host-side operator modules (requires a `KCNyu/clawock` Git checkout on Linux)**: `ops/host/shared-memory/`, `ops/host/agent-dispatch/`, `ops/host/patrol.sh` + `ops/host/clawock-patrol/`, `ops/host/skillhub/`, `ops/pages/`, and `ops/growth/`.

---

## 1. Portable CLI workbench primitives (`pip install clawock`)

```bash
python -m pip install clawock
clawock --version                                     # expect: clawock 0.5.3
clawock doctor --workspace ./my-book --json           # workspace & ledger health contract
clawock profile examples/profiles/two-market/profile.json  # validate declarative desk profile
clawock calendar --help                               # HK/US market session checks
clawock context --help                                # inspect/verify agent context contract
clawock dashboard-build --help                        # build dashboard.json / overview.json
clawock decision-map --help                           # join decisions to contemporaneous signals
```

Declarative profiles (`examples/profiles/minimal/profile.json`, `examples/profiles/two-market/profile.json`) specify markets, timezones, enabled workflows (`brief`, `report`, `intraday`), resource paths, and delivery providers without changing Python code.

---

## 2. Host-side shared Markdown memory (`ops/host/shared-memory/`)

> Requires a `KCNyu/clawock` repository checkout. Ships the mechanism only — a fresh install starts with an empty store and never includes anyone else's notes.

One Markdown memory store shared across **Claude Code, Codex, OpenCode, DeepSeek Harness, and Antigravity**, with Git history kept outside the store (`~/.local/state/shared-memory/history.git`) and an append-only hash-chained audit ledger:

```bash
# Install skill + memory.py + memctl (+ optional systemd timers with --units)
ops/host/install_shared_memory.sh
~/.agents/skills/shared-memory/scripts/memctl init
~/.agents/skills/shared-memory/scripts/memctl doctor --deep

# Search, inspect & audit
python3 ~/.agents/skills/shared-memory/scripts/memory.py search "query terms" --limit 3 --lines 2
python3 ~/.agents/skills/shared-memory/scripts/memory.py doctor
~/.agents/skills/shared-memory/scripts/memctl verify
```

### Key memory components & guarantees
- **Frontmatter & scoped injection**: every active topic carries `scope`, `salience`, `status`, `publish` (`public|private`), and `agent`. `memory.py inject --audience direct|worker|investment-cron` enforces exclusive views under a hard byte budget.
- **Public-private projection (`publish.py`)**: workspace `MEMORY.md` is deterministically generated strictly from active `publish: public` topics (ordered `1..N`), verified by `provenance.py` so private-topic text cannot leak into public projections.
  ```bash
  python3 ops/host/shared-memory/scripts/publish.py --check-store --store ~/.shared-memory
  python3 ops/host/shared-memory/scripts/publish.py --write --store ~/.shared-memory
  ```
- **Dreaming, consolidation & retirement (`replay.py`, `retire.py`, `consolidate.py`, `ops/host/promote_dreaming.py`)**: nightly nomination & replay reports produce review queues; promotions require explicit review receipts and leave rollback paths; opt-in private retention (`memctl retention`) preserves Git recovery commits.
- **OpenClaw read-only corpus plugin (`ops/host/install_memory_corpus_plugin.sh`)**: lets an OpenClaw assistant search the coding-agent store read-only (`memory_search` with `corpus=all`), with credential redaction and session middleware gating.

---

## 3. Host-side multi-agent dispatch & patrol (`ops/host/agent-dispatch/`)

> Requires a `KCNyu/clawock` repository checkout on Linux with systemd.

Supervise independent background tasks across **Claude Code (`claude`)**, **Codex (`codex`)**, **OpenCode (`opencode`)**, **DeepSeek Harness (`dsh`)**, **Antigravity (`agy`)**, and **MiniMax Code (`mcode`)**:

```bash
# Verify host install matches repository source of truth
ops/host/install_agent_dispatch.sh --check

# Dispatch background tasks with immutable context files & idempotency keys
dispatch.sh claude --name fix-bug --timeout 1800 < prompt.md
dispatch.sh agy --name docs-pass --effort high --key docs-pass --context-file notes.md < prompt.md

# Observe, answer person-stage questions, append follow-ups, inspect results
dispatch.sh status <task-id>
dispatch.sh why <task-id>                  # dispatch, runs, waits, notices & result on one page
dispatch.sh questions                      # list tasks paused at person/review awaiting a decision
dispatch.sh answer <task-id> <choice>      # continue the same session under the same mandate
dispatch.sh append <task-id> < more.md     # queue follow-up work without interrupting
dispatch.sh result <task-id>
```

### Dispatch & patrol architecture
- **`mandate.json`**: machine-readable per-task permission contract (`gateway.restart`, `live.refresh`); violations are rejected and logged.
- **Immutable runner snapshot**: `dispatch.sh` copies `run-agent.sh` into `<task>/runner.sh` so live updates never corrupt in-flight tasks.
- **Quota-aware scheduling**: tracks provider windows (including dual independent `gemini` and `3p` quota groups for Antigravity, MiniMax Token Plan windows, Claude/Codex windows, and free-model pool audits) and waits cleanly for verified reset timestamps.
- **Autonomous code patrol (`ops/host/patrol.sh` & `ops/host/clawock-patrol/`)**: lowest-priority background audit rounds that yield to manual tasks, verify findings through a filing gate (`gate_issue.py`, `triage.py`, `patrol_intel.py`), and hand approved fixes into the PR/CI workflow.

---

## 4. DeepSeek Harness plugin (`clawock-dsh@0.5.3`)

```bash
python -m pip install clawock
dsh plugin --profile web add clawock-dsh
mkdir -p ~/.dsh/skills
cp -r ~/.dsh/profiles/web/node_modules/clawock-dsh/skills/investment-decision ~/.dsh/skills/
```

Restart the DSH web profile to load both host and client bundles together:
- **Decision Mind**: traces every real brokerage fill through `plan -> execution -> T+1 -> P&L` (read-only).
- **Workbench**: full-page view of provider quotas/balances, live agent-dispatch queues, patrol rounds, and 7-day token/cost estimates.
- **OpenClaw chat commands**: load the package directory in OpenClaw's `plugins.load.paths` for read-only `/dispatch-list` and `/dispatch-stats`.

---

## 5. Additional host & CI integrations (`ops/`)

- **Static dashboard staging (`ops/pages/`)**: `stage_site.py`, `fetch_data_plane.py`, and `prepare_pages_artifact.py` stage the public Jekyll/GitHub Pages dashboard from verified `data-plane` JSON generations.
- **SEO & repository visibility (`ops/growth/`)**: `indexnow_submit.py` (IndexNow), `crawl_visibility.py` (Google Search Console; requires `clawock[seo]` + credentials), and `repo_traffic.py` (GitHub traffic + PyPI/npm download telemetry).
- **Skill registry host extension (`ops/host/skillhub/`)**: `bash ops/host/install_skillhub_plugin.sh` injects skill-store policy cleanly into OpenClaw system context.
- **Host live sync discipline**: edit `ops/host/` sources in an isolated worktree PR, pass CI, merge to `master`, and sync installed host copies via `ops/host/refresh_live.sh` (verify with `--check`); never leave untracked host-only edits diverging from repo truth.
