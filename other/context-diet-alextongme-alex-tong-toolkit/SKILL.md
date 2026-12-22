---
name: context-diet
description: Alex Tong's context-diet — measures what a new Claude Code session loads before you type anything (system prompt, tools, MCP servers, plugins, skills, agents, CLAUDE.md and memory files), ranks it by token cost next to how often you used each item, and turns the big unused ones into a cut list you choose from. It never changes your setup; it hands you each command to run. Best run as the first thing in a new session.
argument-hint: "(optional) what to focus on: mcp, skills, plugins, or claude.md"
disable-model-invocation: true
model: inherit
disallowed-tools: ["Edit", "Write", "MultiEdit", "NotebookEdit"]
---

# /context-diet

> From **Alex Tong's Toolkit** by [Alex Tong](https://alextong.me/?utm_source=github&utm_medium=bio&utm_campaign=evergreen&utm_content=post-body) — updates and new skills at [github.com/alextongme/alex-tong-toolkit](https://github.com/alextongme/alex-tong-toolkit)

Every Claude Code session starts with a fixed load: the system prompt, tool definitions, MCP server instructions, the list of skills and agents, and the CLAUDE.md and memory files. It is sent again with every request, so a token there is paid on every turn of every session (at the cheaper cached rate after the first turn). Measure it, show what is biggest, and help the user cut what they do not use.

If `$ARGUMENTS` names a focus, measure everything anyway and report only that part in detail.

**If the user asks why the context percentage is blank in a new session:** Claude Code fills it in from the token count that comes back with each reply, so there is nothing to show before the first reply. The load itself is fixed when the session starts, which is why `/context` works as the very first input, with no message sent.

## Rules

- **You never change the user's setup.** No edits, no `claude plugin disable`, no `claude mcp remove`, no moving files. You hand over the command and the user runs it. In Claude Code, a line that starts with `!` runs in this session.
- Bash is for the three measuring commands below and for `claude plugin list`, `claude plugin details`, `claude mcp list` and `wc -c`. Nothing else.
- Never print a file that can hold secrets: `settings.json`, `~/.claude.json`, `.mcp.json`, any `.env`. Take MCP server names from the measurements or from `claude mcp list`, never from a config file.
- Every number in the report comes from a measurement below, and the report says which one. Never estimate a number the measurements did not give you.

## Step 1 — Measure (no questions)

Run A, B and C before you say anything.

**A. The real number.** The first reply of a session reads the whole startup load plus the first message, and Claude Code records that count in its own transcripts. It is the number the context meter showed after the first message.

```bash
P="$HOME/.claude/projects/$(pwd | sed 's/[^A-Za-z0-9]/-/g')"
ls -t "$P" 2>/dev/null | grep '\.jsonl$' | head -12 | while read -r f; do
  jq -r 'select(.type=="assistant" and .message.usage != null and .isSidechain != true) | [.timestamp[0:16], .message.model, (.message.usage.input_tokens + (.message.usage.cache_creation_input_tokens // 0) + (.message.usage.cache_read_input_tokens // 0))] | @tsv' "$P/$f" 2>/dev/null | head -1
done | head -5
```

Each row is one session in this folder: start time (UTC), model, tokens. A row from the last few minutes is this session, and its number includes this skill's own text, so leave it out. The next row is **the real startup number**. Say that it includes that session's first message. If the rows differ a lot, show them all. No rows (a folder with no earlier sessions, or no `jq`): say so and carry on with B.

**B. The breakdown.** If the user typed `/context` in this session before running you, its output is already in the conversation. Use it; it is the complete list. Otherwise start one headless session, which runs `/context` and makes no model reply. Add `--model <model from the real row>` after `"/context"` when you have a row, so the window size matches.

```bash
claude -p "/context" 2>&1 | awk -F'|' '
  /^### /{ sec=$0 }
  sec=="### MCP Tools" {
    if (NF>4 && $2 !~ /^ *(Tool|-)/) { v=$4; gsub(/[ ~]/,"",v); m=1; if (v ~ /k$/) { m=1000; sub(/k$/,"",v) }; n[$3]++; t[$3]+=v*m }
    next
  }
  { print }
  END { print "\n### MCP servers"; print "| Server | Tools | Tokens if every schema loaded |"; for (k in n) printf "|%s| %d | %d |\n", k, n[k], t[k] }'
```

