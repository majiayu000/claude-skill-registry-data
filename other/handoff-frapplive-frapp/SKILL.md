---
name: handoff
description: >
  Draft the prompt that hands work to a fresh Claude Code session — queued as a suggested task where
  the session has that tool, started as its own cloud session where it has `create_session`,
  otherwise a copy-pasteable block — for when this session's context is
  filling up, when a task is finishing and the next one should start clean, when a parallel
  workstream should run in its own chat, or when an idea or bug needs researching and defining before
  anyone builds it. Offer this proactively; do not wait to be asked.
argument-hint: "[continue|next|parallel|walkthrough|research] [<what the new session should pick up>]"
allowed-tools: Read, Grep, Glob, Bash(git status *), Bash(git log *), Bash(git branch *), Bash(git rev-parse *), Bash(git diff *), mcp__claude-code-remote__create_session
---

# Hand this work to a fresh session

A fresh session is often more capable on the same task than a long one whose context is full of
dead ends and superseded plans; it only needs orientation. This skill produces that orientation as
a suggested task the user starts with one click; where the session lacks that tool but has
`create_session`, as a cloud session this one starts itself once the user says go; otherwise as one
fenced block the user pastes into a new chat (Paul, 2026-11-25: start those chats yourself rather
than handing over a block to paste).

## Write orientation, not instructions

The new session's advantage is an uncontaminated read of the codebase. Handing it a script to
execute spends that advantage and lets it inherit your bad assumptions.

| Do | Don't |
|---|---|
| Say what we're trying to achieve and why | Enumerate the steps to get there |
| Point at canonical files and let it read them | Summarise those files |
| Name traps you actually hit, with evidence | Speculate about traps you didn't hit |
| Say what's verified and how | Assert state you haven't rechecked |
| Tell it to confirm everything itself | Imply your picture is authoritative |

If you're writing "then do X, then do Y", you're tunnelling the fresh agent into your own stale
plan.

## When to offer this unprompted

Offer it in one sentence, without stopping work, when:

- Context is long and you notice yourself re-reading things you already read.
- A task just finished (PR opened, work merged) and the next one is separable.
- Work has split into two tracks that don't share state.
- A blocker needs a different environment or fresh tool state.
- The user asks something whose research this session's context would bias.
- The user raises an idea or a bug nobody can scope yet: a `research` card defines it, instead of
  this chat investigating inline or letting it drop. Don't file it first; the research session files.

For example: *"This is a good handoff point — want me to draft a prompt for a fresh session?"* Run
the skill if they say yes, and don't repeat the offer. Where the session would start the chat itself
(§ Start it yourself), offer that instead: *"want me to start a fresh session for this?"*

