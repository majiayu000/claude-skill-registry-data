---
name: visualize
description: Show results as markdown tables and short series summaries the person can read at a glance.
---

# Visualize

Use this when a result is easier to read as a table or a picture than as prose.

1. Read the numbers first: `vth runs show <id> --json`, `vth runs series <id> --json` or
   `vth runs compare <id> <other> --json`.
2. Put the comparison in a markdown table: one row per run or alpha, the metrics as columns, the
   best value of each column in bold.
3. For a curve, give its start, end, peak, trough and longest drawdown in a small table instead of
   every point.
4. Name the run ids under the table so the person can open the run page for the full chart.
