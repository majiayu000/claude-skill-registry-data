---
name: scrutinize
description: "Scrutinize the week's conversations with Claude and hand every lesson to the file that owns it: list the conversations of this repository since the last run, pull by script the operator's corrections, decisions, rules and remember-this, read each one against the reply it answered, and propose for the operator's yes a Mistakes log row, a line in a skill's memory, a voice delta, a fact on an entity page or a todo, plus the questions the brain failed to answer twice. Writes through the skill that owns each home, keeps a ledger so a conversation is read once, and leaves the promotion to distil. Second stop of the weekly learning-chain. Not for: the calls (call-mining), raising what accumulated into a rule or a page (distil), a correction caught in the moment (update, variant memory), compacting a surface (fold), auditing the repo (brain-lint)."
when_to_use: "'rileggi le nostre conversazioni', 'cosa ho corretto questa settimana', 'scrutina le chat', 'cosa hai imparato dalle nostre conversazioni', 'scrutinize', '/scrutinize'. Fires as stop 2 of the learning-chain SOP on the weekly command, and alone when the operator asks. Not a trigger: 'mina le call' (call-mining), 'distilla' (distil), 'compatta la memoria' (fold)."
goal: "Every correction and lesson of the week's conversations in the one file that owns it, read once."
outcome: "the homes the owning skills write: the desk Mistakes log through update/memory, a skill's memory.md, the voice deltas in 12-workspace/03-learning/, an entity's history.md through sync/entity, the todo list through update/todo; plus one row per run in 12-workspace/04-memory/scrutiny.md. Or a STOP record in .claude/skills/scrutinize/memory.md"
inputs:
  required: [conversations]
  recommended: [since, queries-log, mistakes-log]
tier: shared
validation: verifiable
status: draft
mcps_used: []
feeds_into: [update/memory, update/todo, sync/entity, distil/mistakes, distil/voice, distil/skill]
version: 1
last_updated: 2026-12-02
model: sonnet
---

# scrutinize, what the week's conversations taught

The brain does not learn while it is used: a correction said in a chat stays in that chat. Claude Code saves every conversation of this folder, the Code tab of Claude Desktop included, and this skill reads them once a week, finds what the operator corrected, decided or asked to remember, and hands each one to the file that owns it. It writes no rule and no page of its own: `distil` raises what piles up, on the next stop of [[.claude/sops/learning-chain.md]].

## When to use

- The weekly run of [[.claude/sops/learning-chain.md]], after `call-mining`.
- The operator asks what the week's conversations taught, or wants a correction from a past chat kept.

## Not for

- The recorded calls: [[.claude/skills/call-mining/SKILL.md]].
- Turning rows that recur into a rule, a voice rule or a wiki line: [[.claude/skills/distil/SKILL.md]].
- A correction the operator makes now, in this chat: [[.claude/skills/update/SKILL.md]], variant `memory`, at the moment it happens.

## How it works

### Stop 0, the memory, the window and the folder

Read [[.claude/skills/scrutinize/memory.md]] first. Open the ledger `12-workspace/04-memory/scrutiny.md`, written at stop 4 and created there with its frontmatter the first time: the window opens on the date of its last row, or seven days back on a first run, and closes today.

The conversations are in `~/.claude/projects/`, in the folder named after this repository's absolute path with every character that is not a letter or a digit turned into `-`; the script computes it. A folder the operator names, an export from another machine, replaces it. No folder, or no conversation in the window: `STOP: no conversations`.

### Stop 1, pull by script, never by reading transcripts

    python3 .claude/skills/scrutinize/scripts/conversations.py --since YYYY-MM-DD \
      --skip-file 12-workspace/04-memory/scrutiny.md --out /tmp/scrutiny-YYYY-MM-DD.json

It keeps only what the operator typed, never a tool result, a hook's context, a reminder, a paste from another chat or a subagent's turn, and marks as a candidate each message that corrects, decides, states a rule, asks to remember or asks again, with the end of the reply it answered. A transcript never enters the conversation whole. Every conversation of the window already in the ledger: `STOP: nothing new`.