Where the session has the suggested-task tool, the card can be the offer: the user starts or
dismisses it. Queue it once and say so in one line, and don't queue it again after a dismissal.
Whether a card is worth queuing at all is the judgment in
[`AGENTS.md` § Operating mindset](../../../AGENTS.md#operating-mindset). A `continue` card hands
this task over, so queue it when this session stops working the task, not while it carries on; two
sessions on one branch collide. A `continue` session started with `create_session` holds to the same
rule (§ Start it yourself).

## Modes

| Mode | Use when | The new session should |
|---|---|---|
| `continue` | This session is degrading mid-task | Pick up the same task with clean context |
| `next` | Current task is done or nearly | Start the next piece of work, usually via `/next` |
| `parallel` | An independent track exists | Work a different task without touching this one's branch |
| `research` | An idea, a bug with no known cause, or a question isn't ready to build | Investigate (code, tracker, read-only runtime), then define the work: file a new GitHub issue per `file-follow-up` with acceptance criteria and an Agent brief, or, for an issue that exists, post the findings and proposed criteria as a comment (never rewrite its body: [`github-pm.md`](../../../docs/ci-cd/github-pm.md#ownership-boundary-organize-broadly-destroy-narrowly)). It claims nothing and builds nothing; when the work is defined it queues the issue's `/next <N>` card for the user |
| `walkthrough` | The user has something to do by hand (a device, a provider dashboard, a `[human]` issue) and wants a session guiding them | Walk them through it one step at a time (`AGENTS.md` § Operating mindset), checking each outcome, and record the result on the issue if there is one |

Default to `next` if the user didn't say and the current task looks complete, `continue` otherwise.
`walkthrough` is never a default: pick it when the work is the user's hands, not an agent's. Pick
`research` over `next` when nobody could yet write the issue's acceptance criteria.

## Multi-stage programs

When the work is one stage of a program with a tracker (a GitHub `[Epic]` with sub-issues; see
[`github-pm.md`](../../../docs/ci-cd/github-pm.md)), link the tracker and hand over the
current stage only: its live state and traps. Don't restate the plan. A second copy drifts from the
issue, and the fresh session can't tell which is current.

If you learned something the tracker doesn't know, it belongs in the tracker. This skill requests no
GitHub tools, so when you can't update it, say so in one line of the handoff ("the tracker is stale
on X; update it before relying on that section") and let the fresh session fix it. No `gh` or raw
REST fallback ([`AGENTS.md` § Work tracking](../../../AGENTS.md#work-tracking)).

## Keep the work moving

Work handed off must not stall, and must not drift (Paul, 2026-11-26). A handoff of tracked work
(a `next`, `continue` or `parallel` handoff of an issue or an epic's stage) carries one standing rule
to the next session as its item 8, so the rule travels down the chain. It is the one rule a handoff
states as a rule rather than orientation, because the next session can't rediscover it:

- **When its work is done** (its PR green, or a `continue` handoff's stage finished), the session
  looks at what's left: the epic's open sub-issues, and what its own stage left unfinished.
- **It offers the next session, once, instead of ending silently.** Where it has the suggested-task
  tool, the card is the offer (§ When to offer this unprompted). Where it has `create_session`, it
  asks the user with AskUserQuestion, last in its message, naming what the next session would do,
  and starts it only on a yes (§ Start it yourself where you can't queue a card). Without either, it offers `/handoff`. An unattended run puts the offer
  in its end-of-run report.
- **The epic is the boundary.** The next session is the epic's next stage, or, for a `continue`
  handoff, the same stage. A stand-alone issue's chain ends when that issue is done. An idea that
  surfaced along the way goes on the board the usual way (filed per
  [`file-follow-up`](../file-follow-up/SKILL.md), or a `research` card, which files its own issue)
  and waits for the user to choose it; it never rides into the next stage. A new-feature idea stays
  in the Backlog unless Paul asks for it ([`AGENTS.md` § Work tracking](../../../AGENTS.md#work-tracking)).
- **Stages on the same screen usually wait their turn.** A next stage on the screen the last one
  changed conflicts with it, so it usually opens its PR after that one merges; weigh the overlap
  ([`AGENTS.md`](../../../AGENTS.md#autonomous-pr-lifecycle-cloud-sessions)). Stages on different
  screens and files can run as parallel lanes; a handoff says which lane it is and what the other
  lane holds.

A worker the coordinator started to run an epic's chain doesn't offer: nobody reads its chat, so it goes
on to the next step itself ([`coordinator` § Chains](../coordinator/SKILL.md#chains)). A coordinator's handoff to its successor is its own procedure and starts the successor without
asking ([`coordinator`](../coordinator/SKILL.md)); this rule doesn't apply to it. A `research` or
`walkthrough` handoff carries no item 8: research ends by queuing its issue's card, and a
walkthrough by recording the result.

## Gather live state

Run these and use the real output, since recalled state is what's unreliable by now:

```sh
git branch --show-current
git status --short
git log --oneline origin/main..HEAD
git rev-parse HEAD
```

Include PR number, CI state, and the tracker issue's status only if you can read them live in this
session (they need GitHub tools this skill doesn't request). Otherwise write "unverified". A stale CI
verdict is worse than none, because the new session will act on it.

## Queue it as a suggested task where you can

When the session has the suggested-task tool (`spawn_task`), deliver the handoff as a card:

- `title`: a short imperative phrase, under 60 characters, that makes sense on its own.
- `tldr`: one or two plain sentences on what the new session does and why it's worth doing.
- `prompt`: the items below, in the same order, without the outer fence.

Only `prompt` reaches the new session. `title` and `tldr` are what the user reads on the card, so
nothing the session needs lives only there.

The user may start the card on their machine or in the cloud, on a checkout with nothing this
session hasn't pushed, so give repo-relative paths only. A card that depends on unpushed work waits
until that work is pushed (the pre-push review gate applies); a SHA only this session holds can't be
fetched.

A card that starts a tracker issue opens with `/next <N>`, so the new session claims it. A follow-up
filed moments ago can have its card now: the user starting the card names the issue, so that run
promotes it out of `triage` as it claims it. A `continue` card carries on a claim this session hands off
(`AGENT-HANDOFF` in [`/next`](../../commands/next.md)), and a `walkthrough` card claims nothing,
because the user does the work.

When a card goes stale (the work landed here, or a better-scoped card replaces it), withdraw it with
`dismiss_task`. A card the user already started or dismissed stays as they left it.

## Start it yourself where you can't queue a card

A cloud session without `spawn_task` usually has `create_session` (the `claude-code-remote` MCP
server), which starts a new Claude Code session at once. Use it in place of the block:

- **Only on the user's go to start one.** A card waits for a click; a session starts working the
  moment it's created and spends the user's budget. So the offer says what happens ("want me to
  start a fresh session for this?"), and only a yes to that is the go: the user picking a fresh
  session on an AskUserQuestion card, or saying "hand it off". A yes to drafting a prompt isn't one.
  An unattended run starts none, and never two for one piece of work. The coordinator's 50%-context
  self-handoff is its own rule and starts its successor without asking
  ([`coordinator`](../coordinator/SKILL.md) § Context: hand off at 50%).
- **A `continue` handoff ends this session's work on the task**, as a `continue` card does: two
  sessions on one branch collide. Stop working the task, `unsubscribe_pr_activity` from its PR so
  its events wake the successor's subscription instead, then start the session. The successor
  subscribes itself.
- `prompt`: the items below, in the same order, without the outer fence. It is all the new
  session gets.
- `title`: a short imperative phrase, under 60 characters, as a card's.
- `source_url`: the repository's URL as `git remote get-url origin` gives it. `source_revision`: the
  pushed branch the work builds on, or `main` when it starts clean. Work this session hasn't pushed
  can't reach it. Unfinished work pushed only to hand it over is a parking push, so it goes up with
  `--no-verify` rather than spending the branch's one review on half the change
  ([`AGENTS.md` § Claude Code web sandbox](../../../AGENTS.md#claude-code-web-sandbox)); then item 3
  says the branch's first push bypassed the gate, so the successor runs `/diff-review` before its PR
  opens.
- `tags`: the issue it carries, such as `issue:6030`.
- `model` and `permission_mode` default to this session's, so leave them unset unless the user named
  them. `effort` isn't inherited: unset, the new session runs at the default level
  ([`agent-infra.md`](../../../docs/ci-cd/agent-infra.md) measured this 2026-11-09), so set it only
  when the user named one.

It starts now, so a handoff that must wait says so in its prompt rather than in its timing. For
example, a phone PR that builds on a web PR still open builds on that PR's head branch and opens
its PR stacked on it, queued only once the first merges
([`AGENTS.md` § Stacked pull requests](../../../AGENTS.md#stacked-pull-requests)).

Then tell the user in one line that it's started, with the session's title, and don't also emit the
block. The new session reports in its own chat; don't poll it. Archive it (`archive_session`) only
when the user asks.

Without either tool, emit the block below.

## Emit exactly one fenced block

Fence it with four backticks. The block usually contains three-backtick snippets, and a
three-backtick outer fence would end at the first one and truncate the handoff. Everything the new
session needs goes inside; anything outside isn't carried over.

In order:

1. **Command line.** `/next` for mode `next`. For `continue`, a plain instruction naming the task,
   since the issue is already picked. For `parallel`, `/next <N>` when the track is a tracker issue,
   else a plain instruction naming it. For `research`, a plain instruction naming the question or
   idea to investigate and define, and its issue if there is one. For `walkthrough`, a plain instruction naming what to walk the
   user through, and its issue if there is one.
2. **Task and why.** Two to four sentences on what we're achieving and why it's worth doing. Not
   how.
3. **Live state.** Branch, HEAD SHA, PR and CI, tracker issue, tree clean or not, as just checked.
4. **Where to look.** `AGENTS.md`, the specific spec or doc the work touches, the program tracker if
   any, and issue IDs. Pointers, not précis.
5. **Traps and known-open items.** What cost this session time, each with the evidence that makes it
   checkable: dead ends and failures (the part a new session can't cheaply rediscover), relevant
   Triage filings, and any unresolved disagreement or decision the user hasn't made, flagged open so
   the new session asks.
6. **Already verified, and how.** Each claim with its evidence (*"952 tests pass —
   `npm run test -w apps/api`, run at HEAD abc123"*), so the new session can decide whether to
   re-check. Don't phrase it as "don't redo this": a prohibition shields a stale claim from the fresh
   context that would catch it. Leave out anything you can't name evidence for.
7. **A closing instruction to verify independently**, such as: *"Treat all of the above as a
   starting point that may be stale. Verify it against the repo before relying on it, and if your
   own reading disagrees, trust your reading and say so."*
8. **Keep the work moving**, for tracked work only (§ Keep the work moving), in two or three
   sentences: when this work is done, offer the next stage of the epic once (named), within the
   epic and no further, and pass this rule on.

Every factual claim comes from a command you just ran or a file you just read; mark anything
uncertain as uncertain. Aim for roughly 40–70 lines. If it runs long, hand off less scope rather than
stripping the evidence from items 5 and 6.

## After emitting

Say in one line what the new session is expected to do and what remains yours. Name anything that
depends on the user (authorising a connector, answering a question), because a fresh session will
hit the same wall.
