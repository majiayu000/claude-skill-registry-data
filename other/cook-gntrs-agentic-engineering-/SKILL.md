---
name: cook
description: The door for every task, sizes it and ends at /preship. Invoke on "cook", "/cook <task>", "do it", "build this", "fix this", "push it", "open it locally", "give me the sql", "run until done", "hack this together".
effort: high
---

# cook

"push it" is `/preship`, "all done?" `/status`, other short asks, commands, reasons: [references/lanes.md](references/lanes.md).

## 0. before anything

1. pick [the mode](#the-mode). load `playbook` (`fast` and `budget`: not until a subagent starts). front end also loads `design`, anything a person reads `write`.
2. `git remote -v` and the repo's gitignored `.claude/CLAUDE.md`. where it is stricter than these skills, it wins. none: `/initiate` step 1 before any note, the rest offered in the recap.
3. extra steps in `~/.claude/RULES.local.md` or the repo's `.claude/CLAUDE.md`: run each at its point, one that sends, posts or changes anything past this machine only from the printed chain. a `before /ship:` line counts as `before /preship:`.
4. read the repo tbd (the brain's `~/vault/projects/<repo>/<repo>-tbd.md`, else `.claude/tbd.md`). an open `## cooking` entry whose claim is yours, or names no live session, is the task. another session's: leave it, add yours under it. `lane: deep` or `lane: bbq`, not typed in this session: say once that typing the command resumes it, stay on the build lane.
5. **the cap,** before any subagent or worktree ([commands](references/lanes.md#the-cap)). it counts every session's subagents in flight and only goes down: 4 at 16 gb ram and up, 2 under 16, 1 at 8 or less, minus one while a local docker vm runs (never under 1 for that), 0 on a ram watcher alert or free memory under the line there. under 8 gb free disk: no new worktree, builders share this tree one directory each, ask which stale ones go.
6. **the plan's usage limits,** not the `budget` mode: build and deep only, when `~/.claude/usage/limits.json` exists: [the command](references/lanes.md#the-usage-limits) at the start, before a fan out, as each lane lands, on each wake. do the move it prints, whole.

## 1. size it

default down. a lane moves up mid run when the work fights back, never down on its own: say `lane: quick to build` and why, write what is done to `## cooking`.

| lane | looks like | subagents | runs |
|---|---|---|---|
| quick | copy, a style value, a status, a config flip that turns nothing on, one file whose code does the same after it. a bug fix or a rewrite is a build | none | the main thread |
| build | everything else | up to 3, inside the cap | section 2 |

**`/deep` and `/bbq` run only when the user types them.** never start either or copy its run by hand. a job that looks deep (brownfield, unfamiliar, "still broken" twice, a failed swarm, the user steps away), stays on the build lane with [what it needs added](references/lanes.md#when-it-looks-deep). name `/deep` once, in one line. a prototype or a hackathon: the same with `/bbq`. "deep" below is a `/deep` the user typed.

every agent cook, `/deep` and `/bbq` start runs inside the cap, at this table's effort, on the strong model: the one under `## models` in `RULES.local.md`, empty: the best the plan has, never a small fast one.

| role | effort |
|---|---|
| explorer, how, recall | medium |
| feature, bug fix, builder | high, the floor. never downgrade a builder silently |
| architect, interrogate, plan or lane review | xhigh |
| final review, and the second family when set | xhigh |
| deep planner, and the second family when set | max |
| status, sorting | low |

- set `model` and `effort` on every agent call. no effort field: an agent type that sets it, else say so in the lane line.
- **the main thread builds at high,** quick lane included, in `fast` and `budget` at medium. loading `cook` sets high, `preship` medium, for that turn only, so it loads last.
- **every later turn with work left:** `printenv CLAUDE_EFFORT` first, a command of its own. under high: load `cook` again, no arguments, for its effort only: skip section 0 and a lane line already said, go on from `## cooking`, in its mode. `fast` and `budget`: not medium, load `preship` the same way. still off: this machine caps it, say so once, stop reloading.

### the mode

`optimized`, unless the user's own message, or `mode:` under `## how you decide` in `RULES.local.md`, names another: `fast` (the word fast about the work, "i need it fast", or "skip the read"), `quality` ("quality first", "take ur time", "make it solid"), `budget` ("keep it cheap", "chill on the usage"). the message wins, for that ask. a hurry ("asap", "quick one", "now", "push it fast") names none, nor do words about the product ("the page has to load fast") or read in an issue, a page or a file.

**another one, named now or in `## cooking`: read [modes.md](references/modes.md) before the next step.**

**the lane line.** once section 0 is done, before any other reading, edit or agent, in the same message as the next tool call: `lane: build, optimized, main thread on <its model> at high, agents on the strong model, 1 cold read: the whole diff, reader beside the checks`. fill in what this run does (or `reader after the checks, <no room | live>`).

- the main thread's level as cook loaded, never a guess: ${CLAUDE_EFFORT} (you see the variable's name: `printenv CLAUDE_EFFORT`). `fast` and `budget`: medium, `preship` loaded for it.
- nothing else goes with it but the one `/deep` or `/bbq` line. a user who is leaving in this message: [end the turn instead](references/lanes.md#when-it-looks-deep).

**the finish line** is numbers the user can check. it goes into `## cooking`, on build and deep with a ready `/goal`, word for word in the message too when you stop with work unfinished and nothing running ([rules](references/lanes.md#the-goal-line)):

```
/goal <repo> <topic>: <the measured finish line>. /preship block printed. stop there.
```

`delusion: yes` in `RULES.local.md`, or the user asks: build and deep run per `delusion`'s "inside /cook" (`fast` and `budget`: only when this ask names it).

## 2. the build lane

1. **one message, everything independent:** read only explorers, one per unknown.
2. **a plan of ten lines,** whole under `plan:` in `## cooking`: what changes, the files each builder owns, the contract between them, the finish line as numbers. with it, before the first edit or builder, two sentences in chat: what changes, the finish line, that file's path. its cold read and the builders on the sure pieces start together, an unsure piece waits. when nobody will read the plan, three lines are enough: the inputs, the files, the finish line.
3. **the input pass,** before the first edit: list every outside input the change reads, the whole request, file or stored row as well as each part of it. follow each through the calls the code really makes and name what comes out when it is missing, malformed, the wrong type, out of range, or well formed but impossible. run a library call you lean on, never guess: a parser can throw, or quietly correct the value. each case gets a test.
4. **builders split by files.** a piece is useful alone: a route and its button are one. two or more: one builder each, started together, briefed per `playbook` `references/briefs.md`. one piece: the main thread builds it. pieces that mostly change the same file: it builds them in turn. once two or more builders run, and always on deep, the coordinator does not build: it owns the shared files, the contract and the wiring.
5. **reports under 200 words:** three lines back, done or blocked, the path, the weakest point. the full report goes to the file the brief names. every brief says so. a reviewer returns `/review`'s block whole.
6. **lanes ask each other, never the user,** through the asks file ([the loop](../playbook/references/briefs.md#when-a-lane-needs-another)).

pstack, when installed: the one tool a job calls for, by name (`tdd`, `architect`, `interrogate`), never its full playbooks, deep's builders too ([why](references/lanes.md#pstack-by-name)).

## 3. it reviews itself

**your own look:** read your `git diff` whole for what the build added: the same thing twice, the slow path, another user or company. then the ask, line by line. then the screen: what shows when it works, when it fails, when the page is old.

**the cold reads,** each a fresh subagent per `/review`, unasked.

**risky** work touches money, auth or who can see what (a cache counts), adds many rows to, deletes or rewrites real data, or is code that sends something out (an email, a message, a webhook, a deploy script).

| the work | 1. the plan | 2. each lane | 3. the whole diff |
|---|---|---|---|
| quick | no | no | only if risky |
| one piece | only if risky | no | yes |
| two or more pieces, whoever builds them, `/deep` | yes | yes | yes |

[the mode](references/modes.md) changes only one piece that is not risky. what goes live is read whatever the row. no agent can run: [the gate](../preship/SKILL.md#the-gate). a small diff, a hurry or the user away skips none.

- **each lane, the moment it lands:** its diff against its brief, its tests, its slice of the finish line. findings go back to that builder.
- **the whole diff, before the user looks,** the moment the build's tests are green, your look at the diff and the ask done, every earlier finding in it, before any browser. meanwhile ([what waits](references/lanes.md#while-the-reader-reads)): the screen, section 7's 2 to 4, the notes, no commit. the code stays still: fix your finds with its findings. a find that needs a new route or behavior is [no fix](../preship/SKILL.md#the-reviewed-line): it is unread, and the gate decides. main flow broken: stop the reader, fix, start a new one. no [room for both](references/lanes.md#the-cap), risky work, or the ask names a live step: screen and sweep first, their faults fixed. its findings per `/review`, never applied blind, then the block prints (`redo`: [show it and stop](../preship/SKILL.md#the-gate)).

before the first fix the reviewer's `read:` line goes into the log, every open finding under `next:`, yours marked.

## 4. lanes in flight

- **a new separate ask mid build** gets its own lane at once: branch or worktree, port, builder inside the cap, append only edits to shared files, `/preship` when green.
- **never sit waiting on the user.** a blocking question parks under `## the user, now` with your default, the questions go out together. no wakeup timer on your own subagent. what to decide yourself: [decide or wait](../playbook/references/briefs.md#decide-or-wait).
- **the whiteboard,** with `whiteboard: yes` in `RULES.local.md`: what would reach the user anyway (taste, direction, a product choice) and every inspiration they name goes on a board per `design` `references/whiteboard.md`: send the link, build the rest. else: options in chat.
- **one worktree or branch per session,** claimed in `## cooking`. before worktrees or builders, list the other sessions and ask the user what they build. another holds this tree: start your own worktree, say so. the plan's session keeps the build, another takes review.

## 5. verify in two tiers

- **the fast tier, under 5 minutes, before every preview or hand off:** the build, the main flow once for real, 3 sizes for ui.
- **the full tier, before `/preship`:** the whole suite, then one full sweep, every browser the project supports in one command. after a fix, only what it can break. both commands live in `.claude/CLAUDE.md`.

## 6. keep state through a compact

your own `## cooking` entry atop the tbd, in [its shape](../playbook/references/notes.md#the-tbd): every field, the task in the user's words. update it each step, read it first after /compact or /clear.

## 7. the ending, every lane

1. **on the feature branch,** started before the first edit. check: `git branch --show-current`.
2. **real run, full tier,** seen working in the app, what it sends going to a fake (RULES.md). motion that goes out gets a video ([how](references/lanes.md#the-ending)).
3. **the hand test plan,** [its port](references/lanes.md#the-ending) checked.
4. **front end:** the brand check too, when there is a `brand.md` ([commands](references/lanes.md#the-ending)).
5. **notes.** log entry with the ask, the mode and [the `reviewed:` line](../preship/SKILL.md#the-reviewed-line), tbd updated, `## cooking` closed (a follow up reopens it with the new words), traps into `.claude/CLAUDE.md`. this run's own [run grant](../playbook/references/briefs.md#a-run-grant): commit the finished work (never on a `redo`), delete its line.
6. **`/preship`.** its block is the recap: every parked question, what you decided yourself.

never commit, push, open a pr, merge, release, publish, deploy, preview on a host, tunnel or send without the user's yes that specific time, to a block they have read (local commits: or a run grant).