When `.claude/telemetry/queries.jsonl` exists, the log [[.claude/skills/query/SKILL.md]] writes, read the topics asked twice or more in the window whose `answered` is `none` or `partial`: each is a page the brain lacks.

### Stop 2, read each candidate and give it one home

Read every candidate against the reply it answered: a "no" can refuse a tool call and teach nothing. Keep what would change how the next session works, and give it ONE home:

| What the operator said | Home | Written by |
|---|---|---|
| how Claude must work, a rule, a repeated correction | the desk Mistakes log, the rule and its trigger, the case in the archive | [[.claude/skills/update/SKILL.md]], variant `memory` |
| how one skill must run | that skill's `memory.md`, `## Learnings`, one line | this stop, on the operator's yes: an operator correction is what [[.claude/rules/skill-format.md]] section 4 lets a memory record |
| a rewrite of a draft's words, a post or a message | `12-workspace/03-learning/content-deltas/` or `outreach-deltas/`, the surface it was written for | this stop, in the shape [[.claude/skills/distil/variants/voice.md]] reads |
| a fact about an account, a person or a deal | that entity's `history.md`, a `[fact]` row, `trust: candidate` | [[.claude/skills/sync/SKILL.md]], variant `entity` |
| something to do | the todo list | [[.claude/skills/update/SKILL.md]], variant `todo` |
| a question the brain failed twice | a todo naming the page that would answer it | [[.claude/skills/update/SKILL.md]], variant `todo` |

**One home, and the tie is broken one way.** A correction of a draft's words goes to the voice deltas even when the operator phrases it as a rule, "from now on open with Ciao": `distil`, variant `voice`, turns it into the voice rule. The Mistakes log takes how Claude works, never how a text reads. Search the home before proposing: a row that already says it is refined, never repeated. Business identity only: a personal email or a private phone in a quote is cut, and [[.claude/skills/sync/scripts/privacy_check.py]] runs on any quote that names a person. What changes nothing, praise, a "vai", a typo fixed, is dropped and counted.

### Stop 3, show and ask

One table per home, each row with the date, the conversation id, the operator's words in a short quote and the line proposed. One AskUserQuestion per home: "Keep these?" Only what the operator keeps is written, through the skill the table names.

### Stop 4, the ledger and the report

Append one row to `12-workspace/04-memory/scrutiny.md`: `| date | window | conversations read, by id | kept, by home | dropped |`. The ids are what the next run skips. Report in chat: conversations read, candidates, kept per home, dropped, and the questions the brain failed. Then the chain goes on to `distil`.

## Output

The rows the owning skills wrote, and the ledger row in `12-workspace/04-memory/scrutiny.md`. A run that kept nothing still writes its ledger row, with zeros, so the next run does not read the same conversations again.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | window | reason` under `## STOP records` of [[.claude/skills/scrutinize/memory.md]]:

- `STOP: no conversations`: the folder is missing or holds no conversation in the window.
- `STOP: nothing new`: every conversation of the window is already in the ledger.

## References

- Memory, learnings and STOP records: [[.claude/skills/scrutinize/memory.md]]
- The script that lists the operator's messages: [[.claude/skills/scrutinize/scripts/conversations.py]]
- The chain this skill is stop 2 of: [[.claude/sops/learning-chain.md]]
- The writer of the Mistakes log and of the todos: [[.claude/skills/update/SKILL.md]]
- The writer of an entity's rows: [[.claude/skills/sync/SKILL.md]]
- What raises the rows this skill lands: [[.claude/skills/distil/SKILL.md]]
- The voice deltas and how they are read: [[.claude/skills/distil/variants/voice.md]]
- The question log: [[.claude/skills/query/SKILL.md]]
- The privacy check on a quote: [[.claude/skills/sync/scripts/privacy_check.py]]
