---
name: setup
description: "Set up empstack: check Python and Node, choose how much goes to subagents and which models they run on, and offer empstack's short main agent."
disable-model-invocation: true
---

# Set up empstack

Assume the user has just installed empstack and knows none of its words.

- Ask each question with `AskUserQuestion`. In the question and in each option's description, say in plain words what the choice changes in daily use and what it costs, and explain every term before a question uses it.
- List the recommended option first, marked `(Recommended)`, and say why. In the option lists below, the first one is the default and the recommendation. With a switchboard already there, also mark the current value `(current)`.
- Call a subagent a subagent everywhere, in the user's language (서브에이전트 in Korean), and use no other word for it.

## The words to explain first

Open with these, in a few plain sentences, before the first question.

- **Subagent.** Another Claude this one starts for one piece of the work. It gets a short written brief, works on its own, and hands back a report. Each starts fresh, so each adds token usage.
- **Switchboard.** One settings file, `~/.claude/empstack/switches.md`, or `empstack/switches.md` under `CLAUDE_CONFIG_DIR` when Claude Code runs with that set. No chat loads it, so it costs no tokens. empstack's hooks, scripts Claude Code runs by itself at set moments, read it at each subagent start, and the next prompt names any line that changed. A change applies from the next subagent on. The empstack sidebar shows and edits it.
- **Switch.** One place in empstack's workflows where subagents start, such as `bug-fix`, the subagent that writes a bug fix, or `verifier`, the one that checks a change it did not write. A switch sets which model its subagents run on and how hard they think.
- **Model and effort.** `opus` is the strongest Claude, `sonnet` is faster and cheaper, and `haiku` and `fable` are other Claude models; each name means its newest version. Effort, `low`, `medium`, `high`, `xhigh` or `max`, is how long the model thinks before it acts: more is more careful, slower, and uses more tokens.

## Python and Node

1. Explain TokenEconomizer, which empstack includes: it lowers what each chat costs by learning which tools a repository never uses and not loading them, and it stops a turn stuck in a loop. It needs Python 3.10 or newer. Without it, the rest of empstack works and TokenEconomizer does nothing.
2. Run `"${CLAUDE_PLUGIN_ROOT}/te/scripts/te" doctor`, which picks the Python TokenEconomizer runs with. Its first line gives the version, `python <version> ok`, or says the Python is too old, or that nothing answers.
3. The stable release is the newest of `result.releases` in `https://endoflife.date/api/v1/products/python/` whose `releaseDate` has passed; `isEol` marks versions past end of life. If the lookup fails, take the newest `Python.Python.3.<minor>` that `winget search --id Python.Python.3` lists, or Homebrew's `python`.
4. If the Python is missing, older than 3.10, or past end of life, ask whether to install the stable release, and recommend yes. Say which Python was found and why it falls short, for example that its security fixes have stopped, and that the new one installs beside the old one, removes nothing, and applies to chats opened afterward. On yes, with `<minor>` the stable release's minor version:
   - Windows: `winget install -e --id Python.Python.3.<minor>`
   - macOS: `brew install python@3.<minor>`
   - Linux: the distribution's `python3.<minor>` package, else its newest `python3`.
5. Check for Node 22.18 or newer with `node -p process.features.typescript`: the PR watcher Babysit and Shipping use, `../empstack/scripts/watch-pr/watch-pr`, is TypeScript, which Node runs from that version on. If it prints neither `strip` nor `transform`, tell the user that watching pull requests will not work until they upgrade Node the way they installed it.

## Read what is there

1. If the switchboard exists, its settings and pinned switches are the current choices. Read an old name as the new one with the same value: `grandchildren` is `nested subagents`, `approval` is `subagent approval`, and `side fixes` is `autonomous scope`, its old value `all` being `nearby`.
2. Look for an old models file in `~/.claude/rules/`: `empstack-models.md`, `mpstack-models.md`, or `pstack-models.md`. Every session loads it; no hook reads it.
   - One exists → show its role lines and ask whether to start every switch at `auto` or carry its values over as pins. Recommend `auto`.
   - Carry over → copy no line as it is:
     - `feature, refactoring` sets both `feature` and `refactoring`. Another role whose name is a switch keeps its name.
     - `auto` and `inherit-parent` become `inherit`, because they ran the role on the session's model.
     - `arena cross-judge pool` leaves `arena cross-judge` at `auto`.
     - `judgment and prose` and any other role with no switch are dropped.

