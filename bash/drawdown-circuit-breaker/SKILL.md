---
name: drawdown-circuit-breaker
description: Reads a local equity-curve CSV and returns a deterministic GO / HOLD / STOP gate state from the current drawdown, with the reason written out.
area: Risk Gates
data_needs: csv
---

# Drawdown Circuit Breaker

Reads a local equity-curve CSV and returns a deterministic GO / HOLD / STOP gate state from the current drawdown, with the reason written out.

## How to run

```bash
python3 scripts/drawdown-circuit-breaker.py <input> [options]
```

Input is a local file (CSV or JSON) — no network, no API key. Output is
JSON on stdout and always carries the disclaimer field. This skill never
places orders and never talks to a broker; it only analyses local files
to support a human decision process.

## Safety

Educational only - not financial advice. Past patterns in local example
data say nothing about future results.