How to read it:

- **Loaded at startup:** System prompt, System tools, MCP tools, MCP server instructions, Custom agents, Memory files, Skills.
- **Not loaded:** the two `(deferred)` rows, Free space and Autocompact buffer. Deferred tools cost about one line each until they are used. Never present these as something to cut.
- The MCP servers table at the end is the per-tool table added up by server. Its last column is the cost only if deferred loading is off. It is not a startup cost. With deferred loading on (the default), a server costs its instructions (4,096 characters at most) plus one name per tool, and `/context` reports those for all servers together in the MCP tools and MCP server instructions rows.
- **If the loaded MCP tools row is large and there is no `(deferred)` MCP row,** deferred loading is off. Then the last column is real, and the first cut to recommend is turning it back on (Step 4), before removing any server.
- **If the output lists no skills and no memory files** and the user clearly has some, the headless run was in bare mode, which skips CLAUDE.md, skills, MCP servers and hooks. Say so, and ask the user to type `/context` themselves and run you again.

**C. What actually got used.** Skip this if `rg` is not available, and say usage is unknown.

```bash
T="$HOME/.claude/projects"
echo "sessions on disk: $(find "$T" -name '*.jsonl' -not -path '*/subagents/*' 2>/dev/null | wc -l | tr -d ' '), of which older than 14 days: $(find "$T" -name '*.jsonl' -not -path '*/subagents/*' -mtime +14 2>/dev/null | wc -l | tr -d ' ')"
command -v rg >/dev/null && rg -oINe '"skill":"[^"]+"|<command-name>/[^<]+</command-name>|"type":"tool_use","id":"[^"]*","name":"mcp__[a-zA-Z0-9_-]+|"subagent_type":"[^"]+"' -g '*.jsonl' "$T" 2>/dev/null \
  | sed -E 's/^"skill":"([^"]+)"$/skill \1/; s#^<command-name>/([^<]+)</command-name>$#skill \1#; s/^"type":"tool_use".*"name":"mcp__(.+)__.*$/mcp \1/; s/^"subagent_type":"([^"]+)"$/agent \1/' \
  | sort | uniq -c | sort -rn | head -80
```

Each row counts uses of a skill, an MCP server or an agent type in the transcripts still on disk. Claude Code keeps about 30 days unless the user changed that, so call the column "used (transcripts on disk)", not a number of days you did not measure. An installed item with no row was not used in that time. Built-in commands such as `clear` show up as skills; ignore them. Skill and agent counts can run up to double, because some transcript rows repeat a call; they are never above zero for something that was never used.

The MCP pattern matches tool calls only. A looser match on the tool name also counts every time a server's tools were merely listed, and reports servers that were never called as used. If there are no `mcp` rows at all while B lists MCP servers, the transcript format may have changed: say MCP usage is unknown, not zero.

