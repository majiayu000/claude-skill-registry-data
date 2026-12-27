---
name: run-backtest
description: Plan a backtest of one alpha on one dataset, give the command, then report the stored run.
---

# Run a backtest

1. Confirm the alpha and the dataset exist: `vth alphas show <alpha> --json` and `vth data show <dataset> --json`.
2. Write the commands for the person, in this order, each in a code block:
   `vth check -a <alpha> -d <dataset>` to look for look-ahead, then
   `vth backtest -a <alpha> -d <dataset> --json`. Add `-p <profile>` for a market other than the default.
   An identical earlier run is reused; add `--rerun` only when a fresh run is wanted.
3. Ask the person to run them and to tell you the run id.
4. Read it: `vth runs show <id> --json`. Report in this order: run id, alpha, dataset, profile, period, then
   total return, Sharpe ratio, maximum drawdown, turnover and number of trades.
5. Add the doubts: few trades, one dominant symbol or period, costs that the profile does not model.
6. When there are two alphas or two parameter sets, finish with `vth runs compare <id> <other> --json` and say
   which one is better and by how much.
