---
name: check-protocol
description: 'How a BDK agent runs a check point - bdk check prepare, each printed line as its own Bash call, bdk check record; or one bdk check run call when the project opted in. Preloaded into BDK agents; not for users. Use when a BDK block says to run a check.'
user-invocable: false
---

# How to run a check

The block gives the check's id and the flags of `bdk check prepare` and `bdk check record`. The configuration your block shows picks the path: `execution.checks: "cli"` takes **One call** below; any other value, or none shown, the **Three steps**.

## Three steps

Each its own Bash call. "Run the check again" means all three again.

1. **Prepare:** `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" check prepare <run-dir> <id> ...`. It runs nothing and prints, per check, a header with its Bash timeout and the line to run indented under it, then the record call to make (also after `nothing to run`, whose verdict is `none`).
2. **Run:** each printed line as its own Bash call from the project root, character for character, with its header's `timeout`, in plan order, in the foreground, one after another unless the block sends them in one message with its agent calls. Add nothing to a line (no `cd`, pipe, `tail` or `echo`): it already writes its whole output to a file, and a longer call is refused. No `Exit code` line in the result means code 0; a non-zero code is a result, not an error: go on.
3. **Record:** `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" check record <run-dir> <id> --exit <kind>-<tool>=<code> ...`, one `--exit` per line with its code, or `--timed-out <kind>-<tool>` for a line the tool ended at its timeout, plus the block's flags. It writes `checks/<id>.json`, prints the verdict and the last 20 lines of each red check (read the output file for more), and exits 1 on a red verdict, which is a result. A line not reported is `not-run`, and the verdict is `fail`.

## One call

`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" check run <run-dir> <id> ...` with every flag the block gives `bdk check prepare`, plus the block's record flags other than `--exit` and `--timed-out` (such as `--round`), as one Bash call in the foreground with the largest timeout your Bash tool takes (600000 unless the project raised it). It prepares, runs each line itself and records, and prints what step 3 prints, after a line saying what it ran: read and report it as the record. Where the block sends its lines in one message with agent calls, send this call there instead. "Run the check again" means this call again.

Take the three steps for this check instead when the call exits 3 with `env/checks-by-agent`, when the Bash tool ends the call at its timeout, or when a `note:` line says the call's budget ran out.

## Both paths

Never run a test, linter or build command other than a printed line or `bdk check run`, nor one that installs, spends money or reaches the network. A note under a header goes into your report as a decision taken without the user. A line or call the host refuses is recorded without a code; your block says how to report it.
