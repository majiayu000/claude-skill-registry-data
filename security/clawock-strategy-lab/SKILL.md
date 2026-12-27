---
name: clawock-strategy-lab
description: Strategy plugin composition, declared SIGNAL_SOURCE contracts, and walk-forward out-of-sample parameter evaluation powered by clawock strategy-lab (v0.5.3). Covers list, sources, optimize, record, ledger, evolution, row-edits, verify, intraday-study, intraday-replay, and external plugin authoring. Research and evaluation only; zero live trading permission.
---

# Clawock Strategy Lab & Plugin System (`v0.5.3`)

**Everything that computes is a plugin; what a result may do is not.**

Clawock mounts quantitative indicators and research strategies from a declarative JSON composition (`config/strategy-plugins.json`) and evaluates candidate parameter grids walk-forward over adjusted daily bars or five-minute sessions. **Settlement, the decision ledger, and risk guardrails have no plugin socket** — no strategy plugin can grade its own call, pick a kinder reference price, or grant itself live permission.

---

## 1. Prerequisites

```bash
python -m pip install clawock
# Optional: pip install 'clawock[evaluation]' for matplotlib regime backtest charts
clawock --version                      # expect: clawock 0.5.3
clawock strategy-lab --help
```

> **Security note:** Strategy plugins import Python modules and execute with your local user permissions (not inside a sandbox). Register and run only modules you trust.

---

## 2. Inspecting mounted plugins & declared signal sources

Every strategy or signal source marked `"signal_source": true` must declare a valid `SIGNAL_SOURCE` contract specifying its inputs, output units, observation windows, and missing-data policy (`serves_stale: False` — missing data must return `None`, never recycle yesterday's value or fabricate `0`).

```bash
# List mounted plugins, active services, and any missing dependencies
clawock strategy-lab list

# Inspect every mounted signal source's inputs, outputs, units, windows & missing-data policy
clawock strategy-lab sources

# Inspect a standalone external plugin config (e.g. examples/strategy-plugin/)
PYTHONPATH=examples/strategy-plugin \
  clawock strategy-lab --config examples/strategy-plugin/strategy-plugins.example.json list
PYTHONPATH=examples/strategy-plugin \
  clawock strategy-lab --config examples/strategy-plugin/strategy-plugins.example.json sources
```

Fault isolation: if one plugin fails to import or configure, only tasks depending on that plugin stop (naming the exact plugin); unrelated rows continue running.

---

## 3. Walk-forward parameter search & governance loop

```bash
# 1) Walk-forward parameter search over a strategy's declared search space (dry run without writing ledger)
clawock strategy-lab optimize rsi --no-ledger

# 2) Run optimization across all mounted research strategies, record every verdict, register cleared candidates
clawock strategy-lab record

# 3) Inspect verdict ledger (yield per strategy + alternate gates beside primary gate)
clawock strategy-lab ledger

# 4) Inspect one strategy's full evolution (each run, registration & prospective post-registration score)
clawock strategy-lab evolution rsi

# 5) Inspect proposed configuration row edits (human review required; live_permission is always false)
clawock strategy-lab row-edits

# 6) Verify ledger & registrations against hard lab boundary invariants
clawock strategy-lab verify
```

### How a candidate earns registration (enforced in Python)
1. **Declared grid only**: every tested parameter combination is counted so lucky cherry-picking cannot hide behind multiple testing.
2. **Primary statistical & data gate**: minimum untuned sessions (floor `60`), out-of-sample rank IC beating both chance and the current control beyond noise, low overfitting probability, and confirmed **adjusted-price** coverage. Configuration may tighten gates, never loosen them below the code floor.
3. **Second opinions may block, never override**: e.g., net-of-cost lift checks can veto a passing candidate, but cannot pass one rejected by the primary gate.
4. **Prospective proving period**: a cleared candidate is registered and scored strictly on **future sessions** that occurred *after* registration (`>= 60` prospective sessions before a row edit is proposed).
5. **Reversible release & rollback**: reviewed input-release rules govern any automated score adoption (currently restricted to explicitly enabled strategies) and revert to control if post-adoption net lift's 95% CI falls below zero.

---

## 4. Intraday research & regime backtest evaluators

```bash
# Intraday research study (bounded net chronological folds; live_permission: false)
clawock strategy-lab intraday-study --help

# Five-minute session replay with sized net costs (research only)
clawock strategy-lab intraday-replay --help

# Cross-sectional scoring of registered signal sources
clawock signal-panel --help

# Regime & method evaluators
clawock evaluate-hstech-regime --help
clawock evaluate-us-leverage --help
clawock evaluate-combined-regime --help
clawock validate-regime-dial --help
clawock validate-regime-hmm --help
clawock evaluate-methods --help
clawock evaluate-add-alpha --help
clawock evaluate-add-shapes --help
```

---

## 5. Writing an external strategy plugin

To add your own research strategy outside the clawock repository:
1. Create an importable Python module implementing `SIGNAL_SOURCE` (inputs, outputs, units, window, `serves_stale: False`), strict parameter validation, and `score(bars, params)` returning a finite float or `None` when bars are short/missing/non-positive (the evaluator only passes history up to the signal session — never future bars).
2. Add a row pointing to your module in `<workspace>/config/strategy-plugins.json` alongside `strategies`, `bars`, `costs`, and `optimizer`.
3. Verify with `clawock strategy-lab list`, `clawock strategy-lab sources`, and `clawock strategy-lab optimize <your-id> --no-ledger`.

Reference template in the repository: `examples/strategy-plugin/` (`ma_crossover.py` + `strategy-plugins.example.json`).

---

## 6. Hard boundaries

- Every optimizer proposal, registration, and proposed row edit carries **`live_permission: false`**.
- `clawock strategy-lab` never modifies `portfolio.json`, never edits live strategy configuration on its own, never submits orders, and never rewrites historical settlement outcomes.
