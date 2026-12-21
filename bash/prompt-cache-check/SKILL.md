---
name: prompt-cache-check
description: Measure prompt-cache hit rates, request latency, and estimated API cost when reusing shared input context across distinct questions. Powered by Lainholic/prompt-cache-check (offline demo + live DeepSeek runner). Use when auditing LLM prompt caching efficiency or verifying prefix reuse.
---

# prompt-cache-check (Prompt Cache Hit & Cost Auditor)

A lightweight agent skill wrapper for [**Lainholic/prompt-cache-check**](https://github.com/Lainholic/prompt-cache-check) — a zero-dependency Python 3.10+ CLI that measures how many input tokens an LLM API actually reuses from prompt cache when keeping a shared prefix constant and varying the trailing question.

## Companion Repository
- **Repository**: https://github.com/Lainholic/prompt-cache-check
- **Live Verification Record**: DeepSeek Flash 6/6 calls (`repeat_input_hit_pct` ~99.26%, `overall_input_hit_pct` ~82.72%).

## Workflow (Agent Procedure)

### Step 1: Run Offline Demo First (Zero API Cost)
- Verify the script and JSON output format locally without spending credits:
  ```bash
  python scripts/cache_check.py demo
  ```
- Inspect `summary.repeat_input_hit_pct`, `summary.overall_input_hit_pct`, and `estimated_cost.usd`.

### Step 2: Run Live Cache Audit (With Explicit User Approval)
- Require `DEEPSEEK_API_KEY` in the environment (never hardcode or print keys).
- Confirm with the user before sending billable API requests:
  ```bash
  python scripts/cache_check.py deepseek --common shared.txt --tasks tasks.json --delay 10
  ```
- Pass `--usd-per-million HIT MISS OUTPUT` with current provider rates to compute cost estimates.

### Step 3: Interpret & Report Honestly
- Note that short prefixes may report 0% cache hits depending on provider minimum-token cache thresholds.
- Always report (1) prefix size, (2) repeat vs. overall cache hit %, (3) estimated cost, and (4) whether the run was offline demo or live billable API.
