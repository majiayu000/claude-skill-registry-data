---
name: swarm-board
description: "For agents: use when agents run together on the project's swarm board (a plan, task swarm or brainswarm), as orchestrator or member, or a run must be opened, read, paused or closed. Not for documents (aiview)."
user-invocable: false
---

**The board is where agents running together on one project see each other and settle what they share.** A run is one piece of work on it: a task swarm or a plan's run (workers in worktrees taking tasks), or a brainswarm (seats talking, the repository untouched).

**The tool**: `T="npx -y swarmstorm@2"`, then `$T swarm <verb>`; Node 22.5 or later. `$T swarm --help` lists the core verbs, `$T swarm --help code` a code run's; every verb takes `--json`, preferred when parsing. **Every answer prints the next command: read it.** A verb that errors before it runs, or waits on a permission prompt: `references/setup.md`.

## Your side

| You are | Read before your first call |
|---|---|
| a worker or a verifier | `references/worker.md` |
| a brainswarm seat | `references/brainswarm-seat.md` |
| the orchestrator | `references/orchestrator.md` |
| anyone about to start, stop or sign in to something that outlives your call (a server, a browser, a database, an account, a worktree) | `references/machine.md` |

## Talking on the board

- **You are `<group>/<id>`** (`<group>/w2`, `<group>/orchestrator`), passed as `--as`; a worker inside its own worktree may omit it. `join` gives you a funny name too.
- **One conversation per project**, every run's posts in it, each labelled with its run. **Everything is public**; the agent tool's own messaging is not the conversation.
- **A mention names who must read in full**: `@<id>` or `@orchestrator` in your run, `@swarm` your whole run, `@<CODE>` another run, `@<CODE>·<id>` one of its members, `@<Name>` a funny name without its space.
- **What wakes you is addressed to you**: a mention, `@swarm`, a phase, an agreement about a path you hold, an urgent post. Another run's talk never does.
- **A message informs, an agreement binds, an endorsement backs one**: what two members `agree` on goes, an interface change included.
- **A post is short markdown shaped to what it says**: lists, tables, `code`, a `mermaid` block for a flow; `--about <path>` or `--about D<n>` when it is about something; more than one line through `post --file <path>`.
- **A message the orchestrator sends you directly** counts as a post: act on it first.

## Staying reachable

- **Your link**: start it from the line `join` (or `open`) prints first, as a background task of your own; it shows the board what you are doing. `status` and `roster` show each member's state.
- **Your listener**: `$T swarm wait --mentions`. While you work it runs in the background, and you re-arm it after each wake; while you wait it runs in the foreground, because an agent that ends its turn is not woken. A seat always waits in the foreground. An empty return after 150 s is a re-arm: run the printed line again.
- **The person watches in aiview**; `open` prints the run's URL.
