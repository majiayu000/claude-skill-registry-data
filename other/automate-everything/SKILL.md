---
name: automate-everything
description: A repeated action becomes a script at once, never a terminal one-off - parameters not hardcoded values, prints the answer not the data, idempotent, header as help, bulk edits through grep and sed plus the project check. Use whenever a step is done twice, a task has more than one step, or a lookup repeats.
metadata:
  priority: "1"
  tags: "#automation #scripts #bash #workflow #tokens #dev #domain-code"
  requires: "skill:bash-everything skill:scrape-everything cmd:bash"
---

# automate-everything

His rule (2026-11-14): repeatable actions go straight into a script, not into the terminal - a script can always be
run again and changed. The terminal is for trying; the second time it is a script.

- `scripts/ascript new PATH "what"` writes the skeleton (header as help, `-h`, strict mode, exit codes);
  `scripts/ascript lint FILE` checks the rules below. A script that fails its lint is not finished.
- A check typed once is fine. Needed again, or over about 10 lines: it becomes a file - the repo's own `scripts/` or
  `bin/` when it belongs to the project, else the scratchpad - not another heredoc. Look for an existing one first; if
  one almost fits, add a parameter instead of writing a second.
- Inputs are parameters: no hardcoded paths, ids, ports or dates. It prints the answer, not the data: filter, count
  and truncate inside. Exit 0 on success, non-zero with the error on failure. Safe to re-run: no prompts, idempotent,
  cleans up after itself. A header comment: what it does, parameters, side effects, one example. Scripts call each
  other instead of copying code.
- Build the block, not the scratch file: when the work is a real capability (a merge, a scan, a conversion he will run
  again), write it as a command or a function with a clean signature from the start - he corrected four throwaway
  `build_v1..v4.py` files on 2026-08 ("buduj sobie klocki").
- The same lookup over and over (a dozen similar checks, a rename across files): write the loop once instead of a dozen
  tool calls ("albo zbuduj sobie pod to narzedzie odrazu").

## When it is a script, and when not

| signal | action |
|---|---|
| the same command typed a second time | script now, with the changing part as a parameter |
| more than about 10 lines, or a loop | a file, never a heredoc |
| a dozen similar lookups | one loop, one call |
| one-off, will not repeat, under 10 lines | terminal is fine |
| the script fails twice | `evolve`: file it, add the check |

## Bulk edits

Renames and include-path changes across a tree: `grep -rlE OLD | xargs sed -i -E 's/OLD/NEW/g'`, then diff-review and
run the project's own check (he asked for this on 2026-08-01 instead of one Edit per file). Two traps seen: a dedupe
pass that strips a deliberate second `#include` (implementation re-entry), and duplicate basenames shadowing each
other under a flat `-I` - run the project's `check` after every move, not only the tests.

## Not adopted, on purpose

The `caveman-blocks` binary and its pre-run hook.
