---
name: read-alerts
description: Read the failed and late runs of your schedules and tell the person what needs them.
---

# Read alerts and jobs

Use this when the person asks what went wrong or what needs attention.

1. Read your schedule runs: `vth bots schedules runs <your id> --status failed --json`, then
   `--status timeout`.
2. For each, give the schedule, the time, the error and the session it ran in.
3. Alerts and the job list are the person's: ask them to open Alerts or Jobs when a failure may come
   from there, and say what to look for.
4. Propose the fix as a command or a change for the person to make.