## Ask the four settings

Ask all four in one `AskUserQuestion` call, one question each.

**`mode`: how much of the work Claude hands to subagents.** [`subagents.md`](../empstack/references/subagents.md) has the full rule.

- `balanced`: Claude plans and reviews, hands each well-defined piece of the coding to a subagent, and checks its diff. The top-level session stays on design and review, and each subagent adds some tokens.
- `focused`: Claude writes the code itself and uses subagents only for large searches, reviews and independent checks. Fewer tokens, and slower on large tasks.
- `solo`: Claude does everything itself and starts a subagent only when the user asks for one, which includes typing a skill such as `/empstack:how`. The fewest tokens. A step that needs someone other than the author, such as an independent review, is skipped, and Claude says so.
- `swarm`: Claude splits the work across many subagents that run at once and mostly coordinates. Fastest on a large task with separate parts, and the most tokens.

**`subagent approval`: whether Claude asks before it starts subagents.**

- `off`: Claude says in one sentence which subagents it will start and on which model, then starts them. The user can stop it at any time.
- `on`: Claude shows that plan and waits for a yes before the first subagent, and asks again before it moves to a stronger model or adds a step. More control, and more interruptions. Tell the user that this and `nested subagents` hold only in a session that opened the `empstack` skill, which typing `/empstack:empstack` does.

