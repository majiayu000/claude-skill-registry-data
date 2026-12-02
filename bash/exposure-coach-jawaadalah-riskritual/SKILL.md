---
name: exposure-coach
description: Turns breadth and drawdown numbers into an exposure posture (FULL / CAUTIOUS / REDUCE_ONLY / NO_NEW_RISK) with a maximum exposure cap, for human review - never an order.
area: Market Regime
data_needs: json
---

# Exposure Coach

Turns breadth and drawdown numbers into an exposure posture (FULL / CAUTIOUS / REDUCE_ONLY / NO_NEW_RISK) with a maximum exposure cap, for human review - never an order.

## How to run

```bash
python3 scripts/exposure-coach.py <input> [options]
```

Input is a local file (CSV or JSON) — no network, no API key. Output is
JSON on stdout and always carries the disclaimer field. This skill never
places orders and never talks to a broker; it only analyses local files
to support a human decision process.

## Safety

Educational only - not financial advice. Past patterns in local example
data say nothing about future results.
