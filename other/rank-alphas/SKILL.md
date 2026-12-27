---
name: rank-alphas
description: Rank the alphas of the workspace by their stored runs, judged on test periods, not training ones.
---

# Rank alphas

Use this when the person asks which alphas are best or worth more work.

1. Read the library: `vth alphas library --json`.
2. Read their runs: `vth runs list --alpha <name> --json` for each alpha, newest first.
3. Rank on the test part of an optimization or on walk-forward folds: Sharpe ratio first, then
   maximum drawdown and turnover. Never rank on the part used to choose the parameters.
4. Give a table with the rank, the alpha, the run id, the period and the metrics. Mark an alpha with
   few trades or a short period as unproven.
