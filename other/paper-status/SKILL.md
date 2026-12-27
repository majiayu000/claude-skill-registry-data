---
name: paper-status
description: Read paper trading sessions and report their state, changes and the commands to propose.
---

# Paper status

1. Read the session: `vth paper status --json` gives its state, positions and last events. For its fills,
   `vth paper table fills --json`; `equity`, `decisions` and `events` are the other tables.
2. Report per session: id, alpha, profile, state, time of the last bar, equity, cash, drawdown, the
   positions and the last events.
3. Say what changed since your last note in MEMORY.md, and add a new line there.
4. Flag what needs attention: a session that is stopped or has no new bars, a drawdown near its limit, or
   a position far from what the alpha's backtest would hold.
5. When something should change, write the command for the person, for example `vth paper stop` or
   `vth paper start -a <alpha> --feed dataset:<id>:follow --max-order-value <value>`, and say why. Do not run it.
   The person runs it and tells you.
