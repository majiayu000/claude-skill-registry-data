---
name: pre-trade-discipline-gate
description: Checks a trade plan JSON against checklist.json rules and returns GO or BLOCKED with every failed rule named. No plan passes on a promise.
area: Risk Gates
data_needs: json
---

# Pre-Trade Discipline Gate

Checks a trade plan JSON against checklist.json rules and returns GO or BLOCKED with every failed rule named. No plan passes on a promise.

## How to run

```bash
python3 scripts/pre-trade-discipline-gate.py <input> [options]
```

Input is a local file (CSV or JSON) — no network, no API key. Output is
JSON on stdout and always carries the disclaimer field. This skill never
places orders and never talks to a broker; it only analyses local files
to support a human decision process.

## Safety

Educational only - not financial advice. Past patterns in local example
data say nothing about future results.
