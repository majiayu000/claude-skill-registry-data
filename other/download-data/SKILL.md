---
name: download-data
description: Work out which data to download and write the exact vth data download command to run.
---

# Download data

Use this when the person needs a dataset that is not stored, or a longer one.

1. Check what exists: `vth data list --json`. Extend an existing dataset with `vth data refresh <id>`
   instead of downloading it again.
2. Ask the person to run `vth sources list` (the sources and the markets of each) and
   `vth sources symbols <source> --market <market>` when the source, the market or the symbols are not known,
   and to show you the output.
3. Choose the interval, the start and the end. A longer period and a finer interval both make a bigger file; say
   roughly how big.
4. Write the command in a code block with a new dataset id, for example
   `vth data download --id <dataset> --source <source> --market <market> --symbols A,B --interval 1d --start 2020-01-01`.
5. Explain in a sentence what it will fetch and from where. Ask the person to run it, and to tell you when it is done.
6. After it is done, run the dataset check skill on the new dataset.
