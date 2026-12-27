---
name: get-data
description: Work out which data is missing and write the exact vth data download command for the person.
---

# Get data

Use this when a dataset is missing or too short for the work asked.

1. Check what exists: `vth data list --json` and `vth data show <id> --json`.
2. Choose the source, the market, the symbols, the interval, the start and the end. A longer period
   and a finer interval make a bigger file; say roughly how big. `vth sources list` names the
   markets of each source.
3. Write the command in a code block with a new dataset id, for example
   `vth data download --id <dataset> --source <source> --market <market> --symbols A,B --interval 1d --start 2020-01-01`.
4. Downloads need the person: ask them to run it and to tell you when it is done.
5. Afterwards, check the new dataset with `vth data stats <id> --json`.
