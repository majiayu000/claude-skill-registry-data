---
name: herdr-core
compatibility: Requires herdr-core (its CLI is hc); the Herdr window parts need the Herdr desktop app (herdr-app).
description: "Use herdr-core (its CLI is hc) for visible or long-running workers the user can watch or take over, persistent terminals for servers and long-running commands, reading or controlling terminals, and work on another machine; also to show or arrange things in the Herdr window or build Herdr mods and layouts with herdr-app. Quick, self-contained work still goes to native subagents; session-coordination decides which."
license: Apache-2.0
---

This skill is for herdr-core, whose command is `hc`. It is not `herdr`, the older terminal multiplexer: that has its own `herdr` command. Use `hc` here, never `herdr`.

If `$HC_TERMINAL_ID` is set, you're running inside herdr-core: use hc. If not, ask the user once this session whether to use hc for this work.

Native subagents stay the default for quick, self-contained work that reports back by itself, such as reading a repository, research, logs, prescribed checks and mechanical edits. Use hc for what they can't do: workers the user should be able to watch or take over, long work, terminals that outlive the turn, and other machines. Where `hc --skill` says to prefer hc over your own sub-agent tool, `session-coordination` decides instead; it also owns briefs and collecting results. `herdr-workflows` owns worktrees, recovery and cleanup.

Before using hc, run `hc --skill` and follow it. For the Herdr window (spaces, tabs, layouts, mods, what's shown), run `herdr-app --skill`.
