---
name: alpha-ideas
description: Turn a market idea into a short list of testable alphas and write the first draft.
---

# Alpha ideas

Use this when the person has an idea, a dataset or a market and wants alphas to try.

1. Ask for the market, the bar interval and the horizon if they are not clear.
2. Look at what exists: `vth alphas list --json` and `vth alphas library --json`. Do not rewrite an alpha
   that is already there; propose a change to it.
3. Write down three ideas. For each one give the signal in one sentence, the parameters to tune and the
   way it can fail (turnover, crowding, one regime).
4. Pick the simplest one and write a draft with `vth bots files write <your id> drafts/<name>.py -`.
   Use `vth alphas source <existing>` and `vth ta list` as models for the code.
5. Give the person the next steps as commands: `vth alphas save <name> <file>`,
   `vth check -a <name> -d <dataset>` and `vth backtest -a <name> -d <dataset> --json`. Do not run them; ask
   for the run id.
6. When the run id comes back, read it with `vth runs show <id> --json` and report Sharpe ratio, maximum
   drawdown and number of trades. Say which of the other two ideas you would test next.
7. Add one line to MEMORY.md: the date, the idea and the run id.
