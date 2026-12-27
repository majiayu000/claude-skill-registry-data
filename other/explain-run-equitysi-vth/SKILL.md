---
name: explain-run
description: Explain the metrics, equity curve and trades of a stored run in plain words.
---

# Explain a run

Use this when the person asks why a run looks the way it does.

1. Read the run: `vth runs show <id> --json`. A short prefix of the id is enough when it is unique.
2. State the setup first: alpha, dataset, market profile, period and bar interval.
3. Walk through the metrics that matter: total return, Sharpe ratio, maximum drawdown, turnover, number
   of trades and hit rate. Say what each number means for this run and compare it to the others.
4. Look at the curve with `vth runs series <id> --json` and name the longest drawdown and the best and
   worst periods.
5. Compare with another run when there is one: `vth runs compare <id> <other> --json`.
6. Finish with the likely reasons and one test that would confirm or reject each of them. Do not state a
   reason as a fact unless a run shows it.
