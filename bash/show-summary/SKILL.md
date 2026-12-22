---
name: show-summary
description: 'Opens the summary page of a stage of a BDK Change - one offline HTML file the bdk CLI renders from the run files: for a plan, the TL;DR, risks and choices, file tree, patterns, waves and the coverage heatmap, then the parts. Use when asked to show, open or see the summary, overview or diagram of a planned Change, before deciding whether to run /bdk:execute.'
argument-hint: "[change-name] [plan]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Bash(open *) Bash(xdg-open *) Glob
---

Arguments: $ARGUMENTS

# Show summary

You open a page the CLI renders; you never write, summarise or judge the plan yourself, and you change no run file. Run every command as the whole Bash command, nothing before or after it: no `cd`, `;`, `&&`, `|` or `echo`.

## 1. Find the Change and the stage

The arguments hold at most a Change name and a stage. The stage is `plan` when none is named. `design` and `review` have no summary page yet: reply in one line that only the plan stage has one, and stop.

The Change is the argument that names a directory `.bdk/runs/<argument>/`. Without one, Glob `.bdk/runs/*/plan/parts/*.md` and take the only Change other than `pr-<N>` that has parts. With none, say that no Change has a plan and that `/bdk:plan #<issue>` writes one, and stop; with several, name them, ask which one to show, and stop.

Done when you hold the Change and the stage.

## 2. Render the page

Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" report html <change> --stage plan`. It writes `.bdk/runs/<change>/plan/summary.html` again from the run files, so the page is always current, and prints `page: <path>` and the facts of the first screen.

Exit 3 names what is missing (no Change, no `issue.md`, no plan part): pass its message and hint on, and stop.

Done when the command printed `page:`.

## 3. Open it

Open the page in the browser: `open <path>` on macOS, `xdg-open <path>` on Linux, the path as printed. When the call is denied or fails, or on another system, give the user the path to open instead; that is no error.

## 4. Report

Reply in at most five lines:

1. `Summary of <change>: <path>` and whether it opened.
2. The facts the command printed for parts, waves and files, in one line.
3. Coverage and verification as printed, in one line.
4. `Published: <the comment URL>` or `Not published yet`.
5. `Next: /bdk:execute <change>` when the verification passed and the plan is published; otherwise `/bdk:plan <change>`, which continues the plan. To comment on the page, the user can open it with Lavish.

Nothing else: the page holds the details.