**`nested subagents`: whether a subagent may start subagents of its own.** A nested subagent never starts another one. **`nested sessions start sessions`** (`allow` or `forbid`) does the same for sessions: `forbid`, the default, refuses `start_session` in a session another session started; `allow` is [turned on in the sidebar](#recommend-nested-sessions). **`sessions start on any turn`** (`off` or `on`): the desktop app refuses Claude's `start_session` on a turn the user did not type, such as one a finished background task began. `on` has empstack send that start again, so an unattended session can go on to the next one. It is off because Claude then starts sessions, and spends usage, with nobody there.

- `autopilot`: only inside Autopilot, empstack's hands-off mode that takes a set of pull requests all the way to merge, where one owner subagent per pull request starts its own builders and checkers. Everywhere else a subagent does its work itself.
- `on`: any subagent may, when its brief says it may.
- `off`: none may, Autopilot's owners included.

**`autonomous scope`: what a long unattended run fixes besides its goal.** An Autonomous run is a long job Claude does without stopping to ask, such as "keep going until the tests pass" or work left running overnight. Either way, a problem outside the code, tests and tools the run works in is only listed for the user.

- `goal`: fix only what the goal cannot be reached without, or what makes reaching it much slower, and list the rest as follow-ups. The change stays small and easy to review.
- `nearby`: also fix the problems it finds in the code, tests and tools it works in, each in its own pull request. More gets done, with more pull requests to review.

## Ask about adaptive autocompact

Explain that a chat holds a limited amount of text, its context. At a set size, its autocompact point, Claude Code compacts it: it writes a summary of everything so far and carries on from the summary. Then ask **`adaptive autocompact`: whether Claude may also decide when the chat compacts.**

- `on`: when a request does not build on the chat so far, Claude compacts at once and carries on with the request. When a little unfinished work needs what is only in the chat, it moves this chat's autocompact point up to 25% past the set size, and the next compaction puts it back. Main chat only. Applies from the next chat.
- `off`: Claude Code compacts at the autocompact point, as it always has.

## Ask about adaptive idle compaction

Explain that Claude Code keeps a chat's recent text cached for an hour, and a message sent after that pays to send all of it again. Then ask **`adaptive idle compaction`: whether empstack looks after a chat left alone.**

- `off`: nothing happens while the chat waits, beyond Claude Code's own idle compaction.
- `on`: 55 minutes after a turn ends, a chat above the idle compaction size (200k unless changed) is handled before the cache expires. With `adaptive autocompact` on, Claude gets one prompt, shown in the chat, and judges: work, running or left to do, keeps the cache another hour, at most three times in a row until the person writes; with none, Claude compacts ahead. With it off, empstack compacts the chat at once. Either spends usage, also when nobody comes back.

`on` replaces Claude Code's idle compaction, so set `"idleCompaction": false` in the settings file (`~/.claude/settings.json`, or `settings.json` under `CLAUDE_CONFIG_DIR`), keeping every other key. On `off` after an `on`, remove that key.

## Ask about the main agent

Explain that every chat starts with Claude Code's system prompt, its standing instructions, about 11k characters long. empstack ships a shorter one, the agent `empstack:slim`: about 1.4k characters that keep Claude Code's safety and reporting rules. It leaves out the Glob and Grep tools, which `rg` in the shell covers. In one test, a chat's first request went from 23.0k to 18.5k tokens; it has not been compared with the default on whole tasks. What other plugins add to the system prompt is dropped with the default one. The desktop app adds instructions of its own, which stay. Then ask **`main agent`: which instructions the main chat starts with.** The settings file is `~/.claude/settings.json`, or `settings.json` under `CLAUDE_CONFIG_DIR`; its `agent` value is the current choice.

- `empstack:slim`: fewer tokens on every request of every chat. Applies from the next chat.
- `default`: Claude Code's full system prompt.

Write the answer to the settings file at once, keeping every other key as it is:

- `empstack:slim`: set `"agent": "empstack:slim"`. If `agent` already names another agent, show it and replace it only on yes.
- `default`: remove `agent` if it is `"empstack:slim"` or `""`, and leave any other value.

With empstack turned off or removed, Claude Code passes over the line and starts with its default prompt.

## Ask about models

1. Explain what a switch takes:
   - `auto`: the AI that starts each subagent picks its model and effort for the job.
   - `inherit`: the agent type's own default, for most subagents the model of the chat that started it.
   - `<model> <effort>`, a pin: that switch always runs on this model, for example `sonnet` to save usage or `opus xhigh` for care. A hook replaces the call's model, and its effort when the pin names one. The effort may be left off.
   - A size at the end of any value, such as `auto 150k` or `sonnet 150k` (a size alone reads as `auto`): that switch's subagents that run as `empstack:worker` auto-compact there. It only lowers the size their model's autocompact line gives them, and a size under `100k` reads the whole value as `auto`.
   - `gpt <effort>`, or a full model name (`gpt-<name> <effort>`): that switch's subagents run on GPT through the user's own Codex CLI, with Claude Code's tools and permissions. The user connects it once by pressing `Connect` beside `gpt` in the sidebar's `GPT and Gemini` group, which installs Codex if needed and opens the ChatGPT sign-in (a free account gets only a small model). What such a subagent reads goes to OpenAI and spends their Codex limit. When GPT cannot answer, the call's Claude model goes on and says why.
   - `gemini <effort>`, or a full model name (`gemini-<name> <effort>`): the same on Gemini, with the user's own Gemini API key. They press `Connect` beside `gemini (API key)` in the same group and copy a key on the page that opens; `GEMINI_API_KEY` in the environment works too. Never ask for the key in the chat. A key without billing is free but allows few requests a day, and Google may use what it is sent. `Connect` beside `gemini (subscription)` needs no key and, where both are connected, comes first: such subagents run on the user's Google plan, through Google's Antigravity CLI and its own tools: no Claude Code skills or MCP servers.
   - The `claude -p` switch is for the `claude` commands Claude runs in the shell, which are no subagents. At `auto`, a hook refuses one that leaves out its model or effort, because it would run on the account's default. A pin is what every such command must name, and `inherit` checks none.
2. Ask whether to keep every switch automatic or pin some. Recommend automatic, or keeping the user's pins when the switchboard has some.
   - Pin some → show every switch in one table, with what its subagents do and its current value, and ask which to change. `arena runners` and `interrogate reviewers` are panels: several subagents take the same question separately, none seeing another's answer, so a panel pin is a comma-separated list with one entry per subagent. A value the Agent tool would reject reads as `auto`.

## Write the switchboard

1. Write the file in this shape, with every switch the user did not pin at `auto`.

```
# empstack switchboard. Hooks read it at every subagent spawn. No session loads it.
# auto: the AI picks per call. inherit: the agent type's default model. Pin with "<model> <effort>".
# A panel switch takes a list, one entry per seat.
# An autocompact line (a size, or auto) syncs both ways with settings.json; a change applies from the next session.

mode: balanced                # solo | focused | balanced | swarm
subagent approval: off        # on: a dialog asks before each request's first subagent
nested subagents: autopilot   # which subagents may start their own: on | autopilot (Autopilot's PR owners) | off
nested sessions start sessions: forbid   # allow: a session another session started may start sessions; press it in the sidebar, which also tells auto mode
sessions start on any turn: off   # on: Claude may start sessions on turns you did not type (desktop app)
autonomous scope: goal        # nearby: an autonomous run also fixes what it finds in the code it works on
prose check: on               # off: no reminder when an agent first writes comments or agent-facing prose
serial reads: on              # off: no note when an agent's last 3 messages each made only read-only calls
file collisions: on           # off: no warning when an agent edits a file another running subagent edited
bug review: on                # off: no bug hunt by a fresh subagent before a request that added 20+ lines of code ends
skill security check: on opus medium   # off: a skill copied into a skills folder runs, and a new plugin loads, without being read first. Then who reads it (opus | sonnet | haiku | fable) and how hard (low | medium | high)
secret masking: on            # off: values of the files and items the person listed in ~/.claude/empstack/secret-masking.txt reach the model
skill pruning: on                # off: list every skill's description, even ones this repository's last 20 sessions never called
tool output fold: on          # off: long tool outputs stay whole in every later request
claude fallback: on           # off: when a GPT or Gemini model cannot answer, the error shows and no Claude model answers instead
system prompt overlay: on     # off: requests carry Claude Code's own system prompt and tool descriptions, unpatched
memory: off                   # on: facts for later sessions go into empstack's memory, one file each, instead of Claude Code's; then set "autoMemoryEnabled": false in the settings file
memory check: 7 days          # with memory on, how often Opus corrects its stale facts and deletes ones nobody needs | off
sidebar: start                # start: opens at session start; off: only by /empstack-sidebar
sidebar language: auto        # auto: Claude Code's `language` setting, else the language Claude replies in | english | korean
adaptive autocompact: on      # off: Claude Code compacts only at the autocompact point
adaptive idle compaction: off # on: when a large chat is idle for 55 minutes, Claude keeps its cache if work is left and compacts it ahead if none is; with adaptive autocompact off, it is always compacted
haiku autocompact: auto       # a Haiku session or subagent compacts about 33k before this size; kept in step with settings.json
sonnet autocompact: auto      # a Sonnet session or subagent compacts about 33k before this size; kept in step with settings.json
opus autocompact: auto        # an Opus session or subagent compacts about 33k before this size; kept in step with settings.json
fable autocompact: auto       # a Fable session or subagent compacts about 33k before this size; kept in step with settings.json
cli update: on                # off: the desktop app's sessions leave the terminal `claude`, which `claude -p` runs, at its version
# gpt model: auto             # the model `gpt` alone means; gemini model is the same. For someone who connected GPT or Gemini
# image model: auto           # who draws a picture: gpt, one of Google's image models by name, or off. For someone who connected GPT or Gemini
# mcp idle: 60m               # without the first #: the Claude desktop app's local MCP servers start on first use and stop after 60 idle minutes

default: auto                 # a spawn whose brief names no switch below
claude -p: auto               # a claude command an agent runs in the shell; default does not cover it
bug-fix: auto                 # writes a bug fix
feature: auto                 # writes feature code
refactoring: auto             # carries out a refactor
perf-issue: auto              # writes a performance fix
hillclimb: auto               # one try at raising a measured score
autopilot owner: auto         # takes one pull request from build to merge in Autopilot
watcher: auto                 # waits for an event that takes judgment to spot
artifact parser: auto         # boils a large trace, profile or log down to the cause
swarm workers: auto           # one slice of a parallel fan-out
verifier: auto                # checks a change it did not write
bug reviewer: auto            # hunts for bugs in a change before the request ends
visual-parity workers: auto   # rebuilds one UI component to match a reference
arena runners: auto           # panel: competing attempts at one task
arena cross-judge: auto       # judges the arena's attempts
interrogate reviewers: auto   # panel: reviewers who challenge a design
comment-sicko: auto           # deletes needless code comments
explorer: auto                # read-only search that explains code
research: auto                # reads outside sources into a cited file
history reader: auto          # searches the user's past chats
record investigator: auto     # searches tickets, PRs and docs on a topic
feature reader: auto          # explains one feature from its source
trail reviewer: auto          # reviews a long run's record before hand-back
figure-it-out workers: auto   # one workstream of a large cross-cutting task
upstream reader: auto         # notes what an upstream change means, for an empstack update
upstream port: auto           # carries an upstream change into empstack's own files
```

2. From an existing switchboard, keep every line setup did not ask about as it sets it, in place of the shape's defaults.
   - Comment lines the user added, below the header.
   - Every setting setup did not ask about, such as `sidebar` (`pane` in an older switchboard), `prose check` or `bug review`.
   - Each `<model> autocompact` line (`<model> window` in an older switchboard), and the `gpt model`, `gemini model` and `image model` lines.
   - Each `<agent type> autocompact` line, such as `worker autocompact: 150k`, after the model autocompact lines. `adaptive autocompact` is a setting, not an agent type.
   - `mcp idle` and `mcp idle keep`. If the user asks about them, [`mcp-proxy/README.md`](../../mcp-proxy/README.md) explains them.
3. Drop only a switch empstack retired, and tell the user: `adaptive prune`, `arena cross-judge pool`, `archive fork`, `auto prune`, `bulk reads`, `gpt fallback`, `grandchildren`, `judgment and prose`, `skill security model`, `transcript reader` and `workflow`. Keep every other line, such as the switch of an agent type the user made.
4. If an old models file exists, ask whether to delete it, and delete it only on yes. While it stays, every session still loads its lines.

## Recommend nested sessions

In the desktop app, when the switchboard says `nested sessions start sessions: forbid` or has no such line, recommend turning it on: a long job can then hand its next part to a new session by itself. Say what comes with it:

- Sessions, and the usage they spend, can start with nobody there.
- Pressing `allow` beside `nested sessions start sessions` in the sidebar also adds one entry to `autoMode.allow` in Claude Code's `settings.json`, for every project. Without it, auto mode may still refuse the start. What the new session does is still checked. `forbid` takes the entry out again.

The user presses it. Never write `allow` or the entry for them: it loosens a safety check on you, and `allow` written by hand leaves auto mode refusing. An `allow` that an older setup wrote has no entry either; pressing `allow` once more adds it.

## Offer the autocompact tour

Ask whether the user wants a short tour of autocompact, the sizes that decide when chats compact. Recommend no for a user who has not changed a size before. On yes, explain these in a few plain sentences, pointing at the sidebar's autocompact block, where each row shows its size and takes a new one:

- `<model> autocompact`, one line per model: a size such as `200k`, or `auto` for the one Claude Code picks (400k on most models with a 1M window). Sessions and subagents on that model compact about 33k before it. empstack keeps it in step both ways with `modelSettings.<model id>.autoCompactWindow` in Claude Code's `settings.json`: a switchboard edit is written there at the next prompt, and a `settings.json` edit reaches the switchboard at the next session start. A changed size applies from the next session. A connected GPT or Gemini model takes a line under its own name, such as `gpt-6-luna autocompact: 200k`.
- `<agent type> autocompact`, such as `worker autocompact: 150k` or one for an agent the user wrote in `~/.claude/agents/`: the size for subagents of that type, when lower than their model's. No line, or `auto`, keeps their model's size. empstack registers a copy of the agent's definition with that size and moves each spawn of the type to it. The sidebar lists `worker` and every agent file in `~/.claude/agents/` and the project's `.claude/agents/`. Built-in types (general-purpose, Explore, Plan) have no definition to copy and keep their model's size. For `worker`, a switch's own size wins over the line. The `worker` line sizes `empstack:worker` only; an agent of the user's own named `worker` keeps its model's size.
- This session alone: `/empstack-adaptive-autocompact 400k`, the sidebar's `this session` row, or asking in words sets it at once, and `default` puts it back.

## Reply language

Offer an optional check: empstack can catch a reply that comes out mostly in English instead of the user's language and send it back once to be rewritten. If the user names a language, read `../language/SKILL.md` and follow it with that language.

## Finish

Show what was set in one short table: the five settings, `adaptive idle compaction` if asked, the main agent, and "all automatic" or the pins, each with what it means in a few words. Say where the file is, that the sidebar shows and edits every line, and that `/empstack:setup` changes it again at any time. A Python installed here applies to chats opened from now on. Questions about empstack go to `/empstack:help`.