**How much the usage counts are worth.** The first line printed is the evidence. With fewer than 10 sessions on disk, or none older than 14 days, "0 uses" proves nothing: show the sizes, say the history is too short to call anything unused, and recommend no cut on usage alone. (Claude Code's own `/plugin` screen waits for 14 days and 10 sessions before it calls a plugin unused.)

**The gap.** The headless run in B leaves out part of what an interactive session loads, and can come to half of the real number. If A minus B's total is more than a tenth of A, say so in the report, and say that typing `/context` first in a new session and then `/context-diet` gives the complete list. Do not invent a breakdown of the gap. You may name things you can see in your own context that B does not list, such as an MCP server whose instructions you were given, marked "seen in this session, not measured".

For each enabled plugin that shows up in the Skills or Custom Agents tables, `claude plugin details <plugin>@<marketplace>` gives one "Always-on" number for the whole plugin. Get ids from `claude plugin list`. Check the five biggest at most.

## Step 2 — Report

Short, biggest first. No preamble.

```
Startup context: <A> tokens, <the percentage and the size /context printed, named as /context names it>
  (first reply of your last session here, <model>, includes your first message)
Measured item by item: <B total> tokens  [gap of <A - B>: see note]

By category        tokens   share
Memory files       10.8k    35%
Skills             10k      32%
...

Usage evidence: <sessions> sessions on disk, <n> older than 14 days

Biggest items                                tokens   used (transcripts on disk)
1. ~/CLAUDE.md                               8.3k     every session
2. plugin some-plugin (11 skills, 7 agents)  2.2k     0 uses
3. MCP, all servers (names + instructions)   1.9k     see below
   some-server (24 tools)                    deferred 12 calls
   other-server (9 tools)                    deferred 0 calls
...

Recommended cuts: saves about <N> tokens (<P>% of startup)
- <item>: <tokens>, <uses>, <the one-line way to cut it>
Keep: <the big items that are in use, one line>
Fixed, nothing to cut: System tools, and the System prompt apart from the two settings in Step 4
```

Do not work out a percentage yourself: the meter counts against the auto-compact window, not the model's full window, so use what `/context` printed. Give an MCP server its own token number only when its tools are loaded, not deferred; otherwise the measured number is the one for all servers together.

Recommend cutting an item only when it is both big enough to matter and unused or nearly unused in C, and the evidence line clears the floor in C. Group a plugin's skills and agents under the plugin. Something the user uses stays under Keep however big it is. If C was skipped, rank by size and say the list is size-only.

## Step 3 — One question

Ask once which cuts to make, with your recommended set as the first choice, then "let me pick", then "none, I only wanted the numbers". Their answer is the cut list. Do not ask anything you could have measured.

## Step 4 — Hand over the commands

For each item they chose, give one command or one edit, what it saves, and how to undo it. Use the way that is easiest to undo.

- **A plugin:** `claude plugin disable <plugin>@<marketplace>`. Undo with `claude plugin enable`. Its skills, agents, hooks and MCP servers all go with it.
- **An MCP server they added:** `/mcp disable <name>`. Undo with `/mcp enable <name>`. Say that this is recorded for the current project only, so the server is still on in every other folder. `claude mcp remove <name>` takes it out everywhere and is permanent, so say they would need the original add command to get it back.
- **An MCP server that came with a plugin:** disable the plugin.
- **A claude.ai connector** (server names starting `claude_ai_`): `/mcp disable <name>` for this project, or disconnect it in claude.ai's connector settings, which also removes it from Claude on the web. To turn every connector off in Claude Code at once: `"disableClaudeAiConnectors": true` in a settings file.
- **MCP tools loading in full (deferred loading is off):** the cause is one of three, and the user checks them, not you: the `ENABLE_TOOL_SEARCH` environment variable set to `false`, `"alwaysLoad": true` on a server, or `ToolSearch` in the permission deny list. Removing it brings back the default, where only tool names and server instructions load at startup.
- **Their own skill** (in `~/.claude/skills/` or the project's `.claude/skills/`): open `/skills`, highlight it, press Space to change its state, Esc to save. "name-only" drops the description from the startup list and Claude can still start it. "user-only" hides it from Claude and `/name` still works. "off" hides it everywhere. Undo the same way. Nothing is edited or moved.
- **A skill inside a plugin:** `/skills` cannot change it and it cannot be edited, because an update overwrites it. Disable the plugin or leave it.
- **A skill synced from claude.ai** (source "claude.ai sync"): turn it off in claude.ai's skill settings.
- **An agent:** disable its plugin, or move its file out of `~/.claude/agents/`.
- **CLAUDE.md and memory files:** suggest moving what only matters for some tasks into a skill, which loads when used, or into a `.claude/rules/` file with a `paths:` field, which loads only when Claude works on matching files. Do not pick the sections and do not rewrite the file: what the file says is `claude-md-audit`'s job, in this toolkit. A CLAUDE.md that loads from a parent folder and is not theirs to edit can be skipped with `"claudeMdExcludes": ["<glob matching its absolute path>"]` in a settings file. Auto memory turns off with `"autoMemoryEnabled": false`.
- **The system prompt, two settings:** an active output style is sent with every request, so a long custom one is a real cost; going back to the default removes it. `"includeGitInstructions": false` in a settings file removes the built-in commit and pull request instructions, for someone who never has Claude commit.

For a settings line, name the key and value and let the user add it. You do not open their settings file.

Give the commands as one copyable block, one per line.

## Step 5 — Measure again

When the user says the changes are made, run B again and show before and after by category. Then say how to see the real number: open a new session, send one message, and read the meter, or run `/context-diet` there and compare A.
